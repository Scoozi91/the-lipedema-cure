# The control-contrast check

Twice in this project a result that did not survive the ten-woman control cohort
was left reading as live in the middle of a document, because the retraction had
been recorded only at the top of the file. A reader who lands mid-document — which
is how these files are usually read — would have taken it at face value.

This check looks for that specific error, repository-wide.

## What it does

For every gene symbol mentioned in a Markdown file, it looks the gene up in
[`data-processed/depot-paired/lipedema_vs_GSE143448_control.csv`](../../data-processed/depot-paired/lipedema_vs_GSE143448_control.csv),
the paired-depot contrast in ten women without lipedema
([GSE143448](../../data-raw/GSE143448-notes.md)). If the same contrast moves the
same way in those women — same direction, and either at least half the magnitude
or significant in them — then the gene is leg-fat biology rather than a lipedema
finding, and the section making the claim has to say so. A section that mentions
the controls, the retraction or the composition confound passes.

## Running it

```bash
python3 -I methods/control-contrast/check_control_contrast.py
```

It exits 0 when nothing is flagged and 1 otherwise, so it can gate a commit. Run
it after any edit that adds a gene-level claim.

## When it flags something

Read the line. If the claim really is about the affected depot, fix the document:
put the control number beside the claim, at the point the claim is made. If the
line is a reference to someone else's study, or an unrelated use of the letters
(`CPM` as counts-per-million, `JAK1` as a drug's target in the LINCS table), add
it to [`allowlist.tsv`](allowlist.tsv) with the reason. Do not allowlist a real
flag to get a clean run.

## What it cannot catch

- **Genes absent from the control dataset.** TRPV4 is the live example: no
  control value exists, so nothing can be compared. These are reported separately
  rather than passed silently.
- **Prose that names no gene.** "The estrogen engine is switched on in the
  affected depot" is caught only by a human; the section banner is what covers it.
- **Whether a control mention is accurate.** The check confirms the contrast is
  addressed, not that the numbers quoted are right.
- **Every other kind of mistake** — a misread effect size, a wrong citation, a
  misspelled collaborator's name. A clean run means no gene-level claim is missing
  its control contrast, and nothing more than that.

The deeper limitation is the dataset itself. GSE143448 is isolated adipocytes
while GSE274137 is whole tissue, so magnitudes are not strictly comparable and
the composition confound documented in
[the control tests](../../findings/control-tests-and-retractions.md#2-does-anything-survive-as-lipedema-specific-almost-certainly-not--and-i-can-show-why)
applies to anything that appears to survive. A matched whole-tissue control
cohort would replace this check with a real one. *(One has since been found:
[PRJNA940039](../../findings/whole-tissue-control.md), six paired control women. Its full gene table is
in [`data-processed/whole-tissue-control/gene_table.csv`](../../data-processed/whole-tissue-control/gene_table.csv);
this check does not use it yet.)*
