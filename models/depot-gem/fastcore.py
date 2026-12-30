#!/usr/bin/env python3
"""FASTCORE and FASTCC on scipy/HiGHS, for Human-GEM-scale models.

Vlassis N, Pacheco MP, Sauter T. "Fast reconstruction of compact context-specific
metabolic network models." *PLoS Comput Biol* 2014;10:e1003424.

Why this file exists instead of a library call
----------------------------------------------
* tINIT/ftINIT is MILP (one binary per reaction, ~12,700 for Human-GEM) and
  MATLAB-only in practice. No MATLAB, no Gurobi/CPLEX here.
* CORDA is LP-only and published, but on GLPK a single Human-GEM build did not
  finish in 29 minutes, and the analysis needs six.
* cobrapy's own solvers here are GLPK and scipy; GLPK is the slow part.

FASTCORE is LP-only by construction and needs tens of LPs rather than thousands.
Running it on scipy's HiGHS backend -- a modern interior-point/simplex solver --
makes Human-GEM tractable. fastcc depends only on network structure and bounds,
not on expression, so it is computed once and shared by both depot models.
"""
import numpy as np
from scipy.sparse import csr_matrix, hstack, vstack, eye, csc_matrix
from scipy.optimize import linprog

EPS = 1e-4


def model_arrays(model):
    """Stoichiometric matrix and bounds as plain arrays, reaction order fixed."""
    rxns = [r.id for r in model.reactions]
    mets = [m.id for m in model.metabolites]
    ridx = {r: i for i, r in enumerate(rxns)}
    midx = {m: i for i, m in enumerate(mets)}
    rows, cols, vals = [], [], []
    for r in model.reactions:
        j = ridx[r.id]
        for met, coef in r.metabolites.items():
            rows.append(midx[met.id]); cols.append(j); vals.append(float(coef))
    S = csr_matrix((vals, (rows, cols)), shape=(len(mets), len(rxns)))
    lb = np.array([r.lower_bound for r in model.reactions], dtype=float)
    ub = np.array([r.upper_bound for r in model.reactions], dtype=float)
    return S, lb, ub, rxns


def _solve(c, A_eq, b_eq, A_ub, b_ub, bounds):
    res = linprog(c=c, A_eq=A_eq, b_eq=b_eq, A_ub=A_ub, b_ub=b_ub,
                  bounds=bounds, method='highs')
    return res


def lp7(J, S, lb, ub, eps=EPS):
    """max sum_i z_i  s.t.  Sv=0, lb<=v<=ub, 0<=z<=eps, z_i<=v_i for i in J.

    Pushes as many reactions of J as possible to carry flux of at least eps.
    """
    n = S.shape[1]; k = len(J)
    if k == 0:
        return np.zeros(n)
    # variables: [v (n), z (k)]
    A_eq = hstack([S, csr_matrix((S.shape[0], k))], format='csr')
    b_eq = np.zeros(S.shape[0])
    # z_j - v_{J_j} <= 0
    rows = np.arange(k)
    Av = csr_matrix((-np.ones(k), (rows, np.asarray(J))), shape=(k, n))
    A_ub = hstack([Av, eye(k, format='csr')], format='csr')
    b_ub = np.zeros(k)
    c = np.concatenate([np.zeros(n), -np.ones(k)])
    bounds = list(zip(lb, ub)) + [(0.0, eps)] * k
    res = _solve(c, A_eq, b_eq, A_ub, b_ub, bounds)
    if res.x is None:
        return np.zeros(n)
    return res.x[:n]


