# Can the fibrotic matrix be targeted?

**The question.** Lipedema fat sits inside a stiff, tender, interstitially fibrotic
subcutaneous compartment that resists diet, exercise and, in the affected depot,
most things that work elsewhere in the body. If that structure is distinctive,
it might carry an address — a molecule on its surface, or in its matrix, that a
drug could be aimed at or made to stick to. This page tests that idea against our
own data and against the published literature, and ranks what is actually
available.

**Verdict in one line: no usable address exists today, and the main reason is not
that nobody has looked — it is that the leg-versus-rest-of-body difference is a
~2-fold gradient written in transcription factors, not a binary surface marker.**
Regional *delivery* is nonetheless solvable, because the compartment is one that a
needle can reach. The targeting problem and the delivery problem have very
different difficulty.

| Claim | Verdict |
|---|---|
| A leg-fat-restricted cell-surface protein exists | **No.** Nothing in either cohort exceeds ~3-fold, and the only genes significant in both are HOX and zinc-finger transcription factors |
| The affected depot runs a transcriptional fibrosis programme vs the spared depot | **No.** No collagen, lysyl oxidase or hyaluronan synthase is up at FDR < 0.05, and a set-level test over all 1,021 matrisome genes finds no core-matrix shift that survives either the control cohort or composition correction |
| FAP — the standard stromal address — is depot-enriched | **No.** log2FC −0.12, FDR 0.63, and barely expressed (mean log2CPM 3.5) |
| Anything on the surface is reproducibly leg-enriched | **No.** CD248/endosialin was the one candidate and it **does not survive composition correction** (p 0.0002 → 0.065) |
| Any survivor is actually restricted to the leg, body-wide | **No.** **Not one of the 18** ranks first in leg fat across GTEx's 54 tissues; every one is more abundant elsewhere |
| Leg muscle has markers distinguishing it from other muscle | **Only HOX genes**, and between-person variation exceeds between-muscle variation |
| Matrix-targeted delivery is a real clinical technology | **Partly.** Hyaluronidase and FAP radioligands are in clinics; collagen-binding peptides are preclinical |

New code: [`methods/depot-surfaceome/`](../methods/depot-surfaceome/). New tables:
[`data-processed/depot-surfaceome/`](../data-processed/depot-surfaceome/).

---

## 1. Why we asked our own data a *different* question

[The depot-paired analysis](depot-paired-expression.md) was retracted because its
signal turned out to be normal gluteofemoral biology: the same contrast in women
without lipedema correlates at **r = 0.915**. For a disease mechanism that was
fatal. **For a delivery address it is the opposite of fatal.** A marker that is
leg-enriched in everyone, before disease and independent of stage, is exactly the
kind of thing an address has to be. So this analysis inverts the previous
filter: instead of looking for the residual where the two cohorts *disagree*, it
looks for the genes where they *agree*.

`depot_surface_targets.py` requires a gene to be FDR < 0.05 in the lipedema cohort
(GSE274137, 9 women, whole tissue), nominally p < 0.05 in the control cohort
(GSE143448, 10 women without lipedema, isolated adipocytes), concordant in
direction, and expressed at mean log2CPM > 3.

**109 genes pass: 29 leg-enriched, 80 abdomen-enriched.**

### 1a. The top of the leg-enriched list

| Gene | Lipedema log2FC | Control log2FC | mean log2CPM | What it is |
|---|---|---|---|---|
| KLHDC7A | +1.60 | +1.55 | 3.1 | Intracellular kelch-domain protein. No known function here |
| CSMD1 | +1.54 | +1.39 | 5.4 | Complement regulator, membrane-associated |
| **MYEOV** | +1.44 | +1.40 | 5.1 | Secreted; no established receptor |
| **SCUBE1** | +1.94 | +1.25 | 4.8 | Secreted/surface, platelet and endothelial |
| **PLA2G2A** | +1.75 | +1.18 | 5.8 | Secreted phospholipase A2 |
| **CACNA2D1** | +1.10 | +0.88 | **8.2** | α2δ-1 — **the gabapentin/pregabalin binding site** |
| PTGFR | +0.95 | +0.96 | 4.6 | Prostaglandin F receptor (GPCR) |
| ~~CD248~~ | +0.70 | +0.58 | **8.6** | Endosialin/TEM1 — **falls to p = 0.065 once composition is corrected (§1d). Retired.** |
| MSR1, CLEC7A, CYBB, HAVCR2, FPR3, LILRB3/5, P2RY13, PIK3R5 | +0.4 to +0.9 | +0.4 to +1.0 | 3–7 | **All myeloid.** See the caveat below |

