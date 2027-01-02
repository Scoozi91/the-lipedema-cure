# Results: the proper control test, and the Morgan gene cross-check

Run on 2026-12-30 against publisher supplementary files and public control datasets. Three questions were asked. **All three came back
negative.** Written up as plainly as the positive version would have been.

---

## 1. Does the lipedema depot effect survive a real control cohort? **No.**

**Controls:** [GSE143448](../data-raw/GSE143448-notes.md) — isolated subcutaneous adipocytes,
paired abdominal and gluteofemoral depot, **10 premenopausal women without lipedema** (20 samples).
Analysis uses the NCBI-recomputed counts, whose GSM IDs link directly to the series metadata, so the
subject-numbering mismatch between the authors' spreadsheets and GEO is sidestepped entirely rather
than corrected.

**Cases:** GSE274137 — whole subcutaneous adipose, paired abdominal and femoral, 9 women with
lipedema.

| Comparison | r (all genes) | r (lipedema-significant) | Same direction in controls |
|---|---|---|---|
| All 10 control women | 0.734 | **0.915** | **90.2%** |
| Sensitivity: 9 women, weak Sub9 pair dropped | 0.730 | **0.915** | **95.5%** |

This replicates the earlier refutation with a better cohort — ten women instead of four, isolated
adipocytes instead of cultured stem cells, and a documented sample-level sensitivity analysis.
**Dropping the flagged weak sample makes the agreement stronger, not weaker.**

### The specific claims, settled

| Gene | Lipedema | Control | Interaction | Verdict |
|---|---|---|---|---|
| **CYP19A1** (aromatase) | +1.13 | **+0.68 (p=0.004)** | +0.45 | **Depot biology.** Significantly raised in gluteofemoral fat in control women too |
| **GREB1** (estrogen output) | +0.78 | **+1.23 (p=0.002)** | **−0.45** | **Worse than dead.** The estrogen-response gradient is *larger* in controls than in lipedema |
| ESR1 | −0.43 | −0.25 | −0.18 | Depot biology |
| **AKR1C1** | +0.29 | +0.26 | **+0.03** | **Nearly identical to controls** |
| **AKR1C2** | +0.23 | +0.23 | **+0.00** | **The same in controls** |
| **PIK3CG** | +0.40 | +0.27 (p=0.136) | +0.13 | **Not supported.** Weak and in-line with controls |
| **VEGFC** | −0.66 | **−0.72 (p=0.005)** | +0.05 | **Nearly identical to controls** |
| FLT4 | −0.50 | −0.52 (p=0.070) | +0.02 | Nearly identical to controls |
| CD163 / MRC1 / CSF1R | +0.41 / +0.41 / +0.25 | +0.83 / +0.62 / +0.53 | **negative** | Larger in controls (but see the composition caveat — not comparable) |
| ANGPTL8 | +1.65 | **+0.84 (p=0.004)** | +0.81 | **Does not survive** — significant in controls too |
| COL5A1 | +0.28 | +0.09 | +0.19 | Too small to matter |

**The estrogen hypothesis gets no support from expression data, and the GREB1 result points mildly
the other way.** The AKR1C and VEGF-C findings are, to within 0.06 log2, normal leg-fat biology.

## 2. Does anything survive as lipedema-specific? **Almost certainly not — and I can show why.**

Subtracting the control depot effect leaves a residual list topped by **PRG4 (+1.41), HS3ST2
(+1.00), COL4A4 (+0.87)**. I then tested whether that residual is real or an artefact of comparing
**whole tissue** (cases) against **isolated adipocytes** (controls) — because whole tissue also
contains stroma, endothelium and immune cells, which the control preparation removes by design.

Test: for each candidate, correlate its per-patient depot difference against the per-patient depot
shift in cell-type marker panels, across the 9 lipedema patients.

| Candidate | immune/myeloid | endothelial | fibroblast | proliferation |
|---|---|---|---|---|
| **PRG4** | **+0.84** | −0.78 | +0.55 | **+0.75** |
| **HS3ST2** | **+0.58** | −0.42 | +0.27 | **+0.62** |
| COL4A4 | +0.50 | +0.02 | +0.11 | +0.34 |
| TUBA1C | **+0.78** | −0.59 | **+0.77** | **+0.83** |

**30 of the top 40 candidates correlate at |r| > 0.5 with a non-adipocyte composition shift;
19 of 40 with the myeloid panel alone.** Mean |r| across the list: proliferation 0.46, immune 0.46,
endothelial 0.38.

**Conclusion: the residual is dominated by cell composition, not disease biology.** Both survivors
from the earlier round (PRG4, HS3ST2) fail this test. **Nothing in the depot comparison stands as a
confirmed lipedema-specific effect.**

This also means the apparent proliferation and innate-immune signature in the residual — which
looked tantalising next to the lipomatosis hypothesis — is explained by cases containing dividing
stromal and immune cells that the control adipocyte preparation does not.

**What would actually settle it:** whole-tissue paired-depot transcriptomes from women without
lipedema, prepared identically to GSE274137. GSE143448 is the best control available and it is still
the wrong tissue preparation. ~~That dataset does not appear to exist publicly.~~

> **Corrected 1 January 2027: it does exist.** PRJNA940039 includes six control women with whole
> abdominal and thigh fat. The test has been run and **the conclusion above holds**: PRG4,
> HS3ST2 and COL4A4 show no lipedema-specific depot effect
> ([results](whole-tissue-control.md)).

