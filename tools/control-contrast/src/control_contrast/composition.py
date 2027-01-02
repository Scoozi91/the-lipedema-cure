"""Cell composition: estimated from expression, never measured.

Each library is written as a non-negative mixture of 14 adipose cell types
(Emont 2022, GSE176171, subcutaneous cells only). The estimates are good enough
to ask "does this difference survive once cell content is allowed for?" They are
not cell counts and must not be quoted as such.
"""
from __future__ import annotations

from functools import lru_cache
from importlib import resources

import numpy as np
import pandas as pd
from scipy import optimize

from . import genes
from .errors import DatasetError
from .stats import cpm

COVARIATES = ["adipocyte", "myeloid"]
MYELOID = ["macrophage", "monocyte", "dendritic_cell", "neutrophil"]
MARKERS_PER_TYPE = 50
MIN_MARKER_CPM = 20.0


@lru_cache(maxsize=2)
def reference(index: str = "gene_id") -> pd.DataFrame:
    """Mean expression (CPM) of each cell type, by ``gene_id`` or original ``symbol``."""
    with resources.as_file(resources.files(__package__) / "data" / "adipose_reference.csv.gz") as path:
        table = pd.read_csv(path, index_col=0, keep_default_na=False)
    return table if index == "symbol" else genes.collapse(table, "symbol")


def marker_genes(ref: pd.DataFrame) -> pd.Index:
    """The genes each cell type expresses furthest above the mean of the others."""
    chosen: set = set()
    for cell in ref.columns:
        score = (ref[cell] + 1) / (ref.drop(columns=[cell]).mean(axis=1) + 1)
        chosen |= set(score[ref[cell] >= MIN_MARKER_CPM].sort_values(ascending=False, kind="stable")
                      .head(MARKERS_PER_TYPE).index)
    return pd.Index(sorted(chosen))


@lru_cache(maxsize=1)
def default_markers() -> pd.Index:
    """Markers as GeneIDs. Chosen once from the whole reference, so the set does
    not depend on which dataset is being analysed."""
    ids = genes.to_gene_ids(marker_genes(reference("symbol")), "symbol").dropna().astype(int)
    return pd.Index(sorted(set(ids)))


def fractions(counts: pd.DataFrame, ref: pd.DataFrame | None = None,
              markers: pd.Index | None = None) -> pd.DataFrame:
    """Estimated cell-type shares, one row per library, plus the ``myeloid`` total."""
    if ref is None:
        ref, markers = reference(), default_markers() if markers is None else markers
    elif markers is None:
        markers = marker_genes(ref)
    use = markers.intersection(counts.index).intersection(ref.index)
    if len(use) < 200:
        raise DatasetError(f"only {len(use)} cell-type marker genes are present; composition cannot be estimated")
    a = ref.loc[use].to_numpy()
    a = a / np.linalg.norm(a, axis=0, keepdims=True)
    scaled = cpm(counts).loc[use]
    out = {}
    for library in scaled.columns:
        b = scaled[library].to_numpy()
        x, _ = optimize.nnls(a, b / np.linalg.norm(b))
        out[library] = x / x.sum()
    table = pd.DataFrame(out, index=ref.columns).T
    table["myeloid"] = table[MYELOID].sum(axis=1)
    return table
