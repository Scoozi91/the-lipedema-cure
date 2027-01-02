# Adding a dataset

You write two small text files and no code. The same steps work for a dataset you keep to yourself and for
one you want to contribute.

## What the data must have

| Needed | Why |
|---|---|
| Women sampled at **both** a leg site and the abdomen | The package compares each woman with herself |
| At least 3 such women in an arm | Below that it refuses. Three is a floor for arithmetic, not a recommendation |
| **Raw counts**, not TPM, FPKM, CPM or logged values | It normalises the counts itself |
| One library per woman and site | Sum technical replicates first. If she was sampled more than once, for example before and after treatment, choose one time point |

A dataset with lipedema women only, or control women only, is welcome. It can be one side of a comparison.

## 1. Copy the template

Copy the two files in [`docs/template/`](template/) and put them in a folder with your count table.

The **sample sheet** has one row per library:

| Column | Allowed values |
|---|---|
| `library` | The column name in the count table, exactly |
| `subject` | Any label; the same for both of a woman's samples |
| `arm` | `lipedema` or `control` |
| `depot` | `leg` or `abdomen` |
| `age`, `bmi` | Optional, and worth having: used to check that the groups are matched. Leave unknown values empty |
| anything else | Kept and ignored, unless you name it in `covariates` |

List only the libraries to be used. Others in the count table are ignored.

The **description** (`.toml`):

| Field | Meaning |
|---|---|
| `id`, `title`, `citation`, `url` | What it is and where it came from |
| `material` | `whole_tissue`, `isolated_adipocytes` or `cultured_stem_cells`. Arms made of different materials are never allowed to produce a candidate |
| `leg_site` | The site in the source's own words, such as `femoral` |
| `control_basis` | `diagnosis` if the source records the women as controls in a lipedema study; `not_recorded` if it never says whether they were examined for lipedema; `none` if there is no control arm |
| `gene_id` | `entrez`, `ensembl` (version suffixes are fine) or `symbol`. Prefer the first two |
| `samples` | File name of the sample sheet |
| `covariates` | Optional. Sample-sheet columns holding an amount of contamination in each library, zero or more. They are used on the scale log2(x + 1), and only when both arms have the same column |
| `caveats` | Printed in every report that uses the dataset |
| `[[file]]` | `path` (relative to the description) or `url` with its `sha256`. Repeat the block if the counts are split over several files. `prefix` is put before that file's column names, for when two files reuse the same ones |
| `unusable` | Instead of counts: why this dataset cannot answer the question. Loading it then gives that reason |
| `fix` | Required with `unusable`: what would make it usable |

## 2. Check it

```bash
uv run --project tools/control-contrast control-contrast validate path/to/MYDATA.toml
```

This stops with an explanation if the counts are not raw counts, a woman is in both arms, a library is missing,
the gene identifiers are of another kind, or the positional genes say the leg and abdomen labels are swapped.
It then lists every check as fine, a problem, or not possible, each with the reason and the fix. None of those stops
you, but every report that uses the dataset will repeat them.

What it **cannot** check is whether the record you copied is true. One public dataset calls abdominal and breast
samples "leg" in its sample records, and only the paper's table shows it. Before you trust a dataset:

- Read the paper's methods and its table of participants, not just the archive's sample list.
- Check the numbering of women in the paper's spreadsheets against the archive's. In GSE143448 they disagree
  for six women.
- Ask how the controls were recruited, and whether anyone looked for lipedema.

## 3. Run it

```bash
# Both arms in your dataset
uv run --project tools/control-contrast control-contrast run path/to/MYDATA.toml -o results

# Your lipedema arm against a shipped control arm, or the other way round
uv run --project tools/control-contrast control-contrast run path/to/MYDATA.toml GSE306796 -o results
uv run --project tools/control-contrast control-contrast run GSE274137 path/to/MYDATA.toml -o results
```

## 4. Contribute it

1. Put the two files in `src/control_contrast/registry/`, named after the accession. Public counts should be a `url`
   and `sha256`, not a copy.
2. Add the comparison to `COMPARISONS` in `src/control_contrast/cli.py`.
3. Run `run.sh -o data-processed/control-contrast` from the repository root to regenerate the published outputs, and
   commit them.
4. In the pull request, say what you read to establish the sampling sites and the status of the controls.

A dataset that turns out to be unusable is worth contributing too, with `unusable` filled in. It saves the next person
the time.
