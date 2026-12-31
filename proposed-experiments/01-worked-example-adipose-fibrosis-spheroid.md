# E-06 — Anti-fibrotic compounds in a 3D adipose model

**The worked example.** This is the only entry whose costing has been done to
vendor-catalogue level, in
[17 — What the experiment costs](../knowledge-base/17-what-the-experiment-costs.md).
It is reproduced here in the section's standard format so that the format has a
reference implementation. **Where this page and chapter 17 differ, chapter 17 is
the authority** — it carries the itemised prices, the vendor links and the three
priced routes.

> **Speculative.** Nothing below has been done. No number on this page is a
> measurement.

---

## Question

**Does pravastatin, a ROCK inhibitor or a PI3K inhibitor reduce actual collagen
content in a three-dimensional human adipose-stromal tissue under a fibrotic
stimulus — or do they only move transcripts in flat culture?**

## Why it follows

Our [LINCS screen](../findings/drug-repurposing.md) produced exactly one
productive panel out of four: fibrosis in adipose-derived stem cells, 56 of 2,345
compounds reproducible, led by **pravastatin** (selectivity +2.85, 181 registered
trials, phase 4), with **GSK-429286A** (ROCK, +3.41) and **pictilisib/GDC-0941**
(PI3K, +4.02) as the two mechanism classes worth more than their individual
compounds. PI3K also arrives independently, from
[Route A](../knowledge-base/13-three-routes-to-a-cure.md)'s reasoning about
Wolf 2022's macrophage reversal — two unrelated lines pointing at one node is the
most interesting thing in that analysis.

All three are **transcriptional hints in 2D monolayer**, which is the weakest
class of evidence this repository produces. The 2026 Frontiers review of in vitro
lipedema models (Soni K & Abbott RD, PMID 42093722) showed that estrogen
responses in lipedema ASCs are **absent or reversed between 2D and 3D**, so a 2D
hit may invert in tissue. That is precisely why this experiment is 3D and
precisely why running it in 2D would not be worth the reagents.

## Design

| Element | Specification | Why |
|---|---|---|
| Cells | Human adipose-derived MSC, **3 unrelated female donors**, passage ≤5 | Donor variation in ASC behaviour is large and is the main reason [this literature contradicts itself](../knowledge-base/11-open-questions-and-gaps.md). One donor is not a result |
| Format | **Spheroids**, 5,000 cells/well, ultra-low-attachment round-bottom 96-well, 100 µL | Responses invert between 2D and 3D (PMID 42093722) |
| Fibrotic stimulus | **TGF-β1, 10 ng/mL**, from day 3, refreshed every 48 h | Without it there is no fibrosis to reduce. The most commonly omitted control in this kind of work |
| Compounds | Pravastatin 0.1–30 µM; ROCK inhibitor 0.03–10 µM; pictilisib 0.01–3 µM — **5 half-log concentrations each**, DMSO ≤0.1% | A single concentration cannot distinguish a real effect from a toxic one |
| Treatment window | Day 3 → day 10 | Long enough for matrix turnover |
| Scale | 16 conditions × 3 donors; 6 spheroids per hydroxyproline pool, 6 replicate wells for viability → ~8 plates | |

## Primary readout

**Hydroxyproline per µg DNA**, on pools of six spheroids. Collagen protein, not
messenger RNA. The entire point of the experiment is to stop measuring
transcription.

**Mandatory co-readout: CellTiter-Glo 3D viability on parallel wells.** This is
non-negotiable. Our own screen was initially topped by thiostrepton, cephaeline
and puromycin, which reduce collagen by killing the cell. **Any result from this
assay without a viability arm is uninterpretable**, and we say so because we
produced exactly that artefact ourselves before fixing it.

Free third readout: brightfield spheroid diameter at days 0, 3, 7 and 10. Costs
nothing and catches gross toxicity early.

## Succeeds if

**≥30% reduction in hydroxyproline/DNA with <20% viability loss, in ≥2 of 3
donors**, for at least one compound at two adjacent concentrations.

