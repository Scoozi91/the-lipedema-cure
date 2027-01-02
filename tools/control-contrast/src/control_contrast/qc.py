"""Checks on the samples themselves, run before any gene is tested."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from . import genes
from .datasets import Cohort
from .errors import DepotLabelError
from .stats import cpm

LOW_DEPTH = 0.5          # a library below this share of its cohort's median is flagged
MALE_PRESENT = 5.0       # CPM of RPS4Y1. In the shipped data no woman's sample reaches 1
XIST_PRESENT = 1.0       # CPM of XIST. In the shipped data every woman's sample is above 30


def blood(counts: pd.DataFrame) -> pd.Series:
    """log2(CPM + 1) of the three adult haemoglobin genes: how much blood is in the sample.

    Missing, not zero, when the table lacks all three or has no reads of them in any library: even clean fat holds some
    blood, so that means they were removed.
    """
    use = [g for g in (genes.HBB, genes.HBA1, genes.HBA2) if g in counts.index]
    if counts.reindex(use).to_numpy().sum() == 0:
        return pd.Series(np.nan, counts.columns)
    return np.log2(cpm(counts).reindex(use).sum(axis=0) + 1)


def library_checks(cohort: Cohort, arm: str) -> pd.DataFrame:
    """One row per library: depth, blood, sex genes, positional genes and plain-language flags."""
    sheet = cohort.samples[cohort.samples["arm"] == arm]
    counts = cohort.counts[sheet.index]
    scaled = cpm(counts)
    out = sheet[["subject", "arm", "depot"]].copy()
    out.insert(0, "dataset", cohort.dataset.id)
    out["million_counts"] = counts.sum(axis=0) / 1e6
    out["genes_over_1cpm"] = (scaled > 1).sum(axis=0)
    out["haemoglobin_cpm"] = scaled.reindex([genes.HBB, genes.HBA1, genes.HBA2]).sum(axis=0)
    for name, gene in (("HOXA5", genes.HOXA5), ("HOXC10", genes.HOXC10), ("XIST", genes.XIST), ("RPS4Y1", genes.RPS4Y1)):
        out[f"{name}_cpm"] = scaled.loc[gene] if gene in scaled.index else np.nan
    for name in cohort.dataset.covariates:
        out[name] = sheet[name]
    flags = pd.Series("", index=out.index)
    median = out["million_counts"].median()
    flags[out["million_counts"] < LOW_DEPTH * median] += f"low depth (cohort median {median:.1f}M); "
    flags[out["RPS4Y1_cpm"] > MALE_PRESENT] += "expresses male genes; "
    for subject in label_failures(cohort, arm):
        flags[out["subject"] == subject] += "positional genes disagree with the depot labels; "
    out["warnings"] = flags.str.removesuffix("; ")
    return out


def _label_directions(cohort: Cohort, arm: str) -> pd.DataFrame:
    """Leg minus abdomen, in log2 CPM, for the two positional genes."""
    sheet = cohort.samples[cohort.samples["arm"] == arm]
    pairs = cohort.dataset.pairs(arm)
    lib = {(r.subject, r.depot): i for i, r in sheet.iterrows()}
    level = np.log2(cpm(cohort.counts[sheet.index]) + 1)
    return pd.DataFrame({
        name: [level.at[gene, lib[s, "leg"]] - level.at[gene, lib[s, "abdomen"]] for s in pairs]
        for name, gene in (("HOXA5", genes.HOXA5), ("HOXC10", genes.HOXC10)) if gene in level.index
    }, index=pairs)


def label_failures(cohort: Cohort, arm: str) -> list[str]:
    """Women whose leg sample does not have lower HOXA5 and higher HOXC10 than her abdominal one."""
    d = _label_directions(cohort, arm)
    bad = pd.Series(False, index=d.index)
    if "HOXA5" in d:
        bad |= d["HOXA5"] >= 0
    if "HOXC10" in d:
        bad |= d["HOXC10"] <= 0
    return list(d.index[bad])


def require_depot_labels(cohort: Cohort, arm: str) -> None:
    """Refuse an arm in which most pairs contradict their own labels."""
    pairs, bad = cohort.dataset.pairs(arm), label_failures(cohort, arm)
    if len(bad) * 2 > len(pairs):
        raise DepotLabelError(
            f"{cohort.dataset.id}, {arm} arm: in {len(bad)} of {len(pairs)} women the leg sample does not show "
            "lower HOXA5 and higher HOXC10 than the abdominal sample. Those two genes mark body position in "
            "everyone, so the leg and abdomen labels are probably swapped, or the sites are not what they say.")


def arm_imbalance(case: Cohort, control: Cohort) -> pd.DataFrame:
    """Does a known contaminant differ between the arms? Only meaningful within one study."""
    rows = []
    sheet, other = case.samples[case.samples["arm"] == "lipedema"], control.samples[control.samples["arm"] == "control"]
    measures = {"blood (haemoglobin)": (blood(case.counts), blood(control.counts))}
    for name in case.dataset.covariates:
        if name in control.dataset.covariates:
            measures[name] = tuple(np.log2(c.samples[name].astype(float) + 1) for c in (case, control))
    for name, (a, b) in measures.items():
        for depot in ("leg", "abdomen"):
            x = a[sheet.index[sheet["depot"] == depot]]
            y = b[other.index[other["depot"] == depot]]
            test = stats.ttest_ind(x, y, equal_var=False)
            rows.append({"measure": name, "depot": depot, "n_lipedema": len(x), "n_control": len(y),
                         "log2_ratio_lipedema_to_control": x.mean() - y.mean(), "p": test.pvalue})
    return pd.DataFrame(rows)
