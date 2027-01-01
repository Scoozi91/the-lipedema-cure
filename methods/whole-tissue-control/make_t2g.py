#!/usr/bin/env python3
"""Transcript -> gene symbol, GeneID from the RefSeq GTF (stdout).

Run:  python3 -I make_t2g.py GCF_000001405.40_GRCh38.p14_genomic.gtf.gz > ref/t2g.tsv
"""
import gzip
import re
import sys

seen = {}
for line in gzip.open(sys.argv[1], 'rt'):
    if line[0] == '#':
        continue
    f = line.split('\t', 8)
    if f[2] not in ('transcript', 'exon'):
        continue
    t = re.search(r'transcript_id "([^"]+)"', f[8])
    g = re.search(r'gene_id "([^"]+)"', f[8])
    i = re.search(r'GeneID:(\d+)', f[8])
    if t and g:
        seen[t.group(1)] = (g.group(1), i.group(1) if i else '')
for t, (g, i) in seen.items():
    print(t, g, i, sep='\t')