**The largest reproducible leg enrichment anywhere in the transcriptome is 2.9-fold
(KLHDC7A), and it is in a protein nobody can target.** For comparison, the
antigens that antibody–drug conjugates exploit are usually 10- to 100-fold
enriched, or absent from normal tissue altogether. A 1.6-fold gradient in a
protein that is also present in the abdomen, the arm and the viscera does not
give a therapeutic window.

**One entry in that table is not a delivery target and is more interesting than
the ones that are.** **CACNA2D1** encodes α2δ-1, the binding site through which
gabapentin and pregabalin act. It is leg-enriched ~2-fold in both cohorts
(+1.10 lipedema, +0.88 control), abundantly expressed (mean log2CPM 8.2), and
stable across weight loss. α2δ-1 is not only a neuronal protein: α2δ-1-mediated
sensory plasticity has been shown to disrupt **adipose tissue homeostasis** after
spinal cord injury (Roy D et al., *Cell Rep Med* 2024,
doi:10.1016/j.xcrm.2024.101525, PMID 38663398). **We can find no mention of
CACNA2D1, α2δ-1 or gabapentinoids anywhere in the lipedema literature, and none
in this repository before this page.** Given that the cardinal symptom is regional
pain in exactly the depot where this gene is enriched, it is the observation on
this page most worth someone else's attention — **as a mechanistic lead, and as a
question about what to measure next.** It survives composition correction and
strengthens under it (§1d), which is the opposite of what the artefactual
candidates do.

> ### ⚠️ This is not a reason for anyone to take a gabapentinoid
>
> **It is a difference in messenger RNA, in nine women, in one dataset, measured
> in fat rather than in nerve.** The distance from here to "a drug that helps" is
> enormous and every step of it is unwalked:
>
> - **No protein has been measured.** Transcript abundance does not establish that
>   α2δ-1 protein is present, located where it would matter, or functional.
> - **No link to symptoms has been tested.** Nobody has correlated CACNA2D1 with
>   pain in a single patient. That correlation could be zero.
> - **Enrichment in fat is not a drug target.** α2δ-1 is broadly expressed in the
>   nervous system; gabapentinoids act centrally, and nothing here says a
>   peripheral depot gradient changes how they behave.
> - **Gabapentinoids are not benign.** They carry sedation, dependence,
>   withdrawal and respiratory-depression risks, and they have failed in several
>   pain indications where the mechanistic story looked at least this good.
>
> **Nothing in this repository is medical advice, and this paragraph least of
> all.** What it justifies is measuring α2δ-1 protein in lipedema tissue and
> testing CACNA2D1 against the pain correlations in Crescenzi's sodium-MRI
> cohorts. It does not justify a prescription, a self-experiment, or a claim that
> lipedema pain is neuropathic.

**Composition caveat, quantified: 10 of the 29 leg-enriched genes are myeloid
markers.** Cases are whole tissue and controls are isolated adipocytes, so any
gene a macrophage makes can look depot-differential for reasons of sample
preparation. This is the same confound that
[retired the earlier candidate list](control-tests-and-retractions.md). §1d
corrects for it properly and reports what survives.

### 1d. Corrected against a single-cell reference — and it changes two things

The caveat above was then tested rather than left standing.
`build_reference.py` streams the **human adipose single-cell atlas**
(GSE176171; Emont MP et al., *Nature* 2022, doi:10.1038/s41586-022-04518-2,
PMID 35296864) — 257 million non-zero entries, from which the **57,599
subcutaneous cells** present in the published barcode matrix are summed into a
14-cell-type pseudobulk profile.
`deconvolve_and_adjust.py` estimates each GSE274137 sample's composition against
it by non-negative least squares, then re-fits the paired depot model with the
adipocyte and total-myeloid fraction shifts as covariates.

**The composition shift the earlier work suspected is real and large.** Femoral
samples contain, relative to each woman's own abdominal sample:

| Compartment | Femoral − abdominal, percentage points |
|---|---|
| Adipocyte | **−3.8** (SD 4.4) |
| Myeloid, total | **+8.1** (SD 6.3) |
| Endothelial | −4.6 (SD 6.9) |

**The correction behaves as a valid correction should.** Of the 29 leg-enriched
genes, the 10 flagged as myeloid attenuate by a **median 49%** and 7 of them lose
significance. The 19 non-myeloid genes **do not attenuate at all** (median −15%,
i.e. they hold or strengthen). A correction that selectively removes the genes it
was designed to remove, and leaves the rest, is working.

**18 of 29 survive at p < 0.05.** The two individual results that matter:

