# Processed data

Every derived table produced by [`methods/`](../methods/) and [`tools/`](../tools/control-contrast/). Regenerate any of it by
running the corresponding script; nothing here is hand-edited.

| Directory | Contents | Produced by |
|---|---|---|
| [`depot-paired/`](depot-paired/) | Femoral-vs-abdominal differential expression (pre and post weight loss), the two control comparisons, and the candidate list that was later retired | [`methods/depot-paired`](../methods/depot-paired/) |
| [`depot-surfaceome/`](depot-surfaceome/) | The 109 depot markers concordant between the lipedema and control cohorts, a curated ECM/stromal target panel with both cohorts' statistics, the per-sample cell-type fractions estimated against the Emont adipose atlas, the composition-adjusted depot effects, the matrisome set-level tests, and the GTEx cross-tissue specificity audit | [`methods/depot-surfaceome`](../methods/depot-surfaceome/) |
| [`composition-test/`](composition-test/) | Correlations between each candidate gene and cell-composition markers — the table that retired the candidate list | [`methods/composition-test`](../methods/composition-test/) |
| [`methylation-body-site/`](methylation-body-site/) | Each published Santella 2026 site beside the normal gluteal-minus-abdominal difference, AKT1 values in five sets of fat samples, and the cell-mix and replication tests | [`methods/methylation-body-site`](../methods/methylation-body-site/) |
| [`whole-tissue-control/`](whole-tissue-control/) | Sample sheet, full gene table, pre-specified test results, follow-ups, and per-library blood and mouse-read levels for PRJNA940039 and PRJEB94074 | [`methods/whole-tissue-control`](../methods/whole-tissue-control/) |
| [`control-contrast/`](control-contrast/) | Every gene in six comparisons of lipedema with control women, each with its control value beside it, a verdict, sample checks and a one-page report | [`tools/control-contrast`](../tools/control-contrast/) |
| [`morgan-cross/`](morgan-cross/) | The Morgan 469 family genes with their depot-differential statistics | [`methods/morgan-cross`](../methods/morgan-cross/) |
| [`metabolic-model/`](metabolic-model/) | Reaction content, fluxes, subsystem summaries and the prediction audit, for both the superseded E-Flux model and the no-floor reconstruction | [`methods/metabolic-model`](../methods/metabolic-model/) |
| [`repurposing/`](repurposing/) | Every compound × phenotype score, per-signature detail, and the shortlist annotated with trial counts | [`methods/repurposing`](../methods/repurposing/) |
| [`sodium-handling/`](sodium-handling/) | The pre-specified sodium/osmotic/GAG gene panel with depot statistics at both timepoints and the control cohort's effect for each gene | [`methods/sodium-handling`](../methods/sodium-handling/) |
| [`thyroid/`](thyroid/) | Published thyroid prevalence per lipedema cohort with intervals, the two comparisons with counts, and the thyroid and hyaluronan gene panel | [`methods/thyroid`](../methods/thyroid/) |
| [`incretin-receptors/`](incretin-receptors/) | GLP-1 and GIP receptor RNA in lipedema and control fat, by fat cell type, and in 54 GTEx tissues | [`methods/incretin-receptors`](../methods/incretin-receptors/) |
| [`compression/`](compression/) | Symptoms and fat depth in the Herbst 2025 pump trial, pump against no pump, with intervals | [`methods/compression`](../methods/compression/) |
| [`conservative-coverage/`](conservative-coverage/) | How many of the 810 corpus records name each conservative therapy in their title — a lower bound, used only to show which therapies are absent entirely | [`methods/conservative-coverage`](../methods/conservative-coverage/) |
| [`diet-limb-response/`](diet-limb-response/) | Leg, arm, trunk and total changes with weight loss in women with and without lipedema, from published tables, with intervals on the differences | [`methods/diet-limb-response`](../methods/diet-limb-response/) |
| [`coverage-audit/`](coverage-audit/) | Per-topic corpus counts against citations in this repository's own prose, with the snapshot taken before chapters 18–20 were written | [`methods/coverage-audit`](../methods/coverage-audit/) |

## Reading these honestly

**Most of what is in here supports a negative result.** `candidate_lipedema_specific.csv`
is a list we retired; `flux_comparison.csv` holds predictions that did not survive
a better method; `lincs_ranked.csv` contains thousands of compounds of which a few
dozen pass the reproducibility filter and most of those are tool compounds. The
[findings](../findings/) pages say which numbers to trust and which not to. Please
read them before quoting a row.

Licensing: these are our own computed statistics, released under
[CC BY 4.0](../LICENSE). They are derived from GEO expression data, LINCS L1000,
Human-GEM (CC BY 4.0) and published trial tables, all attributed in the scripts
that produced them.
