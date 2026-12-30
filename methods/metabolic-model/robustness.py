#!/usr/bin/env python3
"""Does the depot flux result survive the E-Flux floor choice and the timepoint?

Re-runs the pFBA comparison at three floors x two timepoints and reports the key
pathways each time. A result that flips sign across these is an artefact.
"""
import os, sys, numpy as np, pandas as pd, cobra
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_depot_models as B

KEY = ['Fatty acid oxidation', 'Tricarboxylic acid cycle and glyoxylate/dicarboxylate metabolism',
       'Oxidative phosphorylation', 'Glycolysis / Gluconeogenesis', 'Fatty acid biosynthesis',
       'Carnitine shuttle (cytosolic)', 'ROS detoxification', 'Pentose phosphate pathway']

base = cobra.io.read_sbml_model(os.path.join(B.GEM, 'model', 'Human-GEM.xml'))
subsys = {}
for grp in base.groups:
    for mem in grp.members:
        if isinstance(mem, cobra.Reaction):
            subsys[mem.id] = grp.name or grp.id

rows = []
for tp in ('Pre', 'Post'):
    B.TIMEPOINT = tp
    expr, cols = B.load_expression()
    for floor in (0.005, 0.01, 0.05):
        flux = {}
        for depot in ('abdominal', 'femoral'):
            m = B.contextualise(base, expr[depot].to_dict(), depot, floor=floor, verbose=False)
            flux[depot] = cobra.flux_analysis.pfba(m).fluxes.abs()
        d = pd.DataFrame({'spared': flux['abdominal'], 'affected': flux['femoral']})
        d['subsystem'] = [subsys.get(r, '') for r in d.index]
        g = d.groupby('subsystem')[['spared', 'affected']].sum()
        for k in KEY:
            if k not in g.index:
                continue
            s, a = g.loc[k, 'spared'], g.loc[k, 'affected']
            rows.append({'timepoint': tp, 'floor': floor, 'subsystem': k,
                         'flux_spared': round(s, 3), 'flux_affected': round(a, 3),
                         'pct_change': round(100 * (a - s) / s, 1) if s > 1e-6 else np.nan})
        print(f'  done {tp} floor={floor}', flush=True)

r = pd.DataFrame(rows)
r.to_csv('robustness.csv', index=False)
piv = r.pivot_table(index='subsystem', columns=['timepoint', 'floor'], values='pct_change')
print('\n% change in flux, AFFECTED vs SPARED depot, across floors and timepoints\n')
print(piv.round(1).to_string())
print('\nDirection consistent across all six runs:')
for k in piv.index:
    v = piv.loc[k].dropna()
    tag = 'YES' if (len(v) > 1 and ((v > 0).all() or (v < 0).all())) else 'no'
    print(f'  {tag:4} {k}')
