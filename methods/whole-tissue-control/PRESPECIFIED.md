# Whole-tissue control analysis: tests fixed before the data were examined

Written 2026-12-31, committed before any expression value from PRJNA940039,
PRJEB94074 or PRJNA946154 was looked at. One library (SRR24035981) had already been
run through the pipeline as a speed test; only its mapping log was read. The
git history of this file is the evidence for the order of events, and changes
made after this commit are listed at the bottom under "Deviations".

## Why this analysis exists

The repository repeatedly says that whole-tissue, paired-depot transcriptomes
from women without lipedema do not exist publicly. **They do.** PRJNA940039
(Straub et al., *Metabolism* 2025, PMID 40097137) carries a `disease` attribute
on every sample record:

| | women | abdomen + thigh | thigh only | abdomen only |
|---|---|---|---|---|
| lipedema | 14 | 9 | 4 | 1 |
| control | 7 | 6 | 1 | 0 |

(36 libraries.) The depot is read from the library-name suffix, `A` or `T`; the
BioProject description names the two sites as abdomen and thigh. This will be
checked against HOX expression before anything else (T0).

**What the records do not give:** age, BMI, stage, menopausal status and batch.
Case-control comparisons at a single site are therefore confounded by unknown
amounts. The disease x depot interaction is within-woman and is protected from
anything that acts equally on both sites, which is why it is primary.

## Processing

- The first 10,000,000 read pairs of each library, so that depth is equal across libraries.
- kallisto against RefSeq GRCh38.p14 RNA, summed to NCBI Gene symbols.
- TMM-normalised log2 CPM; genes with CPM > 1 in at least 6 libraries of the contrast.
- limma moderated t; the interaction is tested on per-woman thigh-minus-abdomen differences.
- Composition: NNLS against the Emont subcutaneous reference, exactly as in
  `methods/depot-surfaceome/deconvolve_and_adjust.py`; covariates are adipocyte
  fraction and total myeloid fraction.

## Power (two-sided, 80%), using GSE274137 variances

Median SD of the paired depot difference 0.28 log2; median between-woman SD in thigh 0.24.

| Contrast | single test, p<0.05 | 12-gene panel, Bonferroni | roughly genome-wide (p<1e-4) |
|---|---|---|---|
| Interaction, 9 v 6 | 0.45 log2 | 0.65 | 0.98 |
| Thigh, 13 v 7 | 0.33 | 0.46 | 0.66 |
| Abdomen, 10 v 6 | 0.37 | 0.53 | 0.78 |

Between-woman SD from GSE274137 is probably optimistic for a more mixed cohort.

## Gate

**T0 — labels.** Each woman's thigh sample must have lower HOXA5 and higher HOXC10
than her abdominal sample. A pair that fails either is examined, and
all tests are repeated without it. Pairs are also checked for being from one
person using genes that are present or absent by germline genotype (GSTM1,
HLA-DRB4, HLA-DRB5, ERAP2).

## Primary tests

**T1 — Does lipedema change the leg-versus-abdomen difference at all?**
Statistic: number of genes with interaction p < 0.01. Null: all 5,005 ways of
relabelling 6 of the 15 paired women as controls.
*Negative if permutation p >= 0.05.*

**T2 — Does lipedema thigh fat differ from control thigh fat at all?** Same
statistic, 13 v 7, 5,000 random relabellings; the abdomen (10 v 6) is the
specificity control. *Negative if p >= 0.05. If thigh and abdomen are both
positive the result is a whole-body or cohort difference, not evidence of a
diseased depot.*

**T3 — Is the repository's retraction right when tissue type is matched?**
Correlate the GSE274137 depot effect with the PRJNA940039 depot effect in
controls and in lipedema, over genes significant in GSE274137, with 6 lipedema women resampled
to match the control n. *The retraction is confirmed if the control
correlation is within the resampled lipedema range; it is wrong if the control
value falls below the 2.5th percentile.*

**T4 — Twelve genes this repository has argued about**, interaction, Holm-corrected:
CYP19A1, GREB1, PRG4, HS3ST2, COL4A4, HPSE, HAS2, CACNA2D1, PIK3CG, VEGFC,
ANGPTL8, SCN7A. *Negative for a gene if Holm p >= 0.05; the confidence
interval is reported either way.*

**T5 — Is OXPHOS up or down?** Straub reports it up in lipedema, Santella
(PRJEB94074 / E-MTAB-15370; leg fat, 4 v 4) reports it down. Same nuclear-encoded
structural-subunit set (NDUF[ABCSV], SDH[A-D], UQCR, CYC1, COX4-8, ATP5), same
pipeline, both cohorts, per-sample mean z-score, before and after adjusting for
adipocyte fraction. *If either direction disappears after adjustment, that cohort's
claim is reported as a composition effect. With 4 v 4, PRJEB94074 can only
detect d > 2.4, so a null there means nothing.*

**T6 — Immune exclusion or infiltration?** Total myeloid fraction, thigh lipedema v
control and the interaction. *Negative if p >= 0.05.*

