# 12 — Cure Strategy

This chapter is interpretation, not literature. It is my assessment of what would actually have to
happen for lipedema to be cured, written after reading the full corpus. Every factual claim traces
to a cited source in the preceding chapters; the judgements are mine and are marked as such.

---

## 12.1 What "cure" has to mean here

Three distinct goals get conflated in lipedema and they have different difficulty:

| Goal | Definition | Current status |
|---|---|---|
| **Symptom control** | Reduce pain and limb volume | **Achieved, partially.** Liposuction: 68% pain response (LIPLEG, PMID 42692034). Invasive, 47% AE rate, not disease-modifying |
| **Disease modification** | Halt or reverse the tissue lesion with a non-destructive intervention | **Not seriously attempted.** Three drug trials have ever been registered for lipedema or Dercum's disease, and no randomised drug trial has been completed ([10](10-clinical-trials.md)); the only prospective drug data is a five-patient exenatide case series and a two-week open-label cromoglycate study |
| **Cure / prevention** | Prevent onset, or reverse the tissue to normal | **Not conceivable yet** — requires knowing the cause |

My position: **the realistic 5-year target is disease modification, not cure.** The realistic 10–15
year target is prevention in genetically identified at-risk girls at the pubertal trigger window.
Claiming otherwise would be dishonest about where the science is.

But disease modification in lipedema is more tractable than it looks, for three specific reasons:

1. **The phenotype is transferable in a dish.** Lipedema stromal secretome makes healthy endothelium
   leaky (Strohmeier 2022, PMID 35625899). That is a screenable assay, and it means the disease is
   carried by something identifiable.
2. **One drug already reverses a lipedema cellular phenotype.** PI3Kγ inhibition (IPI-549 /
   eganelisib) repolarised macrophages and normalised adipogenic lipid accumulation in lipedema
   tissue ex vivo (Wolf 2022, PMID 36605202). The compound is clinical-stage with human safety data.
3. **The tissue is being thrown away by the thousand.** Germany performs thousands of lipedema
   liposuctions annually. Every foundational experiment can be run on discarded material.

---

## 12.2 The mechanistic model I would bet on

Assembled from the strongest evidence across [03](03-pathophysiology.md),
[05](05-hormones.md) and [06](06-comorbidities-and-metabolic-phenotype.md). **This is a hypothesis,
not an established model.**

```
  GENETIC SUSCEPTIBILITY                    HORMONAL TRIGGER
  (heterogeneous; possibly                  (puberty / pregnancy / perimenopause;
   somatic mosaic in adipose                 local intracrine estrogen excess in
   lineage — untested)                       gluteofemoral depot via aromatase /
          │                                  17β-HSD1 ↑, 17β-HSD2 ↓)
          └──────────────┬───────────────────────────┘
                         ▼
           DEPOT-RESTRICTED STROMAL ACTIVATION
              (gluteofemoral only; abdomen spared)
                         │
                         ▼
        ┌──── SECRETED FACTOR (UNIDENTIFIED) ────┐
        │   ↓ VE-cadherin → endothelial barrier  │
        │   loss → capillary leak + fragility    │
        └────────────────┬───────────────────────┘
                         ▼
         INTERSTITIAL PROTEIN + Na⁺ ACCUMULATION
         (²³Na MRI: correlates with pain ρ=0.55,
          with stage ρ=0.82)
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
    MACROPHAGE      NOCICEPTOR       ADIPOCYTE
    RECRUITMENT     SENSITISATION    HYPERTROPHY
    (M2-like early  (↑NGF, ↑CGRP;    (hyperplastic,
     → M1-like      QST: PPT halved,  perilipin-1
     late)          thigh-selective)  preserved — NOT
         │               │            obesity-like death)
         ▼               ▼               │
      FIBROSIS ◄─────────┴───────────────┘
      (collagen ↑ in thigh, not abdomen)
         │
         ▼
    LATE-STAGE: mitochondrial collapse (OXPHOS, TCA,
    β-oxidation ↓), lymphatic decompensation,
    irreversible architectural change
         │
         └──────► feeds back to stromal activation
```

> **Corrected 1 January 2027.** The late-stage "mitochondrial collapse" step rested on one abstract
> (Santella 2026), whose own gene table shows those genes *higher* in lipedema
> ([details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)). Treat that step as unsupported.

**What makes this model worth betting on:** it accounts for depot specificity, female restriction,
the three onset windows, male cases under hyperestrogenism, the metabolic paradox (the depot is
healthy fat behaving badly, not sick fat), the stage-dependent omics contradictions, the pain
pattern, the sodium findings, and why weight loss does not help.

