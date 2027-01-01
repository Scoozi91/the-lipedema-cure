#!/usr/bin/env python3
"""M7 (post hoc): which Santella group differs from ordinary fat?
Inputs are the published sites and AKT1-region sites pulled from each matrix (see README).
usage: ordinary_fat.py myNorm.txt MOESM3.xlsx s162.txt s252.txt s222.txt s222meta.txt OUTDIR"""
import csv, sys
import numpy as np, openpyxl, pandas as pd
norm, tab, f1, f2, f3, f3m, out = sys.argv[1:]
def gse(f):
    R = list(csv.reader(open(f), delimiter='\t'))
    t = [r for r in R if r[0] == '!Sample_title'][0][1:]
    return pd.DataFrame({r[0]: pd.to_numeric(pd.Series(r[1:]), errors='coerce').values for r in R if r[0].startswith('cg')}, index=t).T
a = gse(f1); a = a[[c for c in a if c.endswith('SAT')]]; assert a.shape[1] == 19
b = gse(f2); b = b[[c for c in b if 'normal adipose' in c]]; assert b.shape[1] == 6
R = list(csv.reader(open(f3), delimiter='\t')); h = R[0]
c = pd.DataFrame({r[0]: [float(x) if x not in ('', 'NA') else np.nan for x in r[1::2]] for r in R[1:] if r[0].startswith('cg')}, index=h[1::2]).T
m = list(csv.reader(open(f3m), delimiter='\t')); g = lambda k, i=0: [r for r in m if r[0] == k][i][1:]
keep = [d for d, t, s in zip(g('!Sample_description'), g('!Sample_title'), g('!Sample_source_name_ch1')) if s == 'subcutaneous' and 'control' in t]
c = c[keep]; print('isolated subcutaneous adipocytes, people without obesity:', c.shape[1])
s = pd.read_csv(norm, sep=r'\s+', index_col=0); s = s.groupby(s.index.str.split('_').str[0]).mean()
C = [x for x in s if x.startswith('CTRL')]; L = [x for x in s if x.startswith('Lip')]
rows = list(openpyxl.load_workbook(tab, read_only=True).worksheets[0].iter_rows(values_only=True))[3:]
pub = {r[0].split('_')[0]: r[4] for r in rows if r[0]}
sets = {'Santella controls (4)': s[C], 'Santella lipedema (4)': s[L], 'GSE162166 abdominal-surgery subcutaneous fat (19)': a,
        'GSE252182 normal fat, site not stated (6)': b, f'GSE222595 isolated subcutaneous adipocytes ({c.shape[1]})': c}
o = []
for p in ['cg11916669', 'cg18071894', 'cg02313172', 'cg12100463']:
    for n, d in sets.items():
        if p in d.index and d.loc[p].notna().any():
            v = d.loc[p].dropna(); o.append((p, 'published' if p in pub else 'AKT1 neighbour, unchanged', n, len(v), v.min(), v.median(), v.max()))
o = pd.DataFrame(o, columns=['site', 'role', 'dataset', 'n', 'min', 'median', 'max']).round(3)
print(o.to_string()); o.to_csv(f'{out}/akt1_ordinary_fat.csv', index=False)
for n, r in (('GSE162166', a), ('GSE252182', b)):
    ix = [p for p in pub if p in r.index and p in s.index]; ref = r.loc[ix].median(axis=1)
    dc = (s.loc[ix, C].mean(axis=1) - ref).abs(); dl = (s.loc[ix, L].mean(axis=1) - ref).abs()
    print(n, 'published sites', len(ix), '| lipedema further from ordinary fat:', round(float((dl > dc).mean()), 3), '| mean distance controls', round(float(dc.mean()), 3), 'lipedema', round(float(dl.mean()), 3))