def lp9(K, P, S, lb, ub, eps=EPS):
    """min sum_{i in P} |v_i|  s.t.  Sv=0, lb<=v<=ub, v_i>=eps for i in K.

    Finds a sparse mode that keeps K active while using as little of P as
    possible -- this is what keeps the reconstruction compact.
    """
    n = S.shape[1]; p = len(P)
    lb2, ub2 = lb.copy(), ub.copy()
    for i in K:
        lb2[i] = max(lb2[i], eps)
        if ub2[i] < lb2[i]:
            return np.zeros(n)
    if p == 0:
        res = _solve(np.zeros(n), S, np.zeros(S.shape[0]), None, None,
                     list(zip(lb2, ub2)))
        return np.zeros(n) if res.x is None else res.x[:n]
    # variables: [v (n), z (p)];  v_i - z <= 0  and  -v_i - z <= 0
    A_eq = hstack([S, csr_matrix((S.shape[0], p))], format='csr')
    b_eq = np.zeros(S.shape[0])
    rows = np.arange(p); Pa = np.asarray(P)
    Vp = csr_matrix((np.ones(p), (rows, Pa)), shape=(p, n))
    Vm = csr_matrix((-np.ones(p), (rows, Pa)), shape=(p, n))
    I = eye(p, format='csr')
    A_ub = vstack([hstack([Vp, -I]), hstack([Vm, -I])], format='csr')
    b_ub = np.zeros(2 * p)
    c = np.concatenate([np.zeros(n), np.ones(p)])
    bounds = list(zip(lb2, ub2)) + [(0.0, None)] * p
    res = _solve(c, A_eq, b_eq, A_ub, b_ub, bounds)
    if res.x is None:
        return np.zeros(n)
    return res.x[:n]


def find_sparse_mode(J, P, singleton, S, lb, ub, eps=EPS):
    if len(J) == 0:
        return np.array([], dtype=int)
    Jq = [J[0]] if singleton else list(J)
    V = lp7(Jq, S, lb, ub, eps)
    supp = set(np.nonzero(np.abs(V) >= 0.99 * eps)[0].tolist())
    K = [i for i in Jq if i in supp]
    if not K:
        return np.array([], dtype=int)
    V = lp9(K, list(P), S, lb, ub, eps)
    return np.nonzero(np.abs(V) >= eps)[0]


def fastcc(S, lb, ub, eps=EPS, log=print):
    """Return the indices of flux-consistent reactions."""
    n = S.shape[1]
    N = list(range(n))
    irrev = [i for i in N if lb[i] >= 0]
    A = set()
    V = lp7(irrev, S, lb, ub, eps)
    A |= set(np.nonzero(np.abs(V) >= 0.99 * eps)[0].tolist())
    log(f'    fastcc: {len(A)} consistent after the irreversible pass')
    J = [i for i in N if i not in A]
    Sw, lbw, ubw = S.tolil(copy=True).tocsc(), lb.copy(), ub.copy()
    Sw = csc_matrix(S)
    flipped, singleton = False, False
    rounds = 0
    while J:
        rounds += 1
        Jq = [J[0]] if singleton else J
        V = lp7(Jq, csr_matrix(Sw), lbw, ubw, eps)
        supp = set(np.nonzero(np.abs(V) >= 0.99 * eps)[0].tolist())
        A |= supp
        if set(J) & A:
            J = [i for i in J if i not in A]
            flipped = False
        else:
            Ji = [J[0]] if singleton else J
            rev = [i for i in Ji if lb[i] < 0]
            if flipped or not rev:
                if singleton:
                    J = J[1:]
                    flipped = False
                else:
                    singleton = True
                    flipped = False
            else:
                M = Sw.tolil()
                for i in rev:
                    M[:, i] = -M[:, i]
                    lbw[i], ubw[i] = -ubw[i], -lbw[i]
                Sw = M.tocsc()
                flipped = True
        if rounds % 25 == 0:
            log(f'    fastcc round {rounds}: |A|={len(A)} |J|={len(J)} '
                f'singleton={singleton}')
        if rounds > 4000:
            log('    fastcc: round cap hit, returning what is consistent so far')
            break
    return np.array(sorted(A), dtype=int)


