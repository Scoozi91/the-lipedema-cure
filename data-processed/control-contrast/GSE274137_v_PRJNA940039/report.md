# GSE274137 lipedema v PRJNA940039 control

- **Lipedema arm:** GSE274137, 9 women, whole adipose tissue, femoral v abdomen
- **Control arm:** PRJNA940039, 6 women, whole adipose tissue, thigh v abdomen; recorded as controls in a lipedema study
- **Design:** two studies
- **Genes:** 14,275 tested in both arms, 773 that could not be checked, named with no value given
- **Checks:** INCOMPLETE: 10 checks fine, 5 found a problem, 5 could not be done

## Is the question answered?

| Answer | Genes | Meaning |
|---|---|---|
| **supported** | 0 | Checked, and the data support a difference between women with and without lipedema. It still needs repeating. |
| **not supported** | 10,049 | Checked, and the data do not support one. Small differences are not excluded. |
| **undecided** | 4,226 | Checked, but these data cannot settle it. |
| **not checked** | 773 | Could not be checked. |

## Problems found

| What | Why | To fix it |
|---|---|---|
| Sequencing depth (GSE274137, lipedema women) | 2 libraries have under half the usual number of reads, from LIP-11, LIP-12. | Run again without these women using --exclude, or ask the authors for deeper sequencing. |
| Both sites sampled (PRJNA940039, control women) | 1 of 7 women have only one site and are left out: UA0627. | Nothing can replace the missing sample. Ask the authors whether it exists. |
| Both groups from one study | Lipedema women are from GSE274137 and controls from PRJNA940039. A difference between them could come from the laboratory, the method or the recruitment as easily as from lipedema, so no gene can be called a candidate. | Use a dataset that holds both groups, or sequence control women alongside the lipedema group. |
| Same sampling site on the leg | Recorded as femoral in lipedema and thigh in controls. Genes differ from one part of the leg to another. | Use controls sampled at the same site, or ask the authors whether the two descriptions mean the same place. |
| Enough women | With 9 and 6 women, a search of every gene would usually miss any difference smaller than about 1.9-fold. Finding nothing does not show that nothing is there. | Roughly 18 women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do. |

## What could not be checked

| What | Why | To fix it |
|---|---|---|
| Groups matched on age | Age is missing. GSE274137 (lipedema): recorded for 0 of 9 women; PRJNA940039 (control): recorded for 0 of 6 women. | Ask the authors for it and add a column named age to the sample sheet. |
| Groups matched on BMI | BMI is missing. GSE274137 (lipedema): recorded for 0 of 9 women; PRJNA940039 (control): recorded for 0 of 6 women. | Ask the authors for it and add a column named bmi to the sample sheet. |
| Blood in the samples | Blood content can be measured, but between two studies a difference cannot be told from a difference in laboratory method. | Use a dataset that holds both groups. |
| Other contaminants | PRJNA940039 is known to contain mouse_pairs_per_500k, and nobody has measured it in GSE274137. Genes of the contaminant will look different between the groups. | Measure it in GSE274137 too, or filter it from the raw reads of both. |
| Every gene has a control value | 773 of 15,048 genes cannot be measured in the controls. They are named in untestable.csv, each with its reason, and their lipedema value is withheld. | Look these genes up against another control dataset; for some it is the material that lacks them. |

## Checked and fine

- Both sites sampled (GSE274137, lipedema women): All 9 women have a leg and an abdominal sample.
- Leg and abdomen labels (GSE274137, lipedema women): Position-marking genes agree with the labels of every woman.
- Samples are from women (GSE274137, lipedema women): Every sample expresses the female gene XIST, and none expresses male genes.
- Leg and abdomen labels (PRJNA940039, control women): Position-marking genes agree with the labels of every woman.
- Sequencing depth (PRJNA940039, control women): No library is below half its group's median.
- Samples are from women (PRJNA940039, control women): Every sample expresses the female gene XIST, and none expresses male genes.
- Controls examined for lipedema (PRJNA940039): The source records them as controls in a lipedema study.
- Control women present: 6 control women from PRJNA940039 are compared with 9 women with lipedema.
- Same kind of material: Both are whole adipose tissue.
- Cell composition allowed for: Estimated in both groups, and the comparison is repeated allowing for it. The shares are estimates, not cell counts.

## Results

