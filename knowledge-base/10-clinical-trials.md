# 10 — Clinical Trials

Source data: [`literature/clinicaltrials-lipedema.csv`](../literature/clinicaltrials-lipedema.csv) — the complete ClinicalTrials.gov registry for
lipedema, retrieved via API v2 (`query.cond=lipedema`), **93 studies**, sorted by start date.

---

## 10.1 The headline finding

**Of 93 registered lipedema studies in the history of the registry, three are drug trials — and
none of the three is a drug trial in lipedema.**

| NCT | Sponsor | Agent | Condition | n | Status | Results |
|---|---|---|---|---|---|---|
| **NCT05387733** | Caliway Biopharmaceuticals | **CBL-514** (injectable lipolytic), open-label phase 2 | **Dercum's disease** lipomas | 12 | Completed | **None posted** |
| **NCT06303570** | Caliway Biopharmaceuticals | **CBL-514** vs placebo, phase 2 | **Dercum's disease** | 19 | Completed | **None posted** |
| **NCT03492840** | Raziel Therapeutics | **RZL-012** (local injectable), phase 2 | Lipedema-adjacent | 12 | Completed | **Has results** — primary endpoint was *grade ≥3 intolerable side effects*, i.e. a tolerability study |

The remaining **90 studies** are physiotherapy, compression, diet, exercise, devices,
questionnaires, imaging and observational cohorts.

**There has never been a randomised, placebo-controlled, systemically-administered drug trial for
lipedema anywhere in the world.** The Pycnogenol® RCT (PMID 41393612) is the closest thing in the
published literature and does not appear as a registered interventional drug trial in this registry
pull.

For a disease estimated to affect somewhere between 1% and 11% of women, this is the central fact
about the therapeutic landscape.

---

## 10.2 The trials that matter

### Completed, practice-defining

