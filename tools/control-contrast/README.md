# control-contrast

**Compares leg fat with abdominal fat in women with lipedema, and never shows the result without the same comparison in
women without it.**

Leg fat and belly fat are different tissues in everyone. Measure only women with lipedema, and hundreds of genes will
differ between leg and abdomen; nearly all of that is normal anatomy. This repository
[made that mistake itself](../../findings/control-tests-and-retractions.md) and announced a finding that turned out to
be ordinary leg fat. This package exists so that the next analysis cannot.

It is Python, free to use and change ([MIT](../../LICENSE-CODE)), and needs no data of your own. It has not been peer
reviewed. It is for research and says nothing about any person's diagnosis or treatment.

## Run it

You need git, an internet connection and either [uv](https://docs.astral.sh/uv/getting-started/installation/) or Python
3.12 or newer. The first run downloads about 11 MB of public data.

```bash
git clone https://github.com/Scoozi91/the-lipedema-cure.git
cd the-lipedema-cure
tools/control-contrast/run.sh
```

That one command installs exact versions of everything, recomputes every output from the public data, compares them with
the [published copies](../../data-processed/control-contrast/), and recomputes 126 numbers printed in this
repository's pages. It takes about a minute on an ordinary computer, plus the downloads. It ends with a line for each of the two checks, and exits with an error if anything
differs.

On Windows, or anywhere with uv:

```bash
uv run --project tools/control-contrast --locked --no-dev control-contrast reproduce --check data-processed/control-contrast
```

## What it finds in the public data

| Lipedema arm | Control arm | Women | Genes tested | Agreement with controls, r | Same direction | Genes whose difference passes FDR | Candidates | Checks: fine / problem / could not be done |
|---|---|---|---|---|---|---|---|---|
| PRJNA940039 | PRJNA940039 (whole adipose tissue) | 9 v 6 | 18,653 | 0.83 | 93% | 0 | 0 | 11 / 6 / 3 |
| PRJNA940039 | GSE306796 (whole adipose tissue) | 9 v 8 | 14,244 | 0.74 | 88% | 50 | 0 | 9 / 5 / 6 |
| GSE274137 | GSE306796 (whole adipose tissue) | 9 v 8 | 14,021 | 0.83 | 92% | 4 | 0 | 10 / 4 / 6 |
| GSE274137 | PRJNA940039 (whole adipose tissue) | 9 v 6 | 14,275 | 0.72 | 79% | 14 | 0 | 10 / 5 / 5 |
| GSE274137 | GSE143448 (isolated fat cells) | 9 v 10 | 14,203 | 0.87 | 95% | 1 | 0 | 7 / 6 / 7 |
| GSE274137 | GSE193812 (cultured adipose stem cells) | 9 v 4 | 14,002 | 0.90 | 95% | 0 | 0 | 6 / 7 / 7 |

"Agreement" is over the genes that differ between leg and abdomen in lipedema: how closely the control women's differences
follow them, and how many go the same way. **No gene passes in any comparison.** That does not show that lipedema has no
effect on these genes: see [limits](#what-it-cannot-do).

Only the first row compares women from one study. In the others, study and diagnosis cannot be told apart, so the package
will not call any gene a candidate whatever the numbers say.

## Use it

```bash
cd tools/control-contrast
uv run control-contrast list                          # the datasets, and why two are unusable
uv run control-contrast gene CYP19A1                  # one gene in every comparison
uv run control-contrast run GSE274137 GSE306796       # lipedema arm, control arm
uv run control-contrast run GSE274137                 # refused: no control women
uv run control-contrast validate mydata.toml          # check a dataset of your own
```

```
CYP19A1 (GeneID 1588), GSE274137 lipedema v GSE306796 control
  leg - abdomen, lipedema +1.17 log2  (95% CI +0.92 to +1.41, p = 3.6e-07)
  leg - abdomen, control  +1.03 log2  (95% CI +0.66 to +1.40, p = 9.9e-05)
  difference between them +0.14 log2  (95% CI -0.30 to +0.57, p = 0.51)
    composition-adjusted  +0.12 log2  (95% CI -0.37 to +0.61, p = 0.61)
  NOT SUPPORTED (in_controls_too)
  Why: Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05).
```

From Python:

```python
import control_contrast as cc

result = cc.run("PRJNA940039")                        # both arms from one study
result = cc.run("GSE274137", control="GSE306796")     # arms from two studies
result = cc.run("mydata.toml")                        # your own

print(result.gene("CYP19A1"))       # symbol, former symbol, Ensembl ID or GeneID
result.table                        # every gene testable in both arms, a pandas DataFrame
result.untestable                   # genes with no control value, named without their lipedema value
result.candidates()                 # genes that passed everything; empty for all shipped data
result.checks                       # what was fine, wrong, or impossible to check; why; what would fix it
result.libraries                    # depth, blood, label checks and warnings for each sample
result.summary                      # everything in the report, as a dictionary
```

To use it in another project:

```bash
pip install "git+https://github.com/Scoozi91/the-lipedema-cure.git#subdirectory=tools/control-contrast"
```

- **[Adding a dataset](docs/ADDING-A-DATASET.md)**: two small text files, no code.
- **[Methods](docs/METHODS.md)**: every step, threshold, verdict and gate, and how each is tested.
- **[API](docs/API.md)**: functions, result columns and errors.
- **[Published outputs](../../data-processed/control-contrast/)**: the full tables.

## What it does

1. Downloads public count tables and checks that they have not changed.
2. Checks the samples: do position-marking genes agree with the "leg" and "abdomen" labels? Is a library shallow, bloody or
   contaminated?
3. Computes three things for every gene: the leg-minus-abdomen difference in lipedema, the same in controls, and the
   difference between those two, which is the only one that bears on lipedema.
4. Repeats that after allowing for cell composition, because a leg sample with more immune cells will seem to have
   "raised" every immune gene.
5. Gives each gene a verdict. To be a `candidate`, a gene must differ between the groups after correction for the number of
   genes tested, in women from one study and in one kind of material, and go on differing once composition and contamination
   are allowed for and when any one woman is left out.

It **refuses** to run without control women, with fewer than three paired women in an arm, on counts that have already been
normalised, on leg and abdomen labels that look swapped, or on a downloaded file that is not the one the results came from.
For a gene that cannot be measured in the controls, it names the gene and withholds the lipedema number.

## Nothing missing is passed over in silence

Every check ends in one of three states, and they are never merged:

| State | Meaning |
|---|---|
| Checked, fine | It was looked at and nothing is wrong |
| Checked, problem found | It was looked at and something is wrong |
| Could not be checked | The information is missing, or the comparison is impossible |

Anything but the first says **why**, in plain words, and **what would fix it**. The checks cover control women and whether
anyone examined them for lipedema, matching on age and BMI, sampling site, material, number of women, women with only one
site, sample labels, depth, sex, blood and other contamination, cell composition, and genes with no control value. A
report with anything outstanding is headed `INCOMPLETE`. All the shipped comparisons are.

Genes work the same way. Each is `supported`, `not supported`, `undecided` or `not checked`. A gene with no control value is
never counted as having been cleared:

```
TRPV4 (GeneID 59341), GSE274137 lipedema v GSE143448 control
  COULD NOT BE CHECKED
  Why: Too little of it was found in the control samples to compare. The lipedema value is withheld.
  To settle it: Look it up against another control dataset, or sequence controls more deeply.
```

The same holds for a dataset that cannot be used, a comparison that cannot run, a printed number that cannot be
recomputed, and a claim in text that has no control value.

## What it cannot do

**It cannot make a conclusion correct.** These are different claims, and only the first can be checked by a computer:

| | Can it be verified? |
|---|---|
| *This package computes what it says it computes, and the published numbers come out of the public data* | **Yes.** Run it. The statistics are tested against the standard R packages, and every published output is regenerated on Linux, macOS and Windows for each change |
| *Its conclusions about lipedema are true* | **No.** That depends on who was sampled, how they were diagnosed, how the tissue was handled, and on there being enough women. No software can check those |

In particular:

- **It cannot show that lipedema has no effect.** The one single-study comparison has 9 women with lipedema and 6 without.
  The 95% interval for a typical gene reaches about 0.45 log2 either side of the estimate, and a search of every gene would
  usually miss a difference smaller than about 2.5-fold.
  "No candidate" means none was detected.
- **It cannot know whether the control women were free of lipedema.** Only PRJNA940039 records its controls as controls in a
  lipedema study. The records of GSE306796, GSE143448 and GSE193812 do not say that anyone looked. Lipedema often goes
  undiagnosed, and an undiagnosed woman among the controls would hide real differences.
- **It cannot judge a gene that is active only in lipedema.** A gene barely found in the control women has no control number, so it
  is withheld, even if the reason is that lipedema switched it on. Such genes are listed in `untestable.csv`.
- **It cannot tell cause from consequence**, or say anything about protein, pain, swelling or treatment. It reads RNA.
- **It cannot detect a wrong public record** unless the error shows in the genes it checks.

## Known limitations

- **The best dataset is flawed.** In PRJNA940039 the control samples contain far more blood, and the lipedema thigh samples
  contain mouse liver RNA. The package measures both, allows for them and prints them in the report, but it cannot undo
  them. It also lacks the women's age, BMI and disease stage.
- **Composition is estimated, not measured.** The absolute shares are not trustworthy: choosing the marker genes another
  reasonable way moved the average fat-cell share from 26% to 56%. The package uses only each woman's change between her
  two sites, which is steadier. Never quote the shares as cell counts.
- **Three of the four control sets are not ideal.** GSE143448 is isolated fat cells and GSE193812 is cultured stem cells. GSE306796
  is whole tissue, but from another laboratory and with no linked paper as of 1 January 2027.
- **The leg site is not the same everywhere**: femoral, gluteofemoral, thigh or anterior thigh.
- **P-values across two studies are approximate**, for the reason given in [Methods](docs/METHODS.md#choices-that-could-reasonably-have-been-different).
- **A test suite shows the absence of the errors it looks for, not of all errors.** Nobody outside this project has
  reviewed the code yet.
- **The tables can still be misused.** Nothing stops someone from copying the lipedema column and leaving the control
  column behind.
- **`lint` is a blunt tool.** It finds gene claims in text that never mention controls. It accepts any mention of controls,
  right or wrong, and cannot see a claim that names no gene.

## The errors it was built from

Each of these was made, or nearly made, in this repository, and each is now a
[test](tests/test_past_mistakes.py) on the real data:

| What happened | What stops it now |
|---|---|
| Aromatase and other genes announced as switched on in lipedema, from nine women and no controls | No control arm, no result |
| Genes called lipedema-specific because p was small in lipedema and large in controls | The two groups are compared directly; such genes are `not_established` |
| Genes that only tracked the number of immune cells | The composition gate |
| 26 genes that passed only after adjustment | Adjustment can remove a candidate, never create one |
| Mouse liver genes that looked raised in lipedema thigh fat | Recorded contaminants are tested, and have a gate |
| A dataset whose "leg" samples were abdomen and breast | Registered as unusable, with the reason |
| Women paired by a numbering that disagreed between files | Pairing by archive accession, then checked with positional genes |
| More than 600 extra copies of genes, such as HLA-A, counted as if they were separate genes | Reads are counted by NCBI gene number, never by name |
| Shallow libraries nobody had noticed | Flagged in every report |
| A gene discussed with no control value | `untestable`, with the value withheld |
| A claim retracted at the top of a page but left standing in the middle | The `lint` command, tested on those passages |

A review before release found four more, in this package itself. They are
[tests](tests/test_review_findings.py) too:

| What happened | What stops it now |
|---|---|
| In a single study, lipedema samples alone could carry a gene past the filter, so 834 genes were tested with almost no control reading | The control women must supply their own reading, or the gene is withheld |
| With the blood genes missing from the table, blood was reported as fine | `Could not be checked`, and no gene can be a candidate |
| A sample with both male and female genes passed the sex check | Any sample with male genes is named, and one with neither is `could not be checked` |
| The smallest difference the data could show was put at 2.2-fold | It is worked out with the exact distribution: about 2.5-fold |

## Citing it

Cite this repository ([CITATION.cff](../../CITATION.cff)) with the version and the commit you used, **and the studies whose
data you used**. `control-contrast list` names them, and each one's citation is in its
[description](src/control_contrast/registry/).

Found an error? [Open an issue](https://github.com/Scoozi91/the-lipedema-cure/issues). That is the most useful thing you
can send.
