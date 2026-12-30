#!/usr/bin/env bash
# Fetch the inputs for the depot-paired analysis. Nothing here is behind a login.
set -euo pipefail
mkdir -p raw && cd raw
# GSE274137 — lipedema, paired abdominal + femoral SAT, pre/post ~9% weight loss (n=9 women)
curl -L -o GSE274137_LIP_counts.txt.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE274nnn/GSE274137/suppl/GSE274137_LIP_counts.txt.gz"
# Ensembl -> gene symbol map
curl -L -o Homo_sapiens.gene_info.gz \
  "https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/Homo_sapiens.gene_info.gz"
gunzip -c Homo_sapiens.gene_info.gz | awk -F'\t' 'NR>1{n=split($6,a,"|"); for(i=1;i<=n;i++) if(a[i]~/^Ensembl:/){sub("Ensembl:","",a[i]); print a[i]"\t"$3"\t"$9}}' > ens2sym.tsv
# GSE193812 — CONTROL paired abdominal + gluteofemoral adipose-derived stem cells
# from premenopausal women without lipedema. This is the control arm that refuted
# the headline finding; see README.md.
curl -L -o GSE193812_countData.ABD.txt.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE193nnn/GSE193812/suppl/GSE193812_countData.ABD.txt.gz"
curl -L -o GSE193812_countData.GF.txt.gz \
  "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE193nnn/GSE193812/suppl/GSE193812_countData.GF.txt.gz"
