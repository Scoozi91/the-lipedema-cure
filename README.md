# The Lipedema Cure — Research Knowledge Base

A structured, citation-dense synthesis of the scientific literature on lipedema, built as the
evidence foundation for a cure-directed research effort.

**Built:** 2026-12-30
**Corpus:** 810 PubMed records (every indexed paper with "lipedema" or "lipoedema" in title/abstract,
all years) + 93 registered studies from ClinicalTrials.gov.
**Raw data:** [`data/pubmed_lipedema_corpus.json`](data/pubmed_lipedema_corpus.json),
[`data/clinicaltrials_lipedema.csv`](data/clinicaltrials_lipedema.csv)

---

## The one-paragraph state of the field

Lipedema is a chronic, female-predominant disorder of subcutaneous adipose tissue (SAT), defined
**entirely by clinical opinion**: as of the 2026 international Delphi consensus there is still
**no approved imaging, serological or genetic test** that can confirm or refute the diagnosis
([Kruppa 2026](docs/01-definition-diagnosis-staging.md)). Prevalence estimates span two orders of
magnitude (<1% to 12%) because no study has ever applied validated criteria to a random population
sample. Mechanistically the field has converged on a consistent *descriptive* phenotype — adipocyte
hypertrophy + hyperplasia, CD163⁺ macrophage enrichment, interstitial fibrosis, capillary fragility
and endothelial barrier failure, elevated tissue sodium, preserved-to-enhanced insulin sensitivity,
mitochondrial/metabolic inflexibility — but has **not established a single causal step**, has **no
animal model**, and has **no validated biomarker**. One disease-modifying therapy now has Level 1
evidence (liposuction, LIPLEG trial, *Lancet* 2026: 68% vs 8% achieving ≥2-point pain reduction),
but it is tissue removal, not disease modification; **zero pharmacological agents have been shown
effective**, and in 86 years only three drug trials have ever been registered for lipedema or its
close relative Dercum's disease. A cure effort therefore starts from an unusual position: a large,
well-characterised patient population, a rich descriptive phenotype, and essentially no
mechanistic or translational infrastructure.

---

## Contents

| Document | Covers |
|---|---|
| [00 — Method & corpus](docs/00-method-and-corpus.md) | How this KB was built, search strategy, evidence grading convention |
| [01 — Definition, diagnosis, staging](docs/01-definition-diagnosis-staging.md) | Delphi consensus, national guidelines, criteria disputes, imaging, questionnaires |
| [02 — Epidemiology](docs/02-epidemiology.md) | Prevalence, onset, diagnostic delay, sex distribution, male cases |
| [03 — Pathophysiology](docs/03-pathophysiology.md) | Adipose biology, immune, vascular/lymphatic, ECM/sodium, metabolism, pain |
| [04 — Genetics](docs/04-genetics.md) | AKR1C1/AKR1C2, gene panels, GWAS loci, family studies, somatic/epigenetic |
| [05 — Hormones](docs/05-hormones.md) | Estrogen receptor imbalance, intracrine steroidogenesis, puberty/pregnancy/menopause, contraceptives |
| [06 — Comorbidities & metabolic phenotype](docs/06-comorbidities-and-metabolic-phenotype.md) | The "metabolically favourable obesity" paradox, hypermobility, VTE, thyroid, psychiatric |
| [07 — Models](docs/07-models-and-experimental-systems.md) | What exists (ASC culture, scRNA-seq, human biopsies) and the absent animal model |
| [08 — Biomarkers](docs/08-biomarkers.md) | Every candidate biomarker tested, with direction and reproducibility |
| [09 — Treatments](docs/09-treatments.md) | Conservative, compression, diet, devices, surgery, drugs — with effect sizes |
| [10 — Clinical trials landscape](docs/10-clinical-trials.md) | All 93 registered studies, analysed |
| [11 — Open questions & gaps](docs/11-open-questions-and-gaps.md) | **What a cure effort must close** |
| [12 — Cure strategy](docs/12-cure-strategy.md) | A concrete, staged research programme derived from the gaps |
| **[13 — Three routes to a cure](docs/13-three-routes-to-a-cure.md)** | **Three distinct bets, with each one's falsifying experiment, cost and timeline** |
| [14 — Modelling & testing stack](docs/14-modelling-and-testing-stack.md) | What can be tested in silico now, what needs tissue, and how to validate without an animal model |
| [15 — What I need from you](docs/15-what-i-need-from-you.md) | The specific files, datasets and introductions that unblock the work |
| [16 — Models: build or adopt](docs/16-models-to-build-or-adopt.md) | What we built, what's adoptable off the shelf, and what still needs a lab |
| **[17 — What the experiment costs](docs/17-what-the-experiment-costs.md)** | **The spheroid protocol, itemised at real catalogue prices, and what the three routes cost one person with no lab** |
| **[DOWNLOADS.md](DOWNLOADS.md)** | **The plain numbered download list — start here if you're fetching files** |
| [Bibliography](docs/bibliography.md) | Full citations (authors, title, journal, year, DOI, PMID) |

