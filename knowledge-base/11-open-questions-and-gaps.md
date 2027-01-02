# 11 — Open Questions and Gaps

A consolidated register of what is not known, with an assessment of how hard each gap is to close.
Cross-references point to the evidence in the preceding chapters.

---

## 11.1 The seven hard blockers

These are the gaps that, individually, prevent a cure programme from functioning at all.

### 1. There is no agreed case definition

Four national/international consensus documents disagree on whether edema is part of the disease,
whether pain is obligatory, and whether family history is diagnostic. The formal research case
definition drew published dissent. The patient-and-clinician priority-setting partnership ranked
**"What criteria should apply for a diagnosis of lipoedema?"** as the **number one question in the
field** (Dahlberg 2025, PMID 40876880).

**Consequence:** every prevalence figure, biomarker AUC and treatment effect size in this knowledge
base is conditional on a local definition.
**Difficulty:** medium — it is a coordination problem, not a scientific one, but it requires an
objective anchor (see blocker 2) to break the circularity.
→ [01 §1.3](01-definition-diagnosis-staging.md#13-the-research-case-definition-problem)

### 2. There is no validated biomarker

Nothing — serological, genetic, imaging or clinical — is validated for diagnosis. The two
spectacular candidate results (pyruvic acid AUC 0.9992; a three-adipokine decision tree) are
unreplicated and the second has 52.6% specificity. The best-behaved signals are ²³Na MRI tissue
sodium and quantitative sensory testing, neither validated as a diagnostic.

**Consequence:** 20-year diagnostic delay; no early-disease identification; no harmonisable cohorts.
**Difficulty:** low to medium. Replication studies are cheap. The missing comparator in nearly every
study is **painless constitutional lipohypertrophy**, which is the only clinically hard
discrimination.
→ [08](08-biomarkers.md)

### 3. There is no animal model

None. Not of any kind. Every causal claim in lipedema rests on cross-sectional human tissue.

**Consequence:** no causal testing, no target validation, no preclinical package, therefore no drug
programme — which is exactly what the trial registry shows
([10 §10.1](10-clinical-trials.md#101-the-headline-finding)).
**Difficulty:** high for a genetic mouse, **low for a patient-derived explant/organoid system**, and
medium for a humanised xenograft. The conditioned-medium endothelial barrier assay already exists and
is screenable.
→ [07](07-models-and-experimental-systems.md)

### 4. The causal mechanism is unknown

Six replicated tissue observations, four direct contradictions, no established direction of
causation. The most coherent synthesis — a secreted stromal factor disassembling endothelial
junctions, driving interstitial sodium and protein accumulation, macrophage recruitment and
fibrosis in a self-reinforcing loop — is a hypothesis assembled across papers, not a tested model.

**Difficulty:** high overall, but several component questions are single-experiment problems
(blockers below).
→ [03 §3.10](03-pathophysiology.md#310-what-a-cure-oriented-reader-should-take-from-this-chapter)

### 5. The genetic architecture is unknown

Familial clustering in 60–80% of cases; the largest family study (31 individuals, 9 families) found
**no causative gene** and concluded genetic heterogeneity. The two most-cited candidates
(AKR1C1/AKR1C2) are unreplicated and come from a group with disclosed patent conflicts. The only
replicated GWAS hits (VEGFA, GRB14-COBLL1) come from a UK Biobank *anthropometric proxy* phenotype,
not diagnosed cases.

**Difficulty:** medium. **Paired tissue-vs-blood deep sequencing to test somatic mosaicism has never
been done and is routine.** Given the Lochkerne/lipomatosis finding, this is the
highest-expected-value genetics experiment available. *(Until 1 January 2027 this also cited AKT1 promoter
hypomethylation, which [no longer counts as support](../findings/methylation-body-site.md#2-akt1-the-controls-stand-out).)*
→ [04 §4.8](04-genetics.md#48-what-would-actually-settle-the-genetics)

### 6. The pain mechanism is unknown

Pain defines the disease, is the primary endpoint of the only RCT, and nobody knows what causes it.
Four distinguishable candidate mechanisms (mechanical nociceptor stretch in a sodium-loaded
interstitium; NGF/CGRP peripheral sensitisation; small-fibre neuropathy from microangiopathy;
mast-cell mediator release) and no study has attempted to discriminate between them.

**Difficulty:** low. Intraepidermal nerve fibre density on skin biopsy, microneurography, and
sodium-MRI/QST co-registration are all standard techniques.
→ [03 §3.8](03-pathophysiology.md#38-nerves-and-the-pain-mechanism)

### 7. There is no prospective natural history

No cohort has ever followed adolescent girls through puberty to observe onset. Everything known
about progression comes from recall in specialist clinics, with a mean 19.9-year diagnostic delay
between onset and first measurement.

**Consequence:** the window in which a disease-modifying therapy would act has never been observed.
**Difficulty:** high — slow and expensive, and indispensable.
→ [02 §2.3](02-epidemiology.md#23-age-of-onset-and-the-three-trigger-windows)

---

## 11.2 The four direct contradictions

| # | Contradiction | Positions | Most likely resolution |
|---|---|---|---|
| 1 | **Macrophage polarity** | M2/CD163⁺ enriched (Wolf 2022, PMID 36605202; Kruppa 2023, PMID 37575263) **vs** more M1-like (Cifarelli 2025, PMID 39652636) | **Stage.** Kruppa shows M2 polarisation is transient and early. Cifarelli's cohort was not stage-stratified. Settled by one stage × depot immunophenotyping study |
| 2 | **Mitochondrial function** | OXPHOS **up**, inflammation **down** (Straub 2025, PMID 40097137) **vs** OXPHOS, TCA, β-oxidation and sirtuin signalling **profoundly down** in late-stage disease (Santella 2026, PMID 41580786) | **Stage.** A metabolic trajectory — early compensatory upregulation, late collapse — reconciles both and is directly testable. **Corrected 1 January 2027:** probably **not a contradiction in the gene data at all**. Santella's abstract says down, but its own gene table and public reads show these genes up. Its controls were also breast and abdominal fat, not limb fat ([details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)) |
| 3 | **ASC adipogenic capacity** | Impeded (Bauer 2019, PMID 31461015) **vs** increased (Al-Ghadban 2020, PMID 32059474) **vs** no difference (Ernst 2023, PMID 36912938) | **Protocol heterogeneity.** No standardised ASC protocol exists. Requires a multi-site standardisation exercise, not a new finding |
| 4 | **VEGF-C direction** | Serum **raised** (Felmerer 2020, PMID 32616854) **vs** thigh tissue **lowered** (Cifarelli 2025) | Compartment difference, possibly real and informative. VEGF-C bridges the lymphatic and metabolic hypotheses, so this matters more than its citation count suggests |

> **Settled as far as expression data can settle it.** The depot model was rebuilt
> without the hand-tuned floor, by extraction rather than bound-scaling
> ([results](../findings/metabolic-model.md)). The two depots' networks
> come out 96% identical and OXPHOS flux differs by log2FC **+0.010** — i.e. not at
> all. The earlier conclusion was that this contradiction is "probably not
> resolvable from expression data"; it is **not** resolvable from expression data.
> Settling it requires respirometry (Seahorse or Oroboros) on paired depot
> biopsies, not another re-analysis.

~~**The pattern is unmistakable: three of the four dissolve once stage and depot are specified.**~~
**Corrected 1 January 2027:** that was our inference, not a result, and for contradiction 2 the evidence has
gone ([details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)). Stage
remains a plausible explanation for contradiction 1.
A stage-stratified, depot-paired multi-omics study is the highest-value descriptive experiment
remaining in lipedema.

---

## 11.3 Assertions that have never been measured

Things widely stated in reviews and guidelines that no primary data support.

| Assertion | Status |
|---|---|
| **Lipedema tissue is hypoxic** | Invoked in most pathophysiology reviews as the link between adipocyte hypertrophy and fibrosis. **Sierawska & Dudzińska state explicitly that hypoxia has not been demonstrated in human lipedema tissue** (PMID 42939576). No tissue pO₂, HIF-1α or pimonidazole data exist. **One experiment** |
| **Lipedema is progressive** | Delphi: progression is *not* universal — 95.0% agreement but **46.7% strength of evidence**. No prospective data either way |
| **Stages reflect severity** | Delphi explicitly rejects this: *"The clinical classification into stages does not reflect the complete symptom severity"* (95.0%) and *"has limited relevance for disease management"* (91.8%). Yet every study stratifies by stage |
| **Compression and MLD work by improving lymph transport** | Lymphatics in early lipedema are dilated but **hyperpropulsive with no dermal backflow** (Rasmussen 2022, PMID 35707862). MLD reduces **tissue sodium** alongside pain (Nöll 2026, PMID 42909292). The mechanism may have been misattributed for decades |
| **Hormonal contraceptives worsen lipedema** | Only cross-sectional data (n=637, PMID 41542013), which cannot separate cause from reverse causation. The most commonly asked patient question with no answer |
| **Dietary sodium matters** | Never studied — despite elevated tissue sodium being the best-replicated quantitative abnormality in the disease. **Near-zero-cost trial** |
| **Lipedema is not caused by obesity** | Delphi 92.1% agreement that it is not an obesity-related comorbidity, but statement 37 ("excess limb volume generally not associated with obesity") carries only **39.7% strength of evidence** |
| **Lipedema adipose is "metabolically protected"** | Supported by the best-controlled study (48% higher insulin sensitivity, Cifarelli 2025) but challenged as a selection artefact (Varghese 2026, PMID 42767624). No longitudinal cardiometabolic outcome data exist |

---

## 11.4 Methodological and structural gaps

- **No ICD-10 code in the United States.** No US claims epidemiology is possible
  ([02 §2.5](02-epidemiology.md#25-classification-coding-and-the-registry-problem)).
- **No international registry.** Four single-purpose biobanks, none collecting paired
  thigh/abdomen tissue + blood + stage + QST + imaging under a shared protocol.
- **No random-sample population prevalence study anywhere.** The canonical "11%" figure is a
  decades-old textbook estimate derived from clinic caseloads.
- **Fibromyalgia overlap (50%) is never adjusted for**, including in LIPLEG. Every pain endpoint in
  the field is partly uninterpretable as a result.
- **The lipohypertrophy comparator is almost always missing.** Lipedema vs lean is easy; lipedema vs
  painless constitutional lipohypertrophy is the discrimination that matters clinically, and almost
  nobody tests it.
- **Depot specificity is the field's most under-exploited internal control.** Thigh diseased, abdomen
  spared, same patient, same genome, same hormones. Used in a handful of studies, available in all
  of them.
- **Results non-reporting.** Both completed CBL-514 trials have no posted results.
- **Commercial conflict contaminating the genetics literature** — patent filings covering lipedema
  genetic testing, disclosed only by post-publication correction
  ([04 §4.3](04-genetics.md#-the-conflict-of-interest)).
- **46% of all indexed lipedema literature was published in the last three years, 56% in the last four**
  ([00](00-method-and-corpus.md#search-strategy)). Any model or clinician
  relying on older knowledge is substantially out of date
  ([00](00-method-and-corpus.md)).

---

## 11.5 Gaps ranked by (value × tractability)

Ordered by what I would fund first.

| Rank | Gap to close | Cost | Difficulty | Why first |
|---|---|---|---|---|
| **1** | **Paired thigh/abdomen/blood tissue programme** (somatic variants, stage-stratified multi-omics, tissue steroids, hypoxia, ECM morphometry, secretome) | Medium | Low | Uses discarded surgical tissue; simultaneously addresses blockers 4, 5 and three of the four contradictions. See [07 §7.6](07-models-and-experimental-systems.md#76-the-experiment-i-would-run-first) |
| **2** | **Patient-derived explant/organoid model + secretome screening assay** | Medium | Low–medium | Converts the existing conditioned-medium barrier assay into a drug-screening platform; unblocks every pharmacology question |
| **3** | **Biomarker replication and composite validation** (pyruvate; QST at scale; ultrasound + DXA + QST composite) with a lipohypertrophy comparator | Low | Low | Unlocks the case definition, which unlocks everything else |
| **4** | **Dietary sodium-restriction trial** | Very low | Low | Tests the hypothesis that unifies sodium MRI, the MLD result and the carbohydrate-restriction pain benefit |
| **5** | **GLP-1/GIP agonist RCT with objective endpoints** | Medium–high | Low | Licensed drugs already used in this population; a survey is currently standing in for evidence |
| **6** | **Pain mechanism dissection** (IENFD, microneurography, sodium-MRI/QST co-registration) | Low | Low | Pain is the disease's defining feature and primary trial endpoint |
| **7** | **Aromatase-inhibitor mechanistic trial** with tissue-steroid endpoints | Medium | Medium | Tests the dominant hormonal hypothesis diagnostically as well as therapeutically |
| **8** | **Independent AKR1C1/AKR1C2 replication** | Low | Low | Closes a conflicted question either way |
| **9** | **Early-vs-late surgical timing trial at scale** | High | Medium | The only plausible route to surgery as disease modification rather than palliation |
| **10** | **Prospective adolescent natural-history cohort** | High | High | Indispensable and slow — start it now precisely because it takes a decade |
| **11** | **Population prevalence study with blinded adjudication** | Medium | Medium | Replaces a textbook estimate with a number |
| **12** | **Hypermobility / elastic-fibre morphometry study** | Low | Low | The only cross-domain convergence (clinical hypermobility + *microfibril binding* GO enrichment) that nobody is chasing |

The strategy that follows from this ranking is set out in
[12 — Cure strategy](12-cure-strategy.md).
