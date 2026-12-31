#!/usr/bin/env python3
"""Build a per-cell-type pseudobulk reference from the human adipose atlas.

Source
  GSE176171 -- Emont MP, Jacobs C, Essene AL et al., *Nature* 2022,
  doi:10.1038/s41586-022-04518-2, PMID 35296864.

Only the SUBCUTANEOUS cells are used, because GSE274137 is subcutaneous tissue
and a reference containing omental mesothelium would mis-assign it. The metadata
labels 86,064 human cells as SAT; **57,599 of those appear in the published
barcode matrix** and are the ones summed here, across 14 cell types.

The atlas count matrix is 738 MB gzipped and 257 million non-zero entries. It is
**streamed** -- piped from NCBI through gunzip and summed in chunks -- so it is
never written to disk and nothing from it is stored in this repository. Only the
14-column pseudobulk CPM profile is written out. Expect it to take a few minutes
and to be bounded by network speed, not CPU.

Output   $RAW_DIR/ref/emont_sat_pseudobulk_cpm.csv
         $RAW_DIR/ref/emont_sat_cellcounts.csv

Run:  python3 -I methods/depot-surfaceome/build_reference.py
"""
import csv
import gzip
import os
import subprocess

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.path.join(RAW, 'ref')
GEO = 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE176nnn/GSE176171/suppl'
MTX = GEO + '/GSE176171_Hs10X.counts.mtx.gz'
SIDECARS = ['GSE176171_Hs10X.counts.barcodes.tsv.gz',
            'GSE176171_Hs10X.counts.features.tsv.gz',
            'GSE176171_cell_metadata.tsv.gz']
DEPOT = 'SAT'


def fetch_sidecars():
    os.makedirs(RAW, exist_ok=True)
    for f in SIDECARS:
        p = os.path.join(RAW, f)
        if not os.path.exists(p):
            subprocess.run(['curl', '-fsSL', '--retry', '4', '-o', p,
                            GEO + '/' + f], check=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    fetch_sidecars()

    barcodes = [l.strip() for l in
                gzip.open(os.path.join(RAW, SIDECARS[0]), 'rt')]
    feats = [l.split('\t')[1].strip() for l in
             gzip.open(os.path.join(RAW, SIDECARS[1]), 'rt')]
    bc_idx = {b: i for i, b in enumerate(barcodes)}
    print('barcodes %d, features %d' % (len(barcodes), len(feats)), flush=True)

    ct_of = {}
    with gzip.open(os.path.join(RAW, SIDECARS[2]), 'rt') as fh:
        for r in csv.DictReader(fh, delimiter='\t'):
            if r['fat__type'] == DEPOT and r['cell_id'] in bc_idx:
                ct_of[r['cell_id']] = r['cell_type__custom']
    types = sorted(set(ct_of.values()))
    ti = {t: i for i, t in enumerate(types)}
    col2type = np.full(len(barcodes), -1, dtype=np.int16)
    for b, t in ct_of.items():
        col2type[bc_idx[b]] = ti[t]
    ncell = np.bincount(col2type[col2type >= 0], minlength=len(types))
    print('%s cells mapped: %d across %d types'
          % (DEPOT, int((col2type >= 0).sum()), len(types)), flush=True)

    S = np.zeros((len(types), len(feats)), dtype=np.float64)
    proc = subprocess.Popen(
        ['bash', '-c', 'curl -fsSL --retry 4 "%s" | gunzip -c' % MTX],
        stdout=subprocess.PIPE)
    stream = proc.stdout
    line = stream.readline()
    while line.startswith(b'%'):
        line = stream.readline()
    dims = [int(x) for x in line.split()]
    assert dims[0] == len(feats) and dims[1] == len(barcodes), \
        'matrix orientation is not genes x cells: %r' % (dims,)

    total = 0
    for chunk in pd.read_csv(stream, sep=r'\s+', header=None,
                             names=['g', 'c', 'v'], chunksize=8_000_000,
                             dtype={'g': np.int32, 'c': np.int32,
                                    'v': np.float32}, engine='c'):
        g = chunk['g'].values - 1
        t = col2type[chunk['c'].values - 1]
        keep = t >= 0
        np.add.at(S, (t[keep], g[keep]), chunk['v'].values[keep])
        total += len(chunk)
    stream.close()
    proc.wait()
    print('streamed %d non-zero entries' % total, flush=True)

    df = pd.DataFrame(S.T, index=feats, columns=types).groupby(level=0).sum()
    cpm = df / df.sum(axis=0) * 1e6
    cpm.to_csv(os.path.join(OUT, 'emont_sat_pseudobulk_cpm.csv'))
    pd.Series(dict(zip(types, ncell.tolist())),
              name='cells').to_csv(os.path.join(OUT, 'emont_sat_cellcounts.csv'))
    print('wrote %s %s' % (OUT, cpm.shape))


if __name__ == '__main__':
    main()
