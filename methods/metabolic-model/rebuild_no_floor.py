#!/usr/bin/env python3
"""Rebuild the depot models by extraction (FASTCORE), with no hand-tuned floor,
and audit which E-Flux predictions survive.

THE PROBLEM WITH THE OLD MODEL
------------------------------
`build_depot_models.py` used E-Flux: reaction flux BOUNDS scaled by a
GPR-resolved expression score, AND resolved as `min`. One silent subunit then
zeroes a whole complex. In this dataset that hard-blocked cytochrome c oxidase
and made the model infeasible, so we added a `floor` on the scale factor and
swept it to show the direction did not change. That is a hand-tuned parameter
sitting on top of OXPHOS -- the pathway actually in dispute between Straub and
Santella. It had to go.

THE FIX
-------
Stop scaling bounds; extract a sub-model instead. Expression decides which
reactions go into a CORE SET, and FASTCORE finds the smallest flux-consistent
network containing that core. A reaction whose subunits are not all measured as
expressed is simply not in the core -- it can still be pulled in if the network
needs it to function. Nothing is hard-blocked, so nothing needs a floor.

WHAT REPLACES THE FLOOR SWEEP
-----------------------------
The core set depends on an expression threshold. That threshold is swept across
three settings (strict / default / loose) and a prediction counts as surviving
only if it holds at all three. This is a real robustness test of the same kind,
but the parameter being swept is an honest biological cut-point rather than a
numerical patch.

HONEST LIMITATIONS
------------------
* This is not tINIT. tINIT is MILP and MATLAB-only in practice; see fastcore.py.
  FASTCORE is a different published algorithm in the same family.
* The flux-consistency step is an approximation of fastcc (see
  `fastcore.consistent_set`); it can under-count consistent reactions, never
  over-count.
* The medium is Human-GEM's default, with all 1,654 exchanges open to uptake.
  That is permissive and the same medium the E-Flux run used, so the comparison
  is like-for-like, but absolute fluxes mean little. Only the femoral-versus-
  abdominal contrast is interpreted.
* Both depots come from the SAME nine women (GSE274137, pre-treatment), so the
  contrast is within-subject. It is NOT a lipedema-versus-control contrast, and
  everything we learned in ../../analysis/CONTROL-TEST-RESULTS.md applies: a
  femoral-versus-abdominal difference is not by itself a lipedema difference.

Outputs: nofloor_content.csv, nofloor_subsystems.csv, nofloor_flux.csv,
         prediction_audit.csv
"""
import os, sys, time, pickle
import numpy as np, pandas as pd, cobra, ast

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)                      # python3 -I strips cwd
import fastcore as FC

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


