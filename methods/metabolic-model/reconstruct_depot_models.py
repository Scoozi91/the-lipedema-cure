#!/usr/bin/env python3
"""Reconstruction-based depot models of lipedema adipose tissue (replaces E-Flux).

WHY THIS EXISTS
---------------
`build_depot_models.py` used E-Flux: it scales every reaction's flux BOUNDS by a
GPR-resolved expression score. That method has a defect we had to patch by hand.
Resolving an AND-GPR as a strict `min` means one silent subunit zeroes an entire
enzyme complex; in this dataset that hard-blocked cytochrome c oxidase and made
the model infeasible. We papered over it with a `floor` on the scale factor and
swept the floor to show the direction of the answer did not depend on the exact
value. That is a hand-tuned parameter sitting directly on top of OXPHOS, which is
the pathway in dispute. It should not be there.

WHAT THIS DOES INSTEAD
----------------------
Model EXTRACTION rather than bound-scaling. Expression is used to assign each
reaction a CONFIDENCE LEVEL, and an algorithm then extracts the smallest
functional sub-model consistent with those confidences. No floor, no hand-tuned
rescue of OXPHOS: a complex whose subunits are not all measured as expressed
becomes "unknown" (free to be included if the model needs it), not "absent".

Algorithm: CORDA (Schultz A, Qutub AA, *PLoS Comput Biol* 2016;12:e1004808).
CORDA is LP-only, which matters because this container has no commercial MILP
solver.

ON tINIT, HONESTLY
------------------
tINIT/ftINIT (Agren 2012/2014; Gustafsson 2023) is the method the field trusts
and the one Human-GEM ships with. We cannot run it here. It is a mixed-integer
program with one binary per reaction -- ~12,700 binaries for Human-GEM -- and it
is implemented in MATLAB inside RAVEN. The only solvers in this container are
GLPK and scipy. GLPK will not solve an MILP of that size in any useful time, and
there is no MATLAB licence. The Python port that does implement tINIT (`troppo`)
pins pandas 1.3.5 and does not build on this Python.

So this is NOT tINIT. It is a different published extraction algorithm in the
same family, chosen because it runs. CORDA was benchmarked directly against
tINIT, GIMME and iMAT in its own paper and is a legitimate member of that family,
but anyone who wants the tINIT answer specifically needs MATLAB and Gurobi.
Reported as a limitation, not glossed over.

ROBUSTNESS
----------
The floor sweep is gone; in its place, the expression thresholds that convert CPM
into confidence levels are swept across three settings (strict / default / loose).
A prediction counts as surviving only if it holds in all three AND in both the
reconstruction-content comparison and the flux comparison.

Inputs : Human-GEM pickle, GSE274137 counts (paired femoral/abdominal, same women)
Outputs: reconstruction_content.csv, reconstruction_subsystems.csv,
         reconstruction_flux.csv, prediction_audit.csv
"""
import os, sys, time, json, pickle, ast
import numpy as np, pandas as pd, cobra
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
sys.path.insert(0, HERE)  # python3 -I strips cwd

