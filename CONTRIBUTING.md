# Corrections and contributions

**The most valuable thing you can send this repository is evidence that something
in it is wrong.** Three of its original findings have already been retracted by its
own follow-up analyses, and those pages are kept in full rather than deleted. That
is the standard here.

## If you think a claim is wrong

Open an issue. Please include:

- **Where** — the file and, ideally, the line.
- **What the claim says** and what you believe is correct.
- **A citation or a reproducible check.** A PMID, DOI or accession is enough. An
  argument from authority is not.

If you are right, the claim gets corrected **and the correction stays visible** —
the original text is struck through or kept in a note, not silently removed. If
you would rather not be credited, say so in the issue.

## If you are an author whose work is described here

Two things, both welcome:

1. **Tell us if we have characterised your work incorrectly.** We have summarised
   hundreds of papers and will have got some of them wrong.
2. **Tell us if a file of yours should not be here.** Every third-party file was
   checked against its own stated licence
   ([PUBLICATION-AUDIT.md](PUBLICATION-AUDIT.md)) and only openly-licensed material
   was included, but if you believe something was included in error it will be
   removed on request, without argument and without waiting for a formal notice.

## If you want to add literature

The corpus is every PubMed record matching lipedema or lipoedema, built by the
script in [methods/bibliography](methods/bibliography/). Missing papers are usually
missing because they are not indexed in PubMed. Open an issue with the DOI.

## If you want to add an analysis

Three requirements, in order of importance:

1. **A control comparison.** This repository's central lesson is that comparing
   affected to spared tissue *within* patients, without doing the same comparison
   in people who do not have the disease, mostly measures normal anatomy. Any
   analysis of depot differences must run against public control data.
   [`tools/control-contrast/`](tools/control-contrast/) does this for you, and
   [takes new datasets](tools/control-contrast/docs/ADDING-A-DATASET.md).
2. **It must run from a clean clone**, reading raw data via
   `data-raw/fetch_geo.sh` and writing to `data-processed/`.
3. **State what would falsify it**, in the script's own docstring.

Negative results are published here on exactly the same footing as positive ones.

## What this repository is not

It is not peer reviewed, not produced by a laboratory, and **not medical advice**.
If you are a patient, nothing here should inform a decision about your treatment —
please talk to a clinician.
