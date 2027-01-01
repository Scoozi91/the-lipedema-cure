# Whole-tissue control cohort

Tests the repository's depot question against women **without** lipedema in the same kind of
tissue, from raw public reads. Results: [`findings/whole-tissue-control.md`](../../findings/whole-tissue-control.md).
Plan, committed before the data were examined: [`PRESPECIFIED.md`](PRESPECIFIED.md).

| File | Does |
|---|---|
| [`PRESPECIFIED.md`](PRESPECIFIED.md) | Tests, power, negative criteria, what was not run, deviations |
| `make_t2g.py`, `make_hotspot_kmers.py` | Reference tables from RefSeq |
| `kmer_scan.c`, `quantify.sh` | Download, hotspot scan (every read) and kallisto (first 10M pairs) |
| `common.py` | Counts per gene, TMM, moderated t, cell fractions |
| `analyse.py` | T0–T6 |
| `site_check.py` | S1–S3, body site of PRJEB94074 |
| `hotspots.py` | T7, overgrowth mutations |
| `gse274137_secondary.py` | W1, R1 |
| `followups.py`, `mouse_check.py`, `contamination.py` | **Post hoc.** Attempts to break what passed; blood and mouse RNA |
| `published_table_check.py` | **Post hoc.** Compares our PRJEB94074 result with the paper's own Table S2 |

## Running it

Needs about 40 GB of scratch. The downloads and quantification took most of three hours here.

```bash
export WORK=$PWD/work RAW_DIR=$PWD/raw
M=methods/whole-tissue-control
bash data-raw/fetch_geo.sh                       # GSE274137 and the gene annotation
python3 -I methods/depot-paired/annotate.py      # raw/ens2sym.tsv
# raw/ref/emont_sat_pseudobulk_cpm.csv: see methods/depot-surfaceome/build_reference.py

mkdir -p $WORK/ref $WORK/mouse; gcc -O2 -o $WORK/kmer_scan $M/kmer_scan.c
# From https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/001/405/GCF_000001405.40_GRCh38.p14/
#   GCF_000001405.40_GRCh38.p14_rna.fna.gz and ..._genomic.gtf.gz   -> $WORK/ref/
kallisto index -i $WORK/ref/refseq.idx $WORK/ref/GCF_000001405.40_GRCh38.p14_rna.fna.gz
python3 -I $M/make_t2g.py $WORK/ref/GCF_000001405.40_GRCh38.p14_genomic.gtf.gz > $WORK/ref/t2g.tsv
python3 -I $M/make_hotspot_kmers.py $WORK/ref/GCF_000001405.40_GRCh38.p14_rna.fna.gz > $WORK/hotspot_kmers.tsv

# Runs are listed in data-processed/whole-tissue-control/samples.csv
IDX=$WORK/ref/refseq.idx KMERS=$WORK/hotspot_kmers.tsv SCAN=$WORK/kmer_scan $M/quantify.sh RUN...
# mouse reads: the three steps are in the header of mouse_check.py

for s in analyse site_check hotspots gse274137_secondary followups; do python3 -I $M/$s.py; done
python3 -I $M/mouse_check.py table && python3 -I $M/contamination.py
```

The cultured stem cells (PRJNA946154) are needed only for `hotspots.py`, so here they were scanned for
hotspots and not quantified.

Used here: kallisto 0.52.0, sra-tools 3.4.1, Python with numpy 2.5.3, pandas 3.0.5, scipy 1.18.1.
Reads come from the Sequence Read Archive's public Amazon mirror.

## Correction, 1 January 2027

`gene_counts` in `common.py` used to add up reads by the gene name in RefSeq's annotation. RefSeq gives copies of a gene on alternate
assemblies their own names (`B2M_1`, `HLA-A_3`), so one gene's reads were split between several rows. It now adds them up by
NCBI GeneID. Genes tested went from 20,027 to 19,487, all tables were regenerated, and no verdict changed.
[`tools/control-contrast`](../../tools/control-contrast/) found this when it recomputed the page's numbers.

## Checks on the code

- **Statistics against the reference R packages.** `tmm` and `moderated_t` were compared with
  edgeR `calcNormFactors` and limma `eBayes` (R 4.5.3, limma 3.68.5, edgeR 4.10.7) on
  GSE143448. Largest difference: 5e-15 (TMM factors), 1.5e-13 (t), 9e-14 (p).
- **10 million read pairs against all of them.** SRR24035981, r = 0.997, median absolute difference 0.058 log2.
- **The older analysis still reproduces.** Re-running `methods/depot-paired/` gives the same 530 genes and
  r = 0.915; four of five tables are identical byte for byte and the fifth differs only in a column label.
