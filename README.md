# The Lipedema Research Commons

**[Read this as a website](https://scoozi91.github.io/the-lipedema-cure/)**

**An open, fully-cited synthesis of everything published on lipedema, plus original
re-analyses of the public data — including the ones that failed.**

Lipedema affects an estimated 10% of women. It has no diagnostic test, no animal
model, no validated biomarker, and one treatment with Level 1 evidence that
removes tissue rather than treating disease. The literature is small, recent and
contradictory: **46% of everything ever indexed on it appeared in the last three
years, and 56% in the last four** (377 and 454 of our 810 PubMed records).

This repository is an attempt to put all of it in one place, state plainly what is
known, and test what can be tested with public data. It is not produced by a lab,
a university or a company. It was assembled by **Claude (Anthropic) working with
Mike Mollet**, who has no institutional affiliation. Read it as a well-sourced
starting point and a set of reproducible analyses — not as peer-reviewed work.

> **Everything here is referenced and reproducible, and every analysis that failed
> is kept in full.** Two of this repository's own findings were retracted by its own
> follow-up tests, and a third was reduced to nothing by a better method. Those
> pages are not hidden; they are the most useful thing here.

**This is not medical advice.** Nothing in this repository should be used to make
decisions about anyone's treatment.

---

## Start here

| If you want… | Go to |
|---|---|
| **The whole project in one document, read start to finish** | **[SYNTHESIS.md](SYNTHESIS.md)** |
| **What is established, refuted and open** | **[findings/](findings/)** |
| Experiments we think someone should run, and why | [proposed-experiments/](proposed-experiments/) |
| The literature, chapter by chapter | [knowledge-base/](knowledge-base/) |
| Every paper and trial we could find | [literature/](literature/) |
| How to get the raw data | [data-raw/](data-raw/) |
| Our derived tables | [data-processed/](data-processed/) |
| The code that produced all of it | [methods/](methods/) |
| **To analyse leg-versus-abdomen data properly, ours or your own** | **[tools/control-contrast/](tools/control-contrast/)** |
| A survey anyone may run, drafted and unfielded | [outreach/](outreach/) |

### The sections

```
SYNTHESIS.md      One standalone paper: what we found, what we concluded, the
                  experiment we want to run, and what either outcome teaches
findings/         What we concluded, what we retracted, and what is still open
proposed-experiments/
                  Speculative, and labelled as such: 17 experiments nobody has
                  run, each with what it would settle, what would count as
                  failure, what it cannot establish, and what it would cost
knowledge-base/   21 referenced chapters: definition, epidemiology, mechanism,
                  genetics, hormones, treatment, trials, gaps, strategy, costs,
                  musculoskeletal burden, related adipose disorders, and what
                  patients themselves report
literature/       810 PubMed records, 93 registered trials, and the papers and
                  supplements whose licences permit redistribution
data-raw/         Accession numbers and fetch scripts. No bulk data is rehosted
data-processed/   Every derived table our analyses produced
methods/          Every script, runnable, with its assumptions documented
tools/            control-contrast: a tested package that compares lipedema with
                  control women and will not report one without the other
outreach/         A drafted patient survey, free to take, never fielded
```

---

## The one-paragraph state of the field

Lipedema is a chronic, female-predominant disorder of subcutaneous adipose tissue,
defined **entirely by clinical opinion**: as of the 2026 international Delphi
consensus there is still **no approved imaging, serological or genetic test** that
can confirm or refute the diagnosis
([01](knowledge-base/01-definition-diagnosis-staging.md)). Prevalence estimates span
two orders of magnitude (<1% to 12%) because no study has ever applied validated
criteria to a random population sample. Mechanistically the field has converged on
a consistent *descriptive* phenotype — adipocyte hypertrophy and hyperplasia,
CD163⁺ macrophage enrichment, interstitial fibrosis, capillary fragility and
endothelial barrier failure, raised tissue sodium, preserved-to-enhanced insulin
sensitivity, metabolic inflexibility — but has **not established a single causal
step**, has **no animal model**, and has **no validated biomarker**. One
disease-modifying therapy now has Level 1 evidence (liposuction, LIPLEG,
*Lancet* 2026: 68% vs 8% achieving a ≥2-point pain reduction, OR 26.2
[13.1–52.5]), but it is tissue removal, not disease modification; **no
pharmacological agent has been shown effective**, and in 86 years only three drug
trials have ever been registered for lipedema or its close relative Dercum's
disease. A cure effort therefore starts
from an unusual position: a large, well-characterised patient population, a rich
descriptive phenotype, and essentially no mechanistic or translational
infrastructure.

---

## What this repository found

Full detail, with every caveat, in **[findings/](findings/)**.

### Established, and we think it matters

- **Operating earlier does not make liposuction work better — but patients
  operated earlier end up better off, and cost far less to treat.** The LIPLEG
  treatment effect is statistically identical across stages I–III (Woolf
  homogeneity **p = 0.770**), and the pain reduction is near-constant at −3.87 /
  −3.69 / −3.67 points across stages I–III. But residual pain lands at **1.8/10 in
  stage I and 3.1/10 in stage III**, and stage III patients needed all four liposuctions far
  more often (**OR 4.4, 95% CI 2.1–9.4, p = 6.6×10⁻⁵**) with **+4.8 L** more
  aspirate. That is an arithmetic case for early surgery, **not** evidence of
  disease modification. → [findings/lipleg-by-stage.md](findings/lipleg-by-stage.md)
- **A quantified failure mode that much of the published literature shares.**
  Comparing affected to spared fat *within* lipedema patients, without comparing
  the same contrast in women who do not have lipedema, mostly measures normal
  leg-fat biology. We demonstrated this on ourselves, twice.
  → [findings/control-tests-and-retractions.md](findings/control-tests-and-retractions.md)

### Refuted — including by us, against ourselves

- **Our own depot expression signature.** Our headline finding (aromatase up,
  GREB1 up, ESR1 down in affected fat) **did not survive controls**. In women
  without lipedema the same depot contrast correlates with ours at **r = 0.915**,
  with 90% directional agreement, and GREB1's gradient is *larger* in controls.
  Aromatase is higher in gluteofemoral fat in everyone.
- **Our claim that no whole-tissue control data existed.** It was public all along
  (PRJNA940039). Testing it confirmed the retraction above and found **no
  lipedema-specific gene**. It also showed mouse RNA in that dataset's thigh samples and far more blood in
  its control samples. → [findings/whole-tissue-control.md](findings/whole-tissue-control.md)
- **AKT1 methylation as evidence for a cause.** In the study that reported it, the control samples are
  the unusual ones at AKT1, and part of its wider signature is normal body-site difference.
  → [findings/methylation-body-site.md](findings/methylation-body-site.md)
- **Our residual candidate gene list**, retired as a **cell-composition artefact**:
  30 of 40 candidates track myeloid or proliferation content.
- **The Morgan 469-gene family list** shows no enrichment in depot-differential
  expression (OR 1.49, p = 0.18).
- **All eight predictions of our own metabolic model.** Rebuilt without the
  hand-tuned parameter the first version needed, the two depots' networks are
  **96% identical** and not one prediction survives.
  → [findings/metabolic-model.md](findings/metabolic-model.md)
- **The Src-inhibitor hypothesis** in our drug screen: strongly anti-fibrotic in
  adipose stem cells, but *negative* in endothelium.
- **CD248/endosialin**, the last cell-surface candidate for a delivery address,
  **retired under single-cell composition correction** (p 0.0002 → 0.065) — and
  not one survivor of that correction ranks first in leg fat across GTEx's 54
  tissues. → [findings/targeting-the-fibrotic-matrix.md](findings/targeting-the-fibrotic-matrix.md)
- **The matrix programme**, tested as a set over all 1,021 matrisome genes: the
  core matrix is flat (p = 0.95), the only shift is larger in women *without*
  lipedema, and it dies under composition correction.
- **Our "blunted VEGF-C buffering" reading of the sodium phenotype.** VEGF-C is
  down in the affected depot and down as far in control women, which makes the
  sodium story **positional rather than pathological**.
  → [findings/the-sodium-observation.md](findings/the-sodium-observation.md)

**Every one of these corrections, with its date, its reason and what it was
checked against, is in the synthesis paper's changelog:
[SYNTHESIS.md §11](SYNTHESIS.md#11-changelog).** Superseded wording is struck
through in place rather than deleted.

### Open, and tractable

- **Is early intervention disease-modifying?** Only **NCT05284266** randomises
  timing. On our analysis it is the single most important lipedema trial running.
- **Does the affected depot make its own estrogen?** Still plausible, still
  untested. It must be tested on **tissue steroid concentrations against matched
  controls**, not on depot expression — which is what we got wrong.
- **Is OXPHOS up or down?** Straub says up and Santella's abstract says down, but
  Santella's own gene table and public reads show it *up*, against breast and abdominal
  control fat rather than leg fat. **Expression data cannot settle this**; it needs respirometry on paired biopsies.
- **Can the fibrotic compartment be targeted?** **Not by recognising it.** The
  reproducible leg-versus-abdomen difference is **2.9-fold at most**, and the only
  genes significant in both cohorts are **HOX and zinc-finger transcription
  factors** — positional identity, inside the nucleus. FAP, the one stromal
  antigen with a mature targeting toolbox, is **flat and barely expressed** here.
  Three analyses were run to overturn that and all three reinforced it: no
  surface candidate survives composition correction, **no survivor ranks first in
  leg fat across GTEx's 54 tissues**, and a set-level test over all 1,021
  matrisome genes finds **no matrix programme at all**. What remains live is
  **local delivery into a compartment a needle already reaches**. → [findings/targeting-the-fibrotic-matrix.md](findings/targeting-the-fibrotic-matrix.md)
- **Does anything reduce fibrosis in a 3D adipose model?** Our screen puts
  **pravastatin** forward, and PI3K appears independently of the mechanistic
  argument for it. The experiment is specified and costed at ~$8,300 in
  consumables.
  → [knowledge-base/17-what-the-experiment-costs.md](knowledge-base/17-what-the-experiment-costs.md)
- **Why does conservative therapy help, when it helps?** Only one mechanism
  connects any conservative therapy to a measured abnormality in lipedema tissue:
  **sodium.** Manual lymphatic drainage (n=15) and multimodal physical therapy
  (n=5, not significant) both went with lower skin and subcutaneous sodium on ²³Na MRI while pain fell, and
  the sodium store is kept by **macrophages** via TonEBP→VEGF-C — a direct link
  between the field's two best-replicated tissue findings that **nobody has tested
  in lipedema.** Meanwhile the only
  biopsies ever taken around a conservative therapy (weight loss by diet, 7–8 women) showed
  macrophages and most fibrosis genes unchanged. PubMed has **zero**
  records on lipedema and hyaluronan.
  → [findings/why-current-treatments-help.md](findings/why-current-treatments-help.md)
- **Do GLP-1 drugs such as semaglutide and tirzepatide help?** **Nobody knows yet.**
  People with lipedema lose weight and some leg fat on them and report less pain, but
  no treatment study has had a control group, and nobody has tested whether they change the tissue.
  → [findings/glp1-drugs-and-lipedema.md](findings/glp1-drugs-and-lipedema.md)
- **Does compression treat the fat or the symptoms?** The symptoms, as far as anyone has
  shown. Seven small randomised trials in lipedema, 202 women, support relief of
  heaviness and swelling. Seven studies have looked at the fat around compression or
  hands-on therapy, and none shows a loss that holds up against a comparison group.
  → [findings/compression-therapy.md](findings/compression-therapy.md)
- **Does diet help?** Lipedema legs do shrink with weight loss, with no significant
  difference from other women's, but stay disproportionate. A low-carbohydrate diet eased pain by about one point
  out of ten more than a low-fat diet in one eight-week trial. No diet has been shown to change
  the tissue. → [findings/diet-in-lipedema.md](findings/diet-in-lipedema.md)
- **Do vibration plates help?** Two small randomised trials in lipedema, neither with a sham or
  untreated group. One reported less pain but no volume reduction. Nothing shows they remove
  lipedema fat. *(Corrected 2 January 2027: we had said there were no studies.)*
  → [findings/whole-body-vibration.md](findings/whole-body-vibration.md)
- **Is the sodium result solid?** The case–control elevation is — three cohorts,
  regional (calf yes, forearm no, brain no), correlated with stage at ρ = 0.82.
  **The therapy effect is not yet**: the published MLD change is **2.9 mmol/L**
  against a published reproducibility limit of **3.82 mmol/L** for the same
  tissue, and after exercise the ²³Na signal moves 34% with no change in sodium
  content at all. **Sodium has never been measured chemically in lipedema
  tissue**, in a disease that removes litres of it in theatre. Our own depot data
  shows no osmotic-response programme, but puts the rate-limiting
  glycosaminoglycan enzyme **XYLT1 up** and **VEGFC down** in the affected depot
  — **both equally so in women without lipedema**, which makes the leg a
  constitutionally low-clearance, high-store depot rather than a diseased one.
  → [findings/the-sodium-observation.md](findings/the-sodium-observation.md)

---

## How to read the evidence markers

Claims in the knowledge base carry an explicit strength tag:

| Tag | Meaning |
|---|---|
| **[L1]** | Randomised controlled trial, or systematic review of RCTs |
| **[L2]** | Prospective controlled or cohort study with matched comparators |
| **[L3]** | Cross-sectional or retrospective comparative study |
| **[L4]** | Case series, single-arm study, uncontrolled before-after |
| **[L5]** | Case report, expert opinion, narrative review, mechanistic hypothesis |
| **[ANEC]** | Anecdotal, patient-reported survey, or unpublished claim |
| **[CONTESTED]** | Two or more studies report opposing directions |

A claim with no tag is a definitional or bookkeeping statement.

---

## Reproducing the analyses

The leg-versus-abdomen comparisons with control women run with one command, which installs pinned versions, recomputes
every published table from the public data and checks the result ([guide](tools/control-contrast/)):

```bash
tools/control-contrast/run.sh
```

The individual analyses:

```bash
git clone https://github.com/Scoozi91/the-lipedema-cure
cd the-lipedema-cure
pip install numpy scipy pandas cobra h5py requests pypdf

bash data-raw/fetch_geo.sh raw          # ~25 MB, the expression data
bash data-raw/fetch_lincs.sh lincs      # ~25 GB, only for the drug screen

python3 -I methods/depot-paired/depot_paired.py
python3 -I methods/depot-paired/control_comparison_v2.py   # the test that refuted it
python3 -I methods/lipleg-stage/stage_heterogeneity.py
python3 -I methods/metabolic-model/rebuild_no_floor.py
python3 -I methods/repurposing/lincs_query.py
```

Scripts read raw inputs from `$RAW_DIR` (default `./raw`) and write to
`data-processed/<analysis>/`. See [methods/README.md](methods/README.md).

---

## Licence, citation and corrections

- **Prose, tables and derived data:** [CC BY 4.0](LICENSE)
- **Code:** [MIT](LICENSE-CODE)
- **Third-party papers and supplements** in `literature/` keep their own licences,
  which are recorded per file in [NOTICE](NOTICE). See
  [PUBLICATION-AUDIT.md](PUBLICATION-AUDIT.md) for what was checked, what was
  deliberately left out, and what remains uncertain.

Cite via [CITATION.cff](CITATION.cff).

**If something here is wrong, please say so** — see
[CONTRIBUTING.md](CONTRIBUTING.md). Corrections to this repository's own claims
are the most valuable contribution it can receive, and the record of them stays
public.
