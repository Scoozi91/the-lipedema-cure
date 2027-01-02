#!/usr/bin/env python3
"""Compare the two arms of the largest pneumatic-compression trial in lipedema.

Herbst KL et al., Life 2025;15:725 (PMID 40430153, CC BY) randomised 46 women, all
in 20-30 mmHg leggings, to a pneumatic pump (n = 22) or no pump (n = 24) for 30 days.
The paper tests each arm against its own baseline and never tests the arms against
each other. "Significant in one arm, not in the other" is not a test of the pump.

This script makes that comparison from the means and SDs printed in Tables 3 and 4:
  1. day-30 values, pump against no pump (Welch t from summary statistics);
  2. the difference in change. The paper gives no SD of change, so it is bracketed
     by assuming a before-after correlation of 0.5 and of 0.8.

What would falsify the reading in findings/compression-therapy.md: fat-depth
differences whose intervals exclude zero, or symptom differences that do not.

Limits: rounded published summaries, not patient data; an unblinded trial; no
correction for the number of outcomes; the right and left legs are the same women.
The control arm's symptom scores are printed identically for both legs, so only the
right leg is used for symptoms.

Output: data-processed/compression/herbst_between_group.csv
Usage:  python3 -I methods/compression/herbst_between_group.py
"""
import csv
import math
import os

from scipy import stats

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.environ.get("OUT_DIR", os.path.join(REPO, "data-processed", "compression"))
N_PUMP, N_NONE = 22, 24

# name: pump before (mean, SD), pump after, no-pump before, no-pump after
# Table 4, right leg, 0-10 scales.
SYMPTOMS = {
    "Tenderness": ((4.6, 2.2), (2.5, 1.7), (4.7, 2.2), (3.7, 1.9)),
    "Aching or throbbing": ((4.5, 2.4), (1.3, 1.8), (4.1, 2.3), (2.9, 2.4)),
    "Burning or stinging": ((2.6, 2.4), (0.59, 1.3), (2.2, 2.4), (1.7, 1.9)),
    "Tiredness or heaviness": ((5.5, 2.5), (1.9, 1.9), (5.0, 2.3), (4.0, 2.5)),
    "Swelling or tightness": ((4.5, 2.6), (1.5, 1.5), (4.8, 2.5), (3.7, 2.4)),
    "Difficulty walking": ((4.1, 2.8), (0.7, 1.3), (2.5, 2.9), (1.8, 2.0)),
    "Easy bruising": ((5.9, 3.0), (3.3, 3.2), (5.9, 2.89), (5.0, 2.5)),
}
# Table 3, ultrasound fat depth in cm, the "Pre" column of Visit 2 and of Visit 3.
DEPTH = {
    "Right anterior thigh": ((2.3, 1.0), (2.1, 0.8), (2.2, 1.0), (2.3, 1.0)),
    "Right lateral thigh": ((2.2, 0.9), (2.1, 0.6), (2.1, 1.1), (2.2, 0.9)),
    "Right medial thigh": ((2.6, 1.2), (2.3, 1.0), (2.3, 1.2), (2.5, 1.1)),
    "Right medial knee": ((1.9, 0.7), (1.5, 0.3), (1.9, 1.1), (1.5, 0.5)),
    "Right pad under knee": ((0.86, 0.4), (0.9, 0.4), (0.84, 0.4), (0.94, 0.5)),
    "Right posterior calf": ((1.5, 0.3), (1.4, 0.2), (1.44, 0.5), (1.4, 0.4)),
    "Left anterior thigh": ((2.2, 1.0), (2.1, 0.8), (2.1, 0.9), (2.2, 1.0)),
    "Left lateral thigh": ((2.2, 0.8), (2.0, 0.6), (2.1, 1.0), (2.2, 0.9)),
    "Left medial thigh": ((2.6, 1.2), (2.3, 1.0), (2.3, 1.2), (2.5, 1.1)),
    "Left medial knee": ((1.9, 0.6), (1.5, 0.2), (1.7, 0.7), (1.4, 0.5)),
    "Left pad under knee": ((0.86, 0.4), (1.0, 0.7), (0.82, 0.4), (1.0, 0.5)),
    "Left posterior calf": ((1.5, 0.3), (1.4, 0.2), (1.5, 0.5), (1.4, 0.4)),
}


def welch(m1, s1, n1, m2, s2, n2):
    """Difference m1 - m2 with its 95% interval and p value."""
    v1, v2 = s1 ** 2 / n1, s2 ** 2 / n2
    se = math.sqrt(v1 + v2)
    df = (v1 + v2) ** 2 / (v1 ** 2 / (n1 - 1) + v2 ** 2 / (n2 - 1))
    diff, half = m1 - m2, stats.t.ppf(0.975, df) * se
    return diff, diff - half, diff + half, 2 * stats.t.sf(abs(diff) / se, df)


def sd_change(before, after, r):
    return math.sqrt(before ** 2 + after ** 2 - 2 * r * before * after)


def main():
    rows = []
    for kind, table in (("symptom_0_10", SYMPTOMS), ("fat_depth_cm", DEPTH)):
        for name, (pb, pa, nb, na) in table.items():
            row = {"kind": kind, "measure": name,
                   "pump_change": round(pa[0] - pb[0], 2), "no_pump_change": round(na[0] - nb[0], 2)}
            d, lo, hi, p = welch(*pa, N_PUMP, *na, N_NONE)
            row.update(day30_diff=round(d, 2), day30_lo=round(lo, 2), day30_hi=round(hi, 2), day30_p=f"{p:.2g}")
            for r in (0.5, 0.8):
                d, lo, hi, p = welch(pa[0] - pb[0], sd_change(pb[1], pa[1], r), N_PUMP,
                                     na[0] - nb[0], sd_change(nb[1], na[1], r), N_NONE)
                tag = f"r{int(r * 10):02d}"
                row["change_diff"] = round(d, 2)
                row.update({f"change_lo_{tag}": round(lo, 2), f"change_hi_{tag}": round(hi, 2),
                            f"change_p_{tag}": f"{p:.2g}"})
            rows.append(row)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "herbst_between_group.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(*r.values(), sep="\t")
    for kind in ("symptom_0_10", "fat_depth_cm"):
        sub = [r for r in rows if r["kind"] == kind]
        print(kind, "day-30 p<0.05:", sum(float(r["day30_p"]) < 0.05 for r in sub), "of", len(sub),
              "| change p<0.05 (r=0.5, 0.8):", *(sum(float(r[f"change_p_{t}"]) < 0.05 for r in sub) for t in ("r05", "r08")))


if __name__ == "__main__":
    main()
