#!/usr/bin/env python3
"""Methylation of EPIC v1 sites in purified cells (Loyfer 2023, GSE186458, hg19 bigwigs).
Downloads one bigwig, reads the sites, deletes it.
usage: atlas.py epic_sites.csv(cg,chr,pos) GSM NAME OUT.npy"""
import os, subprocess, sys
import numpy as np, pandas as pd, pyBigWig
sites, gsm, name, out = sys.argv[1:]
f = out + '.bw'
subprocess.run(['curl', '-sf', '-o', f, f'https://ftp.ncbi.nlm.nih.gov/geo/samples/{gsm[:-3]}nnn/{gsm}/suppl/{gsm}_{name}.bigwig'], check=True)
s = pd.read_csv(sites, header=None, usecols=[0, 1, 2], names=['cg', 'chr', 'pos'], dtype=str)
b = pyBigWig.open(f); v = np.full(len(s), np.nan, dtype='f4')
for c, d in s.groupby('chr'):
    if c in ('X', 'Y') or 'chr' + c not in b.chroms(): continue
    x = b.values('chr' + c, 0, b.chroms('chr' + c), numpy=True)
    p = d.pos.astype(int).values - 1          # MAPINFO is the 1-based C of the CpG
    a = x[p]; v[d.index] = a
b.close(); os.remove(f); np.save(out, v)
print(name, 'covered', round(float(np.mean(~np.isnan(v))), 3), 'mean', round(float(np.nanmean(v)), 3))
