# PRJNA940039 lipedema v control

- **Lipedema arm:** PRJNA940039, 9 women, whole adipose tissue, thigh v abdomen
- **Control arm:** PRJNA940039, 6 women, whole adipose tissue, thigh v abdomen; recorded as controls in a lipedema study
- **Design:** one study
- **Genes:** 18,653 tested in both arms, 834 that could not be checked, named with no value given
- **Checks:** INCOMPLETE: 11 checks fine, 6 found a problem, 3 could not be done

## Is the question answered?

| Answer | Genes | Meaning |
|---|---|---|
| **supported** | 0 | Checked, and the data support a difference between women with and without lipedema. It still needs repeating. |
| **not supported** | 14,860 | Checked, and the data do not support one. Small differences are not excluded. |
| **undecided** | 3,793 | Checked, but these data cannot settle it. |
| **not checked** | 834 | Could not be checked. |

## Problems found

| What | Why | To fix it |
|---|---|---|
| Both sites sampled (PRJNA940039, lipedema women) | 5 of 14 women have only one site and are left out: UA0016, UA0048, UA0403, UA0427, UA0624. | Nothing can replace the missing sample. Ask the authors whether it exists. |
| Leg and abdomen labels (PRJNA940039, lipedema women) | Position-marking genes disagree with the labels of UA0469. The samples are still used. | Run again with --exclude UA0469 to see whether the result depends on them. Ask the authors to confirm where each sample was taken. |
| Both sites sampled (PRJNA940039, control women) | 1 of 7 women have only one site and are left out: UA0627. | Nothing can replace the missing sample. Ask the authors whether it exists. |
| Enough women | With 9 and 6 women, a search of every gene would usually miss any difference smaller than about 2.5-fold. Finding nothing does not show that nothing is there. | Roughly 37 women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do. |
| Blood in the samples | The groups differ: 8.7 times as much in the control leg samples (p = 0.0015); 18.2 times as much in the control abdomen samples (p = 0.00068). The comparison is repeated allowing for it, which cannot fully undo it. | Samples collected the same way in both groups. For RNA of another species, filter it from the raw reads before counting. |
| Recorded contaminant: mouse_pairs_per_500k | The groups differ: 8.7 times as much in the lipedema leg samples (p = 0.012). The comparison is repeated allowing for it, which cannot fully undo it. | Samples collected the same way in both groups. For RNA of another species, filter it from the raw reads before counting. |

## What could not be checked

| What | Why | To fix it |
|---|---|---|
| Groups matched on age | Age is missing. PRJNA940039 (lipedema): recorded for 0 of 9 women; PRJNA940039 (control): recorded for 0 of 6 women. | Ask the authors for it and add a column named age to the sample sheet. |
| Groups matched on BMI | BMI is missing. PRJNA940039 (lipedema): recorded for 0 of 9 women; PRJNA940039 (control): recorded for 0 of 6 women. | Ask the authors for it and add a column named bmi to the sample sheet. |
| Every gene has a control value | 834 of 19,487 genes cannot be measured in the controls. They are named in untestable.csv, each with its reason, and their lipedema value is withheld. | Look these genes up against another control dataset; for some it is the material that lacks them. |

## Checked and fine

- Sequencing depth (PRJNA940039, lipedema women): No library is below half its group's median.
- Samples are from women (PRJNA940039, lipedema women): Every sample expresses the female gene XIST, and none expresses male genes.
- Leg and abdomen labels (PRJNA940039, control women): Position-marking genes agree with the labels of every woman.
- Sequencing depth (PRJNA940039, control women): No library is below half its group's median.
- Samples are from women (PRJNA940039, control women): Every sample expresses the female gene XIST, and none expresses male genes.
- Controls examined for lipedema (PRJNA940039): The source records them as controls in a lipedema study.
- Control women present: 6 control women from PRJNA940039 are compared with 9 women with lipedema.
- Both groups from one study: They were recruited and sequenced in the same study.
- Same kind of material: Both are whole adipose tissue.
- Same sampling site on the leg: Both are recorded as thigh.
- Cell composition allowed for: Estimated in both groups, and the comparison is repeated allowing for it. The shares are estimates, not cell counts.

## Results

| Genes at FDR < 0.05 | Count |
|---|---|
| Leg-abdomen difference, lipedema | 859 |
| Leg-abdomen difference, control | 58 |
| Difference between the two | 0 |
| The same, composition-adjusted | 20 |

| Verdict | Genes | Meaning |
|---|---|---|
| `candidate` | 0 | The lipedema and control differences differ, and the gene passed every gate. A lead to replicate, not a finding. |
| `differs_but_gated` | 0 | The two differences differ statistically, but at least one gate failed. See failed_gates. |
| `in_controls_too` | 1,174 | Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05). |
| `not_established` | 3,241 | Present in the lipedema arm and not significant in controls, but the difference between the two does not pass correction for the number of genes tested. This does not establish a lipedema effect. |
| `no_difference_detected` | 14,238 | No leg-versus-abdomen difference was detected in the lipedema arm. |
| `untestable` | 834 | Not measurable in the control arm. The lipedema value is withheld. |

Over the 859 genes that differ between leg and abdomen in lipedema, the control arm gives r = 0.835, and 93.4% point the same way.

Whole-transcriptome test: 253 genes have p < 0.01 for the real labels, against a median of 156 over every possible relabelling (5,005); p = 0.158.

The 95% interval around a gene's difference has a median half-width of 0.45 log2. Effects smaller than that are not excluded.

## Sample warnings

| Library | Warning |
|---|---|
| SRR24036004 (UA0469) | positional genes disagree with the depot labels |
| SRR24036005 (UA0469) | positional genes disagree with the depot labels |

## Contamination, lipedema against control

| Measure | Depot | log2 ratio | p |
|---|---|---|---|
| blood (haemoglobin) | leg | -3.12 | 0.0015 |
| blood (haemoglobin) | abdomen | -4.19 | 0.00068 |
| mouse_pairs_per_500k | leg | +3.11 | 0.012 |
| mouse_pairs_per_500k | abdomen | -2.09 | 0.092 |

## What to know about these data

- PRJNA940039: The only public dataset with both arms in one study: 9 lipedema and 6 control women with both depots.
- PRJNA940039: Counts are ours, from the first 10 million read pairs of each library (kallisto, RefSeq GRCh38.p14). No count file is public.
- PRJNA940039: The control samples contain far more blood than the lipedema samples.
- PRJNA940039: The libraries contain mouse liver RNA, mostly the lipedema thigh ones. mouse_pairs_per_500k counts the read pairs that carry a mouse-only liver sequence.
- PRJNA940039: UA0469's thigh sample narrowly fails the positional-gene check.
- PRJNA940039: Age, BMI and disease stage are not in the public record.
