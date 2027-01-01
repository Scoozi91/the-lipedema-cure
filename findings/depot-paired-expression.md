# Depot-paired analysis of lipedema adipose tissue

**What this is.** A re-analysis of the only public dataset that pairs **affected (femoral) and
spared (abdominal) subcutaneous adipose tissue from the same lipedema patients** — the design that
[07 §7.5](../knowledge-base/07-models-and-experimental-systems.md) argues is the field's most
under-exploited causal instrument. Each woman is her own control: same genome, same circulating
hormones, same immune system, one diseased depot and one spared one.

**Data.** [GSE274137](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274137) — 34 RNA-seq
samples, 9 women with lipedema, abdominal + femoral SAT, before and after ~9% diet-induced weight
loss. This is the transcriptomic arm of Cifarelli V, Smith GI, Gonzalez-Nieves S et al.,
*Diabetes* 2025, doi:10.2337/db24-0890, PMID 39652636.

**Method.** `depot_paired.py` — CPM normalisation, expression filter (CPM>1 in ≥10 samples;
18,215 of 62,754 genes retained), paired t-test on log2 CPM within patient, Benjamini–Hochberg FDR.
`annotate.py` maps Ensembl IDs to symbols. Reproduce with:

```bash
./fetch_data.sh && python3 -I depot_paired.py && python3 -I annotate.py
```

**Scale of the result.** 530 genes at FDR<0.05 before weight loss (230 up in the affected depot,
300 down); 245 after weight loss. Positive log2FC = higher in the **affected** depot.

---

## 🛑 RESULT RETRACTED — confirmed against a proper control cohort

> **Update, same day:** this retraction was first made using GSE193812 (4 women, cultured stem
> cells). It has since been **replicated against GSE143448 — 10 women without lipedema, isolated
> adipocytes, paired depots** — giving **r = 0.915** on lipedema-significant genes and **90.2% (95.5%
> after dropping the one flagged weak sample)** directional agreement. The residual candidate list
> named below has also been retired: 30 of its top 40 genes track a non-adipocyte cell-composition
> shift. **Full results: [analysis/CONTROL-TEST-RESULTS.md](control-tests-and-retractions.md).**

## 🛑 The original retraction (GSE193812, n=4)

**Added the same day, after testing it.** The caveat below warned that this analysis had no control
women and therefore could not distinguish "true of the diseased depot" from "specific to lipedema."
I then found public control data and ran that test. **It failed.**

Using **GSE193812** — paired abdominal and gluteofemoral adipose-derived stem cells from
premenopausal women *without* lipedema (n=4 paired donors) — the depot effect in control women is
almost identical to the depot effect I measured in lipedema:

| Gene | Lipedema (femoral vs abdominal) | **Control women (gluteofemoral vs abdominal)** |
|---|---|---|
| **CYP19A1** (aromatase) | **+1.13** | **+1.13** |
| **GREB1** (estrogen response) | **+0.78** | **+0.75** |
| **ESR1** | **−0.43** | **−0.46** |
| HOXA5 | −2.14 | −2.06 |
| ADRB1 | −1.10 | −1.17 |
| TREM2 | +0.78 | +0.97 |
| CD163 | +0.41 | +0.28 |

Genome-wide, across the 467 lipedema-significant genes measurable in both datasets:

- **Correlation of the depot effect, lipedema vs controls: r = 0.929**
- **89.3% of lipedema-significant genes move in the same direction in control women**

**Conclusion: this analysis was almost entirely measuring normal gluteofemoral-versus-abdominal
adipose biology, not lipedema.** The aromatase result, the estrogen-signalling result, and most of
the macrophage and fibrosis signals below are **properties of the leg-fat depot in any woman.**

### What this does and does not change

