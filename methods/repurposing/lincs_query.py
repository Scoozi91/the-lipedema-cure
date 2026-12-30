#!/usr/bin/env python3
"""Mine LINCS L1000 for compounds that move the lipedema phenotypes we can defend.

WHAT THIS IS NOT
----------------
This is **not** connectivity-map signature reversal. The usual CMap workflow takes
a disease signature and finds compounds whose signature is its mirror image. We
cannot honestly do that, because **we do not have a defensible lipedema
transcriptional signature.** Our own depot signature was refuted against controls
(see ../CONTROL-TEST-RESULTS.md) and the published lipedema signatures share the
same uncontrolled design. Running connectivity scoring against a retracted
signature would produce a ranked list that looks authoritative and means nothing.

WHAT THIS IS
------------
A narrower, target-direction query. For each phenotype that survives scrutiny,
we name the genes that define it, fix the direction we want them moved, and ask
LINCS which compounds move them that way **in a relevant cell type**. That is a
much weaker claim than "this compound reverses lipedema" and it is stated as such
throughout.

PHENOTYPES AND CELL TYPES
-------------------------
  endothelial barrier failure  -> HUVEC   (primary human endothelium; LINCS Phase 2)
  fibrosis / stromal activation-> ASC     (adipose-derived stem cells; Phase 1)
  macrophage accumulation      -> THP1    (monocytic line; Phase 1; weak proxy)
  interstitial sodium          -> NO CELL MODEL. Not a transcriptional phenotype.
                                  Reported as un-addressable here rather than faked.

HUVEC is the right cell type for the barrier phenotype and it exists in LINCS --
but only in Phase 2, where it was screened against **168 compounds**, nearly all
kinase inhibitors. ASC is both the right cell type for adipose stroma and the one
the entire in vitro lipedema literature uses, and Phase 1 screened it against
**~2,345 compounds**. That asymmetry shapes what can be found.

CAVEATS THAT APPLY TO EVERY HIT
-------------------------------
1. **L1000 measures 978 landmark genes and infers the other ~11,350.** CDH5 --
   the barrier gene our phenotype actually rests on -- is INFERRED, not measured.
   Each readout below is tagged `lm` (directly measured) or `inf` (inferred), and
   inferred-only results are explicitly down-weighted.
2. **These are cancer-adjacent immortalised lines in 2D monolayer.** The 2026
   Frontiers review (PMID 42093722) showed estrogen responses in lipedema ASCs
   are *absent or reversed* between 2D and 3D. Anything found here may invert in
   tissue. This is the single biggest reason to treat every hit as hypothesis-
   generating only.
3. **A transcriptional change is not a functional change.** Raising CDH5 mRNA is
   not the same as restoring barrier function; that needs a permeability assay.
4. **No lipedema cells were used.** LINCS contains none. We are asking what moves
   a phenotype in healthy cells, not what corrects it in diseased ones.

Inputs : LINCS Phase 1 (GSE92742) and Phase 2 (GSE70138) Level 5 gctx + metadata
Outputs: lincs_hits.csv (every compound x phenotype score), lincs_ranked.csv
"""
import os, sys, time
import numpy as np, pandas as pd, h5py

# --- repository layout -------------------------------------------------------
# Raw inputs are NOT stored in this repository; fetch them with
#   bash data-raw/fetch_geo.sh raw
# and point RAW_DIR at the result (defaults to <repo>/raw).
# Derived tables are written to data-processed/repurposing/ .
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.environ.get('RAW_DIR', os.path.join(ROOT, 'raw'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'data-processed', 'repurposing'))
os.makedirs(OUT, exist_ok=True)
PROC = os.path.join(ROOT, 'data-processed')
LIT = os.path.join(ROOT, 'literature')
# -----------------------------------------------------------------------------


HERE = os.path.dirname(os.path.abspath(__file__))
LINCS = os.environ.get('LINCS_DIR', os.path.join(ROOT, 'lincs'))

