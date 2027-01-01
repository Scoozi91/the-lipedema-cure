# API

Everything below is importable from `control_contrast`. Other modules are internal and may change between versions.
Version numbers follow [semantic versioning](https://semver.org): a change that could alter a number or a verdict is a new
minor version at least, and one that could break code that uses this is a new major version.

## `run(case, control=None, *, exclude=(), settings=Settings())`

Returns a [`DepotContrast`](#depotcontrast).

| Argument | Meaning |
|---|---|
| `case` | The dataset with the lipedema arm: a shipped identifier, a path to a `.toml` description, or a `Cohort` |
| `control` | The dataset with the control arm. Left out, the control arm of `case` is used |
| `exclude` | Subjects to leave out, for sensitivity analyses. Recorded in the result's name and summary |
| `settings` | Thresholds; see [`Settings`](../src/control_contrast/contrast.py) |

There is no function that returns the lipedema arm alone.

## `DepotContrast`

| Attribute | What it is |
|---|---|
| `table` | One row per gene testable in both arms, indexed by NCBI GeneID |
| `untestable` | Genes measured in the lipedema arm only: `symbol`, `reason` and `fix`, no values |
| `checks` | A list of `Check`: `check`, `state` (`ok`, `problem` or `not_checked`), `why`, `fix` |
| `libraries` | One row per library: depth, blood, positional and sex genes, `warnings` |
| `composition` | Estimated cell shares per library. Not cell counts |
| `imbalance` | Blood and recorded contaminants, lipedema against control. Empty across studies |
| `summary` | Counts, design, caveats and settings, ready for JSON |
| `gene(name)` | A `GeneResult` with `answer`, `verdict`, `why` and `fix`; `print` it to see both arms. Accepts a symbol, a former symbol, an Ensembl ID or a GeneID |
| `candidates()` | The rows of `table` whose verdict is `candidate` |

### Columns of `table`

Effects are in log2 units. A positive number means higher in the leg.

| Column | Meaning |
|---|---|
| `symbol` | NCBI symbol on 1 January 2027 |
| `lipedema_*` | Leg minus abdomen in women with lipedema |
| `control_*` | Leg minus abdomen in control women |
| `difference_*` | The first minus the second |
| `lipedema_adjusted_*`, `control_adjusted_*`, `difference_adjusted_*` | The same, allowing for cell composition. Empty when an arm is not whole tissue |
| `worst_leave_one_out_p` | The largest p of `difference` when any one woman is left out |
| `worst_contaminant_adjusted_fdr` | The largest FDR of `difference` after allowing for blood or a recorded contaminant |
| `answer` | `supported`, `not_supported` or `undecided`. Genes that are `not_checked` are in `untestable` |
| `verdict`, `failed_gates` | See [Methods](METHODS.md#verdicts) |

Each `*` stands for `log2FC`, `ci_low`, `ci_high` (95% interval), `p` and `fdr`.

## `available()`, `describe(dataset)`, `load(dataset)`

`available()` lists the shipped identifiers. `describe` returns a `Dataset`, which is the description and the sample sheet,
without downloading anything. `load` returns a `Cohort`, which is that plus the counts, by GeneID.

Downloads are kept in `~/.cache/control-contrast`, or in the folder named by the environment variable
`CONTROL_CONTRAST_CACHE`. Their checksums are verified on every load.

## Errors

All derive from `ControlContrastError`. The message says what was wrong, and `error.fix` what would put it right.

| Error | Raised when |
|---|---|
| `MissingControlError` | There is no control arm |
| `UnusableDatasetError` | The dataset is registered as unable to answer the question |
| `TooFewPairsError` | An arm has fewer than `min_pairs` women with both sites |
| `DepotLabelError` | Positional genes contradict the leg and abdomen labels in most of an arm |
| `DatasetError` | A description, sample sheet or count table is inconsistent, or a gene name is not recognised |
| `ChecksumError` | A file is not the one the published results were computed from |

## Command line

| Command | Does |
|---|---|
| `list` | The shipped datasets |
| `run CASE [CONTROL] [--exclude SUBJECT] [-o FOLDER]` | One comparison. With `-o`, writes the full tables |
| `gene GENE... [--case X] [--control Y]` | Genes in every shipped comparison, or in one |
| `validate DATASET` | Checks a dataset without comparing anything, and lists what is wrong or missing with the fix |
| `reproduce [-o FOLDER] [--check FOLDER]` | Every published comparison and printed number |
| `claims` | Only the printed numbers |
| `lint PATH [--evidence TABLE] [--allow TSV] [--skip FILE]` | Gene claims in Markdown that never mention controls: missing, undecided, or with no control value to check |

Exit status: 0 if all is well, 1 if something did not reproduce or a claim was flagged, 2 if the request was refused.
