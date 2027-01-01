# 13 — Three Routes to a Cure

Three genuinely different bets, not three flavours of one. Each targets a different *level* of the
disease, each would be pursued differently, each fails for a different reason, and each has a
specific experiment that would kill it. They are not mutually exclusive — but if you could only
fund one, the choice matters, so I have said which one I would pick and why.

| | Route A | Route B | Route C |
|---|---|---|---|
| **Name** | Break the stromal loop | Shut off the local estrogen engine | Find the somatic lesion |
| **Level** | Tissue maintenance | Trigger / driver | Origin |
| **Delivers** | Disease arrest | Disease arrest + possible regression | Prevention and true cure |
| **Lead agent** | Eganelisib (PI3Kγ inhibitor) | Aromatase inhibitor / 17β-HSD1 inhibitor | Pathway inhibitor chosen by the driver found |
| **Precedent** | Rheumatoid/fibrotic disease | Endometriosis, gynecomastia | PIK3CA overgrowth → alpelisib |
| **Cost to first human signal** | **$9–15M** | **$4–8M** | **$3–6M (discovery only)** |
| **Time to first human signal** | ~36 months | **~20 months** | ~24 months to a driver; 48+ to a drug |
| **Probability of a useful answer** | High | High | Medium |
| **Probability of a cure** | Low (control, not cure) | Medium | **Highest if it hits** |
| **My ranking** | 2 | **1 — start here** | 3 by speed, **1 by upside** |

**My recommendation: run B and C in parallel, with A's screening platform built underneath both.**
B is the fastest honest test of the dominant hypothesis and uses generic drugs. C is the only route
that could end the disease rather than suppress it, and its discovery phase is the cheapest thing on
this page. A is the best-developed target but is gated on a preclinical model that does not yet
exist, so it should be the *platform* that B and C screen against rather than the opening move.

---

## Route A — Break the self-reinforcing stromal loop


> **An independent line arrives at the same node.** This route proposes
> **eganelisib (IPI-549, PI3Kγ)** on mechanistic grounds. Separately, screening the
> whole LINCS L1000 corpus for compounds that reduce fibrosis gene expression in
> **adipose-derived stem cells** puts the PI3K inhibitor **GDC-0941 (pictilisib)**
> near the top (selectivity +4.02, reproducible across doses, not cytotoxic) —
> reasoning that shares nothing with the argument below
> ([repurposing](../findings/drug-repurposing.md)). Two unrelated lines pointing at
> PI3K is the strongest convergence in this repo. It is still only transcriptional,
> in 2D, in cells from people without lipedema.
### The mechanistic bet

Lipedema is **maintained**, regardless of how it started, by a closed loop in the affected depot:

```
secreted stromal factor → endothelial adherens junctions disassemble (VE-cadherin ↓)
    → capillary leak + fragility → interstitial protein and Na⁺ accumulation
    → macrophage recruitment → fibrosis → more stromal dysfunction ──┐
    ▲                                                                 │
    └─────────────────────────────────────────────────────────────────┘
```

If that loop is real, **breaking it anywhere arrests the disease**, and you do not need to know the
original cause. That is the attraction: it is cause-agnostic.

### What supports it

- **The phenotype transfers.** Conditioned medium from lipedema stromal vascular fraction makes
  *healthy* endothelial monolayers leaky and reduces VE-cadherin (Strohmeier K et al.,
  *Biomedicines* 2022, PMID 35625899). A secreted, identifiable, in-principle druggable mediator.
- **One drug already reverses a lipedema cellular phenotype.** PI3Kγ inhibition (IPI-549 /
  eganelisib) repolarised macrophages and normalised adipogenic lipid accumulation in lipedema
  tissue ex vivo (Wolf S et al., *Front Immunol* 2022, PMID 36605202).
