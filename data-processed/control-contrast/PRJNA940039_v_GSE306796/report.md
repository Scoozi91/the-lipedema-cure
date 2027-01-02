# PRJNA940039 lipedema v GSE306796 control

- **Lipedema arm:** PRJNA940039, 9 women, whole adipose tissue, thigh v abdomen
- **Control arm:** GSE306796, 8 women, whole adipose tissue, anterior thigh v abdomen; lipedema status is not recorded in the public record
- **Design:** two studies
- **Genes:** 14,244 tested in both arms, 3,097 that could not be checked, named with no value given
- **Checks:** INCOMPLETE: 9 checks fine, 5 found a problem, 6 could not be done

## Is the question answered?

| Answer | Genes | Meaning |
|---|---|---|
| **supported** | 0 | Checked, and the data support a difference between women with and without lipedema. It still needs repeating. |
| **not supported** | 10,777 | Checked, and the data do not support one. Small differences are not excluded. |
| **undecided** | 3,467 | Checked, but these data cannot settle it. |
| **not checked** | 3,097 | Could not be checked. |

## Problems found

| What | Why | To fix it |
|---|---|---|
| Both sites sampled (PRJNA940039, lipedema women) | 5 of 14 women have only one site and are left out: UA0016, UA0048, UA0403, UA0427, UA0624. | Nothing can replace the missing sample. Ask the authors whether it exists. |
| Leg and abdomen labels (PRJNA940039, lipedema women) | Position-marking genes disagree with the labels of UA0469. The samples are still used. | Run again with --exclude UA0469 to see whether the result depends on them. Ask the authors to confirm where each sample was taken. |
| Both groups from one study | Lipedema women are from PRJNA940039 and controls from GSE306796. A difference between them could come from the laboratory, the method or the recruitment as easily as from lipedema, so no gene can be called a candidate. | Use a dataset that holds both groups, or sequence control women alongside the lipedema group. |
| Same sampling site on the leg | Recorded as thigh in lipedema and anterior thigh in controls. Genes differ from one part of the leg to another. | Use controls sampled at the same site, or ask the authors whether the two descriptions mean the same place. |
| Enough women | With 9 and 8 women, a search of every gene would usually miss any difference smaller than about 1.8-fold. Finding nothing does not show that nothing is there. | Roughly 19 women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do. |

## What could not be checked

| What | Why | To fix it |
|---|---|---|
| Controls examined for lipedema (GSE306796) | The public record does not say whether anyone looked. Lipedema is often undiagnosed, and a woman who has it among the controls would hide real differences. | Ask the authors whether participants were examined. If they were, set control_basis to "diagnosis". |
| Groups matched on age | Age is missing. PRJNA940039 (lipedema): recorded for 0 of 9 women. | Ask the authors for it and add a column named age to the sample sheet. |
| Groups matched on BMI | BMI is missing. PRJNA940039 (lipedema): recorded for 0 of 9 women. | Ask the authors for it and add a column named bmi to the sample sheet. |
| Blood in the samples | Blood content can be measured, but between two studies a difference cannot be told from a difference in laboratory method. | Use a dataset that holds both groups. |
| Other contaminants | PRJNA940039 is known to contain mouse_pairs_per_500k, and nobody has measured it in GSE306796. Genes of the contaminant will look different between the groups. | Measure it in GSE306796 too, or filter it from the raw reads of both. |
| Every gene has a control value | 3,097 of 17,341 genes cannot be measured in the controls. They are named in untestable.csv, each with its reason, and their lipedema value is withheld. | Look these genes up against another control dataset; for some it is the material that lacks them. |

## Checked and fine

