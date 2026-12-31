#!/usr/bin/env python3
"""Does the leg-enriched gene list survive cell-composition correction?

The previous scripts in this directory flagged composition as a confound and
quantified it by correlation. This one corrects for it properly: it estimates
each sample's cell-type composition against an external single-cell reference,
then re-fits the paired depot model with composition as a covariate.

Reference
  GSE176171 -- Emont MP, Jacobs C, Essene AL et al., *Nature* 2022,
  doi:10.1038/s41586-022-04518-2, PMID 35296864. The human adipose single-cell
  atlas. Only the SUBCUTANEOUS cells are used -- 57,599 of the 86,064 cells the
  metadata labels SAT appear in the published barcode matrix -- across 14 cell
  types, because GSE274137 is subcutaneous tissue. The atlas matrix is streamed and
  summed into a per-cell-type pseudobulk CPM profile by `build_reference.py`;
  nothing from it is stored in this repository.

Deconvolution
  Non-negative least squares on cell-type-specific marker genes, in CPM space.
  This is the classical linear-mixture estimate; it is not CIBERSORTx, which
  adds nu-SVR and batch correction and needs a licence. Fractions from a linear
  NNLS are good enough to use as a covariate and should not be read as absolute
  cell counts.

Adjustment
  For each gene, take the within-patient depot difference
  d_i = log2CPM(femoral) - log2CPM(abdominal) for each of the 9 women, and fit

      d_i = b0 + b1 * (adipocyte fraction difference)
                + b2 * (total myeloid fraction difference) + e_i

  The myeloid compartment is used as a whole. A linear NNLS does not reliably
  split macrophages from monocytes and dendritic cells -- it puts an implausible
  ~19% of the tissue in dendritic cells -- but the total myeloid estimate is
  stable, and the macrophage/DC boundary is not what this correction turns on.

  b0 is the depot effect at zero composition shift: the part that is not
  explained by what cells are in the sample. With 9 patients and 2 covariates
  there are 6 residual degrees of freedom, so this is underpowered by
  construction. It is reported as an attenuation estimate, not as a new test.

Inputs   RAW_DIR (default <repo>/raw), containing
  GSE274137_LIP_counts.txt.gz, ens2sym.tsv  -- data-raw/fetch_geo.sh
  ref/emont_sat_pseudobulk_cpm.csv          -- build_reference.py

Outputs  data-processed/depot-surfaceome/
  sample_cell_fractions.csv
  composition_adjusted_depot_effects.csv

Run:  python3 -I methods/depot-surfaceome/build_reference.py
      python3 -I methods/depot-surfaceome/deconvolve_and_adjust.py
"""
import os, gzip, csv
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR',
                     os.path.join(ROOT, 'data-processed', 'depot-surfaceome'))
os.makedirs(OUT, exist_ok=True)

N_MARKERS = 50          # per cell type
MIN_REF_CPM = 20.0      # a marker must be this abundant in its own cell type


def load_bulk():
    """GSE274137 counts -> gene-symbol CPM, Pre samples only, paired by patient."""
    ens2sym = {}
    with open(os.path.join(RAW, 'ens2sym.tsv')) as fh:
        for line in fh:
            e, s = line.rstrip('\n').split('\t')[:2]
            ens2sym.setdefault(e.split('.')[0], s)

    with gzip.open(os.path.join(RAW, 'GSE274137_LIP_counts.txt.gz'), 'rt') as fh:
        df = pd.read_csv(fh, sep='\t', index_col=0)
    df.index = [i.split('.')[0] for i in df.index]
    df = df.loc[[i for i in df.index if i in ens2sym]]
    df.index = [ens2sym[i] for i in df.index]
    df = df.groupby(level=0).sum()

    cols = [c for c in df.columns if 'Pre' in c]
    df = df[cols]
    cpm = df / df.sum(axis=0) * 1e6

    meta = {}
    for c in cols:
        pid = c.split('Pre')[0]
        depot = 'femoral' if 'femoral' in c else 'abdominal'
        meta[c] = (pid, depot)
    return cpm, meta


def pick_markers(ref):
    """Genes each cell type expresses far above the mean of the others."""
    marks = {}
    for t in ref.columns:
        others = ref.drop(columns=[t]).mean(axis=1)
        score = (ref[t] + 1) / (others + 1)
        ok = ref[t] >= MIN_REF_CPM
        marks[t] = score[ok].sort_values(ascending=False).head(N_MARKERS).index.tolist()
    genes = sorted({g for v in marks.values() for g in v})
    return genes, marks