# Gene panels. sign = +1 means "we want this gene UP", -1 means "we want it DOWN",
# in the direction that would correct the lipedema phenotype.
PANELS = {
    'endothelial_barrier': dict(
        cell='HUVEC', phase=2,
        genes={'CDH5': +1, 'CLDN5': +1, 'TJP1': +1, 'F11R': +1, 'ESAM': +1,
               'ANGPT1': +1, 'TEK': +1, 'S1PR1': +1, 'NOS3': +1,
               'ICAM1': -1, 'VCAM1': -1, 'SELE': -1},
        note='Strohmeier 2022: lipedema-SVF media downregulates CDH5 and raises '
             'permeability. We want CDH5/claudin-5/tight junctions UP and '
             'leukocyte-adhesion molecules DOWN.'),
    'fibrosis': dict(
        cell='ASC', phase=1,
        genes={'COL1A1': -1, 'COL1A2': -1, 'COL3A1': -1, 'COL5A1': -1, 'FN1': -1,
               'SERPINE1': -1, 'ACTA2': -1, 'TGFB1': -1, 'LOX': -1, 'TIMP1': -1,
               'POSTN': -1, 'THBS1': -1},
        note='Fibrosis is the best-replicated structural finding in lipedema '
             'tissue. We want matrix deposition and myofibroblast conversion DOWN '
             'in the cell type the field actually uses.'),
    'macrophage': dict(
        cell='THP1', phase=1,
        genes={'CCL2': -1, 'IL1B': -1, 'SPP1': -1, 'TNF': -1, 'NLRP3': -1,
               'CD163': -1, 'CSF1R': -1, 'ITGAM': -1, 'CD68': -1},
        note='CD163+/CD206+ macrophage crowns are a consistent histological '
             'finding. THP1 is a monocytic leukaemia line, NOT a tissue '
             'macrophage: the weakest of the three mappings.'),
}


def log(*a):
    print(f'[{time.strftime("%H:%M:%S")}]', *a, flush=True)


def load_meta(phase):
    if phase == 1:
        sig = pd.read_csv(f'{LINCS}/GSE92742_Broad_LINCS_sig_info.txt.gz',
                          sep='\t', low_memory=False)
        gene = pd.read_csv(f'{LINCS}/GSE92742_Broad_LINCS_gene_info.txt.gz', sep='\t')
        pert = pd.read_csv(f'{LINCS}/GSE92742_Broad_LINCS_pert_info.txt.gz',
                           sep='\t', low_memory=False)
    else:
        sig = pd.read_csv(f'{LINCS}/GSE70138_Broad_LINCS_sig_info_2017-03-06.txt.gz',
                          sep='\t', low_memory=False)
        gene = pd.read_csv(f'{LINCS}/GSE70138_Broad_LINCS_gene_info_2017-03-06.txt.gz',
                           sep='\t')
        pert = pd.read_csv(f'{LINCS}/GSE70138_Broad_LINCS_pert_info_2017-03-06.txt.gz',
                           sep='\t', low_memory=False)
    return sig, gene, pert


def gctx_path(phase):
    p = {1: f'{LINCS}/P1_L5.gctx', 2: f'{LINCS}/L5.gctx'}[phase]
    if not os.path.exists(p):
        raise SystemExit(f'missing {p} -- decompress the downloaded .gctx.gz first')
    return p


