import os, sys
import pandas as pd

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/depot-paired/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'depot-paired'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------

m = pd.read_csv(os.path.join(RAW, 'ens2sym.tsv'), sep='\t', header=None,
                names=['ens','symbol','description']).drop_duplicates('ens').set_index('ens')
for tp in ('Pre','Post'):
    f = os.path.join(OUT, f'femoral_vs_abdominal_{tp}.csv')
    r = pd.read_csv(f, index_col=0)
    r['symbol'] = m['symbol'].reindex(r.index)
    r['description'] = m['description'].reindex(r.index)
    r.to_csv(f)
    print(f'\n######## {tp}: top 30 UP in affected (femoral) depot ########')
    up = r[(r.fdr<0.05)&(r.log2FC_fem_vs_abd>0)].sort_values('log2FC_fem_vs_abd',ascending=False)
    print(up.head(30)[['symbol','log2FC_fem_vs_abd','fdr','description']].round(3).to_string(index=False))
    print(f'\n######## {tp}: top 30 DOWN in affected (femoral) depot ########')
    dn = r[(r.fdr<0.05)&(r.log2FC_fem_vs_abd<0)].sort_values('log2FC_fem_vs_abd')
    print(dn.head(30)[['symbol','log2FC_fem_vs_abd','fdr','description']].round(3).to_string(index=False))
