# The whole-tissue control cohort exists. Here is what it says

**The question.** This repository said repeatedly that no public dataset holds
whole-tissue, paired-depot transcriptomes from women without lipedema, and that
this gap was why our depot analyses could be refuted but not resolved. **That was
wrong.** [PRJNA940039](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA940039) (Straub et al.,
*Metabolism* 2025, PMID 40097137) labels every sample `lipedema` or `control`. We had
listed it as "36 SRA runs, not used" without opening its sample records.

**Verdict in one line: no lipedema-specific gene survives, the retraction of our
depot signature is confirmed in matched tissue, and two public datasets the
field relies on have problems that anyone reusing them needs to know about.**

The tests, their power and what would count as a negative were
[committed before the data were examined](../methods/whole-tissue-control/PRESPECIFIED.md).
Everything marked *post hoc* was chosen after seeing results: it can weaken a
result but cannot establish one.

| Test | Result | Verdict |
|---|---|---|
| **T1** Does lipedema change the thigh-abdomen difference at all? 9 v 6 women, 19,487 genes | 288 genes at p < 0.01 against 166 expected by relabelling, **p = 0.12**; 0 genes at FDR < 0.05 | **Negative** |
| **T2** Does lipedema thigh fat differ from control thigh fat? | Yes (p = 0.005), **and so does the spared abdomen** (p = 0.005) | **Not depot disease.** Blood content explains much of it, below |
| **T3** Was our retraction right once tissue type is matched? | Control women reproduce the GSE274137 depot effect at **r = 0.73**; lipedema women, resampled to the same n, at 0.65 (0.59–0.71) | **Retraction confirmed** |
| **T4** Twelve genes this repository has argued about | None; smallest unadjusted p = 0.17, every Holm p = 1 | **Negative** |
| **T5** OXPHOS up or down? | Up in both cohorts before adjustment; not robust | **Both studies' gene data say up**; whether that is lipedema is unresolved (§4) |
| **T6** Myeloid content | Thigh lower in lipedema (p = 0.0013), interaction p = 0.036 | **Passed its threshold, then failed to replicate** (§2) |
| **T7** Overgrowth hotspot mutations | None called in 36 tissue or 6 stem-cell libraries | **Nothing found; small clones not excluded** (§5) |
| **W1** Does leg fat respond differently to weight loss? 8 women, GSE274137 | 113 genes against 125.5 expected, p = 0.60 | **Negative** |
| **R1** Depth outliers in GSE274137 that we never flagged | r against controls 0.915, 0.919 without LIP-12, 0.945 without LIP-11 and LIP-12 | **The earlier conclusion holds** |

Code: [`methods/whole-tissue-control/`](../methods/whole-tissue-control/).
Tables: [`data-processed/whole-tissue-control/`](../data-processed/whole-tissue-control/).

---

## 1. No gene is lipedema-specific, within what this can detect

With 9 v 6 paired women the interaction test sees a single pre-chosen gene only
if the effect is about 0.45 log2 or more, and a genome-wide hit only near 1.0. **Small
effects are not excluded.** What is excluded is a large, consistent one.

The panel, as thigh-minus-abdomen differences in log2:

| Gene | Lipedema | Control | Difference (95% CI) |
|---|---|---|---|
| CYP19A1 (aromatase) | +0.56 | **+0.93** | −0.37 (−1.04 to +0.31) |
| GREB1 | +1.28 | **+1.25** | +0.03 (−0.68 to +0.75) |
| CACNA2D1 | +1.45 | **+1.08** | +0.37 (−0.24 to +0.97) |
| PIK3CG | +0.45 | **+0.47** | −0.02 (−0.44 to +0.40) |
| VEGFC | −0.35 | **−0.49** | +0.14 (−0.28 to +0.57) |
| HPSE | +0.26 | +0.30 | −0.03 (−0.58 to +0.52) |
| HAS2 | +0.06 | −0.31 | +0.37 (−0.39 to +1.14) |
| HS3ST2 | −0.40 | −0.02 | −0.39 (−1.23 to +0.46) |
| PRG4 | +0.26 | −0.55 | +0.81 (−0.39 to +2.01) |