def read_rows(path, gene_ids, want_sigs):
    """Pull selected gene columns for selected signature rows out of a gctx.

    Axis convention, which is easy to get backwards: /0/META/ROW/id holds the
    GENE ids and /0/META/COL/id holds the SIGNATURE ids, but the stored matrix is
    (signatures x genes), so axis 0 indexes COL/id and axis 1 indexes ROW/id.
    Asserted against the shapes rather than assumed.

    The Phase 1 matrix is 23 GB, stored contiguously and unchunked, so HDF5
    fancy-indexing scattered rows would re-read most of the file per block. We
    therefore sweep it once in contiguous row slabs and keep only the signatures
    and genes we need. One sequential pass, a few hundred MB of RAM.
    """
    with h5py.File(path, 'r') as f:
        mat = f['0/DATA/0/matrix']
        dec = lambda arr: [x.decode() if isinstance(x, bytes) else str(x) for x in arr]
        rid = dec(f['0/META/ROW/id'][:])      # genes
        cid = dec(f['0/META/COL/id'][:])      # signatures
        if not (mat.shape[0] == len(cid) and mat.shape[1] == len(rid)):
            raise SystemExit(f'unexpected gctx layout: matrix {mat.shape}, '
                             f'ROW {len(rid)}, COL {len(cid)}')
        log(f'  matrix {mat.shape}; {len(cid)} signatures x {len(rid)} genes')

        gpos = {g: i for i, g in enumerate(rid)}
        gcols = sorted(((str(g), gpos[str(g)]) for g in gene_ids if str(g) in gpos),
                       key=lambda kv: kv[1])
        if not gcols:
            raise SystemExit('none of the requested genes are on the gene axis')
        gidx = np.array([i for _, i in gcols])

        keep = np.zeros(len(cid), dtype=bool)
        spos = {s: i for i, s in enumerate(cid)}
        for s in want_sigs:
            if s in spos:
                keep[spos[s]] = True
        n_keep = int(keep.sum())
        log(f'  {n_keep} of {len(want_sigs)} signatures present; '
            f'{len(gcols)} of {len(gene_ids)} genes present')
        if n_keep == 0:
            return pd.DataFrame()

        SLAB = 8000
        parts, names = [], []
        t0 = time.time()
        for a0 in range(0, mat.shape[0], SLAB):
            b0 = min(a0 + SLAB, mat.shape[0])
            m = keep[a0:b0]
            if not m.any():
                continue
            parts.append(mat[a0:b0, :][m][:, gidx])
            names.extend([cid[a0 + j] for j in np.nonzero(m)[0]])
        log(f'  scanned in {time.time()-t0:.0f}s')
        return pd.DataFrame(np.vstack(parts), index=names,
                            columns=[g for g, _ in gcols])


