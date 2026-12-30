#!/usr/bin/env python3
"""Do the Morgan 2024 candidate genes show a depot effect in lipedema tissue?

Morgan S et al., Lymphat Res Biol 2024 (PMID 38407896) sequenced 31 individuals
across 9 lipedema families, found NO single causative gene, and left a candidate
list. Suppl_TableS2.csv holds the filtered variants with their inheritance model.

Test: are those candidate genes enriched among genes whose expression differs
between the affected and spared depot - and does any enrichment survive the
control-depot comparison (GSE143448, 10 women without lipedema)?

A gene list from family sequencing and a depot expression contrast are different
kinds of evidence, so a negative here is weak evidence against the genes. A
positive would have been notable. Reported either way.
"""
import os, numpy as np, pandas as pd
from scipy import stats

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/morgan-cross/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'morgan-cross'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))
SUP = os.path.join(LIT, 'supplementary', 'Morgan-2024',
                   'Suppl_TableS2.csv')
DEPOT = os.path.join(PROC, 'depot-paired', 'lipedema_vs_GSE143448_control.csv')

v = pd.read_csv(SUP)
v['gene'] = v['INFO.CSQ_SYMBOL'].astype(str)
genes = sorted(set(v.gene) - {'nan', ''})
print(f'Morgan Suppl_TableS2: {len(v)} variant rows, {len(genes)} unique genes')
print(f'  inheritance models: {v.model.nunique()}')
print('  impact:', v['INFO.CSQ_IMPACT'].value_counts().to_dict())
hi = sorted(set(v[v['INFO.CSQ_IMPACT'] == 'HIGH'].gene) - {'nan'})
print(f'  genes with a HIGH-impact variant: {len(hi)}')

d = pd.read_csv(DEPOT, index_col=0)
d = d[~d.index.duplicated()]
inset = [g for g in genes if g in d.index]
print(f'\nMorgan genes measurable in the depot data: {len(inset)} / {len(genes)}')

bg = d.drop(index=[g for g in inset if g in d.index])
sub = d.loc[inset]


def rep(name, s, b):
    n_sig = int((s.fdr < 0.05).sum()); n = len(s)
    b_sig = int((b.fdr < 0.05).sum()); bn = len(b)
    odds, p = stats.fisher_exact([[n_sig, n - n_sig], [b_sig, bn - b_sig]])
    u, pu = stats.mannwhitneyu(s.log2FC_fem_vs_abd.abs().dropna(),
                               b.log2FC_fem_vs_abd.abs().dropna())
    print(f'\n--- {name} ---')
    print(f'  lipedema-significant: {n_sig}/{n} ({100*n_sig/n:.1f}%) '
          f'vs background {b_sig}/{bn} ({100*b_sig/bn:.1f}%)')
    print(f'  Fisher OR = {odds:.2f}, p = {p:.3f}')
    print(f'  |log2FC| vs background: Mann-Whitney p = {pu:.3f} '
          f'(median {s.log2FC_fem_vs_abd.abs().median():.3f} '
          f'vs {b.log2FC_fem_vs_abd.abs().median():.3f})')
    print(f'  mean |interaction| (lipedema minus control depot effect): '
          f'{s.interaction.abs().mean():.3f} vs {b.interaction.abs().mean():.3f}')
    return n_sig, p


rep('ALL Morgan candidate genes', sub, bg)
hin = [g for g in hi if g in d.index]
if hin:
    rep('HIGH-impact variants only', d.loc[hin], d.drop(index=hin))

print('\n=== Morgan genes that ARE depot-differential in lipedema ===')
s = sub[sub.fdr < 0.05].sort_values('interaction', key=abs, ascending=False)
cols = ['log2FC_fem_vs_abd', 'fdr', 'ctrl_log2FC', 'ctrl_p', 'interaction']
if len(s):
    out = s[cols].copy()
    out['impact'] = [','.join(sorted(set(v[v.gene == g]['INFO.CSQ_IMPACT']))) for g in out.index]
    out['model'] = [';'.join(sorted({m.split('_')[0] for m in v[v.gene == g].model}))[:28]
                    for g in out.index]
    print(out.round(3).to_string())
    print('\n  of these, flat in controls (ctrl_p > 0.1):',
          int((s.ctrl_p > 0.1).sum()), 'of', len(s))
    out.to_csv(os.path.join(OUT, 'morgan_genes_depot_differential.csv'))
else:
    print('  none')

# the three GO terms Morgan reported as enriched
print('\n=== Genes behind Morgan\'s reported GO enrichments ===')
for term, pat in [('vasopressin receptor activity', r'^AVPR|^AVP$'),
                  ('microfibril binding', r'^FBN|^LTBP|^MFAP|^EMILIN'),
                  ('patched binding', r'^PTCH|^SHH|^IHH|^DHH|^HHIP')]:
    gg = [g for g in genes if pd.Series([g]).str.match(pat).iloc[0]]
    present = [g for g in gg if g in d.index]
    if present:
        t = d.loc[present][cols]
        print(f'\n{term}: {gg}')
        print(t.round(3).to_string())
    else:
        print(f'\n{term}: {gg or "none in list"} — not measurable in depot data')
