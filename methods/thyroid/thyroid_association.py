#!/usr/bin/env python3
"""Is thyroid disease really commoner in lipedema, and does myxedema explain anything?

Part 1 puts confidence intervals on every published prevalence of hypothyroidism
or thyroid autoimmunity in a lipedema cohort, typed in below from the cited
papers. Part 2 tests the comparisons for which counts are published, and states
what size of association each could have missed. Part 3 asks how much of the one
significant odds ratio obesity alone could produce. Part 4 reads a
thyroid-hormone and hyaluronan panel out of the depot contrast this repository
has already computed, with the same contrast in women without lipedema beside it.

What would falsify the page's conclusion ("recorded hypothyroidism is commoner
than general-population rates; a link specific to lipedema is unproven"):
  - an age- and BMI-matched comparison with antibodies measured the same way in
    both arms, whose interval excludes 1; or, in the other direction,
  - the same comparison with an interval that excludes 1.5.

Limits. The depot contrast compares two sites in the SAME woman. Thyroid hormone
is systemic, so it cannot detect a whole-body thyroid effect; it can only say
whether the affected depot looks locally hypothyroid or hyaluronan-producing.
The panel was chosen after this repository's sodium analysis had already reported
HAS2, HAS3, HYAL1, HYAL2 and XYLT1, so it is not blind. Participants' thyroid
status is not in the dataset.

Usage: python3 -I methods/thyroid/thyroid_association.py   (no raw data needed)
"""
import csv
import math
import os

from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("OUT_DIR", os.path.join(ROOT, "data-processed", "thyroid"))
DEPOT = os.path.join(ROOT, "data-processed", "depot-paired",
                     "lipedema_vs_GSE143448_control.csv")

# study, PMID, k, n, what was counted, how it was found out, k given in paper?
COHORTS = [
    ("Bauer 2019", 31764671, 75, 209, "hypothyroidism", "patient survey", True),
    ("Dudek 2021", 33446179, 31, 98, "hypothyroidism", "patient survey", True),
    ("Hamatschek 2022", 35628962, 160, 511, "hypothyroidism", "surgical clinic questionnaire", False),
    ("Patton 2024", 38338878, 105, 360, "hypothyroidism, current or past", "clinic, history and blood tests", True),
    ("Amato 2025", 41542013, 179, 637, "hypothyroidism", "patient survey", True),
    ("Wright 2023", 38046224, 49, 189, "hypothyroidism", "surgical clinic records", True),
    ("Chachaj 2023", 37101701, 12, 51, "treated hypothyroidism", "angiology clinic", False),
    ("Kodim 2023", 37314596, 37, 178, "hypothyroidism", "surgical clinic records", False),
    ("Falck 2022", 36401222, 49, 245, "hypothyroidism", "patient association survey", False),
    ("Arslan 2026", 42453672, 15, 86, "hypothyroidism", "self-report or records", True),
    ("Alosaimi 2024", 39296611, 19, 115, "hypothyroidism", "clinic", True),
    ("Luta 2025", 40111978, 45, 381, "hypothyroidism", "university hospital records", True),
    ("Romeijn 2018", 29748843, 19, 163, "thyroid disease", "patient survey", True),
    ("Kunzova 2025", 40778367, 3, 43, "hypothyroidism", "patient survey", True),
    ("Hersant 2026", 40397828, 4, 191, "hypothyroidism", "surgical clinic records", True),
]

# study, PMID, comparator, cases k/n, comparators k/n
TWO_BY_TWO = [
    ("Amato 2022", 35677743, "general-population women, screen negative", 6, 31, 23, 222),
    ("Chachaj 2023", 37101701, "women with overweight/obesity, same clinic", 12, 51, 10, 31),
]

