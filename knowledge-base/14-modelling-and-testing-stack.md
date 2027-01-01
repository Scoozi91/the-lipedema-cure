# 14 — Modelling and Testing Stack

How we test things, given that **no animal model of lipedema exists**
([07](07-models-and-experimental-systems.md)). Organised by what needs no permission, what needs
cells, and what needs people — and then the question of whether building an animal model is itself
a route.

> **Corrected December 2026.** This chapter was written before the control tests. Its original
> opening cited the depot-paired analysis "recovering a 2.2-fold aromatase elevation in the
> affected depot" as a direct test of the estrogen hypothesis. **That result has been retracted**:
> against ten women without lipedema the same depot contrast correlates at *r* = 0.915 with 90%
> directional agreement, and aromatase is significantly raised in gluteofemoral fat in controls too
> ([control tests](../findings/control-tests-and-retractions.md)). Three other things below were
> also superseded and are marked inline: the $400k control cohort (the data was already free in
> GEO), the LINCS/CMap item (the screen was run, but **not** as signature reversal), and the
> depot-paired row in the Tier 0 diagram.

The short version: **more is testable right now than the field behaves as though it is** — the
depot-paired analysis in [the depot analysis](../findings/depot-paired-expression.md) was run on
public data in an afternoon, at no cost. What it taught us is in the correction above: the design
needs control women, and without them it measures normal gluteofemoral fat biology.

---

## Tier 0 — In silico, right now, no permission needed

### What exists publicly

| Resource | Content | Status |
|---|---|---|
| **GSE274137** | **34 RNA-seq samples, 9 lipedema women, paired abdominal + femoral SAT, pre/post 9% weight loss** | ✅ **Downloaded and analysed — see [analysis](../findings/depot-paired-expression.md)** |
| **GSE138579** | 12 samples: miRNA from lipedema SVF supernatants, small EVs and conditioned medium (Priglinger 2020, PMID 32350368) | ✅ Reachable, not yet analysed |
| **PXD058489** | Proteomics, Orbitrap Fusion Lumos — *"Defining lipedema's molecular hallmarks by multi-omics"* (Straub 2025, PMID 40097137) | ✅ Reachable via PRIDE, COMPLETE submission |
| **PRJNA940039** | **36 SRA runs** — sequencing arm of the same multi-omics study, **including 7 control women, 6 with both depots** | ✅ **Analysed — see [results](../findings/whole-tissue-control.md)**, including its blood and mouse-RNA problems |
| **PRJEB94074** | 8 adipose RNA-seq samples, 4 v 4 (Santella 2026, PMID 41580786) | ✅ Analysed, same page. Controls are not from the leg |
| **PRJNA946154** | 6 cultured stem-cell RNA-seq samples, 3 v 3 | ✅ Hotspot scan only, same page |
| **PRJEB57984** | 10 CD11b⁺ immune-cell RNA-seq samples, 5 v 5 (Wolf 2022, PMID 36605202) | Reachable, too small to re-test |
| GWAS Catalog | Klimentidis 2023 (PMID 36385154), Grigoriadis 2022 (PMID 36227936) | ⚠️ Summary statistics may need an author request |
| GTEx | Reference adipose expression (subcutaneous, visceral) | ✅ Open summary data; ⚠️ protected individual-level data needs an application |
| ClinicalTrials.gov | All 93 lipedema studies | ✅ In repo: [`literature/clinicaltrials-lipedema.csv`](../literature/clinicaltrials-lipedema.csv) |
| PubMed | 810-record corpus | ✅ In repo: `literature/pubmed-corpus.json` |

**That is the entire public molecular data footprint of this disease that we can find: two GEO series, one
proteomics submission, four other sequencing projects.** For comparison, a single common cancer has thousands. The
scarcity is itself the finding.

### What can be done with it immediately

1. ✅ **Depot-paired differential expression** — done. 530 genes at FDR<0.05. **Its headline
   finding was then retracted against control women, and the residual candidate list retired as a
   cell-composition artefact** ([control tests](../findings/control-tests-and-retractions.md)).