| NCT | Study | Outcome |
|---|---|---|
| **NCT04272827** | **LIPLEG** — liposuction vs conservative therapy, 11 German centres, n=410 randomised | **Positive.** 68% vs 8% pain response, OR 26.2. Published *Lancet* 2026, PMID 42692034. See [09 §9.1](09-treatments.md#91-liposuction--the-only-level-1-evidence) |

LIPLEG is the only trial in the registry that has changed what is known about treating lipedema.

### Active and potentially practice-changing

| NCT | Study | Why it matters |
|---|---|---|
| **NCT05284266** | **The National Lipedema Study** — Haraldsplass, Norway, n=220. Liposuction **early vs late vs conservative**. Active, not recruiting | The only trial addressing **timing** — i.e. whether early surgery is disease-modifying rather than merely palliative. This is the closest thing in the world to a trial of a disease-course intervention |
| NCT05488977, NCT06558851 | NTNU endurance-training RCTs | Will roughly double the entire exercise evidence base (currently 115 women total) |
| NCT04632810, NCT07530341, NCT07965178, NCT07041684 | Ketogenic diet trials | NCT04632810 **is** the Lundanes RCT (published). The other three have no comparison diet; see [diet-in-lipedema](../findings/diet-in-lipedema.md) |
| **NCT05464927** | Visualizing Vascular Mechanisms of Lipedema — University of Virginia, n=110 | Largest dedicated mechanistic vascular imaging study |
| **NCT06399367** | Multispectral optoacoustic tomography (MSOT), Göttingen | Novel imaging biomarker |
| **NCT00833599** | NIRF lymphatic imaging, UTHealth, n=283 | **The largest imaging cohort in lipedema**; the source of the Rasmussen "dilated but not failing" finding |
| NCT05616962 | Vasculera / diosmiplex | One of the very few agent studies |

### Tissue and data resources

| NCT | Resource |
|---|---|
| NCT05861583 | Evaluation of Lipoedema Tissue Transcriptome |
| NCT06180850 | Building Lipedema Research Resources |
| NCT05628948 | Vascular Lab Resource Biorepository |
| **NCT02838277** | Insight Into Subcutaneous Adipose Tissue Disorders — the cohort behind Straub 2025 (PMID 40097137) |

See [07 §7.4](07-models-and-experimental-systems.md#74-biobanks-and-tissue-resources) for what
these resources do and do not collect.

---

## 10.3 Structural features of the trial portfolio

**Geographic concentration.** Turkey accounts for roughly **30 of the 93 studies** — approximately
one third of all lipedema trials ever registered. They are overwhelmingly small physical-medicine
and rehabilitation studies: questionnaire validations, single-centre physiotherapy comparisons,
device trials with n in the tens. Germany contributes the surgical evidence, Norway the diet and
exercise RCTs, the US the mechanistic and imaging work.

**Scale.** The median enrolment across the portfolio is small — most studies are under 100
participants. LIPLEG (410 randomised) and the NIRF imaging cohort (283) are outliers.

**Endpoints.** Dominated by subjective pain scales, limb circumference/volume, and quality-of-life
questionnaires. Very few trials use an objective tissue endpoint. None of the interventional trials
uses ²³Na MRI or quantitative sensory testing as a primary endpoint, despite both being the
best-performing objective measures available
([08 §8.5](08-biomarkers.md#85-imaging-as-biomarker--the-strongest-candidates)).

**Results reporting.** Both completed CBL-514 trials have **no results posted**. This is a
recurrent problem across the portfolio.

**Prevention and early intervention.** Essentially absent. NCT05284266 is the only study examining
intervention timing. **No trial has ever attempted to prevent progression in early-stage disease,
and no trial has ever enrolled adolescents at the pubertal onset window** — which is where a
disease-modifying therapy would have to act.

---

## 10.4 The trials that should exist and do not

In descending order of expected value:

1. **A randomised placebo-controlled GLP-1/GIP receptor agonist trial.** Licensed drugs, already
   widely used off-label in this exact population, the only pharmacology with any human signal
   ([09 §9.5](09-treatments.md#95-pharmacological-treatments)), and a 2,719-patient survey is
   currently standing in for evidence. Primary endpoint: pain; mechanistic endpoints: ²³Na MRI,
   QST, thigh SAT volume.

2. **A dietary sodium-restriction trial.** Near-zero cost, no safety barrier. Tests the single
   hypothesis that unifies the sodium-MRI findings, the MLD result and the
   effect of carbohydrate restriction
   ([09 §9.7](09-treatments.md#97-what-the-treatment-literature-implies-for-a-cure)).
   **That nobody has run this is the clearest omission in the portfolio.**

3. **A short-duration aromatase-inhibitor mechanistic trial** with tissue-steroid and sodium-MRI
   endpoints, to test the intracrine hyperestrogenism hypothesis
   ([05 §5.2](05-hormones.md#52-the-intracrine--local-hyperestrogenism-model)). Diagnostic as much
   as therapeutic.

4. **A prospective adolescent natural-history cohort** through puberty. The only way to observe
   incidence, identify the trigger, and define the window for disease modification. Expensive, slow,
   and indispensable.

5. **A proper early-vs-late surgical timing trial at scale**, extending NCT05284266. If early
   liposuction prevents stage III fibrosis, surgery becomes disease-modifying rather than palliative
   — which would be the closest thing to a cure currently achievable.

6. **An anti-CGRP or anti-NGF trial for lipedema pain.** Both drug classes are licensed, and both
   targets are elevated in lipedema skin (Chakraborty 2022, PMID 36142221). Pain is the primary
   symptom and no analgesic has ever been trialled mechanistically.

7. **A PI3Kγ inhibitor (eganelisib) proof-of-mechanism study** — gated on a preclinical model
   existing first ([07](07-models-and-experimental-systems.md)).

8. **Fibromyalgia-stratified re-analysis or prospective stratification** in any pain trial, since
   50% overlap currently makes every pain endpoint partly uninterpretable
   ([06 §6.3](06-comorbidities-and-metabolic-phenotype.md#pain-and-fibromyalgia-overlap--the-biggest-confounder-in-the-field)).

---

## 10.5 Feasibility notes

Two facts make the drug trials above more tractable than they first appear:

- **LIPLEG screened 1,973 patients and enrolled 453 in 18 months across 11 German centres.**
  Recruitment in lipedema is not the bottleneck. Patients are highly motivated and currently have
  almost nothing offered to them.
- **Germany performs thousands of lipedema liposuctions annually and discards the tissue.** Every
  tissue-based experiment in [07 §7.6](07-models-and-experimental-systems.md#76-the-experiment-i-would-run-first)
  can be run on material that is already being generated and thrown away, requiring consent and
  logistics rather than new clinical risk.

The binding constraints are **funding, an agreed case definition, and the absence of a preclinical
model** — not patients.
