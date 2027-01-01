#!/usr/bin/env python3
"""M8: Table S3 genes in site-matched thigh fat. usage: replicate.py MOESM5.xlsx gene_table.csv OUTDIR"""
import sys, numpy as np, openpyxl, pandas as pd
tab, gt, out = sys.argv[1:4]
r = [x for x in list(openpyxl.load_workbook(tab, read_only=True).worksheets[0].iter_rows(values_only=True))[3:] if x[0] and x[1] is not None]
p = pd.DataFrame([(x[0], float(x[1]), float(x[3])) for x in r], columns=['gene', 'fc', 'dbeta']).drop_duplicates('gene').set_index('gene')
print('rows', len(r), 'genes', len(p), 'fold change range', p.fc.min(), p.fc.max())
up = (p.fc > 1) if p.fc.min() > 0 else (p.fc > 0)
g0 = pd.read_csv(gt).set_index('target_id'); rows = []
for COL in ('case_control_thigh_log2FC', 'case_control_thigh_adj_log2FC', 'PRJEB94074_log2FC', 'depot_control_log2FC'):
  g = g0[COL].dropna()
  ix = [x for x in p.index if x in g.index]; u = up[ix].values; v = g[ix].values > 0
  obs = (u == v).mean(); rng = np.random.default_rng(1); pool = g.values > 0
  null = np.array([(rng.choice(pool, len(ix), replace=False) == u).mean() for _ in range(10000)])
  print(COL, f'matched {len(ix)}; published up {u.sum()}; agreement {obs:.3f}; null mean {null.mean():.3f}; p = {(1+(null>=obs-1e-12).sum())/10001:.4f}')
  rows.append(dict(contrast=COL, genes=len(ix), published_up=int(u.sum()), agreement=round(obs, 4), null_mean=round(null.mean(), 4), p=round((1+(null>=obs-1e-12).sum())/10001, 4)))
pd.DataFrame(rows).to_csv(f'{out}/m8_replication.csv', index=False)