Aromatase is again higher in leg fat in women **without** lipedema, now in the same
kind of tissue. The glycosaminoglycan enzymes HPSE, HAS2 and HS3ST2, the last part of the
[depot analysis](depot-paired-expression.md#4-a-fibrotic-and-glycosaminoglycan-remodelling-program)
that had not been explained by controls, show no lipedema-specific gradient here, and
HS3ST2 does not rise in thigh fat in this lipedema cohort at all.

Adjusting for estimated cell composition brings 26 genes to FDR < 0.05 in the interaction test. They do
not count: the plan required a signal **before** adjustment, and there is none (0 genes at FDR < 0.10).
With 15 women and two added covariates, adjusted hits without an unadjusted effect are weak evidence.

One pair, UA0469, failed the label check by a hair (HOXC10 −0.04). The case-control and interaction
tests (T1, T2, T4, T5, T6) were repeated without it and no verdict changed. Doing so did bring 21 genes to FDR < 0.10, **and
those genes are what exposed the contamination in §3.**

Of the 19,487 genes tested on this page, 834 were barely found in the control women (above 1 count per million in fewer
than 3 of their 12 samples). The [control-contrast package](../tools/control-contrast/) withholds those, and the answer is the same: 253 genes at p < 0.01 against 156 expected,
p = 0.16, and none at FDR < 0.05
([report](../data-processed/control-contrast/PRJNA940039_v_PRJNA940039/report.md)).

### Eight more control women, added later

*Post hoc, 1 January 2027.* A second whole-tissue control set turned up after this page was written:
[GSE306796](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306796), abdominal and anterior thigh fat from eight women
described as healthy. Set against the nine women with lipedema in GSE274137, it says the same thing. Over the 1,298 genes that
differ between leg and abdomen in lipedema, the controls follow at r = 0.83, and 92% go the same way. Aromatase is +1.17 in
lipedema and **+1.03** in these controls. GREB1 is +0.80 and **+1.55**.

Two genes stand out and neither is established. HS3ST2 (+1.12 against +0.06, p = 0.0009) and COL4A4 (+1.09 against +0.20,
p = 0.0001) miss significance once all 14,021 genes are allowed for. In the PRJNA940039 lipedema women, HS3ST2 goes the
other way (−0.40) and COL4A4 does not differ clearly from either control group. Four other genes do pass that
correction, but the two groups come from different laboratories, so none of them can be put down to lipedema.

This control set has limits. The leg samples come from a different part of the leg (femoral in one study, anterior thigh in the
other). The public record does not say whether the women were examined for lipedema, and no paper is linked to it yet.
[Full comparison](../data-processed/control-contrast/GSE274137_v_GSE306796/report.md) ·
[how it is computed](../tools/control-contrast/).

## 2. The one result that passed, and why we do not believe it

Myeloid cell content rises from abdomen to thigh in control women and did not rise
in these lipedema women (interaction p = 0.036). It would fit Straub's report of reduced
inflammation. We tried to break it *post hoc* and it broke:

- **It does not replicate.** In the other lipedema cohort, GSE274137, myeloid content
  rises from abdomen to thigh by **+0.59** log2 (p = 0.008). The controls here rise by +0.63.
  The lipedema women here rise by +0.05.
- **It leans on single women.** Leaving one out takes p as high as 0.092. A macrophage-only gene score
  holds up better (p = 0.010, worst case 0.027), so the failed replication is the
  stronger objection.
- It was one of three readings of the same variable, and p = 0.036 does not survive
  correcting for three.

## 3. Two quality problems in PRJNA940039

Both are *post hoc* findings about the public files. There may be an ordinary explanation in how the samples were
collected or processed. We do not know whether the
authors detected or corrected for either, and we have not been able to read the full paper.

**Control samples contain far more blood.** Haemoglobin transcripts are about 9-fold
higher in control thigh fat (p = 0.007) and 18-fold higher in control abdominal fat (p = 0.002).
After adjusting for it, the 448 thigh and 64 abdominal genes at FDR < 0.05 both fall to
**zero**. Blood brings white cells with it, so "less inflammation in lipedema" and "less blood in the
lipedema samples" cannot be separated in these data. Because blood content tracks group so
closely, the adjustment could also remove a real difference.

**Thigh libraries contain mouse liver RNA.** Genes such as APOA1, FGG and ALDOB appeared
raised in lipedema thigh fat, without albumin, which no human liver signal would
lack. Reads carrying sequences found only in mouse, including the major urinary
proteins, which have no close human counterpart, settle it:

| Libraries | Read pairs carrying a mouse-only liver sequence, per 500,000: median (range) |
|---|---|
| Control abdomen (6) | 40 (3–195) |
| Control thigh (7) | 135 (30–1,849) |
| Lipedema abdomen (10) | 5.5 (0–151) |
| **Lipedema thigh (13)** | **2,270 (84–10,847)** |
| PRJEB94074, all eight | 0 (0–1) |

That counts eight mouse genes only, so the total mouse share is larger. It is
concentrated in exactly the group and site where a disease effect would be looked for, and it
makes conserved genes look raised. **Any re-analysis of PRJNA940039 should
filter mouse reads first.** Ours did not, because the plan was fixed before we
knew. The T1 result is unchanged when mouse and blood levels are added as covariates: still no gene at FDR < 0.05.

## 4. The OXPHOS contradiction is not what we thought

We described Straub (up) against Santella (profoundly down, PMID 41580786) as a real
contradiction, probably explained by disease stage. Both halves need correcting.

**In short: the conflict may be between one paper's abstract and its own results table, not between
two studies.** At the level of gene expression, both studies' data show OXPHOS up. We cannot be sure which of the
two, the abstract or the table, states what the Santella authors intended. Until they say, "OXPHOS is down in
lipedema" should not be cited as an established result, and neither should our reading of it.

**Santella has no site-matched control.** The paper's Table 1 gives control tissue
from abdomen (4) and breast (5), and lipedema tissue from arm (6) and upper leg (6). The
authors name this as a limitation. We had missed it. The public sample records
(PRJEB94074) call all eight sequenced samples "leg". Lower-limb HOX genes (HOTAIR, HOXC11–13) are at
or near zero in **three of four controls and two of four lipedema samples**, so most of
them are probably not leg fat. The study's expression and methylation
differences, including the AKT1 finding, compare different parts of the body as well as
different diagnoses.

**The paper's own results table shows OXPHOS up.** Its abstract and discussion describe
"downregulation" of OXPHOS, the TCA cycle and β-oxidation, and our chapters repeated that. But its
Table S2, the list of genes that differ between the groups, gives a positive lipedema-versus-control
fold change for **all 49** OXPHOS genes it lists, all 7 TCA genes and all 4 β-oxidation genes in our sets.
Its Figure 3B likewise plots those pathways with positive scores. The sign is not in doubt, because the
same table gives AKT1 as +0.76, which the text describes as increased.

Our re-quantification of the public reads agrees with that table: r = 0.93 over 849 genes, with 847 in the
same direction. OXPHOS is higher in lipedema for all 78 genes we measured (mean +0.98 log2), with the TCA cycle
(+0.90) and β-oxidation (+0.72) the same way. The strength depends on normalisation (75 of 79 genes up but
p = 0.11 by plain library size). We may be misreading how the abstract uses "downregulation", and only the
authors can say. *(Found 1 January 2027, after the first version of this page, which said we could not explain
the difference. Check: [`published_table_check.py`](../methods/whole-tissue-control/published_table_check.py).)*

**In PRJNA940039 OXPHOS is also up**, in the thigh (p = 0.044) and more clearly in the
*spared* abdomen (p = 0.003), with no thigh-specific component (p = 0.87; of the four covariate sets we tried afterwards, only
blood plus mouse gave p < 0.05, at 0.037). The thigh
effect disappears once adipocyte content is taken into account (p = 0.54); the abdominal
one weakens but stays (p = 0.032), then goes when blood is adjusted for (p = 0.13).

So no cohort we can re-analyse shows OXPHOS genes going down in lipedema, and neither upward signal can be
separated from tissue composition or sampling site. The stage-trajectory explanation has
lost its evidence. Respirometry is still what would settle it.

**AKT1** is not raised in PRJNA940039: thigh −0.02 log2 (p = 0.89), interaction −0.05
(p = 0.72). A direct test of whether the published signature is simply a body-site signature (S2) was
inconclusive: r = 0.12, permutation p = 0.24. *(Added later on 1 January 2027: the same question asked of
the study's DNA methylation gave [a clearer answer](methylation-body-site.md).)*

## 5. Overgrowth mutations: nothing found, and limited power to find it

If lipedema were a mosaic overgrowth disorder like those caused by PIK3CA or AKT1, some fat cells would carry
the mutation. We searched every read of 36 tissue libraries (PRJNA940039) and 6
cultured stem-cell libraries (PRJNA946154, 3 lipedema v 3 control) for nine common hotspot changes. **None was called.**

The useful number is how small a clone we could have seen. A mutation usually affects one of two gene copies, so
the share of mutant cells would be roughly **twice** the share of mutant reads shown here:

| Hotspot | Tissue: median reads covering it | Smallest detectable share of reads | Stem cells: reads | Smallest share |
|---|---|---|---|---|
| GNAS R201C/H | about 2,400 | 1% | about 2,400 | 1% |
| AKT1 E17K | 200 | 2.8% | 394 | 1.4% |
| PIK3CA H1047R/L | 60 | 9% | 119 | 4.6% |
| PIK3CA E542K, E545K | 13 | **38%** | 103–109 | 5% |
| KRAS G12D/V | 8 | **53%** | 54 | 10% |

No read carried a PIK3CA or KRAS hotspot change. One AKT1 read did in tissue and one in stem cells, which is what
sequencing error looks like. GNAS changes appeared in up to 0.24% of reads, in lipedema and control women
alike, and we read those as error too.

**What this rules out:** AKT1 E17K or GNAS R201 in a sizeable share of fat tissue in these women, and any
of the nine in a large share of these cultured stem cells. **What it does not:** PIK3CA or KRAS mutations in tissue, which these reads
barely cover; clones of a few percent, which mosaic disorders can have; or any other gene or position. Deep DNA
sequencing of paired tissue and blood is still the decisive test.

## 6. What we did not run

| Data | Why not |
|---|---|
| PRJNA946154, stem cells, 3 v 3 (expression) | Could detect only differences above 3.1 standard deviations |
| GSE138579, microRNA, 3 v 3 | Same |
| PRJEB57984, CD11b⁺ immune cells, 5 v 5 | Above 2.0 standard deviations; already analysed by its authors (Wolf 2022) |
| GSE143448 by apple or pear body shape, 5 v 5 | Same; already analysed by its authors (Divoux 2020) |
| PXD058489 proteomics | The public record does not say which file is which woman |
| Stage, age, BMI in PRJNA940039 | Not in the public record |

## 7. Where this leaves us

- The depot-expression question is now answered as far as public data allow: **large lipedema-specific
  effects are not there.** A decisive test needs more women, site-matched controls,
  and samples collected the same way in both groups.
- Three things only the authors can supply would help most: how control and lipedema samples were
  collected, the sample-to-stage key for PRJNA940039 and PXD058489, and the true body site of
  each PRJEB94074 sample.

### Limits

**Corrected on 1 January 2027.** The first version of this page counted more than 600 extra copies of genes on alternate versions
of the reference genome, such as HLA-A, as if they were separate genes. Every number here has been recomputed with each
gene counted once. Most changes are in the last digit, and **no verdict changed**
([C‑21](../SYNTHESIS.md#111-changes-in-this-revision)).

Cell fractions are estimated, not measured. Quantification used the first 10 million read pairs
of each library (r = 0.997 against the full 19.9 million in the one library compared). Age, BMI and
menopausal status are unknown. The first control subject number is 512, while lipedema numbers start
at 16, so recruitment period and diagnosis are also partly confounded.
