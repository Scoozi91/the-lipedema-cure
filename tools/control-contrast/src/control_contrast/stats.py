"""The statistics, and nothing else: no file access, no biology.

``tmm`` follows Robinson & Oshlack 2010 (edgeR ``calcNormFactors`` defaults).
``moderated_t`` follows Smyth 2004 (limma ``eBayes(trend=FALSE)``). Both are
tested against the R packages in ``tests/test_against_r.py``.
"""
from __future__ import annotations

import itertools
import math

import numpy as np
import pandas as pd
from scipy import optimize, special, stats


def cpm(counts: pd.DataFrame) -> pd.DataFrame:
    """Counts per million of each library's total."""
    return counts / counts.sum(axis=0) * 1e6


def tmm(counts: pd.DataFrame, logratio_trim: float = 0.3, sum_trim: float = 0.05) -> np.ndarray:
    """Trimmed-mean-of-M-values scaling factors, one per library, geometric mean 1."""
    x = counts.to_numpy(dtype=float)
    x = x[x.sum(axis=1) > 0]
    lib = x.sum(axis=0)
    upper = np.quantile(x, 0.75, axis=0) / lib
    ref = int(np.argmin(np.abs(upper - upper.mean())))
    factors = np.ones(x.shape[1])
    for j in range(x.shape[1]):
        o, r, no, nr = x[:, j], x[:, ref], lib[j], lib[ref]
        with np.errstate(divide="ignore", invalid="ignore"):
            m = np.log2((o / no) / (r / nr))
            a = 0.5 * (np.log2(o / no) + np.log2(r / nr))
            v = (no - o) / no / o + (nr - r) / nr / r
        ok = np.isfinite(m) & np.isfinite(a) & (a > -1e10)
        m, a, v = m[ok], a[ok], v[ok]
        if len(m) == 0 or np.max(np.abs(m)) < 1e-6:
            continue
        n = len(m)
        low_m, low_a = np.floor(n * logratio_trim) + 1, np.floor(n * sum_trim) + 1
        rank_m, rank_a = stats.rankdata(m), stats.rankdata(a)
        keep = ((rank_m >= low_m) & (rank_m <= n + 1 - low_m)
                & (rank_a >= low_a) & (rank_a <= n + 1 - low_a))
        factors[j] = 2 ** (np.sum(m[keep] / v[keep]) / np.sum(1 / v[keep]))
    return factors / np.exp(np.mean(np.log(factors)))


def log_cpm(counts: pd.DataFrame, min_libraries: int, min_cpm: float = 1.0) -> pd.DataFrame:
    """log2(CPM + 1) on TMM-effective library sizes, for genes that pass the filter.

    A gene is kept if its CPM exceeds ``min_cpm`` in at least ``min_libraries``.
    """
    scaled = counts / (counts.sum(axis=0) * tmm(counts)) * 1e6
    return np.log2(scaled + 1)[(scaled > min_cpm).sum(axis=1) >= min_libraries]


def _trigamma_inverse(x: float) -> float:
    y = 0.5 + 1 / x
    for _ in range(50):
        tri = special.polygamma(1, y)
        step = tri * (1 - tri / x) / special.polygamma(2, y)
        y += step
        if abs(step / y) < 1e-10:
            break
    return float(y)


def variance_prior(s2: np.ndarray, df: int) -> tuple[float, float]:
    """limma's ``fitFDist`` without a trend: prior variance and prior degrees of freedom."""
    s2 = np.maximum(s2, 1e-5 * np.median(s2))
    e = np.log(s2) - special.digamma(df / 2) + np.log(df / 2)
    spread = e.var(ddof=1) - special.polygamma(1, df / 2)
    if spread <= 0:
        return float(np.exp(e.mean())), math.inf
    d0 = 2 * _trigamma_inverse(spread)
    return float(np.exp(e.mean() + special.digamma(d0 / 2) - np.log(d0 / 2))), d0


def moderated_t(y: np.ndarray, design: np.ndarray, coefficient: int = 0) -> pd.DataFrame:
    """Empirical-Bayes t-test of one coefficient, for every row of ``y`` (genes x samples).

    Returns ``log2FC``, its 95% interval, ``t``, two-sided ``p`` and the degrees of freedom.
    """
    n, k = design.shape
    if n - k < 1:
        raise ValueError(f"{n} samples cannot support {k} coefficients")
    xtx_inv = np.linalg.inv(design.T @ design)
    beta = y @ design @ xtx_inv
    df = n - k
    s2 = ((y - beta @ design.T) ** 2).sum(axis=1) / df
    prior, d0 = variance_prior(s2, df)
    posterior = np.full_like(s2, prior) if math.isinf(d0) else (d0 * prior + df * s2) / (d0 + df)
    df_total = min(d0 + df, df * len(s2))
    se = np.sqrt(posterior * xtx_inv[coefficient, coefficient])
    b = beta[:, coefficient]
    t = b / se
    half = stats.t.isf(0.025, df_total) * se
    return pd.DataFrame({"log2FC": b, "ci_low": b - half, "ci_high": b + half,
                         "t": t, "p": 2 * stats.t.sf(np.abs(t), df_total), "df": df_total})