- ~~**PIK3CG is elevated in the diseased depot in vivo** — +0.40 log2FC, p=0.0007, reproduced after
  weight loss, from my re-analysis of GSE274137. Independent cohort, different method, same
  target.~~ **Does not survive the control test.** In the ten control women the same depot
  contrast gives +0.27 (p = 0.136), so the elevation is in line with normal leg fat and
  cannot be called disease-specific
  ([the control tests](../findings/control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
  The PI3Kγ target still rests on the ex-vivo reversal above, which is unaffected.
- **Capillary fragility exceeds BMI- and WHR-matched obesity** (Szolnoky G et al., *Lymphology*
  2017, PMID 30248725).
- ~~**Macrophage content is genuinely raised**, and the M1/M2 argument appears to be a marker-panel
  artefact over a real increase (my analysis, §3).~~ **Withdrawn as support.** Macrophage
  markers rise in the control women's gluteofemoral fat too, and CD163, MRC1 and CSF1R
  rise *further* in them than in lipedema
  ([the control tests](../findings/control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
  The marker-panel point still stands as a reading of the published disagreement;
  it is not evidence from our data. Macrophage enrichment in lipedema against
  *matched controls* rests on the published cohorts
  ([03](03-pathophysiology.md#the-m2--cd163-position)), not on this analysis.
- **Tissue sodium tracks pain (ρ=0.55) and stage (ρ=0.82)** and falls with manual lymphatic drainage
  alongside pain (Crescenzi R et al., PMID 29280322, 32270924; Nöll E et al., PMID 42909292).
- **A glycosaminoglycan-remodelling program (HPSE, HAS2, HS3ST2) sits in the same depot as the
  sodium**, which gives the sodium arm of the loop a candidate molecular mechanism
  (my analysis, §4). **This is the one part of that analysis that is not simply depot
  biology** — in the ten control women HPSE is +0.19, HAS2 +0.03 and HS3ST2 +0.09, all
  flat — but HS3ST2 then correlates at r = +0.58 with the myeloid composition shift, so
  it needs matched whole tissue before it can be called a result
  ([the control tests](../findings/control-tests-and-retractions.md)).

### The programme

1. Convert the conditioned-medium → endothelial barrier system into a validated, plate-based,
   quantitative assay.
2. **Identify the secreted mediator** — secretome proteomics with size fractionation and
   depletion/add-back.
3. Screen annotated compound libraries against the barrier assay, with PI3Kγ inhibition,
   mast-cell stabilisation and 17β-HSD1 inhibition as positive-control arms.
4. Validate hits in patient-derived explants (barrier integrity, collagen deposition, Na⁺ handling).
5. **Run the free experiment immediately and in parallel: a randomised dietary sodium-restriction
   trial** with ²³Na MRI and pain endpoints. It needs no drug, no IND and no model, and it tests the
   loop's sodium arm directly.
6. Proof-of-mechanism trial of eganelisib once a model exists.

### What would falsify it

- Secretome from **early-stage** lipedema tissue does **not** permeabilise healthy endothelium.
  (If the transfer effect is only present late, it is a consequence, not a driver.)
- Blocking macrophage recruitment in explant does not reduce collagen deposition.
- Sodium restriction moves tissue sodium but **not** pain — which would sever the loop's link to the
  symptom that matters.
- No consistent secreted mediator is identifiable across donors.

### Cost and time

| Item | Cost | Duration |
|---|---|---|
| Barrier assay development + validation | $0.6M | 9 mo |
| Secretome mediator identification | $1.2M | 15 mo |
| Compound screening + hit confirmation | $2.5M | 18 mo |
| Explant validation platform | $1.5M | shared with Route C |
| **Sodium-restriction RCT (n≈80, ²³Na MRI)** | **$1.2M** | **15 mo** |
| Eganelisib proof-of-mechanism (n≈30) | $4–8M | 18 mo |
| **Total to first human signal** | **$9–15M** | **~36 mo** |

### Honest assessment

The best-developed science and the weakest endgame. Even if it works completely it delivers
**disease arrest, probably requiring indefinite therapy** — the fibrosis already laid down does not
un-deposit. It is also gated on preclinical infrastructure that does not exist. **Its real value is
that the platform it builds is what Routes B and C need anyway.** Build it, but do not call it the
cure.

---

## Route B — Shut off the local estrogen engine

### The mechanistic bet

Lipedema is driven by **depot-restricted intracrine estrogen excess**: the affected gluteofemoral
depot synthesises and activates estrogens locally, at concentrations the blood does not reflect,
acting on a genetically primed stroma. The three onset windows (puberty, pregnancy, perimenopause)
are **substrate-supply perturbations**, not coincidences. Block local estrogen synthesis and you
remove the driver.

### What supports it

> ⚠️ **An earlier version of this chapter claimed transcriptional support from my depot-paired
> re-analysis — aromatase 2.2× up, GREB1 up, ESR1 down in the affected depot. That claim is
> withdrawn**, and the withdrawal has since been **confirmed against 10 control women**: aromatase
> is significantly raised in gluteofemoral fat in controls too (+0.68, p=0.004), and **GREB1, the
> estrogen-response readout, has a *larger* gradient in controls (+1.24) than in lipedema (+0.78)**
> ([results](../findings/control-tests-and-retractions.md)). AKR1C1 and AKR1C2 match controls to two decimal
> places.
> Aromatase is higher in gluteofemoral fat in everyone. The hypothesis is **unchanged in standing:
> still plausible, still untested** — and it must be tested on *tissue steroid concentrations
> against matched controls*, not on depot expression. The falsifying experiment below is unaffected,
> and is now the only thing that can settle it.

- **Males develop lipedema only under hyperestrogenic conditions** — hypogonadism, cirrhosis,
  androgen deprivation ([02 §2.2](02-epidemiology.md#22-sex-distribution)). The sex restriction is
  hormonal, not chromosomal.
- **Lipedema cells respond differently to the same estrogen exposure** — ERβ raised in
  hormone-depleted lipedema ASCs; estrogen upregulates PPARγ2 and ERα in lipedema but not control
  adipocytes (Al-Ghadban S et al., *Biomedicines* 2024, PMID 38791004).
- **Depot specificity is explained.** Aromatase expression is depot-specific in human adipose
  tissue, highest in gluteofemoral fat — precisely the affected depot. No other hypothesis explains
  why the abdomen is spared in the same patient as cleanly.

### The programme

1. **Tissue steroid profiling.** LC-MS/MS estradiol, estrone, testosterone, DHT, progesterone and
   20α-OH-progesterone in paired affected vs spared adipose from the same patients, with matched
   serum. **This is the decisive experiment and it has never been done.** Expect a result in months,
   not years, on discarded surgical tissue.
2. **Controls.** Paired femoral/abdominal tissue from ~20 women without lipedema, to establish
   whether the aromatase gradient is *steeper* in lipedema or merely present.
3. **Protein-level confirmation** — aromatase, 17β-HSD1, 17β-HSD2 immunohistochemistry and
   quantitative western, by cell type.
4. **Short-duration mechanistic trial.** Systemic aromatase inhibitor (generic letrozole or
   anastrozole), 12 weeks, with paired tissue-steroid, ²³Na MRI, QST and pain endpoints. This is a
   *diagnostic* trial as much as a therapeutic one: it tests the mechanism directly.
5. **Then the elegant version** — transdermal/topical aromatase inhibition over affected depots,
   which avoids systemic estrogen deprivation in premenopausal women. Pharmaceutically feasible;
   nobody has formulated it for this indication.
6. **17β-HSD1 inhibitors** as the second shot — clinical-stage agents exist from the endometriosis
   field and have never been considered for lipedema.

### What would falsify it

- **Paired tissue LC-MS/MS shows no estradiol gradient between affected and spared depot.** Clean,
  cheap, decisive — the whole route stands on this.
- The aromatase gradient is no steeper in lipedema than in control women (i.e. it is normal
  gluteofemoral biology and nothing more).
- Aromatase inhibition for 12 weeks moves tissue estradiol but not pain, sodium or QST.
- **HSD17B1 is already a partial mismatch** — the model predicts it up; in the affected depot it is
  **down** (−0.52, p=0.003). Recorded honestly; it weakens the specific enzyme cascade without
  touching the aromatase finding.

### Cost and time

| Item | Cost | Duration |
|---|---|---|
| Paired tissue steroid LC-MS/MS (60 patients, 2 depots + serum) | $0.5M | 9 mo |
| Control depot cohort (20 women, tissue + RNA-seq) | $0.4M | 9 mo |
| Protein/IHC confirmation | $0.3M | 6 mo |
| **AI mechanistic trial (n≈60, 12 wk, ²³Na MRI + QST)** | **$3–5M** | **20 mo** |
| Topical AI formulation + PK | $1–2M | 18 mo, parallel |
| **Total to first human signal** | **$4–8M** | **~20 months** |

### Honest assessment

**The fastest credible route, and the one I would start today** — on the strength of the
clinical and in-vitro evidence above, **not** on expression data. The sentence that
stood here claimed the mechanism "now has in-vivo transcriptional support"; that
was the retracted aromatase result, and it is withdrawn ([the control
tests](../findings/control-tests-and-retractions.md#1-does-the-lipedema-depot-effect-survive-a-real-control-cohort-no)).
The drugs are generic, the
decisive falsifying experiment costs under
$500k and uses tissue that is currently incinerated, and the first human readout is under two years
away.

Its ceiling: aromatase inhibition in premenopausal women carries bone-density and vasomotor
toxicity, so systemic therapy is a mechanistic probe, not a long-term treatment. The therapy that
comes out of this route is the **topical** version, and that is a formulation problem rather than a
discovery problem. It would likely **arrest progression and possibly allow partial regression**, but
it will not reverse established stage III fibrosis.

---

## Route C — Find the somatic lesion and treat lipedema as a mosaic overgrowth disorder

### The mechanistic bet

Lipedema is not an inherited disease of the whole body that happens to show up in the legs. It is a
**somatic mosaic proliferative disorder of adipose tissue** — a clone of cells carrying an acquired
driver mutation, arising in a specific anatomical field, expanded under hormonal permission at
puberty. The germline contributes susceptibility; the somatic second hit contributes the lesion.

If true, lipedema belongs with the **PIK3CA-related overgrowth spectrum**, Proteus syndrome and
familial lipomatosis — and that family has a treatment precedent that went from somatic-variant
discovery to an approved drug (alpelisib) in about a decade.

### What supports it

- **"Lochkerne" nuclear atypia in 24% of lipedema adipocyte nuclei vs 3% in controls**, leading the
  authors to conclude lipedema is **a form of lipomatosis** (Steiner M et al.,
  *Front Cell Dev Biol* 2026, PMID 42148303).
- **AKT1 promoter hypomethylation** in late-stage tissue, with >5,000 differentially methylated CpGs
  (Santella B et al., *J Transl Med* 2026, PMID 41580786). **Germline AKT1 mutation causes Proteus
  syndrome, a mosaic overgrowth disorder.** *(Weakened 1 January 2027: the study's controls were breast
  and abdominal fat, and AKT1 expression is not raised in the site-matched cohort. See
  [the details](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought).
  A direct check then found the study's controls, not its lipedema samples, unusual at AKT1, so
  [this no longer supports the route](../findings/methylation-body-site.md#2-akt1-the-controls-stand-out).)*
- **The largest family study found no causative gene** — 31 individuals, 9 families, 469 candidates,
  explicit conclusion of genetic heterogeneity (Morgan S et al., *Lymphat Res Biol* 2024,
  PMID 38407896). That is exactly the result you get when inherited susceptibility needs a somatic
  second hit.
- **Depot specificity.** Thigh diseased, abdomen spared, same genome, same hormones. Germline models
  must invoke depot-specific modifiers to explain this. **Mosaicism explains it directly** — the
  clone is where the clone is.
- **Symmetry is not a counter-argument.** Bilateral symmetrical mosaicism is well documented when
  the mutation arises early in a developmental field, which is also why the condition respects
  anatomical boundaries and spares hands and feet.
- **Adipocytes are not dying as they do in obesity** — absence of crown-like structures, preserved
  perilipin-1 (Michelini S et al., *Obesity* 2025, PMID 40077894). This looks proliferative, not
  degenerative.

### The programme

1. **Paired tissue-versus-blood deep sequencing.** ≥500× coverage, affected thigh SAT vs blood, 50
   patients. Routine technique. **Never attempted in lipedema.**
2. **Depot-paired sequencing within patients** — affected thigh vs spared abdomen — which controls
   for germline background perfectly, and is the single most elegant design available.
3. **Single-cell / single-nucleus variant calling** to establish which cell lineage carries the
   driver (adipocyte progenitor? endothelium? macrophage?).
4. If a recurrent driver emerges (PIK3CA, AKT1, PTEN, MTOR, GNAS, or novel): **pathway-targeted
   inhibition**, using the agent appropriate to the pathway found — alpelisib for PIK3CA, an mTOR
   inhibitor for AKT/mTOR, and so on, all of which already exist.
5. Germline susceptibility mapping in parallel, once a registry exists.

### What would falsify it

- **Paired tissue-blood sequencing at ≥500× finds no recurrent somatic driver in affected tissue.**
  One experiment, one answer.
- Variant allele fractions are uniform across affected and spared depots (i.e. germline, not
  mosaic).
- Any driver found is present at the same frequency in control adipose tissue (i.e. age-related
  clonal background noise, not disease).

### Cost and time

| Item | Cost | Duration |
|---|---|---|
| Paired tissue-blood deep sequencing, n=50 | $0.8M | 12 mo |
| Depot-paired within-patient sequencing, n=30 | $0.5M | 12 mo |
| Single-cell variant calling | $1.0M | 15 mo |
| Validation cohort + functional assays | $1.5M | 18 mo |
| **Total, discovery phase** | **$3–6M** | **~24 mo** |
| Targeted therapy trial, if a driver is found | $10–20M | +24–36 mo |

### Honest assessment

**The cheapest discovery phase on this page and the only route with a real shot at a cure rather than
suppression.** If a recurrent somatic driver exists, lipedema stops being a mysterious
"fat distribution disorder" and becomes a targetable clonal disease with an off-the-shelf drug
class and a template to follow.

Its risk is binary and honest: **it may simply not be true.** Lipedema may be polygenic plus
hormonal with no somatic component, in which case this route returns a clean negative in two years
for a few million dollars — which is still worth knowing, because it would redirect everything else.

**The asymmetry is what makes it compelling.** $800k and twelve months buys an answer to a question
nobody has asked, on tissue that is already being thrown away, and a positive result reshapes the
entire field.

---

## How the three fit together

```
            ┌──────────────── ROUTE C: somatic lesion ────────────────┐
            │  WHY it starts — paired tissue/blood deep sequencing     │
            │  → a targetable clonal driver → prevention, true cure    │
            └───────────────────────┬─────────────────────────────────┘
                                    │ (if positive, redefines B and A)
            ┌───────────────────────▼─────────────────────────────────┐
            │  ROUTE B: local estrogen engine                          │
            │  WHAT permits it — tissue steroid LC-MS/MS, aromatase    │
            │  → topical AI / 17β-HSD1 inhibition → arrest, regression │
            └───────────────────────┬─────────────────────────────────┘
                                    │
            ┌───────────────────────▼─────────────────────────────────┐
            │  ROUTE A: stromal loop                                   │
            │  WHAT maintains it — barrier assay, secretome, PI3Kγ,    │
            │  sodium → disease arrest, and the screening platform     │
            │  that B and C both need                                  │
            └──────────────────────────────────────────────────────────┘
```

**Three shared dependencies, and all three routes are blocked without them:**

1. **Paired affected/spared tissue plus blood, stage-stratified, with matched controls and a
   painless-lipohypertrophy comparator.** Every route's decisive experiment runs on this one
   collection. See [07 §7.6](07-models-and-experimental-systems.md#76-the-experiment-i-would-run-first).
2. **A testing system that is not an animal** — see
   [14 — Modelling and testing stack](14-modelling-and-testing-stack.md).
3. **An institutional home**: ethics approval, a tissue agreement with a high-volume surgical
   centre, and controlled-data access. See
   [15 — What I need from you](15-what-i-need-from-you.md).

## The no-regret moves, whichever route wins

These are worth doing even if all three bets are wrong:

- **Dietary sodium-restriction RCT.** Costs almost nothing; the only randomised test of the
  best-replicated abnormality in the disease.
- **Replicate the pyruvate biomarker** (AUC 0.9992, never replicated) with controlled pre-analytics.
- **QST at scale** — cheap, objective, separates lipedema from fibromyalgia by anatomical pattern.
- **Always run a control comparison before believing a depot signature.** Not a study — a habit.
  Public paired-depot data from women without lipedema already exists free in GEO (GSE143448,
  GSE193812 and five others), which is how our own signature was refuted. `control_comparison_v2.py`
  in [the depot analysis](../findings/depot-paired-expression.md) is now a mandatory gate.
  *(An earlier version of this bullet proposed spending "under $400k" recruiting twenty control
  women. That was wrong — the data was already public and free.)*
- **Push for earlier diagnosis on the strength of LIPLEG's stage data.** Operating earlier does not
  make surgery work better, but it leaves patients at 1.8/10 residual pain instead of 3.1 and
  avoids roughly one liposuction procedure and 4.8 L of aspirate per patient
  ([analysis/lipleg-stage](../findings/lipleg-by-stage.md)). Against a 19.9-year diagnostic
  delay, that is a large avoidable harm and it needs no new biology.
- **Design future trials on residual pain, not pain reduction.** Reduction is a near-constant 3.7
  points regardless of stage, so it is blind to precisely the effect we want to detect.
