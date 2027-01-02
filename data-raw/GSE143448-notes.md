# GSE143448: paired-depot adipocyte RNA-seq, women without lipedema

[GSE143448](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143448) holds isolated subcutaneous
adipocytes from 10 premenopausal women, abdominal and gluteofemoral depot from each (20 samples).
Body type is recorded as apple (5 women) or pear (5). The record does not say whether anyone was examined for
lipedema; "without lipedema" here means that none is recorded. PMIDs 32500109 and 38201289.

All files were retrieved 2026-12-30 and are unmodified, with their original names.

| File | What it is | Source |
|---|---|---|
| `GSE143448_raw_counts_GRCh38.p13_NCBI.tsv.gz` | NCBI-recomputed raw counts, 39,376 Entrez genes x 20 samples | verified byte-identical to a fresh NCBI copy |
| `GSE143448_series_matrix.txt.gz` | Sample metadata only (depot, body type). It holds no expression values, which is normal for RNA-seq | verified byte-identical to a fresh NCBI copy |
| `Human.GRCh38.p13.annot.tsv.gz` | Gene annotation (symbol, Ensembl ID, length). Gene IDs match the counts file, in the same order | gzip checksum passes; not byte-compared with NCBI |
| `GSE143448_ExonTPMUniqueGene_Id.xlsx` | Authors' TPM values, hg19 | Fetched from the GEO FTP site |
| `GSE143448_ExonReadsUniqueGene_Id.xlsx` | Authors' read counts, hg19 | Fetched from the GEO FTP site |

## Read before using

- **Do not join the authors' files to GEO metadata by subject number.** The numbering disagrees for
  six women. Matching expression profiles (best log2-count correlation over 21,678 shared symbols)
  gives the table below. Depot labels and within-woman pairs agree in both. Prefer the NCBI counts,
  whose GSM IDs link directly to the metadata.

  | GEO title | Sub1 | Sub2 | Sub3 | Sub4 | Sub5 | Sub6 | Sub7 | Sub8 | Sub9 | Sub10 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | Authors' column | Sub1 | Sub2 | Sub3 | Sub5 | Sub8 | Sub4 | Sub9 | Sub6 | Sub7 | Sub10 |

- **GSM4259629 (GEO Sub9, gluteofemoral) looks weaker than the rest:** 24,212 genes detected against
  26,717-28,923 elsewhere, and the least certain match above (r = 0.967, next best 0.965). Its partner
  matches clearly. Run a sensitivity analysis without this pair.
- The TPM sheet's header row has 14 stray cells after the 20 sample columns; ignore them.
