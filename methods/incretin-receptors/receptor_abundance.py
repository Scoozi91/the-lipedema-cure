#!/usr/bin/env python3
"""Is the receptor for GLP-1 drugs present in lipedema fat at all?

QUESTION
  Claims that GLP-1 or GLP-1/GIP drugs act directly on lipedema fat need their
  receptors (GLP1R, GIPR) to be made there. This measures how much messenger RNA
  for each is in whole thigh and abdominal fat, in women with lipedema AND in
  control women, and compares it with other tissues and with single cell types.

WHAT WOULD FALSIFY "GLP1R IS BARELY MADE IN THIS TISSUE"
  A median GLP1R of 1 count per million or more in any arm and site, or GTEx leg
  fat at 1 TPM or more.

WHAT THIS CANNOT SHOW
  RNA is not protein. A few receptor-bearing cells would be diluted here. No
  sample came from anyone known to be taking these drugs. Absence of RNA from fat
  says nothing about effects through the brain, appetite, immune cells elsewhere
  or weight loss.

INPUTS
  PRJNA940039 counts and the adipose cell reference, both shipped in
  tools/control-contrast; GTEx v8 median TPM, from the public GTEx API.
  The PRJNA940039 thigh samples contain some mouse RNA and its controls more
  blood (findings/whole-tissue-control.md), so this asks only "how much", and
  draws no lipedema-versus-control conclusion.

RUN
  python3 -I methods/incretin-receptors/receptor_abundance.py
"""
import csv, gzip, json, statistics as st, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / "tools/control-contrast/src/control_contrast"
OUT = ROOT / "data-processed/incretin-receptors"
GENES = {"2740": "GLP1R", "2696": "GIPR", "9370": "ADIPOQ"}  # ADIPOQ: fat-cell yardstick
GENCODE = {"GLP1R": "ENSG00000112164", "GIPR": "ENSG00000010310"}


def write(name, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


def bulk():
    samples = {r["library"]: r for r in csv.DictReader(open(PKG / "registry/PRJNA940039.samples.csv"))}
    with gzip.open(PKG / "data/PRJNA940039_counts.csv.gz", "rt") as f:
        reader = csv.reader(f)
        libs = next(reader)[1:]
        total, kept = [0.0] * len(libs), {}
        for row in reader:
            values = [float(x) for x in row[1:]]
            total = [a + b for a, b in zip(total, values)]
            if row[0] in GENES:
                kept[GENES[row[0]]] = values
    rows = []
    for gene, values in kept.items():
        for arm in ("lipedema", "control"):
            for depot in ("leg", "abdomen"):
                i = [k for k, lib in enumerate(libs)
                     if (samples[lib]["arm"], samples[lib]["depot"]) == (arm, depot)]
                cpm = [1e6 * values[k] / total[k] for k in i]
                rows.append(dict(gene=gene, arm=arm, depot=depot, libraries=len(i),
                                 median_count=st.median(values[k] for k in i),
                                 median_cpm=f"{st.median(cpm):.3g}", max_cpm=f"{max(cpm):.3g}",
                                 libraries_with_zero=sum(values[k] == 0 for k in i)))
    write("bulk_abundance.csv", rows)


def cells():
    with gzip.open(PKG / "data/adipose_reference.csv.gz", "rt") as f:
        rows = [r for r in csv.DictReader(f) if r["symbol"] in GENCODE]
    write("cell_type_reference.csv", rows)


def gtex():
    base = "https://gtexportal.org/api/v2/"
    get = lambda u: json.load(urllib.request.urlopen(base + u, timeout=40))["data"]
    rows = []
    for gene, ens in GENCODE.items():
        gid = get(f"reference/gene?geneId={ens}&gencodeVersion=v26&genomeBuild=GRCh38%2Fhg38")[0]["gencodeId"]
        data = get(f"expression/medianGeneExpression?gencodeId={gid}&datasetId=gtex_v8&itemsPerPage=100")
        data.sort(key=lambda r: -r["median"])
        for rank, r in enumerate(data, 1):
            rows.append(dict(gene=gene, rank=rank, tissue=r["tissueSiteDetailId"], median_tpm=f"{r['median']:.3g}"))
    write("gtex_v8_median_tpm.csv", rows)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    bulk(); cells(); gtex()
