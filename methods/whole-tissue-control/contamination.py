#!/usr/bin/env python3
"""How much do blood and mouse RNA drive the PRJNA940039 results? (post hoc)

blood  log2(CPM + 1) of HBB + HBA1 + HBA2
mouse  log2(read pairs + 1) carrying mouse-only liver 25-mers, per 500,000 (mouse_check.py)
Output   data-processed/whole-tissue-control/contamination_tests.csv, library_quality.csv
Run:     python3 -I methods/whole-tissue-control/contamination.py
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as a  # noqa: E402
import common as c  # noqa: E402

rows = []


def say(what, covariate, r, **kw):
    r = {k: round(float(v), 4) for k, v in r.items()}
    rows.append({'outcome': what, 'adjusted_for': covariate, **r, **kw})
    print(rows[-1])


def main():
    S = c.samples('PRJNA940039')
    cnt = c.gene_counts(S.index)
    L, F = c.logcpm(cnt), c.fractions(cnt)
    cpm = cnt / cnt.sum(axis=0) * 1e6
    M = pd.read_csv(os.path.join(c.OUT, 'mouse_reads.csv')).set_index('run')
    Q = pd.DataFrame({'blood': np.log2(cpm.loc[['HBB', 'HBA1', 'HBA2']].sum(axis=0) + 1),
                      'mouse': np.log2(M.loc[S.index, 'pairs_with_any'] + 1)})
    ox = L[L.index.str.match(a.OXPHOS)]
    Y = pd.DataFrame({'blood': Q.blood, 'mouse': Q.mouse, 'myeloid': F.myeloid_total,
                      'OXPHOS': ox.sub(ox.mean(axis=1), axis=0).div(ox.std(axis=1), axis=0).mean(axis=0)})
    S.join(pd.DataFrame({'haemoglobin_cpm': cpm.loc[['HBB', 'HBA1', 'HBA2']].sum(axis=0).round(0),
                         'mouse_pairs_per_500k': M.loc[S.index, 'pairs_with_any'],
                         'oxphos_score': Y.OXPHOS.round(3)})).drop(columns='material').to_csv(
        os.path.join(c.OUT, 'library_quality.csv'))
    run = {(r.subject, r.site): i for i, r in S.iterrows()}
    grp = S.groupby('subject')['group'].first()
    P = [s for s in grp.index if (s, 'thigh') in run and (s, 'abdomen') in run]
    T, A = [run[s, 'thigh'] for s in P], [run[s, 'abdomen'] for s in P]
    designs = {'interaction': (Y.loc[T].reset_index(drop=True) - Y.loc[A].reset_index(drop=True),
                               L[T].values - L[A].values, (grp[P] == 'lipedema').values)}
    for w in ('thigh', 'abdomen'):
        r = S.index[S.site == w]
        designs[w] = (Y.loc[r], L[r].values, (S.loc[r, 'group'] == 'lipedema').values)
    for d, (y, G, g) in designs.items():
        for o in ('blood', 'mouse'):
            say(d + ' ' + o, '', a.simple(y[o].values, g))
        for cov in ([], ['blood'], ['mouse'], ['blood', 'mouse']):
            X = y[cov].values if cov else None
            for o in ('myeloid', 'OXPHOS'):
                say(d + ' ' + o, '+'.join(cov), a.simple(y[o].values, g, X))
            p = a.two_group(G, g, X)['p']
            say(d + ' genes', '+'.join(cov), {}, n_fdr05=int((c.bh(p) < 0.05).sum()), n_p01=int((p < 0.01).sum()))
    pd.DataFrame(rows).to_csv(os.path.join(c.OUT, 'contamination_tests.csv'), index=False)


if __name__ == '__main__':
    main()
