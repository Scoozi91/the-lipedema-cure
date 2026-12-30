#!/usr/bin/env python3
"""Does liposuction work better in EARLY lipoedema? A stage-stratified read of LIPLEG.

LIPLEG (Podda et al., Lancet 2026, PMID 42692034) stratified randomisation by
lipoedema stage and was powered to show the effect within each of stages I, II
and III (~135 patients per stage). That makes it the only dataset able to speak
to whether operating earlier gives a better result - which is the pivot of the
"is early surgery disease-modifying?" question.

Numbers transcribed from the published paper (Table 1, Table 2, Table 3,
Figure 2) and the supplementary appendix, both in data/. Source values only -
no imputation.
"""
import numpy as np
from scipy import stats

# Figure 2 primary endpoint: >=2-point leg-pain reduction at 12 months
# stage: (lipo_success, lipo_n, cons_success, cons_n)
PRIMARY = {
    'Stage I':   (61, 90, 4, 42),
    'Stage II':  (69, 95, 3, 45),
    'Stage III': (60, 93, 3, 45),
}
TOTAL = (190, 278, 10, 132)

# Table 3, MMRM: baseline pain, 12-month pain, treatment difference (95% CI)
PAIN = {
    'Stage I':   dict(base_lipo=5.5, m12_lipo=1.8, base_cons=6.0, m12_cons=6.3,
                      diff=-4.24, lo=-4.99, hi=-3.49, emm12=1.85),
    'Stage II':  dict(base_lipo=6.4, m12_lipo=2.7, base_cons=6.3, m12_cons=6.7,
                      diff=-3.85, lo=-4.58, hi=-3.12, emm12=2.37),
    'Stage III': dict(base_lipo=6.8, m12_lipo=3.1, base_cons=6.8, m12_cons=6.8,
                      diff=-3.98, lo=-4.87, hi=-3.09, emm12=2.92),
}

# Table 2: treatment burden
BURDEN = {
    'Stage I':   dict(four_sessions=(50, 85), aspirate=[4.29, 3.98, 2.87, 2.69],
                      days_first_to_last=106),
    'Stage II':  dict(four_sessions=(51, 92), aspirate=[5.17, 4.76, 3.33, 3.21],
                      days_first_to_last=105),
    'Stage III': dict(four_sessions=(76, 88), aspirate=[5.18, 4.77, 4.72, 4.01],
                      days_first_to_last=126),
}


def or_ci(a, b, c, d):
    """OR with Woolf 95% CI; 0.5 continuity correction where a cell is zero."""
    if min(a, b, c, d) == 0:
        a, b, c, d = a + .5, b + .5, c + .5, d + .5
    orv = (a * d) / (b * c)
    se = np.sqrt(1/a + 1/b + 1/c + 1/d)
    return orv, orv * np.exp(-1.96 * se), orv * np.exp(1.96 * se)


print('=' * 78)
print('1. PRIMARY ENDPOINT BY STAGE  (>=2-point leg-pain reduction at 12 months)')
print('=' * 78)
print(f'{"":11} {"liposuction":>16} {"conservative":>16} {"OR (95% CI)":>24}')
tables = []
for s, (ls, ln, cs, cn) in PRIMARY.items():
    o, lo, hi = or_ci(ls, ln - ls, cs, cn - cs)
    tables.append((ls, ln - ls, cs, cn - cs))
    print(f'{s:11} {ls:4}/{ln:<3} ({100*ls/ln:4.1f}%) {cs:4}/{cn:<3} ({100*cs/cn:4.1f}%)'
          f'   {o:7.1f} ({lo:5.1f}-{hi:6.1f})')
ls, ln, cs, cn = TOTAL
o, lo, hi = or_ci(ls, ln - ls, cs, cn - cs)
print(f'{"TOTAL":11} {ls:4}/{ln:<3} ({100*ls/ln:4.1f}%) {cs:4}/{cn:<3} ({100*cs/cn:4.1f}%)'
      f'   {o:7.1f} ({lo:5.1f}-{hi:6.1f})')

# Woolf's test for homogeneity of the log odds ratios across stages.
# (A Breslow-Day implementation is easy to get wrong - Woolf's is exact and
# transparent: weight each stage's log-OR by its inverse variance and test the
# scatter about the pooled value.)
def woolf(tabs):
    lors, ws = [], []
    for A, B, C, D in tabs:
        if min(A, B, C, D) == 0:
            A, B, C, D = A + .5, B + .5, C + .5, D + .5
        lors.append(np.log((A * D) / (B * C)))
        ws.append(1.0 / (1/A + 1/B + 1/C + 1/D))
    lors, ws = np.array(lors), np.array(ws)
    pooled = (ws * lors).sum() / ws.sum()
    X2 = (ws * (lors - pooled) ** 2).sum()
    return np.exp(pooled), X2, 1 - stats.chi2.cdf(X2, len(tabs) - 1)

pooled_or, w2, wp = woolf(tables)
print(f'\nInverse-variance pooled OR = {pooled_or:.1f}')
print(f"Woolf test for homogeneity of ORs across stages: "
      f"X2 = {w2:.2f}, df = 2, p = {wp:.3f}")
