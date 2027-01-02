# Methods

What happens between the count tables and a verdict, in order. Each step names the function that does it, and every
threshold is a field of [`Settings`](../src/control_contrast/contrast.py).

## The question

For each gene, in log2 units:

```
lipedema   = leg - abdomen, averaged over women with lipedema
control    = leg - abdomen, averaged over control women
difference = lipedema - control
```

Only `difference` can say anything about lipedema. `lipedema` alone mostly measures the fact that leg fat and belly
fat are different tissues in everyone.

## Steps

1. **Refuse what cannot be answered** (`datasets`, `contrast.run`). No control arm, fewer than 3 women with both sites in
   an arm, counts that are not raw, or a dataset registered as unusable: an exception, before any statistics.
2. **Verify the inputs** (`datasets.fetch`). Every downloaded file must match a recorded sha256.
3. **Match genes by NCBI GeneID** (`genes`), using a frozen copy of NCBI's table. Symbols change; a renamed gene would
   otherwise vanish from one arm. Old names still work for look-ups. An old name that could mean two genes is refused.
4. **Check the samples** (`qc`).
   - *Labels.* In everyone, leg fat has less HOXA5 and more HOXC10 than abdominal fat. If that fails in more than half of
     an arm's women, the run stops. If it fails in fewer, those women are named in a warning and kept.
   - *Depth.* A library with under half its cohort's median count is named in a warning.
   - *Sex.* A library with RPS4Y1 above 5 CPM is named as expressing male genes. One with neither RPS4Y1 nor XIST (above 1 CPM)
     cannot be checked.
   - *Contamination.* Blood (haemoglobin genes), and any contaminant recorded in the sample sheet, is compared between the
     arms when they come from one study. If the haemoglobin genes are missing from the table or have no reads at all, blood
     is unknown, not zero.
5. **Normalise** (`stats.log_cpm`). TMM library-size factors, then log2(CPM + 1). Arms from one study are normalised
   together. Arms from different studies are normalised apart, and only their within-woman differences meet.
6. **Filter genes.** First, a gene must be active at all. One study: above 1 CPM in at least as many libraries as the smaller
   arm has women. Two studies: above 1 CPM in at least as many lipedema libraries as there are lipedema women. Then the
   controls must supply a reading of their own: above 1 CPM in at least 3 of the control libraries being compared. A gene that
   passes the first step only is `untestable`: it is named, and its lipedema value is withheld. That includes any gene that is
   silent in control women and active in lipedema, so `untestable.csv` is worth reading. The reverse, a gene active in controls
   and silent in lipedema, is tested when both arms come from one study.
7. **Test** (`stats.moderated_t`). Each woman contributes one number per gene, her leg minus her abdomen. The three
   quantities above are tested with limma's moderated t-test. False discovery rate by Benjamini-Hochberg over the genes
   tested.
8. **Estimate cell composition** (`composition`), for whole tissue only. Each library is fitted as a non-negative mixture of
   14 cell types from the subcutaneous cells of a single-cell atlas of human fat (Emont 2022, GSE176171), using the 50
   genes most specific to each type. The test is then repeated with each woman's leg-minus-abdomen change in adipocyte and
   myeloid share as covariates.
9. **Ask the whole transcriptome at once** (`stats.relabelling_test`), when both arms are from one study. Count genes with
   p < 0.01, then count again for every way of relabelling the women. This needs no per-gene correction, and can detect a
   difference spread thinly over many genes.
10. **Judge** (`contrast._judge`).

## Verdicts

Rules are applied in this order.

| Verdict | Rule |
|---|---|
| `untestable` | Not measurable in the control arm |
| `candidate` | `difference` has FDR < 0.05 and every gate below is passed |
| `differs_but_gated` | `difference` has FDR < 0.05 and at least one gate failed |
| `in_controls_too` | `lipedema` p < 0.05, and `control` p < 0.05 in the same direction |
| `not_established` | `lipedema` p < 0.05, and neither of the above |
| `no_difference_detected` | `lipedema` p ≥ 0.05 |

| Gate | Fails when |
|---|---|
| `same_study` | The arms come from different studies. Laboratory, platform, recruitment and diagnosis are then one variable |
| `same_material` | One arm is tissue and the other is isolated or cultured cells |
| `composition` | `difference` no longer has FDR < 0.05 once composition is allowed for, or that could not be done |
| `one_woman` | Leaving out some one woman gives p ≥ 0.05 |
| `contamination` | `difference` no longer has FDR < 0.05 once blood, or a recorded contaminant, is allowed for |
| `contaminant_unmeasured` | A contaminant is recorded for one arm and was never measured in the other, or blood could not be measured |

