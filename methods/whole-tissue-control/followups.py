#!/usr/bin/env python3
"""Attempts to break what passed, chosen AFTER seeing the pre-specified results.

None of these was pre-specified. They can weaken a result; they cannot establish one.
  A  T6 interaction: other myeloid scores, leave-one-out, exact permutation, and the
     same shift in the independent lipedema cohort GSE274137
  B  recruitment order: controls all have late subject numbers
  C  PRJEB94074 OXPHOS, TCA and beta-oxidation direction under two normalisations
  D  lower-limb HOX genes, calibrated on the known sites of PRJNA940039
  E  primary tests without UA0469, the pair that failed T0
Output   data-processed/whole-tissue-control/followups.csv
Run:     python3 -I methods/whole-tissue-control/followups.py   (after analyse.py)
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as a  # noqa: E402
import common as c  # noqa: E402

MYELOID = ['PTPRC', 'CD68', 'CSF1R', 'AIF1', 'ITGAM', 'TYROBP', 'FCER1G']  # composition_confound.py
MACROPHAGE = ['CD163', 'MRC1', 'MARCO', 'MSR1', 'C1QA', 'C1QB', 'CD14']
LOWER_LIMB = ['HOTAIR', 'HOXC11', 'HOXC12', 'HOXC13']
SETS = {'TCA': ['CS', 'ACO2', 'IDH3A', 'IDH3B', 'IDH3G', 'OGDH', 'DLST', 'SUCLG1', 'SUCLA2', 'FH', 'MDH2'],
        'beta-oxidation': ['ACADM', 'ACADVL', 'ACADL', 'HADHA', 'HADHB', 'CPT1A', 'CPT2', 'ACAA2',
                           'ETFA', 'ETFB', 'ETFDH', 'HADH']}
rows = []


def say(part, what, **kw):
    rows.append({'part': part, 'what': what, **{k: round(float(v), 4) for k, v in kw.items()}})
    print(part, '|', what, '|', ', '.join('%s=%.4g' % (k, v) for k, v in kw.items()))


def mean_of(M, genes):
    return M.loc[[g for g in genes if g in M.index]].mean(axis=0)


def main():
    S = c.samples('PRJNA940039')
    cnt = c.gene_counts(S.index)
    L, F = c.logcpm(cnt), c.fractions(cnt)
    run = {(r.subject, r.site): i for i, r in S.iterrows()}
    grp = S.groupby('subject')['group'].first()
    P = [s for s in grp.index if (s, 'thigh') in run and (s, 'abdomen') in run]
    T, A = [run[s, 'thigh'] for s in P], [run[s, 'abdomen'] for s in P]
    lip = (grp[P] == 'lipedema').values
    score = {'NNLS myeloid': F.myeloid_total, '7-gene myeloid': mean_of(L, MYELOID),
             '7-gene macrophage': mean_of(L, MACROPHAGE)}
    for k, s in score.items():
        d = s[T].values - s[A].values
        obs = abs(d[lip].mean() - d[~lip].mean())
        perm = [abs(np.delete(d, q).mean() - d[list(q)].mean()) >= obs - 1e-12
                for q in itertools.combinations(range(len(d)), int((~lip).sum()))]
        loo = max(a.simple(np.delete(d, i), np.delete(lip, i))['p'] for i in range(len(d)))
        say('A', k + ' interaction', shift_lipedema=d[lip].mean(), shift_control=d[~lip].mean(),
            p=a.simple(d, lip)['p'], perm_p=np.mean(perm), worst_leave_one_out_p=loo)

    e2s = {}
    for line in open(os.path.join(c.RAW, 'ens2sym.tsv')):
        f = line.rstrip('\n').split('\t')
        e2s.setdefault(f[0], f[1])
    G = pd.read_csv(os.path.join(c.RAW, 'GSE274137_LIP_counts.txt.gz'), sep='\t', index_col=0)
    G = G.groupby([e2s.get(i.split('.')[0], '') for i in G.index]).sum().drop(index='')
    LG, FG = c.logcpm(G, 10), c.fractions(G)
    pw = sorted({x.split('Pre')[0] for x in G if 'Pre' in x})
    for k, s in (('NNLS myeloid', FG.myeloid_total), ('7-gene myeloid', mean_of(LG, MYELOID)),
                 ('7-gene macrophage', mean_of(LG, MACROPHAGE))):
        d = (s[[p + 'Pre_Human_femoral_fat' for p in pw]].values
             - s[[p + 'Pre_Human_abdominal_fat' for p in pw]].values)
        say('A', k + ' shift in GSE274137 lipedema', shift_lipedema=d.mean(), p=stats.ttest_1samp(d, 0).pvalue)

    num = S.subject.str[2:].astype(int)
    first = num[S.group == 'control'].min()
    for w in ('thigh', 'abdomen'):
        r = S.index[(S.site == w) & (num >= 453)]
        g = (S.loc[r, 'group'] == 'lipedema').values
        o = a.omnibus(L[r].values, g, False)
        say('B', '%s case-control, subject numbers >= 453 (first control is %d)' % (w, first),
            n_lipedema=g.sum(), n_control=(~g).sum(), n_p01=o[0], null_median=o[1], perm_p=o[2])
        r = S.index[(S.site == w) & (S.group == 'lipedema')]
        o = a.omnibus(L[r].values, (num[r] >= 453).values, False)
        say('B', w + ' within lipedema, subject numbers >= 453 v lower', n_p01=o[0], null_median=o[1], perm_p=o[2])

    S2 = c.samples('PRJEB94074')
    B, g2 = c.gene_counts(S2.index), (S2.group == 'lipedema').values
    for norm, M in (('TMM', c.logcpm(B, 4)), ('library size', np.log2(B / B.sum(axis=0) * 1e6 + 1))):
        sets = {'OXPHOS': list(M.index[M.index.str.match(a.OXPHOS)]), **SETS, 'AKT1': ['AKT1']}
        for k, v in sets.items():
            V = M.loc[[x for x in v if x in M.index]].values
            m = V.mean(axis=0)
            obs = m[g2].mean() - m[~g2].mean()
            null = [abs(m[list(q)].mean() - np.delete(m, q).mean()) >= abs(obs) - 1e-12
                    for q in itertools.combinations(range(8), 4)]
            say('C', 'PRJEB94074 %s, %s' % (k, norm), log2FC=obs, genes=len(V),
                genes_up=(V[:, g2].mean(axis=1) > V[:, ~g2].mean(axis=1)).sum(), perm_p=np.mean(null))

    ll = (cnt / cnt.sum(axis=0) * 1e6).loc[LOWER_LIMB].sum(axis=0)
    for w in ('thigh', 'abdomen'):
        v = ll[S.index[S.site == w]]
        say('D', 'summed CPM of HOTAIR+HOXC11+HOXC12+HOXC13, PRJNA940039 ' + w, low=v.min(), median=v.median(), high=v.max())
    l2 = (B / B.sum(axis=0) * 1e6).loc[LOWER_LIMB].sum(axis=0)
    for r, s in S2.iterrows():
        say('D', 'same, PRJEB94074 ' + s.subject, cpm=l2[r], HOXC10=B.loc['HOXC10', r] / B[r].sum() * 1e6,
            est_counts=B.loc[LOWER_LIMB, r].sum())

    keep = [i for i, s in enumerate(P) if s != 'UA0469']
    D = L[T].values - L[A].values
    o = a.omnibus(D[:, keep], lip[keep], True)
    say('E', 'T1 without UA0469', n_p01=o[0], null_median=o[1], perm_p=o[2])
    x = a.two_group(D[:, keep], lip[keep])
    x.index = L.index
    say('E', 'T4 without UA0469', smallest_p=x.loc[a.PANEL, 'p'].min(), genes_fdr10=(c.bh(x['p']) < 0.10).sum())
    for w in ('thigh', 'abdomen'):
        r = S.index[(S.site == w) & (S.subject != 'UA0469')]
        o = a.omnibus(L[r].values, (S.loc[r, 'group'] == 'lipedema').values, False)
        say('E', 'T2 %s without UA0469' % w, n_p01=o[0], null_median=o[1], perm_p=o[2])
    ox = L[L.index.str.match(a.OXPHOS)]
    ox = ox.sub(ox.mean(axis=1), axis=0).div(ox.std(axis=1), axis=0).mean(axis=0)
    for name, v in (('T6 myeloid', F['myeloid_total']), ('T5 OXPHOS', ox)):
        say('E', name + ' interaction without UA0469', p=a.simple((v[T].values - v[A].values)[keep], lip[keep])['p'])
        for w in ('thigh', 'abdomen'):
            r = S.index[(S.site == w) & (S.subject != 'UA0469')]
            say('E', '%s %s without UA0469' % (name, w),
                p=a.simple(v[r].values, (S.loc[r, 'group'] == 'lipedema').values)['p'])
    pd.DataFrame(rows).to_csv(os.path.join(c.OUT, 'followups.csv'), index=False)


if __name__ == '__main__':
    main()
