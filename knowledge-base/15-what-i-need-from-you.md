# 15 — What would unblock this work

> **Note for readers.** This chapter was written as a working list of what was
> missing at the time, and it is kept because most of it is still missing. One
> thing in its original opening has since been **retracted**: it cited a 2.2-fold
> aromatase elevation in the affected depot as an early win. That finding did not
> survive comparison with women who do not have lipedema — aromatase is higher in
> gluteofemoral fat in everyone. See
> [the retractions](../findings/control-tests-and-retractions.md). The list of what
> is still needed is unaffected.

Most public sources are reachable without help: PubMed, PubMed Central,
ClinicalTrials.gov, NCBI (GEO, SRA, Gene), EBI/PRIDE and GTEx. Everything in
[`data-raw/`](../data-raw/README.md) comes from those, and the fetch scripts there
will reproduce it.

So the gap is not general internet access. It is three specific things: **paywalled methods and
supplements, controlled-access data, and the things only a human with an institution can obtain.**

---

## Tier 1 — The specific files I cannot fetch

**I checked every key paper rather than guessing, and the picture is better than expected: I can
already retrieve the full text and in-text tables of 13 of the 20 papers that matter most, directly
from PubMed Central.** So please don't buy anything before reading this — most of what a library
login would give you, I already have.

What I genuinely cannot get breaks into exactly two categories.

### 1a. Supplementary files from otherwise-free papers ← **this is the real ask**

PubMed Central serves me the article text but **blocks automated download of supplementary files**.
These need a human to click a link in a browser. Each is a 30-second job and several contain the
reusable data the main text only summarises.

