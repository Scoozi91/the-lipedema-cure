# Biomarker discovery — E-08, E-09, E-14

**There is no validated biomarker for lipedema.** Not for diagnosis, not for
staging, not for treatment response. The 2026 Delphi consensus says so formally,
with 93.4% agreement: *"Currently, no imaging, serological or genetic tests, or
clinical measurement instruments, are officially approved to verify the clinical
diagnosis."*

[Chapter 08](../knowledge-base/08-biomarkers.md) argues that **a validated
biomarker is the highest-leverage single deliverable in lipedema, ahead of any
therapeutic**, because without one: trials need 12-month subjective endpoints
(LIPLEG took five years), diagnosis takes ~20 years, cohorts cannot be harmonised
so no two studies measure the same disease, and early disease cannot be
identified — which means disease-modifying therapy cannot be tested in the window
where it would matter.

These three entries are the cheapest routes into that problem.

> **Speculative.** None of this has been done.

---

## E-08 — Replicate the pyruvate result properly

### Question

**Does plasma pyruvic acid discriminate lipedema from BMI-matched controls — and
from painless constitutional lipohypertrophy — in an independent cohort with
pre-registered analysis?**

### Why it follows

Kempa S et al., *Int J Mol Sci* 2023 (PMID 38139266) reported NMR metabolomics in
25 lipedema versus 25 obese versus 25 lean women, with **pyruvic acid
discriminating at AUC 0.9992**, plus lower histidine and phenylalanine.

**An AUC of 0.9992 in a disease with a 20-year diagnostic delay would be
transformative if real, and it has never been replicated.** Our priors are heavily
sceptical and we say why: n = 25 per group, single centre, no cross-validation, no
external validation set, and **a near-perfect AUC in biology is almost always a
batch or pre-analytical artefact** — pyruvate in particular is highly sensitive to
sample handling and time-to-freeze. Partially consistent findings (reduced lactate
and pyruvate) appear in the same group's later premenopausal cohort (PMID
42325630), which is supportive but not independent.

**That is exactly the profile of a result that must be replicated rather than
cited.** It currently gets cited.

### Design

Prospective, **pre-registered**, multi-centre where possible. Three arms, and the
third is the one that matters:

| Arm | n | Why |
|---|---|---|
| Lipedema, committee-adjudicated diagnosis | ≥60 | |
| **BMI-, age- and adiposity-matched controls** | ≥60 | Any analyte that scales with fat mass is not a biomarker; every lipedema cohort has more fat than its lean comparator |
| **Painless constitutional lipohypertrophy** | ≥40 | **The hard discrimination, and almost no study includes it.** Lipedema versus lean is not the clinical question |

**Pre-analytics are the experiment, not a detail**: fixed fasting state, fixed
time of day, standardised tube type and draw order, **time-to-freeze recorded in
minutes and pre-specified as a covariate**, and samples from all arms processed in
interleaved batches by staff blinded to arm. Pre-register the primary analysis,
the AUC threshold, and the handling of the discovery analytes (pyruvate,
histidine, phenylalanine) separately from any exploratory panel. Hold out an
external validation set collected at a different centre.

### Primary readout

**AUC for pyruvic acid, lipedema versus BMI-matched control**, with the
lipohypertrophy comparison as co-primary.

### Succeeds if / Fails if

**Succeeds** if AUC ≥ 0.85 in the held-out validation set against BMI-matched
controls. **Fails** below that. Pre-specify this and do not move it afterwards.

### Expected outcome

**It will not hold at 0.999. It might hold at 0.8.** Our honest position is that
the original figure is probably pre-analytical, and that a residual real signal of
moderate size is plausible given the metabolic phenotype in
[06](../knowledge-base/06-comorbidities-and-metabolic-phenotype.md). **If it holds
at even 0.85 it is the field's first diagnostic test**, which is why a probable
negative is still worth the money — the asymmetry of payoff is extreme and
nothing else in the biomarker literature comes close.

The same design should carry **endostatin**, which is one of only two replicated
serum findings in the field (lower in lipedema, 85 vs 96 ng/mL, p = 0.038; Kempa
2026, PMID 42505579), as a secondary analyte at no extra recruitment cost.

### What it cannot establish