PANEL = {
    "thyroid hormone receptor / transport / activation":
        ["THRA", "THRB", "SLC16A2", "DIO1", "DIO2", "TSHR"],
    "thyroid hormone responsive": ["KLF9", "THRSP", "HR", "ME1"],
    "hyaluronan synthesis": ["HAS1", "HAS2", "HAS3"],
    "hyaluronan breakdown": ["HYAL1", "HYAL2", "CEMIP", "CEMIP2"],
    "sulphated GAG initiation (NOT the myxedema GAG)": ["XYLT1"],
    "elastic fibre": ["ELN", "FBN1"],
}


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def save(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def n_per_arm(p0, odds_ratio, z=1.959964 + 0.841621):
    o = p0 / (1 - p0) * odds_ratio
    p1 = o / (1 + o)
    return math.ceil(z * z * (p0 * (1 - p0) + p1 * (1 - p1)) / (p1 - p0) ** 2)


def main():
    os.makedirs(OUT, exist_ok=True)

    print("1. Uncontrolled prevalence")
    rows = []
    for s, pmid, k, n, what, how, exact in COHORTS:
        lo, hi = wilson(k, n)
        rows.append([s, pmid, k, n, "reported" if exact else "from percentage",
                     round(100 * k / n, 1), round(100 * lo, 1), round(100 * hi, 1), what, how])
        print("   %-16s %3d/%-3d %5.1f%% (%.1f-%.1f)" % (s, k, n, 100 * k / n, 100 * lo, 100 * hi))
    save("cohort_prevalence.csv",
         ["study", "pmid", "k", "n", "count_source", "percent", "ci_low", "ci_high",
          "counted", "ascertainment"], rows)
    pc = sorted(r[5] for r in rows)
    print("   range %.1f-%.1f, median %.1f, %d cohorts" % (pc[0], pc[-1], pc[len(pc) // 2], len(pc)))

    print("\n   Patton 2024 antibodies: table rows sum to %d/%d = %.1f%% (%.1f-%.1f)" % (
        26 + 30 + 21, 93 + 94 + 50, 100 * 77 / 237, *[100 * x for x in wilson(77, 237)]))
    print("   if all 123 untested women were negative: %.1f%%" % (100 * 77 / 360))
    print("   Tg/TPO overlap 38.8% (Pedersen 2003) on US female rates (Hollowell 2002):")
    for age, tpo, tg in (("30-39", 14.2, 14.5), ("40-49", 18.0, 16.4)):
        print("     women %s, either antibody ~ %.1f%%" % (age, (tpo + tg) / 1.388))

    print("\n2. Comparisons with counts")
    rows = []
    for s, pmid, comp, a, n1, c, n0 in TWO_BY_TWO:
        b, d = n1 - a, n0 - c
        r = stats.contingency.odds_ratio([[a, b], [c, d]], kind="conditional")
        ci = r.confidence_interval(0.95)
        p = stats.fisher_exact([[a, b], [c, d]])[1]
        rows.append([s, pmid, comp, a, n1, c, n0, round(r.statistic, 2),
                     round(ci.low, 2), round(ci.high, 2), round(p, 3)])
        print("   %-13s %d/%d vs %d/%d  OR %.2f (%.2f-%.2f) p=%.3f" % (
            s, a, n1, c, n0, r.statistic, ci.low, ci.high, p))
    save("controlled_comparisons.csv",
         ["study", "pmid", "comparator", "k_lipedema", "n_lipedema", "k_comparator",
          "n_comparator", "odds_ratio", "ci_low", "ci_high", "fisher_p"], rows)

    print("\n3. Could obesity alone give the Spanish OR of 2.21? (Song 2019 RR 1.86)")
    for pc1, pc0 in ((0.4, 0.2), (0.52, 0.2), (0.7, 0.15)):
        print("   obesity %d%% vs %d%%: confounding factor %.2f" % (
            100 * pc1, 100 * pc0, (1 + pc1 * 0.86) / (1 + pc0 * 0.86)))

    print("\n   Women per arm, 80% power, antibody rate 20% in controls:")
    for o in (1.5, 2.0):
        print("     OR %.1f: %d" % (o, n_per_arm(0.20, o)))

    print("\n4. Depot panel (femoral vs abdominal)")
    with open(DEPOT) as fh:
        d = {r["symbol"]: r for r in csv.DictReader(fh)}
    rows = []
    for panel, genes in PANEL.items():
        for g in genes:
            r = d.get(g)
            if r is None:
                rows.append([panel, g, False] + [""] * 5)
                print("   %-9s not in the joined table" % g)
                continue
            v = [float(r[k]) for k in ("log2FC_fem_vs_abd", "p", "fdr", "ctrl_log2FC", "ctrl_p")]
            rows.append([panel, g, True] + ["%.3g" % x for x in v])
            print("   %-9s %+.2f FDR %.3f | controls %+.2f p=%.2f" % (g, v[0], v[2], v[3], v[4]))
    save("thyroid_hyaluronan_panel.csv",
         ["panel", "gene", "in_table", "lipedema_log2FC", "lipedema_p", "lipedema_fdr",
          "control_log2FC", "control_p"], rows)


if __name__ == "__main__":
    main()
