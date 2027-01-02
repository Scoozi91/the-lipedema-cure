"""Invented cohorts with a known answer, written to disk the way a user would write them."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from control_contrast import composition, genes

HERE = Path(__file__).parent


@dataclass
class Recipe:
    """What to build. ``effects`` maps symbol -> (shift in control women, extra shift in lipedema), in log2."""

    case: int = 9
    control: int = 9
    effects: dict = field(default_factory=dict)
    myeloid_extra: float = 0.0      # extra leg myeloid share in lipedema women
    noise: float = 0.15
    swap_labels: bool = False
    seed: int = 1
    depth: float = 2e7


def build(recipe: Recipe) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(counts, sample sheet). Libraries are mixtures of the reference cell types, plus the asked-for effects."""
    rng = np.random.default_rng(recipe.seed)
    ref = composition.reference()
    ref = ref[ref.max(axis=1) > 3]
    depot_effect = pd.Series(rng.normal(0, 0.4, len(ref)) * (rng.random(len(ref)) < 0.15), ref.index)
    markers = composition.default_markers().intersection(ref.index)
    depot_effect[markers] = 0.0
    wanted = {genes.resolve(k): v for k, v in recipe.effects.items()}
    level = {genes.HOXA5: (60, -2.0), genes.HOXC10: (4, 3.0), genes.XIST: (80, 0.0)}
    everything = ref.index.union(list(wanted)).union(list(level))
    base = ref.reindex(everything).fillna(0.0)
    depot_effect = depot_effect.reindex(everything).fillna(0.0)
    counts, rows = {}, []
    for w in range(recipe.case + recipe.control):
        lipedema = w < recipe.case
        woman = rng.normal(0, 0.3, len(everything))
        own = rng.normal(0, 0.03)
        for depot in ("abdomen", "leg"):
            leg = depot == "leg"
            mye = 0.15 + own + rng.normal(0, 0.01) + (recipe.myeloid_extra if leg and lipedema else 0)
            share = pd.Series({"adipocyte": 0.55, "ASPC": 0.15, "endothelial": 0.15, "macrophage": mye})
            share = share.reindex(ref.columns).fillna(0)
            mix = base.to_numpy() @ (share / share.sum()).to_numpy()
            for gene, (cpm, shift) in level.items():
                mix[everything.get_loc(gene)] = cpm * 2 ** (shift * leg)
            log = woman + rng.normal(0, recipe.noise, len(everything)) + leg * depot_effect.to_numpy()
            for gene, (everyone, extra) in wanted.items():
                at = everything.get_loc(gene)
                mix[at] = max(mix[at], 20.0)
                log[at] += leg * (everyone + extra * lipedema) - depot_effect[gene] * leg
            mean = mix * 2 ** log
            mean *= recipe.depth * rng.uniform(0.8, 1.25) / mean.sum()
            name = f"W{w:02d}_{depot}"
            counts[name] = rng.poisson(mean)
            shown = {"leg": "abdomen", "abdomen": "leg"}[depot] if recipe.swap_labels else depot
            rows.append((name, f"W{w:02d}", "lipedema" if lipedema else "control", shown))
    return (pd.DataFrame(counts, index=pd.Index(everything, name="gene_id")),
            pd.DataFrame(rows, columns=["library", "subject", "arm", "depot"]))


def write_dataset(folder: Path, name: str, counts: pd.DataFrame, sheet: pd.DataFrame, **fields) -> Path:
    """Write the three files a dataset consists of; return the description's path."""
    folder.mkdir(parents=True, exist_ok=True)
    counts.to_csv(folder / f"{name}.counts.csv")
    sheet.to_csv(folder / f"{name}.samples.csv", index=False)
    has_control = (sheet["arm"] == "control").any()
    described = {"id": name, "title": "Invented", "citation": "None: simulated", "url": "https://example.org",
                 "material": "whole_tissue", "leg_site": "thigh",
                 "control_basis": "diagnosis" if has_control else "none", "gene_id": "entrez",
                 "samples": f"{name}.samples.csv"} | fields
    lines = [f"{k} = {json.dumps(v)}" for k, v in described.items() if v is not None]
    path = folder / f"{name}.toml"
    path.write_text("\n".join(lines) + f'\n\n[[file]]\npath = "{name}.counts.csv"\n', encoding="utf-8")
    return path


@pytest.fixture
def make(tmp_path):
    """``make(name, arms=..., fields=..., **recipe)`` builds a dataset and returns its path."""
    def _make(name="INVENTED", arms=("lipedema", "control"), fields=None, **recipe):
        counts, sheet = build(Recipe(**recipe))
        sheet = sheet[sheet["arm"].isin(arms)]
        return write_dataset(tmp_path, name, counts[sheet["library"]], sheet, **(fields or {}))
    return _make


@pytest.fixture(scope="session")
def prose_fixture():
    return lambda name: (HERE / "prose" / f"{name}.txt").read_text(encoding="utf-8")