2. **Re-analyse the Straub proteomics (PXD058489) against the Santella methylation and the GEO
   transcriptome**, stage-stratified. This directly tests the
   [metabolic trajectory hypothesis](11-open-questions-and-gaps.md#112-the-four-direct-contradictions)
   — early OXPHOS up, late OXPHOS collapse — which is the single reconciliation that would dissolve
   three of the field's four contradictions. ~~**Nothing stands in the way of doing this now.**~~
   **Corrected 1 January 2027:** two things do. The proteomics record does not say which file is which
   woman or stage, and Santella's controls are not site-matched. The late "collapse" half of the hypothesis has
   also lost its evidence ([details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)).
3. **Deconvolve cell composition** from GSE274137 bulk RNA-seq (CIBERSORTx / MuSiC against a
   reference adipose single-cell atlas) to separate "more macrophages" from "differently polarised
   macrophages" — which is the crux of contradiction 1 and which my marker analysis already suggests
   is a composition effect.
4. ✅ **Done, nothing found, limited sensitivity** ([results](../findings/whole-tissue-control.md#5-overgrowth-mutations-nothing-found-and-limited-power-to-find-it)).
   Original entry: **Mine the SRA runs for somatic variants.** PRJNA940039 is tissue RNA-seq; RNA-seq variant
   calling is noisy, but a recurrent hotspot (PIK3CA H1047R, AKT1 E17K) would be visible and would
   constitute a free, immediate partial test of
   [Route C](13-three-routes-to-a-cure.md#route-c--find-the-somatic-lesion-and-treat-lipedema-as-a-mosaic-overgrowth-disorder).
5. **Ligand–receptor / secretome inference** on the depot-paired data to shortlist candidates for
   the unidentified endothelial-permeabilising factor in
   [Route A](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop).
6. **Structural work on AKR1C1 p.(Leu213Gln)** — AlphaFold3/Boltz and MD to assess whether the
   variant plausibly impairs catalysis. Free, and it partially de-risks a conflicted claim
   ([04 §4.3](04-genetics.md#43-the-akr1c-candidate-genes--and-a-serious-conflict-of-interest))
   without waiting for a replication cohort.
7. ~~**Drug repurposing against the depot-paired signature** — query LINCS/CMap for compounds whose
   transcriptional signature opposes the affected-depot signature.~~ **Done differently, and
   deliberately so.** Signature reversal was abandoned once the depot signature was retracted;
   scoring compounds against a retracted signature produces a ranked list that looks authoritative
   and means nothing. What was run instead is a target-direction query in relevant cell types
   ([the drug screen](../findings/drug-repurposing.md)). **It is not a connectivity-map result and
   should not be described as one.**

**Tooling:** all free and all installable here — Python/numpy/scipy/pandas (already working),
R/Bioconductor (DESeq2, limma, edgeR), Salmon/STAR, GATK/Mutect2, CIBERSORTx, scanpy, Boltz.
**No commercial software is required for anything in Tier 0.**

### Honest limit of Tier 0

Every public dataset is **lipedema-only or tiny**. GSE274137 has no control women, so my analysis
establishes what is true of the diseased depot, not what is specific to lipedema. **Tier 0 can
generate and prioritise hypotheses, sharpen contradictions, and find targets. It cannot establish
specificity or causality.** Saying otherwise would be the standard way this field goes wrong.

---

## Tier 1 — Cells and tissue

### Systems that exist and work

| System | Tests | Note |
|---|---|---|
| **Conditioned-medium → endothelial barrier assay** | The **transferable** phenotype: lipedema secretome makes healthy endothelium leaky, VE-cadherin falls (Strohmeier 2022, PMID 35625899) | **The single most valuable asset in the field.** It is the only system where a lipedema phenotype is *reproduced* rather than observed. Screenable. Build this first. **Caution:** the leak result rests on 3 control v 4 lipedema donors, not matched for BMI (study means 23.3 v 29.5), so repeat it with matched donors first |
| Primary ASC / SVF culture | Adipogenesis, secretome collection | ⚠️ Three studies, three answers ([03 §3.7](03-pathophysiology.md#37-adipose-stem-cells--contested)). **Protocol standardisation is a prerequisite, not an afterthought** |
| 3D spheroids | Hormone response with realistic architecture | Al-Ghadban 2024, PMID 38791004 |
| CyTOF / scRNA-seq | Immune and stromal phenotyping, stage × depot | The experiment that settles contradiction 1 |
| **Patient-derived explant** | Intact tissue architecture, autologous immune and vascular cells; read out barrier integrity, collagen deposition, Na⁺ handling | **Does not yet exist for lipedema. Build it.** Nearest-term substitute for an animal |
| LC-MS/MS tissue steroid panel | [Route B](13-three-routes-to-a-cure.md#route-b--shut-off-the-local-estrogen-engine)'s decisive experiment | Routine assay, never applied here |
| Paired tissue/blood deep sequencing | [Route C](13-three-routes-to-a-cure.md#route-c--find-the-somatic-lesion-and-treat-lipedema-as-a-mosaic-overgrowth-disorder)'s decisive experiment | Routine technique, never applied here |

### The input everything needs

**Tissue.** Specifically: paired affected-thigh and spared-abdomen subcutaneous adipose, plus blood,
plus serum, stage-stratified, with BMI-matched controls **and a painless-lipohypertrophy
comparator** — the comparator nearly every published study omits and the only clinically hard
discrimination.

**This material is currently incinerated by the thousand.** Germany performs thousands of lipedema
liposuctions a year. The binding constraint is a tissue agreement and ethics approval, not money and
not risk.

---

## Tier 2 — Validating without an animal model

Three instruments, in increasing order of strength.

### 1. The patient as their own control (available today)

Affected thigh vs spared abdomen: **same genome, same circulating hormones, same immune system, same
age, same everything — one depot diseased, one spared.** This is not an animal model but it is a
genuine causal-inference instrument, and it is the closest thing to a controlled experiment that
human tissue permits.

It is also almost unused — and on its own it is not enough. Used on public data it produced the
aromatase result, which then failed. **Adding control women's paired depots turns it into a proper
two-by-two design** (depot × disease) that can separate lipedema-specific effects from normal
gluteofemoral biology, and that two-by-two is what retracted our own finding.

> **Corrected December 2026.** This paragraph previously costed the control arm at "roughly $400k"
> and called it the best value in the document. That was wrong: paired-depot data from women
> without lipedema is **already public and free** (GSE143448, GSE193812 and five others), and
> `methods/depot-paired/control_comparison_v2.py` runs the comparison at no cost. The remaining
> gap is not money — it is that no public control series uses **whole tissue** prepared like
> GSE274137, and that dataset does not appear to exist. **Corrected again 1 January 2027: it does, in
> PRJNA940039, and [the comparison has been run](../findings/whole-tissue-control.md).**

### 2. Humanised xenograft (12–18 months to build)

Implant lipedema SAT and matched control SAT into immunodeficient mice, ± estrogen supplementation,
± reconstituted human myeloid cells.

**This is the decisive test of whether the lesion is tissue-intrinsic or systemically driven** — the
question that sits underneath all three routes. If lipedema tissue continues to behave abnormally in
a normal host, the disease is carried in the tissue, and Routes A and C gain enormously. If it
normalises, the driver is systemic, and Route B becomes the whole story.

It is not a model *of* lipedema. It is a model *of lipedema tissue*, which is enough for this
question.

### 3. Mechanistic human trials with objective endpoints (the real substitute)

The reason the missing animal model is survivable: **lipedema has objective, quantitative, in-vivo
readouts that respond to intervention.**

| Endpoint | Evidence it works | Role |
|---|---|---|
| **²³Na MRI tissue sodium** | Correlates with pain ρ=0.55 and stage ρ=0.82; regionally specific; **falls with MLD alongside pain** (PMID 29280322, 32270924, 42909292) | **Primary mechanistic endpoint for early-phase trials.** Expensive per scan, but informative on small samples, which is exactly the trade you want in phase 1 |
| **Quantitative sensory testing** | Pressure pain threshold halved, vibration threshold 2.5× raised, **thigh-selective with normal hand** (PMID 38617100) | Cheap, portable, objective, and distinguishes lipedema from fibromyalgia by anatomical pattern. **Most under-used instrument in the field** |
| Paired tissue steroid panel | — | Direct target engagement for Route B |
| Shear-wave elastography | Correlates with VAS pain r=0.35 (PMID 41832313) | Fibrosis readout |
| DXA leg-fat/total-fat ratio | ROC-defined cutoffs (PMID 36310013) | Volume/distribution |
| Repeat biopsy transcriptome | — | Pharmacodynamics |

With these, a **12-week, n≈30–60 mechanistic trial can demonstrate target engagement and biological
response without needing a preclinical efficacy package** — because the agents in Routes A and B
(aromatase inhibitors, eganelisib, GLP-1 agonists, sodium restriction) already have human safety
data. **That is the route around the missing mouse**, and it is legitimate: it is how
proof-of-mechanism studies are run in many rare diseases.

**Caveat, stated plainly:** regulators will still want preclinical data for a *novel* agent. The
strategy only works because every near-term candidate is already licensed or clinical-stage. A new
chemical entity would need the model.

---

## Is building an animal model itself a route?

**It is infrastructure, not a route — but it is the infrastructure that decides whether a cure is
possible in twenty years rather than five.**

Against making it a primary bet: a genetically engineered mouse is **blocked on a validated target**
that does not exist. Building one now means guessing at the construct, and the most likely guesses
(VEGFR3, Prox1, estrogen-receptor manipulation) all produce phenotypes that already fail to
reproduce lipedema's defining features — depot restriction, pain on pressure, sparing of hands and
feet, pubertal onset in females.

For building it anyway, in this order:

1. **Explant/organoid (now).** Cheapest, fastest, directly screenable. Should start immediately.
2. **Humanised xenograft (12–18 months).** Answers the tissue-intrinsic question. Should start
   immediately.
3. **Genetic mouse (gated on Route C).** If paired sequencing finds a recurrent somatic driver, the
   construct designs itself: a **conditional, adipose-lineage-restricted, mosaically-induced allele
   in female mice with pubertal induction** — and the PIK3CA-overgrowth field has already published
   the template. **This is the single strongest argument for funding Route C's discovery phase
   first**: it is what unlocks a real model.
4. **Comparative/veterinary search (cheap, unexplored).** No systematic search of veterinary
   literature for symmetrical painful regional adipose expansion has ever been published. Low
   probability, trivial cost, high value if it hits. Worth one person-month.

---

## The stack, assembled

```
TIER 0  in silico, now, free
   ├─ depot-paired DE ..................... ✅ DONE -> RETRACTED on control test
   ├─ somatic hotspots in SRA RNA-seq ..... ✅ DONE, none found, limited sensitivity
   ├─ whole-tissue control comparison ..... ✅ DONE, no lipedema-specific gene
   ├─ multi-omics stage trajectory ........ ✗ blocked: no public stage or sample key
   ├─ cell-type deconvolution ............. ← settles M1/M2
   ├─ LINCS target-direction screen ....... ✅ DONE (not CMap signature reversal)
   └─ AKR1C1 variant structure ............ ← de-risks a conflicted claim
            │  generates and ranks hypotheses; cannot prove specificity
            ▼
TIER 1  cells and tissue  ← NEEDS: tissue agreement + ethics + ~$3M
   ├─ endothelial barrier screening assay . ← build first; the only transferable phenotype
   ├─ patient-derived explant ............. ← nearest substitute for an animal
   ├─ tissue steroid LC-MS/MS ............. ← Route B's falsifier
   ├─ paired tissue/blood sequencing ...... ← Route C's falsifier
   └─ stage x depot immunophenotyping ..... ← contradiction 1
            │
            ▼
TIER 2  validation without an animal
   ├─ patient as own control (2x2 with controls) ... ✅ DONE, free, with public GEO controls
   ├─ humanised xenograft ......................... ← tissue-intrinsic vs systemic
   └─ mechanistic human trials with 23Na MRI + QST . ← the real substitute for a mouse
            │
            ▼
   genetic mouse ... gated on Route C finding a driver
```

**The critical path is not scientific difficulty. It is tissue access and an institutional home** —
which is what [15 — What I need from you](15-what-i-need-from-you.md) is about.
