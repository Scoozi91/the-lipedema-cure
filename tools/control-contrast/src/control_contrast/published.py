"""Recompute the depot numbers already printed in this repository, and compare.

The repository's findings pages were written before this package existed, with
slightly different recipes. This module follows those recipes, not the
package's own, because its job is to answer one question: does the printed
number come out of the public data? ``claims.toml`` holds each printed number,
the sentence it is printed in, and the file that sentence is in.
"""
from __future__ import annotations

import itertools
import tomllib
from importlib import resources
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as st

from . import composition, genes, qc, stats
from .checks import attempt
from .datasets import describe, fetch, load

# The findings pages joined GSE143448 on the symbols in NCBI's 2020 annotation. The package itself
# joins on GeneID, which keeps a few renamed genes that the symbol join lost.
ANNOTATION = ("https://ftp.ncbi.nlm.nih.gov/geo/rnaseq_counts/annot/Human.GRCh38.p13.annot.tsv.gz",
              "a0b6ff49b0851334c709edbd52ae9c80ae998d66d9a30185de364ffb4a59efea")
PANELS = {
    "myeloid": ["PTPRC", "CD68", "CSF1R", "AIF1", "ITGAM", "TYROBP", "FCER1G"],
    "endothelial": ["PECAM1", "CDH5", "VWF", "CLDN5", "EGFL7"],
    "fibroblast": ["COL1A1", "COL1A2", "PDGFRB", "DCN", "LUM", "FBN1"],
    "proliferation": ["MKI67", "TOP2A", "CCNB1", "BUB1", "PLK1"],
}


def _raw(dataset: str) -> list[pd.DataFrame]:
    return [pd.read_csv(fetch(f.url, f.sha256), sep="\t", index_col=0) for f in describe(dataset).files]


def _ensembl_symbols(index: pd.Index) -> np.ndarray:
    ids = genes.to_gene_ids(index, "ensembl")
    return ids.map(genes.gene_map()["symbol"]).to_numpy(dtype=object)


def _paired(d: np.ndarray, index, prefix: str) -> pd.DataFrame:
    p = st.ttest_1samp(d, 0, axis=1).pvalue
    return pd.DataFrame({f"{prefix}lfc": d.mean(axis=1), f"{prefix}p": p,
                         f"{prefix}fdr": stats.fdr(np.nan_to_num(p, nan=1.0))}, index=index)


def _by_symbol(table: pd.DataFrame, symbols) -> pd.DataFrame:
    table = table.assign(symbol=symbols).dropna(subset=["symbol"])
    return table.drop_duplicates("symbol").set_index("symbol")


def _agreement(joined: pd.DataFrame, out: dict, prefix: str) -> None:
    sig = joined[joined["fdr"] < 0.05]
    out[f"{prefix}.genes"] = len(sig)
    out[f"{prefix}.r_all"] = np.corrcoef(joined["lfc"], joined["c_lfc"])[0, 1]
    out[f"{prefix}.r"] = np.corrcoef(sig["lfc"], sig["c_lfc"])[0, 1]
    out[f"{prefix}.same_direction_pct"] = 100 * ((sig["lfc"] > 0) == (sig["c_lfc"] > 0)).mean()


def compute() -> dict[str, float]:
    """Every checked number, by key."""
    return _compute()[0]


def _compute() -> tuple[dict[str, float], list]:
    """The numbers, and a reason and fix for every part that could not be computed (a failed download, say)."""
    out: dict[str, float] = {}
    gaps = []

    def part(name, action):
        value, gap = attempt(name, action)
        if gap:
            gaps.append(gap)
        return value

    lipedema = part("lipedema arm, GSE274137", lambda: _lipedema_alone(out))
    if lipedema:
        controls = part("isolated fat cells, GSE143448", lambda: _adipocyte_controls(lipedema, out))
        part("stem cells, GSE193812", lambda: _stem_cell_controls(lipedema, out))
        if controls is not None:
            part("candidate list", lambda: _candidate_list(lipedema, controls, out))
        part("composition, GSE274137", lambda: _composition_adjusted(out))
    part("whole tissue, PRJNA940039", lambda: _whole_tissue(out))
    return {k: float(v) for k, v in out.items()}, gaps


