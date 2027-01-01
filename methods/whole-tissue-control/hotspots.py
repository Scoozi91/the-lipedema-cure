#!/usr/bin/env python3
"""T7: overgrowth hotspot substitutions in RNA-seq reads (see PRESPECIFIED.md).

Inputs   WORK/hot/<run>.tsv from kmer_scan; WORK/hotspot_kmers.tsv
Outputs  data-processed/whole-tissue-control/T7_hotspots.csv
Run:     python3 -I methods/whole-tissue-control/hotspots.py
"""
import collections
import os
import sys

import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

MIN_Q, MIN_READS, MIN_FRACTION = 30, 4, 0.01


def lod(depth):
    """Smallest true fraction giving >= MIN_READS mutant pairs with 80% probability."""
    if depth < MIN_READS:
        return float('nan')
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if stats.binom.sf(MIN_READS - 1, depth, mid) < 0.8 else (lo, mid)
    return max(hi, MIN_FRACTION)


def main():
    kinds = collections.defaultdict(lambda: collections.defaultdict(list))
    for line in open(os.path.join(c.WORK, 'hotspot_kmers.tsv')):
        gene, change, kind, name = line.split('\t')[0].split(':')
        kinds[gene + ' ' + change][kind].append(':'.join((gene, change, kind, name)))
    rows = []
    for project in ('PRJNA940039', 'PRJNA946154'):
        S = c.samples(project)
        for run, s in S.iterrows():
            path = os.path.join(c.WORK, 'hot', run + '.tsv')
            if not os.path.exists(path):
                print('missing', run)
                continue
            seen = collections.defaultdict(set)
            for line in open(path):
                k, read, q = line.rstrip('\n').split('\t')
                if int(q) >= MIN_Q:
                    seen[k].add(read)
            for site, kk in kinds.items():
                n = {k: len(seen[k]) for v in kk.values() for k in v}
                depth = sum(n.values())
                for m in kk['mut']:
                    rows.append({'project': project, 'run': run, 'subject': s.subject, 'group': s['group'],
                                 'site': s.site, 'hotspot': site.split()[0] + ' ' + m.split(':')[-1],
                                 'read_pairs_covering': depth, 'mutant_pairs': n[m],
                                 'background_pairs': sum(n[k] for k in kk['bg']),
                                 'background_types': len(kk['bg'])})
    R = pd.DataFrame(rows)
    err = {h: (g.background_pairs.sum() + 1) / (g.read_pairs_covering.sum() * g.background_types.iloc[0] + 1)
           for h, g in R.groupby('hotspot')}
    R['fraction'] = (R.mutant_pairs / R.read_pairs_covering).round(5)
    R['p_vs_background'] = stats.binom.sf(R.mutant_pairs - 1, R.read_pairs_covering, R.hotspot.map(err))
    R['detectable_fraction'] = [round(lod(d), 4) for d in R.read_pairs_covering]
    R['called'] = ((R.mutant_pairs >= MIN_READS) & (R.fraction >= MIN_FRACTION)
                   & (R.p_vs_background < 0.05 / len(R)))
    R.to_csv(os.path.join(c.OUT, 'T7_hotspots.csv'), index=False, float_format='%.4g')
    print(R.groupby(['project', 'hotspot']).agg(
        libraries=('run', 'size'), median_depth=('read_pairs_covering', 'median'),
        min_depth=('read_pairs_covering', 'min'), mutant=('mutant_pairs', 'sum'),
        max_mutant=('mutant_pairs', 'max'), background=('background_pairs', 'sum'),
        median_detectable=('detectable_fraction', 'median'), called=('called', 'sum')).to_string())
    print(R[(R.called) | (R.mutant_pairs >= 3)].to_string())


if __name__ == '__main__':
    main()
