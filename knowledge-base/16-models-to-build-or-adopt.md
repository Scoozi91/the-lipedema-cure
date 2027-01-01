# 16 — Models: What to Build, What to Adopt

Direct answer to "can we build a model to test with, or use one someone else already built?"

**Both, and we already did the first one — then it failed its own re-test.** A genome-scale
metabolic model of lipedema adipose tissue was built in this repo with an adopted base model, our
own contextualisation and free tools. Rebuilt without the hand-tuned parameter the first version
needed, **none of its eight predictions survives**
([the rebuilt model](../findings/metabolic-model.md); the original is kept at
[the E-Flux version](../findings/metabolic-model-superseded-eflux.md)). What follows is what else
is adoptable, what has to be built, and what needs a lab.

---

## 1. What we built, and what became of it

> **Corrected December 2026.** This section originally reported the E-Flux model's "3 of 8
> predictions robust: lipogenesis ↑, glycolysis ↑, ROS detoxification ↑". **Those three did not
> survive the rebuild.** The table below is the current state.

| | |
|---|---|
| **[Depot-contextualised GEM](../findings/metabolic-model.md)** | Human-GEM (12,677 reactions), contextualised to the affected and spared depots of the same lipedema patients — first with E-Flux, then rebuilt by FASTCORE model extraction with no numerical floor |
| Result | **Zero of eight predictions survive**, including the three that survived the original floor sweep. At the loose threshold the two depots' networks are 96% identical (Jaccard 0.961) and biomass flux matches to thirteen decimal places |
| Conclusion | The Straub/Santella OXPHOS contradiction is **not resolvable from expression data** — it needs respirometry. Worth knowing before someone spends three years on another omics study. *(1 January 2027: Santella's own gene table shows OXPHOS up, so [the contradiction itself is doubtful](../findings/whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought).)* |
| Cost | £0, two sessions, no licence |

It also surfaced a methodological trap that would silently corrupt any flux analysis of this
disease: resolving GPR `AND` as a strict minimum lets one missing subunit zero out cytochrome c
oxidase — **the exact pathway in dispute**.

---

## 2. Existing models and systems worth adopting

### 2a. Computational — usable from this container

| Resource | What it is | Verdict |
|---|---|---|
| **[Human-GEM](https://github.com/SysBioChalmers/Human-GEM)** | The current consensus human metabolic reconstruction | ✅ **Adopted.** Loads in 17 s, solves in 3 s with free GLPK |
| **Recon3D** | The other major human reconstruction | Worth cross-checking results against — disagreements between reconstructions are informative |
| **[Metabolic Atlas](https://metabolicatlas.org)** | Hosted GEMs incl. tissue-specific adipose models | Adopt rather than rebuild tissue models |
| **tINIT / ftINIT** (RAVEN) | Algorithms that extract a tissue-specific model from a full GEM using expression | **Better than E-Flux** and the natural next step; MATLAB-centric, so needs porting or a MATLAB licence |
| **LINCS / CMap** | ~1M transcriptional signatures of compound and genetic perturbations | ✅ Free, and **used** — as a target-direction query in relevant cell types, **not** as connectivity-map signature reversal ([the drug screen](../findings/drug-repurposing.md)). Signature reversal still waits on a lipedema signature that survives controls, and we do not have one |
| **CIBERSORTx / MuSiC / BayesPrism** | Deconvolve bulk tissue into cell-type proportions | ✅ Free. Would separate "more macrophages" from "differently polarised macrophages" — but see the control caveat below |
| **Human Adipose Cell Atlas / Tabula Sapiens** | Reference single-cell adipose data | ✅ Free; the reference needed for deconvolution |
| **AlphaFold3 / Boltz** | Protein structure prediction | ✅ Free. Direct use: does AKR1C1 p.(Leu213Gln) plausibly break catalysis? Settles part of a conflicted claim without a cohort |
| **PhysiCell / CompuCell3D** | Agent-based multicellular simulation frameworks | Buildable here. The natural engine for simulating the stromal loop in [Route A](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop) |
| **Published adipose-tissue ABMs and fibrosis ODE models** | Existing simulations of adipocyte hypertrophy, macrophage infiltration, TGF-β/collagen dynamics | **Adopt and re-parameterise rather than build from scratch.** None is lipedema-specific; all are closer to the target than nothing |

### 2b. Wet-lab systems someone else already built

**None of these needs a lipedema-specific model to exist — that is the point.**

| System | Source | Why it matters |
|---|---|---|
| **SGBS preadipocytes** | The standard immortal human preadipocyte line (Wabitsch, Ulm — obtained by MTA, not sold) | The field's default human adipocyte workhorse. No lipedema line exists; SGBS is the comparator |
| **Depot-specific primary human preadipocytes** | Zen-Bio, Lonza, PromoCell — commercially available, **including subcutaneous vs visceral and some gluteofemoral** | **Lets us run depot-specific experiments without recruiting anyone.** Directly relevant given what the control analysis showed |
| **HUVEC / HDMEC + transwell or ECIS** | Lonza, PromoCell; ECIS instrument from Applied Biophysics | The hardware for the [endothelial barrier assay](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop) — the one transferable lipedema phenotype. **Off-the-shelf** |
| **THP-1 / primary monocyte-derived macrophages** | ATCC | For the macrophage co-culture arm |
| **WAT-on-a-chip** | Rogal et al. 2022 — fully autologous, human, **immunocompetent** white-adipose-tissue chip, "mix-and-match" SVF components under microfluidic flow | **The closest existing thing to a lipedema model.** Couples adipocytes, endothelium, immune cells and flow — every element of the stromal loop. The 2026 Frontiers review calls it "an important development" and says applying tissue-on-chip to lipedema "remains a frontier for the field"; viability was shown over 12 days. Adopt, do not build |
| **Silk-fibroin adipose scaffolds** | Abbott et al. 2016 (*Adv Healthc Mater* 5:1667–77, PMID 27197588) — seeded with liquefied human adipose tissue, so it carries the relevant cell types (adipocytes, pre-adipocytes, endothelial, smooth muscle). Lipid-laden cells sustained **>3 months**, with triglyceride content and glycerol secretion maintained to 3 months in the non-supplemented arm. Viability staining was at day 4, and DNA content fell significantly in the supplemented arm — this is not a demonstration that every cell type stays viable for 3 months | Silk is bioinert, so unlike collagen it does not inject its own signals. The only published system with a long enough window to watch a slow disease develop |
| **SVF organoids with immune cells** | Taylor et al. 2020 — scaffold-free, ASCs plus macrophages **and mast cells**, tracks lipidomic shifts under LPS/IL-4 | Chronic low-grade inflammation is a hallmark of lipedema; this is the only platform that already contains the immune compartment |
| **Other adipose-on-chip platforms** | Commercial: Emulate, Mimetas OrganoPlate, InSphero 3D InSight adipose | Off-the-shelf alternatives if the academic systems are not obtainable |
| **Human adipose explant culture** | Standard protocol, no vendor needed | Nearest-term substitute for an animal ([14](14-modelling-and-testing-stack.md)) |
| **ASC/SVF from liposuction aspirate** | The discarded tissue in [15](15-what-i-need-from-you.md) | Free input to all of the above |

### 2c. The review that maps this whole landscape

**Soni K, Abbott RD. "New Frontiers in modeling the lipedema microenvironment in vitro."
*Front Cell Dev Biol* 2026;14:1816014. doi:10.3389/fcell.2026.1816014. PMID 42093722.
[Free full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13139339/)** `[L5]`

This is the single most useful document in the field for our purposes: a dedicated review of
**in vitro lipedema models**, published by a tissue-engineering group rather than a clinical one.
It did not exist when [07](07-models-and-experimental-systems.md) was written. What it establishes:

- **The published 2D lipedema literature is about six papers**, all using patient-derived ASCs:
  Al-Ghadban 2020a/2023/2024, Ishaq 2022, Strohmeier 2022, Wolf 2022. **The review states no
  count — this is our own tally of the studies it cites**, and the boundary is a judgement call:
  Wolf 2021 (SVF cytokine profiling) and Al-Ghadban 2019b (tissue histology) are also cited and
  could be counted in. The defensible claim is that the corpus is of that order, not that it is
  exactly six.
- **The entire published 3D lipedema literature is ASC spheroids from one group** (Al-Ghadban
  2020b, 2024). Nothing else exists in three dimensions.
- **Dimensionality changes the estrogen result.** In 2D monolayer, estrogen raised proliferation
  and CD73; in 3D spheroids, ERα and GPER were *markedly reduced* in estrogen-treated lipedema
  spheroids while ERβ was higher, and estrogen upregulated PPAR-γ2 and ERα in lipedema cells but
  CYP19A1 and LIPE in healthy ones. **Sensitivities present in 3D are absent or reversed in 2D.**
  This is a direct warning about [the intracrine-estrogen route](13-three-routes-to-a-cure.md):
  any 2D screen we design could give the wrong sign.
- **It restates the CDH5 finding in detail** — a secondary description of Strohmeier 2022 itself,
  not independent corroboration of it (the review cites no second group for this result) — the
  endothelial-barrier phenotype
  that [13 Route A](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop)
  rests on. Lipedema-SVF-conditioned media disrupts CD31/ZO-1 localisation, raises permeability
  and downregulates CDH5, while the *only* significant secreted-protein difference detected was a
  **decrease in IL-8** — i.e. the barrier-breaking factor has not been identified.
- **The senior author's own group built the silk platform above** (Abbott 2016) and is actively
  looking for lipedema applications. That makes **Rosalyn D. Abbott (Carnegie Mellon)** a named,
  concrete collaboration target when [outreach resumes](15-what-i-need-from-you.md). *(An earlier
  version of this line said "Rebecca Abbott (Rutgers)", which was wrong on both name and
  institution. Corrected December 2026 against her
  [CMU faculty page](https://bme.engineering.cmu.edu/directory/bios/abbott-rosalyn.html).)*

**Action taken:** the systems it names are now in 2b above, and the dimensionality warning is a
design constraint on any assay we propose.

### 2d. Leads checked and rejected

Claims that came in from an AI-generated tool list, verified one by one. Recording the misses as
well as the hits, because the hit rate matters:

| Lead | Real? | Verdict |
|---|---|---|
| **Frontiers 2026 review of in vitro lipedema models**, doi:10.3389/fcell.2026.1816014 | ✅ Real, free, already in our corpus | **Genuinely valuable** — see 2d |
| **LipoAssist**, doi:10.3389/fmed.2026.1909592, PMID 42740861 | ✅ Real | **Not a biology simulator at all.** A GPT-4 history-taking workflow scored by three physiatrists on **10 simulated vignettes** — no patients. Scored 1.93/5 on surgical necessity and 2.17/5 on diagnostic recommendations; the authors state it does "not establish clinical validity, diagnostic accuracy, or readiness for routine implementation". Of marginal interest to the [19.9-year diagnostic delay](02-epidemiology.md#24-diagnostic-delay) problem, of none to mechanism |
| **BioSimulations / BioSimulators** (biosimulations.org) | ✅ Real — *Nucleic Acids Res* 2022, PMID 35524558 | **Real infrastructure, nothing in it for us.** A registry of simulation engines and a repository of published COMBINE/SBML models. It contains **no lipedema or adipose-disease model** — because, per 2c, none exists. Useful later as a place to *deposit* our model so others can run it; useless as a source |
| **VisualizeBiology** | ❌ **No such research tool found** | Nearest real things are *Visible Biology* (Visible Body — a 3D anatomy teaching product) and biologysimulations.com (a high-school teaching site). Neither is a research platform. Treat as fabricated or badly garbled |

**Hit rate: two of four citations real and one of four useful.** Worth running the check — the
review is a real find — but the list as given mixed a genuinely important paper with a chatbot
study, a model registry with nothing relevant in it, and a tool that does not appear to exist.

### 2e. What does **not** exist, anywhere

- **No animal model of lipedema.** Still true ([07](07-models-and-experimental-systems.md)).
- **No lipedema cell line.**
- **No lipedema-specific computational model** — other than the one now in this repo.
- ~~**No whole-tissue paired-depot control cohort**, which is the gap that just refuted our own
  analysis.~~ **Corrected 1 January 2027: one exists**, six women in PRJNA940039
  ([results](../findings/whole-tissue-control.md)).

---

## 3. The lesson from today that changes the modelling plan

I ran the depot-paired expression analysis, found what looked like a strong result, then tested it
against public control data and **it did not survive**: the depot effect in women *without* lipedema
correlates with the lipedema depot effect at **r = 0.929**, with 89% directional agreement
([full retraction](../findings/depot-paired-expression.md#-result-retracted--confirmed-against-a-proper-control-cohort)).

Three consequences for modelling:

1. **Every model built from depot-paired lipedema data inherits this confound**, including ours.
   A contextualised GEM built on "femoral vs abdominal in lipedema" is partly a model of
   *leg fat*, not of *lipedema*. Our metabolic result has not discharged that caveat.
2. **The control arm is the deliverable, not the extra.** Before building anything more elaborate,
   get whole-tissue paired-depot transcriptomes from women without lipedema. Everything downstream
   is conditional on it.
3. **Build the refutation step into the pipeline.** `control_comparison.py` now runs as a standard
   check. Any future signature gets tested against the control depot effect before it is believed.

---

## 4. Recommendation

**Adopt, don't build, wherever something exists.** Specifically:

| Priority | Action | Where | Cost |
|---|---|---|---|
| **1** | *(Partly met 1 January 2027: six control women are public in PRJNA940039, [now analysed](../findings/whole-tissue-control.md).)* **Get whole-tissue control paired-depot data.** Ask the groups who have it before paying for biopsies — GSE143448, GSE176020 and GSE224770 show this material exists in several labs | Free to ask | £0 → £400k only if refused |
| **2** | **Re-run both our models with the control arm in place.** The code is written and waiting | This repo | £0 |
| **3** | **Port tINIT/ftINIT** to replace E-Flux — better contextualisation than bound-scaling | This repo | £0 |
| **4** | **Build the stromal-loop ABM** in PhysiCell, parameterised from published adipose and fibrosis models | This repo | £0 |
| **5** | **Flux sampling instead of pFBA**, to bound the uncertainty we currently don't report | This repo | £0 |
| **6** | **Adopt a vascularised adipose-on-chip platform** and run the barrier assay on it | Lab required | £50–150k |
| **7** | **Buy depot-specific primary preadipocytes** and reproduce the depot signature in a dish | Lab required | £5–15k |
| **8** | Humanised xenograft | Lab required | £300k+ |

**Items 2–5 are free, run here, and I can start any of them now.** Item 1 is an email, and it is
worth more than all the rest.

The honest headline: **the computational layer is no longer the bottleneck — we have a working model
and we have already used it to retire one hypothesis and constrain another. The bottleneck is a
control cohort and, after that, a lab.**
