# Literature

The corpus this repository is built on, and the subset of full texts whose licences
permit redistribution.

## The corpus

| File | What it is |
|---|---|
| [`pubmed-corpus.json`](pubmed-corpus.json) | **810 PubMed records** — every indexed paper with "lipedema" or "lipoedema" in the title or abstract, all years. PMID, DOI, title, journal, year, authors, publication types |
| [`fetch_abstracts.py`](fetch_abstracts.py) | Rebuilds the corpus **with abstracts**, which are not shipped here. Run it to get byte-for-byte what every analysis used |
| [`clinicaltrials-lipedema.csv`](clinicaltrials-lipedema.csv) | **93 registered studies** from ClinicalTrials.gov (US Government work, freely redistributable) |

**Why the abstracts are missing:** copyright in a PubMed abstract generally belongs
to the publisher, not to NLM, and NLM warns against bulk redistribution. Rather
than adjudicate 709 abstracts from dozens of publishers, they are fetched on
demand. See [PUBLICATION-AUDIT.md](../PUBLICATION-AUDIT.md).

**A note on the DOIs.** The first version of this corpus had corrupted DOIs,
because the extraction walked `.//ArticleId` and picked up identifiers from
reference lists. All 810 records were re-fetched using explicit
`./PubmedData/ArticleIdList/ArticleId` paths. 740 have a DOI. If you have an early
copy of this file, discard it.

## Full texts

Only openly-licensed material is here. Every file was checked against the licence
statement printed on the file itself — see
[PUBLICATION-AUDIT.md](../PUBLICATION-AUDIT.md) for the method and the verdicts.

- [`papers/`](papers/) — six main articles, five CC BY and one CC BY-NC-ND
- [`supplementary/`](supplementary/) — supplementary tables, figures and appendices

**Attribution is a condition of the licences, not a courtesy.** Cite the original
papers, not this repository, when you use their content. Per-file licences are
listed in each directory's README.

## Everything else

Papers not reproduced here are listed in
[`knowledge-base/bibliography.md`](../knowledge-base/bibliography.md) with DOI and
PMID. Fifteen of the twenty most important are free to read in PubMed Central.