def one_arm(d: np.ndarray, covariates: np.ndarray | None = None) -> pd.DataFrame:
    """Is the mean within-woman difference zero? With covariates: at zero covariate shift."""
    columns = [np.ones(d.shape[1])] + ([] if covariates is None else list(covariates.T))
    return moderated_t(d, np.column_stack(columns))


def two_arms(d: np.ndarray, is_case: np.ndarray, covariates: np.ndarray | None = None) -> pd.DataFrame:
    """Difference between arms in the within-woman difference (case minus control)."""
    columns = [np.ones(len(is_case)), is_case.astype(float)]
    if covariates is not None:
        columns += list((covariates - covariates.mean(axis=0)).T)
    return moderated_t(d, np.column_stack(columns), 1)


def worst_leave_one_out_p(d: np.ndarray, is_case: np.ndarray) -> np.ndarray:
    """The largest p each gene gives when any one woman is removed."""
    return np.max([two_arms(np.delete(d, i, axis=1), np.delete(is_case, i))["p"].to_numpy()
                   for i in range(len(is_case))], axis=0)


def detectable(half_width: float, df: float, alpha: float = 1e-4, power: float = 0.8) -> float:
    """The difference found with this ``power`` at p < ``alpha``, given the half-width of its 95% interval."""
    df = min(df, 1000.0)
    cut = stats.t.isf(alpha / 2, df)
    size = optimize.brentq(lambda ncp: stats.nct.sf(cut, df, ncp) - power, 0, 10 * cut)
    return float(half_width * size / stats.t.isf(0.025, df))


def fdr(p) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values."""
    return stats.false_discovery_control(np.asarray(p, dtype=float))


def relabelling_test(d: np.ndarray, is_case: np.ndarray, alpha: float = 0.01,
                     max_permutations: int = 10_000, seed: int = 0) -> dict:
    """Does the case/control label explain more genes than a random label would?

    Counts genes with p < ``alpha`` for the real labels, then for every possible
    relabelling (or ``max_permutations`` random ones when there are more). Tests
    the whole transcriptome at once, so it needs no per-gene correction.
    """
    n, k = len(is_case), int((~is_case).sum())
    exhaustive = math.comb(n, k) <= max_permutations
    if exhaustive:
        masks = np.zeros((math.comb(n, k), n), dtype=bool)
        for row, chosen in enumerate(itertools.combinations(range(n), k)):
            masks[row, list(chosen)] = True
    else:
        rng = np.random.default_rng(seed)
        masks = np.argsort(rng.random((max_permutations, n)), axis=1) < k
    centred = d - d.mean(axis=1, keepdims=True)
    total_ss = (centred ** 2).sum(axis=1)

    def count(block: np.ndarray) -> np.ndarray:
        control_sum = centred @ block.T.astype(float)
        effect = -control_sum / (n - k) - control_sum / k       # case mean minus control mean
        scale = 1 / k + 1 / (n - k)
        s2 = (total_ss[:, None] - effect ** 2 / scale) / (n - 2)
        out = np.empty(block.shape[0], dtype=int)
        for j in range(block.shape[0]):
            prior, d0 = variance_prior(s2[:, j], n - 2)
            post = (np.full(len(s2), prior) if math.isinf(d0)
                    else (d0 * prior + (n - 2) * s2[:, j]) / (d0 + n - 2))
            df_total = min(d0 + n - 2, (n - 2) * len(s2))
            out[j] = np.sum(np.abs(effect[:, j]) / np.sqrt(post * scale) > stats.t.isf(alpha / 2, df_total))
        return out

    observed = int(count((~is_case)[None, :])[0])
    null = np.concatenate([count(masks[i:i + 250]) for i in range(0, len(masks), 250)])
    p = ((null >= observed).mean() if exhaustive
         else ((null >= observed).sum() + 1) / (len(null) + 1))
    return {"genes_p01": observed, "null_median": float(np.median(null)), "p": float(p),
            "relabellings": len(null), "exhaustive": exhaustive}
