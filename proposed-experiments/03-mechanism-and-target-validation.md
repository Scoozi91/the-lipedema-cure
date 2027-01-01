# Mechanism and target validation — E-07, E-12, E-13

Three experiments that each settle a specific mechanistic question the field is
currently arguing about from cross-sectional data that cannot settle it.

> **Speculative.** None of this has been done. The drugs named are named as
> things to test in a dish, never as things for a patient to take.

---

## E-07 — PI3Kγ inhibition in the conditioned-medium transfer assay

### Question

**Does blocking PI3Kγ prevent lipedema-conditioned medium from making healthy
endothelium leaky — and does it shift macrophage polarisation in the same
system?**

### Why it follows

**The conditioned-medium transfer system is the most valuable asset in this
field's experimental inventory**, because it is the only system in which a
lipedema phenotype is *reproduced* rather than merely *observed*: medium from
lipedema cells makes healthy endothelium leaky (Strohmeier 2022, PMID 35625899;
Al-Ghadban 2023, PMID 37686378). It is a screenable assay and
[chapter 07](../knowledge-base/07-models-and-experimental-systems.md#73-what-human-experimental-systems-do-exist)
says it could be run against a compound library tomorrow.

PI3Kγ is the target with the most convergent support in this repository.
Wolf 2022 (PMID 36605202) reported that **IPI-549 / eganelisib reversed the
macrophage and adipogenic phenotype in vitro**, which
[chapter 09](../knowledge-base/09-treatments.md#everything-else) calls the most
promising untested target. Our own
[LINCS screen](../findings/drug-repurposing.md) put **pictilisib (PI3K) at +4.02
selectivity** in adipose stem cells from entirely separate reasoning. Two
unrelated lines landing on one node is as close to convergence as this field
currently gets.

**And one line of evidence points the other way, which belongs here rather than
in a footnote.** In our depot comparison **PIK3CG itself is not differentially
expressed in a way that survives controls**: +0.40 in lipedema against +0.27 in
controls, interaction +0.13, p = 0.136
([control tests §1](../findings/control-tests-and-retractions.md#the-specific-claims-settled)).
PI3Kγ as a *target* does not depend on the gene being overexpressed, so that
negative does not sink it — but anyone proposing this experiment should know that
the expression data adds nothing to the case.

### Design

Three arms against the barrier readout and three against polarisation:

| Arm | Content |
|---|---|
| **Conditioning** | Medium from lipedema ASC/SVF (≥3 donors) and from BMI-matched control ASC/SVF (≥3 donors) |
| **Inhibitor** | Eganelisib (IPI-549, PI3Kγ-selective) at 5 half-log concentrations, applied **to the recipient endothelium**, and in a separate arm **to the conditioning cells** — these test two different hypotheses and must not be combined |
| **Comparator** | Pictilisib (pan-class I PI3K) at matched concentrations, to ask whether γ-selectivity matters |
| **Controls** | Vehicle, and a positive barrier disruptor (e.g. thrombin or VEGF-A) to prove the assay has dynamic range |

Barrier readout by **ECIS transendothelial electrical resistance**, continuous,
with transwell dextran flux as an orthogonal confirmation. Macrophage arm:
monocyte-derived macrophages, **not THP1** — our own screen found THP1 models the
wrong thing, and the CD163⁺/CD206⁺ crown-free phenotype in lipedema tissue is not
what a monocytic leukaemia line reproduces.

### Primary readout

**Area under the resistance curve over 24 h**, conditioned versus vehicle, with
and without inhibitor. Co-readout: CD163/CD206/CD80/CD86 surface expression by
flow cytometry in the macrophage arm.

### Succeeds if / Fails if

**Succeeds** if eganelisib restores ≥50% of the resistance lost to
lipedema-conditioned medium, dose-dependently, in ≥2 of 3 donor pairs, without
cytotoxicity. **Fails** if the rescue is under 50%, is not dose-dependent, or
appears equally against control-conditioned medium — which would mean the drug is
tightening endothelium generally rather than correcting anything.

### Expected outcome

**This is the best-supported target test currently available, and we still think
it is roughly even money.** The convergence is real but both lines are weak:
Wolf's result is a single in vitro reversal with no animal and no human data, and
ours is a transcriptional selectivity score in a cell type that is only
approximately right. Note also that our own barrier screen **failed outright** as
a screen — only 5 of 168 compounds were reproducible and **CDH5, the gene the
whole phenotype rests on, is not directly measured by L1000** — which is why this
entry proposes a physical barrier measurement rather than more data mining.

### What it cannot establish

- **That PI3Kγ inhibition treats lipedema.** Eganelisib is an oncology compound
  with immune-modulating systemic effects; restoring resistance in a dish is a
  long way from a patient.
- **Direction of causality in tissue.** The assay demonstrates that something
  secreted by lipedema cells damages endothelium. It does not establish that this
  is what happens in the patient, or that it happens first.
- **Anything about pain or volume**, the two things patients care about.

### Cost and resources

**$15,000–40,000** at a lab that already has ECIS and the donor cells; more if
lipedema donor cells must be sourced, which requires a surgical collaborator and
consent for research use of liposuction aspirate. 3–6 months.

### Who could run it

**The Vienna group (Priglinger, Strohmeier)** built the barrier assay and
produced the CDH5 result; **Al-Ghadban (UVA)** has lipedema donor cells and the
spheroid system. This is the experiment where the two groups' assets are
complementary, and a joint version would be better than either alone.

---

## E-12 — Respirometry on paired depot biopsies

### Question

**Is oxidative phosphorylation increased or decreased in affected lipedema
adipose tissue?**

### Why it follows

This is a **live, unresolved contradiction between two recent multi-omics
papers**: Straub 2025 (PMID 40097137) reports OXPHOS up, Santella 2026
(PMID 41580786) reports it down. Both are expression-based.

> **Updated 1 January 2027.** The contradiction is weaker than stated: Santella's abstract says down, but
> its own gene table and public reads show OXPHOS genes up, and its controls were breast and abdominal fat
> ([details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)). The case for
> measuring respiration directly is unchanged.

**We have now established twice over that expression data cannot settle it.** Our
first metabolic model appeared to answer the question, and then we found it only
answered it because of a hand-tuned floor parameter that sat **directly on the
disputed OXPHOS pathway**. Rebuilt by extraction with no floor, the two depots'
networks are **96% identical**, biomass flux matches to thirteen decimal places,
and **not one of eight predictions survives**
([metabolic model](../findings/metabolic-model.md)). That is not a weak answer; it
is a demonstration that the method cannot produce an answer.

**The question needs a functional measurement, which is respirometry.** It is
listed as such in [findings §3](../findings/README.md#3-what-is-open-and-what-would-settle-it)
and this entry is that row written out.

### Design

Paired abdominal and femoral subcutaneous biopsies, **processed within hours**,
from lipedema patients (n ≥ 12) and BMI-matched controls (n ≥ 12). Two
measurement routes, ideally both:

- **Oroboros high-resolution respirometry on permeabilised tissue**, substrate–
  uncoupler–inhibitor titration, giving complex I- and II-linked respiration,
  maximal uncoupled capacity and leak respiration per mg tissue and per mtDNA
  copy number.
- **Seahorse on isolated mature adipocytes and on SVF separately**, because the
  cellular source of any difference is the second question and bulk tissue cannot
  answer it.

Normalise to **mitochondrial content measured independently** (citrate synthase
activity and mtDNA copy number), not to protein alone — otherwise a composition
difference reads as a respiration difference, which is this repository's
most-repeated lesson.

### Primary readout

**Maximal uncoupled respiration per unit mitochondrial content**, femoral versus
abdominal, lipedema versus control, as a paired interaction.

### Succeeds if / Fails if

**Succeeds** — in the sense of resolving the question — if the depot × disease
interaction is significant in either direction with a consistent effect across
both measurement routes. **Fails** if the two routes disagree, or if variance
between donors swamps the depot effect, which in adipose respirometry is a real
risk.

### Expected outcome

**We expect the interaction to be small and the depot main effect to be large** —
that is, leg fat differing from abdominal fat in everyone, with lipedema adding
little. That is the pattern every other measurement in this repository has
followed. **If that is what happens, it dissolves the Straub/Santella
contradiction into a depot-sampling artefact**, which would be a genuinely useful
result and would explain why two careful groups disagree.

### What it cannot establish

Causation or direction. Mitochondrial function in diseased tissue is as likely to
be a consequence as a cause, and with no animal model there is no way to order
them.

### Cost and resources

**$50,000–120,000** including biopsy collection, ethics approval, consumables and
instrument time. **The hard constraint is logistics, not money**: respirometry
needs fresh tissue, which means the biopsy clinic and the Oroboros must be in the
same building, or close to it.

### Who could run it

A metabolic-physiology group with respirometry in-house and access to lipedema
patients — the combination is uncommon, which is probably why this has not been
done. Cifarelli's group (whose *Diabetes* 2025 paper, PMID 39652636, explicitly
calls for functional studies in lipedema tissue) is the obvious place to ask.

---

## E-13 — Tissue steroid concentrations by mass spectrometry

### Question

**Does affected lipedema adipose tissue contain more estrogen than matched
control tissue?**

### Why it follows

**This is the experiment that our own retraction demands**, and it is the clearest
example in this repository of a question surviving the death of the evidence that
raised it.

Our original headline was local intracrine estrogen excess: aromatase (CYP19A1)
up 2.2×, GREB1 up, ESR1 down in the affected depot. **It did not survive
controls.** Against ten women without lipedema the control depot contrast
correlates with ours at **r = 0.915** with 90% directional agreement; aromatase is
significantly raised in gluteofemoral fat **in control women too** (+0.68,
p = 0.004); and **GREB1, the estrogen-response readout, has a *larger* gradient in
controls (+1.24) than in lipedema (+0.78)** — which points mildly the wrong way.
AKR1C1 and AKR1C2 match controls to two decimal places.
[Full write-up](../findings/control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no).

**Aromatase is higher in gluteofemoral fat in everyone.** What that kills is our
measurement, not the hypothesis. The field's reasons for suspecting local estrogen
biology — pubertal onset, female restriction, the hormonal transitions that
patients describe as inflection points ([05](../knowledge-base/05-hormones.md)) —
are untouched by it. **But it can only be tested on tissue steroid
concentrations against matched controls, not on depot expression**, and that is
exactly what nobody has done.

### Design

Paired abdominal and femoral subcutaneous biopsies, lipedema (n ≥ 15) and
**BMI-, age- and menopausal-status-matched controls** (n ≥ 15), with a **matched
serum draw at the same visit**. **LC-MS/MS steroid panel on tissue**: estradiol,
estrone, estrone sulfate, testosterone, androstenedione, DHEA and DHEA-S, with
stable-isotope internal standards and a validated extraction from lipid-rich
matrix — which is the technically hard part and the reason this has not been done
casually.

Report **tissue-to-serum ratio per depot per subject**, because the quantity of
interest is local production, not circulating hormone. Pre-specify menstrual-cycle
phase or restrict to a single phase; in postmenopausal subjects, record all
exogenous hormone use and analyse separately rather than excluding.

### Primary readout

**Tissue estradiol concentration per g lipid, femoral versus abdominal, as a
disease × depot interaction**, with the tissue-to-serum ratio as the co-primary.

### Succeeds if / Fails if

**Succeeds** if the interaction is significant with a tissue-to-serum gradient
exceeding what the control depot contrast produces. **Fails** if tissue estradiol
tracks serum in both groups, or if the femoral-over-abdominal gradient is the same
size in controls — **which is precisely the result that killed the expression
version**, and the single most likely outcome.

### Expected outcome

**We expect it to be negative**, for the same reason the expression version was:
gluteofemoral fat appears to be a more aromatase-active depot in all women, and
nothing in our data suggests lipedema adds to that. We propose it anyway because
it is the correct measurement, because the hypothesis is prominent enough in the
field that it will keep being asserted until somebody measures it properly, and
because a well-controlled null would **retire it** rather than leave it
circulating.

### What it cannot establish

- **Direction.** Higher local estrogen in diseased tissue could be consequence as
  easily as cause — more adipose tissue with more aromatase-bearing stroma is a
  sufficient explanation for any positive.
- **Anything about treatment.** A positive result would not justify an aromatase
  inhibitor; it would justify a short mechanistic trial with pre-specified safety
  monitoring, which is a separate and much larger undertaking
  ([05 §5.6](../knowledge-base/05-hormones.md#56-hormonally-targeted-therapeutics-what-exists-and-what-doesnt)).
- **It cannot rescue the retracted expression finding.** Even a positive here
  leaves that analysis dead; it was measuring normal depot biology and will go on
  having measured normal depot biology.

### Cost and resources

**$60,000–150,000**: biopsy collection and ethics, a validated tissue steroid
LC-MS/MS method (method development is a real line item, not an afterthought),
and matched control recruitment, which is usually the slowest part.

### Who could run it

A clinical-endocrinology group with steroid mass spectrometry — these exist in
numbers and the method is mature in other indications. The missing piece is
access to **paired-depot lipedema tissue with matched controls**, which is the
same bottleneck as [E-05](02-reanalysis-and-measurement.md#e-05--measure-α2δ-1-protein-rather-than-its-messenger-rna)
and [E-12](#e-12--respirometry-on-paired-depot-biopsies). **One biobank would
serve all three**, and building it would be worth more than any single experiment
on this page.
