"""Gene identity. Everything is matched on NCBI GeneID, never on the symbol.

Symbols are renamed and reused; GeneIDs are not. The map is a frozen copy of
NCBI's gene table (see ``rebuild/make_gene_map.py``) so results do not drift.
"""
from __future__ import annotations

from functools import lru_cache
from importlib import resources

import pandas as pd

from .errors import DatasetError

HBB, HBA1, HBA2 = 3043, 3039, 3040
HOXA5, HOXC10 = 3202, 3226
XIST, RPS4Y1 = 7503, 6192


@lru_cache(maxsize=1)
def gene_map() -> pd.DataFrame:
    """GeneID-indexed table of ``symbol``, ``ensembl`` and ``synonyms``."""
    with resources.as_file(resources.files(__package__) / "data" / "gene_map.csv.gz") as path:
        return pd.read_csv(path, dtype={"gene_id": int}, keep_default_na=False).set_index("gene_id")


@lru_cache(maxsize=3)
def _lookup(kind: str) -> dict[str, int]:
    table, out = gene_map(), {}
    if kind == "ensembl":
        for gene, ids in table["ensembl"].items():
            for name in filter(None, ids.split("|")):
                out.setdefault(name, gene)
        return out
    symbols = table["symbol"]
    unique = symbols[~symbols.duplicated(keep=False)]
    seen: dict[str, set[int]] = {}
    for gene, names in table["synonyms"].items():
        for name in filter(None, names.split("|")):
            seen.setdefault(name, set()).add(gene)
    out = {name: next(iter(ids)) for name, ids in seen.items() if len(ids) == 1}
    for name in symbols[symbols.duplicated(keep=False)]:
        out.pop(name, None)                       # ambiguous: never guess
    out.update({name: gene for gene, name in unique.items()})
    return out


def to_gene_ids(names: pd.Index, kind: str) -> pd.Series:
    """GeneID for each name, or <NA> where there is no unambiguous one."""
    text = pd.Series(names.astype(str), index=range(len(names)))
    if kind == "entrez":
        return pd.to_numeric(text, errors="coerce").astype("Int64")
    if kind == "ensembl":
        return text.str.replace(r"\.\d+$", "", regex=True).map(_lookup("ensembl")).astype("Int64")
    if kind == "symbol":
        return text.map(_lookup("symbol")).astype("Int64")
    raise DatasetError(f"gene_id must be 'entrez', 'ensembl' or 'symbol', not {kind!r}")


def collapse(table: pd.DataFrame, kind: str) -> pd.DataFrame:
    """Sum rows that are the same gene; drop rows with no GeneID."""
    ids = to_gene_ids(table.index, kind)
    known = ids.notna().to_numpy()
    if known.sum() < 1000:
        raise DatasetError(f"only {known.sum()} of {len(ids)} rows matched a gene as {kind!r} identifiers; "
                           "check gene_id in the dataset description")
    out = table.loc[known].groupby(ids[known].astype(int).to_numpy()).sum()
    out.index.name = "gene_id"
    return out


def symbols(gene_ids) -> pd.Series:
    """Current symbol for each GeneID (``GeneID:123`` for withdrawn ones)."""
    index = pd.Index(gene_ids, name="gene_id")
    found = gene_map()["symbol"].reindex(index)
    return found.where(found.notna(), [f"GeneID:{g}" for g in index])


def resolve(name: str) -> int:
    """One symbol, old symbol, Ensembl ID or GeneID to a GeneID."""
    for kind in ("symbol", "ensembl", "entrez"):
        value = to_gene_ids(pd.Index([str(name)]), kind).iloc[0]
        if not pd.isna(value):
            return int(value)
    raise DatasetError(f"{name!r} is not a human gene symbol, Ensembl ID or GeneID that maps to one gene",
                       "Check the spelling, or give the NCBI GeneID.")