| Gene | Raw log2FC | Composition-adjusted | Verdict |
|---|---|---|---|
| **CD248** | +0.72 (p = 0.00021) | **+0.48 (p = 0.065)** | **Attenuates 34% and loses significance.** The one surface candidate was substantially the stromal and myeloid shift |
| **CACNA2D1** | +1.12 (p = 7.3×10⁻⁵) | **+1.53 (p = 0.00094)** | **Strengthens.** Not composition |
| HOXC10 | +0.90 | +0.58 (p = 0.019) | Attenuates 35%, survives |
| HOXA5 | −2.13 | −2.20 (p = 2.1×10⁻⁵) | Unchanged. Positional identity is not composition |

**So the deconvolution makes this page's conclusion stronger, not weaker: it
removes the only cell-surface candidate that was left.** CD248 should be read as
a marker of the leg depot's stromal and myeloid content rather than a property of
leg tissue, and nothing should be built on it.

**Two caveats on the adjustment itself.** With 9 patients and 2 covariates there
are **6 residual degrees of freedom**, so an adjusted estimate that is *larger*
than the raw one should not be read as a true increase — collinearity between the
covariates and the depot contrast inflates both the coefficient and its error.
The direction of the attenuation is the interpretable part; the magnitude of a
negative attenuation is not. Second, a linear NNLS does not reliably split
macrophages from monocytes and dendritic cells — it places an implausible ~19% of
the tissue in dendritic cells — which is why the myeloid compartment is used as a
total and why these fractions should not be quoted as cell counts.

### 1b. The only genes significant in *both* cohorts at FDR < 0.05

Tightening the control arm to FDR leaves **eight genes in the entire
transcriptome**:

**HOXC12** (leg); **HOXA5, HOXA3, HOXA6, HOXA7, HOXB8, ZNF676, ZNF728** (abdomen).

Every one is a nuclear transcription factor. **The address for leg fat is written
in HOX genes, and HOX genes are inside the nucleus.** That single result is the
central finding of this page: positional identity in adipose tissue is real,
robust and reproducible, and it is encoded in exactly the class of molecule that
cannot be used as a delivery address.

### 1c. The negatives, which matter as much

From [`ecm_target_panel.csv`](../data-processed/depot-surfaceome/ecm_target_panel.csv):

- **FAP is flat and low.** log2FC −0.12 (FDR 0.63) in lipedema, −0.15 in controls,
  mean log2CPM 3.5. FAP is the one stromal antigen with a mature targeting
  toolbox, and in this tissue it is neither enriched nor abundant. **Any
  FAP-directed strategy for lipedema is currently unsupported by the only
  relevant expression data that exists.**
- **No fibrillar collagen is up in the affected depot.** COL1A1 +0.21 (FDR 0.53),
  COL1A2 +0.14, COL3A1 +0.20, COL6A1–3 +0.15 to +0.20, all non-significant.
  COL5A1 is up but only +0.28. **COL8A1 is *down* 2.7-fold** and that reproduces
  strongly in controls (−1.55, p = 0.00087).
- **No crosslinking programme.** LOX −0.03, LOXL2 −0.10, PLOD2 +0.06, P4HA1 +0.04,
  TGM2 −0.18. Nothing significant. If the leg compartment is stiffer, this
  dataset does not show it being actively stiffened at the time of biopsy.
- **No hyaluronan synthesis programme.** HAS2 +0.51 (FDR 0.13), HAS3 −0.39,
  HYAL1/2/3 all non-significant, CD44 +0.23. HS3ST2 is +1.09 but already
  identified as a composition artefact (r = +0.58 with myeloid content).
- **No sodium-handling programme.** SCNN1A +0.12, SCNN1B −0.08, SLC9A1 +0.01,
  NFAT5 −0.09, SGK1 +0.42, ATP1A1 +0.14. The tissue sodium phenotype is real on
  imaging (§2) but it is **not visible as transcription** in this contrast.
- **VEGFC is lower in the leg** (−0.66, FDR 0.020), reproducing in controls
  (−0.72, p = 0.0053) — consistent with Cifarelli and against the raised serum
  VEGF-C reported by Felmerer.

Every effect in §1a survives the ~9% diet-induced weight loss arm of GSE274137
with near-identical magnitude (CD248 +0.70 → +0.70; CACNA2D1 +1.10 → +1.12;
HOXC10 +0.88 → +0.76), which is reassuring for stability but is not independent
replication — they are the same nine women.

---

### 1e. The matrix programme as a whole — tested, and absent

