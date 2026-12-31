#!/usr/bin/env python3
"""Is there a leg-depot address a drug could be aimed at?

A delivery target does not need to be lipedema-specific. It needs to be
*regionally* enriched and on the outside of a cell. So this script asks a
different question from the depot-paired analysis that preceded it:

  which genes are reproducibly higher in leg fat than in abdominal fat
  in BOTH the lipedema cohort and the non-lipedema control cohort,
  and are any of them cell-surface or matrix proteins?

Concordance across the two cohorts is the point here, not a confound. A gradient
that holds in women without lipedema is positional identity, which is exactly
what an address has to be: stable, and not dependent on disease stage.

Inputs  (already in this repository; no raw data needed)
  data-processed/depot-paired/lipedema_vs_GSE143448_control.csv
    - log2FC_fem_vs_abd, fdr : GSE274137, 9 women with lipedema, whole tissue
    - ctrl_log2FC, ctrl_p    : GSE143448, 10 women without, isolated adipocytes
  data-processed/depot-paired/femoral_vs_abdominal_{Pre,Post}.csv
    - the same lipedema contrast before and after ~9% weight loss

Outputs
  data-processed/depot-surfaceome/concordant_depot_markers.csv
  data-processed/depot-surfaceome/ecm_target_panel.csv

Run:  python3 -I methods/depot-surfaceome/depot_surface_targets.py
"""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC = os.environ.get('PROC_DIR', os.path.join(ROOT, 'data-processed'))
OUT = os.environ.get('OUT_DIR', os.path.join(PROC, 'depot-surfaceome'))
os.makedirs(OUT, exist_ok=True)
DP = os.path.join(PROC, 'depot-paired')

# Thresholds. The lipedema arm is held to FDR; the control arm only to a nominal
# p, because it is 10 women of a different cell preparation and is used here to
# ask "does this reproduce", not to make its own claim.
FDR, CTRL_P, MIN_EXPR = 0.05, 0.05, 3.0

# Hand-curated. Each is a protein that some real targeting technology already
# aims at, or a canonical component of the matrix those technologies bind.
PANEL = {
    'Fibroblast-activation / stromal surface targets':
        ['FAP', 'CD248', 'LRRC15', 'PDPN', 'THY1', 'PDGFRA', 'PDGFRB',
         'ITGA11', 'ITGB1', 'TNC', 'POSTN', 'COL11A1', 'FN1', 'MMP14',
         'SPARC', 'ACTA2'],
    'Collagens':
        ['COL1A1', 'COL1A2', 'COL3A1', 'COL4A1', 'COL5A1', 'COL5A2', 'COL6A1',
         'COL6A2', 'COL6A3', 'COL8A1', 'COL14A1', 'COL15A1', 'COL18A1'],
    'Crosslinking and stiffening':
        ['LOX', 'LOXL1', 'LOXL2', 'LOXL3', 'LOXL4', 'TGM2', 'PLOD1', 'PLOD2',
         'P4HA1', 'P4HA2'],
    'Hyaluronan, GAG, glycocalyx, sodium handling':
        ['HAS2', 'HAS3', 'HYAL1', 'HYAL2', 'HYAL3', 'CD44', 'VCAN', 'HSPG2',
         'SDC4', 'GPC1', 'GPC3', 'HS3ST2', 'CHST11', 'CHST14', 'SCNN1A',
         'SCNN1B', 'SLC9A1', 'ATP1A1', 'NFAT5', 'SGK1'],
    'Lymphatic and vascular address':
        ['PROX1', 'LYVE1', 'FLT4', 'VEGFC', 'VEGFD', 'NR2F2', 'CLDN5', 'PLVAP',
         'CAV1', 'MRC1', 'STAB1'],
    'Proteases and remodelling':
        ['MMP2', 'MMP9', 'MMP11', 'TIMP1', 'TIMP2', 'ADAMTS1', 'ADAMTS4',
         'ADAMTS5', 'CTSK'],
}