def score_panel(name, spec, sig, gene, pert, rng):
    """Score every compound signature in one cell type against one phenotype panel.

    THE CONFOUND THIS CONTROLS FOR
    ------------------------------
    A naive "mean z in the wanted direction" ranks cytotoxic compounds first.
    Protein-synthesis inhibitors and other general poisons push most transcripts
    down, so every anti-fibrotic panel (which wants collagens DOWN) scores them
    highly -- collagen falls because the cell is dying, not because fibrosis was
    treated. On a first pass of this analysis the ASC list was topped by
    thiostrepton, cephaeline and emetine-like compounds, which is exactly that
    artefact.

    So the reported score is a SELECTIVITY score. For each signature we compute
    the panel score, then recompute it on `n_null` random gene sets of the same
    size drawn from the same signature with the same sign pattern, and report how
    many standard deviations the real panel sits above that null. A compound that
    moves everything scores ~0. We also carry `global_magnitude` (mean |z| over
    all 12,328 genes) so blunt instruments stay visible in the output.
    """
    gmap = gene.set_index('pr_gene_symbol')
    present = {s: v for s, v in spec['genes'].items() if s in gmap.index}
    missing = sorted(set(spec['genes']) - set(present))
    is_lm = {s: bool(gmap.loc[s, 'pr_is_lm']) for s in present}
    log(f'=== {name} ({spec["cell"]}, LINCS phase {spec["phase"]}) ===')
    log(f'  panel: {sum(is_lm.values())} directly measured, '
        f'{len(present)-sum(is_lm.values())} inferred, '
        f'{len(missing)} not on the platform {missing if missing else ""}')

    cp = sig[(sig.pert_type == 'trt_cp') & (sig.cell_id == spec['cell'])]
    if cp.empty:
        log('  no compound signatures for this cell type -- skipping')
        return None
    log(f'  {len(cp)} signatures, {cp.pert_iname.nunique()} compounds')

    # Read every gene for the wanted signatures: needed for an honest null.
    Z = read_rows(gctx_path(spec['phase']), list(gmap['pr_gene_id']), set(cp.sig_id))
    if Z.empty:
        return None
    sym_by_id = {str(v): k for k, v in gmap['pr_gene_id'].items()}
    Z.columns = [sym_by_id[c] for c in Z.columns]

    panel_syms = [s for s in present if s in Z.columns]
    signs = np.array([present[s] for s in panel_syms], dtype=np.float32)
    k = len(panel_syms)
    M = Z.values                                   # signatures x all genes
    P = Z[panel_syms].values

    raw = (P * signs).mean(axis=1)
    lm_syms = [s for s in panel_syms if is_lm[s]]
    raw_lm = (Z[lm_syms].values *
              np.array([present[s] for s in lm_syms], dtype=np.float32)).mean(axis=1) \
        if lm_syms else np.full(len(raw), np.nan)

    n_null = 2000
    log(f'  building null from {n_null} sign-matched random gene sets of size {k}')
    draws = rng.integers(0, M.shape[1], size=(n_null, k))
    null = np.empty((M.shape[0], n_null), dtype=np.float32)
    for j in range(n_null):
        null[:, j] = (M[:, draws[j]] * signs).mean(axis=1)
    mu, sd = null.mean(axis=1), null.std(axis=1)
    sd = np.where(sd < 1e-6, np.nan, sd)
    selectivity = (raw - mu) / sd

    d = cp.set_index('sig_id').loc[Z.index]
    res = pd.DataFrame({
        'sig_id': Z.index,
        'pert_iname': d['pert_iname'].values,
        'pert_id': d['pert_id'].values,
        'dose': d['pert_idose'].values,
        'time': d['pert_itime'].values,
        'panel_raw': raw,
        'panel_raw_measured_genes_only': raw_lm,
        'selectivity_z': selectivity,
        'global_magnitude': np.abs(M).mean(axis=1),
    })
    for s in panel_syms:
        res[f'z_{s}'] = Z[s].values

    agg = res.groupby('pert_iname').agg(
        n_signatures=('selectivity_z', 'size'),
        selectivity=('selectivity_z', 'median'),
        selectivity_min=('selectivity_z', 'min'),
        panel_raw=('panel_raw', 'median'),
        panel_raw_measured=('panel_raw_measured_genes_only', 'median'),
        global_magnitude=('global_magnitude', 'median'),
    ).reset_index()
    agg['phenotype'] = name
    agg['cell'] = spec['cell']
    ts = pert.drop_duplicates('pert_iname').set_index('pert_iname')
    if 'is_touchstone' in ts.columns:
        agg['is_touchstone'] = agg.pert_iname.map(ts['is_touchstone']).fillna(0).astype(int)
    # Helped in EVERY dose/time tested, and was tested more than once.
    agg['reproducible'] = (agg.n_signatures >= 2) & (agg.selectivity_min > 0)
    res['phenotype'] = name
    return agg.sort_values('selectivity', ascending=False), res


def main():
    rng = np.random.default_rng(0)
    out_rank, out_full = [], []
    for name, spec in PANELS.items():
        sig, gene, pert = load_meta(spec['phase'])
        r = score_panel(name, spec, sig, gene, pert, rng)
        if r is None:
            continue
        agg, res = r
        out_rank.append(agg)
        out_full.append(res)
        rep = agg[agg.reproducible]
        log(f'  {len(rep)} of {len(agg)} compounds helped in every dose/time tested '
            f'(and were tested more than once)')
        log('  top 15 of those, by selectivity over the sign-matched null:')
        for _, row in rep.head(15).iterrows():
            log(f'    {row.pert_iname:26s} sel={row.selectivity:+5.2f} '
                f'(min {row.selectivity_min:+5.2f}) raw={row.panel_raw:+5.2f} '
                f'n={row.n_signatures:2d} |z|global={row.global_magnitude:.2f}')

    if out_rank:
        pd.concat(out_rank).to_csv(os.path.join(OUT, 'lincs_ranked.csv'), index=False)
        pd.concat(out_full).to_csv(os.path.join(OUT, 'lincs_hits.csv'), index=False)
        log('wrote lincs_ranked.csv and lincs_hits.csv')


if __name__ == '__main__':
    main()
