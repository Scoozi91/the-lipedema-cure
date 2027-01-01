# Raw data

**No bulk data is stored in this repository.** This directory holds the accession
numbers, the fetch scripts and our notes on the datasets' quirks. The originals at
NCBI are the versions of record and the ones to cite.

```bash
bash data-raw/fetch_geo.sh raw        # ~25 MB — everything except the drug screen
bash data-raw/fetch_lincs.sh lincs    # ~25 GB — only for methods/repurposing
```

## What the analyses use

| Accession | What it is | n | Role |
|---|---|---|---|
| **GSE274137** | Lipedema, paired abdominal + femoral subcutaneous adipose, pre and post ~9% weight loss | 9 women | The depot contrast and the metabolic model |
| **PRJNA940039** | **Lipedema and control.** Whole subcutaneous adipose, abdomen and thigh, RNA-seq (Straub 2025, PMID 40097137). **Thigh libraries contain mouse liver RNA and control libraries contain far more blood; read [the findings](../findings/whole-tissue-control.md#3-two-quality-problems-in-prjna940039) before using** | 14 lipedema (9 paired), 7 control (6 paired) | The matched-tissue control test |
| **PRJEB94074** | Lipedema v control adipose RNA-seq (E-MTAB-15370, Santella 2026, PMID 41580786). **Controls are abdomen and breast, not leg, whatever the sample records say** | 4 v 4 | OXPHOS direction, body-site check |
| **E-MTAB-15365** | The DNA-methylation half of the same study, EPIC v2 arrays. Same warning about control sites | 4 v 4 | [Body-site test](../findings/methylation-body-site.md) |
| **GSE47512**, **GSE162166**, **GSE252182**, **GSE222595**, **GSE186458** | **References without a lipedema diagnosis.** Methylation of paired abdominal and gluteal fat, other subcutaneous fat, isolated fat cells, and purified cell types | 6 pairs; 19; 6; 24; 13 samples used | Same |
| **PRJNA946154** | Cultured adipose stem cells, lipedema v control, RNA-seq | 3 v 3 | Overgrowth hotspot scan only; too small for expression |
| **GSE143448** | **Control.** Paired abdominal + gluteofemoral **isolated adipocytes**, premenopausal women without lipedema | 10 women | The comparison that refuted our headline finding. See [GSE143448-notes.md](GSE143448-notes.md) **before using** |
| **GSE193812** | **Control.** Paired abdominal + gluteofemoral adipose-derived **stem cells**, no lipedema | 4 | The first control test |
| **GSE306796** | **Control.** Whole subcutaneous adipose, abdomen and anterior thigh, RNA-seq, from adults described as healthy. Found on 1 January 2027; no linked paper yet. Men and gluteal samples in the series are not used | 8 women with both sites | Second whole-tissue control set, in [`tools/control-contrast`](../tools/control-contrast/) |
| **GSE176171** | **Reference.** Human adipose single-cell atlas (Emont *Nature* 2022). Only the **subcutaneous** cells are used: 57,599 of the 86,064 the metadata labels SAT appear in the published barcode matrix | 14 cell types | Cell-type reference for the composition correction. **Streamed, never stored** — `methods/depot-surfaceome/build_reference.py` fetches its own sidecar files and pipes the 738 MB matrix through gunzip |
| **GSE92742** | LINCS L1000 Phase 1 — 473,647 signatures. Contains the **ASC** (adipose stem cell) and **THP1** panels | — | Drug repurposing |
| **GSE70138** | LINCS L1000 Phase 2 — 118,050 signatures. Contains the **HUVEC** panel | — | Drug repurposing |
| **NABA matrisome sets** | The ten matrisome gene sets (Naba *Mol Cell Proteomics* 2012), via MSigDB C2:CP as mirrored in the Bader Lab GMT | 1,021 genes | Set-level matrix test. `matrisome_set_test.py` fetches it and **verifies it against Naba's own division unions** before using it |
| **GTEx v8** | Median gene expression across 54 tissues, public API, no key | — | Cross-tissue specificity audit. Note: GTEx's **"Adipose - Subcutaneous" is leg fat** and "Muscle - Skeletal" is gastrocnemius, so it cannot serve as an abdominal or non-leg comparator |
| **Human-GEM** | Consensus human genome-scale metabolic reconstruction (SysBioChalmers, CC BY 4.0) | — | Metabolic model. Clone from [GitHub](https://github.com/SysBioChalmers/Human-GEM) |

Other public lipedema molecular data that exists but is not used here:
**GSE138579** (microRNA, 3 v 3 donors, 12 samples), **PXD058489** (PRIDE proteomics; the
record does not say which file is which woman) and **PRJEB57984** (CD11b⁺ immune cells,
5 v 5, Wolf 2022). With the lipedema series in the table, that is every lipedema
deposit returned by searches of GEO, SRA, BioProject and PRIDE on 31 December 2026. Those searches
did not cover ArrayExpress array data, where E-MTAB-15365 was found on 1 January 2027.

> **Corrected 1 January 2027.** This page used to say GSE274137 was the only depot-paired
> lipedema RNA-seq dataset in existence, and listed four accessions as the entire public
> record. PRJNA940039 is a second paired dataset, **with control women**, and three
> further deposits had been missed.

> **What "without lipedema" means here.** Only PRJNA940039 records its control women as controls in a lipedema
> study. The public records of GSE143448, GSE193812 and GSE306796 describe women recruited for other reasons and do
> not say whether anyone was examined for lipedema. Lipedema is often undiagnosed, so one or more of them may have
> had it. That would make lipedema and control women look more alike than they are. *(Added 1 January 2027.)*

The RNA-seq reads for the three sequencing projects are fetched and processed by
[`methods/whole-tissue-control/quantify.sh`](../methods/whole-tissue-control/quantify.sh),
not by `fetch_geo.sh`. The methylation data are fetched by
[`methods/methylation-body-site/fetch.sh`](../methods/methylation-body-site/fetch.sh).

## Known data problems

- **GSE143448 subject numbering disagrees between the authors' supplementary files
  and the GEO metadata, for six of the ten women.** Our analyses use the NCBI
  counts, whose GSM identifiers link directly to the metadata, which sidesteps the
  mismatch. Details and the mapping table: [GSE143448-notes.md](GSE143448-notes.md).
- **GSM4259629** (GEO Sub9, gluteofemoral) detects 24,212 genes against 26,717–28,923
  for every other sample. All GSE143448 results are reported with and without that
  pair.
- The GSE143448 TPM sheet has 14 stray cells after the 20 sample columns.

## Historical

[`original-download-request.md`](original-download-request.md) is the numbered list
of files originally requested, kept for provenance. Most of what it asks for is now
fetched automatically by the scripts above.
