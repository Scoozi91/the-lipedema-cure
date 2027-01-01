# Rebuilding the metabolic model without the hand-tuned floor

**Result: none of the eight E-Flux predictions survives — including all three that
survived the floor sweep. The two depots' metabolic networks, as their own
transcriptomes define them, are 96% identical. The earlier flux differences were
produced by the bound-scaling step, not by the biology.**

## Why this was redone

`build_depot_models.py` used **E-Flux**: scale every reaction's flux bounds by a
GPR-resolved expression score, resolving AND as `min`. One silent subunit then
zeroes an entire enzyme complex. In this dataset that hard-blocked cytochrome c
oxidase and made the model infeasible, so a **floor** was added to the scale
factor and swept across two orders of magnitude to show the answer did not depend
on the exact value. The sweep was honest, but a hand-tuned numerical patch was
sitting directly on top of OXPHOS — the one pathway actually in dispute between
Straub (OXPHOS up) and Santella (OXPHOS down). It had to go.

## What replaced it

**Model extraction instead of bound scaling.** Expression decides which reactions
enter a **core set**; FASTCORE (Vlassis, Pacheco, Sauter, *PLoS Comput Biol*
2014) then finds the smallest flux-consistent network containing that core. A
reaction whose subunits are not all expressed is simply absent from the core — it
can still be pulled in if the network needs it. **Nothing is hard-blocked, so
nothing needs a floor.** In place of the floor sweep, the expression cut-point
that defines the core is swept (CPM ≥ 50 / 10 / 2).

### This is not tINIT, and here is why

tINIT/ftINIT is the method the field trusts and the one Human-GEM ships with. We
cannot run it here and did not. It is a mixed-integer program with one binary per
reaction — ~12,700 for Human-GEM — implemented in MATLAB inside RAVEN. This
container has GLPK and scipy, no MATLAB and no commercial MILP solver, and the
Python port that implements tINIT (`troppo`) pins pandas 1.3.5 and will not build
on this Python. **CORDA**, an LP-only published alternative, was tried first: a
single Human-GEM build had not finished after **29 minutes** on GLPK, and the
analysis needs six. FASTCORE is LP-only by construction; reimplemented on scipy's
**HiGHS** backend it solves the same LPs in **1.8 seconds** instead of minutes,
and a full extraction takes **15 seconds**. Getting the tINIT answer specifically
needs MATLAB and Gurobi. That is a real gap, not a solved problem.

## What came out

| Core threshold | Femoral | Abdominal | Shared | Femoral-only | Abdominal-only | Jaccard |
|---|---|---|---|---|---|---|
| CPM ≥ 50 (strict) | 5,118 | 5,054 | 4,824 | 294 | 230 | **0.902** |
| CPM ≥ 10 (default) | 6,302 | 6,270 | 6,130 | 172 | 140 | **0.952** |
| CPM ≥ 2 (loose) | 7,303 | 7,136 | 7,075 | 228 | 61 | **0.961** |

Human-GEM has 12,677 reactions, of which **9,462 are flux-consistent** in the
default medium.

### The audit

| E-Flux prediction | Direction claimed | Survived the floor sweep? | Survives now? |
|---|---|---|---|
| Fatty acid biosynthesis | up | ✅ | ❌ |
| Glycolysis / gluconeogenesis | up | ✅ | ❌ |
| ROS detoxification | up | ✅ | ❌ |
| Fatty acid oxidation | down | ❌ | ❌ |
| Oxidative phosphorylation | down | ❌ | ❌ |
| TCA cycle | down | ❌ | ❌ |
| Carnitine shuttle | down | ❌ | ❌ |
| Pentose phosphate pathway | up | ❌ | ❌ |

**Zero of eight.** Not one of **the eight predicted subsystems** is over-represented
among the reactions that only one depot's transcriptome supports, at any threshold,
at anything approaching significance — the smallest *p* across the eight is 0.19.
Other subsystems do clear *p* < 0.05 in `nofloor_structural_enrichment.csv`: at the
strict threshold, bile acid biosynthesis (20 femoral-only vs 1 abdominal-only,
OR 16.7, *p* = 1.4×10⁻⁴), vitamin E metabolism (0 vs 12, *p* = 4.3×10⁻⁵),
transport (*p* = 7.9×10⁻⁴), exchange/demand and arachidonic acid metabolism; at the
loose threshold, transport, tyrosine and glycerophospholipid metabolism. **None of
these is interpreted as biology** — they do not hold across thresholds, they were
not predicted, and the transport row below shows how FASTCORE produces them. They
are listed so that "zero of eight" is not read as "nothing came up significant". The flux contrasts at the loose threshold are
negligible: glycolysis log2FC **+0.028**, OXPHOS **+0.010**, TCA **−0.093**.
Biomass flux comes out **identical to thirteen decimal places** in both depots
(89.12458667755466 vs 89.12458667755476).

