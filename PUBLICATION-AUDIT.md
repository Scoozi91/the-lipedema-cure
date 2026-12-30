# Redistribution audit, done before this repository was considered for publication

Every third-party file was checked for whether this repository may legally
redistribute it. **Licences were read off the files themselves**, not assumed from
the journal. The method: extract the first two pages of each PDF and search for an
explicit licence statement.

Nothing here is legal advice, and two items are flagged as judgement calls rather
than certainties.

---

## 1. Papers — five reproduced here, one linked instead

| File | Licence found, verbatim | Verdict |
|---|---|---|
| `Podda-2026-LIPLEG-main-text.pdf` | "Copyright © 2026 The Author(s). Published by Elsevier Ltd. This is an **Open Access article under the CC BY 4.0 license**." | ✅ Keep |
| `Morgan-2024-family-genetics.pdf` | `creativecommons.org/licenses/by/4.0` | ✅ Keep |
| `Wolf-2022-M2-macrophage.pdf` | "Creative Commons Attribution License (**CC BY**)" | ✅ Keep |
| `Kruppa-2023-stage-fibrosis.pdf` | "Creative Commons Attribution License (**CC BY**)" | ✅ Keep |
| `Strohmeier-2022-endothelial-permeability.pdf` | "Creative Commons Attribution (**CC BY**) license" | ✅ Keep |
| `Santella-2026-AKT1-epigenetics.pdf` | "Creative Commons Attribution-**NonCommercial-NoDerivatives 4.0**" | ❌ **Linked, not hosted** |

**On the LIPLEG main text:** this one is worth stating explicitly, because a
*Lancet* paper being freely redistributable is counter-intuitive. The trial was
funded by Germany's Federal Joint Committee (G-BA), and the article carries an
explicit CC BY 4.0 statement on page 1. It is redistributable with attribution.

**On Santella 2026 (CC BY-NC-ND 4.0):** BY-NC-ND does permit verbatim
non-commercial redistribution with attribution, so hosting this file would have
been lawful. **It was removed anyway, by the owner's decision.** The reason is
practical rather than legal: the NoDerivatives and NonCommercial terms would travel
with the file and constrain anyone reusing this repository, and a single
restrictively-licensed PDF is not worth that. The paper is linked instead, and its
findings are cited throughout the knowledge base. **Everything remaining in
`literature/papers/` is CC BY**, so the whole directory is reusable on one set of
terms.

## 2. Supplementary files — redistributable, with one inference

| File | Basis | Verdict |
|---|---|---|
| `Morgan-2024/Suppl_TableS2.csv`, `Suppl_TableS1.pdf`, `Suppl_FigS1.pdf`, `Suppl_Data.docx` | Inherit the article's CC BY 4.0 | ✅ Keep |
| `Wolf-2022/DataSheet_1.docx` | Inherits the article's CC BY | ✅ Keep |
| `Podda-2026-LIPLEG/mmc1.pdf` (125-page appendix) | **Carries no licence statement of its own.** Inferred to inherit the article's CC BY 4.0, per the publisher's normal treatment of supplementary material for open-access articles | ⚠️ **Inference, not a certainty** |

**On the LIPLEG appendix:** the file says only "This appendix formed part of the
original submission and has been peer reviewed. We post it as supplied by the
authors." Supplementary material for a CC BY article is normally covered by the
article's licence, but this file does not say so.

**The owner's decision was to keep it**, on that inference. It is recorded here as
an inference rather than a statement of fact, so that anyone relying on it knows
what they are relying on. If a rights-holder objects it comes out immediately, per
[CONTRIBUTING.md](CONTRIBUTING.md). The publisher's own copy is at the article
[doi](https://doi.org/10.1016/S0140-6736(26)00910-4).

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

All four items below have been settled.

1. ✅ **The LIPLEG appendix (`mmc1.pdf`)** — **kept**, on the licence inference
   recorded in section 2, which is stated as an inference.
2. ✅ **Santella 2026** — **removed and linked instead**, so that everything in
   `literature/papers/` is CC BY and reusable on one set of terms.
3. ✅ **Git history rewritten, and republished from a clean repository.** The removed files were not
   merely deleted from the working tree; the commits themselves were rewritten
   with `git filter-repo`, verified by searching every blob in the rewritten
   history. **A clone of this repository does not contain them.**

   **However, a force-push does not delete the old objects from GitHub.** GitHub's
   own documentation is explicit: after rewriting history, the old commits remain
   "reachable to users who know the commit SHA", in cached views, in forks, and
   through any pull request that references them
   ([GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)).
   This was confirmed empirically here: after the rewrite and force-push, the
   pre-rewrite commit and the 1.38 MB abstract-bearing corpus blob were both still
   retrievable from the GitHub API by their SHAs.

   **Therefore the history rewrite alone was not sufficient**, and this is how it
   was resolved: the rewritten history was pushed to a **new, empty repository**
   that has never contained the removed objects, and that repository is the one
   published. The original was renamed and kept private as an archive. Verified
   after publication: the pre-rewrite commit SHAs and the abstract-bearing corpus
   blob all return 404 here.

   If you are doing something similar, note that a force-push is not a deletion,
   and GitHub does not pretend otherwise — the documentation says so plainly. A
   fresh repository is the only remedy that does not depend on anyone else acting.

   Note that the material in question is journal abstracts and public GEO data,
   not credentials or personal data — the consequence of a stale object surviving
   is a redistribution-licence question, not a security incident. Recorded here so
   the decision is made with the facts rather than on an assumption.
4. ✅ **Attribution** — every redistributed work is attributed with its full
   citation and licence in [`literature/papers/README.md`](literature/papers/README.md)
   and [`literature/supplementary/README.md`](literature/supplementary/README.md),
   and in `NOTICE`.
