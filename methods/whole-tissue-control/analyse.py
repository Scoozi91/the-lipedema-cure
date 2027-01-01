#!/usr/bin/env python3
"""The pre-specified tests T0-T6 (see PRESPECIFIED.md), PRJNA940039 and PRJEB94074.

Inputs   WORK/q/<run>/abundance.tsv, WORK/ref/t2g.tsv   -- quantify.sh, make_t2g.py
         RAW_DIR/GSE274137_LIP_counts.txt.gz, ens2sym.tsv, ref/emont_sat_pseudobulk_cpm.csv
Outputs  data-processed/whole-tissue-control/*.csv
Run:     python3 -I methods/whole-tissue-control/analyse.py
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

RNG = np.random.default_rng(20261231)
PANEL = ['CYP19A1', 'GREB1', 'PRG4', 'HS3ST2', 'COL4A4', 'HPSE', 'HAS2', 'CACNA2D1',
         'PIK3CG', 'VEGFC', 'ANGPTL8', 'SCN7A']
OXPHOS = (r'^(NDUF[ABCSV]\d+[A-Z]?\d?|SDH[A-D]|UQCR(C1|C2|FS1|B|H|Q|10|11)|CYC1|'
          r'COX(4I1|4I2|5A|5B|6A1|6A2|6B1|6C|7A1|7A2|7B|7C|8A)|'
          r'ATP5(F1[A-E]|MC[1-3]|ME|MF|MG|MJ|MK|PB|PD|PF|PO))$')
GENOTYPE = ['GSTM1', 'HLA-DRB4', 'HLA-DRB5', 'ERAP2']
results = []


def say(test, contrast, **kw):
    results.append({'test': test, 'contrast': contrast,
                    **{k: (round(float(v), 5) if isinstance(v, (float, np.floating)) else v)
                       for k, v in kw.items()}})
    print(test, '|', contrast, '|', ', '.join(
        '%s=%s' % (k, ('%.4g' % v) if isinstance(v, (float, np.floating)) else v)
        for k, v in kw.items()), flush=True)


def two_group(Y, lip, cov=None):
    X = np.column_stack([np.ones(len(lip)), lip.astype(float)]
                        + ([] if cov is None else [cov - cov.mean(axis=0)]))
    return c.moderated_t(Y, X, 1)


def omnibus(Y, lip, exhaustive):
    n, k = len(lip), int((~lip).sum())
    obs = int((two_group(Y, lip)['p'] < 0.01).sum())
    sets = (itertools.combinations(range(n), k) if exhaustive
            else (RNG.choice(n, k, replace=False) for _ in range(5000)))
    null = []
    for s in sets:
        g = np.ones(n, bool)
        g[list(s)] = False
        null.append(int((two_group(Y, g)['p'] < 0.01).sum()))
    null = np.array(null)
    p = (null >= obs).mean() if exhaustive else ((null >= obs).sum() + 1) / (len(null) + 1)
    return obs, float(np.median(null)), float(p), len(null)


def simple(y, lip, cov=None):
    """Ordinary least squares, one outcome: effect, 95% CI, p."""
    X = np.column_stack([np.ones(len(y)), lip.astype(float)]
                        + ([] if cov is None else [cov - np.mean(cov, axis=0)]))
    XtXi = np.linalg.inv(X.T @ X)
    b = XtXi @ X.T @ y
    df = len(y) - X.shape[1]
    se = np.sqrt(((y - X @ b) ** 2).sum() / df * XtXi[1, 1])
    h = stats.t.isf(0.025, df) * se
    return {'effect': b[1], 'ci_low': b[1] - h, 'ci_high': b[1] + h,
            'p': 2 * stats.t.sf(abs(b[1] / se), df)}


def main():
    S = c.samples('PRJNA940039')
    cnt = c.gene_counts(S.index)
    L = c.logcpm(cnt)
    F = c.fractions(cnt)
    print('libraries %d, genes kept %d' % (L.shape[1], L.shape[0]))
    S.join(F.round(5)).to_csv(os.path.join(c.OUT, 'cell_fractions.csv'))
    run = {(r.subject, r.site): i for i, r in S.iterrows()}
    grp = S.groupby('subject')['group'].first()
    pairs = [s for s in grp.index if (s, 'thigh') in run and (s, 'abdomen') in run]
    T, A = [run[s, 'thigh'] for s in pairs], [run[s, 'abdomen'] for s in pairs]
    lip = (grp[pairs] == 'lipedema').values

    # ---- T0: labels -----------------------------------------------------------
    allg = np.log2(cnt / cnt.sum(axis=0) * 1e6 + 1)
    t0 = pd.DataFrame({'group': grp[pairs]})
    for g in ('HOXA5', 'HOXC10', 'XIST'):
        t0[g + '_thigh_minus_abdomen'] = allg.loc[g, T].values - allg.loc[g, A].values
    for g in GENOTYPE:
        t0[g + '_abdomen'], t0[g + '_thigh'] = allg.loc[g, A].values, allg.loc[g, T].values
    t0.round(2).to_csv(os.path.join(c.OUT, 'T0_label_checks.csv'))
    print(t0.round(2).to_string())
    bad = t0[(t0.HOXA5_thigh_minus_abdomen >= 0) | (t0.HOXC10_thigh_minus_abdomen <= 0)].index
    say('T0', 'pairs failing HOX check', n=len(bad), who=' '.join(bad))

    # ---- T1/T2: omnibus -------------------------------------------------------
    D = L[T].values - L[A].values
    o = omnibus(D, lip, True)
    say('T1', 'interaction 9v6', genes=len(L), n_p01=o[0], null_median=o[1], perm_p=o[2], n_perm=o[3])
    site = {}
    for w in ('thigh', 'abdomen'):
        r = S.index[S.site == w]
        g = (S.loc[r, 'group'] == 'lipedema').values
        site[w] = (r, g)
        o = omnibus(L[r].values, g, False)
        say('T2', w + ' %dv%d' % (g.sum(), (~g).sum()), n_p01=o[0], null_median=o[1], perm_p=o[2], n_perm=o[3])

    # ---- full gene table ------------------------------------------------------
    cov = ['adipocyte', 'myeloid_total']
    dF = F.loc[T, cov].values - F.loc[A, cov].values
    tab = pd.DataFrame(index=L.index)
    tab['mean_log2cpm'] = L.mean(axis=1)

    def put(name, r):
        for k in ('log2FC', 'p'):
            tab[name + '_' + k] = r[k].values
        tab[name + '_fdr'] = c.bh(r['p'])
    for name, m in (('depot_lipedema', lip), ('depot_control', ~lip)):
        put(name, c.moderated_t(D[:, m], np.ones((m.sum(), 1)), 0))
    inter = two_group(D, lip)
    put('interaction', inter)
    put('interaction_adj', two_group(D, lip, dF))
    for w, (r, g) in site.items():
        put('case_control_' + w, two_group(L[r].values, g))
        put('case_control_' + w + '_adj', two_group(L[r].values, g, F.loc[r, cov].values))
    loo = np.max([two_group(np.delete(D, i, 1), np.delete(lip, i))['p'].values
                  for i in range(len(lip))], axis=0)
    tab['interaction_worst_leave_one_out_p'] = loo

    # ---- PRJEB94074 -----------------------------------------------------------
    S2 = c.samples('PRJEB94074')
    cnt2 = c.gene_counts(S2.index)
    L2, F2 = c.logcpm(cnt2, 4), c.fractions(cnt2)
    S2.join(F2.round(5)).to_csv(os.path.join(c.OUT, 'cell_fractions_PRJEB94074.csv'))
    g2 = (S2.group == 'lipedema').values
    rep = two_group(L2.values, g2)
    rep.index = L2.index
    tab['PRJEB94074_log2FC'], tab['PRJEB94074_p'] = rep['log2FC'], rep['p']
    tab.round(5).to_csv(os.path.join(c.OUT, 'gene_table.csv'))
    n = {k: int((tab[k] < 0.05).sum()) for k in tab if k.endswith('_fdr')}
    print('genes at FDR < 0.05:', n)
    for k, v in n.items():
        say('genes FDR<0.05', k[:-4], n=v)
    cand = tab[(tab.interaction_fdr < 0.10) & (tab.interaction_adj_p < 0.05)
               & (tab.interaction_worst_leave_one_out_p < 0.05)
               & (np.sign(tab.case_control_thigh_log2FC) == np.sign(tab.PRJEB94074_log2FC))]
    say('candidate rule', 'interaction', fdr10=int((tab.interaction_fdr < 0.10).sum()),
        passed_all=len(cand), genes=' '.join(cand.index[:40]))

    both = tab.dropna(subset=['PRJEB94074_log2FC'])
    for w in ('thigh', 'abdomen'):
        say('replication', w + ' case-control vs PRJEB94074 leg',
            r=np.corrcoef(both['case_control_%s_log2FC' % w], both.PRJEB94074_log2FC)[0, 1], genes=len(both))

    # ---- T3: the retraction, tissue matched ------------------------------------
    e2s = {}
    for line in open(os.path.join(c.RAW, 'ens2sym.tsv')):
        f = line.rstrip('\n').split('\t')
        e2s.setdefault(f[0], f[1])
    G = pd.read_csv(os.path.join(c.RAW, 'GSE274137_LIP_counts.txt.gz'), sep='\t', index_col=0)
    G = G.groupby([e2s.get(i.split('.')[0], '') for i in G.index]).sum().drop(index='')
    LG = c.logcpm(G, 10)
    pw = sorted({x.split('Pre')[0] for x in G if 'Pre' in x})
    DG = (LG[[p + 'Pre_Human_femoral_fat' for p in pw]].values
          - LG[[p + 'Pre_Human_abdominal_fat' for p in pw]].values)
    rg = c.moderated_t(DG, np.ones((len(pw), 1)), 0)
    rg.index = LG.index
    rg['fdr'] = c.bh(rg['p'])
    j = rg.index.intersection(L.index)
    sig = rg.loc[j].index[rg.loc[j, 'fdr'] < 0.05]
    Ds = pd.DataFrame(D, index=L.index).loc[sig].values
    x = rg.loc[sig, 'log2FC'].values
    li = np.where(lip)[0]
    res = [np.corrcoef(x, Ds[:, list(s)].mean(axis=1))[0, 1]
           for s in itertools.combinations(li, int((~lip).sum()))]
    ctl = Ds[:, ~lip].mean(axis=1)
    say('T3', 'GSE274137 depot effect vs PRJNA940039 controls', genes=len(sig),
        r_control=np.corrcoef(x, ctl)[0, 1], r_lipedema_6_median=float(np.median(res)),
        r_lipedema_6_low=float(np.quantile(res, 0.025)), r_lipedema_6_high=float(np.quantile(res, 0.975)),
        same_direction_control=float((np.sign(x) == np.sign(ctl)).mean()),
        r_lipedema_all9=np.corrcoef(x, Ds[:, lip].mean(axis=1))[0, 1],
        slope_control=float(np.polyfit(x, ctl, 1)[0]),
        slope_lipedema=float(np.polyfit(x, Ds[:, lip].mean(axis=1), 1)[0]))

    # ---- T4: panel ------------------------------------------------------------
    inter.index = L.index
    pn = [g for g in PANEL if g in L.index]
    q = inter.loc[pn].copy()
    order = q['p'].sort_values().index
    run_max, holm = 0, {}
    for i, g in enumerate(order):
        run_max = max(run_max, min(1, q.loc[g, 'p'] * (len(PANEL) - i)))
        holm[g] = run_max
    q['holm_p'] = pd.Series(holm)
    q = q.join(tab[['depot_lipedema_log2FC', 'depot_control_log2FC', 'depot_control_p',
                    'interaction_adj_log2FC', 'interaction_adj_p',
                    'case_control_thigh_log2FC', 'case_control_thigh_p']])
    q.drop(columns='t').round(4).to_csv(os.path.join(c.OUT, 'T4_panel.csv'))
    print(q.round(3).to_string())
    say('T4', 'panel', measurable=len(pn), missing=' '.join(set(PANEL) - set(pn)),
        holm_significant=int((q.holm_p < 0.05).sum()))

    # ---- T5: OXPHOS -----------------------------------------------------------
    def score(M):
        ox = M[M.index.str.match(OXPHOS)]
        return ox.sub(ox.mean(axis=1), axis=0).div(ox.std(axis=1), axis=0).mean(axis=0), len(ox)
    sc, k = score(L)
    for w, (r, g) in site.items():
        say('T5', w, genes=k, **simple(sc[r].values, g))
        say('T5', w + ', adipocyte-adjusted', genes=k, **simple(sc[r].values, g, F.loc[r, ['adipocyte']].values))
    d = sc[T].values - sc[A].values
    say('T5', 'interaction', genes=k, **simple(d, lip))
    say('T5', 'interaction, adipocyte-adjusted', genes=k, **simple(d, lip, dF[:, :1]))
    sc2, k2 = score(L2)
    say('T5', 'PRJEB94074', genes=k2, **simple(sc2.values, g2))
    say('T5', 'PRJEB94074, adipocyte-adjusted', genes=k2, **simple(sc2.values, g2, F2[['adipocyte']].values))

    # ---- T6: composition --------------------------------------------------------
    for v in ('myeloid_total', 'adipocyte'):
        name = 'T6' if v == 'myeloid_total' else 'T6 (context)'
        for w, (r, g) in site.items():
            say(name, v + ' ' + w, **simple(F.loc[r, v].values, g))
        say(name, v + ' interaction', **simple(F.loc[T, v].values - F.loc[A, v].values, lip))
        say(name, v + ' PRJEB94074', **simple(F2[v].values, g2))
    pd.DataFrame(results).to_csv(os.path.join(c.OUT, 'test_results.csv'), index=False)


if __name__ == '__main__':
    main()
