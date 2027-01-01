#!/usr/bin/env python3
"""Is the matrix programme shifted as a whole, even though no single gene is?

[targeting-the-fibrotic-matrix](../../findings/targeting-the-fibrotic-matrix.md)
found no individual collagen, crosslinking enzyme or hyaluronan synthase raised
in the affected depot. That is a gene-by-gene result, and a gene-by-gene result
is weak: a coordinated 10% shift across 300 matrix genes would be invisible to
1,000 separate t-tests and still be real biology. A set-level test has far more
power, so this script runs one.

Two tests per gene set, because they answer different questions:

  Competitive  (Mann-Whitney U on log2FC, set vs every other measurable gene)
               Is the set shifted RELATIVE TO the rest of the transcriptome?
               This is the one that matters for "is there a matrix programme",
               because a tissue-wide shift is not a matrix programme.

  Self-contained  (one-sample t-test and a sign test on the set's log2FC)
               Is the set shifted relative to zero? Sensitive, but it fires on
               any global shift, so it is reported only alongside the above.

Each is run on three contrasts:
  lipedema      GSE274137, 9 women, femoral vs abdominal, whole tissue
  control       GSE143448, 10 women without lipedema, isolated adipocytes
  adjusted      the same lipedema contrast with cell composition regressed out
                (deconvolve_and_adjust.py)

Gene sets
  The NABA matrisome sets -- Naba A, Clauser KR, Hoersch S et al.,
  *Mol Cell Proteomics* 2012, doi:10.1074/mcp.M111.014647, PMID 22159717 --
  as distributed in MSigDB C2:CP and mirrored in the Bader Lab GMT. On load the
  file is checked against the *definitional* relations of Naba 2012 -- core =
  collagens + proteoglycans + glycoproteins; associated = regulators + secreted
  factors + ECM-affiliated; matrisome = core + associated, each exactly, with no
  symmetric difference. A truncated or substituted file fails this, so one
  cannot pass silently. The sizes it yields (44 collagens, 35 proteoglycans,
  196 glycoproteins, 275 core, 1,021 matrisome) are the published ones.

Input   $RAW_DIR/naba.gmt   (fetched by this script if absent)
Output  data-processed/depot-surfaceome/matrisome_set_test.csv

Run:  python3 -I methods/depot-surfaceome/matrisome_set_test.py
"""
import os
import subprocess

import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
PROC = os.path.join(ROOT, 'data-processed')
OUT = os.environ.get('OUT_DIR', os.path.join(PROC, 'depot-surfaceome'))
GMT_SRC = ('https://raw.githubusercontent.com/oaxiom/glbase_bio_data/master/'
           'GSEA/Hs/baderlab/Human_MSigdb_June_01_2020_symbol.gmt')

REQUIRED = ['NABA_COLLAGENS', 'NABA_PROTEOGLYCANS', 'NABA_ECM_GLYCOPROTEINS',
            'NABA_CORE_MATRISOME', 'NABA_ECM_REGULATORS',
            'NABA_SECRETED_FACTORS', 'NABA_ECM_AFFILIATED',
            'NABA_MATRISOME_ASSOCIATED', 'NABA_MATRISOME',
            'NABA_BASEMENT_MEMBRANES']
ORDER = ['NABA_MATRISOME', 'NABA_CORE_MATRISOME', 'NABA_COLLAGENS',
         'NABA_ECM_GLYCOPROTEINS', 'NABA_PROTEOGLYCANS',
         'NABA_BASEMENT_MEMBRANES', 'NABA_MATRISOME_ASSOCIATED',
         'NABA_ECM_REGULATORS', 'NABA_SECRETED_FACTORS',
         'NABA_ECM_AFFILIATED']


