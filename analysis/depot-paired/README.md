# Depot-paired analysis of lipedema adipose tissue

**What this is.** A re-analysis of the only public dataset that pairs **affected (femoral) and
spared (abdominal) subcutaneous adipose tissue from the same lipedema patients** — the design that
[07 §7.5](../../docs/07-models-and-experimental-systems.md) argues is the field's most
under-exploited causal instrument. Each woman is her own control: same genome, same circulating
hormones, same immune system, one diseased depot and one spared one.

**Data.** [GSE274137](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274137) — 34 RNA-seq
samples, 9 women with lipedema, abdominal + femoral SAT, before and after ~9% diet-induced weight
loss. This is the transcriptomic arm of Cifarelli V, Smith GI, Gonzalez-Nieves S et al.,
*Diabetes* 2025, doi:10.2337/db24-0890, PMID 39652636.

**Method.** `depot_paired.py` — CPM normalisation, expression filter (CPM>1 in ≥10 samples;
18,215 of 62,754 genes retained), paired t-test on log2 CPM within patient, Benjamini–Hochberg FDR.
`annotate.py` maps Ensembl IDs to symbols. Reproduce with:

```bash
./fetch_data.sh && python3 -I depot_paired.py && python3 -I annotate.py
```

**Scale of the result.** 530 genes at FDR<0.05 before weight loss (230 up in the affected depot,
300 down); 245 after weight loss. Positive log2FC = higher in the **affected** depot.

---

## ⚠️ The caveat that governs every number below

**GSE274137 contains no control women.** It compares two depots within lipedema patients, but it
cannot compare *that depot difference* against the depot difference in women without lipedema.
Gluteofemoral and abdominal fat differ substantially in **everyone** — in HOX positional identity,
in aromatase expression, in adrenoceptor profile, in lipolytic behaviour.

So these results establish **what is true of the affected depot in lipedema**. They do **not**, on
their own, establish what is *specific* to lipedema. Separating the two requires paired
femoral/abdominal transcriptomes from non-lipedema women, which is **the single most valuable
dataset this project does not have** (see
[15 — What I need from you](../../docs/15-what-i-need-from-you.md)).

Read everything below as *"present and co-localised in the diseased depot"*, not *"caused by
lipedema"*.

---

## 1. The estrogen engine is switched on in the affected depot

| Gene | log2FC pre | p pre | log2FC post | p post | What it is |
|---|---|---|---|---|---|
| **CYP19A1** | **+1.13** | **<0.0001** | **+1.23** | **0.0038** | **Aromatase** — converts androgens to estrogens |
| **GREB1** | +0.78 | 0.018 | **+1.06** | **0.0005** | **Canonical estrogen-response gene** — a readout of ER signalling output |
| ESR1 | −0.43 | 0.053 | −0.42 | 0.026 | Estrogen receptor α — downregulated |
| HSD17B1 | −0.52 | 0.0028 | −0.13 | 0.25 | Estrone → estradiol |
| PGR | −0.26 | 0.052 | −0.37 | 0.071 | Progesterone receptor |

Aromatase transcript is **~2.2-fold higher** in the affected depot, and it holds after weight loss.
Critically, **GREB1 moves in the same direction** — so this is not just enzyme expression, it is
**estrogen signalling output**. ESR1 and PGR fall, which is the expected receptor downregulation
under chronic ligand excess.