**T7 — Overgrowth hotspots.** Reads carrying PIK3CA H1047R/L, E542K, E545K; AKT1
E17K; GNAS R201C/H; KRAS G12D/V, in all reads of every PRJNA940039 library and in
the PRJNA946154 cultured stem cells (3 v 3). 25-mers centred on the base, base
quality >= 30, one count per read pair. Error background: the other
substitutions at the same bases. *Call: >= 4 mutant pairs, fraction >= 1%, and
binomial p < 0.05/(sites x libraries) against the background. The lowest
detectable fraction is reported per library; no call is evidence only
against clones above that fraction, and RNA cannot replace deep DNA sequencing.*

## What would count as a candidate gene

All of: interaction FDR < 0.10; nominal p < 0.05 after composition adjustment;
survives dropping any one woman (p < 0.05); and the thigh effect has the same
direction in PRJEB94074. Anything short of that is reported as not surviving.

## Secondary, no control arm

**W1 — Does leg fat respond differently to weight loss?** GSE274137, 8 women with
all four samples, time x depot, all 256 sign flips, same statistic as T1. It
cannot be specific to lipedema whatever it shows.

**R1 — Depth outliers never flagged in GSE274137.** LIP-12 abdominal (3.9M counts
before, 2.8M after), LIP-11 femoral before (8.3M) and LIP-16 femoral after (0.9M).
The published 530-gene and r = 0.915 figures are recomputed without those pairs.

## Not run, because the data cannot answer

| Data | Question | Why not |
|---|---|---|
| PRJNA946154, stem cells 3 v 3 | differential expression | detects only d > 3.1 for a single gene |
| GSE138579, miRNA 3 v 3 | differential miRNA | same |
| PRJEB57984, CD11b+ cells 5 v 5 | M1/M2, PI3K-gamma | d > 2.0 for a single gene; already analysed by its authors |
| GSE143448, 5 apple v 5 pear | body shape x depot | d > 2.0; already analysed by its authors |
| PXD058489 proteomics | matrix proteins, case v control | the deposit does not say which file is which woman |
| PRJNA940039 | effect of stage, age or BMI | not in the public record |

## Deviations

**Amendment 1, 2026-12-31, before any PRJEB94074 library was downloaded or
quantified.** Reading the methods of the PRJEB94074 paper (Santella 2026, PMID 41580786)
showed that it has **no site-matched control**. Table 1 gives the control tissue as
abdomen (4) and breast (5) and the lipedema tissue as arm (6) and upper leg (6),
while the public sample records call all eight sequenced samples "leg". The
authors name this as a limitation. Consequently:

- PRJEB94074 cannot replicate a thigh effect. The "same direction in PRJEB94074"
  condition is dropped from the candidate rule; the value is still reported.
- **S1 — Which sites were sequenced?** HOXC10, HOXC11 and HOTAIR mark the
  lower limb and trunk below it; they are near zero in breast and arm fat. A
  control sample with HOXC10 CPM < 1 is not leg fat, whatever its record says.
- **S2 — Is the published lipedema signature a body-site signature?** Correlate the
  PRJEB94074 lipedema-control difference with (a) the thigh-minus-abdomen difference in the
  control women of PRJNA940039 and (b) the thigh lipedema-control difference there.
  *A site artefact is supported if (a) is positive and exceeds (b).* All 35 distinct
  4 v 4 relabellings give the null for (a).
- **S3 — AKT1**, the paper's proposed target: thigh case-control and interaction in
  PRJNA940039. *Negative if p >= 0.05; confidence intervals reported.*
- T5 is reported for PRJEB94074 as planned, but its direction can no longer be read as
  an effect of lipedema.

**Deviations found while running it (1 January 2027).**

- **S1's cut-off was wrong.** HOXC10 is not near zero in abdominal fat (median 12 CPM in control women and 17 in lipedema), so "HOXC10 < 1"
  cannot separate abdomen from leg. The result reported uses the summed CPM of HOTAIR and HOXC11–13,
  calibrated on the known sites of PRJNA940039. That choice is post hoc.
- **S2's second gene set is uninformative.** Only 3 depot genes reach FDR < 0.05 in six control pairs.
  The all-gene comparison is the one reported. All 70 label assignments were used rather than
  the 35 distinct splits, because the test has a direction.
- **T7's error background is too low.** It uses the other substitutions at each base, which for these
  hotspots are mostly transversions, while most sequencing and RNA-damage errors are transitions. This can only produce false
  calls, not hide true ones.
- **T0 failed one pair**, UA0469. It was kept in the main tests, and T1, T2, T4, T5 and T6 were repeated without it. T3 was
  not: the control correlation does not involve this woman, who has lipedema.
- **PRJNA946154 was scanned for hotspots only**, not quantified, since no expression test was planned.
- **Everything in `followups.py`, `mouse_check.py`, `contamination.py` and `published_table_check.py` is post hoc.** Those scripts exist to weaken what passed.