def _lipedema_alone(out: dict) -> dict:
    counts = _raw("GSE274137")[0]
    counts.columns = [c.replace("_Human_", "_").replace("_fat", "") for c in counts.columns]
    scaled = stats.cpm(counts)
    level = np.log2(scaled + 1)[(scaled > 1).sum(axis=1) >= 10]
    out["GSE274137.genes_kept"] = len(level)
    women = sorted({c[:6] for c in counts if "Pre" in c})
    symbols = _ensembl_symbols(level.index)
    for when in ("Pre", "Post"):
        have = [w for w in women if f"{w}{when}_femoral" in level and f"{w}{when}_abdominal" in level]
        d = (level[[f"{w}{when}_femoral" for w in have]].to_numpy()
             - level[[f"{w}{when}_abdominal" for w in have]].to_numpy())
        result = _paired(d, level.index, "")
        sig = result["fdr"] < 0.05
        out[f"GSE274137.{when}.fdr05"] = sig.sum()
        out[f"GSE274137.{when}.up"] = (sig & (result["lfc"] > 0)).sum()
        out[f"GSE274137.{when}.down"] = (sig & (result["lfc"] < 0)).sum()
        if when == "Pre":
            keep = {"level": level, "symbols": symbols, "women": have, "d": d,
                    "table": _by_symbol(result.sort_values("p", kind="stable"),
                                        pd.Series(symbols, level.index).reindex(
                                            result.sort_values("p", kind="stable").index).to_numpy())}
    return keep


def _adipocyte_controls(lipedema: dict, out: dict) -> pd.DataFrame:
    counts = _raw("GSE143448")[0]
    sheet = describe("GSE143448").samples
    names = pd.read_csv(fetch(*ANNOTATION), sep="\t", index_col="GeneID", usecols=["GeneID", "Symbol"])["Symbol"]
    first = None
    for tag, drop in (("all", ""), ("without_Sub9", "Sub9")):
        mine = sheet[sheet["subject"] != drop]
        leg = mine.index[mine["depot"] == "leg"]
        abdomen = [mine.index[(mine["depot"] == "abdomen") & (mine["subject"] == mine.at[i, "subject"])][0] for i in leg]
        scaled = stats.cpm(counts)
        keep = ((scaled[abdomen] > 1).sum(axis=1) >= 3) | ((scaled[leg] > 1).sum(axis=1) >= 3)
        level = np.log2(scaled[keep] + 1)
        table = _by_symbol(_paired(level[leg].to_numpy() - level[abdomen].to_numpy(), level.index, "c_"),
                           names.reindex(level.index).to_numpy())
        joined = lipedema["table"].join(table, how="inner")
        _agreement(joined, out, f"GSE143448.{tag}")
        if first is None:
            first = joined
    for gene in ("CYP19A1", "GREB1", "ESR1", "AKR1C1", "AKR1C2", "PIK3CG", "VEGFC", "FLT4", "CD163", "ANGPTL8",
                 "COL5A1", "SCN7A", "HPSE", "HAS2", "HS3ST2", "CCN2"):
        out[f"gene.{gene}.lipedema"] = first.at[gene, "lfc"]
        out[f"gene.{gene}.control"] = first.at[gene, "c_lfc"]
        out[f"gene.{gene}.control_p"] = first.at[gene, "c_p"]
    for dropped in (("LIP-12",), ("LIP-11", "LIP-12")):
        cols = [i for i, w in enumerate(lipedema["women"]) if w not in dropped]
        again = _by_symbol(_paired(lipedema["d"][:, cols], lipedema["level"].index, ""), lipedema["symbols"])
        _agreement(again.join(first[["c_lfc"]], how="inner"), out, "GSE143448.without_" + "_".join(dropped))
    return first


def _stem_cell_controls(lipedema: dict, out: dict) -> None:
    abdomen, leg = _raw("GSE193812")
    women = [c for c in abdomen if c.startswith("Ctr")]
    common = abdomen.index.intersection(leg.index)
    a, b = (stats.cpm(x.loc[common, women]) for x in (abdomen, leg))
    keep = ((a > 1).sum(axis=1) >= 2) | ((b > 1).sum(axis=1) >= 2)
    table = _paired((np.log2(b + 1) - np.log2(a + 1))[keep].to_numpy(), common[keep], "c_")
    joined = lipedema["table"].join(table, how="inner")
    _agreement(joined, out, "GSE193812")
    for gene in ("CYP19A1", "GREB1", "ESR1"):
        out[f"stem.{gene}.control"] = joined.at[gene, "c_lfc"]


