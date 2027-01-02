# Proposed experiments

> ## ⚠️ This section is speculative. It is not a findings section.
>
> Everything in [`findings/`](../findings/) is something we did, with the data and
> the code attached. **Nothing in this directory has been done.** These are
> experiments we think someone should run, written out in enough detail that
> somebody with a lab could pick one up, argue with it, or reject it on sight.
>
> **No result in this directory exists.** No number here is a measurement. Where
> we give an expected outcome it is a prediction, and we say how confident we are
> and, in most cases, that we expect the answer to be negative.
>
> **This is not medical advice and no entry here is a treatment suggestion.**
> Several entries name licensed drugs. They are named as things to test in a
> dish or in a randomised trial, never as things for a patient to take.

---

## Why this directory exists

This repository's [findings](../findings/) are mostly negative. Two of our own
headline results were retracted by our own follow-up tests; a third was reduced
to nothing by a better method; all eight predictions of our own metabolic model
died. The useful output of that is not a list of answers. It is a fairly precise
map of **where the remaining questions are and what it would take to close
them** — and that map is worth writing down explicitly rather than leaving
implicit in a dozen "what would settle it" table rows.

Three constraints shape every entry:

1. **There is no animal model of lipedema** ([07](../knowledge-base/07-models-and-experimental-systems.md)),
   so no entry here proposes one as a step; the ones that would need one say so
   and stop.
2. **There is no validated biomarker** ([08](../knowledge-base/08-biomarkers.md)),
   so every clinical entry must either carry its own objective endpoint or admit
   it is resting on subjective pain.
3. **The public molecular footprint of the disease is close to exhausted** — two
   GEO series, four other sequencing projects, one proteomics deposit. Entries that need new tissue
   say so, and that is usually what makes them expensive.

---

## How to read an entry

Every entry uses the same nine headings, in the same order. The format is
deliberately unforgiving: an experiment that cannot fill in **Fails if** and
**What it cannot establish** is not an experiment, it is a hope.

| Heading | What goes in it |
|---|---|
| **Question** | The one thing the experiment answers, as a question with a yes/no or a number as its answer |
| **Why it follows** | What in this repository or the literature makes this the next thing to do. With links |
| **Design** | Enough detail to cost it and to criticise it |
| **Primary readout** | One measurement. Co-readouts listed separately and marked mandatory where they are |
| **Succeeds if / Fails if** | Pre-specified, numeric where possible, written before anyone runs anything |
| **Expected outcome** | Our honest prior, including when we expect a negative |
| **What it cannot establish** | The claims this experiment will not support even if it works perfectly |
| **Cost and resources** | Money, time, tissue, approvals |
| **Who could run it** | A real, named class of person or group — not "someone" |

[**E-06**](01-worked-example-adipose-fibrosis-spheroid.md) is the worked example.
It is the one entry where the costing has already been done to vendor-catalogue
level ([17](../knowledge-base/17-what-the-experiment-costs.md)), so it shows what
a fully specified entry looks like. The others are specified to the level of
"a lab could quote this", not "a lab could start on Monday".

---

## The experiments

Numbered in the order they were drafted and listed in that order, which is
**roughly** ascending cost — read the cost column rather than the position. Cost
is not importance: the three questions we think matter most (E-10, E-12 and E-13)
are also three of the most expensive.