**What would falsify it:** if the secreted factor turns out to be absent in early-stage tissue; if
depot-paired sequencing shows no somatic difference; if tissue steroid profiling shows no local
estrogen excess.

**The two load-bearing unknowns are the identity of the secreted factor and whether the initiating
lesion is genetic (somatic) or purely hormonal.** Both are addressable with existing tissue.

---

## 12.3 Target list, ranked

| # | Target | Rationale | Agent availability | Assessment |
|---|---|---|---|---|
| **1** | **PI3Kγ** | Only existing reversal of a lipedema cellular phenotype (Wolf 2022) | **Eganelisib / IPI-549 — clinical-stage, human safety data** | **Best single lead in the field.** Needs a preclinical model first |
| **2** | **GLP-1 / GIP receptors** | Only pharmacology with any human signal (n=2,719 survey and small uncontrolled series; [in depth](../findings/glp1-drugs-and-lipedema.md)) | **Licensed, widely available** | **Fastest route to a trial.** Weakest mechanistic logic — may just be weight loss, which [06](06-comorbidities-and-metabolic-phenotype.md) says won't fix the depot |
| **3** | **Local estrogen synthesis (aromatase, 17β-HSD1)** | Dominant mechanistic hypothesis; explains depot specificity and sex restriction | Generic AIs; 17β-HSD1 inhibitors clinical-stage from endometriosis | Diagnostic as well as therapeutic. Premenopausal toxicity is the obstacle; **topical/transdermal is the elegant answer** |
| **4** | **Interstitial sodium** | Best-replicated quantitative abnormality, now independently replicated in Bonn; correlates with pain and stage in two separate cohorts. **"Falls with MLD alongside pain" overstated it** — every published lipedema therapy effect is smaller than the measurement's own reproducibility limit, and in the one PT study pain went to zero while sodium barely moved ([the sodium page §2, §6c](../findings/the-sodium-observation.md)) | **Dietary sodium restriction — free.** SGLT2 inhibitors lower skin sodium in two RCTs, **neither in lipedema** ([§7](../findings/the-sodium-observation.md#7-drugs-that-demonstrably-lower-tissue-sodium-in-humans)) | **Still the best value-per-dollar intervention untried — but target it only after [E-18](../proposed-experiments/05-conservative-treatment-mechanisms.md#e-18--separate-bound-from-free-sodium-in-the-lipedema-calf).** The signal is probably mobile interstitial fluid rather than a storage pathology, in which case this is an *instrument*, not a target |
| **5** | **Endothelial barrier / VE-cadherin** | The transferable phenotype; probably the proximate lesion | No targeted agent; **but the assay exists for screening** | Where I would point a compound library |
| **6** | **NGF / CGRP** | Both elevated in lipedema skin (Chakraborty 2022); pain is the defining symptom | **Licensed (anti-CGRP mAbs); anti-NGF clinical-stage** | Symptomatic, not disease-modifying — but licensed drugs for the disease's worst symptom, untried |
| **7** | **Mast cells** | Sodium cromoglycate reduced histamine metabolites in 2 weeks (Bonetti 2023) | Licensed, cheap, safe | Tiny open-label signal; trivially cheap to test properly |
| **8** | **TGF-β / anti-fibrotic axis** | Fibrosis is the irreversible component; miR-29a (anti-fibrotic) is downregulated | Multiple clinical-stage agents | Would target late-stage progression, where patients actually are |
| **9** | **VEGF-C / VEGFR3** | Bridges lymphatic and metabolic hypotheses | Oncology agents exist | **Direction of effect unresolved** ([11 §11.2](11-open-questions-and-gaps.md#112-the-four-direct-contradictions)) — do not act until that is settled |
| **10** | **TRPV4 (lymphatic muscle)** | Lymphatic contractility | Tool compounds | Speculative; lipedema lymphatics are not failing |
| **11** | **AKR1C1 / AKR1C2** | Mechanistically attractive | — | **Blocked pending independent replication** ([04 §4.3](04-genetics.md#-the-conflict-of-interest)) |

---

## 12.4 A phased programme

### Phase 0 — Foundations (0–12 months)

Everything here runs on discarded tissue and existing cohorts. No new clinical risk.

1. **Build the paired-tissue resource.** 60 patients stratified by stage × 2 depots (affected thigh,
   spared abdomen) + blood + serum, plus 20 BMI-matched controls **and 20 painless lipohypertrophy
   comparators** — the comparator nearly every study omits.
2. **Run the seven-question assay panel** on it: paired tissue-vs-blood deep sequencing (somatic
   mosaicism), stage-stratified single-nucleus RNA-seq and methylation, LC-MS/MS tissue steroid
   panel, tissue pO₂/HIF-1α, collagen **and elastic-fibre** morphometry, macrophage flow
   phenotyping, secretome collection.
3. **Stand up the screening assay.** Convert the conditioned-medium → endothelial barrier system
   into a plate-based, quantitative, validated assay.
4. **Replicate the biomarkers.** Pyruvate metabolomics with controlled pre-analytics and
   pre-registered analysis; QST in several hundred patients; the ultrasound + DXA + QST composite.
5. **Start the free trial now:** dietary sodium restriction, randomised, with ²³Na MRI and pain
   endpoints. It needs no drug, no IND, and no preclinical package.

**Phase 0 deliverables:** a mechanism, a model system, a biomarker, and the first disease-modifying
signal — or clean refutations of each.

### Phase 1 — Model and screen (12–30 months)

6. **Patient-derived explant / organoid** with vascular and immune components; read out barrier
   integrity, collagen deposition, sodium handling.
7. **Humanised xenograft** — lipedema vs control SAT into immunodeficient mice ± estrogen ±
   reconstituted human myeloid cells. Decides tissue-intrinsic vs systemic.
8. **Screen** the barrier assay against annotated compound libraries, with PI3Kγ inhibition,
   17β-HSD1 inhibition and mast-cell stabilisation as positive-control arms.
9. **Identify the secreted factor** by secretome proteomics with fractionation and
   depletion/add-back.

### Phase 2 — Clinical proof of mechanism (24–48 months)

10. **GLP-1/GIP RCT** with ²³Na MRI, QST and thigh SAT volume as mechanistic endpoints, stratified
    for fibromyalgia.
11. **Short-duration aromatase-inhibitor mechanistic trial** with paired tissue steroid endpoints.
12. **Anti-CGRP trial** for lipedema pain.
13. **PI3Kγ inhibitor proof-of-mechanism**, gated on Phase 1.

### Phase 3 — Disease modification and prevention (48 months+)

14. **Early-vs-late surgical timing trial at scale**, extending NCT05284266. If early intervention
    prevents stage III fibrosis, surgery becomes disease-modifying.
15. **Prospective adolescent natural-history cohort.** Begin in Phase 0 — it takes a decade and
    nothing substitutes for it.
16. **Prevention trial** in genetically or phenotypically identified at-risk girls at the pubertal
    window, once a biomarker and a safe agent exist.

### Running throughout

- **Fix the case definition**, anchored on objective measures rather than expert opinion alone.
- **Push for a US ICD-10/ICD-11 code** — without it, no US epidemiology or reimbursement.
- **Build the registry** the field does not have.
- **Demand results posting** and conflict-of-interest transparency.

---

## 12.5 The five things I would do this year with modest money

If the budget were small, in strict priority order:

1. **Dietary sodium restriction RCT.** Costs almost nothing. Tests the hypothesis that unifies the
   three strongest therapeutic observations in the field. **No one has done it.**
2. **Paired tissue-vs-blood deep sequencing for somatic mosaicism**, n=50, on discarded surgical
   tissue. Routine technique, decisive result, never attempted. If it is positive, lipedema joins
   the mosaic overgrowth disorders — where the analogous finding led directly to alpelisib.
3. **QST at scale**, several hundred patients. Cheap, objective, anatomically specific, separates
   lipedema from fibromyalgia. Currently reported in a few dozen patients total.
4. **Replicate the pyruvate biomarker** with proper pre-analytics. Either the field gets its first
   diagnostic test, or a widely-cited artefact gets retired.
5. **Stand up the endothelial barrier screening assay.** Turns the one transferable phenotype in
   lipedema into a drug-discovery platform.

Items 1–4 are each under the cost of a single mid-size clinical trial, and together they address
four of the seven hard blockers.

---

## 12.6 What success looks like, honestly

- **Year 1:** a mechanism-grade tissue resource, a replicated biomarker, a screening assay, and a
  first randomised sodium result.
- **Year 3:** a working preclinical model, an identified secreted mediator, and the first
  randomised drug data in the history of the disease.
- **Year 5:** a disease-modifying pharmacological therapy in late-phase trials; liposuction becomes
  a second-line option rather than the only effective one.
- **Year 10–15:** prevention at the pubertal trigger window in identified at-risk girls. **That is
  the cure.**

The reason this is achievable rather than fantasy is that lipedema has been **under-investigated
rather than investigated and defeated**. There is no history of failed drug programmes to learn
from, because there have been no drug programmes. Nearly half the literature is three years old or less ([00](00-method-and-corpus.md#search-strategy)).
The field is at the stage where cheap, obvious, decisive experiments are still unperformed — and
that is the most favourable position a disease can be in.
