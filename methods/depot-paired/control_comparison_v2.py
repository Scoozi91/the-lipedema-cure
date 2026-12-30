#!/usr/bin/env python3
"""Is the lipedema depot effect specific to lipedema? (proper control cohort)

Controls: GSE143448 - isolated subcutaneous adipocytes, paired abdominal and
gluteofemoral depot, 10 premenopausal women WITHOUT lipedema (20 samples).
Cases:    GSE274137 - whole subcutaneous adipose, paired abdominal and femoral,
          9 women with lipedema.

Uses the NCBI-recomputed counts, whose GSM IDs link directly to the series
metadata, so the subject-numbering mismatch between the authors' spreadsheets
and GEO (documented in data-raw/GSE143448-notes.md) cannot affect anything here.

Sensitivity: GSM4259629 (Sub9, gluteofemoral) has markedly fewer genes detected,
so the whole Sub9 pair is dropped in a second pass.

Caveat that does not go away: controls are isolated ADIPOCYTES, cases are WHOLE
TISSUE. Whole tissue also contains stroma, endothelium and immune cells, so any
immune or vascular gene is not comparable between the two. Adipocyte-intrinsic
genes are.
"""
import os, numpy as np, pandas as pd
from scipy import stats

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


HERE = os.path.dirname(os.path.abspath(__file__))
GEO = RAW

# Sub1..Sub10, GEO order: ABD then GF, consecutive GSMs
PAIRS = [(f'Sub{i}', f'GSM{4259610 + 2 * i}', f'GSM{4259611 + 2 * i}') for i in range(1, 11)]
WEAK_SUBJECT = 'Sub9'            # GSM4259629 is the weaker gluteofemoral sample


def control_effect(drop=()):
    cnt = pd.read_csv(os.path.join(GEO, 'GSE143448_raw_counts_GRCh38.p13_NCBI.tsv.gz'),
                      sep='\t', index_col=0)
    ann = pd.read_csv(os.path.join(GEO, 'Human.GRCh38.p13.annot.tsv.gz'), sep='\t',
                      index_col=0, usecols=['GeneID', 'Symbol', 'EnsemblGeneID'])
    pairs = [p for p in PAIRS if p[0] not in drop]
    abd = [p[1] for p in pairs]
    gf = [p[2] for p in pairs]
    missing = [s for s in abd + gf if s not in cnt.columns]
    if missing:
        raise RuntimeError(f'samples not in counts file: {missing}')

    cpm = cnt / cnt.sum() * 1e6
    keep = ((cpm[abd] > 1).sum(axis=1) >= 3) | ((cpm[gf] > 1).sum(axis=1) >= 3)
    lg = np.log2(cpm[keep] + 1)
    A, G = lg[abd].values, lg[gf].values
    d = G - A
    t, p = stats.ttest_rel(G, A, axis=1)
    out = pd.DataFrame({'ctrl_log2FC': d.mean(axis=1), 'ctrl_t': t, 'ctrl_p': p},
                       index=lg.index)
    out['symbol'] = ann['Symbol'].reindex(out.index)
    out['ensembl'] = ann['EnsemblGeneID'].reindex(out.index)
    # BH
    o = np.argsort(out.ctrl_p.values); r = out.ctrl_p.values[o]
    q = np.minimum.accumulate((r * len(r) / (np.arange(len(r)) + 1))[::-1])[::-1]
    fdr = np.empty(len(r)); fdr[o] = np.clip(q, 0, 1)
    out['ctrl_fdr'] = fdr
    return out, len(pairs)


def lipedema_effect():
    lip = pd.read_csv(os.path.join(PROC, 'depot-paired', 'femoral_vs_abdominal_Pre.csv'), index_col=0)
    return lip.dropna(subset=['symbol']).drop_duplicates('symbol').set_index('symbol')


def compare(ctrl, lip, tag):
    c = ctrl.dropna(subset=['symbol']).drop_duplicates('symbol').set_index('symbol')
    m = lip.join(c[['ctrl_log2FC', 'ctrl_p', 'ctrl_fdr']], how='inner')
    m['interaction'] = m.log2FC_fem_vs_abd - m.ctrl_log2FC
    sig = m[m.fdr < 0.05]
    r_all = np.corrcoef(m.log2FC_fem_vs_abd, m.ctrl_log2FC)[0, 1]
    r_sig = np.corrcoef(sig.log2FC_fem_vs_abd, sig.ctrl_log2FC)[0, 1]
    same = ((sig.log2FC_fem_vs_abd > 0) == (sig.ctrl_log2FC > 0)).mean()
    print(f'\n### {tag}')
    print(f'  genes in both: {len(m):,}   lipedema-significant: {len(sig)}')
    print(f'  r, all genes                = {r_all:.3f}')
    print(f'  r, lipedema-significant     = {r_sig:.3f}')
    print(f'  same direction in controls  = {same:.1%}')
    return m, sig


def main():
    lip = lipedema_effect()
    ctrl, n = control_effect()
    print(f'Controls: GSE143448, {n} paired women, '
          f'{len(ctrl):,} genes passing expression filter')
    print(f'  control depot genes at FDR<0.05: {(ctrl.ctrl_fdr < 0.05).sum():,}')
    m, sig = compare(ctrl, lip, f'ALL {n} CONTROL WOMEN')

    ctrl2, n2 = control_effect(drop=(WEAK_SUBJECT,))
    m2, _ = compare(ctrl2, lip, f'SENSITIVITY: {n2} women, {WEAK_SUBJECT} pair dropped')

    print('\n--- key genes: lipedema vs control depot effect ---')
    genes = ['CYP19A1', 'GREB1', 'ESR1', 'HSD17B1', 'AKR1C1', 'AKR1C2', 'PIK3CG',
             'HPSE', 'HAS2', 'HS3ST2', 'PRG4', 'CA12', 'ANGPTL8', 'COL5A1',
             'CCN2', 'TREM2', 'CD163', 'MRC1', 'ITGAX', 'MARCO', 'CSF1R',
             'VEGFC', 'FLT4', 'HOXA5', 'ADRB1', 'HOXC12']
    k = m.reindex(genes)[['log2FC_fem_vs_abd', 'fdr', 'ctrl_log2FC', 'ctrl_p',
                          'interaction']]
    print(k.round(3).to_string())

    m.to_csv(os.path.join(OUT, 'lipedema_vs_GSE143448_control.csv'))
    print(f'\nwrote lipedema_vs_GSE143448_control.csv')

    # candidates: significant in lipedema, flat or opposite in controls
    cand = sig[(sig.ctrl_p > 0.1) |
               (np.sign(sig.log2FC_fem_vs_abd) != np.sign(sig.ctrl_log2FC))].copy()
    cols = ['log2FC_fem_vs_abd', 'fdr', 'ctrl_log2FC', 'ctrl_p', 'interaction']
    print('\n=== CANDIDATE LIPEDEMA-SPECIFIC DEPOT EFFECTS (top 30 by interaction) ===')
    print(cand.sort_values('interaction', ascending=False).head(30)[cols].round(3).to_string())
    print('\n=== ...and the other tail ===')
    print(cand.sort_values('interaction').head(12)[cols].round(3).to_string())
    cand.sort_values('interaction', ascending=False).to_csv(
        os.path.join(OUT, 'candidate_lipedema_specific.csv'))


if __name__ == '__main__':
    main()
