"""Datasets: a TOML description, a sample sheet and a count matrix.

Nothing about a particular dataset is written in code. Adding one means adding
the two small files described in ``docs/ADDING-A-DATASET.md``.
"""
from __future__ import annotations

import hashlib
import os
import time
import tomllib
import urllib.request
from dataclasses import dataclass, field
from functools import lru_cache
from importlib import resources
from pathlib import Path

import numpy as np
import pandas as pd

from . import genes
from .errors import ChecksumError, DatasetError, UnusableDatasetError

MATERIALS = {
    "whole_tissue": "whole adipose tissue",
    "isolated_adipocytes": "isolated fat cells",
    "cultured_stem_cells": "cultured adipose stem cells",
}
CONTROL_BASIS = {
    "diagnosis": "recorded as controls in a lipedema study",
    "not_recorded": "lipedema status is not recorded in the public record",
    "none": "no control women",
}
RAW_COUNTS = ("Use the table of raw counts, from before any normalisation or logarithm. If none was deposited, ask the "
              "authors or recount from the reads.")
ARMS = ("lipedema", "control")
DEPOTS = ("leg", "abdomen")


def cache_dir() -> Path:
    """Where downloads are kept: ``$CONTROL_CONTRAST_CACHE``, else ``~/.cache/control-contrast``."""
    return Path(os.environ.get("CONTROL_CONTRAST_CACHE", Path.home() / ".cache" / "control-contrast"))


@dataclass(frozen=True)
class CountFile:
    """One count matrix: from a URL, a path beside the description, or the package."""

    url: str = ""
    path: str = ""
    sha256: str = ""
    prefix: str = ""


@dataclass(frozen=True)
class Dataset:
    """What is known about a dataset before its numbers are read."""

    id: str
    title: str
    citation: str
    url: str
    material: str
    leg_site: str
    control_basis: str
    gene_id: str
    files: tuple[CountFile, ...]
    samples: pd.DataFrame = field(repr=False, compare=False)
    folder: Path = field(repr=False, default=Path("."))
    covariates: tuple[str, ...] = ()
    caveats: tuple[str, ...] = ()
    unusable: str = ""
    fix: str = ""

    def has(self, arm: str) -> bool:
        return bool((self.samples["arm"] == arm).any()) if len(self.samples) else False

    def pairs(self, arm: str) -> list[str]:
        """Subjects in ``arm`` with both a leg and an abdominal library."""
        mine = self.samples[self.samples["arm"] == arm]
        sites = mine.groupby("subject")["depot"].agg(set)
        return sorted(s for s, have in sites.items() if have == set(DEPOTS))


@dataclass(frozen=True)
class Cohort:
    """A dataset with its counts: GeneID x library, and one sample row per library."""

    dataset: Dataset
    counts: pd.DataFrame = field(repr=False)

    @property
    def samples(self) -> pd.DataFrame:
        return self.dataset.samples


def _registry() -> Path:
    return Path(str(resources.files(__package__) / "registry"))


def available() -> list[str]:
    """Identifiers of every dataset shipped with the package, usable or not."""
    return sorted(p.stem for p in _registry().glob("*.toml"))


def describe(dataset: str | os.PathLike | Dataset) -> Dataset:
    """Read a description by shipped identifier or by path to a ``.toml`` file."""
    if isinstance(dataset, Dataset):
        return dataset
    path = Path(dataset)
    if path.suffix != ".toml":
        path = _registry() / f"{dataset}.toml"
    if not path.is_file():
        raise DatasetError(f"no dataset {str(dataset)!r}. Shipped: {', '.join(available())}. "
                           "For your own, pass the path to its .toml file.")
    return _parse(path.resolve())