§1c is a gene-by-gene result, and a gene-by-gene result is weak evidence of
absence: a coordinated 10% shift across 300 matrix genes would be invisible to a
thousand separate t-tests and would still be real biology. `matrisome_set_test.py`
runs the test that has the power to see it, using the **NABA matrisome sets**
(Naba A, Clauser KR, Hoersch S et al., *Mol Cell Proteomics* 2012,
doi:10.1074/mcp.M111.014647, PMID 22159717) — 1,021 genes in ten divisions. The
downloaded gene sets are verified against Naba's own definitional relations on
load (core = collagens + proteoglycans + glycoproteins; matrisome = core +
associated, exactly), so a truncated or substituted file cannot pass silently.

The **competitive** test is the one to read: is the set shifted *relative to the
rest of the transcriptome*? A tissue-wide shift is not a matrix programme.

| Set | Lipedema, difference vs background (p) | Control women (p) | Composition-adjusted (p) |
|---|---|---|---|
| **Matrisome, all 1,021** | +0.045 (**0.0053**) | +0.089 (**2×10⁻¹⁵**) | −0.035 (0.0080) |
| Core matrisome | +0.006 (0.95) | +0.038 (0.017) | −0.058 (0.023) |
| Collagens | +0.020 (0.034) | −0.032 (0.21) | +0.007 (0.15) |
| ECM glycoproteins | −0.003 (0.31) | +0.057 (0.092) | −0.059 (0.0062) |
| **Matrisome-associated** | +0.063 (**0.00063**) | +0.112 (**2×10⁻¹⁵**) | −0.022 (**0.10**) |
| ECM regulators | +0.066 (0.0079) | +0.082 (1×10⁻⁵) | −0.016 (**0.90**) |
| Secreted factors | +0.085 (0.011) | +0.154 (2×10⁻⁹) | −0.032 (0.092) |

**Three things kill it, and they are independent of each other.**

1. **The shift is not in the core matrisome.** The structural matrix — collagens,
   glycoproteins, proteoglycans, basement membrane — is flat (p = 0.95). Only
   *matrisome-associated* genes move: ECM regulators and secreted factors, which
   are what immune and stromal cells secrete.
2. **It is larger in women without lipedema.** The same sets shift in the same
   direction in the control cohort, three orders of magnitude more significantly.
   **This is the repository's own documented failure mode, recurring at
   set level.**
3. **It disappears under composition correction.** Adjusting for the adipocyte
   and myeloid fraction shifts takes matrisome-associated from p = 0.00063 to
   **p = 0.10**, and ECM regulators to **p = 0.90**. The apparent matrix
   programme was the myeloid cells enriched in the leg depot, secreting what
   myeloid cells secrete.

**And the effect sizes were never meaningful anyway.** +0.045 log2FC is a **3%**
difference. Even taken at face value, nothing in this table describes a tissue
building a cage.

**Conclusion: there is no coordinated matrix programme in the affected depot
relative to the spared one.** The set-level test was run because it was the
analysis that could have overturned §1c. It does not.

### 1f. Cross-tissue specificity — every survivor fails

A depot contrast only says "higher in leg fat than in abdominal fat". A systemic
drug meets every tissue, so an address must clear a far higher bar: higher in leg
fat than in *everything*. `gtex_specificity.py` asks GTEx exactly that.

**One fact makes this possible, and it is easy to get wrong: GTEx's "Adipose —
Subcutaneous" is leg fat.** The portal's own sampling note is *"Subcutaneous
tissue beneath the leg's skin sample"*, with the companion skin sample taken 2 cm
below the patella; "Muscle — Skeletal" is *"the gastrocnemius muscle, 2 cm below
the patella"*. The script asserts both notes at run time and stops if GTEx ever
changes them. So GTEx **can** answer "is this gene restricted to leg fat within
the body" — and **cannot** answer "is it higher in leg than abdominal fat", since
it holds no abdominal subcutaneous depot, nor compare leg with arm muscle, since
it samples only gastrocnemius.

Of the **18 genes that survived composition correction, not one ranks first in
leg fat across the 54 GTEx tissues.** Every single one is more abundant somewhere
else in the body. The best of them, FPR3, reaches 65% of its highest other
tissue.