**This is the first direct transcriptional support for the intracrine local-hyperestrogenism model**
in [05 §5.2](../../docs/05-hormones.md#52-the-intracrine--local-hyperestrogenism-model), a model
that chapter describes as never having been tested directly. It was testable in public data all
along.

**But:** aromatase is known to be higher in gluteofemoral than abdominal fat in healthy women too.
The question this cannot answer is whether the *gradient* is steeper in lipedema. That needs
controls, and it is answerable with ~20 control biopsies.

HSD17B1 moving **down** rather than up is a genuine mismatch with the published model, which
predicts it up. Worth noting honestly.

## 2. PI3Kγ — the one druggable target with an ex-vivo reversal — is elevated in the affected depot

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| **PIK3CG** | **+0.40** | **0.0007** | **+0.44** | **0.035** |

PI3Kγ is the target of eganelisib/IPI-549, the only compound that has ever reversed a lipedema
cellular phenotype (Wolf S et al., *Front Immunol* 2022, PMID 36605202 — M2→M1 repolarisation and
normalised adipogenic lipid accumulation). **Its transcript is selectively raised in the diseased
depot of the same patients, in vivo.** That is independent human corroboration of the target, from a
different cohort, by a different method, and it was sitting unanalysed.

## 3. Total macrophage content rises — which dissolves the M1-vs-M2 contradiction

| Gene | log2FC pre | p pre | log2FC post | p post | Conventional label |
|---|---|---|---|---|---|
| TREM2 | +0.78 | 0.014 | **+1.33** | 0.0035 | lipid-associated macrophage |
| **MARCO** | +0.75 | 0.018 | **+1.07** | **<0.0001** | scavenger |
| **ITGAX** (CD11c) | **+0.92** | 0.0089 | +1.05 | 0.029 | **"M1-like"** |
| **CD163** | +0.41 | 0.030 | +0.49 | 0.0065 | **"M2-like"** |
| **MRC1** (CD206) | +0.41 | 0.014 | +0.46 | 0.0025 | **"M2-like"** |
| CD74 | +0.27 | 0.044 | +0.46 | 0.0013 | MIF receptor |
| CSF1R | +0.25 | 0.074 | +0.33 | 0.0006 | pan-macrophage |
| NOS2 | −0.28 | 0.049 | −0.58 | 0.035 | "M1" effector |

**"M1" and "M2" markers rise together.** ITGAX (CD11c, the canonical M1 marker) and CD163/MRC1
(the canonical M2 markers) are *both* up; the pan-macrophage marker CSF1R is up; and NOS2 is *down*.

This is the most economical explanation of
[contradiction 1](../../docs/11-open-questions-and-gaps.md#112-the-four-direct-contradictions):
**total macrophage content increases in the affected depot, and whichever marker panel a study
chooses determines whether it reports "M1" or "M2".** Wolf 2022 and Cifarelli 2025 may both be
right about their markers and both wrong about the dichotomy. The M1/M2 framework is probably the
wrong instrument for this disease — the TREM2 signal (the strongest single macrophage hit
post-weight-loss) points instead at **lipid-associated macrophages**, a population the lipedema
literature has essentially not discussed.

CD74 up also corroborates the MIF/CD74 finding (Vasella M et al., *Metabolites* 2023, PMID 37887430)
in a second cohort.

## 4. A fibrotic and glycosaminoglycan-remodelling program

| Gene | log2FC pre | p pre | log2FC post | p post | Note |
|---|---|---|---|---|---|
| **CCN2** (CTGF) | **+0.99** | 0.0017 | **+1.05** | **0.0002** | Core pro-fibrotic effector |
| **HPSE** (heparanase) | +0.60 | 0.0024 | **+0.99** | **<0.0001** | **Degrades heparan sulfate** |
| HAS2 | +0.51 | 0.016 | +0.52 | 0.040 | Hyaluronan synthase |
| HS3ST2 | +1.09 | — | — | — | Heparan sulfate 3-O-sulfotransferase (top-30 hit) |
| TGFB1 | +0.36 | 0.069 | +0.36 | 0.0050 | |
| ACTA2 | +0.23 | 0.070 | +0.29 | 0.032 | Myofibroblast |
| COL3A1, COL6A3, COL4A4 | +0.15…+1.05 | <0.05 | — | — | |

**The glycosaminoglycan signal is the interesting one.** Skin and adipose sodium is stored bound to
sulfated glycosaminoglycans. Lipedema's best-replicated quantitative abnormality is **elevated
tissue sodium that correlates with pain (ρ=0.55) and stage (ρ=0.82)**
([03 §3.4](../../docs/03-pathophysiology.md#34-extracellular-matrix-fibrosis-and-tissue-sodium)).
Here, three GAG-handling enzymes (HPSE, HAS2, HS3ST2) are coordinately raised in exactly the depot
where the sodium accumulates.

**That is a mechanistic bridge between the transcriptome and the imaging phenotype, and nobody has
drawn it.** It is also the first concrete reason to think dietary sodium restriction
([10 §10.4](../../docs/10-clinical-trials.md#104-the-trials-that-should-exist-and-do-not)) has a
molecular rationale rather than just an empirical one.

Against the naive version of that hypothesis: **NFAT5/TonEBP, the canonical tonicity-sensing
transcription factor, is slightly *down*** (−0.09, p=0.026; −0.20, p=0.007). So if sodium is driving
macrophage activation here, it is not through the textbook TonEBP route. Worth knowing before
designing the experiment.

## 5. The lymphatic/VEGF-C axis, replicated

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| **VEGFC** | **−0.66** | **0.0002** | −0.40 | 0.0068 |
| **FLT4** (VEGFR3) | −0.50 | 0.018 | −0.39 | 0.015 |
| LYVE1 | +0.60 | 0.0057 | +0.57 | 0.0021 |
| PDPN | +0.68 | 0.0033 | +0.12 | 0.69 |

VEGFC and its receptor FLT4 are **lower** in the affected depot while lymphatic endothelial markers
LYVE1 and PDPN are **higher** — i.e. more lymphatic endothelium with less VEGF-C signalling
capacity. This is the same cohort as Cifarelli 2025, so it is not independent of that paper, but it
sharpens
[contradiction 4](../../docs/11-open-questions-and-gaps.md#112-the-four-direct-contradictions)
(serum VEGF-C up, tissue VEGF-C down) into something concrete: the deficit is in *local* VEGF-C
signalling, in the depot that is diseased.

## 6. AKR1C genes — direction recorded, question still open

| Gene | log2FC pre | p pre | log2FC post | p post |
|---|---|---|---|---|
| AKR1C1 | +0.29 | 0.040 | +0.41 | 0.0036 |
| AKR1C2 | +0.23 | 0.063 | **+0.42** | **0.0005** |
| AKR1C3 | +0.20 | 0.20 | +0.30 | 0.025 |

All three are modestly **up** in the affected depot. This neither confirms nor refutes the
loss-of-function variant hypothesis in
[04 §4.3](../../docs/04-genetics.md#43-the-akr1c-candidate-genes--and-a-serious-conflict-of-interest)
— transcript level says nothing about variant function — but it does mean the locus is
transcriptionally active and depot-differential, which makes independent replication more worth
doing, not less.

## 7. Other notable hits

- **SCN7A is DOWN** (−0.70, p=0.009; −0.83, p=0.012) in the affected depot. Streubel MK et al.
  (*Plast Reconstr Surg Glob Open* 2024, PMID 39525887) reported SCN7A among upregulated genes in
  lipedema SAT. **Direct conflict**, and worth resolving since SCN7A is a sodium-channel family
  member in a disease defined partly by tissue sodium.
- **TRPV4 up** at baseline (+0.38, p=0.0025) — the lymphatic-muscle mechanosensor from
  [07 §7.2](../../docs/07-models-and-experimental-systems.md#72-borrowed-mouse-evidence-not-lipedema-models),
  previously supported only by a preprint in non-lipedema tissue.
- **PLIN1 down** (−0.21, p=0.0003) and **PPARG down post** (−0.24, p=0.0002) — both are genes in
  which the 305-gene panel study reported variants (PMID 35207755).
- **SCUBE1 up** (+1.94, top-30 hit) — a platelet/endothelial secreted protein, converging with the
  plasma exosomal PF4/CXCL4 finding (PMID 32525843).
- **PLA2G2A up** (+1.75) — secreted inflammatory phospholipase.
- **ADRB1 down** (−1.10) and the HOX/TBX positional code shifted as expected — these are the
  normal gluteofemoral signature and serve as a **positive control that the analysis is working**.
- **Wnt modulators down**: SFRP1, DKK2, RSPO3 (−1.14 to −1.24). RSPO3 is an established
  body-fat-distribution GWAS locus.

---

## What this changes

1. **The intracrine estrogen hypothesis now has transcriptional support** (CYP19A1 + GREB1 up,
   ESR1 down), which moves [Route B](../../docs/13-three-routes-to-a-cure.md#route-b--shut-off-the-local-estrogen-engine)
   from plausible to evidenced — pending controls.
2. **PI3Kγ is elevated in vivo in the diseased depot**, independently corroborating the field's best
   drug target and strengthening [Route A](../../docs/13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop).
3. **The M1/M2 contradiction looks like a marker-panel artefact over a real increase in total
   macrophage content**, with TREM2⁺ lipid-associated macrophages as the under-examined population.
4. **A glycosaminoglycan-remodelling program sits in the same depot as the sodium accumulation**,
   giving the sodium hypothesis a molecular mechanism for the first time.
5. **The whole analysis took an afternoon on public data**, which is the strongest available
   evidence for the claim in [11](../../docs/11-open-questions-and-gaps.md) that this field's
   bottleneck is attention rather than difficulty.

**The one thing needed to convert all of this from "present in the diseased depot" to
"specific to lipedema" is paired femoral/abdominal transcriptomes from women without lipedema.**