Fatty acid biosynthesis shows log2FC −28, which looks dramatic and is not: it is a
degenerate ratio where one side is numerically zero in the chosen pFBA optimum.
Reported rather than hidden, but it carries no information.

### The one real structural difference, and why it is probably not biology

At the loose threshold, **transport reactions** are over-represented among
femoral-only reactions: 169 vs 33, odds ratio 2.43, **p = 0.0043**. This is
almost certainly an artefact of the algorithm, not a finding. FASTCORE pulls in
whatever transport steps are needed to connect core reactions into a functional
network, so a core set that is slightly larger on one side drags in more
transport. Nothing downstream should be built on it.

**Estrogen metabolism** appears with 6 femoral-only reactions and 0 abdominal-only
— but p = 0.35, and the depot-estrogen story was already refuted against ten
control women ([control test](control-tests-and-retractions.md)). It is
noted because it would be dishonest to report only the significant row, not
because it means anything.

## A limitation worth stating plainly

**At the strict and default thresholds, the extracted network cannot sustain
biomass flux at all** (biomass = 0; only the loose threshold gives a functional
model). Thresholding expression strictly produces a network that is not a viable
cell. That is not a bug in this pipeline — it is a general limitation of
expression-only contextualisation, and it is the same brittleness that forced the
floor in the first place, surfacing in a different place. Anyone reading a
published expression-contextualised tissue model should ask whether it was checked.

## What this means for the OXPHOS question

[Chapter 11](../knowledge-base/11-open-questions-and-gaps.md) records a direct contradiction:
Straub reports OXPHOS up in lipedema, Santella reports OXPHOS, TCA and
β-oxidation profoundly down. The E-Flux model, with its floor, leaned "down" but
not robustly. **The no-floor model says the transcriptomes do not distinguish the
depots on OXPHOS at all** (log2FC +0.010).

The earlier conclusion was that the contradiction "is probably not resolvable from
expression data." This strengthens it: **it is not resolvable from expression data.**
Settling it needs respirometry — Seahorse or Oroboros on paired depot biopsies —
not another re-analysis.

> **Added 1 January 2027.** The contradiction itself is doubtful. Santella's abstract says
> down, but its own gene table and public reads show OXPHOS genes higher in lipedema, and its
> controls were breast and abdominal fat against arm and leg lipedema fat
> ([details](whole-tissue-control.md#4-the-oxphos-contradiction-is-not-what-we-thought)).

## Honest limitations

- The flux-consistency step is an **approximation** of fastcc (see
  `fastcore.consistent_set`). It can under-count consistent reactions, never
  over-count, so no reaction is wrongly called consistent.
- The medium is Human-GEM's default with all 1,654 exchanges open to uptake. That
  is permissive, but it is the same medium the E-Flux run used, so the comparison
  is like-for-like. **Absolute fluxes mean nothing here**; only the contrast was
  interpreted.
- Both depots come from the **same nine women** (GSE274137, pre-treatment), so the
  contrast is within-subject — and therefore, as the control test established, a
  femoral-vs-abdominal difference is **not** by itself a lipedema difference.
- pFBA returns one arbitrary optimum. With networks 96% identical, pFBA cannot
  resolve a difference even if one existed; the **structural** comparison, not the
  flux comparison, is the primary readout here.

## Files

| File | What it is |
|---|---|
| `fastcore.py` | FASTCORE, LP7/LP9 and the consistency pass, on scipy/HiGHS |
| `rebuild_no_floor.py` | Builds both depot models by extraction, no floor |
| `audit_predictions.py` | Scores the eight predictions, structural + flux |
| `reconstruct_depot_models.py` | The CORDA attempt, kept so the dead end is documented |
| `nofloor_content.csv` | Every reaction, per threshold, per depot |
| `nofloor_flux.csv` | pFBA fluxes where the model is functional |
| `nofloor_structural_enrichment.csv` | Fisher test per subsystem per threshold |
| `prediction_audit.csv` | The table above, generated |

Reproduce: `python3 -I rebuild_no_floor.py && python3 -I audit_predictions.py`