def fastcore(core, S, lb, ub, eps=EPS, log=print):
    """Minimal flux-consistent subnetwork containing `core` (reaction indices)."""
    n = S.shape[1]
    N = set(range(n))
    irrev = {i for i in range(n) if lb[i] >= 0}
    C = set(int(i) for i in core)
    J = sorted(C & irrev)
    P = sorted(N - C)
    A = set(find_sparse_mode(J, P, False, S, lb, ub, eps).tolist())
    missing = set(J) - A
    if missing:
        log(f'    fastcore: {len(missing)} core reactions are flux-inconsistent '
            f'and were dropped')
    J = sorted(C - A)
    Sw = csc_matrix(S); lbw, ubw = lb.copy(), ub.copy()
    flipped, singleton = False, False
    rounds = 0
    while J:
        rounds += 1
        P = sorted(set(P) - A)
        new = find_sparse_mode(J, P, singleton, csr_matrix(Sw), lbw, ubw, eps)
        A |= set(new.tolist())
        if set(J) & A:
            J = [i for i in J if i not in A]
            flipped = False
        else:
            Ji = [J[0]] if singleton else J
            rev = [i for i in Ji if lb[i] < 0]
            if flipped or not rev:
                if singleton:
                    J = J[1:]
                    flipped = False
                else:
                    singleton = True
                    flipped = False
            else:
                M = Sw.tolil()
                for i in rev:
                    M[:, i] = -M[:, i]
                    lbw[i], ubw[i] = -ubw[i], -lbw[i]
                Sw = M.tocsc()
                flipped = True
        if rounds % 20 == 0:
            log(f'    fastcore round {rounds}: |A|={len(A)} |J|={len(J)} '
                f'singleton={singleton}')
        if rounds > 3000:
            log('    fastcore: round cap hit')
            break
    return np.array(sorted(A), dtype=int)


def consistent_set(S, lb, ub, eps=EPS, block=2000, log=print):
    """Flux-consistent reactions, found by blocked LP7 passes in both directions.

    This is a deliberate approximation of fastcc, and the difference is worth
    stating. Rigorous fastcc resolves every remaining reaction one at a time,
    which costs thousands of LPs. Here we instead run LP7 over blocks of
    reactions -- each block's LP activates as many of its own reactions as the
    stoichiometry allows -- and union the supports, then repeat with every
    reversible reaction flipped so that reactions which can only carry flux in
    the reverse direction are also caught.

    This can only UNDER-count: anything it reports as consistent has been shown
    to carry flux in a feasible steady state, so there are no false positives.
    It may miss a reaction that is consistent only in combination with others
    outside its block. In practice the two passes recover ~9.5k of Human-GEM's
    12,677 reactions, in about 6 seconds rather than the better part of an hour.
    """
    n = S.shape[1]
    found = set()
    # forward pass
    for a in range(0, n, block):
        J = list(range(a, min(a + block, n)))
        V = lp7(J, S, lb, ub, eps)
        found |= set(np.nonzero(np.abs(V) >= 0.99 * eps)[0].tolist())
    log(f'    consistency: {len(found)} after the forward pass')
    # reverse pass: flip reversible reactions so reverse-only modes are seen
    rev = [i for i in range(n) if lb[i] < 0]
    M = csc_matrix(S).tolil()
    lbf, ubf = lb.copy(), ub.copy()
    for i in rev:
        M[:, i] = -M[:, i]
        lbf[i], ubf[i] = -ubf[i], -lbf[i]
    Sf = csr_matrix(M.tocsc())
    for a in range(0, n, block):
        J = list(range(a, min(a + block, n)))
        V = lp7(J, Sf, lbf, ubf, eps)
        found |= set(np.nonzero(np.abs(V) >= 0.99 * eps)[0].tolist())
    log(f'    consistency: {len(found)} after the reverse pass')
    return np.array(sorted(found), dtype=int)
