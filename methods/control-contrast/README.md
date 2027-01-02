# The control-contrast check

Twice in this project a result that did not survive the ten-woman control cohort
was left reading as live in the middle of a document, because the retraction had
been recorded only at the top of the file. A reader who lands mid-document, which
is how these files are usually read, would have taken it at face value.

This check looks for that specific error, repository-wide.

> **Looking for the analysis itself?** The tool that compares a lipedema dataset with control women
> is [`tools/control-contrast/`](../../tools/control-contrast/). This page is about checking our *text*.

## What it does

For every gene symbol mentioned in a Markdown file, it looks the gene up in every control comparison this
repository has published: the [original ten-woman one](../../data-processed/depot-paired/lipedema_vs_GSE143448_control.csv)
and those in [`data-processed/control-contrast/`](../../data-processed/control-contrast/), which cover four sets of
women without a lipedema diagnosis. If any of them shows the same
leg-versus-abdomen difference in control women (same direction, and either more than half the
size or significant in them), then the section making the claim has to say so. A section that mentions
the controls, the retraction or the composition confound passes.

Every claim that does not say so falls into one of three lists, each entry with the reason and how to fix it:

| List | Meaning | Fails the check? |
|---|---|---|
| Control result missing | Controls show the same difference, and the section does not say so | Yes |
| Undecided | Significant in lipedema and not in controls, which does not show that the groups differ | No |
| Could not be checked | No comparison here has a control value for the gene | No |

## Running it

```bash
python3 -I methods/control-contrast/check_control_contrast.py
```

It needs nothing installed. It exits 1 when the first list has anything in it and 0 otherwise, and runs on every pull request. Run
it after any edit that adds a gene-level claim. The rules are in
[`prose.py`](../../tools/control-contrast/src/control_contrast/prose.py) and are
[tested](../../tools/control-contrast/tests/test_prose.py) on the passages that prompted them.

## When it flags something

Read the line. If the claim really is about the affected depot, fix the document:
put the control number beside the claim, at the point the claim is made. If the
line is a reference to someone else's study, or an unrelated use of the letters
(`CPM` as counts-per-million, `JAK1` as a drug's target in the LINCS table), add
it to [`allowlist.tsv`](allowlist.tsv) with the reason. Do not allowlist a real
flag to get a clean run.

## What it cannot catch

- **Prose that names no gene.** "The estrogen engine is switched on in the
  affected depot" is caught only by a human; the section banner is what covers it.
- **Whether a control mention is accurate.** The check confirms the contrast is
  addressed, not that the numbers quoted are right.
- **Every other kind of mistake**: a misread effect size, a wrong citation, a
  misspelled collaborator's name. A clean run means no gene-level claim is missing
  its control contrast, and nothing more than that.
