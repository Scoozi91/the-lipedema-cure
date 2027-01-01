# Download list

Work straight down this list. Items **1–6** are free and take one click each — do those first.
Items **7–11** are paywalled and need a library login, interlibrary loan, or ~$30–50 each.

Save everything anywhere I can read it (the project folder is fine). Original filenames are best —
don't rename them.

---

## Status, checked 2026-12-30

| Item | Status |
|---|---|
| 1, 2 | **Done.** In [literature/supplementary](../literature/supplementary/README.md) |
| 3, 4, 5 | **Done 1 January 2027**, from PubMed Central's public archive. What they held: [chapter 15](../knowledge-base/15-what-i-need-from-you.md#1a-supplementary-files-from-otherwise-free-papers--this-is-the-real-ask) |
| 6 | **Done.** In [GSE143448 notes](GSE143448-notes.md) |
| 7 | **Done.** Main text and the full appendix, including the statistical analysis plan |
| 8-13 | Not received |

---

## Free — PubMed Central supplementary files (one click each)

PMC serves me the article text but blocks automated download of supplementary files. These need a
browser. **Open the link, scroll to the supplementary materials section, download the named file.**

**1. `Suppl_TableS2.csv` — the 469-gene list from the largest lipedema family study**
→ https://pmc.ncbi.nlm.nih.gov/articles/PMC11044871/
*The biggest single win on this page.* Morgan et al. sequenced 31 people across 9 families and found
no causative gene, leaving 469 candidates. I want to intersect that list against our own expression
data — a cross-check nobody has run. Grab `Suppl_TableS1.pdf` and `Suppl_Data.docx` too while you're
there.

**2. `DataSheet_1.docx` — the eganelisib assay conditions**
→ https://pmc.ncbi.nlm.nih.gov/articles/PMC9809281/
Wolf et al. 2022. The exact concentrations, exposure times and readouts for the one compound that has
ever reversed a lipedema cellular phenotype. Needed to specify a replication.

**3. `biomedicines-10-01163-s001.zip` — the endothelial barrier assay protocol**
→ https://pmc.ncbi.nlm.nih.gov/articles/PMC9138324/
Strohmeier et al. 2022. This is the assay I want to build as the drug-screening platform — the only
system where a lipedema phenotype is *reproduced* rather than observed.

**4. `12967_2026_7726_MOESM3_ESM.xlsx`, `MOESM4`, `MOESM5` — the methylation data**
→ https://pmc.ncbi.nlm.nih.gov/articles/PMC12911300/
Santella et al. 2026. Over 5,000 differentially methylated CpGs plus the AKT1 promoter data. Direct
input to the somatic-lesion route.

**5. `Table_1.docx` — per-patient stage and depot annotation**
→ https://pmc.ncbi.nlm.nih.gov/articles/PMC10417720/
Kruppa et al. 2023, the best-designed human tissue study in the field.

**6. `GSE143448_ExonTPMUniqueGene_Id.xlsx` — control paired-depot expression** *(new, and important)*
→ https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143448
Isolated adipocytes from abdominal and gluteofemoral fat in premenopausal women **without lipedema**.
Today a related control dataset **refuted the headline finding of my own analysis** — see
[the retraction](../findings/depot-paired-expression.md#-result-retracted--confirmed-against-a-proper-control-cohort).
This one is whole adipocytes rather than cultured stem cells, so it is a closer comparison and would
sharpen the test. The `.xlsx` files may download fine from the GEO page in a browser even though the
FTP path blocks me.

---

## Paywalled — need library access

**7. LIPLEG — the only randomised trial in lipedema** *(highest priority of the paid items)*
→ https://doi.org/10.1016/S0140-6736(26)00910-4
*Lancet* 2026. **I need the supplementary appendix and the statistical analysis plan**, not the main
text — per-stage subgroups, adverse events by volume aspirated, and whether baseline pain phenotype
or fibromyalgia was recorded. That last point decides whether the trial's pain endpoint can be
reinterpreted.

**8. Straub et al. — the multi-omics sample annotation**
→ https://doi.org/10.1016/j.metabol.2025.156191
*Metabolism* 2025. I can already reach this study's raw data (PRIDE PXD058489, SRA PRJNA940039) but
**cannot use it properly without knowing which sample is which disease stage.** That mapping is what
blocks the analysis that would resolve several of the field's contradictions at once.

**9. Bauer et al. 2019 — ASC protocol**
→ https://doi.org/10.1097/PRS.0000000000005918

**10. Ernst et al. 2023 — ASC protocol**
→ https://doi.org/10.1097/PRS.0000000000010392
*Get 9 and 10 together.* These two studies reached opposite conclusions about lipedema stem cells.
The disagreement is probably in the protocols, and only a side-by-side methods comparison will show
it.

**11. German S2k guideline — the deepest clinical guideline that exists**
→ https://doi.org/10.1111/ddg.15513
All 60 recommendations, long form. German is fine.

---

## Also worth an email (I'll draft these when you want them)

**12. The clinical metadata for GSE274137** — corresponding author of
https://doi.org/10.2337/db24-0890
I have those 9 patients' transcriptomes with **no stage, age or menopausal status** to stratify them
by. PMC holds only the abstract. This is the single biggest constraint on a live analysis, and
authors almost always share it.

**13. GWAS summary statistics** — corresponding author of
https://doi.org/10.1038/s41431-022-01231-6
The 18 loci with effect sizes from the UK Biobank lipedema GWAS.

---

## What you should NOT buy

I already have the full text of these — don't spend anything on them:
Kruppa 2023, Wolf 2022, Strohmeier 2022, Dinnendahl 2024 (QST), Steiner 2026 (Lochkerne),
Santella 2026, Morgan 2024, Kempa 2023 (pyruvate), Al-Ghadban 2024, the 2026 Delphi consensus,
Sierawska 2026, Lüchinger 2026, Priglinger 2020.

No software, no compute and no textbooks are needed — see
[16 — Models](../knowledge-base/16-models-to-build-or-adopt.md).
