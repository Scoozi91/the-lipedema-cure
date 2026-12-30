#!/usr/bin/env python3
"""Depot-contextualised genome-scale metabolic models of lipedema adipose tissue.

Builds two E-Flux-constrained versions of Human-GEM from the same patients'
AFFECTED (femoral) and SPARED (abdominal) subcutaneous adipose transcriptomes
(GSE274137), then compares predicted metabolic flux between them.

Purpose: give the "metabolic trajectory" contradiction in knowledge-base/11 a falsifiable,
quantitative form. Straub 2025 reports OXPHOS UP in lipedema; Santella 2026
reports OXPHOS, TCA and beta-oxidation profoundly DOWN in late-stage disease.
A depot-contextualised model says which direction the affected depot's
transcriptome actually implies, within patients.

Method: E-Flux (Colijn et al. 2009) - reaction flux bounds are scaled by
GPR-resolved transcript abundance (AND -> min, OR -> sum), so the model is
constrained by, rather than fitted to, expression. Objective is Human-GEM's
default biomass reaction. Solver: GLPK.

IMPORTANT METHODOLOGICAL NOTE. Resolving AND as a strict min is brittle for
multi-subunit complexes: a single subunit that is silent or simply absent from
the count matrix drives the whole complex to zero. In this dataset that blocks
cytochrome c oxidase outright and makes the model infeasible - which matters
because OXPHOS is the exact pathway in dispute. We therefore apply a FLOOR to
the scale factor so that no reaction is hard-blocked by one missing subunit,
and sweep the floor across two orders of magnitude to show the direction of the
result does not depend on that choice. Any published flux analysis of lipedema
that does not handle this will silently mis-call OXPHOS.

Inputs : Human-GEM (SysBioChalmers), GSE274137 counts
Outputs: flux_comparison.csv, subsystem_summary.csv
"""
import os, sys, numpy as np, pandas as pd, cobra
from cobra.core.gene import GPR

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
GEM = os.environ.get('HUMANGEM', os.path.join(RAW, 'Human-GEM'))
COUNTS = os.environ.get('COUNTS', os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz'))
TIMEPOINT = os.environ.get('TIMEPOINT', 'Pre')


def load_expression():
    df = pd.read_csv(COUNTS, sep='\t', index_col=0)
    df.columns = [c.replace('_Human_', '_').replace('_fat', '') for c in df.columns]
    cpm = df / df.sum() * 1e6
    cols = {d: [c for c in cpm.columns if f'{TIMEPOINT}_{d}' in c]
            for d in ('femoral', 'abdominal')}
    return {d: cpm[c].mean(axis=1) for d, c in cols.items()}, cols


def gpr_score(gpr: GPR, expr: dict) -> float:
    """Resolve a GPR to a scalar: AND -> min (limiting subunit), OR -> sum
    (isozymes contribute additively)."""
    import ast

    def walk(node):
        if isinstance(node, ast.Name):
            return expr.get(node.id, np.nan)
        if isinstance(node, ast.BoolOp):
            vals = [walk(v) for v in node.values]
            vals = [v for v in vals if not np.isnan(v)]
            if not vals:
                return np.nan
            return min(vals) if isinstance(node.op, ast.And) else sum(vals)
        return np.nan

    if gpr is None or gpr.body is None:
        return np.nan
    return walk(gpr.body)


def contextualise(model, expr, label, cap_quantile=0.95, floor=0.01, verbose=True):
    """E-Flux: scale each reaction's bounds by its GPR score, normalised so the
    95th-percentile reaction keeps its original bound. Reactions with no GPR
    (exchange, spontaneous, transport) are left unconstrained. `floor` is the
    minimum retained fraction of the original bound - see the note above."""
    m = model.copy()
    m.id = f'HumanGEM_{label}'
    scores = {}
    for rxn in m.reactions:
        s = gpr_score(rxn.gpr, expr)
        if not np.isnan(s):
            scores[rxn.id] = s
    if not scores:
        raise RuntimeError('no GPR scores resolved')
    ref = np.quantile(list(scores.values()), cap_quantile)
    n_constrained = 0
    for rid, s in scores.items():
        rxn = m.reactions.get_by_id(rid)
        f = min(1.0, s / ref) if ref > 0 else 0.0
        f = max(f, floor)
        lb, ub = rxn.bounds
        rxn.bounds = (max(lb, -1000.0 * f) if lb < 0 else lb,
                      min(ub, 1000.0 * f) if ub > 0 else ub)
        n_constrained += 1
    if verbose:
        print(f'  [{label}] GPR-resolved reactions constrained: {n_constrained} '
              f'/ {len(m.reactions)} (scale ref = {ref:.2f} CPM, floor = {floor})',
              flush=True)
    return m


def main():
    print('Loading Human-GEM ...', flush=True)
    base = cobra.io.read_sbml_model(os.path.join(GEM, 'model', 'Human-GEM.xml'))
    # Human-GEM carries subsystems as SBML groups, not as a column in reactions.tsv
    subsys = {}
    for grp in base.groups:
        for member in grp.members:
            if isinstance(member, cobra.Reaction):
                subsys[member.id] = grp.name or grp.id
    print(f'  {len(base.reactions)} reactions, {len(base.genes)} genes, '
          f'{len(base.groups)} subsystems ({len(subsys)} reactions mapped)', flush=True)

    expr, cols = load_expression()
    print(f'\nTimepoint {TIMEPOINT}: '
          + ', '.join(f'{d}={len(c)} samples' for d, c in cols.items()), flush=True)

    FLOOR = float(os.environ.get('FLOOR', 0.01))

    # --- sensitivity sweep: does the direction of the result survive the floor? ---
    print('\nFloor sensitivity sweep (objective value by depot):', flush=True)
    sweep = []
    for fl in (0.001, 0.005, 0.01, 0.05, 0.1):
        vals = {}
        for depot in ('abdominal', 'femoral'):
            mm = contextualise(base, expr[depot].to_dict(), depot, floor=fl, verbose=False)
            vals[depot] = mm.slim_optimize()
        sweep.append((fl, vals['abdominal'], vals['femoral']))
        print(f'  floor={fl:<6} spared={vals["abdominal"]:.4f}  '
              f'affected={vals["femoral"]:.4f}  '
              f'ratio={vals["femoral"]/vals["abdominal"] if vals["abdominal"] else float("nan"):.3f}',
              flush=True)
    pd.DataFrame(sweep, columns=['floor', 'objective_spared', 'objective_affected']
                 ).to_csv(os.path.join(OUT, 'floor_sensitivity.csv'), index=False)

    results = {}
    for depot in ('abdominal', 'femoral'):
        print(f'\n{depot.upper()} ({"SPARED" if depot=="abdominal" else "AFFECTED"})', flush=True)
        m = contextualise(base, expr[depot].to_dict(), depot, floor=FLOOR)
        sol = m.optimize()
        print(f'  FBA: {sol.status}, objective = {sol.objective_value:.4f}', flush=True)
        if sol.status != 'optimal':
            sys.exit(f'{depot} model infeasible')
        pf = cobra.flux_analysis.pfba(m)
        print(f'  pFBA total flux = {abs(pf.fluxes).sum():.1f}', flush=True)
        results[depot] = pf.fluxes

    cmp = pd.DataFrame({'abdominal_spared': results['abdominal'],
                        'femoral_affected': results['femoral']})
    cmp['abs_abd'] = cmp.abdominal_spared.abs()
    cmp['abs_fem'] = cmp.femoral_affected.abs()
    cmp['delta'] = cmp.abs_fem - cmp.abs_abd
    cmp['log2_ratio'] = np.log2((cmp.abs_fem + 1e-6) / (cmp.abs_abd + 1e-6))
    cmp['subsystem'] = [subsys.get(r, '') for r in cmp.index]
    cmp.to_csv(os.path.join(OUT, 'flux_comparison.csv'))

    act = cmp[(cmp.abs_abd > 1e-6) | (cmp.abs_fem > 1e-6)]
    g = act.groupby('subsystem').agg(
        n_reactions=('delta', 'size'),
        flux_spared=('abs_abd', 'sum'),
        flux_affected=('abs_fem', 'sum'))
    g['delta'] = g.flux_affected - g.flux_spared
    g['pct_change'] = 100 * g.delta / g.flux_spared.replace(0, np.nan)
    g = g[g.n_reactions >= 3].sort_values('delta')
    g.round(3).to_csv(os.path.join(OUT, 'subsystem_summary.csv'))

    print(f'\n{"="*86}\nActive reactions: {len(act)}  '
          f'(spared total flux {act.abs_abd.sum():.0f}, '
          f'affected {act.abs_fem.sum():.0f})\n{"="*86}')
    print('\n--- Subsystems with LOWER flux in the AFFECTED depot ---')
    print(g.head(18).round(2).to_string())
    print('\n--- Subsystems with HIGHER flux in the AFFECTED depot ---')
    print(g.tail(18).round(2).to_string())

    key = ['Oxidative phosphorylation', 'Citric acid cycle', 'Fatty acid oxidation',
           'Glycolysis / Gluconeogenesis', 'Steroid metabolism',
           'Androgen metabolism', 'Estrogen metabolism', 'Fatty acid biosynthesis',
           'Pentose phosphate pathway', 'Valine, leucine, and isoleucine metabolism']
    print('\n--- Pathways named in the contradiction ---')
    sel = g[g.index.isin(key)]
    print(sel.round(2).to_string() if len(sel) else '  (none matched; see CSV)')
    print(f'\nWrote flux_comparison.csv and subsystem_summary.csv to {HERE}')


if __name__ == '__main__':
    main()