Each verdict belongs to one of four answers:

| Answer | Verdicts |
|---|---|
| `supported` | `candidate` |
| `not_supported` | `in_controls_too` and `no_difference_detected`, if `difference` also has p ≥ 0.05; and `differs_but_gated` when composition, one woman or contamination explains the difference and both arms are the same material |
| `undecided` | Everything else that was tested: `not_established`, other `differs_but_gated`, and genes whose `difference` has p < 0.05 without passing correction |
| `not_checked` | `untestable`, and genes not measured in the lipedema arm |

Three consequences are deliberate:

- **A comparison across studies can never produce a candidate.** It can show that a lipedema result is also present in
  controls. It cannot show that a result is caused by lipedema.
- **A gene that passes only after adjustment is not a candidate.** With few women, covariates can create signals as
  well as remove them. In PRJNA940039 they do.
- **"Significant in lipedema, not significant in controls" is `not_established`.** Comparing two p-values is not a
  comparison of two groups.

## Checks on the comparison itself

[`checks.py`](../src/control_contrast/checks.py) records each as fine, a problem, or not possible, with the reason and the
fix. They inform the reader and do not change a verdict; the gates do that. Three use thresholds that are conventions:

- **Matched on age or BMI**: the arms' means are within 5 years, or 3 kg/m². If even one woman's value is missing, the check is
  `not_checked`.
- **Enough women**: a search of every gene would usually find a 1.5-fold difference in a typical gene. This taken
  as 80% power at p < 0.0001, worked out from the median half-width of the 95% interval with the noncentral t distribution. The
  number of women suggested in the fix comes from the same approximation and is rough.
- **Blood and recorded contaminants**: p < 0.05 between the arms, within one study.

## Choices that could reasonably have been different

- **The across-study test pools the variance of the two arms.** If one study is much noisier, its p-values are
  approximate. This is one reason the `same_study` gate exists.
- **Composition is fitted as a straight line in the share of two cell groups.** Real mixing is not linear in log2
  expression. Two covariates is as many as 15 women can support.
- **Adjusting for blood or cell content could remove a real effect** if the disease itself changes them. The unadjusted
  numbers are always reported beside the adjusted ones.
- **The two fixed thresholds of 0.05** are convention.

## How the code is checked

| Claim | Evidence |
|---|---|
| TMM and the moderated t-test are implemented correctly | [`test_against_r.py`](../tests/test_against_r.py): the same answers as edgeR 4.10.7 and limma 3.68.5 to a relative 1e-7 or better |
| It finds a real difference | [`test_contrast.py`](../tests/test_contrast.py): differences planted in simulated cohorts come out as candidates, and 93 to 97% of the 95% intervals contain the truth |
| It does not invent one | Same file: simulated cohorts with no difference, with a shift in cell mix, with a contaminant, and with one aberrant woman |
| It refuses what it should | [`test_refusals.py`](../tests/test_refusals.py) |
| Fine, wrong and could-not-check are never merged | [`test_checks.py`](../tests/test_checks.py) |
| Errors found by review stay fixed | [`test_review_findings.py`](../tests/test_review_findings.py) |
| It would have caught our own errors | [`test_past_mistakes.py`](../tests/test_past_mistakes.py) and [`test_prose.py`](../tests/test_prose.py), on the real data and the real text |
| The published numbers come from the public data | [`test_published.py`](../tests/test_published.py), and `reproduce --check` on Linux, macOS and Windows |

## Inputs that are our own processing

Three files in the package are not downloads from an archive. Each has a script that makes it again.

| File | Made by | From |
|---|---|---|
| `data/PRJNA940039_counts.csv.gz` | [`rebuild/counts_from_reads.sh`](../rebuild/counts_from_reads.sh) | Public sequencing reads, because no count table was deposited. First 10 million read pairs per library, kallisto 0.52.0, NCBI RefSeq transcripts of GRCh38.p14 |
| `data/adipose_reference.csv.gz` | [`rebuild/make_reference.py`](../rebuild/make_reference.py) | GSE176171 |
| `data/gene_map.csv.gz` | [`rebuild/make_gene_map.py`](../rebuild/make_gene_map.py) | NCBI's human gene table, 1 January 2027. NCBI edits that table daily, so making it again will not give an identical file |
