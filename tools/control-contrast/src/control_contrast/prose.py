"""Find gene claims in Markdown that are stated without the control result beside them.

This exists because of a mistake made in this repository: a retraction was
recorded at the top of a page while the claim went on reading as live further
down. It needs only the standard library.

It looks at every line that makes a claim about a gene, in a section that never
mentions controls, and sorts the claim: the control result is missing, the data
cannot settle it, or it could not be checked. It cannot tell whether a control number that
*is* mentioned is right, and it cannot see claims that name no gene.
"""
from __future__ import annotations

import csv
import gzip
import os
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

SIGNIFICANT = 0.05
SHARE = 0.5          # a control effect at least this share of the lipedema one counts as "also there"

ADDRESSED = re.compile(
    r"control|retract|withdraw|superseded|depot biology|in everyone|in any woman"
    r"|composition|not supported|does not survive|GSE143448|struck through|~~", re.I)
CLAIM = re.compile(r"[+−-]?\d+\.\d+|\bup\b|\bdown\b|raised|elevated|lower|higher|enriched", re.I)
SYMBOL = re.compile(r"\b[A-Z][A-Z0-9]{2,7}\d?\b")

# Column names of this package's tables, and of the repository's earlier ones.
_COLUMNS = (("lipedema_log2FC", "lipedema_p", "control_log2FC", "control_p"),
            ("log2FC_fem_vs_abd", "p", "ctrl_log2FC", "ctrl_p"))


@dataclass(frozen=True)
class Evidence:
    """One gene in one comparison: the lipedema and control differences."""

    source: str
    lipedema: float
    lipedema_p: float
    control: float
    control_p: float

    @property
    def also_in_controls(self) -> bool:
        if self.lipedema_p > SIGNIFICANT or self.lipedema * self.control <= 0:
            return False
        return abs(self.control) > SHARE * abs(self.lipedema) or self.control_p < SIGNIFICANT


@dataclass(frozen=True)
class Flag:
    """A gene claim in a section that never mentions controls. ``evidence`` is None if there is no control value."""

    file: str
    line: int
    symbol: str
    section: str
    evidence: Evidence | None

    @property
    def why(self) -> str:
        e = self.evidence
        if e is None:
            return "No control comparison here has a value for this gene."
        numbers = f"Lipedema {e.lipedema:+.2f} (p={e.lipedema_p:.2g}), controls {e.control:+.2f} (p={e.control_p:.2g}), in {e.source}."
        return numbers + (" Controls show the same, and this section does not say so." if e.also_in_controls else
                          " Significant in lipedema and not in controls, which does not show that the groups differ.")

    @property
    def fix(self) -> str:
        if self.evidence is None:
            return "Say that there is no control value, or find a control dataset that measures it."
        if self.evidence.also_in_controls:
            return "Put the control number beside the claim. If it is not a claim of ours, add it to the allowlist with the reason."
        return "Put the control number beside the claim, and say that the difference between the groups is not established."

    def __str__(self) -> str:
        return (f"  {self.file}:{self.line}  {self.symbol}  (section: {self.section[:80]})\n"
                f"      Why: {self.why}\n      To fix it: {self.fix}")