- Sequencing depth (PRJNA940039, lipedema women): No library is below half its group's median.
- Samples are from women (PRJNA940039, lipedema women): Every sample expresses the female gene XIST, and none expresses male genes.
- Both sites sampled (GSE306796, control women): All 8 women have a leg and an abdominal sample.
- Leg and abdomen labels (GSE306796, control women): Position-marking genes agree with the labels of every woman.
- Sequencing depth (GSE306796, control women): No library is below half its group's median.
- Samples are from women (GSE306796, control women): Every sample expresses the female gene XIST, and none expresses male genes.
- Control women present: 8 control women from GSE306796 are compared with 9 women with lipedema.
- Same kind of material: Both are whole adipose tissue.
- Cell composition allowed for: Estimated in both groups, and the comparison is repeated allowing for it. The shares are estimates, not cell counts.

## Results

| Genes at FDR < 0.05 | Count |
|---|---|
| Leg-abdomen difference, lipedema | 1151 |
| Leg-abdomen difference, control | 2262 |
| Difference between the two | 50 |
| The same, composition-adjusted | 53 |

| Verdict | Genes | Meaning |
|---|---|---|
| `candidate` | 0 | The lipedema and control differences differ, and the gene passed every gate. A lead to replicate, not a finding. |
| `differs_but_gated` | 50 | The two differences differ statistically, but at least one gate failed. See failed_gates. |
| `in_controls_too` | 1,523 | Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05). |
| `not_established` | 2,366 | Present in the lipedema arm and not significant in controls, but the difference between the two does not pass correction for the number of genes tested. This does not establish a lipedema effect. |
| `no_difference_detected` | 10,305 | No leg-versus-abdomen difference was detected in the lipedema arm. |
| `untestable` | 3,097 | Not measurable in the control arm. The lipedema value is withheld. |

Over the 1,151 genes that differ between leg and abdomen in lipedema, the control arm gives r = 0.741, and 88.1% point the same way.

The 95% interval around a gene's difference has a median half-width of 0.31 log2. Effects smaller than that are not excluded.

## Sample warnings

| Library | Warning |
|---|---|
| SRR24036004 (UA0469) | positional genes disagree with the depot labels |
| SRR24036005 (UA0469) | positional genes disagree with the depot labels |

## Genes whose difference passes FDR < 0.05