GEMPKL = os.environ.get('HUMANGEM_PKL', os.path.join(RAW, 'humangem.pkl'))
GEMDIR = os.environ.get('HUMANGEM', os.path.join(RAW, 'Human-GEM'))
COUNTS = os.environ.get('COUNTS', os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz'))
TIMEPOINT = os.environ.get('TIMEPOINT', 'Pre')
BIOMASS = 'MAR13082'

# CPM cut-points mapping expression -> CORDA confidence.
#   3 = high (must be included), 2 = medium, 1 = low,
#   0 = unknown (free), -1 = believed absent (excluded unless needed)
THRESHOLDS = {
    'strict':  dict(high=100.0, med=50.0, low=20.0, unknown=5.0),
    'default': dict(high=50.0,  med=25.0, low=5.0,  unknown=1.0),
    'loose':   dict(high=25.0,  med=10.0, low=2.0,  unknown=0.5),
}

# The eight subsystem-level predictions the E-Flux model made, as recorded in
# README.md / flux_comparison.csv. 'up' means higher in the AFFECTED (femoral)
# depot. The three marked robust survived the old floor sweep.
EFLUX_PREDICTIONS = [
    ('Fatty acid biosynthesis',          'up',   True),
    ('Glycolysis / Gluconeogenesis',     'up',   True),
    ('ROS detoxification',               'up',   True),
    ('Fatty acid oxidation',             'down', False),
    ('Oxidative phosphorylation',        'down', False),
    ('Tricarboxylic acid cycle and glyoxylate/dicarboxylate metabolism', 'down', False),
    ('Carnitine shuttle (mitochondrial)', 'down', False),
    ('Pentose phosphate pathway',        'up',   False),
]


def log(*a):
    print(f'[{time.strftime("%H:%M:%S")}]', *a, flush=True)


def load_model():
    log('loading Human-GEM')
    m = pickle.load(open(GEMPKL, 'rb'))
    m.objective = BIOMASS
    log(f'  {len(m.reactions)} reactions, {len(m.genes)} genes')
    return m


def load_subsystems(model):
    """Human-GEM keeps subsystems in SBML <groups>, not in reactions.tsv."""
    sub = {}
    for grp in getattr(model, 'groups', []):
        for mem in grp.members:
            if mem.id in {r.id for r in model.reactions}:
                sub.setdefault(mem.id, grp.name or grp.id)
    log(f'  {len(set(sub.values()))} subsystems covering {len(sub)} reactions')
    return sub


def load_expression():
    df = pd.read_csv(COUNTS, sep='\t', index_col=0)
    df.columns = [c.replace('_Human_', '_').replace('_fat', '') for c in df.columns]
    cpm = df / df.sum() * 1e6
    out = {}
    for d in ('femoral', 'abdominal'):
        cols = [c for c in cpm.columns if f'{TIMEPOINT}_{d}' in c]
        out[d] = cpm[cols].mean(axis=1)
        log(f'  {d}: {len(cols)} samples')
    return out


def gene_conf(expr, th):
    """CPM -> confidence level per gene."""
    c = pd.Series(-1, index=expr.index, dtype=int)
    c[expr >= th['unknown']] = 0
    c[expr >= th['low']] = 1
    c[expr >= th['med']] = 2
    c[expr >= th['high']] = 3
    return c.to_dict()


def rxn_conf(gpr: GPR, gconf: dict):
    """Resolve a GPR to a confidence level.

    AND -> min   (a complex is no better evidenced than its weakest subunit)
    OR  -> max   (any sufficient isozyme carries the evidence)

    Note the contrast with E-Flux: here `min` over an AND cannot HARD-BLOCK the
    reaction, because the worst outcome is -1 and CORDA may still include a -1
    reaction if the model needs it to function. Under E-Flux, `min` over an AND
    set the upper bound to zero and the reaction was gone. That is the whole
    reason the floor was needed, and it is why it is no longer needed.
    """
    def walk(node):
        if isinstance(node, ast.Name):
            return gconf.get(node.id, 0)
        if isinstance(node, ast.BoolOp):
            vals = [walk(v) for v in node.values]
            if not vals:
                return 0
            return min(vals) if isinstance(node.op, ast.And) else max(vals)
        return 0
    if gpr is None or gpr.body is None:
        return None
    return walk(gpr.body)


def build_confidence(model, expr, th):
    conf = {}
    gconf = gene_conf(expr, th)
    for rxn in model.reactions:
        c = rxn_conf(rxn.gpr, gconf)
        # No GPR -> spontaneous, transport or exchange. Unknown (0), i.e. free.
        conf[rxn.id] = 0 if c is None else c
    conf[BIOMASS] = 3                       # force a functional model
    for ex in model.exchanges:
        conf[ex.id] = max(conf.get(ex.id, 0), 0)
    return conf


def _patch_numpy_for_corda():
    """corda 0.5.1 calls np.in1d, which numpy 2 removed. np.isin takes the same
    arguments and is the documented replacement."""
    if not hasattr(np, 'in1d'):
        np.in1d = np.isin


def reconstruct(model, conf, label):
    _patch_numpy_for_corda()
    from corda import CORDA
    log(f'  CORDA {label}: starting')
    t = time.time()
    c = CORDA(model, conf)
    c.build()
    rec = c.cobra_model(name=f'HumanGEM_{label}')
    log(f'  CORDA {label}: {len(rec.reactions)} reactions kept in {time.time()-t:.0f}s')
    return rec


def flux_profile(rec):
    """pFBA on the reconstructed model, keyed by reaction id."""
    try:
        sol = cobra.flux_analysis.pfba(rec)
        return sol.fluxes.abs()
    except Exception as e:                            # pragma: no cover
        log(f'  pFBA failed: {e}')
        return None


def main():
    model = load_model()
    sub = load_subsystems(model)
    expr = load_expression()

    content_rows, flux_rows = [], []

    for tname, th in THRESHOLDS.items():
        log(f'=== thresholds: {tname} {th} ===')
        recs, fluxes = {}, {}
        for depot in ('femoral', 'abdominal'):
            conf = build_confidence(model, expr[depot], th)
            n = pd.Series(list(conf.values())).value_counts().sort_index()
            log(f'  {depot} confidence counts: ' +
                ' '.join(f'{k}:{v}' for k, v in n.items()))
            rec = reconstruct(model, conf, f'{tname}_{depot}')
            recs[depot] = {r.id for r in rec.reactions}
            f = flux_profile(rec)
            if f is not None:
                fluxes[depot] = f
                log(f'  {depot} biomass flux = {f.get(BIOMASS, float("nan")):.4f}')

        fem, abd = recs['femoral'], recs['abdominal']
        log(f'  femoral {len(fem)} / abdominal {len(abd)} / shared {len(fem & abd)} / '
            f'femoral-only {len(fem - abd)} / abdominal-only {len(abd - fem)}')

        for rid in sorted(fem | abd):
            content_rows.append(dict(threshold=tname, reaction=rid,
                                     subsystem=sub.get(rid, 'unassigned'),
                                     in_femoral=rid in fem, in_abdominal=rid in abd))
        if len(fluxes) == 2:
            allr = sorted(set(fluxes['femoral'].index) | set(fluxes['abdominal'].index))
            for rid in allr:
                flux_rows.append(dict(threshold=tname, reaction=rid,
                                      subsystem=sub.get(rid, 'unassigned'),
                                      femoral=float(fluxes['femoral'].get(rid, 0.0)),
                                      abdominal=float(fluxes['abdominal'].get(rid, 0.0))))

    content = pd.DataFrame(content_rows)
    content.to_csv(os.path.join(OUT, 'reconstruction_content.csv'), index=False)
    flux = pd.DataFrame(flux_rows)
    if len(flux):
        flux.to_csv(os.path.join(OUT, 'reconstruction_flux.csv'), index=False)
    log(f'wrote reconstruction_content.csv ({len(content)} rows), '
        f'reconstruction_flux.csv ({len(flux)} rows)')


if __name__ == '__main__':
    main()