def _parse(path: Path) -> Dataset:
    with open(path, "rb") as handle:
        try:
            raw = tomllib.load(handle)
        except tomllib.TOMLDecodeError as error:
            raise DatasetError(f"{path.name}: {error}") from None
    known = {"id", "title", "citation", "url", "material", "leg_site", "control_basis", "gene_id",
             "file", "samples", "covariates", "caveats", "unusable", "fix"}
    if extra := set(raw) - known:
        raise DatasetError(f"{path.name}: unknown field(s) {', '.join(sorted(extra))}")
    need = {"id", "title", "citation", "url", "material", "control_basis"}
    if not raw.get("unusable"):
        need |= {"leg_site", "gene_id", "file", "samples"}
    else:
        need |= {"fix"}         # saying why is not enough
    if missing := need - set(raw):
        raise DatasetError(f"{path.name}: missing field(s) {', '.join(sorted(missing))}")
    for name, allowed in (("material", MATERIALS), ("control_basis", CONTROL_BASIS)):
        if raw[name] not in allowed:
            raise DatasetError(f"{path.name}: {name} must be one of {', '.join(allowed)}; got {raw[name]!r}")
    sheet = pd.DataFrame(columns=["subject", "arm", "depot"])
    if "samples" in raw:
        sheet = _sample_sheet(path.parent / raw["samples"], tuple(raw.get("covariates", ())))
    try:
        files = tuple(CountFile(**f) for f in raw.get("file", ()))
    except TypeError as error:
        raise DatasetError(f"{path.name}: [[file]] {error}") from None
    for f in files:
        if bool(f.url) == bool(f.path):
            raise DatasetError(f"{path.name}: each [[file]] needs either url or path")
        if f.url and not f.sha256:
            raise DatasetError(f"{path.name}: a downloaded file needs its sha256, or results cannot be reproduced")
    data = Dataset(
        id=raw["id"], title=raw["title"], citation=raw["citation"], url=raw["url"],
        material=raw["material"], leg_site=raw.get("leg_site", ""), control_basis=raw["control_basis"],
        gene_id=raw.get("gene_id", ""), files=files, samples=sheet, folder=path.parent,
        covariates=tuple(raw.get("covariates", ())), caveats=tuple(raw.get("caveats", ())),
        unusable=raw.get("unusable", ""), fix=raw.get("fix", ""))
    if not data.unusable and data.has("control") != (data.control_basis != "none"):
        raise DatasetError(f"{path.name}: control_basis is {data.control_basis!r}, but the sample sheet "
                           f"{'has' if data.has('control') else 'has no'} control samples")
    return data


def _sample_sheet(path: Path, covariates: tuple[str, ...]) -> pd.DataFrame:
    if not path.is_file():
        raise DatasetError(f"sample sheet {path.name} not found beside the description")
    sheet = pd.read_csv(path, dtype={"library": str, "subject": str}, comment="#")
    need = ["library", "subject", "arm", "depot", *covariates]
    if missing := [c for c in need if c not in sheet]:
        raise DatasetError(f"{path.name}: missing column(s) {', '.join(missing)}")
    if sheet[need].isna().any(axis=None):
        raise DatasetError(f"{path.name}: empty cells in {', '.join(need)}")
    for column, allowed in (("arm", ARMS), ("depot", DEPOTS)):
        if bad := set(sheet[column]) - set(allowed):
            raise DatasetError(f"{path.name}: {column} must be {' or '.join(allowed)}; found {', '.join(map(str, bad))}")
    if sheet["library"].duplicated().any():
        raise DatasetError(f"{path.name}: a library is listed twice")
    if sheet.duplicated(["subject", "depot"]).any():
        who = sheet.loc[sheet.duplicated(["subject", "depot"]), "subject"].iloc[0]
        raise DatasetError(f"{path.name}: subject {who} has more than one library for a depot. "
                           "Keep one, or sum technical replicates first; each woman must count once.")
    if (sheet.groupby("subject")["arm"].nunique() > 1).any():
        raise DatasetError(f"{path.name}: a subject appears in both arms")
    return sheet.set_index("library")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def fetch(url: str, expected: str) -> Path:
    """Download once, verify the checksum every time, return the local path."""
    target = cache_dir() / url.rsplit("/", 1)[-1]
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        part = target.with_name(f"{target.name}.{os.getpid()}.part")
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=120) as response, open(part, "wb") as out:
                    while block := response.read(1 << 20):
                        out.write(block)
                break
            except OSError as error:
                if attempt == 3:
                    part.unlink(missing_ok=True)
                    raise DatasetError(f"could not download {url}: {error}",
                                       "Check the internet connection and run again. Finished downloads are kept.") from error
                time.sleep(2 ** attempt)
        part.replace(target)
    if (found := sha256(target)) != expected:
        raise ChecksumError(
            f"{target} has sha256 {found}, expected {expected}. Either the download was damaged or the archive has "
            "changed the file since these results were published.")
    return target


