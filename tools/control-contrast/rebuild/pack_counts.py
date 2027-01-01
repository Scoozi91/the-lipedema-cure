"""Sum kallisto transcript estimates to NCBI genes. Standard library only.

    python3 -I pack_counts.py genomic.gtf.gz QUANT_DIR samples.csv OUT.csv.gz

Estimates are summed per gene and rounded to whole reads.
"""
import csv
import gzip
import re
import sys
from pathlib import Path


def transcript_genes(gtf: str) -> dict[str, int]:
    found: dict[str, int] = {}
    with gzip.open(gtf, "rt") as handle:
        for line in handle:
            fields = line.split("\t", 8)
            if len(fields) < 9 or fields[2] not in ("transcript", "exon"):
                continue
            name = re.search(r'transcript_id "([^"]+)"', fields[8])
            gene = re.search(r"GeneID:(\d+)", fields[8])
            if name and gene:
                found[name.group(1)] = int(gene.group(1))
    return found


def main(gtf: str, quant: str, sheet: str, out: str) -> None:
    genes = transcript_genes(gtf)
    with open(sheet, newline="") as handle:
        runs = [row["library"] for row in csv.DictReader(r for r in handle if not r.startswith("#"))]
    table: dict[int, list[float]] = {}
    for column, run in enumerate(runs):
        lost = total = 0.0
        with open(Path(quant) / run / "abundance.tsv", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                value = float(row["est_counts"])
                total += value
                gene = genes.get(row["target_id"])
                if gene is None:
                    lost += value
                else:
                    table.setdefault(gene, [0.0] * len(runs))[column] += value
        print(f"{run}: {total:,.0f} reads on transcripts, {lost:,.0f} on transcripts with no gene", file=sys.stderr)
    lines = [",".join(["gene_id", *runs])]
    for gene in sorted(table):
        whole = [round(v) for v in table[gene]]
        if any(whole):
            lines.append(",".join(map(str, [gene, *whole])))
    with open(out, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as handle:
        handle.write(("\n".join(lines) + "\n").encode())


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
