# Redistribution audit, done before this repository was considered for publication

Every third-party file was checked for whether this repository may legally
redistribute it. **Licences were read off the files themselves**, not assumed from
the journal. The method: extract the first two pages of each PDF and search for an
explicit licence statement.

Nothing here is legal advice, and two items are flagged as judgement calls rather
than certainties.

---

## 1. Papers — all six are redistributable, five without conditions

| File | Licence found, verbatim | Verdict |
|---|---|---|
| `Podda-2026-LIPLEG-main-text.pdf` | "Copyright © 2026 The Author(s). Published by Elsevier Ltd. This is an **Open Access article under the CC BY 4.0 license**." | ✅ Keep |
| `Morgan-2024-family-genetics.pdf` | `creativecommons.org/licenses/by/4.0` | ✅ Keep |
| `Wolf-2022-M2-macrophage.pdf` | "Creative Commons Attribution License (**CC BY**)" | ✅ Keep |
| `Kruppa-2023-stage-fibrosis.pdf` | "Creative Commons Attribution License (**CC BY**)" | ✅ Keep |
| `Strohmeier-2022-endothelial-permeability.pdf` | "Creative Commons Attribution (**CC BY**) license" | ✅ Keep |
| `Santella-2026-AKT1-epigenetics.pdf` | "Creative Commons Attribution-**NonCommercial-NoDerivatives 4.0**" | ⚠️ **Keep, conditionally** |

**On the LIPLEG main text:** this one is worth stating explicitly, because a
*Lancet* paper being freely redistributable is counter-intuitive. The trial was
funded by Germany's Federal Joint Committee (G-BA), and the article carries an
explicit CC BY 4.0 statement on page 1. It is redistributable with attribution.

**On Santella 2026 (CC BY-NC-ND 4.0):** BY-NC-ND permits sharing the work verbatim
for non-commercial purposes with attribution, which is what this repository does.
It does **not** permit modifications or commercial use. **The condition is real:**
if this repository ever becomes part of something commercial, this file must come
out. It is also the only file here that must never be edited, cropped or re-typeset.
Flagged rather than quietly kept.

## 2. Supplementary files — redistributable, with one inference

| File | Basis | Verdict |
|---|---|---|
| `Morgan-2024/Suppl_TableS2.csv`, `Suppl_TableS1.pdf`, `Suppl_FigS1.pdf`, `Suppl_Data.docx` | Inherit the article's CC BY 4.0 | ✅ Keep |
| `Wolf-2022/DataSheet_1.docx` | Inherits the article's CC BY | ✅ Keep |
| `Podda-2026-LIPLEG/mmc1.pdf` (125-page appendix) | **Carries no licence statement of its own.** Inferred to inherit the article's CC BY 4.0, per the publisher's normal treatment of supplementary material for open-access articles | ⚠️ **Inference, not a certainty** |

**On the LIPLEG appendix:** the file says only "This appendix formed part of the
original submission and has been peer reviewed. We post it as supplied by the
authors." Supplementary material for a CC BY article is normally covered by the
article's licence, but this file does not say so. **If you want zero risk, replace
it with a link to the article's supplementary material.** It is flagged here
rather than presented as settled.

## 3. Removed before publication

| What | Why | Replaced by |
|---|---|---|
| **PubMed abstracts** (709 of them, ~950 KB) | Copyright in a PubMed abstract generally belongs to the **publisher**, not NLM, and NLM warns that some of the data it distributes is copyright-protected and must not be redistributed in bulk. Rather than adjudicate 709 abstracts from dozens of publishers, they are not shipped | `literature/pubmed-corpus.json` (metadata only) plus [`literature/fetch_abstracts.py`](literature/fetch_abstracts.py), which rebuilds the exact corpus every analysis used |
| **GEO bulk data** — GSE143448 (15 MB) and GSE193812 counts | Low legal risk; removed for provenance and size. Rehosting creates a second copy that can silently diverge from the version of record, and the originals are the ones to cite | [`data-raw/fetch_geo.sh`](data-raw/fetch_geo.sh) |
| **LINCS L1000 Level 5** (25 GB, never committed) | Size | [`data-raw/fetch_lincs.sh`](data-raw/fetch_lincs.sh) |

**What is kept** is bibliographic metadata — PMID, DOI, title, journal, year,
authors, publication type. Those are facts about publications, not creative works,
and every bibliography redistributes them.

## 4. Kept, and why it is clearly fine

| What | Basis |
|---|---|
| `literature/clinicaltrials-lipedema.csv` (93 trials) | ClinicalTrials.gov is a US Government work and is explicitly free to use and redistribute |
| `data-processed/**` — every derived table | Our own computed statistics. Derived from Human-GEM (CC BY 4.0, SysBioChalmers), GEO expression data and LINCS; all attributed in the scripts that produced them |
| `knowledge-base/**`, `findings/**` | Written here |
| `methods/**` | Written here |
| `data-raw/GSE143448-notes.md` | Our own notes on a dataset's internal inconsistency, not the dataset |

## 5. Things we checked and found nothing wrong with

- **No patient-identifiable data anywhere.** The Morgan variant table covers nine
  families but was published open-access by its authors in de-identified form; this
  repository adds nothing to it.
- **No credentials, API keys or tokens.** `git log -p` was not exhaustively
  searched; see the open item below.
- **No paywalled publisher PDFs.** Every PDF here carries a Creative Commons
  statement on its own first pages.

## 6. Open items the owner should decide before publishing

1. **The LIPLEG appendix (`mmc1.pdf`)** — keep on the licence inference above, or
   replace with a link. Zero-risk option is the link.
2. **Santella 2026** — keep under BY-NC-ND with the no-modification and
   non-commercial conditions honoured, or replace with a link.
3. **Git history.** The restructure removed files from the working tree, but the
   deleted GEO data and the abstract-bearing corpus **remain in the repository's
   history** and can be recovered by anyone who clones it. If that matters, the
   history needs rewriting (`git filter-repo`) before the repository is made
   public, or the repository should be republished from a fresh initial commit.
   **This is the one item that cannot be fixed after publication.**
4. **Attribution file.** Consider adding a `NOTICE` listing the CC BY works
   redistributed here and their authors, which is good practice even though each
   file is already attributed in its directory's README.
