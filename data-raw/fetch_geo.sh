#!/usr/bin/env bash
# Fetch every raw input this repository analyses. Nothing here is behind a login,
# and nothing here is redistributed by this repository -- these are the original
# NCBI copies, which are the versions you should cite.
#
# Usage:  bash data-raw/fetch_geo.sh [target-dir]      (default: ./raw)
set -euo pipefail
OUT="${1:-raw}"
mkdir -p "$OUT" && cd "$OUT"
G=https://ftp.ncbi.nlm.nih.gov/geo/series

echo "== GSE274137 : lipedema, paired abdominal + femoral subcutaneous adipose"
echo "   9 women, pre and post ~9% weight loss. No control women: for a"
echo "   cohort that has them see methods/whole-tissue-control (PRJNA940039)."
curl -fL --retry 4 -o GSE274137_LIP_counts.txt.gz \
  "$G/GSE274nnn/GSE274137/suppl/GSE274137_LIP_counts.txt.gz"

echo "== GSE193812 : CONTROL paired abdominal + gluteofemoral adipose stem cells"
echo "   Premenopausal women WITHOUT lipedema. This is the control arm that"
echo "   refuted this repository's own headline finding."
curl -fL --retry 4 -o GSE193812_countData.ABD.txt.gz \
  "$G/GSE193nnn/GSE193812/suppl/GSE193812_countData.ABD.txt.gz"
curl -fL --retry 4 -o GSE193812_countData.GF.txt.gz \
  "$G/GSE193nnn/GSE193812/suppl/GSE193812_countData.GF.txt.gz"

echo "== GSE143448 : CONTROL paired abdominal + gluteofemoral ISOLATED ADIPOCYTES"
echo "   10 premenopausal women without lipedema. Second, independent control."
echo "   Read data-raw/GSE143448-notes.md before using: the authors' own files"
echo "   and the GEO metadata disagree on subject numbering for six women."
curl -fL --retry 4 -o GSE143448_raw_counts_GRCh38.p13_NCBI.tsv.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/rnaseq_counts/GSE143nnn/GSE143448_raw_counts_GRCh38.p13_NCBI.tsv.gz"
curl -fL --retry 4 -o GSE143448_series_matrix.txt.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE143nnn/GSE143448/matrix/GSE143448_series_matrix.txt.gz"
curl -fL --retry 4 -o GSE143448_ExonReadsUniqueGene_Id.xlsx \
  "$G/GSE143nnn/GSE143448/suppl/GSE143448_ExonReadsUniqueGene_Id.xlsx"
curl -fL --retry 4 -o GSE143448_ExonTPMUniqueGene_Id.xlsx \
  "$G/GSE143nnn/GSE143448/suppl/GSE143448_ExonTPMUniqueGene_Id.xlsx"
curl -fL --retry 4 -o Human.GRCh38.p13.annot.tsv.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/rnaseq_counts/annot/Human.GRCh38.p13.annot.tsv.gz"

echo "== NCBI gene info, for the Ensembl -> gene symbol map"
curl -fL --retry 4 -o Homo_sapiens.gene_info.gz \
  "https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/Homo_sapiens.gene_info.gz"
gunzip -c Homo_sapiens.gene_info.gz \
  | awk -F'\t' 'NR>1{n=split($6,a,"|"); for(i=1;i<=n;i++) if(a[i]~/^Ensembl:/){sub("Ensembl:","",a[i]); print a[i]"\t"$3"\t"$9}}' \
  > ens2sym.tsv

echo
echo "Done. Files are in $(pwd)"
