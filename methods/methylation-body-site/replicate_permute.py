#!/usr/bin/env python3
"""M8 with the women relabelled. Needs the kallisto output used by ../whole-tissue-control.
usage: WORK=... RAW_DIR=... OUT_DIR=<scratch> replicate_permute.py MOESM5.xlsx OUTDIR"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'whole-tissue-control'))
import common as c, numpy as np, openpyxl, pandas as pd
tab, out = sys.argv[1:3]
r = [x for x in list(openpyxl.load_workbook(tab, read_only=True).worksheets[0].iter_rows(values_only=True))[3:] if x[0] and x[1] is not None]
pub = {x[0]: float(x[1]) > 0 for x in r}
S = c.samples('PRJNA940039'); cnt = c.gene_counts(S.index); L = c.logcpm(cnt); F = c.fractions(cnt)
g = pd.read_csv(os.path.join(c.ROOT, 'data-processed/whole-tissue-control/gene_table.csv'), index_col=0)
ix = [x for x in pub if x in L.index]; u = np.array([pub[x] for x in ix]); rng = np.random.default_rng(1); rows = []
for w in ('thigh', 'abdomen'):
    k = S.index[S.site == w]; lip = (S.loc[k, 'group'] == 'lipedema').values; Y = L.loc[ix, k].values
    for adj in (False, True):
        Z = np.column_stack([np.ones(len(k))] + ([F.loc[k, ['adipocyte', 'myeloid_total']].values] if adj else []))
        H = np.eye(len(k)) - Z @ np.linalg.pinv(Z); R = Y @ H
        def eff(l): x = H @ l.astype(float); return R @ x / (x @ x)
        e = eff(lip); ref = g.loc[ix, f'case_control_{w}{"_adj" if adj else ""}_log2FC'].values
        assert np.allclose(e, ref, atol=2e-4)
        obs = ((e > 0) == u).mean(); null = np.array([((eff(rng.permutation(lip)) > 0) == u).mean() for _ in range(10000)])
        rows.append(dict(tissue=w, composition_adjusted=adj, women=f'{lip.sum()} v {(~lip).sum()}', genes=len(ix), agree=int(((e > 0) == u).sum()),
                         agreement=round(obs, 3), null_mean=round(null.mean(), 3), null_95th=round(np.quantile(null, .95), 3), p=round((1 + (null >= obs - 1e-12).sum()) / 10001, 4)))
d = pd.DataFrame(rows); print(d.to_string()); d.to_csv(f'{out}/m8_relabelled.csv', index=False)
