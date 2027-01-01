# A working metabolic model of lipedema adipose tissue

> ## ⚠️ Superseded
>
> The E-Flux model described below needed a **hand-tuned floor** on its scale
> factor to stay solvable, and that floor sat directly on top of OXPHOS — the
> pathway in dispute. It has been rebuilt by model extraction, with no floor:
> **[NO-FLOOR-RESULTS.md](metabolic-model.md)**. **None of the eight predictions
> below survives.** This file is kept because the failure mode it documents is
> worth reading, not because its results stand.


**Status: built, running, and robustness-tested.** This is a genome-scale metabolic model of the
affected and spared adipose depots in lipedema, standing up in a plain cloud container, solving in
seconds, with no licensed software.

It exists to turn the field's second-biggest contradiction into something falsifiable:
**Straub 2025 reports OXPHOS *up* in lipedema; Santella 2026 reports OXPHOS, TCA and β-oxidation
*profoundly down* in late-stage disease** ([11 §11.2](../knowledge-base/11-open-questions-and-gaps.md#112-the-four-direct-contradictions)).
*(1 January 2027: [Santella's own gene table shows them up](whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought).)*

## What it is

| | |
|---|---|
| **Base model** | [Human-GEM](https://github.com/SysBioChalmers/Human-GEM) — 12,677 reactions, 8,349 metabolites, 2,859 genes, 142 subsystems |
| **Contextualisation** | E-Flux (Colijn et al. 2009): reaction flux bounds scaled by GPR-resolved transcript abundance (AND → min, OR → sum) |
| **Expression input** | GSE274137 — paired affected (femoral) and spared (abdominal) adipose from the same 9 lipedema patients, pre and post ~9% weight loss |
| **Objective** | Human-GEM's generic human biomass reaction |
| **Solver** | GLPK via COBRApy — free, and solves in ~3 s |
| **Runtime** | ~17 s to load, ~1 min per contextualised pFBA |

```bash
pip install cobra
git clone --depth 1 https://github.com/SysBioChalmers/Human-GEM.git
python3 -I build_depot_models.py      # the comparison
python3 -I robustness.py              # 3 floors x 2 timepoints
```

## The methodological trap it exposed first

Resolving a GPR's AND as a strict `min` is standard, and it is **brittle for multi-subunit
complexes**: one subunit that is silent — or simply missing from the count matrix — drives the whole
complex to zero. In this dataset that blocked cytochrome c oxidase outright and made the model
infeasible (objective = 0).

That matters, because **OXPHOS is the exact pathway in dispute.** Any flux analysis of lipedema that
does not handle this will silently mis-call the pathway the whole argument is about. The fix is a
floor on the scale factor so no reaction is hard-blocked by one absent subunit — and then a sweep
across the floor to prove the result does not depend on it. `floor_sensitivity.csv` records the
sweep.

## Results, and what survived

Predicted flux change in the **affected** depot relative to the **spared** depot of the same
patients, across 3 floors × 2 timepoints (`robustness.csv`):

| Subsystem | Pre (0.005 / 0.01 / 0.05) | Post (0.005 / 0.01 / 0.05) | Direction robust? |
|---|---|---|---|
| **Fatty acid biosynthesis** | +14.3 / +38.7 / +75.0 | +23.6 / +14.1 / +205.1 | ✅ **up, 6/6** |
| **ROS detoxification** | +11.8 / +33.7 / +12.5 | +29.8 / +25.0 / +15.2 | ✅ **up, 6/6** |
| **Glycolysis / gluconeogenesis** | +0.4 / +0.5 / +1.1 | +7.0 / +8.4 / +7.7 | ✅ **up, 6/6** (small) |
| Carnitine shuttle (cytosolic) | +2.9 / +118.7 / −0.2 | +23.6 / +77.3 / +0.4 | ❌ |
| **Fatty acid oxidation** | −94.8 / −94.1 / 0.0 | −51.7 / −26.0 / 0.0 | ❌ (0.0 = no flux carried) |
| **Oxidative phosphorylation** | −2.3 / −2.9 / −0.3 | −1.8 / −1.5 / +0.2 | ❌ (down 5/6, tiny) |
| TCA cycle | +25.4 / −8.8 / −1.8 | +14.4 / −17.4 / +12.5 | ❌ **sign flips** |
| Pentose phosphate pathway | −15.6 / 0.0 / 0.0 | −6.0 / 0.0 / 0.0 | ❌ |

**Three of eight predictions survived. Five did not.** Reported as such.

### What the robust part says

A coordinated shift toward **lipid storage rather than lipid oxidation, with elevated oxidative-stress
handling** — lipogenesis up, glycolysis up, ROS detoxification up. That is a coherent phenotype and
it is consistent with a depot that accumulates fat and holds it.

### What the non-robust part says, and this is the more useful finding

**The OXPHOS and TCA predictions are not robust.** OXPHOS is weakly down in 5 of 6 runs but by only
1.5–2.9%, and the TCA cycle flips sign. The strongest-looking result — fatty acid oxidation at −94% —
collapses to zero flux at the higher floor, which means "no change" only in the degenerate sense that
the pathway carried no flux at all.

**So the transcriptome of the affected depot does not strongly imply either side of the
Straub/Santella contradiction.** The honest conclusion is that **this contradiction is probably not
resolvable from expression data, by anyone**, and the field should stop trying. It needs direct
measurement: respirometry (Seahorse) on isolated mitochondria or permeabilised fibres, stable-isotope
flux, and tissue pO₂ — stage-stratified. That is a wet-lab answer, and the model's contribution is to
show that cheaply and in advance, rather than after someone spends three years on another omics
study.

## Honest limitations

1. **n = 9 patients, no control depot pairs.** Compare with the
   [refutation](depot-paired-expression.md#-result-retracted--confirmed-against-a-proper-control-cohort)
   of the companion expression analysis: without controls, a depot comparison recovers positional
   identity (r = 0.929 against control women). **The same caveat applies here and has not been
   discharged.** Running this model on control paired depots is the obvious next step and is blocked
   only by the absence of whole-tissue control data. *(Corrected 1 January 2027: such data exist, in
   PRJNA940039, but [with quality problems](whole-tissue-control.md#3-two-quality-problems-in-prjna940039).
   This superseded model has not been re-run on them.)*
2. **pFBA returns one optimal solution** among many. Flux sampling or flux-variability analysis
   would bound the uncertainty properly. Not yet done.
3. **E-Flux assumes transcript ∝ enzyme capacity**, which is wrong in detail — it ignores
   post-translational regulation, allostery and turnover.
4. **The generic biomass objective is not adipose-specific.** A tissue-specific objective
   (triglyceride storage, say) would be more defensible.
5. **Bulk tissue mixes adipocytes, stroma, endothelium and macrophages** in proportions that differ
   between depots, so some flux difference is composition rather than metabolism.
6. **Vitamin E metabolism reads +123,183%** in one run — a near-zero-denominator artefact. Ignore
   percentages where the baseline flux is near zero.

## What this proves about feasibility

The reason to show this in detail is not the result. It is that **a genome-scale metabolic model of
this disease was built, run, parameterised from public data, robustness-tested and partially
refuted, in a single session, in a container, for nothing.** The field has no computational model of
lipedema. There is no technical reason for that.

Files: `build_depot_models.py`, `robustness.py`, `flux_comparison.csv`,
`subsystem_summary.csv`, `floor_sensitivity.csv`, `robustness.csv`.