def main():
    ref = pd.read_csv(os.path.join(RAW, 'ref', 'emont_sat_pseudobulk_cpm.csv'),
                      index_col=0)
    cpm, meta = load_bulk()
    print('bulk: %d genes x %d Pre samples; reference: %d cell types'
          % (cpm.shape[0], cpm.shape[1], ref.shape[1]))

    genes, marks = pick_markers(ref)
    genes = [g for g in genes if g in cpm.index]
    print('marker genes used for deconvolution: %d' % len(genes))

    A = ref.loc[genes].values
    A = A / np.linalg.norm(A, axis=0, keepdims=True)
    fr = {}
    for s in cpm.columns:
        b = cpm.loc[genes, s].values
        x, _ = nnls(A, b / np.linalg.norm(b))
        fr[s] = x / x.sum() if x.sum() > 0 else x
    F = pd.DataFrame(fr, index=ref.columns).T
    F.index.name = 'sample'
    F.insert(0, 'depot', [meta[s][1] for s in F.index])
    F.insert(0, 'patient', [meta[s][0] for s in F.index])
    F.round(5).to_csv(os.path.join(OUT, 'sample_cell_fractions.csv'))

    print('\nmean estimated fraction by depot (%):')
    print((F.groupby('depot')[list(ref.columns)].mean() * 100).round(2).to_string())
    pats = sorted(F['patient'].unique())
    fem = F[F.depot == 'femoral'].set_index('patient')
    abd = F[F.depot == 'abdominal'].set_index('patient')
    dfr = (fem.loc[pats, ref.columns] - abd.loc[pats, ref.columns])
    print('\nper-patient femoral-minus-abdominal fraction shift, mean (SD), %:')
    for t in ref.columns:
        print('  %-16s %+6.2f (%4.2f)' % (t, dfr[t].mean() * 100, dfr[t].std() * 100))

    # ---- composition-adjusted depot effect ---------------------------------
    keep = (cpm > 1).sum(axis=1) >= 10
    lg = np.log2(cpm.loc[keep] + 1)
    D = (lg[[s for s in lg.columns if meta[s][1] == 'femoral']]
         .rename(columns=lambda c: meta[c][0])[pats].values
         - lg[[s for s in lg.columns if meta[s][1] == 'abdominal']]
         .rename(columns=lambda c: meta[c][0])[pats].values)

    MYELOID = [c for c in ('macrophage', 'monocyte', 'dendritic_cell',
                           'neutrophil') if c in dfr.columns]
    dfr['myeloid_total'] = dfr[MYELOID].sum(axis=1)
    print('  %-16s %+6.2f (%4.2f)   <- used as the covariate'
          % ('myeloid TOTAL', dfr['myeloid_total'].mean() * 100,
             dfr['myeloid_total'].std() * 100))
    X = np.column_stack([np.ones(len(pats)),
                         dfr['adipocyte'].values,
                         dfr['myeloid_total'].values])
    n, p = X.shape
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ D.T                       # (p, genes)
    resid = D.T - X @ beta
    sigma2 = (resid ** 2).sum(axis=0) / (n - p)
    se0 = np.sqrt(np.maximum(sigma2 * XtXi[0, 0], 0))
    with np.errstate(divide='ignore', invalid='ignore'):
        t0 = beta[0] / se0
    p0 = 2 * stats.t.sf(np.abs(t0), n - p)

    raw = D.mean(axis=1)
    traw = raw / (D.std(axis=1, ddof=1) / np.sqrt(n))
    praw = 2 * stats.t.sf(np.abs(traw), n - 1)

    res = pd.DataFrame({
        'raw_log2FC': raw, 'raw_p': praw,
        'adjusted_log2FC': beta[0], 'adjusted_p': p0,
        'adipocyte_coef': beta[1], 'myeloid_coef': beta[2],
        'attenuation': 1 - np.abs(beta[0]) / np.maximum(np.abs(raw), 1e-9),
        'mean_log2cpm': lg.mean(axis=1),
    }, index=lg.index)
    res.round(4).to_csv(os.path.join(OUT, 'composition_adjusted_depot_effects.csv'))

    # ---- what happens to the 29 leg-enriched genes -------------------------
    conc = pd.read_csv(os.path.join(ROOT, 'data-processed', 'depot-surfaceome',
                                    'concordant_depot_markers.csv'))
    leg = conc[conc.direction == 'leg']['symbol'].tolist()
    sub = res.reindex([g for g in leg if g in res.index])
    print('\n=== the %d leg-enriched genes, before and after adjustment ===' % len(leg))
    print('%-12s %8s %8s %8s %6s %s'
          % ('gene', 'raw', 'adjusted', 'adj p', 'atten', 'myeloid'))
    mye = set(conc[conc.myeloid_marker == 'yes']['symbol'])
    for g, r in sub.sort_values('raw_log2FC', ascending=False).iterrows():
        print('%-12s %+8.2f %+8.2f %8.3g %5.0f%% %s'
              % (g, r.raw_log2FC, r.adjusted_log2FC, r.adjusted_p,
                 100 * r.attenuation, 'yes' if g in mye else ''))
    held = sub[(sub.adjusted_p < 0.05) & (sub.adjusted_log2FC > 0)]
    print('\nstill p<0.05 and leg-enriched after adjustment: %d of %d'
          % (len(held), len(sub)))
    print('median attenuation, myeloid genes:      %.0f%%'
          % (100 * sub.loc[[g for g in sub.index if g in mye], 'attenuation'].median()))
    print('median attenuation, non-myeloid genes:  %.0f%%'
          % (100 * sub.loc[[g for g in sub.index if g not in mye], 'attenuation'].median()))
    for g in ('CACNA2D1', 'CD248', 'HOXC10', 'HOXA5'):
        if g in res.index:
            r = res.loc[g]
            print('%-9s raw %+.2f (p=%.3g) -> adjusted %+.2f (p=%.3g), attenuation %.0f%%'
                  % (g, r.raw_log2FC, r.raw_p, r.adjusted_log2FC, r.adjusted_p,
                     100 * r.attenuation))
    print('\nwrote', OUT)


if __name__ == '__main__':
    main()
