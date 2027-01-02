# Drug repurposing against the lipedema phenotypes we can actually defend

**[Read this as a website](https://scoozi91.github.io/the-lipedema-cure/findings/drug-repurposing.html)**

**Bottom line: the search is worth having run, and the honest yield is small.
One phenotype — fibrosis in adipose stem cells — gives a short list with real
candidates, led by pravastatin. One phenotype — endothelial barrier failure —
cannot be addressed by this data at all. One returns only dexamethasone, which we
already knew. One is not a transcriptional phenotype and was not faked.**

## What was done, and what was deliberately not done

### Not done: connectivity-map signature reversal

The standard CMap workflow takes a disease signature and finds compounds whose
transcriptional signature is its mirror image. **We cannot honestly do that,
because we do not have a defensible lipedema signature.** Our own depot signature
was refuted against ten control women
([control test](control-tests-and-retractions.md)), and the published lipedema
signatures share the uncontrolled design that caused it. Scoring compounds
against a retracted signature would produce a ranked list that looks
authoritative and means nothing.

### Done: target-direction queries in relevant cell types

For each defensible phenotype, name the genes that define it, fix the direction
we want them moved, and ask **which compounds move them that way in a cell type
that is actually relevant**. A much weaker claim, stated as such.

| Phenotype | Cell type | Compounds screened | Source |
|---|---|---|---|
| Endothelial barrier failure | **HUVEC** — primary human endothelium | **168** | LINCS Phase 2 (GSE70138) |
| Fibrosis / stromal activation | **ASC** — adipose-derived stem cells | **2,345** | LINCS Phase 1 (GSE92742) |
| Macrophage accumulation | **THP1** — monocytic line | **371** | LINCS Phase 1 |
| Interstitial sodium | **none exists** | — | — |

That LINCS contains both HUVEC and **adipose-derived stem cells** is genuine luck:
ASC is the exact cell type the entire in vitro lipedema literature uses
([16 §2c](../knowledge-base/16-models-to-build-or-adopt.md#2c-the-review-that-maps-this-whole-landscape)). The whole L1000 corpus
(25 GB, 591,697 signatures) was pulled from GEO rather than through clue.io.

## The artefact that had to be controlled for

A naive "mean z-score in the wanted direction" **ranks cytotoxic compounds
first**. Protein-synthesis inhibitors push most transcripts down, so any
anti-fibrotic panel — which wants collagens down — scores them highly: collagen
falls because the cell is dying, not because fibrosis was treated. On the first
pass of this analysis the ASC list was topped by **thiostrepton, cephaeline and
puromycin**, which is precisely that artefact.

The reported score is therefore a **selectivity** score: the panel score minus
the mean of the same score recomputed on **2,000 sign-matched random gene sets
drawn from the same signature**, divided by its standard deviation. A compound
that moves everything scores ~0. Every row also carries `global_magnitude` (mean
|z| across all 12,328 genes) so blunt instruments stay visible — thiostrepton's
is 1.03 and puromycin's 0.88 against ~0.5–0.6 for the clean hits.

A compound is called **reproducible** only if it was tested at more than one
dose/time and helped in **every** one.

## Fibrosis in adipose stem cells — the only productive panel

56 of 2,345 compounds were reproducible. Ranked by how much human safety data
already exists:

| Compound | Mechanism | Selectivity | Global \|z\| | Trials | Max phase |
|---|---|---|---|---|---|
| **pravastatin** | HMG-CoA reductase | **+2.85** (min +2.47) | 0.61 | **181** | **4** |
| **ruxolitinib** | JAK1/2 | +2.56 (min +2.07) | 0.46 | **458** | **4** |
| vinorelbine | vinca alkaloid (cytotoxic) | +2.29 | 0.54 | 564 | 4 |
| **saracatinib** | Src/Abl | **+4.71** (min +4.04) | 0.73 | 35 | **3** |
| enzastaurin | PKCβ | +2.40 | 0.51 | 51 | 3 |
| vorinostat | HDAC | +1.32 (min +0.51), **n=7** | 0.89 | 279 | 3 |
| GDC-0941 (pictilisib) | **PI3K** | +4.02 (min +3.42) | 0.86 | 17 | 2 |
| apigenin | flavonoid | +3.23 | 0.53 | 17 | 2 |
| GSK-429286A | **ROCK1/2** | +3.41 (min +3.15) | 0.60 | 0 | — |
| latrunculin-b | actin depolymeriser (tool) | +5.35 | 0.66 | 1 | — |

**Pravastatin is the pick.** Not because it scores highest — saracatinib and
GDC-0941 score higher — but because it is the only compound on the list that
combines a reproducible, selective, non-cytotoxic anti-fibrotic signal in the
right cell type with **four decades of human safety data in exactly the
population that gets lipedema**: middle-aged women, taken daily for years, with
known and manageable harms. Statins also have independent anti-fibrotic
literature in other tissues. If any compound here deserves an explant experiment,
it is this one.

Two mechanism classes are worth more than their individual compounds:

- **PI3K.** GDC-0941 scores +4.02. [Route A](../knowledge-base/13-three-routes-to-a-cure.md)
  already proposes **eganelisib (IPI-549, PI3Kγ)** on completely separate
  reasoning. Two independent lines pointing at the same node is the most
  interesting thing in this analysis.
- **ROCK.** GSK-429286A scores +3.41 and is a tool compound, but ROCK inhibitors
  are **approved** — ripasudil and netarsudil as eye drops, fasudil in Japan and
  China. ROCK inhibition is a textbook anti-fibrotic mechanism. The awkward fact,
  reported rather than buried: **fasudil itself scored −1.52** in this panel, on
  a single signature. Either the class effect is real and fasudil's one signature
  is noise, or the ROCK result is noise. One experiment would separate them.

## Endothelial barrier failure — LINCS cannot answer this

Only **5 of 168** compounds were reproducible, and all five are weak
(selectivity +0.55 to +1.92). Worse, **CDH5 — the gene the whole phenotype rests
on — is not directly measured by L1000.** It is computationally inferred from the
978 landmark genes. Of the barrier panel, only TJP1, NOS3 and ICAM1 are measured.

| Compound | Mechanism | Selectivity | Trials | Max phase |
|---|---|---|---|---|
| GDC-0879 | BRAF | +1.92 | 0 | — |
| NVP-BHG712 | EphB4 / VEGFR2 | +1.58 | 0 | — |
| OSI-930 | KIT / VEGFR2 | +1.02 | 2 | 1 |
| CGK-733 | ATM/ATR (tool, and a retracted mechanism) | +0.67 | 0 | — |
| **dacomitinib** | pan-EGFR | +0.55 | **55** | **4** |

Only dacomitinib has real human data, and it has the **weakest** effect of the
five. **The honest verdict is that this screen failed for this phenotype** — 168
mostly-kinase-inhibitor compounds against an inferred readout is not enough. The
barrier phenotype has to be attacked with the ECIS/transwell assay in
[Route A](../knowledge-base/13-three-routes-to-a-cure.md), not with public data.

A hypothesis I expected and that did **not** hold: Src inhibition. Src
phosphorylates VE-cadherin and drives its internalisation, so Src inhibitors
should protect the barrier. Saracatinib is strongly anti-fibrotic in ASC
(+4.71) — but in HUVEC it scores **−0.20**, and bosutinib (−1.04) and ponatinib
(−0.75) are also negative. Dasatinib has a high median (+2.16) but swings to
−1.41 at its worst dose, so it is not reproducible. **There is no Src
convergence.** Recorded because it was the most attractive story available and
the data does not support it.

## Macrophage accumulation — one hit, already known

**1 of 371** compounds was reproducible: **dexamethasone** (+1.36, min +0.60;
4,634 trials, phase 4). A glucocorticoid suppressing a myeloid inflammatory panel
is the most expected result possible. It is reassuring that the method finds it
and finds little else, but it adds nothing. THP1 is a monocytic leukaemia line,
not a tissue macrophage, and the CD163⁺/CD206⁺ crown phenotype in lipedema tissue
is not what THP1 models.

## Interstitial sodium — not addressable *by this method*, and not faked

The best-replicated abnormality in lipedema is raised tissue sodium on ²³Na MRI.
**There is no transcriptional readout for it and no relevant cell model in
LINCS.** A gene panel could have been assembled (SCNN1A/B/G, SLC9A1, NFAT5, SGK1,
AQP1/3) and it would have produced a ranked list. That list would have been
meaningless, so it was not produced.

> ### Correction, 2 January 2027
>
> **This section previously said the sodium phenotype was "not addressable" and
> that the only route to it was the dietary-restriction RCT. That was wrong**, and
> the error is worth naming precisely: it generalised from *"our tool cannot see
> it"* to *"nothing can move it"*. Everything above about LINCS stands. The
> conclusion drawn from it did not.
>
> **There is a drug class with randomised, placebo-controlled human evidence of
> lowering skin sodium**, and it was missed because this page only ever asked
> LINCS:
>
> | Trial | Design | Skin sodium | Muscle sodium |
> |---|---|---|---|
> | Karg MV, Schmieder RE et al., *Cardiovasc Diabetol* 2018, doi:10.1186/s12933-017-0654-z, PMID 29301520 | Randomised, double-blind, placebo-controlled crossover, 6 weeks per arm, n = 59 with full MRI | Dapagliflozin 10 mg: 24.5 → 22.7 A.U., **−5.8%, p = 0.013** vs baseline | 20.6 → 20.4, p = 0.801 |
> | Kolwelter J, Schmieder RE et al., *Clin Res Cardiol* 2023, doi:10.1007/s00392-022-02119-7, PMID 36289063 | Randomised 2:1, double-blind, placebo-controlled, parallel, 3 months, n = 72 mITT | Empagliflozin 10 mg: 22.9 → 21.6, **between-group difference p = 0.022** | between-group p = 0.536 |
>
> **What these two trials are not, stated as plainly as what they are:**
>
> - **Neither was in lipedema.** One enrolled people with type 2 diabetes
>   (mean age 60, 39% female), the other chronic heart failure with EF ≤ 49%.
>   Neither enrolled anyone for limb pain, neither measured limb pain, and
>   neither measured anything about adipose tissue. **Nothing here says what an
>   SGLT2 inhibitor does to a woman with lipedema.**
> - **Neither reports mmol/L.** Both give arbitrary units, so the changes cannot
>   be set against the 3.82 mmol/L reproducibility coefficient directly. Scaled
>   as a percentage onto lipedema's skin values, a 5.8% fall is roughly
>   **1 mmol/L — well inside that limit**, like nearly every other effect in this
>   literature.
> - **Karg was explicitly not powered for a between-group comparison.**
>   Kolwelter's between-group result is the stronger of the two and is the one to
>   cite. One significant between-group result in one 72-patient mechanistic
>   trial is a thread, not a finding.
> - **Mechanism is unresolved in both papers**, which cannot say whether skin
>   sodium fell from a tissue effect or from renal sodium handling, and both are
>   confounded by weight and glucose change.
> - **This is not a treatment suggestion.** SGLT2 inhibitors in non-diabetic
>   women carry genital mycotic infection and euglycaemic ketoacidosis risk, the
>   latter sharpened by how common carbohydrate restriction is among women with
>   lipedema. **No one should take one on the strength of this page.**
>
> **What makes it worth recording anyway** is the pattern rather than the size:
> both trials moved **skin** sodium and left **muscle** sodium alone, and
> skin-but-not-muscle, calf-but-not-forearm regional specificity is the same
> signature the lipedema imaging shows. The full reasoning, including why this
> may be a fluid effect rather than a store effect, is in
> [the-sodium-observation §7](the-sodium-observation.md#7-drugs-that-demonstrably-lower-tissue-sodium-in-humans).

The sodium phenotype is also addressed by the **dietary sodium-restriction RCT**
listed as a no-regret move in
[13](../knowledge-base/13-three-routes-to-a-cure.md) — cheap, randomised, and it
tests the thing directly — and, before any of it, by
[E-18](../proposed-experiments/05-conservative-treatment-mechanisms.md#e-18--separate-bound-from-free-sodium-in-the-lipedema-calf),
which asks which sodium pool is raised in the first place.

## How weak is all of this? Precisely this weak

In descending order of seriousness:

1. **These are primary and immortalised cells in 2D monolayer** — ASC and HUVEC
   are primary, THP1 is a leukaemia line. The 2026 Frontiers review
   (PMID 42093722) showed estrogen responses in lipedema ASCs are **absent or
   reversed** between 2D and 3D. Any hit here may invert in tissue. This alone
   makes every candidate hypothesis-generating only.
2. **No lipedema cells were used.** LINCS contains none. We asked what moves a
   phenotype in healthy cells, not what corrects it in diseased ones.
3. **A transcriptional change is not a functional change.** Lowering COL1A1 mRNA
   is not reduced fibrosis; that needs hydroxyproline or second-harmonic imaging.
4. **Most hits rest on two signatures** (two doses at one timepoint). `n=2` with
   consistent sign is the minimum bar, not a strong one. Vorinostat's `n=7` is
   the only well-sampled hit, and it is mid-table.
5. **Many panel genes are inferred, not measured.** Tagged per panel; the barrier
   panel is the worst affected.
6. **ClinicalTrials.gov counts measure familiarity, not efficacy.** A drug with
   400 trials is one we could test sooner, not one more likely to work.

## What would actually move this forward

A single experiment, not more data mining: **pravastatin, a ROCK inhibitor and
GDC-0941 on lipedema ASC spheroids or human adipose explants, read out by
hydroxyproline and collagen staining** — the 3D systems catalogued in
[16 §2b](../knowledge-base/16-models-to-build-or-adopt.md). Three arms, one control,
commercially available cells. That converts the whole list above from
"transcriptional hint in a cancer-adjacent line" into evidence or into nothing.

**That experiment is fully specified and costed in
[17 — What the experiment costs](../knowledge-base/17-what-the-experiment-costs.md)**:
~$8,300 in consumables, $30,000–75,000 to have a CRO run it, and not legally
doable by a private individual, because human primary cells require BSL-2
containment and institutional biosafety approval.

## Files

| File | What it is |
|---|---|
| `lincs_query.py` | Panels, selectivity scoring, the gctx reader |
| `annotate_safety.py` | ClinicalTrials.gov annotation of the shortlist |
| `lincs_ranked.csv` | Every compound × phenotype, scored |
| `lincs_hits.csv` | Per-signature detail including each panel gene's z |
| `safety_ranked.csv` | The shortlist with trial counts and max phase |

Reproduce: download GSE92742 and GSE70138 Level 5 from GEO, then
`python3 -I lincs_query.py && python3 -I annotate_safety.py`.
