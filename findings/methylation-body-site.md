# The lipedema DNA-methylation signature, tested against body site

**Santella 2026 reported thousands of DNA sites with different methylation in lipedema fat, and singled out a
change near the gene AKT1. Its lipedema samples came from limbs and its controls from abdomen and breast.
We asked how much of the signature is body site, using the authors' own deposited data and four public
reference datasets.**

> **In short**
> - Where normal gluteal and abdominal fat differ, the published lipedema signature almost always points the
>   same way: 258 of 273 sites. The HOXA5, TBX15 and PITX2 changes look like body-site differences.
> - **Body site is not shown to explain all of it.** 763 of the 1,036 sites we could check barely differ
>   between gluteal and abdominal fat. They could be lipedema, arm-versus-trunk or breast differences, or a
>   laboratory effect. This study cannot say which.
> - **At AKT1 the controls are the unusual group, not the lipedema samples.** All four
>   controls read higher than each of 49 other fat samples. Lipedema reads close to ordinary fat.
> - So "AKT1 is hypomethylated in lipedema" should not be used as evidence for a cause or a drug target.

Done 1 January 2027. The first tests were [written before the comparison data were
opened](../methods/methylation-body-site/PRESPECIFIED.md); later ones are marked post hoc there and here.
Code: [`methods/methylation-body-site/`](../methods/methylation-body-site/).
Tables: [`data-processed/methylation-body-site/`](../data-processed/methylation-body-site/).

**Source:** Santella B et al., *J Transl Med* 2026, doi:10.1186/s12967-026-07726-w, PMID 41580786; array
data E-MTAB-15365, 4 lipedema v 4 control. The paper gives 5,484 differing sites; its Table S1 lists 1,694, and those
are what we tested. Recomputing from the deposited values reproduces every one of them.

## 1. How much is body site?

The comparison is GSE47512: abdominal and gluteal fat from the same six women, labelled "normal state".

| Question | Result |
|---|---|
| Published sites also on that older array | 1,036 |
| Correlation with the normal gluteal-minus-abdominal difference | r = 0.55 |
| The same, each woman separately (post hoc) | above 0 in 6 of 6 (0.36 to 0.60) |
| Sites with a normal site difference of at least 0.05 | 273, of which **258 (95%) point the same way** |
| The same rule over all 368,544 shared sites | 17,530, of which 56% point the same way |
| After removing HOX, TBX, PITX and similar genes | r = 0.44; 92% of 182 |
| Sites with almost no normal difference (under 0.05) | **763 of 1,036** |

**Our pre-set test was missed.** It asked the real labels to beat every relabelling of the six women, and
7 of 64 did as well (p = 0.11). The test was badly designed, because swapping one woman leaves most of the
pattern in place. The woman-by-woman result replaced it after the fact, so treat it as supporting evidence.

Average differences for three position genes, over their published sites also on the older array:

| Gene | Lipedema minus control | Normal gluteal minus abdominal |
|---|---|---|
| HOXA5 (24 sites) | +0.23 | +0.24 |
| TBX15 (15) | −0.29 | −0.33 |
| PITX2 (12) | −0.31 | −0.23 |

This also confirms independently that the controls are not limb fat. The array records label all eight samples "leg",
which disagrees with the paper.

## 2. AKT1: the controls stand out

The paper reports three sites about 0.30 lower in lipedema. Two can be checked against other fat measured on
the previous version of the same array (post hoc):

| Fat samples | Number | cg11916669, median (range) | cg18071894, median (range) |
|---|---|---|---|
| **Santella controls** | 4 | **0.42 (0.33–0.46)** | **0.51 (0.42–0.55)** |
| Santella lipedema | 4 | 0.11 (0.07–0.15) | 0.20 (0.15–0.25) |
| Subcutaneous fat, obesity surgery (GSE162166) | 19 | 0.22 (0.13–0.28) | 0.27 (0.18–0.36) |
| Normal fat, site not stated (GSE252182) | 6 | 0.19 (0.17–0.22) | 0.18 (0.15–0.22) |
| Isolated subcutaneous fat cells, no obesity (GSE222595) | 24 | 0.13 (0.09–0.18) | 0.16 (0.11–0.22) |

At the second site, lipedema falls inside the range of ordinary whole fat. At the first it is at or just
below the bottom of it. Two neighbouring AKT1 sites that the paper does not report read broadly alike in every dataset, so
a general difference between array versions is not an obvious explanation.

**It is not the share of fat cells.** From the methylation data we estimate 62% fat cells in controls and 65%
in lipedema. That predicts essentially no change at AKT1. Purified fat, vessel and stromal cells all
read near 0.05 there (Loyfer atlas, GSE186458).

**We do not know why the controls are high.** Breast tissue, other cells in the samples, and a laboratory
effect are all possible. All eight samples were on one chip, with controls in positions 1 to 4 and lipedema
in 5 to 8, so chip position and diagnosis cannot be separated. We used the authors' normalised values and did
not reprocess the raw scans. The third AKT1 site is new to this array version and could not be checked.

This does not dispute the paper's RNA and protein measurements, which show more AKT1 in lipedema than in its
controls. Those have the same body-site problem, and AKT1 RNA was not higher in lipedema thigh fat in
[the cohort with matched sites](whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought).

## 3. Do the paper's methylation-and-expression genes hold up in matched tissue?

Not clearly. The paper's Table S3 lists 79 genes that change in both. We could check 76 in PRJNA940039, which has control
thigh fat:

| Tissue | Same direction as published | Expected by relabelling women | p |
|---|---|---|---|
| Thigh, 13 v 7 | 55 of 76 (72%) | 50% | 0.13 |
| Thigh, adjusted for cell mix | 44 of 76 (58%) | 50% | 0.35 |
| Spared abdomen, 10 v 6 | 60 of 76 (79%) | 50% | 0.10 |
| Spared abdomen, adjusted | 59 of 76 (78%) | 50% | 0.04 |

Agreement is no better in the affected thigh than in the spared abdomen. One p-value of 0.04 in four tests is not
evidence of a disease signal. A simpler test against random genes gave p = 0.0001 for thigh, which is
misleading because genes rise and fall together. That cohort also has [known quality
problems](whole-tissue-control.md#3-two-quality-problems-in-prjna940039).

## What would settle it

Methylation arrays on thigh fat from women with and without lipedema, matched for weight, with the groups
mixed across chips. No public dataset we found has this.