## 3. Are the Morgan 469 candidate genes depot-differential? **No.**

Morgan S et al., *Lymphat Res Biol* 2024 (PMID 38407896) — 31 individuals, 9 families, no causative
gene, 469 candidates. `Suppl_TableS2.csv` holds 919 variant rows across 51 inheritance models
(649 MODERATE, 157 HIGH, 35 LOW, 78 MODIFIER impact; 87 genes carry a HIGH-impact variant).

291 of the 469 genes are measurable in the depot data.

| Test | Result |
|---|---|
| Depot-differential in lipedema | **14/291 (4.8%)** vs background 455/13,875 (3.3%) — **Fisher OR 1.49, p = 0.181** |
| HIGH-impact genes only | 3/44 (6.8%) — **OR 2.14, p = 0.178** |
| \|log2FC\| vs background | **Mann-Whitney p = 0.308** (median 0.097 vs 0.103) |
| Mean \|interaction\| (lipedema minus control depot effect) | **0.191 vs background 0.193** — indistinguishable |

**No enrichment.** Of the 14 Morgan genes that are depot-differential, **10 show the same effect in
control women**. The 4 that are flat in controls (ctrl *p* > 0.1, the criterion in
`cross_morgan.py`) are **TTL (+0.20), HMCN2 (+0.79), RBMX (−0.16) and RRP7A (−0.15)**. Three of the
four move by less than 0.2 log2 units; HMCN2 is the only one with a real effect size, and it is
also the only one of the four with a HIGH-impact variant — but there is no plausible mechanism for
a depot-restricted effect, and `ctrl_p = 0.103` is flat only just. The largest-effect Morgan genes (UNC5C −2.29,
APOB −1.94, NWD2 −1.38, PCLO −1.24) are all **equally depot-differential in controls**.

Morgan's three reported GO enrichments barely touch the expressed transcriptome: *vasopressin
receptor activity* and *patched binding* contribute no measurable genes; *microfibril binding*
contributes FBN2 (not measurable) and LTBP1 (log2FC −0.26, not significant).

**How much this counts against the genes: not much.** A family-sequencing variant list and a depot
expression contrast are different kinds of evidence — a germline variant need not change the gene's
transcript level, and certainly need not do so differentially between depots. A positive would have
been notable; this negative is weak. It does mean **there is no cheap confirmation available**, and
the Morgan candidates still require the paired tissue–blood sequencing in
[Route C](../knowledge-base/13-three-routes-to-a-cure.md#route-c--find-the-somatic-lesion-and-treat-lipedema-as-a-mosaic-overgrowth-disorder).

---

## 4. Bonus: what the LIPLEG appendix answered

I asked for this to find out whether the trial's pain endpoint can be reinterpreted. 125 pages,
including the full protocol and statistical analysis plan. Two findings:

- **Fibromyalgia is never mentioned. Not once, in 125 pages.** The 50% fibromyalgia overlap flagged
  in [06](../knowledge-base/06-comorbidities-and-metabolic-phenotype.md#pain-and-fibromyalgia-overlap--the-biggest-confounder-in-the-field)
  was **not recorded, not stratified and not adjusted for** in the only randomised trial in
  lipedema. Pre-specified subgroups were **age (median split), trial centre, surgeon, and
  CDT-compliance** — nothing about pain phenotype. That confound stands unaddressed.
- **Better news: stage was a stratification factor and the trial was powered within stage.** The
  design targeted ~135 patients per stage specifically so that "proof of the assumed effect can be
  ensured in each of the three relevant subgroups (stage I, II or III)". Baseline pain score, age,
  stage and centre are fixed effects in the primary MMRM model. **So stage-specific efficacy
  estimates exist and are adequately powered** — which is directly relevant to whether early surgery
  is disease-modifying
  ([Route C's timing question](../knowledge-base/13-three-routes-to-a-cure.md), NCT05284266).

---

## What this run changes

1. **The estrogen finding is dead, confirmed with better data.** Not weakened — dead, with GREB1
   pointing the other way.
2. **AKR1C, VEGF-C and PI3Kγ get no support from depot expression.** All three are at or near
   control values. PI3Kγ as a *target* still rests on Wolf 2022's ex-vivo reversal, which this does
   not touch; it just adds nothing.
3. **The residual candidate list is retired** as a cell-composition artefact, demonstrated rather
   than asserted.
4. **The Morgan gene list gets no cheap confirmation**, and the question stays where it was: it
   needs sequencing, not expression.
5. **Depot-paired expression analysis of lipedema is, I now think, close to exhausted as a method**
   until whole-tissue controls exist. Two rounds, two refutations, with the second one explaining
   the first. That is a useful thing to have established cheaply. *(Whole-tissue controls have since
   been found and tested, with [a third negative](whole-tissue-control.md).)*
6. **The stage-stratified LIPLEG data is the most valuable new lead here** — it can speak to whether
   early intervention changes the disease course, which no other dataset can.

Scripts: [`depot-paired/control_comparison_v2.py`](../methods/depot-paired/control_comparison_v2.py),
[`morgan-cross/cross_morgan.py`](../methods/morgan-cross/cross_morgan.py).
Outputs: `lipedema_vs_GSE143448_control.csv`, `candidate_lipedema_specific.csv`,
`morgan_genes_depot_differential.csv`.
