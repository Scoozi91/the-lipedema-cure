#!/usr/bin/env python3
"""How restricted to the leg are the surviving candidates, across the whole body?

A depot contrast can only say "higher in leg fat than in abdominal fat". A
delivery address has to clear a much higher bar: higher in leg fat than in
*everything else*, because a systemic agent meets every tissue. This script asks
GTEx that question for the genes that survived composition correction.

One fact decides how to read the output, and it is easy to get wrong.
**GTEx's "Adipose - Subcutaneous" is leg fat.** The portal's own sampling note
is "Subcutaneous tissue beneath the leg's skin sample", and the companion skin
sample is taken 2 cm below the patella. "Muscle - Skeletal" is likewise "the
gastrocnemius muscle, 2 cm below the patella". So:

  - GTEx *can* answer "is this gene restricted to leg fat within the body",
    which is the question a delivery address has to pass.
  - GTEx *cannot* answer "is this gene higher in leg fat than in abdominal fat",
    because it holds no abdominal subcutaneous depot. The depot contrast stays
    with GSE274137 and GSE143448.
  - GTEx cannot compare leg muscle with arm muscle either: it samples only
    gastrocnemius.

Metrics per gene, from GTEx v8 median TPM across 54 tissues:
  rank_adipose_sq   where leg fat ranks among all tissues (1 = highest)
  ratio_to_next     leg fat divided by the highest *other* tissue. A real
                    address needs this well above 1; below 1 the gene is
                    more abundant somewhere else entirely
  ratio_to_median   leg fat divided by the median tissue
  n_within_half     how many other tissues sit at >=50% of leg fat. An agent
                    cannot tell those tissues from the target

ALB and ADIPOQ are included as calibrators: they show what genuine tissue
restriction looks like on these metrics, so the candidates can be read against
something rather than in the abstract.

Source   GTEx Portal API v8, https://gtexportal.org/api/v2 (public, no key).
         GTEx Consortium, *Science* 2020, doi:10.1126/science.aaz1776,
         PMID 32913098.

Output   data-processed/depot-surfaceome/gtex_specificity.csv

Run:  python3 -I methods/depot-surfaceome/gtex_specificity.py
"""
import json
import os
import time
import urllib.parse
import urllib.request

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC = os.path.join(ROOT, 'data-processed')
OUT = os.environ.get('OUT_DIR', os.path.join(PROC, 'depot-surfaceome'))
API = 'https://gtexportal.org/api/v2'
LEG_FAT = 'Adipose_Subcutaneous'
CALIBRATORS = ['ALB', 'ADIPOQ']
# Checked, not assumed: the script verifies these against the portal's own notes.
EXPECT_SITE = {'Adipose_Subcutaneous': "leg's skin",
               'Muscle_Skeletal': 'gastrocnemius'}


def get(path, **params):
    url = API + path + '?' + urllib.parse.urlencode(params, doseq=True)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return json.load(r)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))


def check_sampling_sites():
    """Fail loudly if GTEx ever changes what these tissue labels mean."""
    d = get('/dataset/tissueSiteDetail', page=0, itemsPerPage=100)
    sites = {r['tissueSiteDetailId']: (r.get('samplingSite') or '')
             for r in d.get('data', [])}
    for tid, needle in EXPECT_SITE.items():
        got = sites.get(tid, '')
        assert needle in got, \
            ('GTEx %s is now sampled at %r, which no longer contains %r. '
             'The leg-fat premise of this script must be re-checked.'
             % (tid, got, needle))
    print('sampling sites confirmed: %s = %r' % (LEG_FAT, sites[LEG_FAT]))
    print('                          Muscle_Skeletal = %r'
          % sites['Muscle_Skeletal'])


