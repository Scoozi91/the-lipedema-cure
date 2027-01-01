# Is the lipedema methylation signature a body-site signature?

Findings: [`findings/methylation-body-site.md`](../../findings/methylation-body-site.md).
Plan, deviations and order of work: [`PRESPECIFIED.md`](PRESPECIFIED.md).

```bash
pip install numpy scipy pandas openpyxl pyBigWig
M=methods/methylation-body-site; O=data-processed/methylation-body-site
bash $M/fetch.sh work          # about 5 GB transferred, under 300 MB kept
S1=work/12967_2026_7726_MOESM3_ESM.xlsx; S3=work/12967_2026_7726_MOESM5_ESM.xlsx
python3 -I $M/analyse.py work/myNorm.txt $S1 work/GSE47512_series_matrix.txt.gz $O        # M0-M3
python3 -I $M/cellmix.py work/myNorm.txt $S1 work/pepic.csv work/atlas $O                  # M5, M6
python3 -I $M/ordinary_fat.py work/myNorm.txt $S1 work/s162.txt work/s252.txt work/s222.txt work/s222meta.txt $O   # M7
python3 -I $M/replicate.py $S3 data-processed/whole-tissue-control/gene_table.csv $O       # M8, naive null
# M8 with women relabelled; needs the output of ../whole-tissue-control/quantify.sh
WORK=... RAW_DIR=... OUT_DIR=/tmp/scratch python3 $M/replicate_permute.py $S3 $O
```

`atlas.py` reads purified-cell methylation one sample at a time and deletes each download.
`m8_replication.csv` is kept to show how far the naive test misleads; quote `m8_relabelled.csv`.

The Santella supplementary tables are CC BY-NC-ND and are fetched, not stored. `site_table.csv`
holds our own recomputed differences from the openly deposited array values.