- **Diagnosis against an unvalidated reference standard is circular.** Chapter 08
  §8.6 makes this the first requirement of any biomarker programme: anchor the
  phenotype on committee adjudication with pre-specified criteria, or on an
  objective feature such as QST plus sodium MRI, and **report the circularity you
  could not remove**.
- Nothing about mechanism. Pyruvate discriminating would not explain anything.
- Nothing about staging or treatment response without separate longitudinal work.

### Cost and resources

**$40,000–120,000** depending on whether recruitment rides on an existing clinic.
NMR or LC-MS metabolomics is cheap per sample; **recruitment of a matched
lipohypertrophy arm is the expensive and slow part**, and it is the part that
cannot be dropped.

### Who could run it

A lipedema surgical or lymphology centre with a metabolomics collaborator — the
German and Austrian centres see the patient volume, and the original Regensburg
group has the assay. **An independent group replicating it would be worth more
than the same group extending it**, and that should be said plainly when asking.

---

## E-09 — Quantitative sensory testing at scale

### Question

**Does quantitative sensory testing discriminate lipedema from BMI-matched
controls and from lipohypertrophy, in hundreds rather than dozens of patients —
and does the thigh-selective pattern separate lipedema from fibromyalgia?**

### Why it follows

QST is, on our reading, **the most under-used instrument in the field**.
Dinnendahl 2024 (PMID 38617100) found pressure pain threshold **roughly halved**
and vibration detection threshold **roughly 2.5× raised**, *selectively at the
affected thigh with a normal hand*, with normal pain psychometrics. Chapter 08
calls it the best-performing objective diagnostic signal published to date, and
chapter 01 agrees.

Three things make it the cheapest serious biomarker opportunity available:

1. **It is cheap, portable and objective** — an algometer and a vibrameter, not a
   7T scanner.
2. **The anatomical pattern is mechanistically interpretable and diagnostically
   specific**: thigh-affected with normal hand is a regional phenotype, which is
   what lipedema is.
