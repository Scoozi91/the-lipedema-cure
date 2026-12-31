# 00 — Method and Corpus

## Search strategy

**PubMed** (queried 2026-12-30 via NCBI E-utilities):

```
lipedema[Title/Abstract]   -> 675 records
lipoedema[Title/Abstract]  -> 182 records
union (deduplicated)       -> 815 PMIDs, 810 with retrievable records
```

Full metadata (title, authors, journal, year, DOI, abstract, publication types) was fetched for all
810 and is stored at [`literature/pubmed-corpus.json`](../literature/pubmed-corpus.json).

Publication-year distribution shows how recent this field is:

| Year | Records |
|---|---|
| 2026 | 212 |
| 2025 | 92 |
| 2024 | 73 |
| 2023 | 77 |
| 2022 | 48 |
| 2021 | 37 |
| 2020 | 46 |
| ≤2019 | ~225 |

**Just under half of all indexed lipedema literature was published in the last three years** —
377 of 810 records (46%) in 2024–2026, and 454 (56%) in 2023–2026. (One 2027-dated record is
indexed ahead of print and is not in the table above.)
This matters: anything learned about lipedema from training data or older reviews is likely to be
out of date, and the 2026 cohort includes both the first Level-1 therapeutic trial and the first
international diagnostic consensus.

**ClinicalTrials.gov** (API v2, `query.cond=lipedema`): 93 studies, stored at
[`literature/clinicaltrials-lipedema.csv`](../literature/clinicaltrials-lipedema.csv).

## Triage

Records were bucketed by title keyword into genetics/omics (102), mechanism/hormone (102),
diagnosis/epidemiology (98), and treatment (≈180 after deduplication), and the abstracts of every
paper in those buckets were read. Primary studies, systematic reviews and consensus documents were
prioritised over narrative reviews; where a narrative review was the only source for a claim, this
is flagged.

Full text was additionally read for:

- Kruppa et al. 2026 Delphi consensus (*Nat Commun*) — all 59 statements with agreement percentages
- Cifarelli 2025 (*Obesity Reviews*) — field-wide review with research priorities
- Rabiee 2025 (*Front Cell Dev Biol*) — controversies review
- Sierawska & Dudzińska 2026 (*Curr Issues Mol Biol*) — biomarker/adipokine review

## Known limitations of this corpus

1. **Title/abstract search only.** Papers that study lipedema tissue without naming the condition in
   the title or abstract are missed. Conversely, ~5% of hits are false positives where "lipedema"
   appears incidentally (e.g. epidural lipedema after spinal fusion, "lipedema degeneration" in
   liver pathology).
2. **English-language PubMed.** German-language phlebology literature is partially indexed; the
   German S1/S2k guideline tradition is the deepest clinical literature on this disease and some of
   it is not in PubMed at all.
3. **Grey literature excluded.** Patient-organisation registries (Lipedema Foundation, Lipoedema UK,
   LE&RN) hold substantial unpublished phenotype data — see
   [gaps](11-open-questions-and-gaps.md#114-methodological-and-structural-gaps).
4. **No hand-search of reference lists** beyond the four full-text reviews.
5. **Publication bias is severe in this field.** Liposuction outcome studies are overwhelmingly
   single-centre, retrospective, surgeon-reported, and conducted at clinics that sell the
   procedure. Negative conservative-therapy results are under-reported.

## Evidence grading convention

See [README](../README.md#how-to-read-the-evidence-markers). The tags are applied by study design,
not by effect size or plausibility. A mechanistically compelling hypothesis with only in-vitro
support is **[L5]**, and this is deliberate: the main failure mode in the lipedema literature is
narrative reviews citing each other until a hypothesis reads like an established fact. Several
widely repeated "facts" about lipedema — the 11% prevalence figure, M2 macrophage dominance, tissue
hypoxia — are tagged below at the level their primary evidence actually supports.
