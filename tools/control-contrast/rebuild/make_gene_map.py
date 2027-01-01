#!/usr/bin/env python3
"""Freeze NCBI's gene table into src/control_contrast/data/gene_map.csv.gz.

NCBI edits Homo_sapiens.gene_info.gz continuously, so a run that downloaded it
fresh would change as gene symbols change. The package ships this frozen copy.

    python make_gene_map.py Homo_sapiens.gene_info.gz ../src/control_contrast/data/gene_map.csv.gz

Source: https://ftp.ncbi.nlm.nih.gov/gene/DATA/GENE_INFO/Mammalia/Homo_sapiens.gene_info.gz
"""
import csv
import gzip
import io
import sys

source, target = sys.argv[1:3]
with gzip.open(source, "rt", encoding="utf-8") as src, open(target, "wb") as raw:
    # mtime=0 and no file name, so the same input always gives the same bytes
    with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
        out = csv.writer(io.TextIOWrapper(gz, encoding="utf-8", newline=""), lineterminator="\n")
        out.writerow(["gene_id", "symbol", "ensembl", "synonyms"])
        for row in csv.DictReader(src, delimiter="\t", quoting=csv.QUOTE_NONE):
            if row["type_of_gene"] == "biological-region":
                continue
            ensembl = [x[8:] for x in row["dbXrefs"].split("|") if x.startswith("Ensembl:")]
            out.writerow([row["GeneID"], row["Symbol"], "|".join(ensembl),
                          "" if row["Synonyms"] == "-" else row["Synonyms"]])