def read_evidence(paths: Iterable[str | os.PathLike]) -> dict[str, list[Evidence]]:
    """Evidence by gene symbol, from contrast tables (``.csv`` or ``.csv.gz``)."""
    found: dict[str, list[Evidence]] = {}
    for path in map(Path, paths):
        opener = gzip.open if path.suffix == ".gz" else open
        source = path.parent.name if path.name.startswith("contrast.csv") else path.name
        with opener(path, "rt", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            names = next((c for c in _COLUMNS if set(c) <= set(reader.fieldnames or ())), None)
            if names is None:
                raise ValueError(f"{path} is not a contrast table: no lipedema and control columns")
            for row in reader:
                try:
                    values = [float(row[n]) for n in names]
                except (TypeError, ValueError):
                    continue
                found.setdefault(row["symbol"], []).append(Evidence(source, *values))
    return found


def read_allowlist(path: str | os.PathLike) -> dict[tuple[str, str], str]:
    """``file<TAB>symbol<TAB>reason`` lines: mentions that are not depot claims. A reason is required."""
    allowed = {}
    for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 3 or not parts[2].strip():
            raise ValueError(f"{path}:{number}: an allowlist entry needs a file, a symbol and a reason")
        allowed[parts[0], parts[1]] = parts[2]
    return allowed


def sections(lines: list[str]) -> Iterator[tuple[str, int, int]]:
    """(heading, start, end) of every Markdown section. ``#`` inside a code block is not a heading."""
    starts, fenced = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced and re.match(r"#{1,6}\s", line):
            starts.append(i)
    if not starts or starts[0] != 0:
        starts.insert(0, 0)
    for start, end in zip(starts, [*starts[1:], len(lines)], strict=True):
        yield (lines[start].strip() if lines[start].startswith("#") else "(before the first heading)"), start, end


@dataclass
class Found:
    """What a check of Markdown found. The four lists never overlap."""

    missing: list[Flag]             # controls show the same, and the section does not say so
    undecided: list[Flag]           # significant in lipedema only, which does not settle anything
    not_checked: list[Flag]         # no control value exists here for the gene
    allowed: list[Flag]             # missing, but listed as not being a claim of our own


def check_text(text: str, evidence: dict[str, list[Evidence]], file: str = "<text>",
               known: frozenset[str] = frozenset()) -> Found:
    """Sort every gene claim whose section never mentions controls. ``known`` are the gene symbols to recognise
    when there is no evidence about them; without it nothing is reported as not checked."""
    lines, found = text.split("\n"), Found([], [], [], [])
    for heading, start, end in sections(lines):
        if ADDRESSED.search("\n".join(lines[start:end])):
            continue
        seen = set()
        for number in range(start, end):
            if not CLAIM.search(lines[number]):
                continue
            for symbol in sorted(set(SYMBOL.findall(lines[number])) - seen):
                values = evidence.get(symbol, [])
                same = next((e for e in values if e.also_in_controls), None)
                lipedema_only = next((e for e in values if e.lipedema_p <= SIGNIFICANT), None)
                if not values and symbol not in known:
                    continue                # not a gene
                seen.add(symbol)
                place = (file, number + 1, symbol, heading)
                if same:
                    found.missing.append(Flag(*place, same))
                elif lipedema_only:
                    found.undecided.append(Flag(*place, lipedema_only))
                elif not values:
                    found.not_checked.append(Flag(*place, None))
    return found


def check_tree(root: str | os.PathLike, evidence: dict[str, list[Evidence]],
               allowed: dict[tuple[str, str], str] | None = None, skip: Iterable[str] = (),
               known: frozenset[str] = frozenset()) -> Found:
    """Check every ``.md`` file under ``root``, hidden folders aside. ``allowed`` applies to all three lists."""
    root, skip, allowed = Path(root), set(skip), allowed or {}
    total = Found([], [], [], [])
    files = [root] if root.is_file() else sorted(
        p for p in root.rglob("*.md")
        if not any(part.startswith(".") or part == "node_modules" for part in p.relative_to(root).parts[:-1]))
    for path in files:
        name = path.name if root.is_file() else path.relative_to(root).as_posix()
        if name in skip:
            continue
        found = check_text(path.read_text(encoding="utf-8"), evidence, name, known)
        for kind in ("missing", "undecided", "not_checked"):
            for flag in getattr(found, kind):
                (total.allowed if (name, flag.symbol) in allowed else getattr(total, kind)).append(flag)
    return total


def known_genes() -> frozenset[str]:
    """Every current gene symbol, from the package's frozen table."""
    with gzip.open(Path(__file__).with_name("data") / "gene_map.csv.gz", "rt", encoding="utf-8", newline="") as handle:
        return frozenset(row["symbol"] for row in csv.DictReader(handle))


def describe(found: Found) -> str:
    """The result in words: what is incomplete, why, and how to fix it."""
    parts = []
    for title, flags in (("INCOMPLETE: the control result is missing", found.missing),
                         ("UNDECIDED: the data cannot settle this claim", found.undecided),
                         ("COULD NOT BE CHECKED: no control value", found.not_checked)):
        if flags:
            parts.append(f"{title}\n" + "\n".join(str(f) for f in flags))
    parts.append(f"{len(found.missing)} claim(s) missing the control result, {len(found.undecided)} undecided, "
                 f"{len(found.not_checked)} could not be checked, {len(found.allowed)} allowlisted.")
    return "\n\n".join(parts)
