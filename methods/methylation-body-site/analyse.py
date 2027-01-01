#!/usr/bin/env python3
"""Compare the Santella 2026 lipedema-minus-control methylation differences with the
normal gluteal-minus-abdominal difference in GSE47512. See PRESPECIFIED.md.

usage: analyse.py myNorm.txt MOESM3.xlsx GSE47512_series_matrix.txt.gz OUTDIR
"""
import gzip, itertools, os, re, sys
import numpy as np, openpyxl, pandas as pd

norm, tab, ref, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
POS = re.compile(r'^(HOX|HOTAIR|TBX|PITX|IRX|EN[12]$|SHOX|SIM[12]|EMX|MEIS|PRRX|NKX)')
res = []
def rec(test, measure, value, note=''):
    v = f'{value:.4g}' if isinstance(value, float) else value
    res.append((test, measure, v, note)); print(test, '|', measure, '|', v, '|', note)

# Santella
s = pd.read_csv(norm, sep=r'\s+', index_col=0)
C = [c for c in s if c.startswith('CTRL')]; L = [c for c in s if c.startswith('Lip')]
assert len(C) == len(L) == 4
s['d'] = s[L].mean(axis=1) - s[C].mean(axis=1)
rows = list(openpyxl.load_workbook(tab, read_only=True).worksheets[0].iter_rows(values_only=True))[3:]
p = pd.DataFrame([(r[0], r[1], r[2], r[4], r[8]) for r in rows if r[0]],
                 columns=['probe', 'padj', 'published', 'gene', 'info']).drop_duplicates('probe')
p['recomputed'] = s['d'].reindex(p.probe).values
rec('M0', 'sites deposited', len(s)); rec('M0', 'published sites', len(p))
ok = p.dropna(subset=['recomputed'])
rec('M0', 'published sites found in deposit', len(ok))
rec('M0', 'r published v recomputed', float(np.corrcoef(ok.published, ok.recomputed)[0, 1]))
rec('M0', 'largest absolute discrepancy', float((ok.published - ok.recomputed).abs().max()))

# reference: 6 women, abdominal then gluteal
with gzip.open(ref, 'rt') as f:
    for i, line in enumerate(f):
        if line.startswith('!Sample_description') and 'AP' in line:
            lab = [x.strip('"') for x in line.rstrip('\n').split('\t')[1:]]
        if line.startswith('!series_matrix_table_begin'): break
g = pd.read_csv(ref, sep='\t', skiprows=i + 1, index_col=0, comment='!')
don = [x.split()[0] for x in lab]; ab = [x.split()[1] == 'AP' for x in lab]
D = {}
for d in sorted(set(don)):
    a = [j for j in range(12) if don[j] == d and ab[j]]; u = [j for j in range(12) if don[j] == d and not ab[j]]
    assert len(a) == len(u) == 1
    D[d] = g.iloc[:, u[0]] - g.iloc[:, a[0]]
D = pd.DataFrame(D); assert D.shape[1] == 6
signs = np.array(list(itertools.product([1, -1], repeat=6)))   # 64, first is the real labelling

# one value per cg site: EPIC v2 carries replicate probes
cg = lambda ix: ix.str.split('_').str[0]
site = s['d'].groupby(cg(s.index)).mean()
pub = p.assign(cg=p.probe.str.split('_').str[0]).groupby('cg').agg(published=('published', 'mean'), gene=('gene', 'first'))

def compare(name, idx):
    idx = [x for x in idx if x in D.index and x in site.index]
    R = D.loc[idx].dropna(); x = site.reindex(R.index).values
    M = R.values @ signs.T / 6
    r = np.array([np.corrcoef(x, M[:, k])[0, 1] for k in range(64)])
    a = np.array([(np.sign(x) == np.sign(M[:, k])).mean() for k in range(64)])
    rec(name, 'sites', len(x)); rec(name, 'r', float(r[0]), f'exact p = {int((r >= r[0]-1e-12).sum())}/64')
    rec(name, 'same direction', float(a[0]), f'exact p = {int((a >= a[0]-1e-12).sum())}/64')
    big = np.abs(M[:, 0]) >= 0.05
    rec(name, 'sites with site difference >= 0.05', int(big.sum()),
        f'same direction {float((np.sign(x)==np.sign(M[:,0]))[big].mean()):.3f}' if big.any() else '')
    return R.index
R1 = compare('M1', list(pub.index))
compare('M2', [c for c in pub.index if not POS.match(str(pub.gene[c]))])
compare('background, all shared sites', list(site.index))

# M3
mm, pp = D.loc[R1].mean(axis=1), pub.published[R1]; same = mm * pp > 0
rec('M1', 'site difference >= 0.05, same direction', int((same & (mm.abs() >= .05)).sum()))
rec('M1', 'site difference >= 0.05, opposite direction', int((~same & (mm.abs() >= .05)).sum()))
rec('M1', 'site difference < 0.05', int((mm.abs() < .05).sum()))
for nm, ix in (('M1b', R1), ('M1b without positional genes', [c for c in R1 if not POS.match(str(pub.gene[c]))])):
    rs = [float(np.corrcoef(site[ix], D.loc[ix, d])[0, 1]) for d in D]
    rec(nm, 'women with r > 0', f'{sum(r > 0 for r in rs)}/6', ' '.join(f'{r:.2f}' for r in rs))
m = D.mean(axis=1); se = D.std(axis=1, ddof=1) / np.sqrt(6)
for c in pub.index[pub.gene == 'AKT1']:
    if c in D.index:
        rec('M3', f'AKT1 {c}', float(m[c]), f'published {pub.published[c]:.3f}; t(5) = {m[c]/se[c]:.2f}; positive donors {(D.loc[c]>0).sum()}/6')
    else: rec('M3', f'AKT1 {c}', 'not on 450K')
t = pub[['gene']].assign(lipedema_minus_control=site).join(pd.DataFrame({'gluteal_minus_abdominal': m, 'donors_positive': (D > 0).sum(axis=1)}))
t['positional_gene'] = [bool(POS.match(str(x))) for x in t.gene]
t.round(4).sort_values('lipedema_minus_control').to_csv(f'{out}/site_table.csv', index_label='cg')
pd.DataFrame(res, columns=['test', 'measure', 'value', 'note']).to_csv(f'{out}/results.csv', index=False)
