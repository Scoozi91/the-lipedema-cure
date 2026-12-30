#!/usr/bin/env python3
"""Paired femoral-vs-abdominal differential expression in lipedema (GSE274137).

Uses the patient as their own control: affected (femoral) vs spared (abdominal)
subcutaneous adipose from the same women, at baseline and after ~9% weight loss.
"""
import gzip, os
import numpy as np, pandas as pd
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


CNT = os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz')
df = pd.read_csv(CNT, sep='\t', index_col=0)
df.columns = [c.replace('_Human_', '_').replace('_fat', '') for c in df.columns]

meta = pd.DataFrame({'sample': df.columns})
meta['patient'] = meta['sample'].str.extract(r'^(LIP-\d+)')
meta['timepoint'] = meta['sample'].str.extract(r'LIP-\d+(Pre|Post)')
meta['depot'] = meta['sample'].str.extract(r'_(abdominal|femoral)')
print(f'{df.shape[0]} genes x {df.shape[1]} samples; '
      f'{meta.patient.nunique()} patients', flush=True)
print(meta.groupby(['timepoint', 'depot']).size().to_string(), flush=True)

# CPM, filter, log
cpm = df / df.sum() * 1e6
keep = (cpm > 1).sum(axis=1) >= 10
cpm = cpm[keep]
lg = np.log2(cpm + 1)
print(f'{keep.sum()} genes pass expression filter', flush=True)


def paired(timepoint):
    m = meta[meta.timepoint == timepoint]
    pts = sorted(set(m[m.depot == 'femoral'].patient) &
                 set(m[m.depot == 'abdominal'].patient))
    fem = lg[[f'LIP-{p.split("-")[1]}{timepoint}_femoral' for p in pts]].values
    abd = lg[[f'LIP-{p.split("-")[1]}{timepoint}_abdominal' for p in pts]].values
    d = fem - abd
    t, p = stats.ttest_rel(fem, abd, axis=1)
    # Benjamini-Hochberg
    order = np.argsort(p)
    ranked = p[order]
    q = ranked * len(p) / (np.arange(len(p)) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    fdr = np.empty_like(q); fdr[order] = np.clip(q, 0, 1)
    return pd.DataFrame({'log2FC_fem_vs_abd': d.mean(axis=1), 't': t,
                         'p': p, 'fdr': fdr,
                         'mean_log2cpm': lg.mean(axis=1).values},
                        index=lg.index), len(pts)


for tp in ('Pre', 'Post'):
    res, n = paired(tp)
    res = res.sort_values('p')
    res.to_csv(os.path.join(OUT, f'femoral_vs_abdominal_{tp}.csv'))
    sig = res[res.fdr < 0.05]
    print(f'\n=== {tp} weight loss, n={n} paired patients ===', flush=True)
    print(f'genes at FDR<0.05: {len(sig)}  '
          f'(up in femoral {(sig.log2FC_fem_vs_abd>0).sum()}, '
          f'down {(sig.log2FC_fem_vs_abd<0).sum()})', flush=True)
    print(res.head(40).round(3).to_string(), flush=True)
