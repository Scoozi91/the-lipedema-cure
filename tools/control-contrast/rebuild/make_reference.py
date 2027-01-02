#!/usr/bin/env python3
"""Shrink the adipose cell-type profile to the package's compact copy.

    python ../../../methods/depot-surfaceome/build_reference.py    # streams 738 MB from GEO
    python make_reference.py raw/ref/emont_sat_pseudobulk_cpm.csv \\
        ../src/control_contrast/data/adipose_reference.csv.gz

Six significant digits are kept. Genes with no counts in any cell type are dropped.
"""
import gzip
import sys

import pandas as pd

profile = pd.read_csv(sys.argv[1], index_col=0)
profile = profile[profile.sum(axis=1) > 0]
profile.index.name = "symbol"
text = profile.to_csv(float_format="%.6g", lineterminator="\n")
with open(sys.argv[2], "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
    gz.write(text.encode())