| Genes at FDR < 0.05 | Count |
|---|---|
| Leg-abdomen difference, lipedema | 1290 |
| Leg-abdomen difference, control | 89 |
| Difference between the two | 14 |
| The same, composition-adjusted | 267 |

| Verdict | Genes | Meaning |
|---|---|---|
| `candidate` | 0 | The lipedema and control differences differ, and the gene passed every gate. A lead to replicate, not a finding. |
| `differs_but_gated` | 14 | The two differences differ statistically, but at least one gate failed. See failed_gates. |
| `in_controls_too` | 852 | Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05). |
| `not_established` | 2,775 | Present in the lipedema arm and not significant in controls, but the difference between the two does not pass correction for the number of genes tested. This does not establish a lipedema effect. |
| `no_difference_detected` | 10,634 | No leg-versus-abdomen difference was detected in the lipedema arm. |
| `untestable` | 773 | Not measurable in the control arm. The lipedema value is withheld. |

Over the 1,290 genes that differ between leg and abdomen in lipedema, the control arm gives r = 0.724, and 78.9% point the same way.

The 95% interval around a gene's difference has a median half-width of 0.32 log2. Effects smaller than that are not excluded.

## Sample warnings

| Library | Warning |
|---|---|
| LIP-11Pre_Human_femoral_fat (LIP-11) | low depth (cohort median 22.1M) |
| LIP-12Pre_Human_abdominal_fat (LIP-12) | low depth (cohort median 22.1M) |

## Genes whose difference passes FDR < 0.05

| Gene | Lipedema | Control | Difference | Verdict | Failed gates |
|---|---|---|---|---|---|
| THBS4 | -0.97 | +0.47 | -1.44 | `differs_but_gated` | same_study, contaminant_unmeasured |
| HOXA3 | -1.83 | -0.85 | -0.98 | `differs_but_gated` | same_study, contaminant_unmeasured |
| PKNOX2 | -0.59 | +0.59 | -1.18 | `differs_but_gated` | same_study, contaminant_unmeasured |
| AKAP1-DT | -0.27 | +0.49 | -0.76 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| TNN | -0.72 | +0.48 | -1.20 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| PDLIM4 | +0.67 | -0.24 | +0.91 | `differs_but_gated` | same_study, contaminant_unmeasured |
| EVPL | +0.13 | -0.89 | +1.02 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| TAFA2 | -0.09 | +0.77 | -0.86 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| VLDLR-AS1 | +0.08 | +0.87 | -0.79 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| VWCE | +0.29 | -0.54 | +0.84 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| AOX1 | +0.30 | -0.59 | +0.89 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| CCBE1 | -0.56 | +0.30 | -0.86 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| EBI3 | -0.08 | +0.95 | -1.03 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |
| CORO2B | -0.09 | -0.83 | +0.75 | `differs_but_gated` | same_study, contamination, contaminant_unmeasured |

- `same_study`: the arms come from different studies, so study and diagnosis cannot be separated
- `same_material`: the arms are different materials, so cell content and diagnosis cannot be separated
- `composition`: does not pass FDR after allowing for estimated cell composition, or that could not be done
- `one_woman`: p is not below 0.05 when one particular woman is left out
- `contamination`: does not pass FDR after allowing for blood or a recorded contaminant
- `contaminant_unmeasured`: blood, or a contaminant known to be in one group, was not measured in both, so it could not be allowed for

## What to know about these data

- GSE274137: No control women. Used alone, it measures normal anatomy.
- GSE274137: Samples taken before weight loss only. The after-weight-loss samples are listed in GEO and not used.
- GSE274137: LIP-12's abdominal library is shallow (3.9 million counts).
- PRJNA940039: The only public dataset with both arms in one study: 9 lipedema and 6 control women with both depots.
- PRJNA940039: Counts are ours, from the first 10 million read pairs of each library (kallisto, RefSeq GRCh38.p14). No count file is public.
- PRJNA940039: The control samples contain far more blood than the lipedema samples.
- PRJNA940039: The libraries contain mouse liver RNA, mostly the lipedema thigh ones. mouse_pairs_per_500k counts the read pairs that carry a mouse-only liver sequence.
- PRJNA940039: UA0469's thigh sample narrowly fails the positional-gene check.
- PRJNA940039: Age, BMI and disease stage are not in the public record.
