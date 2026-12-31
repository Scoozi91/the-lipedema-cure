# Knowledge base

Twenty-one referenced chapters covering everything published on lipedema, with every
claim carrying an evidence-strength tag (explained in the
[root README](../README.md#how-to-read-the-evidence-markers)).

Read [00](00-method-and-corpus.md) first if you want to know how the corpus was
built and what the tags mean.

| Chapter | Covers |
|---|---|
| [00 — Method and corpus](00-method-and-corpus.md) | How this was built, search strategy, evidence grading |
| [01 — Definition, diagnosis, staging](01-definition-diagnosis-staging.md) | Delphi consensus, national guidelines, criteria disputes, imaging |
| [02 — Epidemiology](02-epidemiology.md) | Prevalence, onset, the 19.9-year diagnostic delay, male cases |
| [03 — Pathophysiology](03-pathophysiology.md) | Adipose biology, immune, vascular and lymphatic, matrix and sodium, pain |
| [04 — Genetics](04-genetics.md) | AKR1C1/AKR1C2, gene panels, GWAS loci, family studies, somatic and epigenetic |
| [05 — Hormones](05-hormones.md) | Estrogen receptor imbalance, intracrine steroidogenesis, the three onset windows |
| [06 — Comorbidities and metabolic phenotype](06-comorbidities-and-metabolic-phenotype.md) | The "metabolically favourable obesity" paradox, hypermobility, VTE |
| [07 — Models and experimental systems](07-models-and-experimental-systems.md) | What exists, and the absent animal model |
| [08 — Biomarkers](08-biomarkers.md) | Every candidate tested, with direction and reproducibility |
| [09 — Treatments](09-treatments.md) | Conservative, compression, diet, devices, surgery, drugs — with effect sizes, **including LIPLEG by stage** |
| [10 — Clinical trials](10-clinical-trials.md) | All 93 registered studies, analysed |
| [11 — Open questions and gaps](11-open-questions-and-gaps.md) | **The four live contradictions, and what would settle each** |
| [12 — Cure strategy](12-cure-strategy.md) | A staged research programme derived from the gaps |
| **[13 — Three routes to a cure](13-three-routes-to-a-cure.md)** | **Three distinct bets, each with its falsifying experiment, cost and timeline** |
| [14 — Modelling and testing stack](14-modelling-and-testing-stack.md) | What can be tested in silico now, and how to validate without an animal model |
| [15 — What would unblock this](15-what-i-need-from-you.md) | The specific files, datasets and introductions that are still missing |
| [16 — Models: build or adopt](16-models-to-build-or-adopt.md) | Off-the-shelf systems, and the 2026 review that maps the whole in vitro landscape |
| **[17 — What the experiment costs](17-what-the-experiment-costs.md)** | **The spheroid protocol at real catalogue prices, and what the three routes cost someone with no lab** |
| **[18 — Musculoskeletal burden and physical function](18-musculoskeletal-and-physical-function.md)** | Strength, sarcopenia, balance and gait, tendons and joints — and how extra-adipose pain contaminates the field's primary endpoint |
| **[19 — The rare adipose disorder family](19-related-adipose-disorders.md)** | Dercum's disease, multiple symmetric lipomatosis and the rest — the one member with a known cause, and what that cause rules in and out for lipedema |
| **[20 — What patients report](20-patient-experience-and-access.md)** | The qualitative and psychosocial literature, stigma, access, and the only cost data that exists |
| [Bibliography](bibliography.md) | Full citations. **Generated — do not hand-edit** |

The bibliography is rebuilt from the corpus by
[`methods/bibliography/build_bibliography.py`](../methods/bibliography/build_bibliography.py);
metadata never comes from memory.

## How chapters 18–20 were chosen

They are not new topics picked by taste. Each was identified by a coverage audit
of this knowledge base against its own corpus —
[`methods/coverage-audit/topic_coverage.py`](../methods/coverage-audit/topic_coverage.py)
— which counts, for each topic, how many corpus records name it in the title and
how many of those records are cited anywhere in the prose. Several topics that
looked thin from the outside (genetics, hormones, the pain mechanism, imaging,
hypermobility) turned out to be well covered and were left alone. The three
chapters above are the areas that were both substantially uncovered and large
enough to be worth writing.