def _candidate_list(lipedema: dict, joined: pd.DataFrame, out: dict) -> None:
    sig = joined[joined["fdr"] < 0.05]
    flat = sig[(sig["c_p"] > 0.1) | (np.sign(sig["lfc"]) != np.sign(sig["c_lfc"]))]
    top = (flat["lfc"] - flat["c_lfc"]).sort_values(ascending=False).index[:40]
    counts = _raw("GSE274137")[0]
    level = np.log2(stats.cpm(counts) + 1).assign(symbol=_ensembl_symbols(counts.index))
    level = level.dropna(subset=["symbol"]).drop_duplicates("symbol").set_index("symbol")
    shift = pd.DataFrame({w: level[f"{w}Pre_Human_femoral_fat"] - level[f"{w}Pre_Human_abdominal_fat"]
                          for w in lipedema["women"]})
    panels = {k: shift.loc[[g for g in v if g in shift.index]].mean(axis=0) for k, v in PANELS.items()}
    r = pd.DataFrame({k: {g: np.corrcoef(shift.loc[g], s)[0, 1] for g in top} for k, s in panels.items()})
    out["candidates.tracking_any_panel"] = (r.abs() > 0.5).any(axis=1).sum()
    out["candidates.tracking_myeloid"] = (r["myeloid"].abs() > 0.5).sum()
    out["candidates.PRG4.myeloid_r"] = r.at["PRG4", "myeloid"]
    out["candidates.HS3ST2.myeloid_r"] = r.at["HS3ST2", "myeloid"]


def _symbol_counts(counts: pd.DataFrame) -> pd.DataFrame:
    return counts.groupby(pd.Series(_ensembl_symbols(counts.index), counts.index)).sum()


def _composition_adjusted(out: dict) -> None:
    counts = _symbol_counts(_raw("GSE274137")[0])
    counts = counts[[c for c in counts if "Pre" in c]]
    women = sorted({c[:6] for c in counts})
    leg, abdomen = ([f"{w}Pre_Human_{d}_fat" for w in women] for d in ("femoral", "abdominal"))
    scaled = stats.cpm(counts)
    cells = composition.fractions(counts, composition.reference("symbol"))
    for cell in ("adipocyte", "myeloid", "endothelial"):
        out[f"composition.{cell}_shift_pct"] = 100 * (cells.loc[leg, cell].to_numpy() - cells.loc[abdomen, cell].to_numpy()).mean()
    x = np.column_stack([np.ones(len(women)), cells.loc[leg, composition.COVARIATES].to_numpy()
                         - cells.loc[abdomen, composition.COVARIATES].to_numpy()])
    d = (np.log2(scaled.loc["CD248", leg].to_numpy() + 1) - np.log2(scaled.loc["CD248", abdomen].to_numpy() + 1))
    xtx = np.linalg.inv(x.T @ x)
    beta = xtx @ x.T @ d
    df = len(d) - x.shape[1]
    se = np.sqrt(((d - x @ beta) ** 2).sum() / df * xtx[0, 0])
    out["CD248.p"] = st.ttest_1samp(d, 0).pvalue
    out["CD248.adjusted_p"] = 2 * st.t.sf(abs(beta[0] / se), df)
    out["CD248.attenuation_pct"] = 100 * (1 - abs(beta[0]) / abs(d.mean()))


