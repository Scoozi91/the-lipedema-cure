#!/usr/bin/env python3
"""Is the 'lipedema-specific' residual real, or a cell-composition artefact?

Cases (GSE274137) are WHOLE adipose tissue; the best controls (GSE143448) are
ISOLATED ADIPOCYTES. Whole tissue also contains stroma, endothelium and immune
cells, so any gene expressed by those cells will look depot-differential in cases
and flat in controls for reasons that have nothing to do with lipedema.

Test: for each candidate, correlate its per-patient depot difference against the
per-patient depot shift in cell-type marker panels, across the 9 patients. A high
correlation means the candidate is tracking cell content, not disease.
"""
import os, numpy as np, pandas as pd

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/composition-test/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'composition-test'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))
COUNTS = os.environ.get('COUNTS', os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz'))
ENS2SYM = os.environ.get('ENS2SYM', os.path.join(RAW, 'ens2sym.tsv'))
CAND = os.path.join(PROC, 'depot-paired', 'candidate_lipedema_specific.csv')

PANELS = {
    'immune/myeloid': ['PTPRC', 'CD68', 'CSF1R', 'AIF1', 'ITGAM', 'TYROBP', 'FCER1G'],
    'endothelial': ['PECAM1', 'CDH5', 'VWF', 'CLDN5', 'EGFL7'],
    'fibroblast/stromal': ['COL1A1', 'COL1A2', 'PDGFRB', 'DCN', 'LUM', 'FBN1'],
    'proliferation': ['MKI67', 'TOP2A', 'CCNB1', 'BUB1', 'PLK1'],
    'adipocyte': ['ADIPOQ', 'PLIN1', 'LEP', 'FABP4', 'CFD'],
}

df = pd.read_csv(COUNTS, sep='\t', index_col=0)
df.columns = [c.replace('_Human_', '_').replace('_fat', '') for c in df.columns]
cpm = np.log2(df / df.sum() * 1e6 + 1)
ann = (pd.read_csv(ENS2SYM, sep='\t', header=None, names=['ens', 'sym', 'desc'])
       .drop_duplicates('ens').set_index('ens'))
cpm = cpm.join(ann['sym']).dropna(subset=['sym']).drop_duplicates('sym').set_index('sym')

pats = sorted({c.split('Pre')[0] for c in cpm.columns if 'Pre' in c})
fem = [f'{p}Pre_femoral' for p in pats if f'{p}Pre_femoral' in cpm.columns]
abd = [f'{p}Pre_abdominal' for p in pats if f'{p}Pre_abdominal' in cpm.columns]
print(f'{len(fem)} paired patients')

scores = {}
for k, g in PANELS.items():
    g = [x for x in g if x in cpm.index]
    s = cpm.loc[g].mean()
    scores[k] = s[fem].values - s[abd].values
    print(f'  {k:20} {len(g)} genes, mean depot shift {scores[k].mean():+.3f}')

cand = pd.read_csv(CAND, index_col=0)
rows = []
for g in [x for x in cand.index[:40] if x in cpm.index]:
    d = cpm.loc[g, fem].values - cpm.loc[g, abd].values
    rows.append({'gene': g, **{k: np.corrcoef(d, s)[0, 1] for k, s in scores.items()}})
R = pd.DataFrame(rows).set_index('gene')
R.round(3).to_csv(os.path.join(OUT, 'composition_correlations.csv'))

nonad = ['immune/myeloid', 'endothelial', 'fibroblast/stromal', 'proliferation']
print(f'\n{len(R)} candidates tested')
print('mean |r| per panel:\n' + R.abs().mean().round(3).to_string())
print(f"\n|r| > 0.5 with myeloid panel:        {int((R['immune/myeloid'].abs()>0.5).sum())} / {len(R)}")
print(f"|r| > 0.5 with ANY non-adipocyte panel: {int((R[nonad].abs()>0.5).any(axis=1).sum())} / {len(R)}")
print('\nTop candidates:')
print(R.head(12).round(2).to_string())