- **Retracted:** the claim that this constitutes transcriptional support for the intracrine
  local-hyperestrogenism model. It does not. Aromatase is higher in gluteofemoral fat in everyone.
  The model in [05 §5.2](../knowledge-base/05-hormones.md#52-the-intracrine--local-hyperestrogenism-model)
  remains **untested**, and it must be tested on *tissue steroid concentrations against matched
  controls*, not on depot expression.
- **Weakened:** the PIK3CG result. Lipedema +0.40 (p=0.0007); controls +0.17 (p=0.59). The
  difference is in the right direction but the control n is 4 and this cannot be called
  disease-specific.
- **Unaffected:** the methodological point that depot pairing is a powerful design. It is — but
  **only with a control arm.** Used alone it recovers depot identity, which is exactly the trap this
  document fell into.
- **Reinforced:** the point in [11](../knowledge-base/11-open-questions-and-gaps.md) that the missing
  comparator is what breaks lipedema research. I reproduced that failure mode in one afternoon on
  my own analysis.

### One caveat on the refutation itself

The control samples are **cultured adipose-derived stem cells**, while the lipedema samples are
**whole adipose tissue** — different cell composition and different platform, so absolute magnitudes
are not strictly comparable. This does not rescue the finding. If anything it strengthens the
refutation: the depot signature reproduces even in cultured precursor cells, which is the signature
of **intrinsic positional identity** rather than of a disease state. A whole-tissue control cohort
would settle it definitively and is listed in
[15 §1a](../knowledge-base/15-what-i-need-from-you.md) as a priority. *(Done 1 January 2027: whole-tissue
controls [confirm the retraction](whole-tissue-control.md).)*

### The residual: genes where the depot effect does differ

After subtracting the control depot effect, a short candidate list remains — genes significant in
lipedema whose depot effect is absent or opposite in controls. Full table in
`lipedema_vs_control_depot_effect.csv`. The largest residuals:

> ⚠️ **This residual list is retired.** See [the composition test](control-tests-and-retractions.md#2-does-anything-survive-as-lipedema-specific-almost-certainly-not--and-i-can-show-why):
> PRG4 correlates at r = +0.84 with the myeloid composition shift and HS3ST2 at +0.58. Both are
> artefacts of comparing whole tissue against isolated adipocytes.

| Gene | Lipedema log2FC | Control log2FC | Interaction | What it is |
|---|---|---|---|---|
| **PRG4** | +1.64 | +0.18 | **+1.46** | Proteoglycan 4 / lubricin — boundary lubricant, also anti-fibrotic |
| **CA12** | +0.91 | −0.17 | +1.08 | Carbonic anhydrase 12 — pH/ion handling |
| **ANGPTL8** | +1.65 | +0.62 | +1.03 | Lipoprotein lipase inhibitor; lipid partitioning |
| **HS3ST2** | +1.09 | +0.22 | +0.86 | Heparan sulfate 3-O-sulfotransferase — **GAG/sodium handling** |
| **SPON2** | +0.59 | −0.28 | +0.88 | Spondin-2, matrix and innate immunity |
| **CRLF1** | +0.69 | +0.04 | +0.65 | Cytokine receptor-like factor 1 |
| **COL5A1** | +0.28 | −0.34 | +0.62 | Collagen V — fibrillogenesis; **mutated in classical EDS** |
| **CD180** | +0.81 | +0.08 | +0.73 | TLR-family innate immune receptor |

**Treat this as a hypothesis list, not a result.** With 4 control donors of a different cell type,
it is underpowered and confounded. Two things in it are worth noting anyway: **HS3ST2** keeps the
glycosaminoglycan/sodium thread alive, and **COL5A1** is the classical Ehlers–Danlos gene, which
touches the hypermobility convergence in
[06](../knowledge-base/06-comorbidities-and-metabolic-phenotype.md#hypermobility-and-connective-tissue).

---

## ⚠️ The caveat that governs every number below

**GSE274137 contains no control women.** It compares two depots within lipedema patients, but it
cannot compare *that depot difference* against the depot difference in women without lipedema.
Gluteofemoral and abdominal fat differ substantially in **everyone** — in HOX positional identity,
in aromatase expression, in adrenoceptor profile, in lipolytic behaviour.

So these results establish **what is true of the affected depot in lipedema**. They do **not**, on
their own, establish what is *specific* to lipedema. Separating the two requires paired
femoral/abdominal transcriptomes from non-lipedema women, which is **the single most valuable
dataset this project does not have** (see
[15 — What I need from you](../knowledge-base/15-what-i-need-from-you.md)).

Read everything below as *"present and co-localised in the diseased depot"*, not *"caused by
lipedema"*.

---

## 1. The estrogen engine is switched on in the affected depot

> 🛑 **This section is retracted. Do not read it as a live result.** Every gene in
> it moves the same way in women without lipedema: aromatase (CYP19A1) is
> significantly raised in gluteofemoral fat in the ten control women too
> (+0.68, p = 0.004), and the estrogen-response gene GREB1 has a *larger* gradient
> in controls (+1.24) than in lipedema (+0.78). The numbers below are a
> description of normal leg-fat biology, not of lipedema. See
> [the control tests](control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no).
> The intracrine-estrogen hypothesis itself is untouched — it is still plausible
> and still untested — but it has to be tested on tissue steroid concentrations
> against matched controls, not on depot expression.

| Gene | log2FC pre | p pre | log2FC post | p post | What it is |
|---|---|---|---|---|---|
| **CYP19A1** | **+1.13** | **<0.0001** | **+1.23** | **0.0038** | **Aromatase** — converts androgens to estrogens |
| **GREB1** | +0.78 | 0.018 | **+1.06** | **0.0005** | **Canonical estrogen-response gene** — a readout of ER signalling output |
| ESR1 | −0.43 | 0.053 | −0.42 | 0.026 | Estrogen receptor α — downregulated |
| HSD17B1 | −0.52 | 0.0028 | −0.13 | 0.25 | Estrone → estradiol |
| PGR | −0.26 | 0.052 | −0.37 | 0.071 | Progesterone receptor |

Aromatase transcript is **~2.2-fold higher** in the affected depot, and it holds after weight loss.
Critically, **GREB1 moves in the same direction** — so this is not just enzyme expression, it is
**estrogen signalling output**. ESR1 and PGR fall, which is the expected receptor downregulation
under chronic ligand excess.

~~**This is the first direct transcriptional support for the intracrine local-hyperestrogenism model**
in [05 §5.2](../knowledge-base/05-hormones.md#52-the-intracrine--local-hyperestrogenism-model), a model
that chapter describes as never having been tested directly. It was testable in public data all
along.~~ **Withdrawn.** It was not support for the model: the same gradient is
present in control women, and on GREB1 it is larger in them. The paragraph is
struck through rather than deleted so the mistake stays on the record.

**But:** aromatase is known to be higher in gluteofemoral than abdominal fat in healthy women too.
The question this cannot answer is whether the *gradient* is steeper in lipedema. That needs
controls, and it is answerable with ~20 control biopsies.

HSD17B1 moving **down** rather than up is a genuine mismatch with the published model, which
predicts it up. Worth noting honestly.

## 2. PI3Kγ — the one druggable target with an ex-vivo reversal — is elevated in the affected depot

> ⚠️ **Not disease-specific.** The ten control women give PIK3CG +0.27 (p = 0.136)
> against +0.40 here, so the elevation is in line with normal gluteofemoral fat and
> this is not independent corroboration of the target
> ([the control tests](control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
> PI3Kγ still rests on the ex-vivo reversal in Wolf 2022, which this does not touch.

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| **PIK3CG** | **+0.40** | **0.0007** | **+0.44** | **0.035** |

PI3Kγ is the target of eganelisib/IPI-549, the only compound that has ever reversed a lipedema
cellular phenotype (Wolf S et al., *Front Immunol* 2022, PMID 36605202 — M2→M1 repolarisation and
normalised adipogenic lipid accumulation). **Its transcript is selectively raised in the diseased
depot of the same patients, in vivo.** That is independent human corroboration of the target, from a
different cohort, by a different method, and it was sitting unanalysed.

## 3. Total macrophage content rises — which dissolves the M1-vs-M2 contradiction

> 🛑 **Retracted as a lipedema finding.** In the ten control women every marker
> below moves the same way, and the canonical "M2" markers move *further*:
> CD163 +0.83 (p = 0.018) against +0.41 here, MRC1 +0.62 against +0.41,
> CSF1R +0.53 against +0.25, ITGAX +0.74 against +0.92, TREM2 +0.52, MARCO +0.51.
> Macrophage content rises in gluteofemoral fat in women without lipedema too
> ([the control tests](control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
> The methodological point — that the marker panel a study picks decides whether it
> reports "M1" or "M2" — stands on its own logic, not on this data.

| Gene | log2FC pre | p pre | log2FC post | p post | Conventional label |
|---|---|---|---|---|---|
| TREM2 | +0.78 | 0.014 | **+1.33** | 0.0035 | lipid-associated macrophage |
| **MARCO** | +0.75 | 0.018 | **+1.07** | **<0.0001** | scavenger |
| **ITGAX** (CD11c) | **+0.92** | 0.0089 | +1.05 | 0.029 | **"M1-like"** |
| **CD163** | +0.41 | 0.030 | +0.49 | 0.0065 | **"M2-like"** |
| **MRC1** (CD206) | +0.41 | 0.014 | +0.46 | 0.0025 | **"M2-like"** |
| CD74 | +0.27 | 0.044 | +0.46 | 0.0013 | MIF receptor |
| CSF1R | +0.25 | 0.074 | +0.33 | 0.0006 | pan-macrophage |
| NOS2 | −0.28 | 0.049 | −0.58 | 0.035 | "M1" effector |

**"M1" and "M2" markers rise together.** ITGAX (CD11c, the canonical M1 marker) and CD163/MRC1
(the canonical M2 markers) are *both* up; the pan-macrophage marker CSF1R is up; and NOS2 is *down*.

This is the most economical explanation of
[contradiction 1](../knowledge-base/11-open-questions-and-gaps.md#112-the-four-direct-contradictions):
**total macrophage content increases in the affected depot, and whichever marker panel a study
chooses determines whether it reports "M1" or "M2".** Wolf 2022 and Cifarelli 2025 may both be
right about their markers and both wrong about the dichotomy. The M1/M2 framework is probably the
wrong instrument for this disease — the TREM2 signal (the strongest single macrophage hit
post-weight-loss) points instead at **lipid-associated macrophages**, a population the lipedema
literature has essentially not discussed.

CD74 up also corroborates the MIF/CD74 finding (Vasella M et al., *Metabolites* 2023, PMID 37887430)
in a second cohort.

## 4. A fibrotic and glycosaminoglycan-remodelling program

> ⚠️ **Partly survives the control test, partly not.** The three
> glycosaminoglycan enzymes are the only part of this analysis that is not simply
> depot biology: in the ten control women HPSE is +0.19 (p = 0.28), HAS2 +0.03
> (p = 0.91) and HS3ST2 +0.09 (p = 0.58), against +0.60, +0.51 and +1.09 here.
> **CCN2 is not** — controls give +0.64, so the core pro-fibrotic effector is
> leg-fat biology. And HS3ST2 fails a second test: its per-patient depot shift
> correlates at r = +0.58 with the myeloid composition shift
> ([the composition test](control-tests-and-retractions.md#2-does-anything-survive-as-lipedema-specific-almost-certainly-not--and-i-can-show-why)),
> so part of what looks like GAG remodelling is cases containing immune cells the
> control adipocyte preparation does not. Read the sodium bridge below as a
> hypothesis worth testing on matched whole tissue, not as an established result.

| Gene | log2FC pre | p pre | log2FC post | p post | Note |
|---|---|---|---|---|---|
| **CCN2** (CTGF) | **+0.99** | 0.0017 | **+1.05** | **0.0002** | Core pro-fibrotic effector |
| **HPSE** (heparanase) | +0.60 | 0.0024 | **+0.99** | **<0.0001** | **Degrades heparan sulfate** |
| HAS2 | +0.51 | 0.016 | +0.52 | 0.040 | Hyaluronan synthase |
| HS3ST2 | +1.09 | — | — | — | Heparan sulfate 3-O-sulfotransferase (top-30 hit) |
| TGFB1 | +0.36 | 0.069 | +0.36 | 0.0050 | |
| ACTA2 | +0.23 | 0.070 | +0.29 | 0.032 | Myofibroblast |
| COL3A1, COL6A3, COL4A4 | +0.15…+1.05 | <0.05 | — | — | |

**The glycosaminoglycan signal is the interesting one.** Skin and adipose sodium is stored bound to
sulfated glycosaminoglycans. Lipedema's best-replicated quantitative abnormality is **elevated
tissue sodium that correlates with pain (ρ=0.55) and stage (ρ=0.82)**
([03 §3.4](../knowledge-base/03-pathophysiology.md#34-extracellular-matrix-fibrosis-and-tissue-sodium)).
Here, three GAG-handling enzymes (HPSE, HAS2, HS3ST2) are coordinately raised in exactly the depot
where the sodium accumulates.

**That is a mechanistic bridge between the transcriptome and the imaging phenotype, and nobody has
drawn it.** It is also the first concrete reason to think dietary sodium restriction
([10 §10.4](../knowledge-base/10-clinical-trials.md#104-the-trials-that-should-exist-and-do-not)) has a
molecular rationale rather than just an empirical one.

Against the naive version of that hypothesis: **NFAT5/TonEBP, the canonical tonicity-sensing
transcription factor, is slightly *down*** (−0.09, p=0.026; −0.20, p=0.007). So if sodium is driving
macrophage activation here, it is not through the textbook TonEBP route. Worth knowing before
designing the experiment.

## 5. The lymphatic/VEGF-C axis, replicated

> 🛑 **Retracted as a lipedema finding.** The control women give VEGFC −0.72
> (p = 0.005) against −0.66 here and FLT4 −0.52 against −0.50 — identical to two
> decimal places, with LYVE1 +0.43 and PDPN +0.41 also up in them
> ([the control tests](control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
> Lower tissue VEGF-C with more lymphatic endothelium is normal gluteofemoral fat.
> It does not sharpen the serum-versus-tissue VEGF-C contradiction, because the
> tissue side of that contradiction is not specific to the disease.

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| **VEGFC** | **−0.66** | **0.0002** | −0.40 | 0.0068 |
| **FLT4** (VEGFR3) | −0.50 | 0.018 | −0.39 | 0.015 |
| LYVE1 | +0.60 | 0.0057 | +0.57 | 0.0021 |
| PDPN | +0.68 | 0.0033 | +0.12 | 0.69 |

VEGFC and its receptor FLT4 are **lower** in the affected depot while lymphatic endothelial markers
LYVE1 and PDPN are **higher** — i.e. more lymphatic endothelium with less VEGF-C signalling
capacity. This is the same cohort as Cifarelli 2025, so it is not independent of that paper, but it
sharpens
[contradiction 4](../knowledge-base/11-open-questions-and-gaps.md#112-the-four-direct-contradictions)
(serum VEGF-C up, tissue VEGF-C down) into something concrete: the deficit is in *local* VEGF-C
signalling, in the depot that is diseased.

## 6. AKR1C genes — direction recorded, question still open

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| AKR1C1 | +0.29 | 0.040 | +0.41 | 0.0036 |
| AKR1C2 | +0.23 | 0.063 | **+0.42** | **0.0005** |
| AKR1C3 | +0.20 | 0.20 | +0.30 | 0.025 |

All three are modestly **up** in the affected depot. This neither confirms nor refutes the
loss-of-function variant hypothesis in
[04 §4.3](../knowledge-base/04-genetics.md#43-the-akr1c-candidate-genes--and-a-serious-conflict-of-interest)
— transcript level says nothing about variant function — but it does mean the locus is
transcriptionally active and depot-differential, which makes independent replication more worth
doing, not less.

> 🛑 **The depot-differential part is retracted.** The control women match to two
> decimal places: AKR1C1 +0.26 against +0.29, AKR1C2 +0.23 against +0.23,
> AKR1C3 +0.23 against +0.20
> ([the control tests](control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
> The locus is depot-differential in any woman, so this says nothing either way
> about the variant hypothesis — which remains open on its own evidence.

## 7. Other notable hits

> ⚠️ **Control contrast for this list.** SCN7A −0.61, PLA2G2A +1.18 (p = 0.013),
> PLIN1 −0.24, and the Wnt modulators SFRP1 −1.05, DKK2 −1.31, RSPO3 −1.39 all move
> the same way in the ten control women, so they are depot biology like ADRB1 and the
> HOX code. SCUBE1 is the one hit here with no control signal at all (0.00).
> TRPV4 was not measurable in the control dataset, so it is untested either way.

- **SCN7A is DOWN** (−0.70, p=0.009; −0.83, p=0.012) in the affected depot. Streubel MK et al.
  (*Plast Reconstr Surg Glob Open* 2024, PMID 39525887) reported SCN7A among upregulated genes in
  lipedema SAT. ~~**Direct conflict**~~ — **not a conflict about lipedema.** SCN7A is
  −0.61 in control women too, so this is the leg-fat gradient; a disagreement with
  Streubel would have to be settled on case-versus-control tissue, not on depot.
- **TRPV4 up** at baseline (+0.38, p=0.0025) — the lymphatic-muscle mechanosensor from
  [07 §7.2](../knowledge-base/07-models-and-experimental-systems.md#72-borrowed-mouse-evidence-not-lipedema-models),
  previously supported only by a preprint in non-lipedema tissue.
- **PLIN1 down** (−0.21, p=0.0003) and **PPARG down post** (−0.24, p=0.0002) — both are genes in
  which the 305-gene panel study reported variants (PMID 35207755).
- **SCUBE1 up** (+1.94, top-30 hit) — a platelet/endothelial secreted protein, converging with the
  plasma exosomal PF4/CXCL4 finding (PMID 32525843).
- **PLA2G2A up** (+1.75) — secreted inflammatory phospholipase.
- **ADRB1 down** (−1.10) and the HOX/TBX positional code shifted as expected — these are the
  normal gluteofemoral signature and serve as a **positive control that the analysis is working**.
- **Wnt modulators down**: SFRP1, DKK2, RSPO3 (−1.14 to −1.24). RSPO3 is an established
  body-fat-distribution GWAS locus.

---

## What this changes

**Read the retraction at the top first.** With the control comparison applied:

1. **The estrogen finding is withdrawn.** Aromatase and estrogen-response genes are elevated in
   gluteofemoral fat in control women to the same degree. The intracrine hypothesis is still
   untested, and depot expression is the wrong instrument to test it with.
2. **The M1/M2 reconciliation is withdrawn as a lipedema finding** — macrophage markers also track
   depot in controls. The underlying methodological point (marker panels decide the answer) stands
   on its own logic, not on this data.
3. **PI3Kγ is weakened but not dead** — the right direction, underpowered controls.
4. **What survives is a short residual candidate list** (PRG4, CA12, ANGPTL8, HS3ST2, SPON2, CRLF1,
   COL5A1, CD180) that is explicitly a hypothesis list, not a result.
5. **The real finding is methodological, and it is worth more than the retracted one.** A
   depot-paired design without a control arm recovers positional identity, not disease. Published
   lipedema studies that compare depots within patients and attribute the difference to lipedema are
   making this error. **That is now a documented, quantified failure mode (r = 0.929), demonstrated
   on my own analysis.**

**What would make a depot-paired analysis decisive: whole-tissue paired femoral/abdominal
transcriptomes from women without lipedema.** GSE193812 is cultured stem cells and n=4; a matched
whole-tissue control cohort is still the missing piece.

> **Corrected 1 January 2027.** That cohort was already public, in PRJNA940039. In matched whole
> tissue, control women reproduce this depot effect at r = 0.72 and the glycosaminoglycan genes of
> §4 show no lipedema-specific gradient. **The retraction stands**
> ([results](whole-tissue-control.md)).
