# Re-analysis and measurement — E-01 to E-05, E-15

Entries that either need no new tissue at all, or need the cheapest new
measurement that would move a question.

> **Speculative.** Except where an entry is marked **settled**, none of this has
> been done. Where an entry says what we expect to find, that is a prediction and
> nothing else.

> ### Two of these were run while this section was being written, and both came back negative
>
> **E-01 and E-02 are no longer proposals.** They were drafted as the two cheapest
> things left to do, and they were done before this page was first published. Both
> are kept below in full, marked **settled**, with what they actually returned —
> for the same reason this repository keeps its retractions: a proposal that was
> taken up and failed is more informative than one that was never tried.
>
> The numbers are in
> [`findings/targeting-the-fibrotic-matrix.md`](../findings/targeting-the-fibrotic-matrix.md)
> §1e and §1f, which is the authority for both.

---

## E-01 — Matrisome enrichment as a set, on the existing tables

> **SETTLED, NEGATIVE.** Run on all ten NABA divisions, 1,021 genes. **There is no
> matrix programme.** The core matrisome is flat (competitive p = 0.95). The only
> set that moves is *matrisome-associated* — what immune and stromal cells secrete
> — and that shift is **larger in women without lipedema** (p = 2×10⁻¹⁵) and dies
> under cell-composition correction (ECM regulators p = 1×10⁻⁵ → 0.90). Effect
> sizes were ~3% throughout. The prediction below ("probably a shared shift in
> both cohorts rather than a lipedema-specific one") was correct, which is the
> only satisfying thing about it.

### Question

**Is the extracellular-matrix programme shifted in the affected depot as a
whole, even though no single matrix gene is significant?**

### Why it followed

[The fibrotic-matrix analysis](../findings/targeting-the-fibrotic-matrix.md#1c-the-negatives-which-matter-as-much)
found nothing individually: no fibrillar collagen up (COL1A1 +0.21, FDR 0.53),
no crosslinking programme (LOX −0.03, LOXL2 −0.10, PLOD2 +0.06), no hyaluronan
synthesis programme, FAP flat and barely expressed. But a thousand individual
tests at FDR < 0.05 have very little power to detect a coordinated 10–20% shift
across a few hundred genes, and that is exactly the shape a matrix programme
would have. **A set-level test has far more power than a thousand single ones**,
and the tissue-level evidence says there is something to find: Kruppa 2023
(PMID 37575263) measures interstitial fibrosis increasing with stage, and
collagen accumulating in the **thigh but not the abdomen**.

### Design

Score the core and matrisome-associated gene sets from MatrisomeDB against the
depot contrast tables already in
[`data-processed/depot-paired/`](../data-processed/depot-paired/) and
[`data-processed/depot-surfaceome/`](../data-processed/depot-surfaceome/), using a
competitive set test with gene-set permutation rather than a hypergeometric test
on a thresholded list. **Run the identical test on the control cohort
(GSE143448)**, because this repository's own failure mode is reporting a depot
effect that controls share. Report the lipedema-minus-control set-level
interaction, not the lipedema set score.

### Primary readout

Set-level enrichment statistic and its confidence interval, for core matrisome,
collagens, proteoglycans, glycoproteins, ECM regulators and ECM-affiliated
proteins — **in the lipedema cohort, in controls, and as the difference**.

### Succeeds if / Fails if

**Succeeds** if any set shows a significant depot shift in lipedema that is
**absent or materially smaller in controls**. **Fails** if the sets are flat, or —
the likelier failure — if they shift in both cohorts, which makes them leg-fat
biology rather than disease.

### Expected outcome

**Probably a shared shift in both cohorts rather than a lipedema-specific one.**
Everything else in this dataset has gone that way. The honest reason to run it is
that it costs hours and it is the only remaining set-level question in the data
we hold.

### What it cannot establish

Nothing about matrix **protein**, which is the thing that actually accumulates.
Transcription is a poor proxy for a long-lived structural protein and that is the
real weakness of the whole depot analysis, not a detail. It also cannot separate
matrix produced from matrix retained.

### Cost and resources

**Hours. Free.** No new data. MatrisomeDB gene lists are public.

### Who ran it

Us. Hours of compute, as predicted, and the answer closes the question: **nobody
should spend money looking for a coordinated matrix transcription programme in
this tissue.** What accumulated collagen there is — and Kruppa's histology says
there is some — is not being laid down by a transcriptionally active programme
visible at the time of biopsy. That makes
[E-03](#e-03--re-analyse-pxd058489-for-matrisome-proteins), which measures protein
instead, more important rather than less.

---

## E-02 — Cross-tissue specificity audit of the survivors against GTEx

> **SETTLED, NEGATIVE.** Of the 18 genes that survived composition correction,
> **not one ranks first in leg fat among 54 GTEx tissues.** **CACNA2D1 is 12th of
> 54**, at about a third of its skeletal-muscle level, with **34 tissues above
> half its leg-fat level**. It is **definitively not a delivery target**. The
> prediction below was correct and the claim narrows exactly as anticipated:
> CACNA2D1 survives only as a possible **mechanistic lead on regional pain**, and
> that is how [E-04](#e-04--test-cacna2d1-against-the-existing-pain-cohorts) and
> [E-05](#e-05--measure-α2δ-1-protein-rather-than-its-messenger-rna) treat it.
>
> **A methodological trap worth carrying elsewhere, found by running this:**
> GTEx's "Adipose — Subcutaneous" **is itself leg fat**, sampled beneath a skin
> sample 2 cm below the patella, and "Muscle — Skeletal" is gastrocnemius. GTEx
> can therefore test **body-wide restriction** but **cannot be used as an
> abdominal or arm comparator depot**. A planned follow-up that would have used it
> that way was withdrawn rather than run.

### Question

**How leg-restricted is CACNA2D1 — and anything else that survived composition
correction — relative to the rest of the body?**

### Why it followed

CACNA2D1 is the one result that
[strengthened under composition correction](../findings/targeting-the-fibrotic-matrix.md#1d-corrected-against-a-single-cell-reference--and-it-changes-two-things)
(+1.12 raw → +1.53 adjusted) while the only cell-surface candidate, CD248, died.
But α2δ-1 is **broadly expressed in the nervous system**, and "leg-enriched within
subcutaneous fat" is a much weaker statement than "regionally restricted". The
observation has to survive that distinction before anyone builds on it, and GTEx
can answer it in an afternoon.

### Design

Query GTEx median expression for CACNA2D1 and the 18 composition-surviving
leg-enriched genes across all available tissues, and specifically against brain,
tibial nerve, heart, kidney, lung, skeletal muscle and visceral adipose. Report
each gene's subcutaneous-adipose expression as a fraction of its maximum across
tissues, and its rank among the 54.

**As drafted, this entry also proposed auditing the HOX positional code across
GTEx's adipose and muscle samples to quantify how sharp the leg boundary is. That
follow-up was withdrawn, not run**, for the reason in the settled box above: GTEx's
subcutaneous adipose is already leg fat and its skeletal muscle is already
gastrocnemius, so there is no non-leg comparator in the resource to measure a
boundary against.

### Primary readout

Per-gene tissue-specificity index, and the ratio of subcutaneous-adipose
expression to the highest-expressing tissue.

### Succeeds if / Fails if

This entry cannot "succeed" — it is a characterisation, not a test. It is
**informative** either way. The outcome that would matter is CACNA2D1 turning out
to be adipose-comparable to nerve, which would make a peripheral depot gradient
harder to dismiss.

### Expected outcome

**CACNA2D1 will not be leg-restricted**, and will be far higher in neural tissue
than in fat. We expect this to narrow the claim rather than kill it: a gradient
within fat is still a gradient within fat — present in control women too (+0.88),
which is why the lead here is regional pain biology rather than a lipedema-specific
target.

### What it cannot establish

Nothing about protein, location within the tissue, or function. **And, as the
settled box records, nothing about leg-versus-abdomen or leg-versus-arm at all** —
GTEx has no non-leg subcutaneous depot and no arm muscle. Body-wide restriction is
the only question it can answer, which turned out to be enough to close the
targeting question but is not the same question.

### Cost and resources

**Hours. Free.** GTEx API.

### Who ran it

Us. The result is the reason
[the fibrotic-matrix page](../findings/targeting-the-fibrotic-matrix.md)'s
conclusion is now stated without hedging: **systemic targeting by tissue
specificity is off the table.** What remains live is local delivery into a
compartment a needle already reaches.

---

## E-03 — Re-analyse PXD058489 for matrisome proteins

### Question

**What matrix proteins are actually abundant in lipedema adipose tissue?**

### Why it follows

Everything this repository says about the matrix rests on transcription, and
**transcription is the wrong measurement for a long-lived structural protein**.
PXD058489 (deposited with Straub 2025, PMID 40097137) is the only public lipedema
proteomics deposit in existence. The one study most likely to answer this question
properly — the Huang/Bunnell ECM mass spectrometry funded by the Lipedema
Foundation ([LF5522](https://lipedema.org/lf5522)) — is running and has published
nothing. **Until it reports, re-analysing PXD058489 is the only way to get at
matrix protein abundance at all.**

> **Blocked as of 1 January 2027.** The PRIDE record does not say which file belongs to which woman, so no
> lipedema-versus-control comparison is possible until the authors supply that key.

### Design

Pull the PRIDE deposit, re-search against a human database with matrisome
annotation, and quantify core matrisome proteins against total protein. Compare
with the deposit's own control arm, and report coverage honestly — a shotgun
proteome of adipose tissue is dominated by a handful of abundant proteins and
matrix peptides are hard to recover without enrichment.

### Primary readout

Relative abundance of core matrisome proteins, lipedema versus the deposit's
controls.

### Succeeds if / Fails if

**Succeeds** if any core matrix protein is reproducibly different at a sensible
fold change with adequate peptide support. **Fails** — and this is the likely
case — if matrix coverage is too thin to say anything, which is itself worth
recording because it tells the field that decellularisation-based ECM proteomics
is necessary rather than optional.

### Expected outcome

**Thin coverage and no clear answer.** Whole-tissue shotgun proteomics is not an
ECM experiment. We would run it anyway because it is free and because negative
coverage data is a useful argument for why the Huang/Bunnell design is the right
one.

### What it cannot establish

Causation, regional specificity, or anything about crosslinking and
post-translational state, which is where matrix pathology usually lives.

### Cost and resources

**Days of compute and analysis time. Free**, plus the disk for the raw files.
Needs someone comfortable with proteomics search engines; this is the one entry
on this page where the skill requirement is the real cost.

### Who could run it

Any proteomics group, or a competent analyst with the tooling. Realistically this
is a good project for a student with search-engine experience and a week.

---

## E-04 — Test CACNA2D1 against the existing pain cohorts

### Question

**Does CACNA2D1 expression correlate with pain in lipedema patients — at all?**

### Why it follows

This is the question the fibrotic-matrix page explicitly
[hands to someone else](../findings/targeting-the-fibrotic-matrix.md#7-bottom-line).
CACNA2D1 encodes the gabapentinoid binding site, is leg-enriched ~2-fold in the
nine women with lipedema (+1.10) **and in the ten control women without it
(+0.88, p = 0.013)** — so it is a property of leg fat, not of the disease — is
abundantly expressed (mean log2CPM 8.2), survives and strengthens
under composition correction, and **is absent from the entire lipedema
literature**. The cardinal symptom of the disease is regional pain in exactly the
depot where it is enriched. **Nobody has correlated it with pain in a single
patient.**

Separately, α2δ-1-mediated sensory plasticity has been shown to disrupt
**adipose tissue homeostasis** after spinal cord injury (Roy D et al.,
*Cell Rep Med* 2024, PMID 38663398), so there is at least one published link
between this protein and fat, in a different context.

### Design

The cohorts already exist. Crescenzi's ²³Na-MRI work (PMID 29280322, 32270924)
has pain correlations (calf skin sodium ρ = 0.55 with pain, ρ = 0.82 with stage)
and banked tissue where biopsies were taken; Dinnendahl 2024 (PMID 38617100) has
quantitative sensory testing with thigh-selective deficits. **The experiment is a
collaboration request, not a new study**: measure CACNA2D1 transcript, and ideally
α2δ-1 protein (see E-05), in banked tissue from patients with existing pain and
sensory phenotypes, and correlate.

### Primary readout

Spearman correlation of CACNA2D1 expression with pressure pain threshold and with
patient-reported pain, in the same individuals.

### Succeeds if / Fails if

**Succeeds** if |ρ| > 0.4 with a confidence interval excluding zero in ≥20
patients. **Fails** at anything less, and a null here should be published as a
null — it would close a lead that currently looks more interesting than it may
be.

### Expected outcome

**Could easily be zero.** We say so on the source page and we repeat it here. A
depot gradient in messenger RNA in nine women is a long way from a symptom
correlation, and α2δ-1's pain role is a **neuronal** one, while this measurement
is in fat. The reason to run it anyway is that it is nearly free given an existing
cohort, and the asymmetry is good: a null closes a lead cheaply, a positive opens
the first mechanistic link to the disease's defining symptom.

### What it cannot establish

**Not causation, and emphatically not a treatment.** A correlation between a
transcript and a pain score says nothing about whether blocking that protein
helps, and gabapentinoids carry sedation, dependence, withdrawal and
respiratory-depression risks and have failed in several pain indications with
mechanistic stories at least this good. The warning box on
[the source page](../findings/targeting-the-fibrotic-matrix.md#1a-the-top-of-the-leg-enriched-list)
applies in full and should be read before this entry is quoted anywhere.

### Cost and resources

**Weeks, and close to free** for a group that already holds the cohort — a qPCR
or targeted panel on banked tissue. Months of correspondence to arrange, which is
the actual cost.

### Who could run it

**Rachelle Crescenzi's group (Vanderbilt)** for the sodium-MRI cohorts, or
**Dinnendahl and colleagues** for the QST cohort. Either has the patients, the
phenotype and the ethics cover; neither has any reason to know this gene exists,
which is what this entry is for.

---

## E-05 — Measure α2δ-1 **protein** rather than its messenger RNA

### Question

**Is α2δ-1 protein actually present in lipedema adipose tissue, and is it
depot-enriched the way the transcript is?**

### Why it follows

Everything we have on CACNA2D1 is messenger RNA, in nine women, in one dataset,
measured in fat rather than in nerve. **Transcript abundance does not establish
that the protein is present, located where it would matter, or functional** — our
own warning box says exactly that, and this entry is the first step it names.
Transcript-to-protein correlation in human tissue is routinely poor, and α2δ-1 in
particular is a trafficked, glycosylated subunit whose localisation is the whole
story.

### Design

Paired abdominal and femoral subcutaneous biopsies, lipedema and **BMI-matched
controls**, n ≥ 8 per group. Western blot for total α2δ-1 against a validated
antibody with a knockdown or peptide-competition control, plus immunofluorescence
to localise it — **specifically, whether signal is on nerve fibres within the
tissue, on vasculature, or on adipocytes and stroma**, because those three
answers mean entirely different things. Co-stain for PGP9.5 to identify
intratissue nerve fibres and quantify fibre density in the same sections.

### Primary readout

α2δ-1 protein per mg tissue, femoral versus abdominal, lipedema versus control —
and the cell type it localises to.

### Succeeds if / Fails if

**Succeeds** if protein is detectable, depot-enriched in the same direction as
the transcript, and localised somewhere interpretable. **Fails** if it is below
detection, or if enrichment is entirely explained by nerve-fibre density — though
that last result would be a finding in its own right and arguably a more
interesting one.

### Expected outcome

**We do not know, and saying otherwise would be dishonest.** This is the one entry
in this section where we have no useful prior. The informative branch is the
localisation: if the signal is on intratissue nerve fibres, the lead becomes a
question about peripheral innervation density in the affected depot, which
connects directly to the QST findings in [08](../knowledge-base/08-biomarkers.md).

### What it cannot establish

Function, pain relevance, or drug response. A protein being present is not a
protein doing something.

### Cost and resources

**$3,000–10,000** in antibodies, reagents and sectioning if tissue is already
banked; far more if biopsies must be collected, which requires ethics approval and
a surgical collaborator. Weeks of bench time.

### Who could run it

Any group with banked paired-depot lipedema tissue — which in practice means the
surgical centres that supply the field: the German liposuction centres behind
LIPLEG, the Vienna group, or Al-Ghadban's collaborators at UVA. **A lipedema
tissue biobank with matched controls is the shared infrastructure that makes this
and E-13 and E-12 cheap, and nobody has built one.**

---

## E-15 — Whole-tissue paired-depot controls, collected to match

### Question

**What does the abdominal-versus-femoral contrast look like in whole
subcutaneous adipose tissue from women without lipedema, prepared identically to
GSE274137?**

### Why it follows

This is the single most consequential gap in the public data, and it is the
reason two of this repository's analyses could only be refuted rather than
resolved. Our control cohort, GSE143448, is **ten women without lipedema but
isolated adipocytes**, while the lipedema cohort is **nine women of whole
tissue**. That mismatch is not a nuisance — it is what let a cell-composition
shift masquerade as a residual disease signature, and it took a single-cell
deconvolution to demonstrate
([control tests §2](../findings/control-tests-and-retractions.md#2-does-anything-survive-as-lipedema-specific-almost-certainly-not--and-i-can-show-why)).
~~That dataset does not appear to exist publicly.~~

> **Corrected 1 January 2027. A small version exists**: six control women in PRJNA940039, now
> [analysed](../findings/whole-tissue-control.md). No lipedema-specific gene survived, which is what this
> entry predicted. The experiment is still worth running, for a different reason: those control samples carry
> 9 to 18 times more blood than the lipedema ones, the thigh libraries contain mouse RNA, and six
> women can only reveal large effects. **Collect both groups the same way, at the same time.**

### Design

Paired abdominal and gluteofemoral **whole** subcutaneous adipose biopsies from
10–15 premenopausal women without lipedema, BMI-matched across the range the
lipedema cohorts span, with bulk RNA-seq prepared to the same protocol as
GSE274137 and deposited in GEO. Ideally add single-nucleus RNA-seq on a subset so
that composition is measured rather than inferred.

### Primary readout

The deposited dataset itself. **This entry's output is infrastructure, not a
result.**

### Succeeds if / Fails if

It succeeds by existing and being deposited publicly. It fails only if the
preparation does not match GSE274137 closely enough to compare, which is a
protocol-discipline problem and is avoidable by design.

### Expected outcome

Our prediction, which this dataset would test: **most of the remaining residual
"lipedema-specific" signal in the literature will disappear.** We expect to be
right about that and we would rather be shown wrong.

### What it cannot establish

Nothing about disease mechanism directly — it is a comparator, not an experiment.
It also will not fix the deeper problem that **bulk tissue cannot see a
fibroblast subpopulation diluted below detection**; that needs single-cell or
spatial data from lipedema tissue with a matched control arm, which also does not
exist.

### Cost and resources

**$30,000–60,000** for sequencing, library prep and tissue collection, plus
ethics approval and a surgical or research-biopsy route to healthy donors. Much
cheaper if attached to an existing study that is already taking paired biopsies
for another purpose — **which is how this should actually be funded**.

### Who could run it

Any metabolic-research group that already takes paired-depot biopsies in healthy
women; several do, for insulin-sensitivity work. The ask is not a new study, it is
**whole tissue alongside the isolated adipocytes they already bank**, and a GEO
deposit. That is a small addition to an existing protocol and it would be the most
useful single contribution anyone could make to the computational side of this
field.
