#!/usr/bin/env python3
"""W1 and R1 (PRESPECIFIED.md): weight loss x depot, and depth outliers, in GSE274137.

Uses the repository's original method (log2 CPM+1, paired t) so that R1 is a
like-for-like rerun of methods/depot-paired.
Output   data-processed/whole-tissue-control/W1_R1_GSE274137.csv
Run:     python3 -I methods/whole-tissue-control/gse274137_secondary.py
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

PROC = os.path.join(c.ROOT, 'data-processed', 'depot-paired')


def main():
    d = pd.read_csv(os.path.join(c.RAW, 'GSE274137_LIP_counts.txt.gz'), sep='\t', index_col=0)
    d.columns = [x.replace('_Human_', '_').replace('_fat', '') for x in d.columns]
    cpm = d / d.sum(axis=0) * 1e6
    lg = np.log2(cpm + 1)
    print((d.sum(axis=0) / 1e6).round(1).sort_values().head(5).to_dict())
    rows = []
    sites = ('Pre_femoral', 'Pre_abdominal', 'Post_femoral', 'Post_abdominal')
    for drop in ((), ('LIP-12', 'LIP-16')):
        P = [p for p in sorted({x[:6] for x in d}) if all(p + s in d for s in sites) and p not in drop]
        x = lg[(cpm[[q for q in d if q[:6] in P]] > 1).sum(axis=1) >= 10]
        D = np.column_stack([(x[p + sites[2]] - x[p + sites[0]]) - (x[p + sites[3]] - x[p + sites[1]]) for p in P])
        n = len(P)

        def count(s):
            return int((stats.ttest_1samp(D * s, 0, axis=1).pvalue < 0.01).sum())
        obs = count(np.ones(n))
        null = [count(np.array(s)) for s in itertools.product([1, -1], repeat=n)]
        q = c.bh(stats.ttest_1samp(D, 0, axis=1).pvalue)
        rows.append({'test': 'W1 time x depot', 'dropped': ' '.join(drop), 'women': n, 'genes': len(x),
                     'n_p01': obs, 'null_median': np.median(null), 'perm_p': np.mean(np.array(null) >= obs),
                     'fdr05': int((q < 0.05).sum())})
    ctl = pd.read_csv(os.path.join(PROC, 'lipedema_vs_GSE143448_control.csv'), index_col=0)
    pre = pd.read_csv(os.path.join(PROC, 'femoral_vs_abdominal_Pre.csv'), index_col=0)
    assert int((pre['fdr'] < 0.05).sum()) == 530
    e2s = {}
    for line in open(os.path.join(c.RAW, 'ens2sym.tsv')):
        f = line.rstrip('\n').split('\t')
        e2s.setdefault(f[0], f[1])
    x = lg[(cpm > 1).sum(axis=1) >= 10]
    sym = np.array([e2s.get(i.split('.')[0], '') for i in x.index])
    for drop in ((), ('LIP-12',), ('LIP-11', 'LIP-12')):
        P = [p for p in sorted({q[:6] for q in d if 'Pre' in q}) if p not in drop]
        D = np.column_stack([x[p + 'Pre_femoral'] - x[p + 'Pre_abdominal'] for p in P])
        fdr = c.bh(np.nan_to_num(stats.ttest_1samp(D, 0, axis=1).pvalue, nan=1))
        t = pd.DataFrame({'sym': sym, 'lfc': D.mean(axis=1), 'fdr': fdr}).drop_duplicates('sym').set_index('sym')
        j = t.join(ctl['ctrl_log2FC'], how='inner')
        j = j[j.fdr < 0.05]
        rows.append({'test': 'R1 depot effect v GSE143448 controls', 'dropped': ' '.join(drop), 'women': len(P),
                     'genes': len(x), 'fdr05': int((fdr < 0.05).sum()), 'genes_compared': len(j),
                     'r_control': np.corrcoef(j.lfc, j.ctrl_log2FC)[0, 1],
                     'same_direction': (np.sign(j.lfc) == np.sign(j.ctrl_log2FC)).mean()})
    R = pd.DataFrame(rows).round(4)
    R.to_csv(os.path.join(c.OUT, 'W1_R1_GSE274137.csv'), index=False)
    print(R.to_string())


if __name__ == '__main__':
    main()
