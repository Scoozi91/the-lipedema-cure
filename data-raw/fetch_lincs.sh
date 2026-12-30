#!/usr/bin/env bash
# Fetch the LINCS L1000 Connectivity Map data used by methods/repurposing.
# ~25 GB compressed, ~29 GB on disk once unpacked. Not redistributed here.
#
# Phase 1 (GSE92742): 473,647 signatures. Contains the ASC (adipose-derived stem
#   cell) and THP1 panels.
# Phase 2 (GSE70138): 118,050 signatures. Contains the HUVEC panel.
set -euo pipefail
OUT="${1:-lincs}"
mkdir -p "$OUT" && cd "$OUT"
G=https://ftp.ncbi.nlm.nih.gov/geo/series

for f in sig_info gene_info pert_info; do
  curl -fL --retry 4 -O "$G/GSE92nnn/GSE92742/suppl/GSE92742_Broad_LINCS_${f}.txt.gz"
done
for f in sig_info_2017-03-06 gene_info_2017-03-06 pert_info_2017-03-06 cell_info_2017-04-28; do
  curl -fL --retry 4 -O "$G/GSE70nnn/GSE70138/suppl/GSE70138_Broad_LINCS_${f}.txt.gz"
done

echo "== Level 5 matrices (the large ones)"
curl -fL --retry 4 -o P1_L5.gctx.gz \
  "$G/GSE92nnn/GSE92742/suppl/GSE92742_Broad_LINCS_Level5_COMPZ.MODZ_n473647x12328.gctx.gz"
gunzip -c P1_L5.gctx.gz > P1_L5.gctx && rm P1_L5.gctx.gz
curl -fL --retry 4 -o L5.gctx.gz \
  "$G/GSE70nnn/GSE70138/suppl/GSE70138_Broad_LINCS_Level5_COMPZ_n118050x12328.gctx.gz"
gunzip -c L5.gctx.gz > L5.gctx && rm L5.gctx.gz
echo "Done. Point LINCS_DIR at $(pwd)"
