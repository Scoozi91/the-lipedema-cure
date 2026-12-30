# 16 — Models: What to Build, What to Adopt

Direct answer to "can we build a model to test with, or use one someone else already built?"

**Both, and we already did the first one.** A genome-scale metabolic model of lipedema adipose
tissue is now built, running and robustness-tested in this repo
([models/depot-gem](../models/depot-gem/README.md)) — adopted base model, our own
contextualisation, free tools, built in a session. What follows is what else is adoptable, what has
to be built, and what needs a lab.

---

## 1. What we built today

| | |
|---|---|
| **[Depot-contextualised GEM](../models/depot-gem/README.md)** | Human-GEM (12,677 reactions) + E-Flux constrained by the affected and spared depots of the same lipedema patients |
| Result | 3 of 8 predictions robust: lipogenesis ↑, glycolysis ↑, ROS detoxification ↑. OXPHOS and TCA **not** robust |
| Conclusion | The Straub/Santella OXPHOS contradiction is **probably not resolvable from expression data at all** — it needs respirometry. Worth knowing before someone spends three years on another omics study |
| Cost | £0, one session, no licence |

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
| **LINCS / CMap** | ~1M transcriptional signatures of compound and genetic perturbations | ✅ Free. Query for compounds that reverse a lipedema signature. **Do this once we have a signature that survives controls** |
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
| **Adipose-on-chip / vascularised adipose tissue chips** | Published academic systems; commercial platforms (Emulate, Mimetas OrganoPlate, InSphero 3D InSight adipose) | **A vascularised adipose chip is the closest existing thing to a lipedema model.** It already couples adipocytes, endothelium and flow — the three elements of the stromal loop. Adopt, do not build |
| **Human adipose explant culture** | Standard protocol, no vendor needed | Nearest-term substitute for an animal ([14](14-modelling-and-testing-stack.md)) |
| **ASC/SVF from liposuction aspirate** | The discarded tissue in [15](15-what-i-need-from-you.md) | Free input to all of the above |

### 2c. What does **not** exist, anywhere

- **No animal model of lipedema.** Still true ([07](07-models-and-experimental-systems.md)).
- **No lipedema cell line.**
- **No lipedema-specific computational model** — other than the one now in this repo.
- **No whole-tissue paired-depot control cohort**, which is the gap that just refuted our own
  analysis.

---

## 3. The lesson from today that changes the modelling plan

I ran the depot-paired expression analysis, found what looked like a strong result, then tested it
against public control data and **it did not survive**: the depot effect in women *without* lipedema
correlates with the lipedema depot effect at **r = 0.929**, with 89% directional agreement
([full retraction](../analysis/depot-paired/README.md#-result-retracted--the-control-comparison-refutes-the-headline-finding)).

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
| **1** | **Get whole-tissue control paired-depot data.** Ask the groups who have it before paying for biopsies — GSE143448, GSE176020 and GSE224770 show this material exists in several labs | Free to ask | £0 → £400k only if refused |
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
