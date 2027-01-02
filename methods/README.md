# Methods

Every script that produced anything in this repository. All of it runs on free
software: Python 3, GLPK and scipy's HiGHS. No commercial solver and no MATLAB.

## Conventions

Each script resolves paths the same way:

| Variable | Default | What it holds |
|---|---|---|
| `RAW_DIR` | `<repo>/raw` | Raw inputs, fetched by [`data-raw/fetch_geo.sh`](../data-raw/fetch_geo.sh). **Not in this repository** |
| `LINCS_DIR` | `<repo>/lincs` | LINCS L1000, fetched by [`data-raw/fetch_lincs.sh`](../data-raw/fetch_lincs.sh). ~25 GB, **not in this repository** |
| `OUT_DIR` | `<repo>/data-processed/<analysis>` | Derived tables |

Run scripts with `python3 -I` so that nothing is imported from the working
directory. Dependencies:

```bash
pip install numpy scipy pandas cobra h5py requests pypdf
```

> **Starting a new leg-versus-abdomen analysis?** Use [`tools/control-contrast/`](../tools/control-contrast/). It does
> this comparison with control women, with tests and pinned versions, and takes new datasets. The scripts below
> are the record of how each finding was first made.

## What is here

| Directory | What it does | Findings |
|---|---|---|
| [`depot-paired/`](depot-paired/) | Paired femoral-vs-abdominal differential expression in lipedema, **and the two control comparisons that refuted it** | [depot-paired-expression](../findings/depot-paired-expression.md), [control-tests](../findings/control-tests-and-retractions.md) |
| [`depot-surfaceome/`](depot-surfaceome/) | Asks whether any **reproducibly leg-enriched surface or matrix protein** exists, by inverting the control test: concordance between cohorts instead of residual. Then deconvolves the samples against the Emont adipose atlas and re-fits the depot model with composition as a covariate, tests the NABA matrisome sets at set level, and audits every survivor across the 54 GTEx tissues | [targeting-the-fibrotic-matrix](../findings/targeting-the-fibrotic-matrix.md) |
| [`composition-test/`](composition-test/) | Tests whether a candidate gene list is really a cell-composition shift | [control-tests](../findings/control-tests-and-retractions.md) |
| [`whole-tissue-control/`](whole-tissue-control/) | Tests the depot question against **control women in matched whole tissue** (PRJNA940039), from raw reads, with the tests fixed in advance; also checks for blood, mouse RNA, body site and overgrowth hotspots | [whole-tissue-control](../findings/whole-tissue-control.md) |
| [`methylation-body-site/`](methylation-body-site/) | Tests the Santella 2026 DNA-methylation signature against normal body-site differences, cell mix and ordinary fat | [methylation-body-site](../findings/methylation-body-site.md) |
| [`morgan-cross/`](morgan-cross/) | Crosses the Morgan 469-gene family list against depot-differential expression | [control-tests](../findings/control-tests-and-retractions.md) |
| [`lipleg-stage/`](lipleg-stage/) | Stage-stratified re-analysis of the LIPLEG randomised trial, from the published tables | [lipleg-by-stage](../findings/lipleg-by-stage.md) |
| [`metabolic-model/`](metabolic-model/) | Genome-scale metabolic models of both depots. Includes FASTCORE on HiGHS, written here because tINIT needs MATLAB and CORDA on GLPK would not finish | [metabolic-model](../findings/metabolic-model.md) |
| [`repurposing/`](repurposing/) | LINCS L1000 screen against the defensible phenotypes, with a cytotoxicity control | [drug-repurposing](../findings/drug-repurposing.md) |
| [`sodium-handling/`](sodium-handling/) | Tests a pre-specified 67-gene sodium-handling, osmotic-response and glycosaminoglycan panel in the paired depot contrast, joined to the control cohort | [the-sodium-observation](../findings/the-sodium-observation.md) |
| [`thyroid/`](thyroid/) | Confidence intervals on every published thyroid prevalence in lipedema, the comparisons with counts, and a thyroid and hyaluronan panel read from the depot contrast beside its controls. Needs no raw data | [thyroid-and-lipedema](../findings/thyroid-and-lipedema.md) |
| [`incretin-receptors/`](incretin-receptors/) | How much GLP-1 and GIP receptor RNA is in lipedema and control fat, by cell type, and across GTEx tissues. Needs no raw data, only the public GTEx API | [glp1-drugs-and-lipedema](../findings/glp1-drugs-and-lipedema.md) |
| [`compression/`](compression/) | Compares the two arms of the largest pneumatic-compression trial in lipedema, which its paper does not do, from the published means and SDs. Needs no raw data | [compression-therapy](../findings/compression-therapy.md) |
| [`conservative-coverage/`](conservative-coverage/) | Counts how much of the 810-record corpus names each conservative therapy in its title — the basis for the claim that some popular therapies are missing from PubMed titles (a PubMed-only count; it missed [a vibration thesis](../findings/whole-body-vibration.md)) | [why-current-treatments-help](../findings/why-current-treatments-help.md) |
| [`control-contrast/`](control-contrast/) | A check, not an analysis: flags any gene-level claim in the repository stated without the control contrast beside it. Runs on every pull request | [control-tests](../findings/control-tests-and-retractions.md) |
| [`diet-limb-response/`](diet-limb-response/) | Confidence intervals on how much lipedema legs shrink with weight loss beside other women's, from published tables, and two checks on the published diet evidence. Needs no raw data | [diet-in-lipedema](../findings/diet-in-lipedema.md) |
| [`coverage-audit/`](coverage-audit/) | Counts, for each topic, how many corpus records name it in their title and how many of those are cited anywhere in the prose — the audit that identified the gaps chapters 18–20 fill | [knowledge-base 18](../knowledge-base/18-musculoskeletal-and-physical-function.md), [19](../knowledge-base/19-related-adipose-disorders.md), [20](../knowledge-base/20-patient-experience-and-access.md) |
| [`bibliography/`](bibliography/) | Rebuilds `knowledge-base/bibliography.md` from the PMIDs cited across the knowledge base. Metadata never comes from memory | — |

