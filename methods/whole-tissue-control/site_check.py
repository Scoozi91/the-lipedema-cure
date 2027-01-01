#!/usr/bin/env python3
"""S1-S3: were PRJEB94074's controls taken from the leg? (PRESPECIFIED.md, Amendment 1)

Run after analyse.py, which writes gene_table.csv.
Outputs  data-processed/whole-tissue-control/S1_body_site.csv, S2_results.csv
Run:     python3 -I methods/whole-tissue-control/site_check.py
"""
import itertools
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

GENES = ['HOXC10', 'HOXC11', 'HOTAIR', 'HOXC9', 'HOXA5', 'HOXA10', 'HOXD10', 'HOXB7', 'TBX5', 'PITX1', 'TBX15',
         'KRT5', 'KRT14', 'KRT17', 'KRT19', 'ELF5', 'SCGB2A2', 'XIST', 'ADIPOQ']


def main():
    S, S2 = c.samples('PRJNA940039'), c.samples('PRJEB94074')
    A, B = c.gene_counts(S.index), c.gene_counts(S2.index)
    cpmA, cpmB = A / A.sum(axis=0) * 1e6, B / B.sum(axis=0) * 1e6
    t = pd.concat([S.join(cpmA.loc[GENES].T), S2.join(cpmB.loc[GENES].T)])
    t.drop(columns=['material', 'read_pairs']).round(3).to_csv(os.path.join(c.OUT, 'S1_body_site.csv'))
    print(t.groupby(['project', 'site', 'group'])[GENES].median().round(2).T.to_string())
    print(t[t.project == 'PRJEB94074'].set_index('subject')[GENES].round(2).T.to_string())

    tab = pd.read_csv(os.path.join(c.OUT, 'gene_table.csv'), index_col=0)
    L = c.logcpm(B, 4)
    j = L.index.intersection(tab.index)
    Y = L.loc[j].values
    lip = (S2.group == 'lipedema').values
    diff = lambda g: Y[:, g].mean(axis=1) - Y[:, ~g].mean(axis=1)  # noqa: E731
    d = diff(lip)
    rows = []
    for name, sel in (('all genes', np.ones(len(j), bool)),
                      ('depot genes in control women, FDR<0.05', (tab.loc[j, 'depot_control_fdr'] < 0.05).values)):
        ref = {k: tab.loc[j, v].values[sel] for k, v in
               (('a_control_depot', 'depot_control_log2FC'), ('b_thigh_case_control', 'case_control_thigh_log2FC'))}
        null = []
        for s in itertools.combinations(range(8), 4):
            g = np.zeros(8, bool)
            g[list(s)] = True
            null.append(np.corrcoef(diff(g)[sel], ref['a_control_depot'])[0, 1])
        ra = np.corrcoef(d[sel], ref['a_control_depot'])[0, 1]
        rows.append({'genes': name, 'n': int(sel.sum()), 'r_control_depot': ra,
                     'perm_p_one_sided': float(np.mean(np.array(null) >= ra - 1e-12)), 'relabellings': len(null),
                     'r_thigh_case_control': np.corrcoef(d[sel], ref['b_thigh_case_control'])[0, 1]})
    R = pd.DataFrame(rows)
    R.round(4).to_csv(os.path.join(c.OUT, 'S2_results.csv'), index=False)
    print(R.round(4).to_string())
    print(tab.loc['AKT1'].round(4).to_string())


if __name__ == '__main__':
    main()