def candidate_genes():
    conc = pd.read_csv(os.path.join(OUT, 'concordant_depot_markers.csv'))
    legs = conc[conc.direction == 'leg']['symbol'].tolist()
    adj = pd.read_csv(os.path.join(OUT, 'composition_adjusted_depot_effects.csv'),
                      index_col=0)
    survived, fell = [], []
    for g in legs:
        if g in adj.index and adj.loc[g, 'adjusted_p'] < 0.05 \
                and adj.loc[g, 'adjusted_log2FC'] > 0:
            survived.append(g)
        else:
            fell.append(g)
    extra = [g for g in ('CD248', 'FAP', 'HOXC10', 'HOXA5') if g not in legs]
    return survived, fell, extra


def main():
    os.makedirs(OUT, exist_ok=True)
    check_sampling_sites()
    survived, fell, extra = candidate_genes()
    genes = survived + fell + extra + CALIBRATORS
    print('%d genes: %d survived adjustment, %d fell, %d reference, %d calibrator'
          % (len(genes), len(survived), len(fell), len(extra), len(CALIBRATORS)))

    gid = {}
    for g in genes:
        d = get('/reference/gene', geneId=g)
        hit = [r for r in d.get('data', []) if r['geneSymbol'].upper() == g.upper()]
        if hit:
            gid[g] = hit[0]['gencodeId']
        else:
            print('  no GTEx record for %s' % g)
        time.sleep(0.2)

    rows = []
    for g, gc in gid.items():
        d = get('/expression/medianGeneExpression', gencodeId=gc,
                datasetId='gtex_v8')
        med = {r['tissueSiteDetailId']: r['median'] for r in d.get('data', [])}
        if LEG_FAT not in med or not med:
            print('  no expression data for %s' % g)
            continue
        leg = med[LEG_FAT]
        others = {k: v for k, v in med.items() if k != LEG_FAT}
        top_other = max(others, key=others.get)
        vals = sorted(med.values(), reverse=True)
        rank = vals.index(leg) + 1
        median_tissue = pd.Series(list(med.values())).median()
        rows.append({
            'symbol': g,
            'group': ('survived' if g in survived else
                      'fell' if g in fell else
                      'calibrator' if g in CALIBRATORS else 'reference'),
            'leg_fat_tpm': round(leg, 2),
            'rank_adipose_sq': rank,
            'n_tissues': len(med),
            'highest_other_tissue': top_other,
            'highest_other_tpm': round(others[top_other], 2),
            'ratio_to_next': round(leg / others[top_other], 2)
            if others[top_other] else float('inf'),
            'ratio_to_median': round(leg / median_tissue, 2)
            if median_tissue else float('inf'),
            'n_within_half': int(sum(1 for v in others.values() if v >= 0.5 * leg)),
        })
        time.sleep(0.2)

    res = pd.DataFrame(rows).sort_values(
        ['group', 'ratio_to_next'], ascending=[True, False])
    res.to_csv(os.path.join(OUT, 'gtex_specificity.csv'), index=False)

    print('\n%-10s %-11s %9s %5s %7s %7s %6s  %s'
          % ('gene', 'group', 'leg TPM', 'rank', 'vs next', 'vs med',
             '>=50%', 'highest other tissue'))
    for _, r in res.iterrows():
        print('%-10s %-11s %9.1f %5d %7.2f %7.2f %6d  %s (%.0f)'
              % (r.symbol, r.group, r.leg_fat_tpm, r.rank_adipose_sq,
                 r.ratio_to_next, r.ratio_to_median, r.n_within_half,
                 r.highest_other_tissue, r.highest_other_tpm))

    top = res[res.rank_adipose_sq == 1]
    print('\nranked first in leg fat across all %d GTEx tissues: %d of %d'
          % (int(res.n_tissues.iloc[0]), len(top), len(res)))
    print('of those, more than 2x the next tissue: %d'
          % int((top.ratio_to_next > 2).sum()))
    print('\nwrote', os.path.join(OUT, 'gtex_specificity.csv'))


if __name__ == '__main__':
    main()