| Gene | Leg-fat TPM | Rank of 54 | vs next-highest tissue | Tissues ≥50% of leg fat | Highest tissue |
|---|---|---|---|---|---|
| **ADIPOQ** *(calibrator)* | 565 | **1** | 1.12 | **1** | visceral adipose |
| **ALB** *(calibrator)* | 0.8 | 47 | 0.00 | 49 | liver (25,201 TPM) |
| FPR3 | 10.1 | 2 | 0.65 | 7 | lung |
| PLA2G2A | 423 | 5 | 0.47 | 6 | coronary artery |
| **CACNA2D1** | 12.2 | **12** | **0.33** | **34** | **skeletal muscle (37)** |
| HOXC10 | 23.6 | 6 | 0.26 | 7 | cultured fibroblasts |
| SCUBE1 | 0.9 | 27 | 0.02 | 29 | tibial nerve |
| CD248 *(retired in §1d)* | 365 | 2 | 0.63 | 3 | cultured fibroblasts |
| FAP *(reference)* | 7.7 | 9 | 0.07 | 17 | cultured fibroblasts |

**ADIPOQ is what restriction actually looks like**: rank 1, and 4,664× the median
tissue, with exactly one other tissue above half. ALB is 25,201 TPM in liver
against 0.8 in fat. Nothing on the candidate list is within orders of magnitude
of either.

**CACNA2D1 is the most important row.** It ranks **12th of 54**, sits at a third
of skeletal muscle, and **34 of the 54 tissues express it at more than half the
leg-fat level**. The caution written into §1a was the right one: it is broadly
expressed, and it is categorically not an address. What it is — a possible
mechanistic lead about regional pain — is unaffected by this; what it is not is
now measured rather than assumed.

**This also independently confirms the composition correction.** The 11 genes that
*fell* in §1d are, in GTEx, highest in **whole blood, spleen and lung** —
LILRB3 in whole blood at 272 TPM against 6.8 in fat, CYBB and CLEC7A and PIK3R5
likewise. A deconvolution against a single-cell reference flagged them as myeloid;
a completely independent bulk atlas agrees. Two methods with nothing in common
reached the same answer.

---

## 2. Is the lipedema matrix the same as connective tissue elsewhere?

### What the measurements actually show

