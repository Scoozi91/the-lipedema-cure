# Supplementary files

Unmodified, with their original filenames. Each inherits the licence of its parent
article; see [`../papers/README.md`](../papers/README.md) and the
[redistribution audit](../../PUBLICATION-AUDIT.md).

| File | What it is | Source article | Licence |
|---|---|---|---|
| `Morgan-2024/Suppl_TableS2.csv` | Candidate variants, GRCh38: 919 rows, 558 distinct variants, **469 named genes**, 9 families | [PMC11044871](https://pmc.ncbi.nlm.nih.gov/articles/PMC11044871/) | CC BY 4.0 |
| `Morgan-2024/Suppl_TableS1.pdf` | Participant lipedema status (the table is an image) | same | CC BY 4.0 |
| `Morgan-2024/Suppl_FigS1.pdf` | Bioinformatics workflow diagram | same | CC BY 4.0 |
| `Morgan-2024/Suppl_Data.docx` | Variant-calling methods | same | CC BY 4.0 |
| `Wolf-2022/DataSheet_1.docx` | Cohort details, primer sequences, supplementary figures | [PMC9809281](https://pmc.ncbi.nlm.nih.gov/articles/PMC9809281/) | CC BY |
| `Podda-2026-LIPLEG/mmc1.pdf` | 125-page LIPLEG appendix: extra results, adverse events, translated protocol, statistical analysis plan | [doi](https://doi.org/10.1016/S0140-6736(26)00910-4) | ⚠️ **inferred** CC BY 4.0 |

**On `mmc1.pdf`:** it carries no licence statement of its own — only "This appendix
formed part of the original submission and has been peer reviewed. We post it as
supplied by the authors." Supplementary material for a CC BY article is normally
covered by the article's licence, but this file does not say so, so its inclusion
rests on an inference rather than a statement. If you need certainty, use the
publisher's copy instead.

## Notes for use

- **Morgan Table S2 repeats variants.** The same variant appears once per family
  and inheritance model, so remove duplicates before counting. In 23 rows the gene
  symbol is `NA`. These are **candidates, not confirmed causes**: the paper found
  no gene shared by all nine families. Our cross-check against depot-differential
  expression found **no enrichment** (OR 1.49, p = 0.181) —
  [findings](../../findings/control-tests-and-retractions.md).
- **Wolf IPI-549 conditions:** the main text gives 100 nM at 37 °C and 5% CO₂; the
  data sheet (Supplementary Figure 4) gives 72 h for the medium used in the control
  experiment.
- **LIPLEG and fibromyalgia:** a text search of the article and the 125-page
  appendix finds **no mention of fibromyalgia**, including in the exclusion
  criteria. Pain was recorded with the German Pain Questionnaire. The analysis plan
  lists concomitant diseases by organ system, so the participant-level data might
  still show it. The article says de-identified data can be requested from the
  corresponding author one year after trial completion.
- **LIPLEG was stratified and powered within stage** (~135 patients per stage, 90%
  power), which is what made the
  [stage-stratified re-analysis](../../findings/lipleg-by-stage.md) possible.