**If one experiment here gets run, we would like it to be
[E-17](05-conservative-treatment-mechanisms.md#e-17--measure-sodium-chemically-in-liposuction-aspirate)** —
sodium and glycosaminoglycan measured chemically in liposuction aspirate, which
has never been done by any method, on tissue that is removed by the litre and
discarded. The two next-best buys are
[E-16](05-conservative-treatment-mechanisms.md#e-16--a-biopsy-endpoint-trial-of-a-therapy-that-already-works),
two biopsies added to a trial somebody else is already running, and
[E-04](02-reanalysis-and-measurement.md#e-04--test-cacna2d1-against-the-existing-pain-cohorts),
a qPCR panel on a cohort that already exists.

**E-18 is the one to read if you only care about sequencing.** It is not the
cheapest entry and it is not the one we most want run, but it is the one that
decides what several of the others are *for*: until somebody separates bound from
free sodium in a lipedema leg, "target tissue sodium" names two different
targets — the dermal matrix, or lymphatic fluid load — and the field is using a
trial endpoint that nobody has decomposed.

**Two entries are already struck through.** E-01 and E-02 were the two cheapest
things on this list, they were run while this section was being drafted, and both
came back negative — the matrisome does not move as a set and nothing in the depot
signature is leg-restricted body-wide. They are kept, marked settled, with what
they returned. **That is the intended life cycle of an entry here**, and we would
rather the struck-through rows accumulated than the list stayed tidy.

| # | Experiment | Cost | Needs | Expect |
|---|---|---|---|---|
| ~~[**E-01**](02-reanalysis-and-measurement.md#e-01--matrisome-enrichment-as-a-set-on-the-existing-tables)~~ | Matrisome set-level enrichment on tables already in this repo | hours, free | nothing new | **DONE — negative.** No matrix programme; core matrisome flat at p = 0.95 |
| ~~[**E-02**](02-reanalysis-and-measurement.md#e-02--cross-tissue-specificity-audit-of-the-survivors-against-gtex)~~ | GTEx cross-tissue specificity audit of the depot survivors | hours, free | GTEx API | **DONE — negative.** Nothing is leg-restricted; CACNA2D1 ranks 12th of 54 tissues |
| [**E-03**](02-reanalysis-and-measurement.md#e-03--re-analyse-pxd058489-for-matrisome-proteins) | Re-analyse PXD058489 for matrisome proteins | days, free | PRIDE | Thin, but it is the only matrix protein data that exists |
| [**E-04**](02-reanalysis-and-measurement.md#e-04--test-cacna2d1-against-the-existing-pain-cohorts) | Test CACNA2D1 against the existing sodium-MRI pain cohorts | weeks, ~free | a collaborator's cohort | Could easily be zero |
| [**E-05**](02-reanalysis-and-measurement.md#e-05--measure-α2δ-1-protein-rather-than-its-messenger-rna) | Measure α2δ-1 **protein**, not mRNA, in paired depot tissue | $3k–10k | banked tissue | Unknown. The honest answer is we do not know |
| [**E-06**](01-worked-example-adipose-fibrosis-spheroid.md) | **Anti-fibrotic compounds in a 3D adipose model** (worked example) | $8.3k consumables | BSL-2 lab | ~1 in 3 that any arm clears the bar |
| [**E-07**](03-mechanism-and-target-validation.md#e-07--pi3kγ-inhibition-in-the-conditioned-medium-transfer-assay) | PI3Kγ inhibition in the conditioned-medium transfer assay | $15k–40k | lipedema donor cells | The best-supported target test available |
| [**E-08**](04-biomarker-discovery.md#e-08--replicate-the-pyruvate-result-properly) | Replicate the pyruvate AUC 0.9992 result, pre-registered | $40k–120k | 100+ matched patients | It will not hold at 0.999. It might hold at 0.8 |
| [**E-09**](04-biomarker-discovery.md#e-09--quantitative-sensory-testing-at-scale) | Quantitative sensory testing at scale | $60k–150k | a clinic | The cheapest route to an objective endpoint |
| [**E-10**](05-conservative-treatment-mechanisms.md#e-10--dietary-sodium-restriction-with-a-sodium-mri-endpoint) | Dietary sodium restriction, ²³Na-MRI endpoint | $150k–400k | sodium-capable MRI | The single best-reasoned untested intervention |
| [**E-11**](05-conservative-treatment-mechanisms.md#e-11--vibration-therapy-against-manual-lymphatic-drainage-with-an-objective-endpoint) | **Vibration therapy vs MLD**, objective endpoint | $100k–250k | sodium-capable MRI | Genuinely uncertain, and cheap to deploy if real |
| [**E-12**](03-mechanism-and-target-validation.md#e-12--respirometry-on-paired-depot-biopsies) | Respirometry on paired depot biopsies | $50k–120k | fresh tissue, same day | Settles a live contradiction either way |
| [**E-13**](03-mechanism-and-target-validation.md#e-13--tissue-steroid-concentrations-by-mass-spectrometry) | Tissue steroid concentrations by mass spectrometry | $60k–150k | tissue + LC-MS/MS | This is how the estrogen question gets settled or buried |
| [**E-14**](04-biomarker-discovery.md#e-14--the-statin-natural-experiment) | The statin natural experiment (survey, already drafted) | ~$0 to us | an organisation with ethics cover | Probably null, and cheap to find out |
| [**E-15**](02-reanalysis-and-measurement.md#e-15--whole-tissue-paired-depot-controls-collected-to-match) | Whole-tissue paired-depot transcriptomes from women **without** lipedema. *(Six already exist: [PRJNA940039](../findings/whole-tissue-control.md))* | $30k–60k | 10 control donors | Unlocks every depot analysis including the retracted ones |
| [**E-16**](05-conservative-treatment-mechanisms.md#e-16--a-biopsy-endpoint-trial-of-a-therapy-that-already-works) | **Biopsy endpoint on a physical therapy** — only diet-induced weight loss has had one | $20k–50k bolted on | an existing trial | No change in collagen. The null is the point |
| [**E-17**](05-conservative-treatment-mechanisms.md#e-17--measure-sodium-chemically-in-liposuction-aspirate) | **Sodium and GAG measured chemically in liposuction aspirate** — never done by any method | $10k–30k | tissue that is currently discarded | Unsure, and it can embarrass either the hypothesis or the imaging |
| [**E-18**](05-conservative-treatment-mechanisms.md#e-18--separate-bound-from-free-sodium-in-the-lipedema-calf) | **Separate bound from free sodium in the calf** — decides whether tissue sodium is a matrix target or a fluid readout | $60k–150k | 7 T scanner + ²³Na limb coil + a physicist | We expect the free pool, at 60:40 — the deflating answer |

### Entries deliberately not here

- **Anything that needs an animal model as step one.** There is no animal model,
  building one is a multi-year programme, and writing "make a mouse" as an
  experiment entry would be a way of not having an experiment.
- **Docking, virtual screening or binder design** against any of our candidates.
  [There is no target with enough selectivity to be worth a binder](../findings/targeting-the-fibrotic-matrix.md#5-what-is-cheap-and-computational-and-could-be-done-now).
- **A larger bulk RNA-seq cohort of lipedema tissue.** The constraint is not
  sample size. A 1.6-fold gradient measured more precisely is still 1.6-fold.
- **Connectivity-map signature reversal.** It needs a defensible disease
  signature, and [we do not have one](../findings/drug-repurposing.md#not-done-connectivity-map-signature-reversal).
- **A fifth re-analysis of the same two GEO series.** The last two came back
  negative and the third explained the first two.

---

## If you are a researcher reading this

Take any of it. The licence is [CC BY 4.0](../LICENSE) and there is no
expectation of authorship, acknowledgement or contact. If you run one of these
and it fails, **that is a useful result and we would like to record it here** —
see [CONTRIBUTING.md](../CONTRIBUTING.md). If an entry is wrong, badly designed
or already done, saying so is the most valuable thing you can do with it.