| Gene | Lipedema | Control | Difference | Verdict | Failed gates |
|---|---|---|---|---|---|
| ALDOB | +4.30 | -0.23 | +4.53 | `differs_but_gated` | same_study, contaminant_unmeasured |
| CPS1 | +1.93 | -0.18 | +2.12 | `differs_but_gated` | same_study, contaminant_unmeasured |
| CYP2E1 | +3.50 | -0.07 | +3.57 | `differs_but_gated` | same_study, contaminant_unmeasured |
| CYP2D6 | +4.39 | -0.30 | +4.69 | `differs_but_gated` | same_study, contaminant_unmeasured |
| ANGPTL3 | +2.31 | +0.06 | +2.25 | `differs_but_gated` | same_study, contaminant_unmeasured |
| CYP2C8 | +2.11 | -0.06 | +2.17 | `differs_but_gated` | same_study, contaminant_unmeasured |
| HPD | +2.94 | +0.66 | +2.28 | `differs_but_gated` | same_study, contaminant_unmeasured |
| SLC38A4 | +1.87 | +0.13 | +1.74 | `differs_but_gated` | same_study, contaminant_unmeasured |
| ZNF697 | +0.58 | -0.11 | +0.69 | `differs_but_gated` | same_study, contaminant_unmeasured |
| PANK1 | +1.13 | +0.28 | +0.85 | `differs_but_gated` | same_study, contaminant_unmeasured |
| ABCB11 | +1.71 | -0.04 | +1.75 | `differs_but_gated` | same_study, contaminant_unmeasured |
| MYO1B | +0.70 | -0.04 | +0.75 | `differs_but_gated` | same_study, contaminant_unmeasured |
| WDFY1 | +0.53 | +0.01 | +0.52 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| ZNF281 | +0.80 | -0.05 | +0.85 | `differs_but_gated` | same_study, contaminant_unmeasured |
| PXN-AS1 | -0.61 | +0.09 | -0.70 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| ALDH8A1 | +0.91 | -0.38 | +1.29 | `differs_but_gated` | same_study, contaminant_unmeasured |
| SPX | -1.65 | -0.13 | -1.52 | `differs_but_gated` | same_study, contaminant_unmeasured |
| PDLIM4 | -0.07 | +0.83 | -0.91 | `differs_but_gated` | same_study, contaminant_unmeasured |
| ACSM3 | +1.00 | +0.01 | +0.98 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| C11orf68 | -0.55 | -0.01 | -0.54 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| REXO4 | +0.41 | -0.22 | +0.64 | `differs_but_gated` | same_study, contaminant_unmeasured |
| PHACTR3 | -0.02 | +1.60 | -1.62 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| WWTR1 | +0.54 | -0.12 | +0.65 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| SLC16A14 | +0.44 | -0.24 | +0.68 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| CLEC3B | -0.33 | +0.60 | -0.93 | `differs_but_gated` | same_study, contaminant_unmeasured |
| ENPEP | +0.16 | -0.84 | +0.99 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| CTF1 | -0.94 | -0.26 | -0.68 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| SKAP2 | -0.29 | -1.25 | +0.96 | `differs_but_gated` | same_study, contaminant_unmeasured |
| RSF1 | +0.24 | -0.24 | +0.48 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| LTBP4 | -0.37 | +0.41 | -0.77 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| AQP7B | +0.21 | +1.18 | -0.97 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| SWT1 | +0.32 | -0.23 | +0.55 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| PRRX2 | -0.82 | +0.41 | -1.23 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| CD2AP | +0.49 | -0.04 | +0.52 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| SCYL2 | +0.54 | +0.08 | +0.46 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| SPAST | +0.59 | -0.09 | +0.68 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| MIER3 | +0.30 | -0.23 | +0.52 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| POT1 | +0.29 | -0.17 | +0.46 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| DBT | +0.38 | -0.09 | +0.47 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| ABCG2 | +0.69 | -0.33 | +1.03 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| SCARB2 | +0.38 | -0.09 | +0.47 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| DPP7 | -0.49 | +0.04 | -0.53 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| KTI12 | -1.17 | +0.02 | -1.19 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| ARL13B | +0.40 | -0.12 | +0.52 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| ENC1 | +0.27 | -0.46 | +0.74 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| ZNF583 | +0.42 | -0.23 | +0.65 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |
| APOB | -0.06 | -1.27 | +1.21 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| SDR39U1 | -0.39 | +0.06 | -0.45 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| REPS2 | +0.31 | -0.38 | +0.69 | `differs_but_gated` | same_study, composition, contaminant_unmeasured |
| LMO3 | -0.02 | -0.63 | +0.61 | `differs_but_gated` | same_study, composition, contamination, contaminant_unmeasured |

- `same_study`: the arms come from different studies, so study and diagnosis cannot be separated
- `same_material`: the arms are different materials, so cell content and diagnosis cannot be separated
- `composition`: does not pass FDR after allowing for estimated cell composition, or that could not be done
- `one_woman`: p is not below 0.05 when one particular woman is left out
- `contamination`: does not pass FDR after allowing for blood or a recorded contaminant
- `contaminant_unmeasured`: blood, or a contaminant known to be in one group, was not measured in both, so it could not be allowed for

## What to know about these data

- PRJNA940039: The only public dataset with both arms in one study: 9 lipedema and 6 control women with both depots.
- PRJNA940039: Counts are ours, from the first 10 million read pairs of each library (kallisto, RefSeq GRCh38.p14). No count file is public.
- PRJNA940039: The control samples contain far more blood than the lipedema samples.
- PRJNA940039: The libraries contain mouse liver RNA, mostly the lipedema thigh ones. mouse_pairs_per_500k counts the read pairs that carry a mouse-only liver sequence.
- PRJNA940039: UA0469's thigh sample narrowly fails the positional-gene check.
- PRJNA940039: Age, BMI and disease stage are not in the public record.
- GSE306796: Described as healthy. The record does not say whether anyone was examined for lipedema.
- GSE306796: Only women with both an abdominal and a thigh sample are used. Men and gluteal samples are not.
