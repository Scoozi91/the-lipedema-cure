"""Shared pieces: gene counts from kallisto, TMM, moderated t, composition.

`tmm` follows Robinson & Oshlack (2010) as implemented in edgeR::calcNormFactors
with its defaults; `moderated_t` follows Smyth (2004) as implemented in
limma::eBayes(trend=FALSE). Both were compared with the R packages on
this project's own data (see README.md in this directory).
"""
import csv
import os

import numpy as np
import pandas as pd
from scipy import optimize, special, stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.environ.get('WORK', os.path.join(ROOT, 'work'))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'whole-tissue-control'))
META = os.path.join(ROOT, 'data-processed', 'whole-tissue-control', 'samples.csv')
os.makedirs(OUT, exist_ok=True)


def samples(project):
    m = pd.read_csv(META)
    return m[m['project'] == project].set_index('run')


def gene_counts(runs):
    """kallisto est_counts summed to genes (genes x runs).

    Summed by GeneID, not by the GTF's gene name: RefSeq names the extra copies of a gene on
    alternate chromosome assemblies B2M_1, HLA-A_3 and so on. Counting those as separate genes
    splits the reads of one gene, which this function did until 1 January 2027 (SYNTHESIS C-21).
    Rounded to whole reads, as tools/control-contrast does: kallisto's tiny fractions of a read
    otherwise count as expression in the TMM step.
    """
    gene, names = {}, {}
    with open(os.path.join(WORK, 'ref', 't2g.tsv')) as fh:
        for t, name, i in csv.reader(fh, delimiter='\t'):
            gene[t] = i
            names.setdefault(i, set()).add(name)
    symbol = {i: min(n, key=len) for i, n in names.items()}
    assert len(set(symbol.values())) == len(symbol), 'two genes share a name'
    cols = {}
    for r in runs:
        a = pd.read_csv(os.path.join(WORK, 'q', r, 'abundance.tsv'), sep='\t',
                        usecols=['target_id', 'est_counts'])
        cols[r] = a.groupby(a['target_id'].map(gene))['est_counts'].sum()
    return pd.DataFrame(cols).fillna(0.0).round().rename(index=symbol)


def tmm(counts, logratio=0.3, asum=0.05, acut=-1e10):
    X = counts.values.astype(float)
    X = X[X.sum(axis=1) > 0]
    lib = X.sum(axis=0)
    f75 = np.array([np.quantile(X[:, j], 0.75) for j in range(X.shape[1])]) / lib
    ref = int(np.argmin(np.abs(f75 - f75.mean())))
    f = np.ones(X.shape[1])
    for j in range(X.shape[1]):
        o, r, no, nr = X[:, j], X[:, ref], lib[j], lib[ref]
        with np.errstate(divide='ignore', invalid='ignore'):
            m = np.log2((o / no) / (r / nr))
            a = 0.5 * (np.log2(o / no) + np.log2(r / nr))
            v = (no - o) / no / o + (nr - r) / nr / r
        k = np.isfinite(m) & np.isfinite(a) & (a > acut)
        m, a, v = m[k], a[k], v[k]
        if np.max(np.abs(m)) < 1e-6:
            continue
        n = len(m)
        lo_m, lo_a = np.floor(n * logratio) + 1, np.floor(n * asum) + 1
        rm, ra = stats.rankdata(m), stats.rankdata(a)
        keep = (rm >= lo_m) & (rm <= n + 1 - lo_m) & (ra >= lo_a) & (ra <= n + 1 - lo_a)
        f[j] = 2 ** (np.sum(m[keep] / v[keep]) / np.sum(1 / v[keep]))
    return f / np.exp(np.mean(np.log(f)))


def logcpm(counts, min_libs=6):
    """log2(CPM + 1) on TMM-effective library sizes, expressed genes only."""
    cpm = counts / (counts.sum(axis=0) * tmm(counts)) * 1e6
    return np.log2(cpm + 1)[(cpm > 1).sum(axis=1) >= min_libs]


def _trigamma_inverse(x):
    y = 0.5 + 1 / x
    for _ in range(50):
        tri = special.polygamma(1, y)
        d = tri * (1 - tri / x) / special.polygamma(2, y)
        y += d
        if abs(d / y) < 1e-10:
            break
    return y


def squeeze(s2, df):
    """limma's fitFDist without trend: prior variance and prior df."""
    s2 = np.maximum(s2, 1e-5 * np.median(s2))
    e = np.log(s2) - special.digamma(df / 2) + np.log(df / 2)
    ev = e.var(ddof=1) - special.polygamma(1, df / 2)
    if ev <= 0:
        return np.exp(e.mean()), np.inf
    d0 = 2 * _trigamma_inverse(ev)
    return np.exp(e.mean() + special.digamma(d0 / 2) - np.log(d0 / 2)), d0


def moderated_t(Y, X, j):
    """Y genes x samples, X samples x covariates; tests coefficient j."""
    n, p = X.shape
    XtXi = np.linalg.inv(X.T @ X)
    B = Y @ X @ XtXi
    s2 = ((Y - B @ X.T) ** 2).sum(axis=1) / (n - p)
    s02, d0 = squeeze(s2, n - p)
    post = np.full_like(s2, s02) if np.isinf(d0) else (d0 * s02 + (n - p) * s2) / (d0 + n - p)
    dft = min(d0 + n - p, (n - p) * len(s2))
    se = np.sqrt(post * XtXi[j, j])
    t = B[:, j] / se
    half = stats.t.isf(0.025, dft) * se
    return pd.DataFrame({'log2FC': B[:, j], 'ci_low': B[:, j] - half, 'ci_high': B[:, j] + half,
                         't': t, 'p': 2 * stats.t.sf(np.abs(t), dft)})


def bh(p):
    return stats.false_discovery_control(np.asarray(p))


def fractions(counts):
    """NNLS cell fractions, as methods/depot-surfaceome/deconvolve_and_adjust.py."""
    ref = pd.read_csv(os.path.join(RAW, 'ref', 'emont_sat_pseudobulk_cpm.csv'), index_col=0)
    cpm = counts / counts.sum(axis=0) * 1e6
    marks = set()
    for t in ref.columns:
        score = (ref[t] + 1) / (ref.drop(columns=[t]).mean(axis=1) + 1)
        marks |= set(score[ref[t] >= 20].sort_values(ascending=False).head(50).index)
    genes = [g for g in sorted(marks) if g in cpm.index]
    A = ref.loc[genes].values
    A = A / np.linalg.norm(A, axis=0, keepdims=True)
    out = {}
    for s in cpm.columns:
        b = cpm.loc[genes, s].values
        x, _ = optimize.nnls(A, b / np.linalg.norm(b))
        out[s] = x / x.sum()
    F = pd.DataFrame(out, index=ref.columns).T
    F['myeloid_total'] = F[['macrophage', 'monocyte', 'dendritic_cell', 'neutrophil']].sum(axis=1)
    return F
