#!/usr/bin/env python3
"""Audit the eight E-Flux predictions against the no-floor reconstruction.

Reads nofloor_content.csv and nofloor_flux.csv (written by rebuild_no_floor.py)
and asks two separate questions:

1. STRUCTURE -- is the subsystem over-represented among the reactions that the
   affected depot's transcriptome supports and the spared depot's does not?
   Tested with a Fisher exact test per subsystem per threshold. This is the
   question an extraction method can actually answer.

2. FLUX -- does predicted flux through the subsystem differ between depots?
   Only answerable where the extracted model is functional.

A prediction counts as SURVIVING only if the structural test agrees with the
E-Flux direction at every threshold AND reaches nominal significance at least
once. Everything else is reported as not surviving, including predictions that
simply cannot be evaluated.
"""
import os
import numpy as np, pandas as pd
from scipy import stats

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/metabolic-model/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'metabolic-model'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))

EFLUX_PREDICTIONS = [
    ('Fatty acid biosynthesis', 'up', True),
    ('Glycolysis / Gluconeogenesis', 'up', True),
    ('ROS detoxification', 'up', True),
    ('Fatty acid oxidation', 'down', False),
    ('Oxidative phosphorylation', 'down', False),
    ('Tricarboxylic acid cycle and glyoxylate/dicarboxylate metabolism', 'down', False),
    ('Carnitine shuttle (mitochondrial)', 'down', False),
    ('Pentose phosphate pathway', 'up', False),
]


def main():
    c = pd.read_csv(os.path.join(OUT, 'nofloor_content.csv'))
    fpath = os.path.join(OUT, 'nofloor_flux.csv')
    f = pd.read_csv(fpath) if os.path.exists(fpath) else pd.DataFrame()

    print('=== extraction summary ===')
    for t, g in c.groupby('threshold', sort=False):
        fem, abd = g.in_femoral, g.in_abdominal
        print(f'{t:8s} femoral {int(fem.sum()):5d}  abdominal {int(abd.sum()):5d}  '
              f'shared {int((fem & abd).sum()):5d}  '
              f'femoral-only {int((fem & ~abd).sum()):4d}  '
              f'abdominal-only {int((~fem & abd).sum()):4d}  '
              f'Jaccard {((fem & abd).sum() / (fem | abd).sum()):.4f}')

    rows = []
    for t, g in c.groupby('threshold', sort=False):
        femonly = g.in_femoral & ~g.in_abdominal
        abdonly = ~g.in_femoral & g.in_abdominal
        for s, gs in g.groupby('subsystem'):
            a = int((femonly & (g.subsystem == s)).sum())
            b = int((abdonly & (g.subsystem == s)).sum())
            A = int(femonly.sum()) - a
            B = int(abdonly.sum()) - b
            if a + b == 0:
                orr, p = np.nan, np.nan
            else:
                orr, p = stats.fisher_exact([[a, b], [A, B]])
            rows.append(dict(threshold=t, subsystem=s, n_reactions=len(gs),
                             femoral_only=a, abdominal_only=b,
                             odds_ratio=orr, p=p))
    ss = pd.DataFrame(rows)
    ss.to_csv(os.path.join(OUT, 'nofloor_structural_enrichment.csv'), index=False)

    fs = pd.DataFrame()
    if len(f):
        fs = f.groupby(['threshold', 'subsystem'])[['femoral', 'abdominal']].sum().reset_index()
        fs['flux_log2fc'] = np.log2((fs.femoral + 1e-9) / (fs.abdominal + 1e-9))

    print('\n=== audit of the eight E-Flux predictions ===')
    out = []
    thresholds = list(c.threshold.unique())
    for name, direction, was_robust in EFLUX_PREDICTIONS:
        row = dict(prediction=name, eflux_direction=direction,
                   eflux_survived_floor_sweep=was_robust)
        dirs, ps = [], []
        for t in thresholds:
            r = ss[(ss.threshold == t) & (ss.subsystem == name)]
            if r.empty:
                row[f'{t}_struct'] = 'subsystem absent'
                dirs.append(None); continue
            a, b = int(r.femoral_only.iloc[0]), int(r.abdominal_only.iloc[0])
            p = r.p.iloc[0]
            row[f'{t}_femoral_only'] = a
            row[f'{t}_abdominal_only'] = b
            row[f'{t}_p'] = p
            if a == b:
                dirs.append(None)
            else:
                dirs.append('up' if a > b else 'down')
            if np.isfinite(p):
                ps.append(p)
            fr = fs[(fs.threshold == t) & (fs.subsystem == name)] if len(fs) else pd.DataFrame()
            row[f'{t}_flux_log2fc'] = (float(fr.flux_log2fc.iloc[0])
                                       if len(fr) and np.isfinite(fr.flux_log2fc.iloc[0])
                                       else np.nan)
        agree = [d for d in dirs if d is not None]
        row['structural_direction_consistent'] = (
            bool(agree) and all(d == direction for d in agree))
        row['min_p'] = min(ps) if ps else np.nan
        row['SURVIVES'] = bool(row['structural_direction_consistent']
                               and np.isfinite(row['min_p']) and row['min_p'] < 0.05)
        out.append(row)
    a = pd.DataFrame(out)
    a.to_csv(os.path.join(OUT, 'prediction_audit.csv'), index=False)

    for _, r in a.iterrows():
        tick = 'SURVIVES' if r.SURVIVES else 'does not survive'
        was = 'was robust under E-Flux' if r.eflux_survived_floor_sweep else 'was already not robust'
        print(f'\n{r.prediction}')
        print(f'  E-Flux said {r.eflux_direction}; {was}')
        for t in thresholds:
            fo, ao = r.get(f'{t}_femoral_only'), r.get(f'{t}_abdominal_only')
            p = r.get(f'{t}_p'); fx = r.get(f'{t}_flux_log2fc')
            print(f'  {t:8s} femoral-only {fo} vs abdominal-only {ao}, '
                  f'p={p if not isinstance(p,float) or np.isfinite(p) else float("nan"):.3g}'
                  f'{"" if not np.isfinite(fx) else f", flux log2FC {fx:+.3f}"}')
        print(f'  -> {tick}')

    print('\n=== biggest structural differences at the loose threshold ===')
    L = ss[(ss.threshold == 'loose') & (ss.femoral_only + ss.abdominal_only >= 5)]
    L = L.assign(diff=L.femoral_only - L.abdominal_only).sort_values('p')
    print(L[['subsystem', 'n_reactions', 'femoral_only', 'abdominal_only',
             'odds_ratio', 'p']].head(15).to_string(index=False))
    print('\nwrote nofloor_structural_enrichment.csv and prediction_audit.csv')


if __name__ == '__main__':
    main()
