# GSE274137 lipedema v GSE306796 control

- **Lipedema arm:** GSE274137, 9 women, whole adipose tissue, femoral v abdomen
- **Control arm:** GSE306796, 8 women, whole adipose tissue, anterior thigh v abdomen; lipedema status is not recorded in the public record
- **Design:** two studies
- **Genes:** 14,021 tested in both arms, 1,027 that could not be checked, named with no value given
- **Checks:** INCOMPLETE: 10 checks fine, 4 found a problem, 6 could not be done

## Is the question answered?

| Answer | Genes | Meaning |
|---|---|---|
| **supported** | 0 | Checked, and the data support a difference between women with and without lipedema. It still needs repeating. |
| **not supported** | 10,913 | Checked, and the data do not support one. Small differences are not excluded. |
| **undecided** | 3,108 | Checked, but these data cannot settle it. |
| **not checked** | 1,027 | Could not be checked. |

## Problems found

| What | Why | To fix it |
|---|---|---|
| Sequencing depth (GSE274137, lipedema women) | 2 libraries have under half the usual number of reads, from LIP-11, LIP-12. | Run again without these women using --exclude, or ask the authors for deeper sequencing. |
| Both groups from one study | Lipedema women are from GSE274137 and controls from GSE306796. A difference between them could come from the laboratory, the method or the recruitment as easily as from lipedema, so no gene can be called a candidate. | Use a dataset that holds both groups, or sequence control women alongside the lipedema group. |
| Same sampling site on the leg | Recorded as femoral in lipedema and anterior thigh in controls. Genes differ from one part of the leg to another. | Use controls sampled at the same site, or ask the authors whether the two descriptions mean the same place. |
| Enough women | With 9 and 8 women, a search of every gene would usually miss any difference smaller than about 1.6-fold. Finding nothing does not show that nothing is there. | Roughly 11 women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do. |

## What could not be checked

| What | Why | To fix it |
|---|---|---|
| Controls examined for lipedema (GSE306796) | The public record does not say whether anyone looked. Lipedema is often undiagnosed, and a woman who has it among the controls would hide real differences. | Ask the authors whether participants were examined. If they were, set control_basis to "diagnosis". |
| Groups matched on age | Age is missing. GSE274137 (lipedema): recorded for 0 of 9 women. | Ask the authors for it and add a column named age to the sample sheet. |
| Groups matched on BMI | BMI is missing. GSE274137 (lipedema): recorded for 0 of 9 women. | Ask the authors for it and add a column named bmi to the sample sheet. |
| Blood in the samples | Blood content can be measured, but between two studies a difference cannot be told from a difference in laboratory method. | Use a dataset that holds both groups. |
| Other contaminants | No measurement of RNA from other species or tissues is recorded for both groups. One public lipedema dataset turned out to contain mouse RNA. | Scan the raw reads for other species and add the amounts as a column named in covariates. |
| Every gene has a control value | 1,027 of 15,048 genes cannot be measured in the controls. They are named in untestable.csv, each with its reason, and their lipedema value is withheld. | Look these genes up against another control dataset; for some it is the material that lacks them. |

## Checked and fine

- Both sites sampled (GSE274137, lipedema women): All 9 women have a leg and an abdominal sample.
- Leg and abdomen labels (GSE274137, lipedema women): Position-marking genes agree with the labels of every woman.
- Samples are from women (GSE274137, lipedema women): Every sample expresses the female gene XIST, and none expresses male genes.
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
| Leg-abdomen difference, lipedema | 1298 |
| Leg-abdomen difference, control | 2283 |
| Difference between the two | 4 |
| The same, composition-adjusted | 5 |

| Verdict | Genes | Meaning |
|---|---|---|
| `candidate` | 0 | The lipedema and control differences differ, and the gene passed every gate. A lead to replicate, not a finding. |
| `differs_but_gated` | 4 | The two differences differ statistically, but at least one gate failed. See failed_gates. |
| `in_controls_too` | 1,667 | Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05). |
| `not_established` | 1,929 | Present in the lipedema arm and not significant in controls, but the difference between the two does not pass correction for the number of genes tested. This does not establish a lipedema effect. |
| `no_difference_detected` | 10,421 | No leg-versus-abdomen difference was detected in the lipedema arm. |
| `untestable` | 1,027 | Not measurable in the control arm. The lipedema value is withheld. |

Over the 1,298 genes that differ between leg and abdomen in lipedema, the control arm gives r = 0.833, and 92.0% point the same way.

The 95% interval around a gene's difference has a median half-width of 0.23 log2. Effects smaller than that are not excluded.

## Sample warnings

| Library | Warning |
|---|---|
| LIP-11Pre_Human_femoral_fat (LIP-11) | low depth (cohort median 22.1M) |
| LIP-12Pre_Human_abdominal_fat (LIP-12) | low depth (cohort median 22.1M) |

## Genes whose difference passes FDR < 0.05

| Gene | Lipedema | Control | Difference | Verdict | Failed gates |
|---|---|---|---|---|---|
| BOC | -0.02 | -0.47 | +0.45 | `differs_but_gated` | same_study |
| CP | -0.42 | +1.34 | -1.76 | `differs_but_gated` | same_study |
| KLHL39 | +0.44 | -0.21 | +0.65 | `differs_but_gated` | same_study, composition |
| CSRNP3 | +0.84 | +0.11 | +0.73 | `differs_but_gated` | same_study |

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
- GSE306796: Described as healthy. The record does not say whether anyone was examined for lipedema.
- GSE306796: Only women with both an abdominal and a thigh sample are used. Men and gluteal samples are not.