GEMPKL = os.environ.get('HUMANGEM_PKL', os.path.join(RAW, 'humangem.pkl'))
COUNTS = os.environ.get('COUNTS', os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz'))
TIMEPOINT = os.environ.get('TIMEPOINT', 'Pre')
BIOMASS = 'MAR13082'

# CPM above which a gene counts as expressed for core-set membership.
CORE_CPM = {'strict': 50.0, 'default': 10.0, 'loose': 2.0}

# The eight subsystem predictions the E-Flux model made. direction is the sign
# expected in the AFFECTED (femoral) depot; `was_robust` records whether it
# survived the old floor sweep.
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


def log(*a):
    print(f'[{time.strftime("%H:%M:%S")}]', *a, flush=True)


def load_model():
    log('loading Human-GEM')
    m = pickle.load(open(GEMPKL, 'rb'))
    m.objective = BIOMASS
    log(f'  {len(m.reactions)} reactions, {len(m.genes)} genes, '
        f'base biomass {m.slim_optimize():.2f}')
    return m


def subsystems(model):
    sub = {}
    valid = {r.id for r in model.reactions}
    for grp in getattr(model, 'groups', []):
        for mem in grp.members:
            if mem.id in valid:
                sub.setdefault(mem.id, grp.name or grp.id)
    log(f'  {len(set(sub.values()))} subsystems over {len(sub)} reactions')
    return sub


def expression():
    df = pd.read_csv(COUNTS, sep='\t', index_col=0)
    df.columns = [c.replace('_Human_', '_').replace('_fat', '') for c in df.columns]
    cpm = df / df.sum() * 1e6
    out = {}
    for d in ('femoral', 'abdominal'):
        cols = [c for c in cpm.columns if f'{TIMEPOINT}_{d}' in c]
        out[d] = cpm[cols].mean(axis=1)
        log(f'  {d}: {len(cols)} samples')
    return out


def core_reactions(model, expr, cut, rxns):
    """Reactions whose GPR is satisfied by genes expressed above `cut`.

    AND -> all subunits must clear the cut; OR -> any isozyme suffices. Unlike
    E-Flux this is a membership test, not a bound, so failing it costs the
    reaction nothing except a place in the core.
    """
    on = set(expr[expr >= cut].index)

    def walk(node):
        if isinstance(node, ast.Name):
            return node.id in on
        if isinstance(node, ast.BoolOp):
            vals = [walk(v) for v in node.values]
            return all(vals) if isinstance(node.op, ast.And) else any(vals)
        return False

    pos = {r: i for i, r in enumerate(rxns)}
    core = []
    for rxn in model.reactions:
        g = rxn.gpr
        if g is None or g.body is None:
            continue                       # no GPR: not evidence, so not core
        if walk(g.body):
            core.append(pos[rxn.id])
    core.append(pos[BIOMASS])              # the model must stay functional
    return sorted(set(core))


def pfba_on(model, keep_ids):
    """pFBA restricted to the extracted reaction set."""
    m = model.copy()
    drop = [r for r in m.reactions if r.id not in keep_ids]
    m.remove_reactions(drop, remove_orphans=True)
    m.objective = BIOMASS
    v = m.slim_optimize()
    if v is None or not np.isfinite(v) or v <= 1e-9:
        log(f'    extracted model cannot carry biomass flux ({v}) -- no pFBA')
        return None, v
    sol = cobra.flux_analysis.pfba(m)
    return sol.fluxes.abs(), v


def main():
    model = load_model()
    sub = subsystems(model)
    expr = expression()
    S, lb, ub, rxns = FC.model_arrays(model)

    log('finding the flux-consistent core of Human-GEM (shared by both depots)')
    t = time.time()
    cons = FC.consistent_set(S, lb, ub, log=log)
    log(f'  {len(cons)} of {len(rxns)} reactions are flux-consistent '
        f'({time.time()-t:.0f}s)')
    cons_set = set(cons.tolist())

    content_rows, flux_rows = [], []
    for tname, cut in CORE_CPM.items():
        log(f'=== core threshold {tname}: CPM >= {cut} ===')
        kept, fluxes = {}, {}
        for depot in ('femoral', 'abdominal'):
            core = [i for i in core_reactions(model, expr[depot], cut, rxns)
                    if i in cons_set]
            log(f'  {depot}: core of {len(core)} reactions')
            t = time.time()
            idx = FC.fastcore(core, S, lb, ub, log=log)
            ids = {rxns[i] for i in idx}
            log(f'  {depot}: extracted {len(ids)} reactions in {time.time()-t:.0f}s')
            kept[depot] = ids
            f, bio = pfba_on(model, ids)
            log(f'  {depot}: biomass {bio}')
            if f is not None:
                fluxes[depot] = f

        fem, abd = kept['femoral'], kept['abdominal']
        log(f'  femoral {len(fem)} / abdominal {len(abd)} / shared {len(fem & abd)} / '
            f'femoral-only {len(fem - abd)} / abdominal-only {len(abd - fem)}')
        for rid in sorted(fem | abd):
            content_rows.append(dict(threshold=tname, reaction=rid,
                                     subsystem=sub.get(rid, 'unassigned'),
                                     in_femoral=rid in fem, in_abdominal=rid in abd))
        if len(fluxes) == 2:
            for rid in sorted(set(fluxes['femoral'].index) | set(fluxes['abdominal'].index)):
                flux_rows.append(dict(threshold=tname, reaction=rid,
                                      subsystem=sub.get(rid, 'unassigned'),
                                      femoral=float(fluxes['femoral'].get(rid, 0.0)),
                                      abdominal=float(fluxes['abdominal'].get(rid, 0.0))))

    content = pd.DataFrame(content_rows)
    content.to_csv(os.path.join(OUT, 'nofloor_content.csv'), index=False)
    flux = pd.DataFrame(flux_rows)
    if len(flux):
        flux.to_csv(os.path.join(OUT, 'nofloor_flux.csv'), index=False)
    log(f'wrote nofloor_content.csv ({len(content)}) nofloor_flux.csv ({len(flux)})')

    # ---- subsystem summary and the audit of the eight E-Flux predictions ----
    rows = []
    for tname in CORE_CPM:
        c = content[content.threshold == tname]
        for s, g in c.groupby('subsystem'):
            rows.append(dict(threshold=tname, subsystem=s, n=len(g),
                             femoral_only=int((g.in_femoral & ~g.in_abdominal).sum()),
                             abdominal_only=int((~g.in_femoral & g.in_abdominal).sum()),
                             shared=int((g.in_femoral & g.in_abdominal).sum())))
    ss = pd.DataFrame(rows)
    if len(flux):
        fs = (flux.groupby(['threshold', 'subsystem'])[['femoral', 'abdominal']]
              .sum().reset_index())
        fs['flux_log2fc'] = np.log2((fs.femoral + 1e-9) / (fs.abdominal + 1e-9))
        ss = ss.merge(fs, on=['threshold', 'subsystem'], how='left')
    ss.to_csv(os.path.join(OUT, 'nofloor_subsystems.csv'), index=False)

    audit = []
    for name, direction, was_robust in EFLUX_PREDICTIONS:
        row = dict(prediction=name, eflux_direction=direction,
                   eflux_survived_floor_sweep=was_robust)
        verdicts = []
        for tname in CORE_CPM:
            r = ss[(ss.threshold == tname) & (ss.subsystem == name)]
            if r.empty or 'flux_log2fc' not in r or not np.isfinite(r.flux_log2fc.iloc[0]):
                row[f'{tname}_log2fc'] = np.nan
                verdicts.append(None)
                continue
            v = float(r.flux_log2fc.iloc[0])
            row[f'{tname}_log2fc'] = v
            verdicts.append('up' if v > 0 else 'down')
        row['agrees_at_all_thresholds'] = (
            all(v == direction for v in verdicts if v is not None)
            and None not in verdicts)
        audit.append(row)
    a = pd.DataFrame(audit)
    a.to_csv(os.path.join(OUT, 'prediction_audit.csv'), index=False)
    log('\n=== AUDIT OF THE EIGHT E-FLUX PREDICTIONS ===')
    log(a.to_string(index=False))


if __name__ == '__main__':
    main()