def _read_counts(data: Dataset) -> pd.DataFrame:
    parts = []
    for f in data.files:
        if f.url:
            path = fetch(f.url, f.sha256)
        else:
            path = data.folder / f.path
            if not path.is_file():
                raise DatasetError(f"{data.id}: count file {path} not found")
            if f.sha256 and sha256(path) != f.sha256:
                raise ChecksumError(f"{data.id}: {path.name} does not match its recorded sha256")
        separator = "," if path.name.removesuffix(".gz").endswith(".csv") else "\t"
        table = pd.read_csv(path, sep=separator, index_col=0, low_memory=False)
        parts.append(table.rename(columns=lambda c, p=f.prefix: f"{p}{c}"))
    if missing := [x for x in data.samples.index if not any(x in p.columns for p in parts)]:
        raise DatasetError(f"{data.id}: libraries in the sample sheet but not in the counts: {', '.join(missing)}")
    parts = [genes.collapse(_check(data, p[[c for c in p.columns if c in data.samples.index]]), data.gene_id)
             for p in parts]
    return pd.concat(parts, axis=1, join="inner")[list(data.samples.index)]


def _check(data: Dataset, table: pd.DataFrame) -> pd.DataFrame:
    """Refuse anything that is not raw counts, because normalising it again is silently wrong."""
    if not all(pd.api.types.is_numeric_dtype(t) for t in table.dtypes):
        raise DatasetError(f"{data.id}: the count matrix has non-numeric cells")
    table = table.dropna(how="all")     # a gene with no value in any library is simply not reported
    x = table.to_numpy(dtype=float)
    if not np.isfinite(x).all() or (x < 0).any():
        raise DatasetError(f"{data.id}: the count matrix has missing or negative values; raw counts are needed", RAW_COUNTS)
    totals = x.sum(axis=0)
    if (totals == 0).any():
        raise DatasetError(f"{data.id}: a library has no counts")
    if x.max() < 50:
        raise DatasetError(f"{data.id}: the largest value is {x.max():.1f}; this looks log-transformed, not raw counts",
                           RAW_COUNTS)
    if x.shape[1] > 1 and np.ptp(totals) / totals.mean() < 1e-3:
        raise DatasetError(f"{data.id}: every library sums to about {totals.mean():,.0f}; this looks already "
                           "normalised (TPM or CPM), not raw counts", RAW_COUNTS)
    return table


def _load(dataset: str | os.PathLike) -> Cohort:
    data = describe(dataset)
    if data.unusable:
        raise UnusableDatasetError(f"{data.id} cannot answer a leg-versus-abdomen question: {data.unusable}", data.fix)
    return Cohort(data, _read_counts(data))


@lru_cache(maxsize=16)
def _load_cached(name: str) -> Cohort:
    return _load(name)


def load(dataset: str | os.PathLike | Cohort) -> Cohort:
    """Description plus verified counts. Downloads on first use."""
    if isinstance(dataset, Cohort):
        return dataset
    if str(dataset) in available():
        return _load_cached(str(dataset))
    return _load(dataset)           # your own files may change between calls, so they are not cached
