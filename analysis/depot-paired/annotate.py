import pandas as pd, sys
m = pd.read_csv('/home/user/lipdata/ens2sym.tsv', sep='\t', header=None,
                names=['ens','symbol','description']).drop_duplicates('ens').set_index('ens')
for tp in ('Pre','Post'):
    f = f'/home/user/lipdata/analysis/femoral_vs_abdominal_{tp}.csv'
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