def load_sets():
    path = os.path.join(RAW, 'naba.gmt')
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        out = subprocess.run(['bash', '-c',
                              'curl -fsSL "%s" | grep -i "^NABA"' % GMT_SRC],
                             capture_output=True, text=True, check=True)
        open(path, 'w').write(out.stdout)
    sets = {}
    for line in open(path):
        f = line.rstrip('\n').split('\t')
        sets[f[0].split('%')[0]] = sorted(set(f[2:]) - {''})
    missing = set(REQUIRED) - set(sets)
    assert not missing, 'gene sets missing from the GMT: %s' % sorted(missing)
    S = {k: set(v) for k, v in sets.items()}
    core = (S['NABA_COLLAGENS'] | S['NABA_PROTEOGLYCANS']
            | S['NABA_ECM_GLYCOPROTEINS'])
    assoc = (S['NABA_ECM_REGULATORS'] | S['NABA_SECRETED_FACTORS']
             | S['NABA_ECM_AFFILIATED'])
    for label, built, named in (
            ('core matrisome', core, S['NABA_CORE_MATRISOME']),
            ('matrisome-associated', assoc, S['NABA_MATRISOME_ASSOCIATED']),
            ('matrisome', core | assoc, S['NABA_MATRISOME'])):
        assert built == named, \
            ('%s does not equal the union of its divisions (%d genes differ) '
             '-- this is not the NABA release' % (label, len(built ^ named)))
    assert S['NABA_BASEMENT_MEMBRANES'] <= S['NABA_MATRISOME']
    return sets


def contrasts():
    joint = pd.read_csv(os.path.join(PROC, 'depot-paired',
                                     'lipedema_vs_GSE143448_control.csv'),
                        index_col='symbol')
    out = {'lipedema': joint['log2FC_fem_vs_abd'].dropna(),
           'control': joint['ctrl_log2FC'].dropna()}
    adj = os.path.join(OUT, 'composition_adjusted_depot_effects.csv')
    if os.path.exists(adj):
        out['adjusted'] = pd.read_csv(adj, index_col=0)['adjusted_log2FC'].dropna()
    else:
        print('note: composition_adjusted_depot_effects.csv not found; run '
              'deconvolve_and_adjust.py for the adjusted contrast')
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    sets = load_sets()
    print('NABA sets loaded; division unions verified against Naba 2012')

    rows = []
    for cname, lfc in contrasts().items():
        for sname in ORDER:
            genes = [g for g in sets[sname] if g in lfc.index]
            if len(genes) < 10:
                continue
            inset = lfc.loc[genes].values
            other = lfc.drop(index=genes, errors='ignore').values
            u_p = stats.mannwhitneyu(inset, other, alternative='two-sided').pvalue
            t_t, t_p = stats.ttest_1samp(inset, 0.0)
            pos = int((inset > 0).sum())
            s_p = stats.binomtest(pos, len(inset), 0.5).pvalue
            rows.append({
                'contrast': cname, 'set': sname.replace('NABA_', ''),
                'n_measured': len(genes), 'n_in_set': len(sets[sname]),
                'mean_log2FC_set': round(float(inset.mean()), 4),
                'mean_log2FC_background': round(float(other.mean()), 4),
                'difference': round(float(inset.mean() - other.mean()), 4),
                'competitive_p': '%.3g' % u_p,
                'pct_up': round(100 * pos / len(inset), 1),
                'sign_test_p': '%.3g' % s_p,
                'self_contained_p': '%.3g' % t_p,
            })
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(OUT, 'matrisome_set_test.csv'), index=False)

    for cname in res['contrast'].unique():
        sub = res[res.contrast == cname]
        print('\n=== %s: femoral vs abdominal ===' % cname.upper())
        print('%-22s %5s %9s %9s %11s %7s %9s'
              % ('set', 'n', 'set mean', 'bg mean', 'difference',
                 '% up', 'competitive p'))
        for _, r in sub.iterrows():
            print('%-22s %5d %+9.3f %+9.3f %+11.3f %6.1f%% %9s'
                  % (r['set'], r.n_measured, r.mean_log2FC_set,
                     r.mean_log2FC_background, r.difference, r.pct_up,
                     r.competitive_p))
    print('\nwrote', os.path.join(OUT, 'matrisome_set_test.csv'))
    print('\nRead the competitive p. A set-level shift that only shows in the '
          'self-contained test is a shift in the whole transcriptome, not in '
          'the matrix.')


if __name__ == '__main__':
    main()
