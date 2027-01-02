#!/usr/bin/env python3
"""How much of the lipedema literature is about each conservative therapy?

Counts, for each therapy keyword, how many records in the project's PubMed
corpus (literature/pubmed-corpus.json, 810 records, queried 2026-12-30) carry
that keyword **in the title**.

This is a title-only count. The stored corpus holds metadata only — no
abstracts — so a paper that discusses a therapy without naming it in the title
is not counted here, and the numbers are a lower bound on coverage. They are
used in findings/why-current-treatments-help.md only to make one point that a
lower bound can support: that some therapies are entirely absent.

Outputs: data-processed/conservative-coverage/therapy_title_counts.csv

Usage:  python3 -I methods/conservative-coverage/therapy_coverage.py
"""
import csv
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CORPUS = os.path.join(REPO, "literature", "pubmed-corpus.json")
OUT_DIR = os.environ.get(
    "OUT_DIR", os.path.join(REPO, "data-processed", "conservative-coverage")
)

# Keyword -> regular expression matched case-insensitively against the title.
TERMS = [
    ("whole-body vibration / vibration plate", r"vibrat|vibroth"),
    ("compression (garment, bandage, pneumatic)", r"compress"),
    ("manual lymphatic drainage / decongestive therapy", r"lymphatic drainage|lymph drainage|decongest"),
    ("exercise / training / physical activity / aquatic", r"exercis|training|physical activity|aquatic"),
    ("diet / nutrition / ketogenic / carbohydrate", r"diet|ketog|nutrition|carbohydrate"),
    ("liposuction / surgery", r"liposuction|lipectomy|surg"),
    ("extracorporeal shockwave therapy", r"shock ?wave|eswt"),
    ("kinesio taping", r"taping|kinesio"),
    ("low-level laser", r"laser"),
    ("sauna / hyperthermia / cryotherapy", r"sauna|hyperthermi|cryo"),
    ("massage (named as such)", r"massage"),
    ("dry brushing", r"brushing"),
    ("rebounding / trampoline", r"rebound|trampolin"),
]


def main():
    with open(CORPUS) as fh:
        corpus = json.load(fh)
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = []
    for label, pattern in TERMS:
        rx = re.compile(pattern, re.I)
        hits = [r for r in corpus if rx.search(r.get("title") or "")]
        rows.append(
            {
                "therapy": label,
                "regex": pattern,
                "records_with_keyword_in_title": len(hits),
                "share_of_corpus_pct": round(100.0 * len(hits) / len(corpus), 2),
                "example_pmids": ";".join(h["pmid"] for h in sorted(hits, key=lambda h: h["pmid"])[:8]),
            }
        )
    out = os.path.join(OUT_DIR, "therapy_title_counts.csv")
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("corpus records: %d" % len(corpus))
    for r in rows:
        print("%-50s %4d  (%.2f%%)" % (r["therapy"], r["records_with_keyword_in_title"], r["share_of_corpus_pct"]))
    print("\nwrote %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
