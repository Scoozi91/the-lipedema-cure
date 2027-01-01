#!/usr/bin/env python3
"""Does our PRJEB94074 re-quantification match the paper's own results table? (post hoc)

Reads Table S2 (differentially expressed genes, lipedema v control) of Santella 2026,
PMC12911300, file 12967_2026_7726_MOESM4_ESM.xlsx. The paper is CC BY-NC-ND, so the table
is read from the publisher's copy and only summary counts are saved here:
  https://pmc-oa-opendata.s3.amazonaws.com/PMC12911300.1/12967_2026_7726_MOESM4_ESM.xlsx
Output   data-processed/whole-tissue-control/published_table_check.csv
Run:     python3 -I methods/whole-tissue-control/published_table_check.py TABLE_S2.xlsx
"""
import os
import sys

import openpyxl
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse as a  # noqa: E402
import common as c  # noqa: E402
import followups as f  # noqa: E402


def main(path):
    rows = list(openpyxl.load_workbook(path, read_only=True).worksheets[0].iter_rows(values_only=True))[3:]
    d = pd.Series({r[0]: r[1] for r in rows if r[0] and isinstance(r[1], (int, float))})
    ours = pd.read_csv(os.path.join(c.OUT, 'gene_table.csv'), index_col=0).PRJEB94074_log2FC.dropna()
    sets = {'all listed genes': d.index, 'OXPHOS': d.index[d.index.str.match(a.OXPHOS)], 'AKT1': ['AKT1'],
            **{k: d.index.intersection(v) for k, v in f.SETS.items()}}
    out = []
    for name, g in sets.items():
        x = d[g]
        j = x.index.intersection(ours.index)
        out.append({'genes': name, 'listed': len(x), 'higher_in_lipedema': int((x > 0).sum()),
                    'lower_in_lipedema': int((x < 0).sum()), 'mean_published_log2FC': round(x.mean(), 3),
                    'also_in_our_table': len(j), 'same_direction_as_ours': int(((x[j] > 0) == (ours[j] > 0)).sum()),
                    'r_with_ours': round(x[j].corr(ours[j]), 3) if len(j) > 3 else ''})
    R = pd.DataFrame(out)
    R.to_csv(os.path.join(c.OUT, 'published_table_check.csv'), index=False)
    print(R.to_string())


if __name__ == '__main__':
    main(sys.argv[1])
