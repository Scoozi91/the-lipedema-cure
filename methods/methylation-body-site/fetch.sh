#!/usr/bin/env bash
# Download the public inputs into $1 (default ./work). About 5 GB transferred, under 300 MB kept.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); d=${1:-work}; mkdir -p "$d/atlas"; cd "$d"
pmc=https://pmc-oa-opendata.s3.amazonaws.com/PMC12911300.1
geo=https://ftp.ncbi.nlm.nih.gov/geo
# Santella 2026: Tables S1 and S3 (CC BY-NC-ND, so not stored in this repository), normalised array values
for n in 3 5; do curl -sSfO $pmc/12967_2026_7726_MOESM${n}_ESM.xlsx; done
curl -sSfO https://ftp.ebi.ac.uk/biostudies/fire/E-MTAB-/365/E-MTAB-15365/Files/myNorm.txt
curl -sSfO $geo/series/GSE47nnn/GSE47512/matrix/GSE47512_series_matrix.txt.gz
curl -sSf $geo/platforms/GPL21nnn/GPL21145/suppl/GPL21145_MethylationEPIC_15073387_v-1-0.csv.gz \
  | zcat | awk -F, '/^(cg|ch)/{print $1","$12","$13","$16}' > pepic.csv
python3 - <<'P' > want.txt
import openpyxl
r = list(openpyxl.load_workbook('12967_2026_7726_MOESM3_ESM.xlsx', read_only=True).worksheets[0].iter_rows(values_only=True))[3:]
print('\n'.join(sorted({x[0].split('_')[0] for x in r if x[0]} | {'cg02313172', 'cg12100463'})))
P
pick() { zcat | awk -v W=want.txt -f "$here/pick.awk"; }
curl -sSf $geo/series/GSE162nnn/GSE162166/matrix/GSE162166_series_matrix.txt.gz | pick > s162.txt
curl -sSf $geo/series/GSE252nnn/GSE252182/matrix/GSE252182_series_matrix.txt.gz | pick > s252.txt
curl -sSf $geo/series/GSE222nnn/GSE222595/suppl/GSE222595_processed_beta_comb.txt.gz | pick > s222.txt
curl -sSf $geo/series/GSE222nnn/GSE222595/matrix/GSE222595-GPL21145_series_matrix.txt.gz | zcat \
  | grep -E "Sample_(title|description|source|char)" > s222meta.txt
# purified cells: one 250 MB bigwig at a time, deleted after reading
while read -r gsm name; do python3 "$here/atlas.py" pepic.csv "$gsm" "$name" "atlas/$name.npy"; done < "$here/atlas_samples.txt"
