# Findings and conclusions

What we concluded, what we retracted, and what is still open. Every claim links to
the analysis that produced it and the code that can reproduce it.

**Read the retractions first.** They are the most transferable thing here.

For the whole project in a single narrative document — the field, these analyses in
full technical detail, what we concluded, and the experiment we want to run — see
[SYNTHESIS.md](../SYNTHESIS.md).

---

## The analyses

| Analysis | Verdict | Code | Tables |
|---|---|---|---|
| [Stage-stratified LIPLEG](lipleg-by-stage.md) | **Stands.** The only test of whether operating earlier is better | [`methods/lipleg-stage`](../methods/lipleg-stage/) | — |
| [Control tests and retractions](control-tests-and-retractions.md) | **Three negative results, two of them against our own earlier claims** | [`methods/depot-paired`](../methods/depot-paired/), [`methods/composition-test`](../methods/composition-test/), [`methods/morgan-cross`](../methods/morgan-cross/) | [`depot-paired`](../data-processed/depot-paired/), [`composition-test`](../data-processed/composition-test/), [`morgan-cross`](../data-processed/morgan-cross/) |
| [Depot-paired expression](depot-paired-expression.md) | **Largely refuted by the above.** Kept for the failure mode it documents | [`methods/depot-paired`](../methods/depot-paired/) | [`depot-paired`](../data-processed/depot-paired/) |
| [The whole-tissue control cohort](whole-tissue-control.md) | **Negative, and it corrects us.** Control women in matched tissue were public all along. No lipedema-specific gene survives; the retraction is confirmed. The dataset has blood and mouse-RNA problems, and the "OXPHOS down" study had no site-matched controls | [`methods/whole-tissue-control`](../methods/whole-tissue-control/) | [`whole-tissue-control`](../data-processed/whole-tissue-control/) |
| [The methylation signature and body site](methylation-body-site.md) | **Confounded, and the AKT1 finding is weak.** Where normal gluteal and abdominal fat differ, the published lipedema signature almost always points the same way, but most of its sites are not explained by that. At AKT1 the study's controls are unusual, not its lipedema samples | [`methods/methylation-body-site`](../methods/methylation-body-site/) | [`methylation-body-site`](../data-processed/methylation-body-site/) |
| [Metabolic model, no floor](metabolic-model.md) | **Zero of eight predictions survive** | [`methods/metabolic-model`](../methods/metabolic-model/) | [`metabolic-model`](../data-processed/metabolic-model/) |
| [Metabolic model, original E-Flux](metabolic-model-superseded-eflux.md) | **Superseded.** Kept so the parameter problem is documented | same | same |
| [Drug repurposing](drug-repurposing.md) | **One productive panel of four** | [`methods/repurposing`](../methods/repurposing/) | [`repurposing`](../data-processed/repurposing/) |
| [Targeting the fibrotic matrix](targeting-the-fibrotic-matrix.md) | **No usable address exists**, on three independent tests. The leg-fat gradient is HOX genes; the surface candidate died under composition correction; no survivor is leg-restricted body-wide; and there is no matrix programme | [`methods/depot-surfaceome`](../methods/depot-surfaceome/) | [`depot-surfaceome`](../data-processed/depot-surfaceome/) |
| [Why current treatments help](why-current-treatments-help.md) | **One real bridge: sodium.** Hands-on therapy went with lower tissue sodium in two small lipedema studies, significantly in one; nothing in conservative care has been shown to change fibrosis or macrophages, and its claim that vibration had zero lipedema evidence is corrected in the whole-body vibration row below | [`methods/conservative-coverage`](../methods/conservative-coverage/) | [`conservative-coverage`](../data-processed/conservative-coverage/) |
| [Compression therapy](compression-therapy.md) | **Helps symptoms, not shown to touch the fat.** Seven small randomised trials in lipedema; only two, 30 women, compare garments with none. In the largest pump trial the symptom benefit survives a comparison between groups and the reported fat loss does not | [`methods/compression`](../methods/compression/) | [`compression`](../data-processed/compression/) |
| [Whole-body vibration](whole-body-vibration.md) | **Weak and mixed.** Two small randomised lipedema trials, no sham or untreated group: less pain in one, no volume reduction in that trial, no evidence of fat loss. Corrects our earlier claim of zero studies | [`methods/conservative-coverage`](../methods/conservative-coverage/) | [`conservative-coverage`](../data-processed/conservative-coverage/) |
| [Does diet help lipedema?](diet-in-lipedema.md) | **Modestly, for pain, in the short term.** The legs do shrink with weight loss, with no significant difference from women without lipedema, and stay disproportionate. One randomised trial found about one point less pain on low-carbohydrate. No diet has been shown to change the tissue | [`methods/diet-limb-response`](../methods/diet-limb-response/) | [`diet-limb-response`](../data-processed/diet-limb-response/) |
| [The sodium observation, examined](the-sodium-observation.md) | **The case–control elevation stands; the therapy effect does not yet.** The MLD change is smaller than the only published reproducibility limit for skin sodium, the TonEBP→VEGF-C axis is a mouse chain with human fragments, and sodium has never been measured chemically in lipedema tissue | [`methods/sodium-handling`](../methods/sodium-handling/) | [`sodium-handling`](../data-processed/sodium-handling/) |
| [Hashimoto's, hypothyroidism and lipedema](thyroid-and-lipedema.md) | **Unproven as a specific link.** Recorded hypothyroidism is about twice as common as in women generally, but no matched antibody study exists, and the myxedema mechanism does not fit | [`methods/thyroid`](../methods/thyroid/) | [`thyroid`](../data-processed/thyroid/) |
| [GLP-1 and GLP-1/GIP drugs](glp1-drugs-and-lipedema.md) | **Untested as a lipedema treatment.** People lose weight and some leg fat and report less pain, but no treatment study has a control group and none has looked at the tissue. RNA for the GLP-1 receptor is barely detectable in this fat; RNA for the GIP receptor is present | [`methods/incretin-receptors`](../methods/incretin-receptors/) | [`incretin-receptors`](../data-processed/incretin-receptors/) |

---

## 1. What is established

### Operating earlier does not make surgery work better — but it leaves patients better off

LIPLEG stratified randomisation by lipoedema stage and was powered within each of
stages I, II and III, which makes it the only dataset that can speak to the timing
question. Two findings that are routinely conflated:

- **The treatment effect does not vary by stage.** Odds ratios 20.0 / 37.2 / 25.5;
  Woolf homogeneity test **p = 0.770**; response rates 68 / 73 / 65%, χ² p = 0.484.
  The pain *reduction* is near-constant at **−3.87 / −3.69 / −3.67 points across
  stages I–III** (MMRM −3.76 / −3.68 / −3.41).
- **Where patients end up does vary.** Residual pain **1.8/10 in stage I versus
  3.1/10 in stage III**, because stage I starts at 5.5 and stage III at 6.8.
  Stage III needed all four liposuctions far more often — **OR 4.4 (2.1–9.4),
  Fisher p = 6.6×10⁻⁵** — with **+4.8 L** more cumulative aspirate over a course
  three weeks longer.

**This is an arithmetic case for early surgery, not a biological one**, and it is
not evidence of disease modification: LIPLEG randomised treatment *within* stage,
not timing. Only **NCT05284266** can test that.
→ [lipleg-by-stage.md](lipleg-by-stage.md)

### A failure mode that much of the field shares

Comparing affected to spared adipose *within* lipedema patients, without running
the same comparison in women who do not have lipedema, largely measures **normal
gluteofemoral fat biology**. We established this by doing it wrong ourselves and
then testing it.
→ [control-tests-and-retractions.md](control-tests-and-retractions.md)

### The public molecular footprint of lipedema is nearly exhausted

Two GEO series (GSE274137, 34 samples; GSE138579, 12), four other sequencing projects
(PRJNA940039, 36 runs; PRJEB57984, 10; PRJEB94074, 8; PRJNA946154, 6) and one PRIDE
proteomics deposit. That is the whole public molecular record we can find of a disease
affecting an estimated 10% of women. **That scarcity is itself a finding.** *(Corrected
1 January 2027: this section had missed three of the projects, and had not noticed that
PRJNA940039 contains control women. It also missed the DNA-methylation half of the Santella study,
E-MTAB-15365, which is in ArrayExpress and [now analysed](methylation-body-site.md).)*
→ [whole-tissue-control.md](whole-tissue-control.md)

### Positional identity in leg fat is real, reproducible — and undruggable

Asking the retracted depot analysis the opposite question — where do lipedema and
control women *agree* — gives **109 concordant depot markers, 29 of them
leg-enriched**, of which **10 are myeloid markers and so probably sample
composition**. The largest reproducible leg enrichment in the transcriptome is
**2.9-fold**. Tightened to FDR in both cohorts, **eight genes survive and every
one is a HOX or zinc-finger transcription factor.** Deconvolving the samples
against the Emont human adipose atlas and re-fitting with composition as a
covariate leaves **18 of the 29**: the myeloid-flagged genes attenuate by a median
**49%** while the rest do not attenuate at all, and **CD248/endosialin — the only
cell-surface candidate — falls from p = 0.0002 to p = 0.065 and is retired.**
Two further tests were then run because each could have overturned the result. A
**set-level test over all 1,021 NABA matrisome genes** finds the core matrisome
flat (p = 0.95); the only shift is in matrisome-*associated* genes, it is larger
in women without lipedema, and it dies under composition correction. A **GTEx
cross-tissue audit** finds that **not one of the 18 survivors ranks first in leg
fat across 54 tissues** — every one is more abundant somewhere else in the body,
against ADIPOQ at 4,664× the median tissue as a calibrator. GTEx also
independently confirms the deconvolution: the genes it flagged as myeloid are the
ones GTEx puts highest in whole blood and spleen. The same HOXA/HOXC code
distinguishes leg muscles from one another (Abbassi-Daloii, *eLife* 2023,
PMID 36744868). **There is no leg-restricted surface protein to aim a drug at**,
and the one stromal antigen with a mature targeting toolbox, FAP, is flat
(log2FC −0.12, FDR 0.63) and barely expressed in this tissue.
→ [targeting-the-fibrotic-matrix.md](targeting-the-fibrotic-matrix.md)

---

## 2. What we refuted, including our own work

### Our depot expression signature — retracted

Our original headline was aromatase (CYP19A1) up 2.2×, GREB1 up and ESR1 down in
the affected depot, read as local estrogen excess.

**It did not survive controls.** Against ten women without lipedema
(GSE143448, isolated adipocytes), the control depot contrast correlates with the
lipedema one at **r = 0.915** with **90% directional agreement** (95.5% once a
flagged weak sample pair is dropped). Aromatase is significantly raised in
gluteofemoral fat **in controls too** (+0.68, p = 0.004), and **GREB1 — the
estrogen-response readout — has a *larger* gradient in controls (+1.23) than in
lipedema (+0.78)**. AKR1C1 and AKR1C2 match controls to within 0.03 log2.

**Aromatase is higher in gluteofemoral fat in everyone.** The intracrine-estrogen
hypothesis is unchanged in standing — still plausible, still untested — but it has
to be tested on **tissue steroid concentrations against matched controls**.

### Our residual candidate gene list — retired as an artefact

After the retraction a short list survived, topped by **PRG4 (interaction +1.41),
HS3ST2 (+1.00) and COL4A4 (+0.87)**.
**30 of 40 candidates correlate at |r| > 0.5 with a non-adipocyte cell-composition
shift**; 19 of 40 with myeloid content alone. PRG4 is r = +0.84 with myeloid
markers. The list measures what cells are in the sample, not what the disease does.

### The Morgan 469-gene family list — no enrichment

291 of 469 genes were measurable. 14 (4.8%) were depot-differential against a
background of 3.3% — **Fisher OR 1.49, p = 0.181**. High-impact variants only:
3 of 44, OR 2.14, p = 0.178. Ten of the 14 show the same effect in controls.

### All eight predictions of our own metabolic model

The first model needed a hand-tuned floor to stay solvable, and that floor sat
directly on the disputed OXPHOS pathway. Rebuilt by extraction instead of
bound-scaling, with no floor: the two depots' networks are **96% identical**
(Jaccard 0.96), biomass flux matches to **thirteen decimal places**, and **not one
of the eight predictions survives** — including the three that survived the floor
sweep. → [metabolic-model.md](metabolic-model.md)

### The Src-inhibitor hypothesis in the drug screen

Src phosphorylates VE-cadherin, so Src inhibitors should protect the endothelial
barrier. Saracatinib is strongly anti-fibrotic in adipose stem cells
(selectivity +4.71) but scores **−0.20 in endothelium**; bosutinib and ponatinib
are also negative. **There is no convergence.** Recorded because it was the most
attractive story available and the data does not support it.

---

## 3. What is open, and what would settle it

| Question | What would settle it | Status |
|---|---|---|
| **Is early intervention disease-modifying?** | A trial that randomises **timing** and follows for years | **NCT05284266** is the only one positioned to. On this analysis it is the most important lipedema trial running |
| **Does affected fat make its own estrogen?** | **Tissue steroid concentrations** vs matched controls — mass spectrometry, not expression | Untested. Our expression attempt failed and is retracted above |
| **Is OXPHOS up or down?** | **Respirometry** (Seahorse or Oroboros) on paired depot biopsies | **Not resolvable from expression data**, and the published contradiction is mostly one of wording: the abstract that says "down" comes with a gene table, and public reads, that show OXPHOS *up*, against breast and belly control fat ([§4](whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)) |
| **Does anything reduce adipose fibrosis?** | A 3D spheroid assay with hydroxyproline and a viability co-readout | Specified and costed: ~$8,300 consumables, $30k–75k to have run. [17](../knowledge-base/17-what-the-experiment-costs.md) |
| **Is the macrophage phenotype M1 or M2?** | One stage × depot immunophenotyping study | Contradiction 1 in [11](../knowledge-base/11-open-questions-and-gaps.md); probably dissolves once stage is specified |
| **Does the matrix contain a lipedema-specific protein?** | **ECM mass spectrometry, lipedema vs non-diseased** | Funded and running: Huang (Stanford) & Bunnell (UNTHSC), Lipedema Foundation LF5522. No results yet. The single study most likely to change [targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md) |
| **Is α2δ-1 (CACNA2D1) relevant to lipedema pain?** | Correlate CACNA2D1 against the existing sodium-MRI pain cohorts; a gabapentinoid arm in any pain trial | **Untouched.** Leg-enriched ~2-fold in both cohorts, abundantly expressed, and absent from the entire lipedema literature |
| **Do ASCs have raised or reduced adipogenic capacity?** | A multi-site protocol standardisation exercise | Three papers, three answers. Protocol heterogeneity, not biology |

---

## 4. Methodological conclusions worth carrying elsewhere

1. **GTEx's "Adipose — Subcutaneous" is leg fat**, sampled beneath a skin sample
   taken 2 cm below the patella, and "Muscle — Skeletal" is gastrocnemius. GTEx
   can therefore test whether a gene is restricted to the leg within the body,
   and can **not** be used for a leg-versus-abdomen or leg-versus-arm contrast.
   Worth knowing before anyone reaches for it as a control depot.
2. **Always run the control depot comparison.** Public paired-depot data from women
   without lipedema already exists free in GEO (GSE143448, GSE193812 and five
   others). `methods/depot-paired/control_comparison_v2.py` is the gate, and it
   should be run before anyone believes a depot signature — including ours.
3. **Check cell-composition confounding before interpreting bulk tissue.** A gene
   that tracks myeloid content is telling you about sample composition.
4. **Future trials should use residual pain, not pain reduction.** Reduction is a
   near-constant 3.7 points regardless of stage, so it is blind to exactly the
   effect that matters.
5. **A contextualised metabolic model that needs a hand-tuned parameter to stay
   solvable is telling you something.** Ours was propping up the one pathway in
   dispute. Removing it removed the result.
6. **Control for cytotoxicity before ranking compounds by a transcriptional panel.**
   Protein-synthesis inhibitors push everything down, so any "reduce collagen"
   screen ranks poisons first. Ours did, until it was fixed.
