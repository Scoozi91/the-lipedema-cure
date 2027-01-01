#!/usr/bin/env python3
"""Is there mouse RNA in the human libraries? Post hoc, prompted by liver genes in thigh fat.

Writes 25-mers from mouse liver transcripts that occur nowhere in the human RefSeq RNA
set (either strand), for kmer_scan. Alb and Mup are the test: mouse Mup genes have no
close human counterpart, and no fat cell expresses albumin at scale.

Step 1   python3 -I mouse_check.py kmers HUMAN_rna.fna.gz MOUSE_rna.fna.gz > mouse_kmers.tsv
Step 2   for each run, the first 500,000 read pairs:
           fastq-dump --split-spot -Z -X 500000 https://sra-pub-run-odp.s3.amazonaws.com/sra/RUN/RUN \\
             | kmer_scan mouse_kmers.tsv - > WORK/mouse/RUN.tsv
Step 3   python3 -I mouse_check.py table
Output   data-processed/whole-tissue-control/mouse_reads.csv
"""
import gzip
import os
import re
import sys

MOUSE = {'Alb': 1, 'Mup3': 1, 'Mup20': 1, 'Mup11': 1, 'Apoa1': 1, 'Serpina3k': 1, 'Fgb': 1, 'Uox': 1}
K, N = 25, 500000
COMP = str.maketrans('ACGT', 'TGCA')


def fasta(path):
    name, parts = None, []
    with gzip.open(path, 'rt') as fh:
        for line in fh:
            if line[0] == '>':
                if name:
                    yield name, ''.join(parts)
                name, parts = line[1:].strip(), []
            else:
                parts.append(line.strip().upper())
    yield name, ''.join(parts)


def kmers(human, mouse):
    want = {}
    for name, s in fasta(mouse):
        m = re.search(r'\(([^()]+)\), (?:transcript variant [^,]+, )?mRNA', name)
        if m and m.group(1) in MOUSE and name.startswith('NM_'):
            for i in range(len(s) - K + 1):
                k = s[i:i + K]
                if set(k) <= set('ACGT'):
                    want.setdefault(min(k, k.translate(COMP)[::-1]), m.group(1))
    for _, s in fasta(human):
        for i in range(len(s) - K + 1):
            k = s[i:i + K]
            if k in want:
                del want[k]
            r = k.translate(COMP)[::-1]
            if r in want:
                del want[r]
    for k, g in want.items():
        print(g, k, sep='\t')


def table():
    import pandas as pd
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import common as c
    rows = []
    for project in ('PRJNA940039', 'PRJEB94074'):
        for run, s in c.samples(project).iterrows():
            seen = {}
            for line in open(os.path.join(c.WORK, 'mouse', run + '.tsv')):
                g, read, _ = line.split('\t')
                seen.setdefault(g, set()).add(read)
            n = {g: len(seen.get(g, ())) for g in MOUSE}
            rows.append({'project': project, 'run': run, 'subject': s.subject, 'group': s['group'], 'site': s.site,
                         **n, 'pairs_with_any': len(set().union(*seen.values())) if seen else 0, 'pairs_scanned': N})
    R = pd.DataFrame(rows)
    R.to_csv(os.path.join(c.OUT, 'mouse_reads.csv'), index=False)
    print(R.to_string())


if __name__ == '__main__':
    kmers(*sys.argv[2:4]) if sys.argv[1] == 'kmers' else table()
