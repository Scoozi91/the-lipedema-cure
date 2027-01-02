#!/usr/bin/env python3
"""When women with lipedema lose weight, do their legs shrink less than other women's?

Every number below was typed in from the cited paper's own tables. Part 1 puts a
confidence interval on the lipedema-minus-comparison difference wherever a study
measured the legs of both groups. Part 2 expresses leg and whole-body loss as
percentages in the studies that had no comparison group. Part 3 checks two
things about the published evidence that change how it should be read: the
spread printed in Jeziorek 2022, and who was counted in the 2024 meta-analysis.

What would falsify the page's conclusion ("there is no good evidence that
lipedema legs resist weight loss"): a study measuring legs by DXA or MRI in both
groups at matched weight loss, whose interval shows lipedema legs losing less.

Limits. The intervals use reported means and SDs (Welch), not patient data. The
studies are small, so an interval that includes zero is not proof of equality;
the width is the point. Where a paper gives only medians, no interval is made.

Usage: python3 -I methods/diet-limb-response/limb_response.py   (no raw data needed)
"""
import csv
import math
import os

from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("OUT_DIR", os.path.join(ROOT, "data-processed", "diet-limb-response"))

# study, PMID, measure, unit, lipedema (mean change, SD, n), comparison (same)
# Negative = shrank. Di Renzo 2021 Table 3; Jeziorek 2023 Table 4.
CONTROLLED = [
    ("Di Renzo 2021", 33504026, "leg fat, DXA", "%", (-8.76, 7.20, 14), (-6.90, 6.23, 15)),
    ("Di Renzo 2021", 33504026, "arm fat, DXA", "%", (-6.66, 10.61, 14), (-7.79, 15.12, 15)),
    ("Di Renzo 2021", 33504026, "trunk fat, DXA", "%", (-0.81, 10.17, 14), (-13.77, 12.44, 15)),
    ("Di Renzo 2021", 33504026, "total fat, DXA", "%", (-3.10, 5.65, 14), (-9.94, 8.86, 15)),
    ("Jeziorek 2023", 38026822, "left thigh, tape", "cm", (-5.9, 3.1, 28), (-5.9, 2.2, 24)),
    ("Jeziorek 2023", 38026822, "right thigh, tape", "cm", (-5.9, 3.3, 28), (-5.9, 2.4, 24)),
]

# study, PMID, n, measure, before, after. Cifarelli 2025 Table 2; De Girolamo 2026 Table 1.
UNCONTROLLED = [
    ("Cifarelli 2025", 39652636, 9, "body weight (kg)", 108.2, 98.3),
    ("Cifarelli 2025", 39652636, 9, "total fat (kg)", 56.1, 49.1),
    ("Cifarelli 2025", 39652636, 9, "leg fat (kg)", 22.8, 20.4),
    ("Cifarelli 2025", 39652636, 9, "thigh subcutaneous fat (cm3)", 1660, 1401),
    ("Cifarelli 2025", 39652636, 9, "abdominal subcutaneous fat (cm3)", 3364, 2960),
    ("De Girolamo 2026", 41767202, 1, "body weight (kg)", 68.1, 60.7),
    ("De Girolamo 2026", 41767202, 1, "total fat (kg)", 24.8, 18.5),
    ("De Girolamo 2026", 41767202, 1, "leg fat (kg)", 11.1, 8.3),
    ("De Girolamo 2026", 41767202, 1, "trunk fat (kg)", 10.5, 7.5),
]

# Jeziorek 2022 (PMID 36035515) Table 4: printed mean change and SD, both arms.
JEZ22 = {
    "LCHF": [(8.2, 4.1), (3.0, 1.5), (1.8, .9), (4.2, 2.1), (6.4, 3.2), (2.6, 1.3),
             (1.2, .6), (1.2, .6), (7.8, 3.9), (7.4, 3.7), (4.9, 2.4), (4.4, 2.2),
             (2.5, 1.2), (2.6, 1.3), (1.3, .6), (1.3, .6)],
    "MFMC": [(2.1, 1.0), (.8, .4), (.6, .3), (.9, .5), (1.6, .8), (.5, .3),
             (.3, .1), (.2, .1), (2.3, 1.1), (2.5, 1.3), (1.3, .6), (1.3, .7),
             (.7, .4), (.6, .3), (.4, .2), (.2, .1)],
}

# Amato 2024 (PMID 39408242) Table 1: the N each study contributes to "329".
AMATO_N = {"Jeziorek 2022": 91, "Jeziorek 2023": 52, "Sorlie 2022": 9,
           "Jeziorek 2023b": 48, "Lundanes 2024": 70, "Sandnes 2022": 29,
           "Di Renzo 2023": 30}


def welch(a, b):
    (m1, s1, n1), (m2, s2, n2) = a, b
    v1, v2 = s1 ** 2 / n1, s2 ** 2 / n2
    df = (v1 + v2) ** 2 / (v1 ** 2 / (n1 - 1) + v2 ** 2 / (n2 - 1))
    d, half = m1 - m2, stats.t.ppf(.975, df) * math.sqrt(v1 + v2)
    return d, d - half, d + half


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for study, pmid, what, unit, lip, cmp_ in CONTROLLED:
        d, lo, hi = welch(lip, cmp_)
        rows.append([study, pmid, what, unit, *lip, *cmp_, f"{d:.2f}", f"{lo:.2f}", f"{hi:.2f}"])
        print(f"{study} {what}: difference {d:+.1f} {unit} (95% CI {lo:+.1f} to {hi:+.1f})")
    write("controlled.csv", ["study", "pmid", "measure", "unit", "lipedema_change", "lipedema_sd",
                             "lipedema_n", "comparison_change", "comparison_sd", "comparison_n",
                             "difference", "ci_low", "ci_high"], rows)
    rows = []
    for study, pmid, n, what, before, after in UNCONTROLLED:
        pct = 100 * (after - before) / before
        rows.append([study, pmid, n, what, before, after, f"{pct:.1f}"])
        print(f"{study} {what}: {pct:+.1f}%")
    write("uncontrolled.csv", ["study", "pmid", "n", "measure", "before", "after", "percent_change"], rows)

    share = (22.8 - 20.4) / (56.1 - 49.1)
    print(f"Cifarelli 2025: legs supplied {100 * share:.0f}% of the group-mean fat lost")
    # A printed SD equals half the printed mean if it lies within rounding of it (both are printed to one decimal).
    hits = sum(abs(s - m / 2) <= .075 + 1e-9 for arm in JEZ22.values() for m, s in arm)
    print(f"Jeziorek 2022: SD is half the mean, within rounding, in {hits} of "
          f"{sum(map(len, JEZ22.values()))} printed changes")
    print(f"Amato 2024: study totals sum to {sum(AMATO_N.values())}")


if __name__ == "__main__":
    main()
