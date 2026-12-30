#!/usr/bin/env python3
"""Rank the LINCS hits by how much human safety data already exists for them.

For each reproducible hit, query ClinicalTrials.gov (API v2) for interventional
studies naming that compound, and record how many there are and the highest
phase reached. That is a crude but honest proxy for "how much do we already know
about giving this to people": a compound with hundreds of phase 3 and 4 trials
carries a very different repurposing risk from a tool compound with none.

Deliberately NOT used as evidence of efficacy. A drug with 400 trials is a drug
we could test sooner, not a drug more likely to work.

Output: safety_ranked.csv
"""
import os, sys, time, json, urllib.parse
import pandas as pd, requests

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/repurposing/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'repurposing'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://clinicaltrials.gov/api/v2/studies'
PHASE_RANK = {'PHASE4': 4, 'PHASE3': 3, 'PHASE2': 2, 'PHASE1': 1,
              'EARLY_PHASE1': 0.5, 'NA': 0}


def query(name, tries=3):
    """Interventional studies whose intervention names this compound."""
    params = {'query.intr': name, 'filter.advanced': 'AREA[StudyType]INTERVENTIONAL',
              'countTotal': 'true', 'pageSize': 100,
              'fields': 'NCTId,Phase,OverallStatus,Condition'}
    for a in range(tries):
        try:
            r = requests.get(API, params=params, timeout=45)
            if r.status_code == 200:
                return r.json()
            time.sleep(2 + 3 * a)
        except Exception:
            time.sleep(2 + 3 * a)
    return None


def summarise(name):
    j = query(name)
    if j is None:
        return dict(n_trials=None, max_phase=None, phase3plus=None, conditions='')
    total = j.get('totalCount', 0)
    phases, conds = [], set()
    for s in j.get('studies', []):
        d = s.get('protocolSection', {})
        for p in d.get('designModule', {}).get('phases', []) or []:
            phases.append(PHASE_RANK.get(p, 0))
        for c in d.get('conditionsModule', {}).get('conditions', []) or []:
            conds.add(c)
    return dict(n_trials=total,
                max_phase=max(phases) if phases else 0,
                phase3plus=sum(1 for p in phases if p >= 3),
                conditions='; '.join(sorted(conds)[:8]))


def main():
    r = pd.read_csv(os.path.join(OUT, 'lincs_ranked.csv'))
    rep = r[r.reproducible].copy()
    # Keep the strongest per phenotype plus anything with >2 signatures, to avoid
    # burning several hundred API calls on single-dose noise.
    keep = pd.concat([
        rep.sort_values('selectivity', ascending=False).groupby('phenotype').head(25),
        rep[rep.n_signatures > 2],
    ]).drop_duplicates(['phenotype', 'pert_iname'])
    names = sorted(keep.pert_iname.unique())
    print(f'{len(names)} compounds to annotate', flush=True)

    out = {}
    for i, n in enumerate(names, 1):
        out[n] = summarise(n)
        print(f'  [{i}/{len(names)}] {n:24s} trials={out[n]["n_trials"]} '
              f'maxphase={out[n]["max_phase"]}', flush=True)
        time.sleep(0.4)

    ann = pd.DataFrame(out).T.rename_axis('pert_iname').reset_index()
    m = keep.merge(ann, on='pert_iname', how='left')
    m = m.sort_values(['phenotype', 'max_phase', 'selectivity'],
                      ascending=[True, False, False])
    m.to_csv(os.path.join(OUT, 'safety_ranked.csv'), index=False)
    print('\nwrote safety_ranked.csv')
    cols = ['phenotype', 'pert_iname', 'selectivity', 'selectivity_min',
            'n_signatures', 'global_magnitude', 'n_trials', 'max_phase', 'phase3plus']
    print(m[cols].to_string(index=False))


if __name__ == '__main__':
    main()
