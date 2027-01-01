#!/usr/bin/env python3
"""M5, M5b, M6: can the share of fat cells explain the methylation differences? See PRESPECIFIED.md.
usage: cellmix.py myNorm.txt MOESM3.xlsx epic_sites.csv ATLASDIR OUTDIR"""
import glob, os, sys
import numpy as np, openpyxl, pandas as pd
from scipy.optimize import nnls
norm, tab, sites, adir, out = sys.argv[1:6]
res = []
def rec(t, m, v, n=''):
    v = f'{v:.4g}' if isinstance(v, float) else v; res.append((t, m, v, n)); print(t, '|', m, '|', v, '|', n)
e = pd.read_csv(sites, header=None, usecols=[0], names=['cg'], dtype=str)
A = pd.DataFrame({os.path.basename(f)[:-4]: np.load(f) for f in sorted(glob.glob(adir + '/*.npy'))})
A.index = e.cg; assert A.shape[1] == 13
def cls(n):
    if 'Adipo' in n: return 'adipocyte'
    if 'Endoth' in n: return 'endothelial'
    if 'Fibro' in n or 'Smooth' in n: return 'stromal'
    return 'immune'
K = pd.Series({n: cls(n) for n in A}); classes = ['adipocyte', 'endothelial', 'stromal', 'immune']
print(K.value_counts().to_dict())
s = pd.read_csv(norm, sep=r'\s+', index_col=0); s = s.groupby(s.index.str.split('_').str[0]).mean()
C = [c for c in s if c.startswith('CTRL')]; L = [c for c in s if c.startswith('Lip')]
rows = list(openpyxl.load_workbook(tab, read_only=True).worksheets[0].iter_rows(values_only=True))[3:]
pub = {r[0].split('_')[0]: r[4] for r in rows if r[0]}
A = A[A.index.isin(s.index)].dropna(); M = A.T.groupby(K).mean().T[classes]
d = s[L].mean(axis=1) - s[C].mean(axis=1); others = [n for n in A if K[n] != 'adipocyte']
gap = A[K.index[K == 'adipocyte']].mean(axis=1) - A[others].mean(axis=1)
for g in [x for x in pub if pub[x] == 'AKT1' and x in A.index]:
    for c in classes: rec('M5', f'AKT1 {g} {c}', float(M.loc[g, c]), ' '.join(f'{x:.2f}' for x in A.loc[g, K.index[K == c]]))
px = [x for x in pub if x in A.index]
rec('M5b', 'published sites with atlas values', len(px)); rec('M5b', 'r with adipocyte minus other', float(np.corrcoef(d[px], gap[px])[0, 1]))
rec('M5b', 'r, every site', float(np.corrcoef(d[A.index], gap)[0, 1]))
b = [x for x in px if abs(gap[x]) >= .2]; rec('M5b', 'published sites with fat-cell gap >= 0.2', len(b), f'same direction {float((np.sign(d[b])==np.sign(gap[b])).mean()):.3f}')
def deconv(pool):
    mk = {}
    for c in classes:
        own, oth = A.loc[pool, K.index[K == c]], A.loc[pool, K.index[K != c]]
        m = np.maximum(own.min(axis=1) - oth.max(axis=1), oth.min(axis=1) - own.max(axis=1))
        mk[c] = m.nlargest(100).loc[lambda x: x > 0.2].index
    ix = pd.Index(np.concatenate([mk[c] for c in classes])).unique()
    F = pd.DataFrame({c: nnls(M.loc[ix].values, s.loc[ix, c].values)[0] for c in C + L}, index=classes)
    raw = F.sum(); return F / raw, {c: len(mk[c]) for c in classes}, raw
for lab, pool in [('markers exclude published sites', A.index[~A.index.isin(list(pub))]), ('markers from all sites', A.index)]:
    F, n, raw = deconv(pool); print(lab, n); print(F.round(3).to_string()); print('sum', raw.round(2).to_dict())
    dF = float(F.loc['adipocyte', L].mean() - F.loc['adipocyte', C].mean())
    rec('M6', f'fat-cell share change, {lab}', dF, 'controls ' + ' '.join(f'{x:.2f}' for x in F.loc['adipocyte', C]) + '; lipedema ' + ' '.join(f'{x:.2f}' for x in F.loc['adipocyte', L]))
    for g in [x for x in pub if pub[x] == 'AKT1' and x in A.index]:
        pred = float((M.loc[g] @ F)[L].mean() - (M.loc[g] @ F)[C].mean())
        rec('M6', f'AKT1 {g} predicted from cell mix, {lab}', pred, f'observed {d[g]:.3f}; share explained {pred/d[g]:.2f}')
    if lab.startswith('markers excl'): F.T.round(4).to_csv(f'{out}/methylation_cell_shares.csv', index_label='sample')
pd.DataFrame(res, columns=['test', 'measure', 'value', 'note']).to_csv(f'{out}/cellmix_results.csv', index=False)