3. **It may separate lipedema from fibromyalgia**, and the 50% fibromyalgia
   overlap is the biggest confounder in the field — **never mentioned once in
   LIPLEG's 125 pages of protocol and statistical analysis plan**, not recorded,
   not stratified, not adjusted for
   ([control tests §4](../findings/control-tests-and-retractions.md#4-bonus-what-the-lipleg-appendix-answered)).
   That confound stands unaddressed in the only randomised trial the disease has.

**And nobody has reported QST in more than a few dozen lipedema patients.**

### Design

Multi-centre, ≥300 participants across four arms: lipedema (stages I–III,
stratified), BMI-matched controls, **painless lipohypertrophy**, and
**fibromyalgia without lipedema**. Standardised DFNS-style protocol: pressure pain
threshold, vibration detection threshold, mechanical detection and pain
thresholds, thermal thresholds, at **two sites — affected thigh and unaffected
hand — in every participant**, because the within-person regional contrast is the
signal and a single site throws it away.

Co-collect the two cheap imaging measures so a composite can be tested:
**ultrasound subcutaneous thickness** (published cutoffs, BMI-independent at the
mid-arm point) and **DXA leg-fat/total-fat ratio** (≥0.383).

### Primary readout

**Thigh-minus-hand pressure pain threshold z-score difference**, as a single
per-person number, and its AUC for lipedema against each comparator arm.

### Succeeds if / Fails if

**Succeeds** if the regional contrast gives AUC ≥ 0.80 against lipohypertrophy —
the comparator that matters — with a pre-specified cutoff that holds in a held-out
centre. **Fails** below 0.80, or if it discriminates against lean controls only,
which would mean it is measuring adiposity.

### Expected outcome

**We think this is the most likely of the biomarker entries to produce something
usable**, because the effect size reported is large, the measurement is physical
rather than biochemical, and the regional-contrast design controls for the main
confounders by construction. We would still expect the fibromyalgia separation to
be messier than hoped, since the two conditions genuinely co-occur in roughly half
of patients and a co-occurring case has both patterns.

### What it cannot establish

- **It is not a disease mechanism.** A lowered pain threshold is the symptom
  measured precisely, not an explanation of it.
- **It cannot resolve the fibromyalgia overlap for individual patients**, only
  describe how the groups differ.
- Psychophysical thresholds depend on instruction, attention and expectation; QST
  is objective in the sense of being quantitative, not in the sense of being
  independent of the participant.

### Cost and resources

**$60,000–150,000** for a properly multi-centre version, far less for a
single-centre study of 100. Equipment is a few thousand dollars. **The cost is
staff time and recruiting the two comparator arms.** No tissue, no ethics
complexity beyond standard non-invasive consent, and no scanner.

### Who could run it

Dinnendahl and colleagues already have the protocol and the result. Any lymphology
or pain clinic with a lipedema caseload could add the second arm. **This is the
entry on this page most suitable for a motivated clinician without a research
budget**, and the one most likely to be run by somebody reading this.

---

## E-14 — The statin natural experiment

### Question

**Do women with lipedema who have taken a statin for years for ordinary
cardiovascular reasons report a different symptom course from those who have
not?**

### Why it follows

Our [drug screen](../findings/drug-repurposing.md) puts **pravastatin** forward as
the single candidate combining a reproducible, selective, non-cytotoxic
anti-fibrotic signal in the right cell type with **four decades of safety data in
exactly the population that gets lipedema**. The experiment that would test it
properly is [E-06](01-worked-example-adipose-fibrosis-spheroid.md), and that costs
$30,000–75,000 to have run.

**Meanwhile a substantial fraction of women with lipedema are over 50 and some are
already taking statins. That is an accidental natural experiment sitting in the
patient population, and nobody has looked at it.** The design is already accepted
by the field: the 2026 GLP-1 lipedema survey (PMID 42656629) drew **2,852
respondents** using PROMIS Global-10 and a three-way exposure stratification.

**The instrument for this is already written** and published in this repository:
[`outreach/statin-survey/instrument.md`](../outreach/statin-survey/instrument.md),
free to take.

### Design

Cross-sectional patient survey: statin exposure (ever/current/never), **which
statin** — pravastatin against the lipophilic statins is the mechanistically
interesting contrast — dose, duration, and symptom course, with PROMIS Global-10
and a lipedema symptom panel. Stratify by age, BMI, stage and menopausal status.
Pre-specify the primary comparison before fielding.

### Primary readout

PROMIS Global Physical Health, current statin users versus never-users, adjusted
for age, BMI and stage.

### Succeeds if / Fails if

This survey cannot succeed in the sense of establishing benefit, and saying it
could would be dishonest. **It succeeds as a screening step**: a clear null makes
the expensive experiment much harder to justify, and a signal makes it much easier
to fund. Pre-specify which of those two the result will be read as, before
fielding.

### Expected outcome

**Probably null, and cheap to find out.** The asymmetry is the point:

- If women on long-term statins report no difference in course, **pravastatin dies
  for the price of a questionnaire instead of $40,000.**
- If they report a difference, it is the single strongest argument available for
  funding the real experiment — and the kind of result that makes a lab return an
  email.

### What it cannot establish

**This cannot establish that pravastatin does anything**, and that belongs on the
front page of any such survey:

- **Confounding by indication is severe.** Statin users are older, heavier and
  have more comorbidity than non-users.
- **Recall of symptom change over years is poor.**
- **Self-selected survey samples are not representative.**

Treat a positive as a reason to ask a question, never as evidence of benefit, and
say so to anyone you show it to.

### Cost and resources

**Close to zero for us; not zero in total.** This is the entry where our own
earlier costing was wrong and was corrected: we previously said an individual
could field this for about $200, citing the GLP-1 survey as precedent. Checking
its authorship, **every author is affiliated to the Lipedema Foundation** — it is
not a precedent for an individual, it is evidence that an organisation already runs
this exact design with the ethics apparatus in place. Two costs were missing: an
**ethics review**, which an unaffiliated person must buy from an independent board
for more than the survey costs, and **electronic PROMIS administration**, which is
fee-exempt for non-profits and not for individuals. The reasoning is in
[`outreach/statin-survey/ethics-and-approvals.md`](../outreach/statin-survey/ethics-and-approvals.md).

### Who could run it

**An organisation that already runs patient surveys in this disease** — the
Lipedema Foundation most obviously, or a national patient association with
institutional ethics cover. **The right move is to hand the drafted instrument
over, not to field it**, and that is what the instrument is written for.
