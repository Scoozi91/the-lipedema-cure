#!/usr/bin/env python3
"""Is the lipedema depot effect actually specific to lipedema?

Compares the femoral-vs-abdominal effect measured in lipedema (GSE274137) against
the same contrast in women WITHOUT lipedema (GSE193812, paired abdominal and
gluteofemoral adipose-derived stem cells, n=4 control donors).

This is the test that refuted the headline finding of depot_paired.py. Run it
before believing any depot-paired result.

Caveat: controls are cultured ASCs, cases are whole tissue - different cell
composition and platform, so magnitudes are not strictly comparable. See README.
"""
import os, numpy as np, pandas as pd
from scipy import stats

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/depot-paired/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'depot-paired'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))


def control_depot_effect():
    abd = pd.read_csv(os.path.join(RAW, 'GSE193812_countData.ABD.txt.gz'),
                      sep='\t', index_col=0)
    gf = pd.read_csv(os.path.join(RAW, 'GSE193812_countData.GF.txt.gz'),
                     sep='\t', index_col=0)
    ctr = [c for c in abd.columns if c.startswith('Ctr')]   # exclude PCOS donors
    common = abd.index.intersection(gf.index)
    A, G = abd.loc[common, ctr], gf.loc[common, ctr]
    keep = (((A / A.sum() * 1e6 > 1).sum(axis=1) >= 2) |
            ((G / G.sum() * 1e6 > 1).sum(axis=1) >= 2))
    lA = np.log2(A / A.sum() * 1e6 + 1)[keep]
    lG = np.log2(G / G.sum() * 1e6 + 1)[keep]
    d = lG - lA
    _, p = stats.ttest_rel(lG, lA, axis=1)
    return pd.DataFrame({'ctrl_log2FC': d.mean(axis=1), 'ctrl_sd': d.std(axis=1),
                         'ctrl_p': p})


def main():
    ctrl = control_depot_effect()
    lip = pd.read_csv(os.path.join(PROC, 'depot-paired', 'femoral_vs_abdominal_Pre.csv'), index_col=0)
    lip = lip.dropna(subset=['symbol']).drop_duplicates('symbol').set_index('symbol')
    m = lip.join(ctrl, how='inner')
    m['interaction'] = m.log2FC_fem_vs_abd - m.ctrl_log2FC
    m.to_csv(os.path.join(OUT, 'lipedema_vs_control_depot_effect.csv'))

    sig = m[m.fdr < 0.05]
    print(f'genes in both datasets: {len(m)}  (lipedema-significant: {len(sig)})')
    print(f'r (all genes)            = {np.corrcoef(m.log2FC_fem_vs_abd, m.ctrl_log2FC)[0,1]:.3f}')
    print(f'r (lipedema-significant) = {np.corrcoef(sig.log2FC_fem_vs_abd, sig.ctrl_log2FC)[0,1]:.3f}')
    same = ((sig.log2FC_fem_vs_abd > 0) == (sig.ctrl_log2FC > 0)).mean()
    print(f'same direction in controls = {same:.1%}')
    print('\nIf r is high and direction agreement is high, the depot-paired result is '
          'measuring positional identity, not disease.\n')

    cand = sig[(sig.ctrl_p > 0.1) |
               (np.sign(sig.log2FC_fem_vs_abd) != np.sign(sig.ctrl_log2FC))]
    cols = ['log2FC_fem_vs_abd', 'fdr', 'ctrl_log2FC', 'ctrl_p', 'interaction']
    print('Largest residuals — candidate lipedema-specific depot effects:')
    print(cand.sort_values('interaction', ascending=False).head(20)[cols].round(3).to_string())


if __name__ == '__main__':
    main()