| # | File | Where | Why it matters |
|---|---|---|---|
| **1** | **`Suppl_TableS2.csv`** | [PMC11044871](https://pmc.ncbi.nlm.nih.gov/articles/PMC11044871/) — Morgan 2024, the 9-family study | **Almost certainly the 469-candidate-gene list.** I want to intersect it against my depot-paired differential expression. That cross-check has never been done and takes minutes once I have the file. **Highest value item on this page** |
| **2** | `DataSheet_1.docx` | [PMC9809281](https://pmc.ncbi.nlm.nih.gov/articles/PMC9809281/) — Wolf 2022 | The **IPI-549/eganelisib assay conditions** — concentrations, exposure times, readouts. Needed to specify a replication of the one compound that has ever reversed a lipedema phenotype |
| **3** | `biomedicines-10-01163-s001.zip` | [PMC9138324](https://pmc.ncbi.nlm.nih.gov/articles/PMC9138324/) — Strohmeier 2022 | The **endothelial barrier assay protocol** — the assay I want to build as the screening platform for [Route A](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop) |
| **4** | `...MOESM3/4/5_ESM.xlsx` (three files) | [PMC12911300](https://pmc.ncbi.nlm.nih.gov/articles/PMC12911300/) — Santella 2026 | The **>5,000 differentially methylated CpGs and the AKT1 methylation data**. Direct input to [Route C](13-three-routes-to-a-cure.md#route-c--find-the-somatic-lesion-and-treat-lipedema-as-a-mosaic-overgrowth-disorder) |
| **5** | `Table_1.docx` | [PMC10417720](https://pmc.ncbi.nlm.nih.gov/articles/PMC10417720/) — Kruppa 2023 | Per-patient stage and depot annotation from the best-designed tissue study in the field |

> **Updated 1 January 2027: nothing in this table is needed any more.** Items 1 and 2 were supplied in December. Items 3 to 5 are also
> in PubMed Central's public archive, which can be read automatically. What they held:
> - **3, Strohmeier:** the image-classification methods, not the barrier protocol. The barrier protocol was
>   in the article itself (§2.9).
> - **4, Santella:** [analysed](../findings/methylation-body-site.md).
> - **5, Kruppa:** primer sequences only. It has no per-patient stage or depot data, so that needs a request to
>   the authors.

Just download them and drop them anywhere I can read — the project folder is fine. **If you only do
one thing on this page, do #1.**

### 1b. Genuinely paywalled — not in PubMed Central at all

Five papers. A university library proxy, interlibrary loan (often free through a public library), or
~$30–50 each.

| # | Paper | Why I need it |
|---|---|---|
| **6** | **LIPLEG.** Podda M, Schmidt J, Cornely ME et al. *Lancet* 2026. doi:10.1016/S0140-6736(26)00910-4, PMID 42692034 | **The supplementary appendix and statistical analysis plan.** I have the headline result (68% vs 8%). I need per-stage subgroups, adverse events by volume aspirated, and whether fibromyalgia or baseline pain phenotype was recorded — which decides whether the pain endpoint can be reinterpreted |
| **7** | **Straub LG, Funcke JB, Joffin N et al.** *Metabolism* 2025. doi:10.1016/j.metabol.2025.156191, PMID 40097137 | Sample-to-stage mapping for PXD058489 and PRJNA940039. **I can reach the raw omics data but cannot use it properly without knowing which sample is which stage** — this is what blocks the metabolic-trajectory analysis that would dissolve three of the field's four contradictions. *(Updated 1 January 2027: diagnosis and depot are in the PRJNA940039 records and [have been used](../findings/whole-tissue-control.md); stage is not. Also worth asking how the control and lipedema samples were collected, and about the mouse RNA in the thigh libraries.)* |
| **8** | **Bauer AT et al.** *Plast Reconstr Surg* 2019, PMID 31461015 | Full ASC isolation and differentiation protocol |
| **9** | **Ernst AM et al.** *Plast Reconstr Surg* 2023, PMID 36912938 | Same. **These two are the studies that disagree about ASC adipogenesis** ([03 §3.7](03-pathophysiology.md#37-adipose-stem-cells--contested)); the contradiction is probably protocol, and only a side-by-side methods comparison will show it |
| **10** | **German S2k guideline.** Faerber G et al. *J Dtsch Dermatol Ges* 2024. doi:10.1111/ddg.15513, PMID 39188170 | The long form of all 60 recommendations, German is fine. The deepest clinical guideline that exists |

### 1c. Free in PMC but deposited as abstract only

Two papers are listed in PMC but PMC holds only metadata, so the supplementary tables are
unreachable from both of us without publisher access:

- **Cifarelli V, Smith GI, Gonzalez-Nieves S et al.** *Diabetes* 2025, PMID 39652636
  ([PMC11842599](https://pmc.ncbi.nlm.nih.gov/articles/PMC11842599/)) — **the clinical metadata for
  GSE274137.** I have those 9 patients' transcriptomes and no stage, age or menopausal status to
  stratify them by. **This is the single biggest constraint on a live analysis.** Worth an email to
  the corresponding author, which I can draft — authors almost always share this
- **Klimentidis YC et al.** *Eur J Hum Genet* 2023, PMID 36385154
  ([PMC9995497](https://pmc.ncbi.nlm.nih.gov/articles/PMC9995497/)) — the 18 loci with effect sizes

### What I already have and you should not spend anything on

Full text retrieved and readable: Kruppa 2023 (PMID 37575263), Wolf 2022 (36605202),
Strohmeier 2022 (35625899), Dinnendahl 2024 QST (38617100), Steiner 2026 Lochkerne (42148303),
Santella 2026 (41580786), Morgan 2024 (38407896), Kempa 2023 pyruvate (38139266),
Al-Ghadban 2024 (38791004), the 2026 Delphi consensus (41519859), Sierawska 2026 adipokine review
(42939576), Lüchinger 2026 hormone review (41575573), Priglinger 2020 miRNA (32350368).

## Tier 2 — Controlled-access data (needs a named person and usually an institution)

This is where I genuinely cannot act, because these applications require a legal person who accepts
data-use terms.

| Resource | What it gives | What it takes |
|---|---|---|
| **UK Biobank** — [ukbiobank.ac.uk/enable-your-research](https://www.ukbiobank.ac.uk/enable-your-research) | **The single biggest prize.** ~500k participants with DXA body composition, genetics, and linked health records. It is the substrate for the only replicated lipedema GWAS hits (VEGFA, GRB14-COBLL1). With it I could define a far better lipedema-like phenotype than the published proxy and test every candidate gene in one pass | A registered researcher account, an institutional affiliation, a research proposal, and an access fee (low thousands of £, tiered). **Needs a named academic** |
| **dbGaP / AnVIL** (GTEx protected data) | Individual-level adipose genotype + expression. Needed for depot-specific eQTL work | eRA Commons account + institutional signing official |
| **EGA** (European Genome-phenome Archive) | Any European controlled-access adipose cohorts | Data Access Committee approval per dataset |
| **GWAS summary statistics** for Klimentidis 2023 and Grigoriadis 2022 | Direct test of locus enrichment | Often just **an email to the corresponding author** — something you could send today and I could draft |
| **Lipedema biobanks**: NCT05861583 (Evaluation of Lipoedema Tissue Transcriptome), NCT06180850 (Building Lipedema Research Resources), NCT05628948, NCT02838277 | Existing tissue and data | Contact the PIs. Several may share derived data for a collaboration without formal application |

**Realistic read:** Tier 2 mostly needs an academic collaborator, which is Tier 3.

---

## Tier 3 — The things that actually matter, and only a person can get

I'll be blunt: **the papers are a convenience. These are the real bottleneck.** No amount of
compute substitutes for them.

### 1. An institutional home — the single most important item on this page

An affiliation with a university, hospital or research institute unlocks, all at once: ethics/IRB
approval, controlled-data access, tissue agreements, grant eligibility, and the credibility to
approach surgical centres. **Without it, Routes A, B and C all stop at Tier 0.**

What this looks like concretely: one academic — a clinician-scientist in endocrinology, plastic
surgery, lymphology or adipose biology — willing to be the named investigator. They do not need to
do the work. They need to sign.

### 2. Tissue access from a high-volume surgical centre

**The material for every decisive experiment in [13](13-three-routes-to-a-cure.md) is currently
being incinerated.** Germany performs thousands of lipedema liposuctions annually. What's needed is
an agreement to collect **paired affected-thigh and spared-abdomen subcutaneous adipose, plus blood,
plus clinical stage** from consenting patients.

Centres to approach, named from the literature in this repo:
- **Manuel Cornely** (Düsseldorf/Cologne) — the LiDo school, 1,400-case series, LIPLEG co-author
- **Philipp Kruppa** (Charité / Potsdam) — the best-designed human tissue study in the field
  (PMID 37575263) and first author of the 2026 Delphi consensus
- **The LIPLEG consortium** — 11 German centres, screened 1,973 patients in 18 months, so they have
  both volume and an established research infrastructure
- **Gabriele Faerber** (Hamburg) — S2k guideline lead
- **Karen Herbst** (US, TREAT programme) — the most research-engaged US clinician

### 3. The Lipedema Foundation

[lipedema.org](https://lipedema.org) is the field's main private funder and runs the
**Lipedema Foundation Registry** plus a periodic
[Request for Proposals](https://lipedema.org/rfp2025) and a published
[research roadmap](https://www.lipedema.org/roadmap-1) and
[research impact](https://lipedema.org/research-impact) pages. They fund exactly this kind of work
and hold patient-registry data.

**Concretely: contact them.** A well-formed proposal built on this repo — particularly Route C's
$800k paired-sequencing experiment, which is cheap, decisive and nobody has done — is a credible
application. I can draft it.

### 4. Whole-tissue control paired femoral/abdominal biopsies

> **Corrected December 2026.** This item previously asked for "twenty control women's paired
> biopsies, under $400k", calling it the best value in the document. **It was wrong twice over.**
> Paired-depot data from women without lipedema was already public and free (GSE143448,
> GSE193812), and running that comparison is what *retracted* the depot finding this item was
> meant to confirm. What is actually missing is narrower and cannot be bought for $400k's worth of
> recruitment alone: **whole-tissue** paired-depot transcriptomes from women without lipedema,
> prepared like GSE274137. The best public control is isolated adipocytes, which is the wrong
> preparation, and that mismatch was enough to retire our residual candidate list
> ([the control tests](../findings/control-tests-and-retractions.md)).
>
> **Corrected again 1 January 2027.** Six such women are public, in PRJNA940039, and
> [have been tested](../findings/whole-tissue-control.md). More would still help: six is few, and those
> control samples contain far more blood than the lipedema ones.

The ask is therefore for whole-tissue paired control material, or access to it — and it is worth an
email before spending anything, because **this data may already exist.** Groups studying normal body-fat distribution have collected paired gluteofemoral and
abdominal adipose from healthy women: **Fredrik Karpe and Katherine Pinnick (Oxford, Oxford
Biobank)** and **Kalypso Karastergiou / Susan Fried (Boston/Mount Sinai)** are the names in that
literature. A request to share paired-depot RNA-seq from control women costs one email and could
save a year.

### 5. If you have any personal connection to the patient community

Say so. Patient organisations, a specialist clinic, a treating physician, anyone with lipedema
willing to be an advocate — **recruitment is not this field's bottleneck** (LIPLEG screened 1,973
patients in 18 months), but *access to the people who hold tissue and registries* is.

---

## What I do NOT need

So you don't waste money:

- **Software.** Everything in [14](14-modelling-and-testing-stack.md) runs on free tools —
  Python, R/Bioconductor, GATK, scanpy, Boltz. No commercial licence is required for anything.
- **Compute.** Tier 0 fits comfortably in this container.
- **Most raw data.** GEO, SRA, PRIDE, ClinicalTrials.gov and PubMed are all directly reachable now.
- **Textbooks or review articles.** The corpus in this repo is more current than any textbook —
  46% of the indexed literature (377 of 810 records) was published in the last three years,
  and 56% in the last four ([00 §corpus](00-method-and-corpus.md)).
- **Sci-Hub or equivalent.** Covered above.

---

## If you do exactly three things

1. **Download the five supplementary files in [§1a](#1a-supplementary-files-from-otherwise-free-papers--this-is-the-real-ask)**
   — five browser clicks, no cost, and `Suppl_TableS2.csv` from Morgan 2024 unblocks an analysis I
   can run the same day.
2. **Send three emails:** to Cifarelli for the GSE274137 clinical metadata, to the Lipedema
   Foundation about the paired-sequencing proposal, and to Karpe/Pinnick or Karastergiou/Fried
   asking whether control paired-depot adipose RNA-seq can be shared. **I'll draft all three.**
3. **Find one academic willing to be a named investigator.** Everything else follows from that.

Tell me which of these you want to start with and I'll prepare whatever it needs — the proposal, the
emails, the data-access application text, or the next in-silico analysis while we wait.

---

**Sources for the organisations named above:**
[Lipedema Foundation](https://www.lipedema.org/lwc) ·
[Research Impact](https://lipedema.org/research-impact) ·
[2025 Request for Proposals](https://lipedema.org/rfp2025) ·
[Research roadmap](https://www.lipedema.org/roadmap-1) ·
[Contact](https://lipedema.org/contact-us) ·
[Lipedema Foundation Registry flier](https://www.lipedema.org/lfr-flier) ·
[UK Biobank — Enable Your Research](https://www.ukbiobank.ac.uk/enable-your-research)