print('  -> ' + ('ORs differ by stage' if wp < 0.05 else
                 'NO evidence the treatment effect differs by stage'))

# Do the liposuction response rates themselves differ?
obs = np.array([[PRIMARY[s][0], PRIMARY[s][1] - PRIMARY[s][0]] for s in PRIMARY])
chi2, p, _, _ = stats.chi2_contingency(obs)
print(f'\nLiposuction response rates 67.8% / 72.6% / 64.5%: '
      f'chi2 = {chi2:.2f}, p = {p:.3f}')
print('  -> ' + ('differ' if p < 0.05 else 'indistinguishable across stages'))

print('\n' + '=' * 78)
print('2. THE THING THE ODDS RATIOS HIDE: where patients END UP')
print('=' * 78)
print(f'{"":11} {"baseline":>9} {"12 months":>10} {"change":>8} {"treatment diff (95% CI)":>26}')
for s, d in PAIN.items():
    print(f'{s:11} {d["base_lipo"]:9.1f} {d["m12_lipo"]:10.1f} '
          f'{d["m12_lipo"]-d["base_lipo"]:8.1f} '
          f'{d["diff"]:9.2f} ({d["lo"]:.2f} to {d["hi"]:.2f})')
chg = [d['m12_lipo'] - d['base_lipo'] for d in PAIN.values()]
end = [d['m12_lipo'] for d in PAIN.values()]
print(f'\nPain REDUCTION is near-constant across stages: '
      f'{chg[0]:.1f} / {chg[1]:.1f} / {chg[2]:.1f}  (range {max(chg)-min(chg):.1f} points)')
print(f'Pain LEVEL AFTER treatment is not: '
      f'{end[0]:.1f} / {end[1]:.1f} / {end[2]:.1f}  (range {max(end)-min(end):.1f} points)')
print(f'MMRM estimated marginal means at 12 months: '
      + ' / '.join(f'{d["emm12"]:.2f}' for d in PAIN.values()))
print('\nStage I patients end at 1.8 and stage III at 3.1 on a 0-10 scale.')
print('The trial\'s own success threshold was a 2-point reduction, so a 1.3-point')
print('difference in final pain is not a rounding error.')

print('\n' + '=' * 78)
print('3. WHAT IT COSTS TO TREAT LATE')
print('=' * 78)
print(f'{"":11} {"needed 4 sessions":>19} {"cumulative aspirate":>21} {"course length":>15}')
for s, b in BURDEN.items():
    k, n = b['four_sessions']
    print(f'{s:11} {k:5}/{n:<3} ({100*k/n:4.0f}%)   {sum(b["aspirate"]):15.1f} L'
          f' {b["days_first_to_last"]:14} d')
k1, n1 = BURDEN['Stage I']['four_sessions']
k3, n3 = BURDEN['Stage III']['four_sessions']
o, lo, hi = or_ci(k3, n3 - k3, k1, n1 - k1)
_, pf = stats.fisher_exact([[k3, n3 - k3], [k1, n1 - k1]])
print(f'\nStage III vs stage I, odds of needing all four liposuctions: '
      f'OR {o:.1f} ({lo:.1f}-{hi:.1f}), Fisher p = {pf:.2e}')
print(f'Cumulative aspirate if all four sessions are done: '
      f'{sum(BURDEN["Stage I"]["aspirate"]):.1f} L (stage I) vs '
      f'{sum(BURDEN["Stage III"]["aspirate"]):.1f} L (stage III) '
      f'= {sum(BURDEN["Stage III"]["aspirate"]) - sum(BURDEN["Stage I"]["aspirate"]):+.1f} L')

print('\n' + '=' * 78)
print('4. SECONDARY ENDPOINTS WHERE STAGE I DOES *WORSE*  (OR, 95% CI)')
print('=' * 78)
sec = {'SF-36 physical': [(18.3, 6.2, 53.6), (16.3, 5.8, 46.1), (21.4, 7.5, 60.4)],
       'SF-36 mental':   [(2.1, 0.9, 4.9), (3.5, 1.5, 8.5), (2.5, 1.1, 5.9)],
       'DLQI':           [(5.7, 2.1, 15.2), (5.9, 2.1, 16.4), (6.5, 2.5, 17.3)],
       'PHQ-9':          [(10.3, 2.3, 46.7), (11.3, 2.6, 50.1), (11.4, 2.6, 50.7)],
       'Weight':         [(3.1, 0.6, 14.9), (9.5, 1.2, 74.0), (9.2, 1.2, 72.6)]}
print(f'{"":17} {"Stage I":>22} {"Stage II":>22} {"Stage III":>22}')
for k, v in sec.items():
    cells = []
    for o_, l_, h_ in v:
        mark = ' ns' if l_ < 1 else '   '
        cells.append(f'{o_:6.1f} ({l_:4.1f}-{h_:5.1f}){mark}')
    print(f'{k:17} ' + ' '.join(cells))
print('\n"ns" = 95% CI crosses 1. In stage I, neither the mental-health component')
print('nor weight reduction reached significance.')
