# What we found, what we concluded, and the one experiment we want to run

**A standalone synthesis of the Lipedema Research Commons.**
Mike Mollet, with Claude (Anthropic). 31 December 2026.
Licence: [CC BY 4.0](LICENSE). Not peer-reviewed. **Not medical advice.**

> **Read this first.** This document exists so that one person can read the whole
> project start to finish without following a single link. Everything in it is
> either (a) traceable to a file in this repository, named inline, or (b) cited to
> a published paper, with a working PubMed link in [§10](#10-references). Where a
> number comes from our own re-analysis, the script that produced it is named.
>
> **Two of the six original analyses in this repository were retracted by our own
> follow-up tests, and a third was reduced to nothing by a better method.** Those
> negative results are given the same space here as the positive ones, because on
> our assessment they are the more useful half of the work. If you read only one
> section, read [§5](#5-what-we-refuted-including-our-own-work).
>
> **How to read this version.** This paper was first written on the morning of
> 31 December 2026. Later the same day, four further analyses and a
> repository-wide accuracy audit changed several of its claims. Rather than
> quietly replace the old wording, this version shows the move: a superseded
> claim is left ~~struck through~~ with the corrected statement beside it, tagged
> with a changelog ID such as **[C‑4]**. A simple factual fix — a miscount, a
> wrong title, a number read off the wrong row — is corrected in the text and
> recorded in the changelog **without** a strikethrough, because a sentence
> interrupted by a crossed-out digit is harder to read and the argument does not
> turn on it. Every change, with its date, its reason, and what it was checked
> against, is in [§11](#11-changelog). A re-dive of the datasets is in progress,
> so §11 is written to be appended to rather than rewritten.

---

## Contents

1. [Summary](#1-summary)
2. [Why this project exists: the state of the field](#2-why-this-project-exists-the-state-of-the-field)
3. [What we did, and with what data](#3-what-we-did-and-with-what-data)
4. [What stands](#4-what-stands)
5. [What we refuted, including our own work](#5-what-we-refuted-including-our-own-work)
6. [The drug screen, and precisely what it can support](#6-the-drug-screen-and-precisely-what-it-can-support)
7. [What we concluded from all of it](#7-what-we-concluded-from-all-of-it)
8. [The experiment we want to run](#8-the-experiment-we-want-to-run)
9. [Limitations of this whole body of work](#9-limitations-of-this-whole-body-of-work)
10. [References](#10-references)
11. [Changelog: what changed in this paper, when, and why](#11-changelog)

---

## 1. Summary

Lipedema is a chronic, female-predominant disorder of subcutaneous adipose tissue
affecting an estimated 10% of women. It has no diagnostic test, no animal model,
no validated biomarker, and — as of 2026 — exactly one therapy with Level 1
evidence, which is liposuction: the removal of the affected tissue rather than the
treatment of the disease (Podda 2026 [1]). Of the 810 PubMed records we indexed,
**377 (46%) appeared in the last three years and 454 (56%) in the last four**
([§3.1](#31-the-corpus)).

We assembled the published corpus (810 indexed PubMed records, 93 registered
trials) into 21 referenced chapters, then re-analysed the public molecular data to
test what could be tested without a laboratory. ~~Six analyses were run.~~
**Ten analyses have now been run** — the six this paper was first written around,
and four more the same evening, which are rows 7–10 below. **[C‑1]** An eleventh
followed on 1 January 2027, in row 11, **[C‑16]** and a twelfth in row 12. **[C‑19]** This is what came out:

| # | Analysis | Verdict |
|---|---|---|
| 1 | **Stage-stratified re-analysis of LIPLEG** | **Stands.** The treatment effect of liposuction is statistically identical across stages I–III (Woolf homogeneity *p* = 0.770), but residual pain is 1.8/10 at stage I against 3.1/10 at stage III, and stage III patients needed all four procedures far more often (OR 4.4, 95% CI 2.1–9.4, Fisher *p* = 6.6×10⁻⁵) with +4.8 L more aspirate. An arithmetic case for operating early, **not** evidence of disease modification |
| 2 | **Depot-paired expression signature** (affected thigh vs spared abdomen) | **Retracted by us.** Against ten women without lipedema the same contrast correlates at *r* = 0.915 with 90% directional agreement. Aromatase is higher in gluteofemoral fat in everyone |
| 3 | **The residual candidate gene list** left after that retraction | **Retired as a cell-composition artefact.** 30 of 40 candidates track myeloid or proliferation content |
| 4 | **Cross-check of the Morgan 469-gene family list** against depot expression | **No enrichment.** Fisher OR 1.49, *p* = 0.181 |
| 5 | **Genome-scale metabolic model of the two depots** | **Zero of eight predictions survive.** Rebuilt without the hand-tuned parameter the first version required, the two depots' networks are 96% identical and biomass flux matches to thirteen decimal places |
| 6 | **LINCS L1000 drug repurposing screen** | **One productive panel of four.** Anti-fibrotic candidates in adipose stem cells, led by pravastatin. Endothelial-barrier and macrophage panels failed |
| 7 | **Search for a delivery address on the leg depot's surface** (added after first publication) | **No address exists.** The only genes reproducible at FDR in both cohorts are eight HOX and zinc-finger transcription factors; the one surface candidate, CD248, dies under single-cell composition correction (*p* 0.0002 → 0.065); and **not one** survivor ranks first in leg fat across GTEx's 54 tissues ([§5.6](#56-cd248-the-last-surface-candidate--retired-under-composition-correction)) |
| 8 | **Set-level test of the matrix programme** over all 1,021 NABA matrisome genes (added after first publication) | **Absent.** The core matrisome is flat (*p* = 0.95); the only shift is in matrisome-*associated* genes, it is **larger in women without lipedema**, and it dies under composition correction ([§5.7](#57-the-matrix-programme-tested-as-a-set-and-absent)) |
| 9 | **Coverage audit of conservative therapies** against the molecular findings (added after first publication) | **One bridge only: sodium.** The only biopsies around a conservative therapy, diet-induced weight loss, showed macrophages and most matrix genes unchanged; whole-body vibration has two small trials and no sham-controlled one (corrected 2 January 2027; we first said zero) ([§4.5](#45-what-conservative-care-is-and-is-not-known-to-do)) |
| 10 | **Pre-specified 67-gene sodium-handling panel** in the depot contrast (added after first publication) | **No coordinated programme**, and the two genes that do move (XYLT1 up, VEGFC down) move the same way in control women — which makes the sodium story **positional rather than pathological** ([§5.8](#58-the-blunted-vegf-c-buffering-reading--withdrawn)) |
| 11 | **The depot question against control women in matched whole tissue**, PRJNA940039, pre-specified (added after first publication) | **No lipedema-specific gene.** Control women reproduce the depot effect at *r* = 0.73, so row 2's retraction holds. Six control pairs can show only large effects ([results](findings/whole-tissue-control.md)) |
| 12 | **The Santella 2026 methylation signature against normal body-site differences** (added after first publication) | **Confounded.** Where normal gluteal and abdominal fat differ, 258 of 273 published sites point the same way; 763 others are unexplained. At AKT1 the study's controls are unusual, not its lipedema samples ([results](findings/methylation-body-site.md)) |

**What we concluded.** The public molecular footprint of lipedema is close to
exhausted; ~~a further re-analysis of it is not worth doing.~~ **four further
re-analyses were run the same evening and three of them were worth running** —
they retired the last cell-surface candidate, showed there is no matrix
programme to target, and turned the sodium story from a disease mechanism into a
positional one. What is exhausted is the *disease-versus-depot* question, not the
data. **[C‑2]** Depot-paired expression
analysis specifically is a dead method in this disease until ~~whole-tissue control
data exists, which it does not~~ **a whole-tissue paired-depot control cohort
exists; paired-depot control data itself is public and free (GSE143448,
GSE193812), and it is what refuted our own signature** **[C‑3]**. **That cohort does exist: six
control women in PRJNA940039. We had missed it, and testing it confirmed the refutation in matched tissue
([results](findings/whole-tissue-control.md)). [C‑16]** The questions that remain are all wet-lab
questions, and the cheapest of them is whether any of three mechanistically
distinct anti-fibrotic candidates reduces actual collagen in three-dimensional
adipose-stromal tissue.

**The experiment.** Human adipose-derived MSC spheroids from three unrelated
female donors, driven fibrotic with TGF-β1, treated for seven days with
pravastatin, a ROCK inhibitor and pictilisib across five half-log concentrations
each, read out by **hydroxyproline per µg DNA** with a **mandatory CellTiter-Glo
3D viability co-readout**. Approximately $8,300 in consumables.

**It is a pilot designed to kill candidates cheaply. It is not designed to
establish efficacy and cannot.** Three donors with six-spheroid pools detects a
large effect reliably and a moderate one not at all. A negative result retires the
candidates for the price of eight plates; a positive result is the first
functional, protein-level evidence that anything reduces lipedema-relevant
fibrosis, and the argument for a real study. Either outcome is worth the money,
which is the only honest reason to run a pilot.

---

## 2. Why this project exists: the state of the field

### 2.1 Nothing can confirm the diagnosis

As of the 2026 Lipedema World Alliance Delphi consensus there is **no approved
imaging, serological or genetic test** that can confirm or refute lipedema
(Kruppa 2026 [2]). The diagnosis is clinical opinion. Four consensus documents
disagree on whether edema is part of the disease, whether pain is obligatory, and
whether family history is diagnostic. The patient-and-clinician priority-setting
partnership ranked *"What criteria should apply for a diagnosis of lipoedema?"*
as the number one question in the field.

Consequence: every prevalence figure, every biomarker AUC and every treatment
effect size in the literature is conditional on a local definition. Prevalence
estimates span two orders of magnitude (<1% to 12%) because no study has ever
applied validated criteria to a random population sample. Mean diagnostic delay is
19.9 years.

Full detail: [`knowledge-base/01-definition-diagnosis-staging.md`](knowledge-base/01-definition-diagnosis-staging.md),
[`knowledge-base/02-epidemiology.md`](knowledge-base/02-epidemiology.md).

### 2.2 The descriptive phenotype is consistent; no causal step is established

The field has converged on a reproducible *descriptive* picture: adipocyte
hypertrophy and hyperplasia, CD163⁺/CD206⁺ macrophage enrichment, interstitial
fibrosis, capillary fragility, endothelial barrier failure, raised tissue sodium,
preserved-to-enhanced insulin sensitivity, and metabolic inflexibility. The
load-bearing observations, each independently reported:

- **Endothelial barrier failure transfers in a dish.** Conditioned medium from
  lipedema stromal vascular fraction makes *healthy* endothelial monolayers leaky
  and reduces VE-cadherin (Strohmeier 2022 [3]). This is the single most important
  mechanistic result in the field, because it means the disease is carried by
  something secreted and identifiable, and because it is a screenable assay. **[C‑18]** It is
  also small: three control and four lipedema donors (*p* = 0.015), with the study's lipedema women heavier
  (mean BMI 29.5 against 23.3), so it needs repeating in matched donors.
- **One drug already reverses a lipedema cellular phenotype.** PI3Kγ inhibition
  (IPI-549 / eganelisib) was applied to the stromal vascular fraction of lipedema
  tissue, and conditioned medium from the treated fraction normalised lipid
  accumulation in differentiating adipose-derived stem cells (Wolf 2022 [4]). The
  compound is clinical-stage with human safety data. *(An earlier wording of this
  bullet said the drug was applied to "lipedema tissue ex vivo"; the readout is
  conditioned medium into an ASC differentiation assay — corrected against the
  paper's own abstract, **[C‑12]**.)*
- **Tissue sodium is the best-replicated quantitative abnormality.** ²³Na MRI
  shows raised skin and subcutaneous sodium (Crescenzi 2018 [5], 2020 [6]),
  correlating with pain (ρ = 0.55) and stage (ρ = 0.82), and it falls with manual
  lymphatic drainage alongside pain (Nöll 2026 [7]).
- **Capillary fragility exceeds BMI- and WHR-matched obesity** (Szolnoky 2017 [8]),
  and capillary endothelium is structurally altered (Michelini 2025 [9]).
- **The fat is not dying the way obese fat dies.** Crown-like structures are
  absent and perilipin-1 is preserved (Michelini 2025 [9]). This looks
  proliferative, not degenerative — which is why the lipomatosis reading is taken
  seriously (Steiner 2026 [10]: nuclear atypia in 24% of lipedema adipocyte nuclei
  vs 3% in controls).
- **Fibrosis and inflammation scale with stage** (Kruppa 2023 [11]).
- **Pain is anatomically specific and measurable.** Quantitative sensory testing
  gives a distinct profile in non-obese patients, with pressure pain thresholds
  roughly halved and thigh-selective (Dinnendahl 2024 [12]); NGF and CGRP are
  raised in lipedema skin (Chakraborty 2022 [13]).

**None of this establishes a causal step.** There is no animal model of lipedema
of any kind. Every causal claim rests on cross-sectional human tissue. Four direct
contradictions sit unresolved in the literature, of which the sharpest looked to be whether
oxidative phosphorylation is up (Straub 2025 [14]) or profoundly down
(Santella 2026 [15]). That one is doubtful: Santella's abstract says down, but its own gene table and public
reads show these genes up, and its controls were breast and abdominal fat, not limb fat ([details](findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)) **[C‑17]**.

Full detail: [`knowledge-base/03-pathophysiology.md`](knowledge-base/03-pathophysiology.md),
[`knowledge-base/11-open-questions-and-gaps.md`](knowledge-base/11-open-questions-and-gaps.md).

### 2.3 There has never been a drug programme

In 86 years, three drug trials have ever been registered for lipedema or its close
relative Dercum's disease. **No pharmacological agent has been shown effective.**
The pharmacological signals that exist are: a 2,852-respondent survey of GLP-1 and
GLP-1/GIP receptor agonist use with self-reported outcomes (Srinivasan 2026 [16]),
a five-patient exenatide case series (Patton 2025 [17]), four uncontrolled
treatment series of 5 to 100 women published in late 2026
([reviewed here](findings/glp1-drugs-and-lipedema.md)) **[C‑24]**, and a two-week
open-label sodium cromoglycate study reporting reduced histamine metabolites
(Bonetti 2023 [18]). Narrative reviews propose GLP-1 and tirzepatide as
disease-modifying on mechanistic grounds (Mohseni 2026 [19], Viana 2025 [20]), but
no randomised data exists.

One therapy has Level 1 evidence. **LIPLEG** (Podda 2026 [1], *Lancet*,
PMID 42692034) randomised 410 women in Germany to liposuction or conservative
therapy: 68.3% vs 7.6% achieved a ≥2-point pain reduction at 12 months,
**OR 26.2 (95% CI 13.1–52.5)** as the paper reports it. It is tissue removal, with
a 47% adverse-event rate and 8% serious adverse events. It is not disease modification, and the authors do not
claim it is.

Full detail: [`knowledge-base/09-treatments.md`](knowledge-base/09-treatments.md),
[`knowledge-base/10-clinical-trials.md`](knowledge-base/10-clinical-trials.md).

### 2.4 So a cure effort starts from an unusual position

A large, well-characterised patient population; a rich descriptive phenotype; and
essentially no mechanistic or translational infrastructure. The field is
**under-investigated rather than investigated and defeated** — there is no history
of failed drug programmes to learn from, because there have been no drug
programmes. Cheap, obvious, decisive experiments are still unperformed. That is
the most favourable position a disease can be in, and it is why this project
exists.

---

## 3. What we did, and with what data

### 3.1 The corpus

810 PubMed records indexed, 93 registered trials from ClinicalTrials.gov, and the
papers and supplementary files whose licences permit redistribution. 153
references are cited across the knowledge base. Bibliographic metadata is
generated directly from the fetched corpus by
[`methods/bibliography/build_bibliography.py`](methods/bibliography/build_bibliography.py)
and never typed from memory.

Abstracts are **not** redistributed here — copyright in a PubMed abstract
generally belongs to the publisher — but
[`literature/fetch_abstracts.py`](literature/fetch_abstracts.py) rebuilds the exact
corpus every analysis used. The full redistribution audit, including two items
flagged as judgement calls rather than certainties, is in
[`PUBLICATION-AUDIT.md`](PUBLICATION-AUDIT.md).

### 3.2 The molecular data, and how little of it there is

| Source | What it is | Used for |
|---|---|---|
| **[GSE274137](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274137)** | Whole subcutaneous adipose, paired abdominal and femoral depots, **9 women with lipedema**, pre- and post-weight-loss | The depot contrast; the metabolic model |
| **[GSE143448](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143448)** | Isolated subcutaneous adipocytes, paired abdominal and gluteofemoral, **10 premenopausal women without lipedema** | The control test that refuted our own signature |
| **[GSE138579](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE138579)** | n = 12 | Corpus completeness |
| **[GSE193812](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193812)** | Paired-depot control data, women without lipedema | Available control cohort |
| **[GSE92742](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742)** / **[GSE70138](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE70138)** | LINCS L1000 Level 5, Phase 1 and 2 — 591,697 signatures, 25 GB | The drug repurposing screen |
| **[PRJNA940039](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA940039)** | Whole adipose, abdomen and thigh, **14 women with lipedema and 7 without** | The [matched-tissue control test](findings/whole-tissue-control.md) |
| **PRJEB94074**, **PRJNA946154**, **PRJEB57984** | Lipedema v control: adipose 4 v 4, stem cells 3 v 3, immune cells 5 v 5 | The first two in the same analysis; the third not used |
| One PRIDE proteomics deposit (PXD058489) | — | — |

**That is the entire public molecular record we can find of a disease affecting an estimated
10% of women.** We treat that scarcity as a finding in its own right.

No bulk data is rehosted. Accessions and fetch scripts are in
[`data-raw/`](data-raw/); every derived table is in
[`data-processed/`](data-processed/); every script is in [`methods/`](methods/) and
is runnable.

### 3.3 The LIPLEG re-analysis

All numbers were transcribed from the published paper (Tables 1–3, Figure 2) and
from the 125-page supplementary appendix, both held in
[`literature/`](literature/). Stage-specific response counts were re-tested for
homogeneity of odds ratios (Woolf), response-rate equality (χ²), and
procedure-count association (Fisher exact), by
[`methods/lipleg-stage/stage_heterogeneity.py`](methods/lipleg-stage/stage_heterogeneity.py).

As an arithmetic check on the transcription, our inverse-variance pooled odds ratio
comes out at 26.0 against the paper's reported 26.2.

### 3.4 The depot contrast and its controls

[`methods/depot-paired/depot_paired.py`](methods/depot-paired/depot_paired.py)
computes the paired femoral-vs-abdominal contrast within the nine lipedema
patients. [`methods/depot-paired/control_comparison_v2.py`](methods/depot-paired/control_comparison_v2.py)
computes the same contrast in the ten control women and correlates the two.

The control analysis uses the **NCBI-recomputed counts** for GSE143448, whose GSM
identifiers link directly to the series metadata — this sidesteps, rather than
attempts to correct, a subject-numbering mismatch between the authors'
spreadsheets and the GEO deposit, which we documented in
[`data-raw/GSE143448-notes.md`](data-raw/GSE143448-notes.md).

[`methods/composition-test/composition_confound.py`](methods/composition-test/composition_confound.py)
then tests, for each surviving candidate, whether its per-patient depot difference
tracks the per-patient depot shift in cell-type marker panels (myeloid,
endothelial, fibroblast, proliferation) across the nine patients.

[`methods/morgan-cross/cross_morgan.py`](methods/morgan-cross/cross_morgan.py)
cross-references the 469 candidate genes from the largest family-based study
(Morgan 2024 [21]) against the depot contrast, using the publisher's own
supplementary variant table.

### 3.5 The metabolic model

Built on **Human-GEM** (Robinson 2020 [22]; 12,677 reactions, of which 9,462 are
flux-consistent in the default medium), which is CC BY 4.0 from SysBioChalmers.

The first version used **E-Flux**: scale every reaction's flux bounds by a
GPR-resolved expression score, resolving AND as `min`. That is the version we
retracted, and §5.4 explains why. The replacement uses **model extraction**:
expression decides which reactions enter a core set, and **FASTCORE**
(Vlassis 2014 [23]) finds the smallest flux-consistent network containing that
core. Nothing is hard-blocked, so nothing needs a numerical floor. In place of the
floor sweep, the expression cut-point defining the core is swept (CPM ≥ 50 / 10 / 2).

[`methods/metabolic-model/fastcore.py`](methods/metabolic-model/fastcore.py) is our
reimplementation on scipy's HiGHS backend;
[`methods/metabolic-model/rebuild_no_floor.py`](methods/metabolic-model/rebuild_no_floor.py)
builds both depot models; [`methods/metabolic-model/audit_predictions.py`](methods/metabolic-model/audit_predictions.py)
scores the eight original predictions.

**This is not tINIT, and we say so plainly.** tINIT/ftINIT is the method the field
trusts and the one Human-GEM ships with. It is a mixed-integer program with one
binary per reaction, implemented in MATLAB inside RAVEN, and we cannot run it:
this environment has GLPK and scipy, no MATLAB and no commercial MILP solver, and
the Python port (`troppo`) will not build here. CORDA, an LP-only published
alternative, was tried first and a single build had not finished after 29 minutes
on GLPK, against six builds needed. FASTCORE is LP-only by construction and solves
in 1.8 seconds. **Getting the tINIT answer specifically needs MATLAB and Gurobi.
That is a real gap, not a solved problem.**

### 3.6 The drug screen

The whole LINCS L1000 Level 5 corpus was pulled from GEO rather than through
clue.io, and queried by
[`methods/repurposing/lincs_query.py`](methods/repurposing/lincs_query.py), with
ClinicalTrials.gov safety annotation by
[`methods/repurposing/annotate_safety.py`](methods/repurposing/annotate_safety.py).

**What we deliberately did not do: connectivity-map signature reversal.** The
standard workflow takes a disease signature and finds compounds whose signature is
its mirror image. We cannot honestly do that, because we do not have a defensible
lipedema signature — ours was refuted (§5.1) and the published ones share the
uncontrolled design that caused it. Scoring compounds against a retracted signature
produces a ranked list that looks authoritative and means nothing.

What we did instead is weaker and is stated as such: for each defensible
phenotype, name the genes that define it, fix the direction we want them moved,
and ask which compounds move them that way in a relevant cell type.

### 3.7 What was added after this paper was first written

Four analyses were run the same evening, each against a resource this paper did
not originally use. They are listed here so that the data trail stays complete.

| Added analysis | Resource it leans on | Code |
|---|---|---|
| Surfaceome and delivery-address search; single-cell deconvolution of GSE274137 | **Human adipose single-cell atlas** GSE176171 (Emont 2022 [34]) — 57,599 subcutaneous cells summed into a 14-cell-type pseudobulk reference | [`methods/depot-surfaceome/`](methods/depot-surfaceome/) |
| Set-level matrix test | **NABA matrisome** sets, 1,021 genes in ten divisions (Naba 2012 [35]), verified against Naba's own definitional relations on load | [`methods/depot-surfaceome/`](methods/depot-surfaceome/) |
| Cross-tissue specificity audit | **GTEx**, 54 tissues. GTEx's "Adipose — Subcutaneous" *is* leg fat, sampled below the patella, which is what makes the audit possible and also what makes GTEx useless as a leg-versus-abdomen control | [`methods/depot-surfaceome/`](methods/depot-surfaceome/) |
| Conservative-therapy coverage and a pre-specified 67-gene sodium panel | PubMed title counts over our own corpus, plus the ²³Na MRI literature and its reproducibility studies (Taylor 2026 [37], Bansal 2000 [39]) | [`methods/conservative-coverage/`](methods/conservative-coverage/), [`methods/sodium-handling/`](methods/sodium-handling/) |

One further piece of infrastructure was added, and it is the reason this paper
could be revised mechanically rather than by memory:
[`methods/control-contrast/`](methods/control-contrast/) reads every gene symbol
in every Markdown file in the repository and flags any passage that claims a
depot effect which moves the same way in the ten control women without saying so.
It exits non-zero, so it can gate a commit. It was written because twice a
retracted result had been left reading as live in the middle of a document, with
the retraction recorded only at the top of the file. **[C‑20]** The comparison itself is now a tested package,
[`tools/control-contrast/`](tools/control-contrast/), which will not report a depot difference in lipedema without the
same difference in control women beside it.

---

## 4. What stands

### 4.1 Operating earlier does not make liposuction work better — but patients operated earlier end up better off, and cost far less to treat

LIPLEG stratified randomisation by stage and was powered to demonstrate the effect
*within* each of stages I, II and III (~135 patients per stage, 90% power). We
confirmed this from the supplementary appendix: the design targeted that sample
size specifically so that "proof of the assumed effect can be ensured in each of
the three relevant subgroups". Baseline pain, age, stage and centre are fixed
effects in the primary MMRM model. **So stage-specific estimates exist and are
adequately powered** — which makes LIPLEG the only dataset in existence that can
speak to the timing question.

**The treatment effect does not vary by stage.**

| Stage | Liposuction responders | Conservative | OR (95% CI) |
|---|---|---|---|
| I | 61/90 (**67.8%**) | 4/42 (9.5%) | 20.0 (6.5–61.3) |
| II | 69/95 (**72.6%**) | 3/45 (6.7%) | 37.2 (10.6–130.3) |
| III | 60/93 (**64.5%**) | 3/45 (6.7%) | 25.5 (7.3–88.5) |
| **Total** | 190/278 (68.3%) | 10/132 (7.6%) | **26.3 (13.2–52.6)**, ours; the paper reports **26.2 (13.1–52.5)** |

- Woolf test for homogeneity of odds ratios: **χ² = 0.52, df = 2, *p* = 0.770.**
- Response rates 67.8 / 72.6 / 64.5%: **χ² = 1.45, *p* = 0.484.**

Anyone arguing for early operation on the grounds that it "works better" is not
supported by this trial. The authors' own conclusion is that liposuction "can be
considered in patients at all stages", and that is exactly what the data say.

**Where patients end up does vary, and a forest plot of odds ratios conceals it
completely.**

| Stage | Baseline pain | Pain at 12 months | Change (descriptive) | Change (MMRM) | Treatment difference (95% CI) |
|---|---|---|---|---|---|
| I | 5.5 | **1.8** | −3.87 | −3.76 | −4.24 (−4.99 to −3.49) |
| II | 6.4 | 2.7 | −3.69 | −3.68 | −3.85 (−4.58 to −3.12) |
| III | 6.8 | **3.1** | −3.67 | −3.41 | −3.98 (−4.87 to −3.09) |

MMRM estimated marginal means at 12 months: 1.85 / 2.37 / 2.92; all-stage mean
change −3.74.

The pain *reduction* is near-constant — **−3.87, −3.69 and −3.67 points by the
trial's descriptive analysis, a spread of 0.2** (and −3.76 / −3.68 / −3.41 in the
MMRM, where stage III is the *smallest* reduction, not the largest). The pain
patients are *left with* is not constant: **1.8 at stage I, 3.1 at stage III**,
because stage I patients start at 5.5 and stage III at 6.8. Liposuction
subtracts a roughly fixed amount of pain; where you finish depends on where you
started. A 1.3-point gap in residual pain is not a rounding error — the trial's own
definition of success was a 2-point reduction, so this is most of a clinically
meaningful unit, permanently. (On the MMRM means the gap is 1.07 points, and the
MMRM also shows stage III getting slightly *less* reduction, which strengthens
rather than weakens the point.)

**And treating late costs substantially more surgery for the same benefit.**

| Stage | Needed all 4 liposuctions | Cumulative aspirate | Course length |
|---|---|---|---|
| I | 50/85 (**59%**) | 13.8 L | 106 days |
| II | 51/92 (55%) | 16.5 L | 105 days |
| III | 76/88 (**86%**) | **18.7 L** | **126 days** |

Stage III vs stage I, odds of needing all four procedures: **OR 4.4 (2.1–9.4),
Fisher *p* = 6.6×10⁻⁵**, with **+4.8 L** more cumulative aspirate over a course
three weeks longer. Across the trial 47% of liposuction patients had an adverse
event and 8% a serious one, and those harms scale with the number of procedures and
the volume removed; the protocol itself caps aspirate at 6 L per procedure (8 L
above 80 kg) and notes this limit "is particularly important for patients in stage
III". Set against a mean 19.9-year diagnostic delay, that is a large avoidable
harm which needs no new biology to act on.

**Three honest qualifications.**

1. **This is an arithmetic case for early surgery, not a biological one.** The
   pattern is exactly what you would see if lipedema progresses on its own schedule
   and surgery subtracts a constant. To show that early surgery *alters the course*
   you would have to randomise **timing**, which LIPLEG did not do: it randomised
   treatment *within* stage.
2. **Stage is cross-sectional, not a clock.** Stage I patients were also younger
   (mean 39 vs 44), so some of the better stage I outcome could be age.
3. **Stage I does worse in two places.** Neither the SF-36 mental-health component
   (OR 2.1, 0.9–4.9) nor weight reduction (3.1, 0.6–14.9) reached significance at
   stage I, most likely a floor effect. The case for early surgery should rest on
   pain and avoided surgical burden, not on quality-of-life claims.

A secondary conclusion for trial design: **because the pain reduction is
near-constant at roughly 3.7 points regardless of stage, future primary endpoints
should be residual pain, not pain reduction.** Reduction is blind to precisely the
effect that matters.

Full analysis: [`findings/lipleg-by-stage.md`](findings/lipleg-by-stage.md).

### 4.2 What the LIPLEG appendix revealed about fibromyalgia

We obtained the 125-page appendix to find out whether the pain endpoint could be
reinterpreted. **Fibromyalgia is never mentioned. Not once, in 125 pages.** The
roughly 50% fibromyalgia overlap documented in the lipedema literature was not
recorded, not stratified and not adjusted for in the only randomised trial in the
disease. Pre-specified subgroups were age (median split), trial centre, surgeon,
and compliance with complex decongestive therapy — nothing about pain phenotype.
That confound stands unaddressed, and we think it is the largest single threat to
the interpretation of the field's only Level 1 result.

### 4.3 A quantified failure mode that much of the published literature shares

Comparing affected to spared adipose *within* lipedema patients, without running
the same comparison in women who do not have lipedema, **largely measures normal
gluteofemoral fat biology**. We established this by doing it wrong ourselves,
twice, and then testing it — the detail is §5.1 and §5.2.

We state it here, in the "what stands" section, because it is the most
transferable thing in this repository and it generalises beyond our own mistake:
the uncontrolled within-patient depot design is common in the lipedema literature.

### 4.4 Positional identity in leg fat is real and reproducible — and undruggable

*Added after first publication; full analysis in
[`findings/targeting-the-fibrotic-matrix.md`](findings/targeting-the-fibrotic-matrix.md).*

Asking the retracted depot analysis the opposite question — **where do lipedema
and control women agree?** — turns its failure into a result. A marker that is
leg-enriched in everyone, before disease and independent of stage, is exactly
what a delivery address would have to be.

**109 genes agree in both cohorts; 29 are leg-enriched.** Tightened to FDR in
both, **eight genes survive in the entire transcriptome, and every one is a HOX
or zinc-finger transcription factor** (HOXC12 leg; HOXA5, HOXA3, HOXA6, HOXA7,
HOXB8, ZNF676, ZNF728 abdomen). The largest reproducible leg enrichment anywhere
is **2.9-fold**, against the 10- to 100-fold enrichment that antibody–drug
conjugates need.

The same HOXA/HOXC code distinguishes leg muscles from one another
(Abbassi-Daloii 2023 [36]), where inter-individual variation also exceeded
inter-muscle variation. **Positional identity is one shared, undruggable code
across leg fat and leg muscle**, and it is written in the one class of molecule
that cannot be read from outside a cell.

This is why §5.6 and §5.7 matter: the targeting question was asked properly, and
it came back negative three independent ways.

### 4.5 What conservative care is and is not known to do

*Added after first publication; full analysis in
[`findings/why-current-treatments-help.md`](findings/why-current-treatments-help.md)
and [`findings/the-sodium-observation.md`](findings/the-sodium-observation.md).*

| Claim | Verdict |
|---|---|
| A conservative therapy has been shown to change a measured tissue abnormality in lipedema | **Reported twice, and weaker than it looks** — see §5.9 |
| A conservative therapy has been shown to reduce fibrosis or collagen in lipedema | **No.** Biopsies before and after diet-induced weight loss (n = 8) found most matrix genes unchanged ([PMID 39652636](https://pubmed.ncbi.nlm.nih.gov/39652636/)); no physical therapy has been studied with a biopsy (**[C‑22]**) |
| A conservative therapy has been shown to change macrophage phenotype in lipedema | **No.** Unchanged after diet-induced weight loss (n = 7, same study); never measured around any other |
| Compression's benefit rests on randomised evidence | **Partly, for symptoms only.** Seven small randomised trials, 202 women; two compare garments with none. No loss of fat holds up between groups ([details](findings/compression-therapy.md)) **[C‑23]** |
| Manual lymphatic drainage adds to compression | **Not in lymphedema, where it has been dismantled properly** (PMID 42700942, 36209432, 43055979). Untested as a separable component in lipedema |
| **Whole-body vibration has been studied in lipedema** | ~~No. Zero records~~ **Corrected 2 January 2027: yes, twice, and weakly.** Two small randomised trials, neither with a sham or untreated group ([whole-body-vibration](findings/whole-body-vibration.md)) |

The **case–control sodium elevation stands** and is the field's strongest
quantitative imaging–symptom link: skin and subcutaneous sodium raised, **calf
yes and forearm no**, brain normal, correlating with pain (ρ = 0.55) and stage
(ρ = 0.82). What does not yet stand is the claim that therapy lowers it (§5.9).

And the hole underneath all of it: **sodium has never been measured chemically in
lipedema tissue.** Every sodium datum in this disease is an MRI measurement, in a
disease where liposuction removes a mean 6,111 mL of the affected tissue per
course and discards it.

---

## 5. What we refuted, including our own work

### 5.1 Our own depot expression signature — retracted

**The original claim.** Aromatase (CYP19A1) up 2.2×, GREB1 up, ESR1 down in the
affected depot, read as local intracrine estrogen excess. This was our headline
finding and it supported what was, and remains, the dominant mechanistic
hypothesis in the field.

**It did not survive controls.** Against ten premenopausal women without lipedema
(GSE143448, isolated adipocytes, paired depots):

| Comparison | *r* (all genes) | *r* (lipedema-significant genes) | Same direction in controls |
|---|---|---|---|
| All 10 control women | 0.734 | **0.915** | **90.2%** |
| Sensitivity: 9 women, flagged weak sample pair dropped | 0.730 | **0.915** | **95.5%** |

Dropping the flagged sample makes the agreement **stronger**, not weaker.

Gene by gene, where "interaction" is the lipedema depot effect minus the control
depot effect (log2 fold-change units):

| Gene | Lipedema | Control | Interaction | Verdict |
|---|---|---|---|---|
| **CYP19A1** (aromatase) | +1.13 | **+0.68 (*p* = 0.004)** | +0.45 | **Depot biology.** Significantly raised in gluteofemoral fat in controls too |
| **GREB1** (estrogen output readout) | +0.78 | **+1.23 (*p* = 0.002)** | **−0.45** | **Worse than dead.** The gradient is *larger* in controls |
| ESR1 | −0.43 | −0.25 | −0.18 | Depot biology |
| **AKR1C1** | +0.29 | +0.26 | **+0.03** | Nearly identical to controls |
| **AKR1C2** | +0.23 | +0.23 | **+0.00** | The same in controls |
| **PIK3CG** | +0.40 | +0.27 (*p* = 0.136) | +0.13 | **Not supported.** Weak and in line with controls |
| **VEGFC** | −0.66 | **−0.72 (*p* = 0.005)** | +0.05 | Nearly identical to controls |
| FLT4 | −0.50 | −0.52 (*p* = 0.070) | +0.02 | Nearly identical to controls |
| ANGPTL8 | +1.65 | **+0.84 (*p* = 0.004)** | +0.81 | Does not survive — significant in controls too |
| COL5A1 | +0.28 | +0.09 | +0.19 | Too small to matter |
| CD163 / MRC1 / CSF1R | +0.41 / +0.41 / +0.25 | +0.83 / +0.62 / +0.53 | negative | Larger in controls — but see the composition caveat below; not comparable |

**Aromatase is higher in gluteofemoral fat in everyone.** Depot-specific aromatase
expression in human adipose tissue is established normal biology, and our contrast
rediscovered it.

Three consequences we accept:

1. **The intracrine-estrogen hypothesis is unchanged in standing** — still
   plausible, still untested. What is dead is our transcriptional support for it.
   It has to be tested on **tissue steroid concentrations against matched
   controls** by LC-MS/MS, not on depot expression. That experiment has never been
   done and is the decisive one for the hypothesis.
2. **AKR1C1/AKR1C2, VEGF-C and PI3Kγ get no support from depot expression.** All
   are at or near control values. Note what this does and does not touch: PI3Kγ as
   a *target* rests on Wolf 2022's [4] *ex vivo* reversal, which this analysis does
   not bear on at all. It simply adds nothing. The AKR1C candidacy
   (Kaftalli 2023 [24], with a 2024 author correction [25]) was already weakened by
   being unreplicated and originating with a group carrying disclosed patent
   conflicts.
3. **The VEGF-C direction remains unresolved** in the literature
   (Felmerer 2020 [26] reports it raised in lipedema patients); our depot contrast
   cannot adjudicate it, because the depot gradient is the same in controls.

Primary source: [`findings/control-tests-and-retractions.md`](findings/control-tests-and-retractions.md).
Retained for the failure mode it documents:
[`findings/depot-paired-expression.md`](findings/depot-paired-expression.md).

### 5.2 The residual candidate gene list — retired as a cell-composition artefact

After subtracting the control depot effect, a short list survived, topped by
**PRG4 (+1.41), HS3ST2 (+1.00), COL4A4 (+0.87)**. Before believing it we tested
whether the residual was real or an artefact of comparing **whole tissue** (the
lipedema cases) against **isolated adipocytes** (the controls) — because whole
tissue also contains stroma, endothelium and immune cells that the control
preparation removes by design.

Test: for each candidate, correlate its per-patient depot difference against the
per-patient depot shift in cell-type marker panels, across the nine lipedema
patients.

| Candidate | immune/myeloid | endothelial | fibroblast | proliferation |
|---|---|---|---|---|
| **PRG4** | **+0.84** | −0.78 | +0.55 | **+0.75** |
| **HS3ST2** | **+0.58** | −0.42 | +0.27 | **+0.62** |
| COL4A4 | +0.50 | +0.02 | +0.11 | +0.34 |
| TUBA1C | **+0.78** | −0.59 | **+0.77** | **+0.83** |

**30 of the top 40 candidates correlate at |*r*| > 0.5 with a non-adipocyte
composition shift; 19 of 40 with the myeloid panel alone.** Mean |*r*| across the
list: proliferation 0.46, immune 0.46, endothelial 0.38.

**The residual is dominated by cell composition, not disease biology.** Both
survivors from the earlier round fail this test. Nothing in the depot comparison
stands as a confirmed lipedema-specific effect.

This also kills a story we found tantalising: the apparent proliferation and
innate-immune signature in the residual, which sat attractively next to the
lipomatosis hypothesis (Steiner 2026 [10]), is explained by cases containing
dividing stromal and immune cells that the control adipocyte preparation does not.

**What would actually settle it:** whole-tissue paired-depot transcriptomes from
women without lipedema, prepared identically to GSE274137. GSE143448 is the best
control available and it is still the wrong tissue preparation. ~~That dataset does
not appear to exist publicly.~~ **[C‑16] Corrected 1 January 2027: it does, in PRJNA940039, and the
result above holds in it.** Control women reproduce the lipedema depot effect at r = 0.73, no gene
shows a lipedema-specific depot effect at FDR < 0.05, and none of twelve genes we had argued about
does either ([results](findings/whole-tissue-control.md)).

> **Two clarifications added after first publication. [C‑3], [C‑5]**
>
> 1. **"Does not exist" applies to the tissue preparation, not to controls.** *(Superseded by **[C‑16]**:
>    six such control women are public, in PRJNA940039.)*
>    Paired-depot data from women without lipedema is public and free — GSE143448,
>    GSE193812 and others — and running it is what retracted our own signature.
>    What does not exist is a *whole-tissue* paired-depot control cohort prepared
>    like GSE274137. An earlier chapter of this project proposed buying control
>    biopsies for "under $400k" as though no control data existed at all; that was
>    wrong and is corrected across the repository.
> 2. **The composition confound has since been measured rather than inferred.**
>    Deconvolving GSE274137 against the human adipose single-cell atlas
>    (GSE176171, Emont 2022 [34]) puts the femoral-minus-abdominal shift at
>    **−3.8 percentage points of adipocyte, +8.1 of total myeloid, −4.6 of
>    endothelial**. The correction behaves as a valid correction should: the
>    myeloid-flagged genes attenuate by a median 49% while the others do not
>    attenuate at all. It does not replace the missing dataset, and with 9
>    patients and 2 covariates there are only 6 residual degrees of freedom.

### 5.3 The Morgan 469-gene family list — no enrichment

Morgan 2024 [21] is the largest family-based genetic study in lipedema: 31
individuals, nine families, **no causative gene**, 469 candidates, with an explicit
conclusion of genetic heterogeneity. The supplementary table holds 919 variant rows
across 51 inheritance models (649 MODERATE, 157 HIGH, 35 LOW, 78 MODIFIER impact;
87 genes carry a HIGH-impact variant). 291 of the 469 genes are measurable in the
depot data.

| Test | Result |
|---|---|
| Depot-differential in lipedema | **14/291 (4.8%)** vs background 455/13,875 (3.3%) — **Fisher OR 1.49, *p* = 0.181** |
| HIGH-impact genes only | 3/44 (6.8%) — **OR 2.14, *p* = 0.178** |
| \|log2FC\| vs background | **Mann-Whitney *p* = 0.308** (median 0.097 vs 0.103) |
| Mean \|interaction\| vs background | **0.191 vs 0.193** — indistinguishable |

Of the 14 Morgan genes that are depot-differential, **10 show the same effect in
control women**. The four flat in controls (ctrl *p* > 0.1) are **TTL, HMCN2, RBMX
and RRP7A**; three of them move by only 0.15–0.20 log2 units, and HMCN2 — the one
with a real effect size (+0.79) and the only one of the four carrying a HIGH-impact
variant — has no plausible mechanism for a depot-restricted effect. The
largest-effect Morgan genes (UNC5C −2.29, APOB −1.94, NWD2 −1.38, PCLO −1.24) are all equally
depot-differential in controls. Morgan's three reported GO enrichments barely touch
the expressed transcriptome.

**How much this counts against the genes: not much, and we will not overstate it.**
A family-sequencing variant list and a depot expression contrast are different
kinds of evidence — a germline variant need not change the gene's transcript
level, and certainly need not do so differentially between depots. A positive would
have been notable; this negative is weak. What it does establish is that **there is
no cheap confirmation available**, and the Morgan candidates still require paired
tissue–blood sequencing.

### 5.4 All eight predictions of our own metabolic model

**Why it was redone.** The first version used E-Flux, which resolves AND in a gene-
protein-reaction rule as `min`, so one silent subunit zeroes an entire enzyme
complex. In this dataset that hard-blocked cytochrome c oxidase and made the model
infeasible, so a **floor** was added to the scale factor and swept across two orders
of magnitude to show the answer did not depend on the exact value. The sweep was
honest, but a hand-tuned numerical patch was sitting directly on top of OXPHOS —
the one pathway actually in dispute between Straub 2025 [14] (up) and
Santella 2026 [15] (down). It had to go.

**What the rebuild found: the two depots' metabolic networks are nearly
identical.**

| Core threshold | Femoral | Abdominal | Shared | Femoral-only | Abdominal-only | Jaccard |
|---|---|---|---|---|---|---|
| CPM ≥ 50 (strict) | 5,118 | 5,054 | 4,824 | 294 | 230 | **0.902** |
| CPM ≥ 10 (default) | 6,302 | 6,270 | 6,130 | 172 | 140 | **0.952** |
| CPM ≥ 2 (loose) | 7,303 | 7,136 | 7,075 | 228 | 61 | **0.961** |

| E-Flux prediction | Direction claimed | Survived the floor sweep? | Survives now? |
|---|---|---|---|
| Fatty acid biosynthesis | up | ✅ | ❌ |
| Glycolysis / gluconeogenesis | up | ✅ | ❌ |
| ROS detoxification | up | ✅ | ❌ |
| Fatty acid oxidation | down | ❌ | ❌ |
| Oxidative phosphorylation | down | ❌ | ❌ |
| TCA cycle | down | ❌ | ❌ |
| Carnitine shuttle | down | ❌ | ❌ |
| Pentose phosphate pathway | up | ❌ | ❌ |

**Zero of eight**, including all three that survived the floor sweep. **None of the
eight predicted subsystems** is over-represented among the reactions only one
depot's transcriptome supports, at any threshold, at anything approaching
significance (smallest *p* across the eight: 0.19). Other subsystems do come up
significant — at the strict threshold, bile acid biosynthesis (20 vs 1, OR 16.7,
*p* = 1.4×10⁻⁴), vitamin E metabolism (0 vs 12, *p* = 4.3×10⁻⁵) and transport
(*p* = 7.9×10⁻⁴); the full table is
[`data-processed/metabolic-model/nofloor_structural_enrichment.csv`](data-processed/metabolic-model/nofloor_structural_enrichment.csv).
We do not interpret them: they move between thresholds, they are not what the model
was built to test, and the transport result below shows how the algorithm
manufactures this kind of row. Flux contrasts at the loose
threshold are negligible: glycolysis log2FC **+0.028**, OXPHOS **+0.010**, TCA
**−0.093**. Biomass flux is **identical to thirteen decimal places** in both depots
(89.12458667755466 vs 89.12458667755476).

Two rows we report rather than bury. Fatty acid biosynthesis shows log2FC −28,
which looks dramatic and is not: it is a degenerate ratio where one side is
numerically zero in the chosen pFBA optimum, and carries no information. And
**transport reactions** are over-represented among femoral-only reactions at the
loose threshold (169 vs 33, OR 2.43, *p* = 0.0043) — almost certainly an artefact,
because FASTCORE pulls in whatever transport steps are needed to connect core
reactions, so a slightly larger core on one side drags in more transport. Nothing
should be built on it. Estrogen metabolism appears with six femoral-only reactions
and zero abdominal-only, but *p* = 0.35, and the depot-estrogen story was already
refuted in §5.1; it is noted only because reporting one significant row and hiding
the rest would be dishonest.

**A limitation worth stating plainly.** At the strict and default thresholds the
extracted network cannot sustain biomass flux at all; only the loose threshold
gives a functional model. Thresholding expression strictly produces a network that
is not a viable cell. That is not a bug in this pipeline — it is a general
limitation of expression-only contextualisation, the same brittleness that forced
the floor in the first place surfacing somewhere else. **Anyone reading a published
expression-contextualised tissue model should ask whether it was checked.**

**What this means for the OXPHOS contradiction.** The E-Flux model, with its floor,
leaned "down" but not robustly. The no-floor model says the transcriptomes do not
distinguish the depots on OXPHOS at all (log2FC +0.010). Our earlier conclusion was
that the contradiction "is probably not resolvable from expression data." This
strengthens it: **it is not resolvable from expression data.** Settling it needs
respirometry — Seahorse or Oroboros — on paired depot biopsies.

> **The contradiction itself may not exist. [C‑17]** Santella's abstract and discussion say OXPHOS genes are
> down. The same paper's Table S2 lists all 49 significant OXPHOS genes as higher in lipedema, and our
> re-analysis of its public reads agrees with the table. So the conflict may lie between one paper's abstract and
> its own results, rather than between two studies. We cannot be sure which of the two its authors
> intended. Higher expression is also not proof of higher respiration, so the measurement is still needed
> ([details](findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)).

Both versions are kept: [`findings/metabolic-model.md`](findings/metabolic-model.md)
and [`findings/metabolic-model-superseded-eflux.md`](findings/metabolic-model-superseded-eflux.md),
so the parameter problem is documented rather than quietly fixed.

### 5.5 The Src-inhibitor hypothesis in our own drug screen

Src phosphorylates VE-cadherin and drives its internalisation, so Src inhibitors
should protect the endothelial barrier — and given Strohmeier 2022 [3], that was
the most attractive story available to us. Saracatinib is strongly anti-fibrotic in
adipose stem cells (selectivity +4.71) but scores **−0.20 in endothelium**;
bosutinib (−1.04) and ponatinib (−0.75) are also negative; dasatinib has a high
median (+2.16) but swings to −1.41 at its worst dose and is therefore not
reproducible. **There is no Src convergence.** Recorded because we wanted it to be
true.

### 5.6 CD248, the last surface candidate — retired under composition correction

*Added after first publication. **[C‑6]***

Of the 29 reproducibly leg-enriched genes (§4.4), **CD248 / endosialin was the
only cell-surface candidate**: a real pericyte and activated-fibroblast antigen,
abundantly expressed (mean log2CPM 8.6), with a fibrosis literature and
antibodies that have been through oncology trials.

| Gene | Raw log2FC | Composition-adjusted | Verdict |
|---|---|---|---|
| ~~**CD248**~~ | +0.72 (*p* = 0.00021) | **+0.48 (*p* = 0.065)** | **Retired.** Attenuates 34% and loses significance; its leg enrichment was substantially the depot's stromal and myeloid content |
| **CACNA2D1** | +1.12 (*p* = 7.3×10⁻⁵) | **+1.53 (*p* = 0.00094)** | **Strengthens.** Not composition |
| HOXA5 | −2.13 | −2.20 (*p* = 2.1×10⁻⁵) | Unchanged. Positional identity is not composition |

Then the harder test. **Of the 18 genes that survive composition correction, not
one ranks first in leg fat across GTEx's 54 tissues.** Every one is more abundant
somewhere else in the body, against ADIPOQ — rank 1, 4,664× the median tissue —
as the calibrator for what restriction actually looks like. A systemic drug meets
every tissue, so this is the bar an address has to clear, and nothing clears it.

**On CACNA2D1, where we have to redline our own enthusiasm. [C‑7]** α2δ-1 is the
binding site through which gabapentin and pregabalin act; it is leg-enriched
~2-fold in **both** cohorts, abundantly expressed, stable across weight loss, and
absent from the entire lipedema literature. ~~That made it the observation most
worth someone else's attention.~~ The GTEx audit then measured what the
enthusiasm had assumed: **CACNA2D1 ranks 12th of 54 tissues, sits at a third of
skeletal muscle, and 34 of the 54 tissues express it at more than half the
leg-fat level.** It is categorically **not an address**. What remains is a
mechanistic question about regional pain — worth measuring α2δ-1 protein and
correlating CACNA2D1 against the existing sodium-MRI pain cohorts — and
**nothing in this repository is a reason for anyone to take a gabapentinoid**:
it is messenger RNA, in nine women, in fat rather than nerve, with no protein
measured and no link to symptoms tested.

### 5.7 The matrix programme, tested as a set, and absent

*Added after first publication. **[C‑8]***

A gene-by-gene negative is weak evidence of absence: a coordinated 10% shift
across 300 matrix genes would be invisible to a thousand separate *t*-tests and
would still be real biology. So the set-level test that could have overturned it
was run, over all **1,021 NABA matrisome genes** (Naba 2012 [35]) in ten
divisions, competitively — is the set shifted *relative to the rest of the
transcriptome*?

| Set | Lipedema (*p*) | Control women (*p*) | Composition-adjusted (*p*) |
|---|---|---|---|
| Matrisome, all 1,021 | +0.045 (**0.0053**) | +0.089 (**2×10⁻¹⁵**) | −0.035 (0.0080) |
| **Core matrisome** | +0.006 (**0.95**) | +0.038 (0.017) | −0.058 (0.023) |
| Matrisome-associated | +0.063 (**0.00063**) | +0.112 (**2×10⁻¹⁵**) | −0.022 (**0.10**) |
| ECM regulators | +0.066 (0.0079) | +0.082 (1×10⁻⁵) | −0.016 (**0.90**) |

**Three independent things kill it.** The structural matrix — collagens,
glycoproteins, proteoglycans, basement membrane — is flat (*p* = 0.95); the shift
that exists is **larger in women without lipedema**, which is this repository's
own documented failure mode recurring at set level; and it disappears under
composition correction, because the apparent programme was myeloid cells
secreting what myeloid cells secrete. And +0.045 log2FC is a **3%** difference
anyway. Gene by gene the same answer: no fibrillar collagen up, **no
crosslinking programme** (LOX −0.03, LOXL2 −0.10, TGM2 −0.18), no hyaluronan
programme, and **FAP — the one stromal antigen with a mature targeting toolbox —
flat and barely expressed** (log2FC −0.12, FDR 0.63, mean log2CPM 3.5).

**This bears directly on §8.** The experiment we want to run is an anti-fibrotic
one, and the affected depot does not run a transcriptional fibrosis programme
*relative to the spared depot*. That is not a contradiction — the published
case-versus-control histology does show interstitial fibrosis rising with stage
(Kruppa 2023 [11]), and collagen accumulates in the thigh and not the abdomen —
but it does mean the fibrosis §8 targets is a **case-versus-control** phenotype
measured in tissue, not a depot contrast measured in transcripts. Anyone citing
§8 should cite it that way.

### 5.8 The blunted VEGF-C buffering reading — withdrawn

*Added after first publication. **[C‑9]***

The mouse chain is strong: interstitial sodium → mononuclear phagocytes →
TonEBP/NFAT5 → VEGF-C → lymphatic clearance (Machnik 2009 [40]). Because
Cifarelli found **lower** VEGF-C in thigh tissue while Felmerer [26] found
**higher** serum VEGF-C, this project read low tissue VEGF-C in a sodium-loaded
depot as **a lipedema-specific failure of macrophage buffering** — the lesion
that would let sodium accumulate.

~~That reading is a lipedema mechanism.~~ **It is not. [C‑9]** `VEGFC` is down in
the affected depot (−0.65, FDR 0.020) **and down by the same amount in women
without lipedema** (−0.72, *p* = 0.005). The same is true of the one GAG gene
that moves: XYLT1, the rate-limiting enzyme of glycosaminoglycan initiation, is
up in the affected depot (+0.62, FDR 0.012) and up in controls too (+0.43,
*p* = 0.069).

What replaces it is more interesting and fits the rest of this paper:
**gluteofemoral fat is constitutionally a low-VEGF-C, high-GAG-initiation depot,
in everyone.** If VEGF-C is the clearance arm and GAG chains are the store, the
leg is the depot with the least clearance and the largest store *before any
disease exists* — a **positional** explanation for why lipedema's sodium is
regional (calf yes, forearm no, brain no). It is the same answer §4.4 reached
about targeting, and it is a hypothesis from a post-hoc reading of a
pre-specified panel, not a finding.

Two further things the panel did **not** find: NFAT5 itself is flat (−0.07,
FDR 0.31), and the TonEBP target set does not move together — SLC5A3 down,
AKR1B1 up, AQP3 up, AQP1 flat. That is scatter, not an osmotic programme. TonEBP
acts by nuclear translocation, so a transcript test is the wrong assay; staining
nuclear NFAT5 in CD68⁺ cells against measured sodium is the right one.

### 5.9 "Conservative therapy lowers tissue sodium" — reported, not established

*Added after first publication. **[C‑10]***

| Study | Disease | Change in skin sodium | Measurement limit | Clears it? |
|---|---|---|---|---|
| Nöll 2026 [7], one 1-hour MLD session, n = 15 | Lipedema | 17.7 → 14.8 = **−2.9 mmol/L** (*p* = 0.001) | **3.82 mmol/L** reproducibility coefficient (Taylor 2026 [37], same tissue, different site) | **No** |
| Donahue 2022 [38], 6 weeks multimodal physical therapy, n = 5 | Lipedema | 14.2 → 13.0 = **−1.2 mmol/L** (*p* = 0.059) | 3.82 mmol/L [37] | **No**, and not significant **[C‑23]** |
| Taylor 2026 [37], ≥5 decongestive sessions, n = 11 | **Lymphedema** | **−4.32 mmol/L** (*p* = 0.027) | 3.82 mmol/L, measured in that study's own controls | **Yes, by design** |

The only lipedema therapy effect published is **smaller than the only published
reproducibility limit for the measurement**. A paired change can be reliable
within a cohort while being unusable in an individual, and a reproducibility
coefficient is not strictly transferable between sites — but it is the only
yardstick published, and nobody has published one for the site that reported the
effect.

Worse, and 25 years old: after calf exercise, ²³Na **image intensity rose
34 ± 7% while the calculated sodium concentration did not change at all**, which
the authors attributed to a change in sodium–macromolecular interaction rather
than in sodium content (Bansal 2000 [39]). **A one-hour hands-on intervention is
exactly the setting where that confound applies, and no lipedema study has
excluded it.**

So: a hypothesis worth a trial, with the trial design already obvious — scan
untreated participants twice to establish the limit *first*, then ask whether
therapy exceeds it. Not an established fact.

---

## 6. The drug screen, and precisely what it can support

### 6.1 The cytotoxicity artefact we had to control for, and initially did not

A naive "mean z-score in the wanted direction" **ranks cytotoxic compounds first.**
Protein-synthesis inhibitors push most transcripts down, so any anti-fibrotic
panel — which wants collagens down — scores them highly: collagen falls because the
cell is dying, not because fibrosis was treated. On the first pass of this analysis
the adipose-stem-cell list was topped by **thiostrepton, cephaeline and puromycin**,
which is exactly that artefact.

The reported score is therefore a **selectivity** score: the panel score minus the
mean of the same score recomputed on 2,000 sign-matched random gene sets drawn from
the same signature, divided by its standard deviation. A compound that moves
everything scores ~0. Every row also carries `global_magnitude` (mean |z| across all
12,328 genes) so blunt instruments stay visible — thiostrepton's is 1.03 and
puromycin's 0.88, against ~0.5–0.6 for the clean hits. A compound is called
**reproducible** only if it was tested at more than one dose/time and helped in
**every** one.

This matters beyond our screen, and it is why the experiment in §8 has a mandatory
viability arm.

### 6.2 What each panel returned

| Phenotype | Cell type | Compounds screened | Reproducible hits | Verdict |
|---|---|---|---|---|
| Fibrosis / stromal activation | **ASC** — adipose-derived stem cells | 2,345 | **56** | The only productive panel |
| Endothelial barrier failure | **HUVEC** — primary human endothelium | 168 | 5, all weak | **Failed** |
| Macrophage accumulation | **THP1** — monocytic line | 371 | 1 (dexamethasone) | Adds nothing |
| Interstitial sodium | none exists | — | — | Not addressable; not faked |

That LINCS contains **adipose-derived stem cells** at all is genuine luck: ASC is
the exact cell type the entire *in vitro* lipedema literature uses.

**Fibrosis in ASC — the productive panel**, ranked by how much human safety data
already exists:

| Compound | Mechanism | Selectivity | Global \|z\| | Trials | Max phase |
|---|---|---|---|---|---|
| **pravastatin** | HMG-CoA reductase | **+2.85** (min +2.47) | 0.61 | **181** | **4** |
| **ruxolitinib** | JAK1/2 | +2.56 (min +2.07) | 0.46 | 458 | 4 |
| vinorelbine | vinca alkaloid (cytotoxic) | +2.29 | 0.54 | 564 | 4 |
| **saracatinib** | Src/Abl | **+4.71** (min +4.04) | 0.73 | 35 | 3 |
| enzastaurin | PKCβ | +2.40 | 0.51 | 51 | 3 |
| vorinostat | HDAC | +1.32 (min +0.51), **n = 7** | 0.89 | 279 | 3 |
| **GDC-0941 (pictilisib)** | **PI3K** | **+4.02** (min +3.42) | 0.86 | 17 | 2 |
| apigenin | flavonoid | +3.23 | 0.53 | 17 | 2 |
| **GSK-429286A** | **ROCK1/2** | **+3.41** (min +3.15) | 0.60 | 0 | — |
| latrunculin-b | actin depolymeriser (tool) | +5.35 | 0.66 | 1 | — |

**Pravastatin is the pick, and not because it scores highest** — saracatinib and
pictilisib both score higher. It is the only compound combining a reproducible,
selective, non-cytotoxic anti-fibrotic signal in the right cell type with four
decades of human safety data **in exactly the population that gets lipedema**:
middle-aged women, taken daily for years, with known and manageable harms.

Two mechanism classes are worth more than their individual compounds:

- **PI3K.** Pictilisib scores +4.02 in a screen whose reasoning shares nothing with
  the mechanistic argument for PI3Kγ inhibition from Wolf 2022 [4]. **Two
  independent lines pointing at the same node is the most interesting thing in this
  analysis** — and it is still only transcriptional, in 2D, in cells from people
  without lipedema. **Two lines, not three. [C‑4]** A third line was once claimed:
  PIK3CG raised in the affected depot, read as independent human corroboration of
  the target. ~~That is independent corroboration.~~ The ten control women give
  +0.27 (*p* = 0.136) against +0.40, so it is in line with normal leg fat and
  corroborates nothing (§5.1). Wolf 2022's *ex vivo* result is untouched by this;
  it never rested on depot expression.
- **ROCK.** GSK-429286A scores +3.41 and is a tool compound, but ROCK inhibitors are
  approved (ripasudil and netarsudil as eye drops, fasudil in Japan and China) and
  ROCK inhibition is a textbook anti-fibrotic mechanism. The awkward fact, reported
  rather than buried: **fasudil itself scored −1.52** in this panel, on a single
  signature. Either the class effect is real and fasudil's one signature is noise,
  or the ROCK result is noise. One experiment separates them.

**Endothelial barrier — the screen failed for this phenotype.** Only 5 of 168
compounds were reproducible and all five are weak (selectivity +0.55 to +1.92).
Worse, **CDH5 — the gene the whole phenotype rests on — is not directly measured by
L1000**; it is computationally inferred from the 978 landmark genes, and of the
barrier panel only TJP1, NOS3 and ICAM1 are measured. Only dacomitinib has real
human data and it has the weakest effect of the five. 168 mostly-kinase-inhibitor
compounds against an inferred readout is not enough. This phenotype has to be
attacked with the conditioned-medium ECIS/transwell assay, not with public data.

**Macrophages — one hit, already known.** 1 of 371: dexamethasone (+1.36, min
+0.60). A glucocorticoid suppressing a myeloid inflammatory panel is the most
expected result possible. It is reassuring that the method finds it and finds
little else, but it adds nothing, and THP1 is a monocytic leukaemia line, not the
CD163⁺/CD206⁺ tissue macrophage phenotype seen in lipedema.

**Interstitial sodium — not addressable, and not faked.** The best-replicated
abnormality in the disease has no transcriptional readout and no relevant cell model
in LINCS. A gene panel could have been assembled (SCNN1A/B/G, SLC9A1, NFAT5, SGK1,
AQP1/3) and would have produced a ranked list. That list would have been
meaningless, so it was not produced.

### 6.3 How weak is all of this? Precisely this weak

In descending order of seriousness, and these are the constraints that define what
§8 is for:

1. **These are immortalised and primary cells in 2D monolayer.** The 2026 review of
   *in vitro* lipedema models (Soni & Abbott 2026 [27]) documents that estrogen
   responses in lipedema ASCs are **absent or reversed** between 2D and 3D. Any hit
   here may invert in tissue. This alone makes every candidate hypothesis-generating
   only.
2. **No lipedema cells were used.** LINCS contains none. We asked what moves a
   phenotype in healthy cells, not what corrects it in diseased ones.
3. **A transcriptional change is not a functional change.** Lowering COL1A1 mRNA is
   not reduced fibrosis. That needs hydroxyproline or second-harmonic imaging.
4. **Most hits rest on two signatures** (two doses at one timepoint). *n* = 2 with
   consistent sign is the minimum bar, not a strong one. Vorinostat's *n* = 7 is the
   only well-sampled hit and it is mid-table.
5. **Many panel genes are inferred, not measured.** Tagged per panel; the barrier
   panel is worst affected.
6. **ClinicalTrials.gov counts measure familiarity, not efficacy.** A drug with 400
   trials is one we could test sooner, not one more likely to work.

Full analysis, with every row: [`findings/drug-repurposing.md`](findings/drug-repurposing.md)
and [`data-processed/repurposing/`](data-processed/repurposing/).

---

## 7. What we concluded from all of it

### 7.1 Five methodological conclusions, which we think are the most portable result

1. **Always run the control depot comparison before believing a depot signature —
   including ours.** Public paired-depot data from women without lipedema already
   exists free in GEO (GSE143448, GSE193812 and five others).
   `control_comparison_v2.py` is the gate. An earlier version of our own strategy
   chapter proposed spending "under $400k" recruiting twenty control women; that
   was wrong, because the data was already public and free.
2. **Check cell-composition confounding before interpreting bulk tissue.** A gene
   that tracks myeloid content is telling you about sample composition.
3. **A contextualised metabolic model that needs a hand-tuned parameter to stay
   solvable is telling you something.** Ours was propping up the one pathway in
   dispute. Removing it removed the result.
4. **Control for cytotoxicity before ranking compounds by a transcriptional panel.**
   Protein-synthesis inhibitors push everything down, so any "reduce collagen" screen
   ranks poisons first. Ours did, until it was fixed.
5. **Future lipedema trials should use residual pain, not pain reduction.**

### 7.2 Where the biology actually stands, after our own negatives

**The mechanistic model we would still bet on** — and it is a hypothesis, not an
established model — is a depot-restricted stromal activation that secretes an
unidentified factor, which disassembles endothelial adherens junctions
(VE-cadherin down), producing capillary leak and fragility, interstitial protein
and sodium accumulation, macrophage recruitment, nociceptor sensitisation,
adipocyte hypertrophy and finally fibrosis, in a self-reinforcing loop. It accounts
for depot specificity, female restriction, the three onset windows (puberty,
pregnancy, perimenopause), male cases under hyperestrogenism, the metabolic paradox
(the depot is healthy fat behaving badly, not sick fat — Cifarelli 2025 [28],
Poojari 2026 [29]), the pain pattern, the sodium findings, and why weight loss does
not fix the depot.

**The two load-bearing unknowns are the identity of the secreted factor, and
whether the initiating lesion is genetic (somatic) or purely hormonal.** Both are
addressable with tissue that is currently incinerated.

Our negatives constrain this picture in specific ways:

- The intracrine-estrogen arm has **no transcriptional support** and must be tested
  on tissue steroid concentrations by LC-MS/MS against matched controls (§5.1).
- The somatic-mosaicism arm has **no cheap confirmation** and needs paired
  tissue-versus-blood deep sequencing at ≥500× coverage, which has never been
  attempted in lipedema (§5.3).
- The OXPHOS arm is **not resolvable from expression data** and needs respirometry
  (§5.4).
- The barrier arm **cannot be screened from public data** and needs the
  conditioned-medium assay built properly (§6.2).
- The sodium arm is **positional before it is pathological**: the leg is a
  low-VEGF-C, high-GAG-initiation depot in everyone, so the disease-specific
  question is what *loads* the store, not what builds it (§5.8). Settling it needs
  sodium measured chemically in aspirate, which has never been done (§4.5).
- The fibrotic arm is a **case-versus-control tissue phenotype, not a depot
  one**, and there is no matrix programme or surface address to aim at (§5.6,
  §5.7).

Two things in this picture were corrected rather than constrained. **[C‑11]** The
claim that rising macrophage content in the affected depot dissolves the M1
-versus-M2 contradiction ~~follows from our own data~~ **does not**: CD163 rises
*more* in control women (+0.83, *p* = 0.018) than in patients (+0.41,
*p* = 0.030) in the same contrast, and every other macrophage marker behaves as
the +8.1-point myeloid composition shift predicts. **Our depot data cannot speak
to macrophage polarity at all.** The methodological point — that the marker panel
a study picks decides whether it reports "M1" or "M2" — stands on its own logic,
and the macrophage half of this model rests entirely on published histology and
cytometry (Wolf 2022 [4], Felmerer 2020 [26], von Atzigen 2023 [41]), not on
anything we computed.

Every one of those is a wet-lab experiment. **That is the conclusion that decides
what we do next.**

Full strategy, with costings per route:
[`knowledge-base/12-cure-strategy.md`](knowledge-base/12-cure-strategy.md),
[`knowledge-base/13-three-routes-to-a-cure.md`](knowledge-base/13-three-routes-to-a-cure.md).

### 7.3 What is open and tractable

| Question | What would settle it | Status |
|---|---|---|
| **Is early intervention disease-modifying?** | A trial that randomises **timing** and follows for years | **[NCT05284266](https://clinicaltrials.gov/study/NCT05284266)** — The National Lipedema Study, Haraldsplass Deaconess Hospital, Norway, n = 220, randomised early vs late liposuction after a conservative-treatment phase. Active, not recruiting; primary completion estimated October 2026, full completion December 2027. **On our analysis it is the single most important lipedema trial running** |
| **Does affected fat make its own estrogen?** | **Tissue steroid concentrations** vs matched controls by LC-MS/MS — not expression | Untested. Our expression attempt failed and is retracted |
| **Is OXPHOS up or down?** | **Respirometry** on paired depot biopsies | Not resolvable from expression data. Three re-analyses now say so **[C‑17]** |
| **Is there a somatic driver?** | Paired tissue-vs-blood deep sequencing, ≥500×, n ≈ 50 | Never attempted at that depth in paired tissue and blood. [Our scan of public RNA-seq reads](findings/whole-tissue-control.md#5-overgrowth-mutations-nothing-found-and-limited-power-to-find-it) found no common overgrowth mutation but could miss small clones |
| **Does anything reduce adipose fibrosis?** | **A 3D spheroid assay with hydroxyproline and a viability co-readout** | **Specified, costed, and the subject of §8** |
| **Is the macrophage phenotype M1 or M2?** | One stage × depot immunophenotyping study | Probably dissolves once stage is specified. **Our depot data cannot contribute** — the markers track the composition shift (§7.2, **[C‑11]**) |
| **Do ASCs have raised or reduced adipogenic capacity?** | Multi-site protocol standardisation | Three papers, three answers. Protocol heterogeneity, not biology |
| **Does the matrix contain a lipedema-specific protein?** | **ECM mass spectrometry, lipedema vs non-diseased tissue** | Funded and running: Huang (Stanford) & Bunnell (UNTHSC), Lipedema Foundation LF5522. No results published. **The single study most likely to overturn §5.7** |
| **Is sodium in lipedema tissue actually elevated, chemically?** | Ion chromatography or dry ashing on paired aspirate, against the same patient's ²³Na MRI | **Never done.** The tissue is removed by the litre and discarded (§4.5) |
| **Is α2δ-1 (CACNA2D1) relevant to lipedema pain?** | α2δ-1 protein in lipedema tissue; CACNA2D1 against the existing sodium-MRI pain cohorts | **Untouched by the literature.** A mechanistic question about regional pain, **not a target** — it ranks 12th of 54 GTEx tissues (§5.6) |

### 7.4 And one conclusion about this repository itself

~~**A fourth re-analysis of public data is not worth doing.**~~ **This was written
before four more were run, the same evening, and it was wrong as a general
statement. [C‑2]** What the four showed is where the line actually falls.

- **Asking the depot contrast a disease question is finished.** Two rounds, two
  refutations, with the second explaining the first, and a third in matched tissue **[C‑16]**.
- **Asking it a different question was worth it.** Inverting the filter to look
  for agreement rather than residual produced §4.4, and the three tests that
  could have overturned it — composition correction, the matrisome set test and
  the GTEx audit — each came back negative independently (§5.6, §5.7). Three
  independent negatives on one question is a settled question, which a single
  negative is not.
- **The limit is the data, not the appetite.** ~~The public molecular footprint of
  this disease is two usable GEO series and one proteomics deposit. Every further
  analysis has had to borrow its control arm from another tissue preparation,
  another cohort or another atlas.~~ **That overlooked four sequencing projects, one with control women
  in the same tissue. [C‑16]** We have [now tested it](findings/whole-tissue-control.md): no lipedema-specific gene,
  blood and mouse-RNA contamination in that dataset, and no site-matched controls in another.

**That is a useful thing to have established cheaply, and it is still the reason
the next move is a wet-lab pilot rather than more computation** — not because
computation is exhausted, but because the questions that remain need protein,
tissue and a measurement that is not a transcript.

---

## 8. The experiment we want to run

### 8.1 Why this experiment, and why now

The repurposing screen (§6) produced three mechanistically distinct anti-fibrotic
candidates in adipose-derived stem cells: **pravastatin** (HMG-CoA reductase), a
**ROCK inhibitor**, and **pictilisib** (PI3K). All three are transcriptional hints
in flat culture, in cells from people without lipedema. Two of the three have
independent reasons to be taken seriously — PI3K because a PI3Kγ inhibitor already
reversed a lipedema cellular phenotype *ex vivo* (Wolf 2022 [4]), and ROCK because
the class is approved and anti-fibrotic in other tissues — and one, pravastatin, is
interesting precisely because it is boring: four decades of safety data in
middle-aged women.

The question the screen cannot answer is the only one that matters: **does any of
them reduce actual collagen in three-dimensional adipose-stromal tissue?**

> **One qualification added after first publication. [C‑8]** The fibrosis this
> experiment targets is the **case-versus-control** phenotype measured in tissue
> (Kruppa 2023 [11]; collagen accumulating in the thigh and not the abdomen), not
> a depot transcriptional programme — because §5.7 shows there is no such
> programme. That does not change the experiment, which was always a
> TGF-β1-driven fibrosis model rather than a lipedema-signature model, but it
> changes what may be claimed for it.

Three features of the problem fix the design.

1. **2D would not be worth running.** Soni & Abbott 2026 [27] document that
   responses in lipedema ASCs invert between 2D and 3D. A 2D confirmation of a 2D
   hint is not evidence.
2. **mRNA would not be worth measuring.** The whole point is to stop measuring
   transcription. Hydroxyproline is collagen protein.
3. **A result without a viability arm is uninterpretable.** Our own screen was
   initially topped by thiostrepton and puromycin because they kill the cell and
   collagen falls with it (§6.1). We will not repeat our own mistake in the wet lab.

### 8.2 The design

In one sentence: spheroids of human adipose-derived stem cells from three unrelated
female donors are driven into fibrosis with TGF-β1, treated for seven days with
pravastatin, a ROCK inhibitor or pictilisib across five half-log concentrations each,
and read out as **hydroxyproline per µg DNA** with a **viability assay in parallel
wells**. The specification, element by element, is the table below; the success
criterion is fixed in advance and is the last row.

| Element | Specification | Why |
|---|---|---|
| Cells | Human adipose-derived MSC, **3 unrelated female donors**, passage ≤5 | Donor variation in ASC behaviour is large, and single-donor results are the main reason this literature contradicts itself. One donor is not a result |
| Format | **Spheroids**, 5,000 cells/well, ultra-low-attachment round-bottom 96-well, 100 µL | 3D, for the reason above |
| Fibrotic stimulus | **TGF-β1, 10 ng/mL**, from day 3, refreshed every 48 h | Without it there is no fibrosis to reduce. This is the single most commonly omitted control in this kind of work |
| Compounds | Pravastatin 0.1–30 µM; ROCK inhibitor 0.03–10 µM; pictilisib 0.01–3 µM — **5 half-log concentrations each**, DMSO ≤0.1% | A single concentration cannot distinguish a real effect from a toxic one |
| Treatment window | Day 3 → day 10 (7 days) | Long enough for matrix turnover |
| **Primary readout** | **Hydroxyproline per µg DNA**, on pools of 6 spheroids | Collagen protein, normalised to cell content |
| **Mandatory co-readout** | **CellTiter-Glo 3D viability**, parallel wells | **Non-negotiable.** See §8.1 |
| Free extra | Brightfield spheroid diameter, days 0/3/7/10 | Costs nothing, catches gross toxicity early |
| Success criterion | **≥30% reduction in hydroxyproline/DNA with <20% viability loss, in ≥2 of 3 donors** | Fixed in advance |

**Scale:** 16 conditions (3 compounds × 5 doses + TGF-β1-alone control) × 3 donors,
6 spheroids per hydroxyproline pool and 6 replicate wells for viability → ~8
spheroid plates, ~48 hydroxyproline samples, ~300 viability wells.

**Time:** roughly 6–8 weeks of hands-on work for someone who already knows primary
cell culture, which in practice means 3–4 calendar months.

### 8.3 What it costs

Approximately **$8,300 in consumables** — the full itemised bill, with vendor
catalogue numbers and the items where a vendor hides prices behind a sign-in marked
as estimates rather than quotes, is in
[`knowledge-base/17-what-the-experiment-costs.md`](knowledge-base/17-what-the-experiment-costs.md).
The large items are the cells ($722.75 × 3 donors), CellTiter-Glo 3D ($789), ULA
spheroid plates ($692), TGF-β1 ($224) and plate-reader time (~$504). Call it
$7,000–9,000 depending on what medium and glassware a host lab already has.

**That is consumables only. It buys no labour, no equipment and no lab.** Having a
CRO run it is $30,000–75,000 over 4–7 months, of which materials are under 20%; the
rest is 250–400 hours of a skilled scientist's time at commercial rates.

### 8.4 It is a pilot. It is designed to kill candidates cheaply

We want to be unambiguous about this, because overstating it would waste a
collaborator's time.

**Three donors with six-spheroid pools detects a large effect reliably and a
moderate one not at all.** It is not powered, it has no formal sample-size
calculation, and it is not designed to establish efficacy. It cannot establish
that pravastatin, a ROCK inhibitor or pictilisib does anything for lipedema. It is
not in lipedema cells — commercially available ASCs come from donors without the
disease — and it is not in a tissue that contains endothelium or macrophages, which
on our own mechanistic reading are where the disease lives.

What it is: **a cheap filter at the stage where a cheap filter is the right
instrument.** Three transcriptional hints go in; the ones that do not reduce
collagen protein in 3D come out and are retired.

### 8.5 What we expect to learn, either way

**If it is negative** — no compound reduces hydroxyproline/DNA by ≥30% without
viability loss in ≥2 of 3 donors — then the leading output of the LINCS screen is
retired for roughly $8,300 instead of being carried forward into a $30,000–75,000
study or an explant experiment. We would publish that negative here with the same
prominence as the retractions in §5, and we would update one specific belief: that
the ASC fibrosis panel was the productive one. If pictilisib in particular fails, it
weakens the PI3K convergence that we currently call the most interesting thing in
the analysis — not Wolf 2022's *ex vivo* result, which stands on its own data, but
our independent line toward it.

**If it is positive for any compound** — a dose-responsive reduction in collagen
protein with viability preserved, in at least two donors — then this is the first
functional, protein-level evidence that anything reduces lipedema-relevant adipose
fibrosis. It would convert a transcriptional hint in a cancer-adjacent cell line
into a result worth building on, and it would justify the next three things in
order: repeating it in **lipedema-donor** ASC spheroids, moving to human adipose
explants that contain endothelium and immune cells, and — for pravastatin
specifically — looking at the women who are already taking it.

**If the result is mixed, which is the likeliest outcome**, the dose-response
curves and the viability co-readout tell us which arm to keep. That is the ordinary
business of a pilot and it is why the design has five concentrations rather than
one.

A note on what a positive result would and would not mean clinically: **nothing in
this experiment is evidence that anyone should take a statin for lipedema.** It is
a dish.

### 8.6 The constraint that actually decides this, and it is not money

**One person with no institution cannot run this, and the binding constraint is
not the $8,300.**

Human primary cells require **BSL-2 containment** and a biosafety form approved by
an **Institutional Biosafety Committee**. Institutional policy is uniform on this.
A private individual has no IBC and cannot obtain one. The obvious workaround does
not work either: BioCurious, the best-known community biology lab, has a tissue
culture facility that is explicitly BSL-1 only, and says so. Most suppliers also
require an institutional or business account and will not ship primary human cells
to a residential address. Equipping a compliant space privately means roughly
$50,000–90,000 in capital before certification, waste contracts and training — and
doing human-cell work untrained is a real hazard to whoever else is in the
building, not a paperwork problem.

**So a partner is not optional, and the next move is recruitment, not
procurement.** The cash contribution on offer is the consumables bill above; what
we are asking for is a lab that already has the cells, the incubators, the
biosafety approval and the trained hands.

The three groups we think are best placed to do this work are named openly, with
the reasoning, in
[`knowledge-base/17-what-the-experiment-costs.md`](knowledge-base/17-what-the-experiment-costs.md):
**Prof. Rosalyn D. Abbott** (Associate Professor of Biomedical Engineering,
Carnegie Mellon University, with a courtesy appointment in Materials Science and
Engineering) — senior author of the 2026 review of
*in vitro* lipedema models [27] and builder of the silk adipose scaffold that
sustains lipid-laden cells from liquefied human adipose tissue for more than three
months, with triglyceride content and glycerol secretion maintained (Abbott 2016
[30]; the paper does not show that every seeded cell type stays viable for three
months — viability staining was at day 4, and
[`knowledge-base/16`](knowledge-base/16-models-to-build-or-adopt.md) records what
it does and does not establish); **Sara Al-Ghadban** (Plastic Surgery,
Maxillofacial & Oral Health, University of Virginia) — the only group that has published lipedema ASC
spheroids and the 2D-versus-3D estrogen reversal [31]; and **Eleni Priglinger** and
**Karin Strohmeier** (Ludwig Boltzmann Institute for Traumatology, Vienna) — who
produced the CDH5 endothelial barrier result [3]. The letters themselves are not
published, because correspondence addressed to a named person is not ours to post.

An earlier version of that chapter named the wrong institution for two of these
groups. The correction is kept visible in the chapter rather than silently fixed,
because getting a prospective collaborator's name and university wrong in the first
line is the one error that guarantees no reply.

### 8.7 The two no-cost steps that go alongside it

**Send the protocol.** §8.2 is already a complete, specified, costed protocol with a
success criterion and an offer to fund consumables. Sending it costs nothing and
addresses the actual bottleneck. Most unsolicited research approaches fail because
they ask for something; this one arrives with the analysis done, the costs worked
out, and its own weaknesses listed.

**Propose the statin question to the people who already run patient surveys** — not
run it ourselves, and not for "about $200", which is what an earlier version of
[`knowledge-base/17`](knowledge-base/17-what-the-experiment-costs.md) wrongly
costed it at. Mean
age in the 2026 GLP-1 lipedema survey [16] was 52.4 — an age at which statin
prescribing is common for ordinary cardiovascular reasons. A meaningful number of
women with lipedema have been taking our top candidate for years, incidentally, and
nobody has asked them anything. **A null answer retires pravastatin for the price of
a questionnaire instead of $40,000.**

We drafted the instrument and then concluded we should not field it. Every author
of that GLP-1 survey is affiliated to the Lipedema Foundation; it is not a precedent
for an individual running one, it is evidence that an organisation already runs this
exact design with 2,852 respondents and the ethics apparatus in place. An
unaffiliated person must buy an ethics review for more than the survey costs, and
electronic PROMIS administration is fee-exempt for non-profits and not for
individuals. So the instrument is written to be **handed over**, free to take and
change, with the analysis plan fixed in advance:
[`outreach/statin-survey/instrument.md`](outreach/statin-survey/instrument.md) and
[`outreach/statin-survey/ethics-and-approvals.md`](outreach/statin-survey/ethics-and-approvals.md).

The caveats belong on the front page of any such survey and we will restate them
here: statin users are older, heavier and have more comorbidity than non-users, so
confounding by indication is severe; recall of symptom change over years is poor;
self-selected samples are not representative. **This design cannot establish that
pravastatin does anything.** It is a screening step that tells you whether the
expensive experiment is worth arguing for.

---

## 9. Limitations of this whole body of work

Stated as a list because we would rather a reader find them here than find them
themselves.

1. **This is not peer-reviewed work, and it was not produced by a lab.** It was
   assembled by Claude (Anthropic) working with Mike Mollet, who has no
   institutional affiliation. Read it as a well-sourced starting point and a set of
   reproducible analyses.
2. **Every analysis here is a re-analysis of other people's data**, with their
   cohort sizes, their tissue preparations and their inclusion criteria. The largest
   lipedema expression dataset we used has nine patients.
3. **The case-vs-control tissue preparations do not match.** Cases are whole
   tissue; the best available controls are isolated adipocytes. We quantified what
   that does (§5.2) and it was enough to retire a candidate list. It is also enough
   to make any surviving claim provisional.
4. **The metabolic model is FASTCORE, not tINIT.** The field's standard method
   needs MATLAB and a commercial MILP solver, which we do not have (§3.5). Our
   flux-consistency step is an approximation of fastcc that can under-count
   consistent reactions, never over-count. Absolute fluxes mean nothing in our
   permissive medium; only the contrast was interpreted, and the structural
   comparison rather than the flux comparison is the primary readout.
5. **The LINCS analysis is not a connectivity-map result** and should not be
   described as one. It is a target-direction query in relevant cell types, in
   healthy cells, in 2D, against panels that are partly inferred rather than
   measured (§6.3).
6. **The LIPLEG re-analysis is a re-analysis of published summary statistics**, not
   of patient-level data. Stage is cross-sectional rather than a clock, stage I
   patients were younger, and the fibromyalgia confound (§4.2) is unaddressed in the
   source trial and therefore unaddressable here.
7. **Our mechanistic model (§7.2) is a hypothesis assembled across papers**, not a
   tested model. We have named what would falsify each arm of it.
8. **Two items in the redistribution audit are judgement calls, not certainties**,
   and are flagged as such in [`PUBLICATION-AUDIT.md`](PUBLICATION-AUDIT.md).
9. **Nothing here is medical advice**, and nothing in it should be used to make
   decisions about anyone's treatment.
10. **The composition correction is underpowered as an estimator.** With 9
    patients and 2 covariates there are 6 residual degrees of freedom, so the
    *direction* of an attenuation is interpretable and the magnitude of a
    *negative* attenuation is not; an adjusted estimate larger than the raw one
    should not be read as a true increase. A linear deconvolution also does not
    reliably split macrophages from monocytes and dendritic cells, which is why
    myeloid content is used as a total and these fractions are not cell counts.
    *(Added with §5.6.)*
11. **GTEx answers one question and is routinely asked another.** Its "Adipose —
    Subcutaneous" is leg fat and "Muscle — Skeletal" is gastrocnemius, so it can
    test whether a gene is restricted to the leg within the body and **cannot** be
    used for a leg-versus-abdomen contrast or as a control depot. Worth knowing
    before anyone reaches for it. *(Added with §5.6.)*

**If something here is wrong, please say so** — see
[`CONTRIBUTING.md`](CONTRIBUTING.md). Corrections to this repository's own claims
are the most valuable contribution it can receive, and the record of them stays
public.

---

## 10. References

Every reference below was checked against PubMed on 31 December 2026 and each link
resolves. The full 153-reference bibliography, generated from the fetched corpus
rather than typed, is in
[`knowledge-base/bibliography.md`](knowledge-base/bibliography.md).

1. Podda M, Schmidt J, Cornely ME et al. Liposuction versus conservative therapy for patients with lipoedema in Germany: a multicentre, randomised controlled clinical trial. *Lancet* 2026. doi:10.1016/S0140-6736(26)00910-4. [PMID 42692034](https://pubmed.ncbi.nlm.nih.gov/42692034/). *(CC BY 4.0; main text and 125-page appendix held in [`literature/papers/`](literature/papers/) and [`literature/supplementary/`](literature/supplementary/).)*
2. Kruppa P, Crescenzi R, Faerber G et al. Lipedema World Alliance Delphi Consensus-Based Position Paper on the Definition and Management of Lipedema. *Nat Commun* 2026. doi:10.1038/s41467-025-68232-z. [PMID 41519859](https://pubmed.ncbi.nlm.nih.gov/41519859/).
3. Strohmeier K, Hofmann M, Jacak J et al. Multi-Level Analysis of Adipose Tissue Reveals the Relevance of Perivascular Subpopulations and an Increased Endothelial Permeability in Early-Stage Lipedema. *Biomedicines* 2022. doi:10.3390/biomedicines10051163. [PMID 35625899](https://pubmed.ncbi.nlm.nih.gov/35625899/). *(CC BY; held in [`literature/papers/`](literature/papers/).)*
4. Wolf S, Rannikko JH, Virtakoivu R et al. A distinct M2 macrophage infiltrate and transcriptomic profile decisively influence adipocyte differentiation in lipedema. *Front Immunol* 2022. doi:10.3389/fimmu.2022.1004609. [PMID 36605202](https://pubmed.ncbi.nlm.nih.gov/36605202/). *(CC BY; held in [`literature/papers/`](literature/papers/).)*
5. Crescenzi R, Marton A, Donahue PMC et al. Tissue Sodium Content is Elevated in the Skin and Subcutaneous Adipose Tissue in Women with Lipedema. *Obesity (Silver Spring)* 2018. doi:10.1002/oby.22090. [PMID 29280322](https://pubmed.ncbi.nlm.nih.gov/29280322/).
6. Crescenzi R, Donahue PMC, Petersen KJ et al. Upper and Lower Extremity Measurement of Tissue Sodium and Fat Content in Patients with Lipedema. *Obesity (Silver Spring)* 2020. doi:10.1002/oby.22778. [PMID 32270924](https://pubmed.ncbi.nlm.nih.gov/32270924/).
7. Nöll E, Henkel A, Cornely ME et al. Manual lymphatic drainage reduces tissue sodium and self-reported pain in women with lipedema: a quantitative MRI study. *Front Cell Dev Biol* 2026. doi:10.3389/fcell.2026.1808579. [PMID 42909292](https://pubmed.ncbi.nlm.nih.gov/42909292/).
8. Szolnoky G, Ifeoluwa A, Tuczai M et al. Measurement of capillary fragility: a useful tool to differentiate lipedema from obesity? *Lymphology* 2017. [PMID 30248725](https://pubmed.ncbi.nlm.nih.gov/30248725/).
9. Michelini S, Greco S, Vaia N et al. Endothelial cell alterations in capillaries of adipose tissue from patients affected by lipedema. *Obesity (Silver Spring)* 2025. doi:10.1002/oby.24244. [PMID 40077894](https://pubmed.ncbi.nlm.nih.gov/40077894/).
10. Steiner M, Rinnerthaler M, Mueller A et al. Adipocytes from lipedema adipose tissue show lipoma-associated nuclear atypia. *Front Cell Dev Biol* 2026. doi:10.3389/fcell.2026.1804040. [PMID 42148303](https://pubmed.ncbi.nlm.nih.gov/42148303/).
11. Kruppa P, Gohlke S, Łapiński K et al. Lipedema stage affects adipocyte hypertrophy, subcutaneous adipose tissue inflammation and interstitial fibrosis. *Front Immunol* 2023. doi:10.3389/fimmu.2023.1223264. [PMID 37575263](https://pubmed.ncbi.nlm.nih.gov/37575263/). *(CC BY; held in [`literature/papers/`](literature/papers/).)*
12. Dinnendahl R, Tschimmel D, Löw V et al. Non-obese lipedema patients show a distinctly altered quantitative sensory testing profile with high diagnostic potential. *Pain Rep* 2024. doi:10.1097/PR9.0000000000001155. [PMID 38617100](https://pubmed.ncbi.nlm.nih.gov/38617100/).
13. Chakraborty A, Crescenzi R, Usman TA et al. Indications of Peripheral Pain, Dermal Hypersensitivity, and Neurogenic Inflammation in Patients with Lipedema. *Int J Mol Sci* 2022. doi:10.3390/ijms231810313. [PMID 36142221](https://pubmed.ncbi.nlm.nih.gov/36142221/).
14. Straub LG, Funcke JB, Joffin N et al. Defining lipedema's molecular hallmarks by multi-omics approach for disease prediction in women. *Metabolism* 2025. doi:10.1016/j.metabol.2025.156191. [PMID 40097137](https://pubmed.ncbi.nlm.nih.gov/40097137/).
15. Santella B, Salvati A, Papp A et al. Epigenetic alterations of AKT1 orchestrate a metabolic reprogramming in advanced lipedema: translational insights from an integrated multi-omics study. *J Transl Med* 2026. doi:10.1186/s12967-026-07726-w. [PMID 41580786](https://pubmed.ncbi.nlm.nih.gov/41580786/). *(CC BY-NC-ND 4.0 — deliberately linked rather than hosted; see [`PUBLICATION-AUDIT.md`](PUBLICATION-AUDIT.md).)*
16. Srinivasan A, Kartt J, Daftuar F et al. GLP-1 and GLP-1/GIP receptor agonist medication use and self-reported outcomes in individuals with lipedema: results from a large online survey. *Obes Pillars* 2026. doi:10.1016/j.obpill.2026.100316. [PMID 42656629](https://pubmed.ncbi.nlm.nih.gov/42656629/).
17. Patton L, Reverdito V, Bellucci A et al. A Case Series on the Efficacy of the Pharmacological Treatment of Lipedema: The Italian Experience with Exenatide. *Clin Pract* 2025. doi:10.3390/clinpract15070128. [PMID 40710038](https://pubmed.ncbi.nlm.nih.gov/40710038/).
18. Bonetti G, Michelini S, Donato K et al. Targeting Mast Cells: Sodium Cromoglycate as a Possible Treatment of Lipedema. *Clin Ter* 2023. doi:10.7417/CT.2023.2496. [PMID 37994773](https://pubmed.ncbi.nlm.nih.gov/37994773/).
19. Mohseni Y, Vazirnia A, Minokadeh A et al. Targeting Inflammation and Fibrosis in Lipedema: The Potential Role of Glucagon-like Peptide-1 Receptor Agonist Therapies. *Dermatol Surg* 2026. doi:10.1097/DSS.0000000000005172. [PMID 42210892](https://pubmed.ncbi.nlm.nih.gov/42210892/).
20. Viana DPDC, Invitti AL, Schor E. Tirzepatide as a Potential Disease-Modifying Therapy in Lipedema: A Narrative Review on Bridging Metabolism, Inflammation, and Fibrosis. *Int J Mol Sci* 2025. doi:10.3390/ijms262110741. [PMID 41226777](https://pubmed.ncbi.nlm.nih.gov/41226777/).
21. Morgan S, Reid I, Bendon C et al. A Family-Based Study of Inherited Genetic Risk in Lipedema. *Lymphat Res Biol* 2024. doi:10.1089/lrb.2023.0065. [PMID 38407896](https://pubmed.ncbi.nlm.nih.gov/38407896/). *(CC BY; paper and supplementary variant table held in [`literature/`](literature/).)*
22. Robinson JL, Kocabaş P, Wang H et al. An atlas of human metabolism. *Sci Signal* 2020. doi:10.1126/scisignal.aaz1482. [PMID 32209698](https://pubmed.ncbi.nlm.nih.gov/32209698/). *(Human-GEM, CC BY 4.0, SysBioChalmers.)*
23. Vlassis N, Pacheco MP, Sauter T. Fast reconstruction of compact context-specific metabolic network models. *PLoS Comput Biol* 2014. doi:10.1371/journal.pcbi.1003424. [PMID 24453953](https://pubmed.ncbi.nlm.nih.gov/24453953/). *(FASTCORE.)*
24. Kaftalli J, Donato K, Bonetti G et al. Aldo-keto reductase 1C2 (AKR1C2) as the second gene associated to non-syndromic primary lipedema. *Eur Rev Med Pharmacol Sci* 2023. doi:10.26355/eurrev_202312_34697. [PMID 38112953](https://pubmed.ncbi.nlm.nih.gov/38112953/).
25. Kaftalli J, Donato K, Bonetti G et al. Author Correction: Aldo-keto reductase 1C2 (AKR1C2) as the second gene associated to non-syndromic primary lipedema: investigating activating mutations. *Eur Rev Med Pharmacol Sci* 2024. doi:10.26355/eurrev_202403_35776. [PMID 38567622](https://pubmed.ncbi.nlm.nih.gov/38567622/).
26. Felmerer G, Stylianaki A, Hollmén M et al. Increased levels of VEGF-C and macrophage infiltration in lipedema patients without changes in lymphatic vascular morphology. *Sci Rep* 2020. doi:10.1038/s41598-020-67987-3. [PMID 32616854](https://pubmed.ncbi.nlm.nih.gov/32616854/).
27. Soni K, Abbott RD. New Frontiers in modeling the lipedema microenvironment in vitro. *Front Cell Dev Biol* 2026. doi:10.3389/fcell.2026.1816014. [PMID 42093722](https://pubmed.ncbi.nlm.nih.gov/42093722/).
28. Cifarelli V, Smith GI, Gonzalez-Nieves S et al. Adipose Tissue Biology and Effect of Weight Loss in Women With Lipedema. *Diabetes* 2025. doi:10.2337/db24-0890. [PMID 39652636](https://pubmed.ncbi.nlm.nih.gov/39652636/).
29. Poojari A, Dev K, Aguilan J et al. Human lipedema adipocytes show metabolic inflexibility despite preserved adipogenesis. *Front Cell Dev Biol* 2026. doi:10.3389/fcell.2026.1934404. [PMID 43201069](https://pubmed.ncbi.nlm.nih.gov/43201069/).
30. Abbott RD, Wang RY, Reagan MR et al. The Use of Silk as a Scaffold for Mature, Sustainable Unilocular Adipose 3D Tissue Engineered Systems. *Adv Healthc Mater* 2016. doi:10.1002/adhm.201600211. [PMID 27197588](https://pubmed.ncbi.nlm.nih.gov/27197588/).
31. Al-Ghadban S, Isern SU, Herbst KL et al. The Expression of Adipogenic Marker Is Significantly Increased in Estrogen-Treated Lipedema Adipocytes Differentiated from Adipose Stem Cells In Vitro. *Biomedicines* 2024. doi:10.3390/biomedicines12051042. [PMID 38791004](https://pubmed.ncbi.nlm.nih.gov/38791004/).
32. Subramanian A, Narayan R, Corsello SM et al. A Next Generation Connectivity Map: L1000 Platform and the First 1,000,000 Profiles. *Cell* 2017. doi:10.1016/j.cell.2017.10.049. [PMID 29195078](https://pubmed.ncbi.nlm.nih.gov/29195078/). *(LINCS L1000.)*
33. Faerber G, Cornely M, Daubert C et al. S2k guideline lipedema. *J Dtsch Dermatol Ges* 2024. doi:10.1111/ddg.15513. [PMID 39188170](https://pubmed.ncbi.nlm.nih.gov/39188170/).
34. Emont MP, Jacobs C, Essene AL et al. A single-cell atlas of human and mouse white adipose tissue. *Nature* 2022. doi:10.1038/s41586-022-04518-2. [PMID 35296864](https://pubmed.ncbi.nlm.nih.gov/35296864/). *(GSE176171; the deconvolution reference.)*
35. Naba A, Clauser KR, Hoersch S et al. The matrisome: in silico definition and in vivo characterization by proteomics of normal and tumor extracellular matrices. *Mol Cell Proteomics* 2012. doi:10.1074/mcp.M111.014647. [PMID 22159717](https://pubmed.ncbi.nlm.nih.gov/22159717/). *(The 1,021-gene matrisome sets.)*
36. Abbassi-Daloii T, El Abdellaoui S, Voortman LM et al. A transcriptome atlas of leg muscles from healthy human volunteers reveals molecular and cellular signatures associated with muscle location. *eLife* 2023. doi:10.7554/eLife.80500. [PMID 36744868](https://pubmed.ncbi.nlm.nih.gov/36744868/).
37. Taylor SL, Crain VN, Donahue PMC et al. Tissue Sodium Response to Complete Decongestive Therapy in Lower Extremity Lymphedema. *Lymphat Res Biol* 2026. doi:10.1177/15578585261419376. [PMID 41883042](https://pubmed.ncbi.nlm.nih.gov/41883042/). *(The reproducibility coefficients: 3.82 mmol/L skin, 5.83 adipose.)*
38. Donahue PMC, Crescenzi R, Petersen KJ et al. Physical Therapy in Women with Early Stage Lipedema: Potential Impact of Multimodal Manual Therapy, Compression, Exercise, and Education Interventions. *Lymphat Res Biol* 2022. doi:10.1089/lrb.2021.0039. [PMID 34748408](https://pubmed.ncbi.nlm.nih.gov/34748408/).
39. Bansal N, Szczepaniak L, Ternullo D et al. Effect of exercise on ²³Na MRI and relaxation characteristics of the human calf muscle. *J Magn Reson Imaging* 2000. [PMID 10813863](https://pubmed.ncbi.nlm.nih.gov/10813863/). *(Signal intensity moved 34% while concentration did not.)*
40. Machnik A, Neuhofer W, Jantsch J et al. Macrophages regulate salt-dependent volume and blood pressure by a vascular endothelial growth factor-C-dependent buffering mechanism. *Nat Med* 2009. doi:10.1038/nm.1960. [PMID 19412173](https://pubmed.ncbi.nlm.nih.gov/19412173/).
41. von Atzigen J, Burger A, Grünherz L et al. A Comparative Analysis to Dissect the Histological and Molecular Differences among Lipedema, Lipohypertrophy and Secondary Lymphedema. *Int J Mol Sci* 2023. doi:10.3390/ijms24087591. [PMID 37108757](https://pubmed.ncbi.nlm.nih.gov/37108757/).

### Data and trial records

- **[GSE274137](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274137)** — paired-depot whole subcutaneous adipose, 9 women with lipedema, pre/post weight loss.
- **[GSE143448](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143448)** — paired-depot isolated adipocytes, 10 premenopausal women without lipedema. Our notes on its internal subject-numbering inconsistency: [`data-raw/GSE143448-notes.md`](data-raw/GSE143448-notes.md).
- **[GSE138579](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE138579)**, **[GSE193812](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193812)** — lipedema microRNA (3 v 3 donors), and paired-depot cultured stem cells from women **without** lipedema, in that order.
- **[PRJNA940039](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA940039)**, **[PRJEB94074](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB94074)**, **[PRJNA946154](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA946154)** — lipedema and control RNA-seq, used and criticised in [`findings/whole-tissue-control.md`](findings/whole-tissue-control.md).
- **[GSE92742](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742)** and **[GSE70138](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE70138)** — LINCS L1000 Level 5, Phases 1 and 2.
- **[NCT05284266](https://clinicaltrials.gov/study/NCT05284266)** — The National Lipedema Study (Haraldsplass Deaconess Hospital, Norway). Randomised, parallel, n = 220, early vs late liposuction. Active, not recruiting; primary completion estimated October 2026.
- 93 registered lipedema trials, as a table: [`literature/clinicaltrials-lipedema.csv`](literature/clinicaltrials-lipedema.csv).

---

## 11. Changelog

**What this section is.** This paper was first published on 31 December 2026 and
revised the same day, after four further analyses and a repository-wide accuracy
audit. Every change to a claim is recorded here with its date, what it was
checked against, and why it was made. Two kinds of change are distinguished:

- **Retraction / supersession** — a claim that was wrong or unsupported. The old
  wording is left in the text, ~~struck through~~, with the corrected statement
  beside it, because the reasoning move is part of the record.
- **Factual fix** — a miscount, a wrong title, a mis-stated method, a number read
  off the wrong row. Corrected in place and recorded here, **not** struck through,
  because a sentence interrupted by a crossed-out digit is harder to read and the
  argument does not turn on it.

**This section is append-only.** A re-dive of the project's datasets is in
progress and may change more. Later corrections are added to the end of the table
with the next ID; nothing above is rewritten, and a superseded entry is marked
in its own row rather than edited away.

### 11.1 Changes in this revision

| ID | Date | Where | Kind | What changed, and why | Checked against |
|---|---|---|---|---|---|
| **C‑1** | 31 Dec 2026 | §1 summary table | Factual fix | "Six analyses were run" → **ten**. Four more were run the same evening and are now rows 7–10. The original count was true when written and stale within hours | The repository's own [`findings/`](findings/) and [`methods/`](methods/) directories |
| **C‑2** | 31 Dec 2026 | §1, §7.4 | **Retraction** | "A further re-analysis of public data is not worth doing" is withdrawn. Four were run and three were worth running: they retired the last surface candidate, showed there is no matrix programme, and made the sodium story positional. What is finished is the *disease-versus-depot* question, not the data. Replaced with where the line actually falls | Our own subsequent analyses, §5.6–§5.9 |
| **C‑3** | 31 Dec 2026 | §1, §5.2 | **Retraction** of the loose wording | "until whole-tissue control data exists, which it does not" read as *no control data exists*. Paired-depot control data is public and free (GSE143448, GSE193812) and is what refuted our own signature; what is missing is the matching **tissue preparation**. An earlier chapter of this project proposed buying control biopsies for "under $400k" on the wrong version of this claim | [GSE143448](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143448), [GSE193812](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE193812); [`findings/control-tests-and-retractions.md`](findings/control-tests-and-retractions.md) |
| **C‑4** | 31 Dec 2026 | §5.1 table, §6.2 | **Retraction** | **PIK3CG as corroboration of the PI3Kγ target is withdrawn.** The depot elevation (+0.40) is +0.27 (*p* = 0.136) in the ten control women, i.e. normal leg fat. The PI3K convergence is **two** lines (the LINCS pictilisib hit and Wolf 2022's *ex vivo* reversal), not three. Wolf 2022 is untouched: it never rested on depot expression | [`data-processed/depot-paired/lipedema_vs_GSE143448_control.csv`](data-processed/depot-paired/); Wolf 2022, [PMID 36605202](https://pubmed.ncbi.nlm.nih.gov/36605202/) |
| **C‑5** | 31 Dec 2026 | §5.2 | Addition | The cell-composition confound is now **measured** rather than inferred: −3.8 adipocyte / +8.1 myeloid / −4.6 endothelial percentage points, femoral minus abdominal, by deconvolution against the human adipose single-cell atlas | GSE176171 (Emont 2022, [PMID 35296864](https://pubmed.ncbi.nlm.nih.gov/35296864/)); [`methods/depot-surfaceome/`](methods/depot-surfaceome/) |
| **C‑6** | 31 Dec 2026 | §5.6 (new) | **Retraction** | **CD248 / endosialin is retired as a surface candidate.** Composition correction attenuates it 34% and takes it from *p* = 0.0002 to *p* = 0.065. 1.6-fold was already not selectivity; 1.4-fold at *p* = 0.065 is nothing | Composition-adjusted model in [`data-processed/depot-surfaceome/`](data-processed/depot-surfaceome/) |
| **C‑7** | 31 Dec 2026 | §5.6 | **Retraction** of the framing, not the observation | **Our enthusiasm for CACNA2D1 is withdrawn.** It was called the observation most worth someone else's attention; the GTEx audit then measured what that assumed — rank **12 of 54** tissues, a third of skeletal muscle, 34 tissues above half the leg-fat level. It is not an address. The mechanistic question about regional pain survives, with no protein measured and no symptom link tested | GTEx v8 median TPM across 54 tissues; [`methods/depot-surfaceome/gtex_specificity.py`](methods/depot-surfaceome/) |
| **C‑8** | 31 Dec 2026 | §5.7 (new), §8.1 | Addition + scope correction | The matrix programme was tested **as a set** over all 1,021 NABA matrisome genes and is absent: core matrisome flat (*p* = 0.95), the shift larger in control women, gone under composition correction. §8's anti-fibrotic premise is therefore a **case-versus-control tissue** phenotype, not a depot transcriptional one. The experiment is unchanged; what may be claimed for it is narrower | Naba 2012 ([PMID 22159717](https://pubmed.ncbi.nlm.nih.gov/22159717/)); Kruppa 2023 ([PMID 37575263](https://pubmed.ncbi.nlm.nih.gov/37575263/)) |
| **C‑9** | 31 Dec 2026 | §5.8 (new), §7.2 | **Retraction** | **The "blunted VEGF-C buffering" reading is withdrawn.** VEGFC is down in the affected depot (−0.65, FDR 0.020) and down as far in women without lipedema (−0.72, *p* = 0.005); XYLT1 behaves the same way. The replacement is positional: gluteofemoral fat is a low-VEGF-C, high-GAG-initiation depot in everyone, which explains the *regionality* of the sodium phenotype rather than the disease | Pre-specified 67-gene panel, [`data-processed/sodium-handling/sodium_panel.csv`](data-processed/sodium-handling/); Machnik 2009 ([PMID 19412173](https://pubmed.ncbi.nlm.nih.gov/19412173/)) for the mouse chain |
| **C‑10** | 31 Dec 2026 | §4.5, §5.9 (new) | Addition / downgrade | "Conservative therapy lowers tissue sodium" is downgraded to *reported, not established*: the only lipedema effect published (−2.9 mmol/L) is **smaller than the only published reproducibility coefficient** for skin sodium (3.82 mmol/L), and a 25-year-old control shows ²³Na signal intensity can move 34% with no change in concentration. The case–control elevation is unaffected and stands | Taylor 2026 ([PMID 41883042](https://pubmed.ncbi.nlm.nih.gov/41883042/)); Nöll 2026 ([PMID 42909292](https://pubmed.ncbi.nlm.nih.gov/42909292/)); Bansal 2000 ([PMID 10813863](https://pubmed.ncbi.nlm.nih.gov/10813863/)) |
| **C‑11** | 31 Dec 2026 | §7.2, §7.3 | **Retraction** | **The M2 / macrophage reading drawn from our own depot data is withdrawn.** Rising macrophage content in the affected depot was read as dissolving the M1-versus-M2 contradiction; CD163 rises *more* in control women (+0.83) than in patients (+0.41) in the same contrast, and the rest of the panel tracks the +8.1-point myeloid composition shift. Our depot data cannot speak to macrophage polarity at all. The methodological point — the marker panel decides the label — stands on its own logic | Control contrast table; [`findings/control-tests-and-retractions.md`](findings/control-tests-and-retractions.md) |
| **C‑12** | 31 Dec 2026 | §2.2 | Factual fix | Wolf 2022 was described as PI3Kγ inhibition "in lipedema tissue *ex vivo*". The experiment applied IPI-549 to the stromal vascular fraction and read out lipid accumulation in adipose-derived stem cells differentiated in conditioned medium from it. Corrected in place | The paper's own abstract, [PMID 36605202](https://pubmed.ncbi.nlm.nih.gov/36605202/) |
| **C‑13** | 31 Dec 2026 | §3.7, §10 | Addition | New resources and references added for the four later analyses: the adipose single-cell atlas, the NABA matrisome sets, the GTEx audit, the leg-muscle transcriptome atlas, and the ²³Na reproducibility and physical-therapy literature (refs 34–41). Every added reference was checked against PubMed on 31 December 2026 — title, journal, year and author order read off the record rather than from memory, which caught one wrong author list in the draft of this revision (ref 36) | PubMed E-utilities, 31 Dec 2026 |
| **C‑14** | 31 Dec 2026 | §9 | Addition | Two limitations added: the composition correction has 6 residual degrees of freedom and a linear deconvolution does not split myeloid subtypes; and GTEx's subcutaneous adipose *is* leg fat, so it can test body-wide restriction and cannot serve as a control depot | [`methods/depot-surfaceome/`](methods/depot-surfaceome/) and GTEx's own sampling notes, asserted at run time by the script |

| **C‑15** | 31 Dec 2026 | §1 | Factual fix | "18 referenced chapters" → **21**. A coverage audit of the repository against its own corpus found three areas it had never covered and added chapters on musculoskeletal burden and physical function, the rare-adipose-disorder family, and patient-reported experience and access. The analyses in this paper are unchanged by them | [`knowledge-base/18`](knowledge-base/18-musculoskeletal-and-physical-function.md), [`19`](knowledge-base/19-related-adipose-disorders.md), [`20`](knowledge-base/20-patient-experience-and-access.md) |
| **C‑16** | 1 Jan 2027 | §1, §3, §5.2, §7.3, §7.4, §10 | **Retraction** | "No whole-tissue paired-depot control cohort exists" is withdrawn. PRJNA940039, which we listed as unused, holds seven control women, six with both depots. Tested to a plan fixed in advance: no gene shows a lipedema-specific depot effect at FDR < 0.05, and control women reproduce the GSE274137 depot effect at r = 0.72. The list of public data was also missing three sequencing projects | [`findings/whole-tissue-control.md`](findings/whole-tissue-control.md) |
| **C‑17** | 1 Jan 2027 | §2, §5.4, §7.3 | Downgrade | The OXPHOS contradiction is doubtful. Santella 2026's abstract reports downregulation, but its Table S2 lists all 49 significant OXPHOS genes as higher in lipedema, and our re-quantification of its reads agrees (r = 0.93). It also compared limb lipedema fat with abdominal and breast control fat, a limitation its authors state | [`findings/whole-tissue-control.md`](findings/whole-tissue-control.md) |
| **C‑18** | 1 Jan 2027 | §2.2 | Limitation added | The endothelial leak result we call the most important in the field rests on three control and four lipedema donors whose study groups differed in BMI. It is not withdrawn, but it had been presented without its size | Figure 6 legend and methods of [Strohmeier 2022](https://pubmed.ncbi.nlm.nih.gov/35625899/) |
| **C‑19** | 1 Jan 2027 | §1 | Addition | Twelfth analysis: the Santella 2026 methylation signature against normal body-site differences. Partly body site, mostly unresolved, and at AKT1 the controls are the unusual group | [`findings/methylation-body-site.md`](findings/methylation-body-site.md) |
| **C‑20** | 1 Jan 2027 | §3.7, §5.1 | Addition and factual fix | The leg-against-abdomen comparison is now a tested package that will not report a lipedema number without its control number. It adds a second whole-tissue control set, GSE306796, eight women described as healthy, who reproduce the GSE274137 depot effect at r = 0.83. Two studies, so it can weaken a lipedema claim and not establish one. Recomputing the printed numbers also found GREB1 in control women misrounded: +1.24 → **+1.23** | [`tools/control-contrast`](tools/control-contrast/), [`data-processed/control-contrast`](data-processed/control-contrast/) |
| **C‑21** | 1 Jan 2027 | §1, §5.2 | Factual fix | The PRJNA940039 analysis behind C‑16 and C‑19 counted more than 600 alternate-assembly copies of genes as separate genes. Counted once each, 19,487 genes are tested, not 20,027; the thigh-abdomen interaction gives p = 0.12, not 0.11; and control women reproduce the depot effect at r = 0.73, not 0.72. In the methylation replication, the composition-adjusted thigh agreement falls from 58% to 53%. **No verdict changed** | [`methods/whole-tissue-control`](methods/whole-tissue-control/#correction-1-january-2027) |
| **C‑22** | 2 Jan 2027 | §1, §4.5 | Factual fix | "No conservative-therapy study in lipedema has ever taken a biopsy" was wrong. Cifarelli 2025, whose data this project re-analysed as GSE274137, took thigh and abdominal biopsies before and after diet-induced weight loss and found macrophages and most matrix genes unchanged, in 7–8 women with no comparison group. The same review corrected two readings in the chapters: that weight loss "leaves the legs" (leg fat fell about as much as total fat), and that low-carbohydrate pain relief was shown to be independent of weight loss | Full text of [PMID 39652636](https://pubmed.ncbi.nlm.nih.gov/39652636/); [`findings/diet-in-lipedema.md`](findings/diet-in-lipedema.md) |
| **C‑23** | 2 Jan 2027 | §4.5, §5.9 | Factual fix | Compression in lipedema has **seven** small randomised trials, not three; the count had missed four. And Donahue 2022's sodium changes, which we said could not be checked, are in its full text and are not significant (skin −1.2 mmol/L, *p* = 0.059; fat −0.8, *p* = 0.12). That leaves one lipedema study with a significant fall. §5.9's conclusion is unchanged | [`findings/compression-therapy.md`](findings/compression-therapy.md); Donahue 2022 Table 2, [PMC9422785](https://pmc.ncbi.nlm.nih.gov/articles/PMC9422785/) |
| **C‑24** | 2 Jan 2027 | §2.3 | Addition | The list of drug signals omitted four 2026 treatment series of GLP-1 or GLP-1/GIP drugs in lipedema. None has an untreated or placebo group, so the conclusion that no drug has been shown effective is unchanged. A new page reviews them. | PMIDs 42921232, 42991981, 43030785 and 43075257; [`findings/glp1-drugs-and-lipedema.md`](findings/glp1-drugs-and-lipedema.md) |
| **C‑25** | 2 Jan 2027 | §1, §4.5 | Factual fix | Whole-body vibration had been listed as having **zero** lipedema studies. It has two small randomised trials, neither with a sham or untreated group. The text was corrected with the vibration page; this row records it. An independent review the same day also corrected details in the supporting pages: a fibromyalgia figure read as pain when it measures overall impact, a lymphedema series in which nine of ten improved rather than ten, the share of women with a coeliac-linked gene variant (61%, not 47%), wording that treated "no significant difference" in leg shrinkage as no difference, and two studies missing from the compression page (PMIDs 30248251 and 43116599). **No verdict changed** | [PMID 29847188](https://pubmed.ncbi.nlm.nih.gov/29847188/); [`findings/whole-body-vibration.md`](findings/whole-body-vibration.md); [`findings/diet-in-lipedema.md`](findings/diet-in-lipedema.md) |

### 11.2 On names, and what was verified

**No personal name, institution or title was changed in this revision.** Every
name this paper carries was checked, and the three that had been corrected
earlier were re-checked at the source rather than taken on trust:

| Name as it now stands | Earlier error, if any | Verified against |
|---|---|---|
| **Prof. Rosalyn D. Abbott**, Biomedical Engineering, Carnegie Mellon University, with a **courtesy** appointment in Materials Science and Engineering | Was "Rebecca Abbott (Rutgers)" — wrong on both name and institution; a later draft described the second appointment as joint rather than courtesy | Her CMU faculty page, and the department listing that states the appointment is courtesy |
| **Sara Al-Ghadban**, Department of Plastic Surgery, Maxillofacial & Oral Health, **University of Virginia** | None; the affiliation was re-confirmed because her 2024 papers carry a different institution (UNT Health Science Center), and a stale affiliation in a first line is the error that guarantees no reply | PubMed affiliation on Poojari 2026 [29], [PMID 43201069](https://pubmed.ncbi.nlm.nih.gov/43201069/), December 2026 — the most recent record |
| **Eleni Priglinger** (corresponding) and **Karin Strohmeier** (first author), Ludwig Boltzmann Institute for Traumatology, **Vienna** | Was "the Strohmeier / Salzburg group" — wrong city | Page 1 of the paper itself, reproduced in [`literature/papers/`](literature/papers/) |
| **Morgan S et al.**, *A Family-Based Study of Inherited Genetic Risk in Lipedema*, *Lymphat Res Biol* 2024 | Attribution files gave "Morgan C et al." and an invented title — a licence-condition error, so the most serious kind | PubMed, [PMID 38407896](https://pubmed.ncbi.nlm.nih.gov/38407896/) |

The rule this project now follows: **a name is changed only against a source that
states it, and the changelog says which source.** Where a name is right, that is
recorded too, because "checked and correct" and "not checked" are different
states.

### 11.3 Changes made before this revision, carried for completeness

These were corrected in the repository on 30–31 December 2026 and are already
reflected in the text above rather than struck through, since this paper either
never carried the wrong version or was fixed in the same pass.

| Claim as it was | Correction | Why it mattered |
|---|---|---|
| "More than half of everything ever published on lipedema appeared in the last three years" | **46% (377 of 810 records) in three years, 56% (454) in four** | Our own corpus contradicted it, and it is the statistic most likely to be quoted back at us |
| The Abbott silk scaffold "keeps all four adipose cell types alive and metabolically active for three months" | The paper shows lipid-laden cells sustained for more than three months with triglyceride content and glycerol secretion maintained; **viability staining was at day 4** | Overstating a prospective collaborator's own paper to that collaborator |
| "No subsystem is over-represented at any threshold" (metabolic model) | True only of the **eight predicted** subsystems; other rows are significant, one of which the paper itself reported two paragraphs later | Internal contradiction inside one section |
| The statin survey costs "about $200" and the GLP-1 survey is the precedent for an individual running one | Ethics review and PROMIS licensing are not free to an unaffiliated person; every author of that survey is affiliated to the Lipedema Foundation, so it is evidence an **organisation** runs this design. The recommendation inverted to handing the instrument over | It changed the recommended action, not just a number |
| Four Morgan genes flat in controls given as TTL, RBMX, RRP7A and MAN1A1, HMCN2 moving 0.15–0.20 | **TTL, HMCN2, RBMX, RRP7A**; HMCN2 moves 0.79 log2 units | Wrong gene in a list readers would check |

### 11.4 How to add the next entry

1. Give it the next **C‑n**, with the date.
2. Say whether it is a **retraction** (strike the old wording in place, put the
   correction beside it) or a **factual fix** (correct in place, no strikethrough).
3. Name what it was checked against — a PMID, a file in this repository, a
   script, or a page you read. "Checked" without a source is not checked.
4. If the strikethroughs in a section start to make it unreadable, move the
   detail into this changelog and leave a one-line pointer in the section. The
   argument has to stay readable; the record has to stay complete; where those
   conflict, the section gets the pointer and §11 gets the detail.