def _whole_tissue(out: dict) -> None:
    cohort = load("PRJNA940039")
    sheet = cohort.samples
    level = stats.log_cpm(cohort.counts, 6)
    level.index = genes.symbols(level.index).to_numpy()
    lib = {(r.subject, r.depot): i for i, r in sheet.iterrows()}
    women = cohort.dataset.pairs("lipedema") + cohort.dataset.pairs("control")
    lip = np.array([w in cohort.dataset.pairs("lipedema") for w in women])
    leg, abdomen = [lib[w, "leg"] for w in women], [lib[w, "abdomen"] for w in women]
    d = level[leg].to_numpy() - level[abdomen].to_numpy()
    out["PRJNA940039.genes"] = len(level)
    test = stats.relabelling_test(d, lip)
    out["T1.genes_p01"], out["T1.null_median"], out["T1.p"] = test["genes_p01"], test["null_median"], test["p"]
    difference = stats.two_arms(d, lip)
    difference.index = level.index
    out["T1.fdr05"] = (stats.fdr(difference["p"]) < 0.05).sum()
    out["depot_lipedema.fdr05"] = (stats.fdr(stats.one_arm(d[:, lip])["p"]) < 0.05).sum()
    out["depot_control.fdr05"] = (stats.fdr(stats.one_arm(d[:, ~lip])["p"]) < 0.05).sum()
    shift = pd.DataFrame({"lipedema": d[:, lip].mean(axis=1), "control": d[:, ~lip].mean(axis=1)}, index=level.index)
    for gene in ("CYP19A1", "GREB1", "CACNA2D1", "PIK3CG", "VEGFC", "HPSE", "HAS2", "HS3ST2", "PRG4"):
        out[f"T4.{gene}.lipedema"], out[f"T4.{gene}.control"] = shift.loc[gene]
        for column, key in (("log2FC", "difference"), ("ci_low", "low"), ("ci_high", "high")):
            out[f"T4.{gene}.{key}"] = difference.at[gene, column]

    other = _symbol_counts(_raw("GSE274137")[0])
    other_level = stats.log_cpm(other, 10)
    patients = sorted({c[:6] for c in other if "Pre" in c})
    dg = (other_level[[f"{w}Pre_Human_femoral_fat" for w in patients]].to_numpy()
          - other_level[[f"{w}Pre_Human_abdominal_fat" for w in patients]].to_numpy())
    effect = stats.one_arm(dg)
    effect.index = other_level.index
    effect["fdr"] = stats.fdr(effect["p"])
    both = effect.index.intersection(level.index)
    sig = both[(effect.loc[both, "fdr"] < 0.05).to_numpy()]
    x, block = effect.loc[sig, "log2FC"].to_numpy(), pd.DataFrame(d, level.index).loc[sig].to_numpy()
    resampled = [np.corrcoef(x, block[:, list(s)].mean(axis=1))[0, 1]
                 for s in itertools.combinations(np.where(lip)[0], int((~lip).sum()))]
    out["T3.r_control"] = np.corrcoef(x, block[:, ~lip].mean(axis=1))[0, 1]
    out["T3.r_lipedema"] = np.median(resampled)
    out["T3.r_lipedema_low"], out["T3.r_lipedema_high"] = np.quantile(resampled, [0.025, 0.975])

    blood = qc.blood(cohort.counts)
    for depot in ("leg", "abdomen"):
        mine = sheet[sheet["depot"] == depot]
        a, b = (blood[mine.index[mine["arm"] == arm]] for arm in ("control", "lipedema"))
        out[f"blood.{depot}.fold"] = 2 ** (a.mean() - b.mean())
        out[f"blood.{depot}.p"] = st.ttest_ind(a, b).pvalue


def claims() -> list[dict]:
    """The printed numbers: ``key``, ``value``, ``decimals``, ``file`` and ``quote``."""
    text = (Path(str(resources.files(__package__))) / "claims.toml").read_text(encoding="utf-8")
    return tomllib.loads(text)["claim"]


def check() -> pd.DataFrame:
    """One row per printed number. ``state`` is ``ok`` (reproduces as printed), ``problem`` (does not) or
    ``not_checked`` (could not be recomputed); the last two carry ``why`` and ``fix``."""
    computed, gaps = _compute()
    rows = []
    for c in claims():
        value = computed.get(c["key"], np.nan)
        state, why, fix = "ok", "", ""
        if np.isnan(value):
            state = "not_checked"
            why = " ".join(f"{g.check}: {g.why}" for g in gaps) or "The package does not compute this number."
            fix = " ".join(dict.fromkeys(g.fix for g in gaps)) or "Correct its key in claims.toml."
        elif abs(value - c["value"]) > 10.0 ** -c["decimals"] / 2 + 1e-9:
            state = "problem"
            why = f"The page prints {c['value']}, and the data give {value:.5g}."
            fix = f"Correct {c['file']} and claims.toml, and record the change in SYNTHESIS.md section 11."
        rows.append({"key": c["key"], "printed": c["value"], "recomputed": value, "decimals": c["decimals"],
                     "state": state, "why": why, "fix": fix, "file": c["file"], "quote": c["quote"]})
    return pd.DataFrame(rows)