## Original analysis in this repo

| Analysis | Finding |
|---|---|
| **[Depot-paired differential expression](analysis/depot-paired/README.md)** | Re-analysis of GSE274137 (affected vs spared adipose in the same lipedema patients), then **tested against public control data (GSE193812) and largely refuted**: the depot effect in women without lipedema correlates with the lipedema depot effect at **r = 0.929**, 89% same direction. The analysis was measuring normal leg-fat biology. **Documents a quantified failure mode that published lipedema studies share**, and leaves a short residual candidate list (PRG4, HS3ST2, COL5A1, ANGPTL8) |
| **[Control test and Morgan gene cross-check](analysis/CONTROL-TEST-RESULTS.md)** | The retraction confirmed against **10 control women** (r = 0.915, 90% directional agreement), the residual candidate list retired as a **cell-composition artefact** (30/40 genes track myeloid or proliferation content), and the **Morgan 469-gene list showing no enrichment** (OR 1.49, p = 0.18). Plus: the LIPLEG appendix never mentions fibromyalgia, but **was powered within disease stage** |
| **[Stage-stratified LIPLEG re-analysis](analysis/lipleg-stage/README.md)** | The only dataset that can address whether operating earlier is better. **The treatment effect does not differ by stage** (Woolf homogeneity p = 0.770; pain reduction a constant −3.7 points in all three stages). **But patients treated early end up better off and cost far less to treat**: residual pain 1.8 vs 3.1 out of 10, and stage III needed all four liposuctions at **OR 4.4 (2.1–9.4), p = 6.6×10⁻⁵**, with +4.8 L more aspirate. An arithmetic case for early surgery, **not** evidence of disease modification — only NCT05284266 can test that |
| **[Metabolic model rebuilt without the hand-tuned floor](models/depot-gem/NO-FLOOR-RESULTS.md)** | The E-Flux model needed a floor on its scale factor to stay solvable, sitting directly on top of the disputed OXPHOS pathway. Rebuilt by **model extraction (FASTCORE on HiGHS)**, where nothing is hard-blocked and no floor is needed. **Zero of the eight E-Flux predictions survive** — including all three that survived the floor sweep. The two depots' networks are **96% identical** (Jaccard 0.96) and biomass flux matches to 13 decimal places. The OXPHOS contradiction is **not resolvable from expression data**; it needs respirometry |
| **[Drug repurposing against the defensible phenotypes](analysis/repurposing/README.md)** | The whole LINCS L1000 corpus (591,697 signatures) scored against fibrosis, endothelial barrier failure and macrophage activation in the right cell types — including **adipose-derived stem cells**, which LINCS happens to contain. Controlled for the cytotoxicity artefact that tops the raw rankings. Best candidate **pravastatin** (reproducible, selective, non-cytotoxic, phase 4, 181 trials). **PI3K appears independently of Route A's reasoning.** The barrier screen **failed** — CDH5 is an inferred gene and only 5 of 168 compounds were reproducible. The Src convergence hypothesis was **refuted** |
| **[Depot-contextualised metabolic model](models/depot-gem/README.md)** | A working genome-scale metabolic model (Human-GEM + E-Flux, 12,677 reactions) built from the affected and spared depots. Robustness-tested across six parameterisations: **3 of 8 predictions survived** — lipogenesis up, glycolysis up, ROS detoxification up. OXPHOS and TCA were **not** robust, which argues the Straub/Santella contradiction is not resolvable from expression alone |

---

## How to read the evidence markers

Throughout, claims carry an explicit strength tag:

- **[L1]** — randomised controlled trial, or systematic review of RCTs
- **[L2]** — prospective controlled / cohort study with matched comparators
- **[L3]** — cross-sectional or retrospective comparative study
- **[L4]** — case series, single-arm study, uncontrolled before-after
- **[L5]** — case report, expert opinion, narrative review, mechanistic hypothesis
- **[ANEC]** — anecdotal, patient-reported survey, or unpublished claim
- **[CONTESTED]** — two or more studies report opposing directions

A claim with no tag is a definitional or bookkeeping statement.
