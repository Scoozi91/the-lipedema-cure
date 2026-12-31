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
| **GSE274137** | Lipedema, paired abdominal + femoral subcutaneous adipose, pre and post ~9% weight loss | 9 women | **The only lipedema depot-paired RNA-seq dataset in existence** |
| **GSE143448** | **Control.** Paired abdominal + gluteofemoral **isolated adipocytes**, premenopausal women without lipedema | 10 women | The comparison that refuted our headline finding. See [GSE143448-notes.md](GSE143448-notes.md) **before using** |
| **GSE193812** | **Control.** Paired abdominal + gluteofemoral adipose-derived **stem cells**, no lipedema | 4 | The first control test |
| **GSE176171** | **Reference.** Human adipose single-cell atlas (Emont *Nature* 2022). Only the **subcutaneous** cells are used: 57,599 of the 86,064 the metadata labels SAT appear in the published barcode matrix | 14 cell types | Cell-type reference for the composition correction. **Streamed, never stored** — `methods/depot-surfaceome/build_reference.py` fetches its own sidecar files and pipes the 738 MB matrix through gunzip |
| **GSE92742** | LINCS L1000 Phase 1 — 473,647 signatures. Contains the **ASC** (adipose stem cell) and **THP1** panels | — | Drug repurposing |
| **GSE70138** | LINCS L1000 Phase 2 — 118,050 signatures. Contains the **HUVEC** panel | — | Drug repurposing |
| **NABA matrisome sets** | The ten matrisome gene sets (Naba *Mol Cell Proteomics* 2012), via MSigDB C2:CP as mirrored in the Bader Lab GMT | 1,021 genes | Set-level matrix test. `matrisome_set_test.py` fetches it and **verifies it against Naba's own division unions** before using it |
| **GTEx v8** | Median gene expression across 54 tissues, public API, no key | — | Cross-tissue specificity audit. Note: GTEx's **"Adipose - Subcutaneous" is leg fat** and "Muscle - Skeletal" is gastrocnemius, so it cannot serve as an abdominal or non-leg comparator |
| **Human-GEM** | Consensus human genome-scale metabolic reconstruction (SysBioChalmers, CC BY 4.0) | — | Metabolic model. Clone from [GitHub](https://github.com/SysBioChalmers/Human-GEM) |

Other public lipedema molecular data that exists but is not used here:
**GSE138579** (n=12), **PXD058489** (PRIDE proteomics), **PRJNA940039** (36 SRA
runs). Together with GSE274137 that is the entire public molecular record of this
disease.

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
