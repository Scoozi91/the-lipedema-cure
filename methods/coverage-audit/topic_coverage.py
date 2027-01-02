#!/usr/bin/env python3
"""Which topics in the corpus does this repository's prose never cite?

For each topic keyword, this counts two things:

1. **Corpus records** -- how many of the 810 PubMed records in
   `literature/pubmed-corpus.json` carry the keyword **in the title**.
2. **Cited records** -- how many of *those same records* have their PMID written
   anywhere in the repository's prose (`knowledge-base/`, `findings/`,
   `proposed-experiments/`, `SYNTHESIS.md`), excluding the generated
   bibliography, which lists the whole corpus and would make every topic look
   covered.

The ratio is a coverage estimate, and a deliberately crude one. Its limits:

- Titles only. The stored corpus holds metadata, not abstracts, so a paper that
  addresses a topic without naming it in the title is not counted. Every corpus
  count here is a **lower bound**.
- Citation by PMID only. A paper discussed without its PMID -- or cited by DOI
  alone -- counts as uncited. Spot-checking says this is rare in this
  repository, which cites PMIDs almost everywhere, but it is not zero.
- A topic can be well covered with few of its papers cited, if the cited ones
  are the informative ones. The output is a place to look, not a verdict.

What would falsify a "gap" reading of any row: finding the topic discussed, with
sources, in the prose. Each gap this script pointed at was checked by hand
before anything was written about it; see
`knowledge-base/18`, `19` and `20`.

Outputs: data-processed/coverage-audit/topic_coverage.csv

`topic_coverage_before-chapters-18-20.csv` in the same directory is the run that
identified the gaps, taken before chapters 18, 19 and 20 existed. The numbers
quoted in those chapters are that snapshot's; re-running this script now counts
their own citations too.

Usage:  python3 -I methods/coverage-audit/topic_coverage.py
"""
import csv
import glob
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CORPUS = os.path.join(REPO, "literature", "pubmed-corpus.json")
OUT_DIR = os.environ.get(
    "OUT_DIR", os.path.join(REPO, "data-processed", "coverage-audit")
)

PROSE_GLOBS = [
    "knowledge-base/*.md",
    "findings/*.md",
    "proposed-experiments/*.md",
    "SYNTHESIS.md",
]
# The bibliography is generated from the whole corpus; including it would score
# every topic as fully cited.
PROSE_EXCLUDE = {os.path.join("knowledge-base", "bibliography.md")}

# Keyword -> regular expression matched case-insensitively against the title.
TOPICS = [
    ("muscle, strength, sarcopenia", r"muscle|muscular|strength|sarcopeni|dynapeni"),
    ("gait, balance, posture, biomechanics", r"gait|balance|postur|biomechanic|kinemat|plantar"),
    ("joints, knee, arthritis, arthroplasty", r"\bknee|joint|arthriti|arthroplast|chondromalac|orthop"),
    ("physical function and capacity", r"physical function|physical capacit|physical activit|functional scale|walk"),
    ("qualitative and lived experience", r"qualitative|experienc|interview|phenomenolog|focus group|lives"),
    ("stigma, shame, weight bias", r"stigma|shame|bias|prejudic|discriminat"),
    ("depression, anxiety, mental health", r"depress|anxiet|mental health|psycholog|psychiatr|eating disorder"),
    ("quality of life instruments", r"quality of life|\bqol\b|health-related|questionnaire|patient-reported|patient reported"),
    ("healthcare access, awareness, delay", r"awareness|misdiagnos|diagnostic delay|access|referral|health care|healthcare|self-management|self management"),
    ("Dercum / adiposis dolorosa", r"dercum|dolorosa|adiposis"),
    ("multiple symmetric lipomatosis / Madelung", r"symmetric(al)? lipomatosis|madelung|launois"),
    ("other lipomatoses and lipodystrophy", r"lipomatos|lipodystroph|lipoma\b|lipomas\b"),
    ("hypermobility and connective tissue", r"hypermobil|ehlers|laxity|beighton|connective tissue"),
    ("pain mechanism and sensory testing", r"nocicept|neuropath|sensory|hyperalges|allodyn|sensitiz|sensitis|pain mechanism|painDETECT"),
    ("cost, economics, reimbursement", r"\bcost|econom|reimburs|insuranc|burden of"),
    ("children and adolescents", r"child|adolescen|p(a)?ediatric|juvenil|young"),
    ("men and boys", r"\bmale|\bmen\b|\bboys\b"),
    ("pregnancy, postpartum, lactation", r"pregnan|postpartum|post-partum|lactation|gestation"),
    ("imaging: ultrasound", r"ultraso|sonograph|elastograph"),
    ("imaging: lymphoscintigraphy / lymphography", r"lymphoscintigraph|lymphograph|indocyanine|near-infrared"),
    ("imaging: MRI, including sodium MRI", r"\bmri\b|magnetic resonance|sodium imag"),
    ("body composition: DXA, bioimpedance", r"\bdxa\b|dexa|bioimped|bioelectric|body composition"),
    ("genetics and heritability", r"genetic|genom|heritab|pedigree|variant|mutation|gwas|famil"),
    ("hormones and endocrine", r"hormon|estrogen|oestrogen|androgen|thyroid|puberty|menopaus"),
    ("adipose stem and progenitor cells", r"stem cell|progenitor|preadipocyt|stromal vascular|\bascs?\b"),
    ("whole-body vibration", r"vibrat|vibroth"),
    ("liposuction and surgery", r"liposuction|lipectom|surg|operat"),
    ("conservative therapy and compression", r"compress|decongest|lymphatic drainage|physiotherap|rehabilit"),
]


def load_prose():
    texts = {}
    for pattern in PROSE_GLOBS:
        for path in sorted(glob.glob(os.path.join(REPO, pattern))):
            rel = os.path.relpath(path, REPO)
            if rel in PROSE_EXCLUDE:
                continue
            with open(path) as fh:
                texts[rel] = fh.read()
    return texts


def main():
    with open(CORPUS) as fh:
        corpus = json.load(fh)
    prose = load_prose()
    blob = "\n".join(prose.values())
    cited = set(re.findall(r"\b(\d{7,8})\b", blob))

    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "topic_coverage.csv")
    rows = []
    for name, pattern in TOPICS:
        rx = re.compile(pattern, re.I)
        hits = [r for r in corpus if rx.search(r["title"])]
        n = len(hits)
        k = sum(1 for r in hits if r["pmid"] in cited)
        rows.append(
            {
                "topic": name,
                "corpus_records": n,
                "cited_in_prose": k,
                "fraction_cited": round(k / n, 3) if n else "",
                "regex": pattern,
            }
        )

    rows.sort(key=lambda r: (r["fraction_cited"] if r["corpus_records"] else 1))
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=["topic", "corpus_records", "cited_in_prose", "fraction_cited", "regex"],
        )
        w.writeheader()
        w.writerows(rows)

    print(f"corpus records: {len(corpus)}")
    print(f"distinct PMIDs cited in prose (any topic): {len(cited & {r['pmid'] for r in corpus})}")
    print(f"prose files scanned: {len(prose)}")
    print()
    print(f"{'topic':44s} {'corpus':>6s} {'cited':>6s} {'frac':>6s}")
    for r in rows:
        print(
            f"{r['topic']:44s} {r['corpus_records']:6d} {r['cited_in_prose']:6d} "
            f"{r['fraction_cited']:>6}"
        )
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