| Observation | Source | What it says |
|---|---|---|
| Interstitial fibrosis increases with stage; present already in stage I | Kruppa P et al., *Front Immunol* 2023, doi:10.3389/fimmu.2023.1223264, PMID 37575263 | **The clearest positive.** Also: collagen accumulates in the **thigh but not the abdomen** — the regional asymmetry is real at tissue level |
| Sirius Red collagen, adipose: control 7.67 ± 1.42%, **lipedema 9.12 ± 1.68%**, secondary lymphedema 11.35 ± 4.99%, lipohypertrophy 7.52 ± 2.50% | von Atzigen J et al., *Int J Mol Sci* 2023, doi:10.3390/ijms24087591, PMID 37108757 | Lipedema's fibrosis is a **non-significant upward trend**. Lymphedema's is significant. CD68⁺ and CD163⁺ macrophages are raised in lipedema **only** |
| Tissue sodium elevated in skin and SAT by ²³Na MRI | Crescenzi R et al., *Obesity* 2018, doi:10.1002/oby.22090, PMID 29280322 | A genuinely distinctive tissue property |
| Elevation present in the **calf, absent in the forearm**; correlates with pain ρ = 0.55 and stage ρ = 0.82 | Crescenzi R et al., *Obesity* 2020, doi:10.1002/oby.22778, PMID 32270924 | **The regional specificity is in the physics of the interstitium, not in a gene.** This is the strongest quantitative regional signal in the disease |
| Laminin and type VI collagen reported increased; fibrosis index raised from stage I | Gohlke S, Garcia-Carrizo F, Upmeyer R, Schulz TJ, *Front Cell Dev Biol* 2026, doi:10.3389/fcell.2026.1893552, PMID 42889398 | Narrative review, no new data. Stresses small cohorts and culture artefacts |
| ECM proteomics of lipedema vs non-diseased adipose, by mass spectrometry | Huang NF (Stanford) & Bunnell BA (UNTHSC), Lipedema Foundation [LF5522](https://lipedema.org/lf5522) | **Funded and in progress. No results published.** This is the single study most likely to change this page |

### The honest summary

**On present evidence the lipedema matrix is not a distinctive *kind* of
connective tissue. It is ordinary subcutaneous adipose matrix in an unusual
state: mildly fibrotic, sodium- and GAG-loaded, and regionally restricted.** It
is clearly *less* fibrotic than secondary lymphedema (which has a nearly
identical anatomical distribution), and far less fibrotic than liver cirrhosis,
IPF lung or keloid, where the whole architecture is replaced. What distinguishes
it from fibrosis in liver, lung and skin is mostly **what it is not**: no
myofibroblast expansion that anyone has demonstrated, no ACTA2 induction in our
data (+0.23, FDR 0.28), no FAP induction, no collagen induction, and — unlike
keloid or scleroderma — no dermal sclerosis.

**The one property that is genuinely distinctive is the sodium–glycosaminoglycan
load**, and it is distinctive because it is *regional and symmetrical*, which no
other fibrotic disease is. But it is a biophysical property of the interstitium.
There is no protein to bind.

This is a mechanistically disappointing answer and a therapeutically important
one. **A drug does not need the matrix to be exotic in order to work on it.** It
needs the matrix to be reachable.

---

## 3. Delivery and binding: what is real, what is speculative

Ranked by how close each is to being usable in a lipedema patient.

### Tier 1 — approved or in human clinics now

1. **Direct intra-compartment injection.** The affected tissue is subcutaneous,
   superficial, symmetrical and already routinely accessed by a cannula for
   tumescent liposuction. **This is the whole reason the targeting problem is
   less important here than in liver or lung fibrosis.** Any agent with a short
   local half-life and poor systemic absorption can be put where it is needed by
   a needle, under the same anaesthesia the field already uses. No new technology
   is required. The limitation is volume: whole-limb coverage, not a focal lesion.
2. **Recombinant human hyaluronidase (rHuPH20, Hylenex).** Approved as a
   subcutaneous dispersion agent, used in co-formulated biologics, with a large
   safety record. It degrades the hyaluronan that the interstitial sodium is
   bound to. **It is available today and it is the only matrix-modifying enzyme a
   clinician could obtain.** But the systemic version of this idea failed
   decisively: **PEGPH20 in HALO-301 worsened outcomes in pancreatic cancer**
   (Van Cutsem E et al., *J Clin Oncol* 2020, doi:10.1200/JCO.20.00590,
   PMID 32706635). Stromal depletion is not inherently beneficial, and in a
   tissue with capillary fragility it could plausibly make leak worse. **Treat
   this as a hypothesis with a mechanism and a cautionary precedent, not as a
   treatment.**
3. **FAP-targeted radioligands and FAP-CAR constructs.** Genuinely clinical in
   oncology (Siegmund SC et al., *Semin Nucl Med* 2026,
   doi:10.1053/j.semnuclmed.2025.11.022, PMID 41455672). **Not applicable here:
   our own data shows FAP is neither enriched nor abundant in this tissue
   (§1c).** Listed so that it is clear the obvious idea was checked and fails on
   the expression data, not on the technology.

### Tier 2 — preclinical, plausible, years away

4. **Collagen-hybridizing peptides (CHP).** Short peptides that intercalate into
   *denatured* collagen triple helices — so they bind remodelling matrix and
   ignore intact matrix, which is the selectivity that a generic collagen binder
   lacks. Recently used to deliver a therapeutic antibody in rheumatoid arthritis
   models (Mo X et al., *Nat Commun* 2026, doi:10.1038/s41467-026-72038-y,
   PMID 42010292). **The most conceptually attractive option on this list**, and
   entirely preclinical. It also depends on there being denatured collagen to
   bind, which in lipedema has never been measured.
5. ~~**CD248/endosialin.**~~ **Retired by §1d.** It was the only surface protein
   with both reproducible leg enrichment and high expression, it is a real
   pericyte and activated-fibroblast antigen with a fibrosis literature
   (Chang-Panesso M & Kalluri R, *Nephron* 2015, doi:10.1159/000440890,
   PMID 26673786; Cipriani P et al., *Rheumatology* 2023,
   doi:10.1093/rheumatology/keac377, PMID 35916713), and antibodies against it
   have been through oncology trials. **But its leg enrichment was substantially
   the depot's stromal and myeloid content**: correcting against a single-cell
   reference attenuates it by 34% and takes it to p = 0.065. 1.6-fold was already
   not selectivity; 1.4-fold at p = 0.065 is nothing. **Nothing should be built on
   it.**

### Tier 3 — cautionary precedent

6. **Adipose-vasculature homing peptides.** The clearest proof that a fat depot
   *can* be addressed: the prohibitin-targeting peptide CKGGRAKDC ablated white
   fat in mice (Kolonin MG et al., *Nat Med* 2004, doi:10.1038/nm1048,
   PMID 15133506) and caused weight loss in obese monkeys (Barnhart KF et al.,
   *Sci Transl Med* 2011, doi:10.1126/scitranslmed.3002621, PMID 22072637).
   Adipotide reached phase 1 and **renal toxicity stopped it.** The address
   worked; the payload was cytotoxic and the kidney shared the address. This is
   the precedent that should temper enthusiasm for any pro-apoptotic
   fat-targeting agent: **the failure was not in finding the tissue.**

### Not supported

- **Antibody–drug conjugates against the matrix.** ADCs need internalisation by a
  cell carrying a high-copy, tumour-restricted antigen. Matrix is not a cell and
  does not internalise, and no antigen here is remotely restricted enough.
- **Intralymphatic delivery.** Lipedema lymphatics are **dilated with raised
  propulsion and no dermal backflow** (Rasmussen JC et al., *Obesity* 2022,
  PMID 35707862) — they are working, so an intralymphatic depot would be cleared,
  not retained. The anatomy argues against it.

---

## 4. Does leg muscle have markers over other muscle?

**Yes, but they are the same HOX genes, and they are inside the nucleus.**

The best available data is a transcriptome atlas of **six leg muscles from 20
healthy men, 128 samples** (Abbassi-Daloii T et al., *eLife* 2023,
doi:10.7554/eLife.80500, PMID 36744868). Its findings, as they bear on this
question:

- Muscles separate by anatomical group, and **HOX expression alone separates the
  hamstring-associated group (gracilis, semitendinosus) from quadriceps and
  gastrocnemius**. **HOXA10 and HOXC10** are the discriminating genes — lower in
  vastus lateralis, vastus medialis, rectus femoris and gastrocnemius than in
  gracilis and semitendinosus.
- **Inter-individual variation exceeded inter-muscle variation**, and differences
  between regions of the *same* muscle can exceed differences between muscles.
- The only surface marker that differs is **CD31/PECAM1**, higher in
  gastrocnemius, and that reflects capillary density, not muscle identity.

Positional identity in muscle is not merely transcriptional bookkeeping — **Hoxa10
is functionally required for satellite-cell function and its loss causes genomic
instability** (Yoshioka K et al., *Sci Adv* 2021, doi:10.1126/sciadv.abd7924,
PMID 34108202). So the code is doing real work. It is still not an address.

**The convergence is the interesting part.** Leg *fat* and leg *muscle* are both
distinguished from their non-leg counterparts by HOXA/HOXC genes — HOXC10 is
leg-enriched in our own adipose data (+0.88 lipedema, +0.68 control). Positional
identity is one shared, undruggable code across both tissues. A strategy that
needed to distinguish "the leg" from "the rest of the body" at the molecular level
would have to read a transcription factor, and there is no delivery technology
that reads transcription factors from outside a cell.

---

## 5. What is cheap and computational, and could be done now

Ranked by yield per unit effort. Nothing here needs a lab or a grant.

| # | Analysis | Data | Cost | What it would settle |
|---|---|---|---|---|
| 1 | ~~Deconvolve GSE274137 properly~~ — **done, see §1d.** Streamed the Emont atlas, NNLS deconvolution, composition-adjusted paired model | GEO, free | hours | **Settled.** 18 of 29 survive; the myeloid block attenuates by a median 49% and CD248 is retired, while CACNA2D1 and the HOX code hold |
| 2 | ~~Matrisome enrichment~~ — **done, see §1e.** Competitive and self-contained tests over the ten NABA divisions, on all three contrasts | already in-repo | hours | **Settled, negative.** The core matrisome is flat (p = 0.95); the only shift is in matrisome-*associated* genes, it is larger in control women, and it dies under composition correction (p = 0.90 for ECM regulators) |
| 3 | ~~Cross-tissue specificity audit~~ — **done, see §1f.** All 18 survivors against GTEx v8, with ALB and ADIPOQ as calibrators | GTEx API | hours | **Settled, negative.** None ranks first in leg fat body-wide. CACNA2D1 is 12th of 54 with 34 tissues above half. It also independently confirms the composition correction: the genes that fell are highest in blood and spleen |
| 4 | **Re-analyse PXD058489** (the only public lipedema proteomics deposit) for matrisome proteins | PRIDE, free | days | The *only* way to get at matrix protein abundance before the Huang/Bunnell study reports. Transcription is a poor proxy for a long-lived structural protein, which is a real weakness of everything in §1 |
| 5 | **Test the sodium–GAG axis in the existing tables as a set**: TonEBP/NFAT5 targets, SGK1 targets, GAG-sulfation enzymes | already in-repo | hours | §1c says nothing is up individually. The pathway-level question is still open and is the one with imaging support behind it |
| 6 | ~~GTEx HOX positional audit~~ — **withdrawn.** §1f establishes that GTEx holds no abdominal subcutaneous depot and only gastrocnemius for muscle, so it cannot do either positional contrast | — | — | **Not answerable with GTEx.** It would need a dataset that samples two depots or two muscles from the same people |

**Explicitly not worth doing:** docking, virtual screening or binder design against
any of these candidates. There is no target with enough selectivity to be worth a
binder, and a designed binder for a 1.6-fold gradient is a solution to the wrong
problem.

---

## 6. What would overturn this page

- **The Huang/Bunnell ECM proteomics** finding a lipedema-specific matrix protein
  at high abundance. This is a real possibility and it is why §2 is hedged.
  Proteomics can see what transcription cannot: accumulated, long-lived,
  post-translationally modified structural protein.
- **Any single-cell or spatial dataset from lipedema tissue with a control arm.**
  Everything above rests on nine women of bulk RNA-seq against ten women of a
  different cell preparation. A fibroblast subpopulation with a restricted
  surface marker could be sitting inside that bulk signal, diluted below
  detection. The published single-cell work (Pagani, Priglinger) has no matched
  control arm and reports no such marker, but it was not powered to.
- **A demonstration that denatured collagen is abundant in lipedema tissue**,
  which would make CHP delivery (Tier 2, item 4) immediately testable.

**What would not overturn it:** a larger bulk RNA-seq cohort. The constraint is
not sample size; a 1.6-fold gradient measured more precisely is still a 1.6-fold
gradient.

---

## 7. Bottom line

**A targeting strategy in the sense of a systemic drug that finds the leg
compartment by recognising a molecule unique to it is not a live option, and is
not years away so much as pointed in the wrong direction.** The leg has no unique
molecule on its surface. It has a HOX code in its nuclei and an unusual
interstitium.

**What *is* a live option is local delivery into a compartment a needle already
reaches**, with an agent whose selectivity comes from where it is put rather than
what it binds. That reframing is the practical output of this analysis: the field
does not need an address, it needs a payload worth injecting — and
[the drug repurposing work](drug-repurposing.md) and the
[spheroid assay](../knowledge-base/17-what-the-experiment-costs.md) are both
pointed at that question already.

### Three analyses were run to overturn this page. All three reinforced it.

Each was chosen because it was the one most likely to produce the opposite
answer, and each was run before anything was claimed on the strength of the
earlier ones.

| Analysis | Could have shown | Showed |
|---|---|---|
| **Composition correction** (§1d) | That the leg-enriched list was real biology once macrophage content was removed | **CD248, the last surface candidate, falls to p = 0.065 and is retired** |
| **Matrisome set test** (§1e) | A coordinated matrix programme too diffuse for gene-by-gene tests | **The core matrisome is flat; the only shift is myeloid secretion, larger in control women, gone after correction** |
| **GTEx specificity audit** (§1f) | That some survivor is genuinely leg-restricted body-wide | **Not one of 18 ranks first in leg fat. Every one is more abundant elsewhere** |

Two of them also agree with each other by accident, which is the most reassuring
thing on this page: the genes the single-cell deconvolution flagged as myeloid are
the genes GTEx puts highest in whole blood and spleen. Two methods with nothing in
common, one negative result.

**What survives is one mechanistic lead and no targets.** CACNA2D1 — the
gabapentinoid binding site — is leg-enriched in both cohorts, strengthens under
composition correction, and is absent from the lipedema literature. §1f then shows
it is **12th of 54 tissues and not remotely leg-restricted**, so it is *definitely*
not a delivery target. It is a reason to measure α2δ-1 protein in this tissue and
to test the gene against the existing pain cohorts. **It is not a treatment
suggestion — read the warning in §1a before quoting it anywhere.**

---

## Reproduce

```bash
# the depot analysis and the matrisome set test:
# read only tables already in data-processed/ (the set test fetches its gene sets)
python3 -I methods/depot-surfaceome/depot_surface_targets.py
python3 -I methods/depot-surfaceome/matrisome_set_test.py

# the cross-tissue audit: GTEx public API, no key
python3 -I methods/depot-surfaceome/gtex_specificity.py

# the composition correction: needs the raw counts and the atlas reference
bash data-raw/fetch_geo.sh raw
python3 -I methods/depot-surfaceome/build_reference.py        # streams ~738 MB
python3 -I methods/depot-surfaceome/deconvolve_and_adjust.py
```

`build_reference.py` streams the atlas matrix from NCBI and writes only a
14-column pseudobulk profile to `raw/ref/`; the atlas itself is never stored.
`matrisome_set_test.py` and `gtex_specificity.py` both verify their external
inputs at run time — the gene sets against Naba's definitional relations, the
GTEx tissue labels against the portal's own sampling notes — and stop rather than
proceed on a changed source.
