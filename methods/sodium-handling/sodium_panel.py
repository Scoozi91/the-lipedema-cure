#!/usr/bin/env python3
"""Is there a sodium-handling or osmotic-response programme in the affected depot?

The strongest imaging finding in lipedema is regionally elevated tissue sodium
(Crescenzi 2018 PMID 29280322; 2020 PMID 32270924). The strongest mechanistic
story for how a tissue holds sodium is the macrophage TonEBP/NFAT5 -> VEGF-C
axis (Machnik 2009 PMID 19412173; Wiig 2013 PMID 23722907), with
glycosaminoglycan polymerisation as the proposed store (Titze 2004 PMID
14975935).

This script asks whether any of that is visible as transcription in the only
paired-depot lipedema dataset that exists (GSE274137: 9 women, affected femoral
vs spared abdominal subcutaneous adipose, before and after ~9% weight loss).

The gene panel is pre-specified in PANEL below and was fixed before the model
was fitted. Statistics follow methods/depot-paired/depot_paired.py exactly:
CPM filter, log2, paired t-test per timepoint, Benjamini-Hochberg across all
genes that pass the filter (not across the panel). Panel members are then read
out of the genome-wide result, so the FDR column is the genome-wide one.

Two caveats that belong with every number this prints:

1. **Composition.** Femoral samples in this dataset carry ~8.1 percentage points
   more myeloid content than each woman's own abdominal sample
   (data-processed/depot-surfaceome/). Any gene a macrophage makes can therefore
   look depot-differential for reasons of tissue composition. The myeloid rows in
   this panel are marked, and should be read as composition until shown otherwise.
2. **Direction of inference.** Absence of a transcriptional difference does not
   mean absence of a sodium difference: sodium can be held on matrix laid down
   earlier, and a store is not a synthesis programme.

Outputs: data-processed/sodium-handling/sodium_panel.csv

Usage:
    bash data-raw/fetch_geo.sh raw
    python3 -I methods/sodium-handling/sodium_panel.py
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get("RAW_DIR", os.path.join(ROOT, "raw"))
OUT = os.environ.get("OUT_DIR", os.path.join(ROOT, "data-processed", "sodium-handling"))

# --- the pre-specified panel -------------------------------------------------
PANEL = {
    "osmotic sensing / TonEBP target": [
        "NFAT5", "SLC5A3", "AKR1B1", "SLC6A6", "HSPA4L",
        "AQP1", "AQP3", "AQP7", "AQP9",
    ],
    "VEGF-C / lymphatic arm": [
        "VEGFC", "VEGFD", "FIGF", "FLT4", "PDPN", "PROX1", "LYVE1", "NR2F2",
        "VEGFA", "KDR",
    ],
    "sodium transport / mineralocorticoid": [
        "SCN7A", "SLC12A2", "SLC12A1", "SCNN1A", "SCNN1B", "SCNN1G",
        "ATP1A1", "ATP1A2", "ATP1B1", "SGK1", "NR3C2", "HSD11B2",
        "SLC9A1", "SLC8A1", "WNK1", "STK39",
    ],
    "glycosaminoglycan synthesis / core proteoglycan": [
        "XYLT1", "XYLT2", "CHSY1", "CHSY3", "CHPF", "CHPF2",
        "CSGALNACT1", "CSGALNACT2", "B3GAT1", "B3GAT3", "B4GALT7",
        "HAS1", "HAS2", "HAS3", "HYAL1", "HYAL2",
        "VCAN", "BGN", "DCN", "ACAN", "SDC1", "SDC2", "SDC4", "GPC1",
    ],
    "myeloid (COMPOSITION-SENSITIVE)": [
        "CD68", "CD163", "MRC1", "MSR1", "ITGAX", "TREM2", "CSF1R", "C1QA",
    ],
}
# -----------------------------------------------------------------------------


def bh(p):
    order = np.argsort(p)
    ranked = p[order]
    q = ranked * len(p) / (np.arange(len(p)) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty_like(q)
    out[order] = np.clip(q, 0, 1)
    return out


def main():
    cnt = os.path.join(RAW, "GSE274137_LIP_counts.txt.gz")
    if not os.path.exists(cnt):
        sys.exit("missing %s -- run: bash data-raw/fetch_geo.sh raw" % cnt)
    df = pd.read_csv(cnt, sep="\t", index_col=0)
    df.columns = [c.replace("_Human_", "_").replace("_fat", "") for c in df.columns]

    # Ensembl -> symbol, exactly as methods/depot-surfaceome does it.
    ens2sym = {}
    with open(os.path.join(RAW, "ens2sym.tsv")) as fh:
        for line in fh:
            e, s = line.split("\t")[:2]
            ens2sym.setdefault(e.split(".")[0], s)
    df = df.loc[[i for i in df.index if i.split(".")[0] in ens2sym]]
    df.index = [ens2sym[i.split(".")[0]] for i in df.index]
    df = df.groupby(level=0).sum()

    cpm = df / df.sum() * 1e6
    keep = (cpm > 1).sum(axis=1) >= 10
    cpm = cpm[keep]
    lg = np.log2(cpm + 1)
    print("%d genes pass the expression filter (of %d)" % (keep.sum(), df.shape[0]))

    results = {}
    for tp in ("Pre", "Post"):
        fem = [c for c in lg.columns if tp in c and c.endswith("_femoral")]
        abd = [c for c in lg.columns if tp in c and c.endswith("_abdominal")]
        pat_f = {c.split("_")[0].replace(tp, ""): c for c in fem}
        pat_a = {c.split("_")[0].replace(tp, ""): c for c in abd}
        pts = sorted(set(pat_f) & set(pat_a))
        F = lg[[pat_f[p] for p in pts]].values
        A = lg[[pat_a[p] for p in pts]].values
        t, p = stats.ttest_rel(F, A, axis=1)
        results[tp] = pd.DataFrame(
            {
                "log2FC_fem_vs_abd": (F - A).mean(axis=1),
                "p": p,
                "fdr": bh(p),
                "mean_log2cpm": lg.mean(axis=1).values,
            },
            index=lg.index,
        )
        print("%s: %d paired patients" % (tp, len(pts)))

    rows = []
    for group, genes in PANEL.items():
        for g in genes:
            if g not in results["Pre"].index:
                rows.append(
                    {
                        "panel": group, "gene": g, "detected": False,
                        "log2FC_pre": np.nan, "p_pre": np.nan, "fdr_pre": np.nan,
                        "log2FC_post": np.nan, "p_post": np.nan,
                        "mean_log2cpm": np.nan,
                    }
                )
                continue
            pre = results["Pre"].loc[g]
            post = results["Post"].loc[g]
            rows.append(
                {
                    "panel": group, "gene": g, "detected": True,
                    "log2FC_pre": round(float(pre.log2FC_fem_vs_abd), 3),
                    "p_pre": float(pre.p),
                    "fdr_pre": float(pre.fdr),
                    "log2FC_post": round(float(post.log2FC_fem_vs_abd), 3),
                    "p_post": float(post.p),
                    "mean_log2cpm": round(float(pre.mean_log2cpm), 2),
                }
            )
    panel = pd.DataFrame(rows)

    # Join the control arm, which this repository has already computed: the same
    # femoral-vs-abdominal contrast in women WITHOUT lipedema (GSE143448,
    # isolated adipocytes). Without this column a depot difference means nothing
    # here -- see findings/control-tests-and-retractions.md.
    ctrl_path = os.path.join(
        ROOT, "data-processed", "depot-paired", "lipedema_vs_GSE143448_control.csv"
    )
    if os.path.exists(ctrl_path):
        ctrl = pd.read_csv(ctrl_path).set_index("symbol")
        panel["ctrl_log2FC"] = [
            round(float(ctrl.loc[g, "ctrl_log2FC"]), 3) if g in ctrl.index else np.nan
            for g in panel.gene
        ]
        panel["ctrl_p"] = [
            float(ctrl.loc[g, "ctrl_p"]) if g in ctrl.index else np.nan
            for g in panel.gene
        ]
        panel["concordant_with_control"] = [
            ""
            if (pd.isna(a) or pd.isna(b))
            else ("yes" if a * b > 0 else "no")
            for a, b in zip(panel.log2FC_pre, panel.ctrl_log2FC)
        ]
    else:
        print("note: control table not found, run methods/depot-paired first")

    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, "sodium_panel.csv")
    panel.to_csv(out, index=False)

    det = panel[panel.detected]
    print("\n%d of %d panel genes detected" % (len(det), len(panel)))
    print("surviving genome-wide FDR < 0.05 at baseline: %d"
          % int((det.fdr_pre < 0.05).sum()))
    print("nominally p < 0.05 at baseline: %d" % int((det.p_pre < 0.05).sum()))
    print("\nEvery detected gene, baseline, sorted by p:\n")
    cols = ["panel", "gene", "log2FC_pre", "p_pre", "fdr_pre", "log2FC_post",
            "mean_log2cpm"]
    for extra in ("ctrl_log2FC", "ctrl_p", "concordant_with_control"):
        if extra in det.columns:
            cols.append(extra)
    show = det.sort_values("p_pre")[cols]
    with pd.option_context("display.width", 160, "display.max_rows", 200):
        print(show.to_string(index=False, float_format=lambda v: "%.4g" % v))
    print("\nwrote %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