# Markers of the non-adipocyte compartments. Cases are whole tissue and controls
# are isolated adipocytes, so anything a myeloid cell makes can look depot-
# differential for reasons of sample composition. Flagged, not dropped.
MYELOID = {'MSR1', 'CLEC7A', 'CYBB', 'HAVCR2', 'FPR3', 'LILRB3', 'LILRB5',
           'P2RY13', 'SNX10', 'PIK3R5', 'CD180', 'MRC1', 'CD163', 'TREM2',
           'ITGAM', 'CSF1R', 'AIF1', 'TYROBP', 'FCER1G', 'PTPRC', 'CD68'}


def load(path, key='symbol'):
    with open(path) as fh:
        return {r[key]: r for r in csv.DictReader(fh)}


def f(row, k):
    try:
        return float(row[k])
    except (TypeError, ValueError, KeyError):
        return float('nan')


def main():
    joint = load(os.path.join(DP, 'lipedema_vs_GSE143448_control.csv'))
    pre = load(os.path.join(DP, 'femoral_vs_abdominal_Pre.csv'))
    post = load(os.path.join(DP, 'femoral_vs_abdominal_Post.csv'))

    rows = []
    for sym, r in joint.items():
        lfc, fdr = f(r, 'log2FC_fem_vs_abd'), f(r, 'fdr')
        clfc, cp = f(r, 'ctrl_log2FC'), f(r, 'ctrl_p')
        expr = f(r, 'mean_log2cpm')
        if not (fdr < FDR and cp < CTRL_P and lfc * clfc > 0 and expr > MIN_EXPR):
            continue
        rows.append({
            'symbol': sym,
            'direction': 'leg' if lfc > 0 else 'abdomen',
            'lipedema_log2FC': round(lfc, 3), 'lipedema_fdr': '%.3g' % fdr,
            'control_log2FC': round(clfc, 3), 'control_p': '%.3g' % cp,
            'min_abs_log2FC': round(min(abs(lfc), abs(clfc)), 3),
            'fold_change_smaller_arm': round(2 ** min(abs(lfc), abs(clfc)), 2),
            'mean_log2cpm': round(expr, 2),
            'post_weight_loss_log2FC':
                round(f(post.get(sym, {}), 'log2FC_fem_vs_abd'), 3)
                if sym in post else '',
            'myeloid_marker': 'yes' if sym in MYELOID else '',
            'description': r.get('description', ''),
        })
    rows.sort(key=lambda d: (d['direction'] != 'leg', -d['min_abs_log2FC']))

    p = os.path.join(OUT, 'concordant_depot_markers.csv')
    with open(p, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    up = [d for d in rows if d['direction'] == 'leg']
    print('%d concordant depot markers: %d leg-enriched, %d abdomen-enriched'
          % (len(rows), len(up), len(rows) - len(up)))
    print('largest leg-enriched fold change in the weaker arm: %.2fx (%s)'
          % (up[0]['fold_change_smaller_arm'], up[0]['symbol']))
    print('leg-enriched that are myeloid markers: %d of %d'
          % (sum(1 for d in up if d['myeloid_marker']), len(up)))
    print('wrote', p)

    panel = []
    for grp, genes in PANEL.items():
        for g in genes:
            r = joint.get(g)
            if r is None:
                panel.append({'panel': grp, 'symbol': g,
                              'note': 'not measurable in both datasets'})
                continue
            panel.append({
                'panel': grp, 'symbol': g,
                'mean_log2cpm': round(f(r, 'mean_log2cpm'), 2),
                'lipedema_log2FC': round(f(r, 'log2FC_fem_vs_abd'), 3),
                'lipedema_fdr': '%.3g' % f(r, 'fdr'),
                'control_log2FC': round(f(r, 'ctrl_log2FC'), 3),
                'control_p': '%.3g' % f(r, 'ctrl_p'),
                'pre_log2FC': round(f(pre[g], 'log2FC_fem_vs_abd'), 3) if g in pre else '',
                'post_log2FC': round(f(post[g], 'log2FC_fem_vs_abd'), 3) if g in post else '',
                'note': '',
            })
    p = os.path.join(OUT, 'ecm_target_panel.csv')
    cols = ['panel', 'symbol', 'mean_log2cpm', 'lipedema_log2FC', 'lipedema_fdr',
            'control_log2FC', 'control_p', 'pre_log2FC', 'post_log2FC', 'note']
    with open(p, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for d in panel:
            w.writerow({c: d.get(c, '') for c in cols})
    print('wrote', p)


if __name__ == '__main__':
    main()
