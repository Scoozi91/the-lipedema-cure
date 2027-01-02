# GSE274137 lipedema v GSE143448 control

- **Lipedema arm:** GSE274137, 9 women, whole adipose tissue, femoral v abdomen
- **Control arm:** GSE143448, 10 women, isolated fat cells, gluteofemoral v abdomen; lipedema status is not recorded in the public record
- **Design:** two studies
- **Genes:** 14,203 tested in both arms, 845 that could not be checked, named with no value given
- **Checks:** INCOMPLETE: 7 checks fine, 6 found a problem, 7 could not be done

## Is the question answered?

| Answer | Genes | Meaning |
|---|---|---|
| **supported** | 0 | Checked, and the data support a difference between women with and without lipedema. It still needs repeating. |
| **not supported** | 11,647 | Checked, and the data do not support one. Small differences are not excluded. |
| **undecided** | 2,556 | Checked, but these data cannot settle it. |
| **not checked** | 845 | Could not be checked. |

## Problems found

| What | Why | To fix it |
|---|---|---|
| Sequencing depth (GSE274137, lipedema women) | 2 libraries have under half the usual number of reads, from LIP-11, LIP-12. | Run again without these women using --exclude, or ask the authors for deeper sequencing. |
| Leg and abdomen labels (GSE143448, control women) | Position-marking genes disagree with the labels of Sub9. The samples are still used. | Run again with --exclude Sub9 to see whether the result depends on them. Ask the authors to confirm where each sample was taken. |
| Both groups from one study | Lipedema women are from GSE274137 and controls from GSE143448. A difference between them could come from the laboratory, the method or the recruitment as easily as from lipedema, so no gene can be called a candidate. | Use a dataset that holds both groups, or sequence control women alongside the lipedema group. |
| Same kind of material | Lipedema is whole adipose tissue; the controls are isolated fat cells. Genes of cell types that only one of them contains will look different for that reason alone. | Use controls made from the same material. |
| Same sampling site on the leg | Recorded as femoral in lipedema and gluteofemoral in controls. Genes differ from one part of the leg to another. | Use controls sampled at the same site, or ask the authors whether the two descriptions mean the same place. |
| Enough women | With 9 and 10 women, a search of every gene would usually miss any difference smaller than about 1.6-fold. Finding nothing does not show that nothing is there. | Roughly 13 women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do. |

## What could not be checked

| What | Why | To fix it |
|---|---|---|
| Controls examined for lipedema (GSE143448) | The public record does not say whether anyone looked. Lipedema is often undiagnosed, and a woman who has it among the controls would hide real differences. | Ask the authors whether participants were examined. If they were, set control_basis to "diagnosis". |
| Groups matched on age | Age is missing. GSE274137 (lipedema): recorded for 0 of 9 women; GSE143448 (control): recorded for 0 of 10 women. | Ask the authors for it and add a column named age to the sample sheet. |
| Groups matched on BMI | BMI is missing. GSE274137 (lipedema): recorded for 0 of 9 women; GSE143448 (control): recorded for 0 of 10 women. | Ask the authors for it and add a column named bmi to the sample sheet. |
| Blood in the samples | Blood content can be measured, but between two studies a difference cannot be told from a difference in laboratory method. | Use a dataset that holds both groups. |
| Other contaminants | No measurement of RNA from other species or tissues is recorded for both groups. One public lipedema dataset turned out to contain mouse RNA. | Scan the raw reads for other species and add the amounts as a column named in covariates. |
| Cell composition allowed for | It can only be estimated when both groups are whole tissue. | Use whole-tissue controls. |
| Every gene has a control value | 845 of 15,048 genes cannot be measured in the controls. They are named in untestable.csv, each with its reason, and their lipedema value is withheld. | Look these genes up against another control dataset; for some it is the material that lacks them. |

## Checked and fine

- Both sites sampled (GSE274137, lipedema women): All 9 women have a leg and an abdominal sample.
- Leg and abdomen labels (GSE274137, lipedema women): Position-marking genes agree with the labels of every woman.
- Samples are from women (GSE274137, lipedema women): Every sample expresses the female gene XIST, and none expresses male genes.
- Both sites sampled (GSE143448, control women): All 10 women have a leg and an abdominal sample.
- Sequencing depth (GSE143448, control women): No library is below half its group's median.
- Samples are from women (GSE143448, control women): Every sample expresses the female gene XIST, and none expresses male genes.
- Control women present: 10 control women from GSE143448 are compared with 9 women with lipedema.

## Results

| Genes at FDR < 0.05 | Count |
|---|---|
| Leg-abdomen difference, lipedema | 1298 |
| Leg-abdomen difference, control | 938 |
| Difference between the two | 1 |
| The same, composition-adjusted | not possible: it needs whole tissue in both groups |

| Verdict | Genes | Meaning |
|---|---|---|
| `candidate` | 0 | The lipedema and control differences differ, and the gene passed every gate. A lead to replicate, not a finding. |
| `differs_but_gated` | 1 | The two differences differ statistically, but at least one gate failed. See failed_gates. |
| `in_controls_too` | 1,569 | Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05). |
| `not_established` | 2,056 | Present in the lipedema arm and not significant in controls, but the difference between the two does not pass correction for the number of genes tested. This does not establish a lipedema effect. |
| `no_difference_detected` | 10,577 | No leg-versus-abdomen difference was detected in the lipedema arm. |
| `untestable` | 845 | Not measurable in the control arm. The lipedema value is withheld. |

Over the 1,298 genes that differ between leg and abdomen in lipedema, the control arm gives r = 0.868, and 94.5% point the same way.

The 95% interval around a gene's difference has a median half-width of 0.25 log2. Effects smaller than that are not excluded.

## Sample warnings

| Library | Warning |
|---|---|
| LIP-11Pre_Human_femoral_fat (LIP-11) | low depth (cohort median 22.1M) |
| LIP-12Pre_Human_abdominal_fat (LIP-12) | low depth (cohort median 22.1M) |
| GSM4259628 (Sub9) | positional genes disagree with the depot labels |
| GSM4259629 (Sub9) | positional genes disagree with the depot labels |

## Genes whose difference passes FDR < 0.05

| Gene | Lipedema | Control | Difference | Verdict | Failed gates |
|---|---|---|---|---|---|
| HOXC12 | +2.68 | +1.63 | +1.04 | `differs_but_gated` | same_study, same_material, composition |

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
- GSE143448: Isolated fat cells, not tissue: genes of blood vessels, immune cells and fibroblasts are not comparable with tissue.
- GSE143448: Women were recruited by body shape (5 apple, 5 pear). The record does not say whether anyone was examined for lipedema.
- GSE143448: Samples are paired by GEO accession. The authors' own spreadsheets number six of the women differently.
- GSE143448: Sub9's gluteofemoral library detects fewer genes than the others.