## Order of operations

```bash
bash data-raw/fetch_geo.sh raw

# 1. The depot analysis, then the controls that refute it
python3 -I methods/depot-paired/depot_paired.py
python3 -I methods/depot-paired/annotate.py
python3 -I methods/depot-paired/control_comparison.py      # GSE193812, stem cells
python3 -I methods/depot-paired/control_comparison_v2.py   # GSE143448, adipocytes
python3 -I methods/composition-test/composition_confound.py
python3 -I methods/morgan-cross/cross_morgan.py
python3 -I methods/depot-surfaceome/depot_surface_targets.py   # reads only data-processed/
python3 -I methods/depot-surfaceome/build_reference.py         # streams GSE176171, ~738 MB
python3 -I methods/depot-surfaceome/deconvolve_and_adjust.py
python3 -I methods/depot-surfaceome/matrisome_set_test.py      # NABA sets, set-level
python3 -I methods/depot-surfaceome/gtex_specificity.py        # GTEx public API

# 2. The trial re-analysis (no raw data needed; numbers are from the paper)
python3 -I methods/lipleg-stage/stage_heterogeneity.py

# 3. The metabolic models
python3 -I methods/metabolic-model/rebuild_no_floor.py
python3 -I methods/metabolic-model/audit_predictions.py

# 4. The drug screen
bash data-raw/fetch_lincs.sh lincs
python3 -I methods/repurposing/lincs_query.py
python3 -I methods/repurposing/annotate_safety.py

# 5. Regenerate the bibliography
python3 -I methods/bibliography/build_bibliography.py
```

Steps 1, 2 and 4 take minutes. Step 3 needs Human-GEM; see
[`metabolic-model/`](metabolic-model/).

## Dead ends, kept on purpose

- **`metabolic-model/reconstruct_depot_models.py`** — the CORDA attempt. A single
  Human-GEM build had not finished after 29 minutes on GLPK and the analysis needed
  six. Kept so nobody repeats it.
- **`metabolic-model/build_depot_models.py`** — the original E-Flux model, with the
  hand-tuned floor. Superseded by `rebuild_no_floor.py`; kept because the parameter
  problem it documents is instructive.
- **`depot-paired/control_comparison.py`** — the first control test, against cultured
  stem cells. Superseded by `control_comparison_v2.py`, which uses isolated
  adipocytes and is the better comparison.