## Fails if

Any of: no arm reaches 30%; the reduction tracks viability loss; or the effect
appears in only one donor. **A one-donor effect is a failure of this experiment,
not a weak positive.**

## Expected outcome

**Roughly one in three that any arm clears the bar.** Pravastatin is the pick for
translational reasons rather than screen rank — four decades of safety data in
exactly the population that gets lipedema — but pictilisib and the ROCK compound
score higher, and if the mechanism classes are real it is more likely one of them
that moves hydroxyproline.

One honest discordance to watch: **fasudil, an approved ROCK inhibitor, scored
−1.52** in our own panel on a single signature, against GSK-429286A's +3.41.
Either the class effect is real and fasudil's one signature is noise, or the ROCK
result is noise. This experiment separates them.

## What it cannot establish

- **That any of these drugs would help a patient.** This is three compounds in
  healthy donor cells in a dish, under an artificial fibrotic stimulus. It is a
  screening step whose job is to kill candidates cheaply.
- **Anything about lipedema specifically.** The cells are generic human ASCs, not
  lipedema donor cells. LINCS contained no lipedema cells and neither does this
  design. Running it in lipedema donor ASCs would be a better experiment and a
  harder one to resource (see [E-07](03-mechanism-and-target-validation.md#e-07--pi3kγ-inhibition-in-the-conditioned-medium-transfer-assay)).
- **Potency or dose.** Five half-log concentrations in three donors gives a
  direction, not an EC50.
- **Anything about pain**, which is the symptom that matters, and which no dish
  measures.

**It is a pilot, not a powered study.** Three donors with six-spheroid pools
detect a large effect reliably and a moderate one not at all. That is the correct
design for this stage and it should be read as such.

## Cost and resources

**≈$8,300 in consumables**, itemised against vendor catalogue numbers in
[17 §2](../knowledge-base/17-what-the-experiment-costs.md#2-materials-itemised).
**$30,000–75,000 to have a CRO run it**; $15,000–25,000 for a weaker single-donor
version. Roughly 6–8 weeks of hands-on work, realistically 3–4 calendar months.

**Access, not money, is the binding constraint.** Human primary cells require
BSL-2 containment and an Institutional Biosafety Committee approval that a private
individual cannot obtain; community biology labs are BSL-1 and say so; most
suppliers will not ship primary human cells to a residential address. Chapter 17
§3 Route 3 says plainly that doing this yourself is not viable, and that is the
one place in this whole project where the answer is simply no.

## Who could run it

A lab that already does adipose 3D culture, which has the cells, the incubators,
the biosafety approval and the trained hands. Three named targets, with the
reasoning in [17 §3 Route 2](../knowledge-base/17-what-the-experiment-costs.md#route-2--find-an-academic-lab-to-run-it-as-a-collaboration-08000-cash-312-months-to-land-it):

1. **Prof. Rosalyn D. Abbott**, Biomedical Engineering, **Carnegie Mellon
   University** (courtesy appointment in Materials Science and Engineering) —
   senior author of the in vitro lipedema models review, and the group behind the
   silk-fibroin adipose scaffold that sustains lipid-laden cells from human
   adipose tissue for over three months. **Best single fit in the world for this
   experiment.**
2. **Sara Al-Ghadban, PhD**, Plastic Surgery, Maxillofacial & Oral Health,
   **University of Virginia** — the only group that has published **lipedema ASC
   spheroids**. Has the exact assay and, unlike anyone else, the exact cells.
3. **Dr Eleni Priglinger** and **Karin Strohmeier**, **Ludwig Boltzmann Institute
   for Traumatology in cooperation with the AUVA, Vienna** — produced the CDH5
   endothelial barrier result that Route A rests on.

Draft approach letters to all three exist and are deliberately not published in
this repository; the costing chapter explains what makes an approach credible —
the analysis is already done, already documented, and already
[says what is wrong with itself](../findings/control-tests-and-retractions.md).
