# The sodium observation, examined

**Why this page exists.** Of everything in
[why-current-treatments-help](why-current-treatments-help.md), exactly one thread
was live: tissue sodium is the only measured abnormality in lipedema that a
conservative therapy has been shown to move. That page took the result at face
value. This one does not. It asks four questions:

1. **How is skin sodium actually measured, and how reproducible is the method?**
2. **Is the therapy effect bigger than the measurement's own noise?**
3. **What does the macrophage TonEBP→VEGF-C mechanism rest on in humans, rather
   than in mice?**
4. **Is there any lipedema tissue data on sodium handling at all beyond the two
   small imaging studies?** — including a new analysis of our own.
5. **Which sodium pool does the MRI signal actually come from, and does anything
   pharmacological move it?** — added 2 January 2027, after this page was asked
   whether the sodium observation points at a target of its own.

**Verdict in one line: the case–control sodium elevation is the most replicated
quantitative finding in lipedema and should be trusted; the claim that therapy
lowers it should not yet be, because the only lipedema therapy effect published
is smaller than the only published reproducibility limit for the measurement.**

**Verdict on sodium as a target, in one line: the elevation is most likely a
readout of mobile interstitial fluid rather than of a distinct storage pathology,
which makes it a good instrument and a poor target — and the single measurement
that would settle this (§6) has never been made in lipedema, while the drug class
that demonstrably moves skin sodium in humans (§7) has never been given to a
woman who has the disease.**

| Question | Answer |
|---|---|
| Is tissue sodium reliably elevated in lipedema? | **Yes, as far as three small cohorts from essentially one group can show it.** Skin and SAT, calf and not forearm, correlated with stage (ρ = 0.82) and pain (ρ = 0.55) |
| Do the studies agree on absolute values? | **No.** Control skin sodium is reported as 11.9, 14.4 and 12.3 mmol/L across three studies whose case–control *differences* are 3.0, 1.9 and 5.4 mmol/L. Between-study variation is the same size as the effect |
| Is the MLD sodium change bigger than measurement noise? | **No, on the only published yardstick.** MLD lowered skin sodium by **2.9 mmol/L** (PMID 42909292); the reproducibility coefficient for skin sodium in untreated controls at Vanderbilt is **3.82 mmol/L** (PMID 41883042) |
| Has any therapy cleared that bar? | **Yes — but in lymphedema, not lipedema.** Complete decongestive therapy reduced skin sodium by 4.32 mmol/L, explicitly above the 3.82 RPC; the adipose change (2.27) was below its own RPC of 5.83 |
| Does a ²³Na signal change prove a sodium *content* change? | **No.** After exercise, calf ²³Na image intensity rose 34 ± 7% while calculated sodium concentration did not change at all — the signal moved because sodium–macromolecular interaction moved (PMID 10813863) |
| Is the TonEBP→VEGF-C macrophage axis established in humans? | **No. It is established in mice.** In humans there are three correlational studies, one unavailable drug pilot, and one negative result |
| Has sodium ever been measured chemically in lipedema tissue? | **Never.** Every lipedema sodium datum in existence is an MRI measurement. No biopsy, no aspirate, no ion chromatography, no dry ashing, no tissue GAG quantification |
| Is the signal coming from the proposed GAG store? | **Mostly not, on the only human measurement that separates the pools.** In human dermis **>90% of sodium is bound** and colocates with the GAG scaffold — but bound sodium is largely lost to conventional clinical sequences, so what the lipedema scans report is weighted towards the **free, mobile** pool (PMID 34003801) |
| Do the kinetics fit a structural store? | **No.** Bonn's skin sodium fell 2.9 mmol/L after **one 60-minute** MLD session (PMID 42909292), and the authors themselves flag supine time as a possible contributor. A GAG scaffold does not unload in an hour; interstitial fluid does |
| Is tissue sodium addressable by any drug? | **Yes — and this page previously said no.** Two randomised placebo-controlled trials show **SGLT2 inhibitors lower skin sodium and not muscle sodium**: dapagliflozin −5.8% (PMID 29301520) and empagliflozin, between-group p = 0.022 (PMID 36289063). **Neither was in lipedema**, both were in cardiometabolic disease, and both report arbitrary units |
| Does our own depot data show a sodium-handling programme? | **No coordinated programme — but two specific things.** `XYLT1`, the rate-limiting GAG-initiation enzyme, is **up** in the affected depot (FDR 0.012); `VEGFC` is **down** (FDR 0.020). **Both are equally true in women without lipedema**, which changes what they mean rather than dismissing them |

New code: [`methods/sodium-handling/`](../methods/sodium-handling/). New table:
[`data-processed/sodium-handling/sodium_panel.csv`](../data-processed/sodium-handling/sodium_panel.csv).

---

## 1. What "tissue sodium" is, and how it is measured

²³Na MRI measures the sodium nucleus directly. Sodium's MR signal is ~10,000–20,000×
weaker than water's, so the method trades resolution and time for signal: large
voxels, short echo times, a dedicated sodium coil, and **calibration phantoms of
known sodium concentration placed in the field of view**, against which voxel
intensity is converted to a tissue sodium concentration (TSC) in mmol/L. In the
lipedema studies this is done at 3.0 T in the calf, with regions of interest drawn
in skin, subcutaneous adipose tissue and muscle (Crescenzi R et al., *Obesity*
2018, doi:10.1002/oby.22090, PMID 29280322).

Three technical facts that matter for reading any of the results below:

- **The number is not a chemical assay.** It depends on relaxation
  (²³Na T1 and T2* differ between 3 T and 7 T: Comparative analysis,
  *MAGMA* 2026, doi:10.1007/s10334-026-01404-0, PMID 42627565), on partial-volume
  effects at skin thicknesses near voxel size, on B0 correction, on phantom
  construction (Polyacrylamide Gel Calibration Phantoms for Quantification in
  Sodium MRI, *NMR Biomed* 2025, doi:10.1002/nbm.70056, PMID 40329665), and on
  nominal resolution and acquisition time (*NMR Biomed* 2026,
  doi:10.1002/nbm.70365, PMID 42503441).
- **Signal intensity and sodium content are not the same thing.** The single most
  important control in this literature is 25 years old: after ankle
  flexion–extension exercise, calf muscle **²³Na image intensity rose 34 ± 7%**
  and decayed with a 30-minute half-life, while **pulse-acquired spectra and the
  calculated sodium concentration did not change significantly**. The authors
  concluded the imaging change reflected "a change in sodium–macromolecular
  interaction rather than a change in tissue sodium content" (Bansal N et al.,
  *J Magn Reson Imaging* 2000, doi:10.1002/(sici)1522-2586(200005)11:5<532::aid-jmri9>3.0.co;2-#,
  PMID 10813863). **Any one-hour hands-on intervention is exactly the setting
  where this confound applies**, and no lipedema study has excluded it.
- **Reproducibility is adequate but not small relative to the effects being
  chased.**

| Reproducibility study | Tissue | Result |
|---|---|---|
| Taylor SL, Crescenzi RL et al., *Lymphat Res Biol* 2026, doi:10.1177/15578585261419376, PMID 41883042 | Leg **skin** and adipose, 16 untreated controls scanned twice | **Reproducibility coefficient 3.82 mmol/L (skin), 5.83 mmol/L (adipose)** |
| Gerhalter T, Nagel AM et al., *NMR Biomed* 2020, doi:10.1002/nbm.4279, PMID 32125054 | Lower-leg muscle, 3 T, 8 volunteers, two sites | Medium-term repeatability **CV 15%**, inter-site reproducibility **CV 9%**; differences **up to 4.9 mmol/L** between visits |
| Dyke JP et al., *Clin Imaging* 2018, doi:10.1016/j.clinimag.2018.07.010, PMID 30041116 | Calf muscle **and skin**, 30 subjects, same-day and 1-week rescan | High reliability and agreement; smallest real difference reported |
| Riemer F et al., *J Magn Reson Imaging* 2019, doi:10.1002/jmri.26705, PMID 30859655 | Brain, two sites, two vendors | CoVs 2–6% — **the brain is the easy case**: no skin, no fat, no partial volume at a 1–2 mm interface |

**So the honest summary of the method is: good enough to detect a ~50% group
difference, marginal for detecting a single patient's response to one therapy
session.**

---

## 2. Is the therapy effect bigger than the noise?

This is the question the first page did not ask, and the answer changes the
conclusion.

| Study | Disease | Change in skin sodium | Measurement limit | Clears it? |
|---|---|---|---|---|
| Nöll 2026, PMID 42909292, one 1-hour MLD session, n=15 | Lipedema | 17.7 → 14.8 = **−2.9 mmol/L** (p = 0.001) | 3.82 mmol/L RPC (Taylor, same tissue, different site) | **No** |
| Donahue 2022, PMID 34748408, 6 weeks multimodal PT, n=5 | Lipedema | Skin 14.2 → 13.0 = **−1.2 mmol/L** (p = 0.059); SAT 10.5 → 9.7 (p = 0.12) *(corrected 2 January 2027 from the full text; we had said this could not be checked)* | 3.82 mmol/L RPC (Taylor; same institution) | **No**, and not significant |
| Taylor 2026, PMID 41883042, ≥5 CDT sessions over 9.2 ± 5.6 weeks, n=11 | **Lymphedema** | **−4.32 mmol/L** (p = 0.027) | **3.82 mmol/L**, measured in this study's own controls | **Yes, by design** |

Three caveats, in both directions:

- **A reproducibility coefficient is not transferable between sites.** Taylor's
  3.82 mmol/L comes from a Vanderbilt protocol; Nöll's measurement is a Bonn
  protocol at 3 T with a different sequence. The comparison is indicative, not
  decisive. **But it is the only published yardstick for skin TSC in a limb, and
  nobody has published a Bonn one.**
- **Nöll's within-subject p-value was 0.001.** A paired change can be
  statistically reliable within a cohort while being smaller than the
  test–retest limit for an individual. That makes it a plausible group-level
  signal and an unusable individual biomarker — and it means the result needs
  replication at a site that has published its own RPC.
- **The lymphedema result is the one to build on.** Taylor et al. did the thing
  the field should copy: they scanned untreated controls twice to establish the
  reproducibility limit *first*, then asked whether therapy exceeded it, and
  reported honestly that skin cleared the bar and adipose did not.

**Conclusion of this section.** "Conservative therapy lowers tissue sodium in
lipedema" is currently supported by one effect below the method's published
reproducibility limit, one five-patient single-arm study whose changes are not
significant, and one properly designed result in a different disease. That is a
hypothesis worth a trial. It is not an established fact, and
[why-current-treatments-help](why-current-treatments-help.md) now says so.

---

## 3. The macrophage TonEBP→VEGF-C axis: mouse strength, human weakness

**In mice, this is as good as mechanism gets.** High salt loads skin
interstitium hypertonically; mononuclear phagocytes infiltrate, activate
TonEBP/NFAT5, bind the *Vegfc* promoter and secrete VEGF-C, which expands the
cutaneous lymph capillary network and clears the electrolyte; deplete the
phagocytes or trap VEGF-C with soluble VEGFR3 and blood pressure rises
(Machnik A, Titze J et al., *Nat Med* 2009, doi:10.1038/nm.1960, PMID 19412173).
Myeloid-specific TonEBP deletion, VEGFR3 blockade and keratinocyte sVEGFR3
overexpression each reproduce it (Wiig H et al., *J Clin Invest* 2013,
doi:10.1172/JCI60113, PMID 23722907). Cutaneous Na⁺ storage also boosts
macrophage antimicrobial function through the same osmotic-response machinery
(Jantsch J et al., *Cell Metab* 2015, doi:10.1016/j.cmet.2015.02.003,
PMID 25738463).

**In humans, every link is weaker, and one is negative.**

| Human evidence | What it shows | Limitation |
|---|---|---|
| Dahlmann A, Titze J et al., *Kidney Int* 2015, doi:10.1038/ki.2014.269, PMID 25100048 | In 24 haemodialysis patients and 27 controls: tissue sodium rises with age while **circulating VEGF-C falls**; after dialysis, patients with low VEGF-C (2.3 ng/mL) had **higher skin sodium (24.3 mmol/L) than those with high VEGF-C (4.1 ng/mL, 18.2 mmol/L)** | Correlational, cross-sectional within an intervention, plasma not tissue VEGF-C |
| Chachaj A, Szuba A et al., *Adv Med Sci* 2023, doi:10.1016/j.advms.2023.08.001, PMID 37639949 | **Human skin biopsies:** hypertensive patients with higher skin Na⁺ had **greater lymphatic vessel density**; skin water correlated with **NFAT5, VEGF-C and PDPN** mRNA, which were strongly mutually correlated | **Hypertensive and control groups did not differ in skin Na⁺ at all.** The axis's components co-vary in human skin; the disease association does not replicate |
| Selvarajah V et al., *Hypertension* 2017, doi:10.1161/HYPERTENSIONAHA.117.10003, PMID 28974570 | 7-day salt loading raised skin Na⁺:K⁺ (2.91 → 3.12, p = 0.01) | **Plasma VEGF-C did not change.** The human buffering response, if it exists, is not visible in plasma |
| Markó L, Müller DN et al., *Hypertension* 2022, doi:10.1161/HYPERTENSIONAHA.122.19079, PMID 35189705 | A pilot study of skin sodium during **sunitinib** (a VEGFR inhibitor) in renal cancer — the nearest thing to a human pharmacological test of the axis | **We could not access its content**: it is a letter with no abstract in PubMed or Europe PMC, so we state only that it exists and take no direction of effect from it |
| Thowsen IM, Wiig H et al., *J Physiol* 2022, doi:10.1113/JP282715, PMID 35377950 | In two rat salt models, Na⁺ moved **intracellularly** and was **not** osmotically inactivated by glycosaminoglycans | Rats, and it contradicts the GAG-store half of the model outright |
| Hanson P et al., *JCI Insight* 2021, doi:10.1172/jci.insight.145470, PMID 34003801 | **Human skin biopsies, 9 T2D and 8 controls:** triple-quantum-filtered ²³Na found **>90% of dermal sodium bound**, colocating with the GAG scaffold — the strongest human support the storage hypothesis has, and the direct counterweight to Thowsen | Ex vivo at 9.4 T, 17 people, different biopsy sites between groups; and see §6a for what it implies about every clinical scan in this disease |

**So the chain "sodium → macrophage TonEBP → VEGF-C → lymphatic clearance" is a
mouse chain with human fragments.** In lipedema specifically it has never been
tested in any form: no TonEBP/NFAT5 staining, no tissue VEGF-C protein, no
VEGFR3 assessment against measured sodium, in any published lipedema study we can
find.

---

## 4. What lipedema sodium data actually exists

**All of it, exhaustively.** PubMed returns 11 records for
`(lipedema OR lipoedema)[tiab] AND sodium` (queried 2026-12-31). Four are the
imaging studies; one is the mast-cell paper, where "sodium" is sodium
cromoglycate; one is post-liposuction **serum** electrolytes; the rest are
reviews mentioning lipedema in passing, including a useful cross-disease scoping
review (Chattopadhyay A, Abuabara K et al., *Clin Exp Dermatol* 2023,
doi:10.1093/ced/llad080, PMID 36970766), which notes that skin sodium is raised
in hypertension, diabetes, ESRD, multiple sclerosis, systemic sclerosis, atopic
dermatitis, psoriasis **and** lipoedema — i.e. **raised skin sodium is not
specific to lipedema**, which matters for anyone proposing it as a diagnostic.

The four imaging studies:

| Study | n | Finding |
|---|---|---|
| Crescenzi 2018, PMID 29280322 | 10 vs 11 matched controls | Skin **14.9 ± 2.9 vs 11.9 ± 2.0** mmol/L (p = 0.01); SAT **11.9 ± 3.1 vs 9.4 ± 1.6** (p = 0.04); skin sodium correlated with calf fat/water (ρ = 0.54) |
| Crescenzi 2020, PMID 32270924 | 15 vs matched controls | Calf skin **16.3 ± 2.6 vs 14.4 ± 2.2** (p = 0.04), calf muscle 20.3 vs 18.3 (p = 0.03); **forearm not different**; pain ρ = 0.55, stage ρ = 0.82 |
| Petersen 2020, PMID 32568462 | — | **Brain sodium normal**; grey-matter cerebral blood flow elevated |
| Nöll 2026, PMID 42909292 | 15 lipedema, 13 lymphedema, 5 controls | Skin **17.7 vs 12.3** (p < 0.001), below lymphedema's 32.1 |

**Read the absolute numbers across the table.** Control skin sodium is 11.9, then
14.4, then 12.3 mmol/L. Lipedema skin sodium is 14.9, then 16.3, then 17.7. The
*differences* within each study (3.0, 1.9, 5.4) are the same size as the
*disagreements between* studies. This is exactly what the reproducibility
literature in §1 predicts, it is not evidence against the finding, and it does
mean **no absolute threshold can be used diagnostically across sites.** The
within-study case–control direction has now replicated three times, twice in one
group and once independently in Bonn, and the regional specificity (calf yes,
forearm no, brain no) is the strongest argument that it is real rather than a
scaling artefact.

**And then the hole.** Lipedema liposuction removes a mean **6,111 mL of the
affected tissue per treatment course** ([09 §9.1](../knowledge-base/09-treatments.md#91-liposuction--the-only-level-1-evidence)).
Tissue sodium can be measured chemically — by dry ashing or ion chromatography,
as every animal and human biopsy study in §3 did
(Titze 2004, PMID 14975935; Fischereder 2017, PMID 28446462). **Nobody has ever
put a sample of lipedema aspirate through either.** There is no chemical
measurement of sodium in lipedema tissue in existence, no measurement of its
glycosaminoglycan content, and therefore no test of whether the MRI signal
reflects what the GAG hypothesis says it reflects — in a disease where the raw
material is produced by the litre, in theatre, and discarded.

---

## 5. Our own data: is there a sodium-handling programme in the affected depot?

[`methods/sodium-handling/sodium_panel.py`](../methods/sodium-handling/sodium_panel.py)
tests a **pre-specified** 67-gene panel — osmotic sensing and TonEBP targets, the
VEGF-C/lymphatic arm, sodium transport and mineralocorticoid signalling,
GAG-synthesis enzymes and core proteoglycans, plus myeloid markers as a
composition control — in the paired femoral-vs-abdominal contrast of GSE274137
(9 women, affected vs spared depot, before and after ~9% weight loss). Statistics
follow [`methods/depot-paired`](../methods/depot-paired/) exactly, with
Benjamini-Hochberg across all 15,564 expressed genes, and every gene is then
joined to **the same contrast in women without lipedema**, which this repository
had already computed. **Without that control column a depot difference means
nothing here** — see
[control-tests-and-retractions](control-tests-and-retractions.md).

**60 of 67 panel genes are detected. Eight pass genome-wide FDR < 0.05.**

| Gene | Panel | Lipedema log2FC | FDR | Control log2FC | Control p | Reading |
|---|---|---|---|---|---|---|
| **XYLT1** | GAG initiation | **+0.62** | **0.012** | +0.43 | 0.069 | Concordant with controls |
| **VEGFC** | VEGF-C arm | **−0.65** | **0.020** | **−0.72** | **0.005** | **Equally down in controls** |
| MSR1 | myeloid | +0.90 | 0.027 | +0.98 | 0.011 | Composition; concordant |
| SLC5A3 | TonEBP target | −0.81 | 0.034 | −0.34 | 0.158 | Concordant direction |
| B4GALT7 | GAG initiation | +0.30 | 0.034 | +0.03 | 0.900 | Flat in controls |
| AQP3 | TonEBP target | +0.58 | 0.036 | +0.40 | 0.031 | Concordant |
| AKR1B1 | TonEBP target | +0.28 | 0.041 | −0.00 | 0.993 | Flat in controls |
| SDC4 | proteoglycan | +0.38 | 0.046 | −0.01 | 0.983 | Flat in controls |

And the things that are **not** there:

- **NFAT5 itself is flat** (log2FC −0.07, FDR 0.31) — no transcriptional evidence
  of an osmotic-stress response in the affected depot, and TonEBP acts by nuclear
  translocation rather than by transcript abundance, so this is a weak test of a
  mechanism that needs protein localisation to be tested properly.
- **The TonEBP target set does not move together.** SLC5A3 down, AKR1B1 up, AQP3
  up, SLC6A6 up, HSPA4L flat, AQP1 flat. That is not a coordinated osmotic
  programme; it is scatter.
- **Epithelial sodium channels and the mineralocorticoid axis are flat or
  near-absent**: SCNN1A/B/G, NR3C2, SLC9A1, SLC12A2, WNK1, STK39 all
  non-significant, most barely expressed. **SCN7A**, the atypical sodium channel
  reported as a lipedema DEG (Streubel 2024, PMID 39525887, via
  [03 §3.9](../knowledge-base/03-pathophysiology.md#39-transcriptomic-and-epigenetic-landscape)),
  is **lower** in the affected depot here (−0.71, p = 0.009) and barely expressed
  (mean log2CPM 1.22), and it is concordant in controls.
- **No hyaluronan programme.** HAS1 undetected, HAS2 +0.53 (FDR 0.12, flat in
  controls), HAS3 −0.38, HYAL1 and HYAL2 both down. Consistent with
  [targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md), and with the
  complete absence of any hyaluronan measurement in lipedema.

### 5a. The two results worth keeping, and what they actually mean

**XYLT1.** Xylosyltransferase-1 catalyses the first and rate-limiting step of
glycosaminoglycan chain initiation. It is **the specific gene Fischereder et al.
found correlated with tissue sodium concentration in human arteries**
(PMID 28446462), and GAG chain polymerisation is Titze's proposed sodium store
(PMID 14975935). Finding it as the single most significant gene in a
pre-specified sodium panel, in the affected depot, is the kind of convergence
this repository exists to look for. **It is also +0.43 in women without lipedema
(p = 0.069)** — concordant in direction, non-significant in a cohort that size.
So the parsimonious reading is **positional, not pathological**: leg fat makes
more GAG linker enzyme than abdominal fat in women generally.

**VEGFC.** Down in the affected depot (−0.65, FDR 0.020) — which independently
reproduces the direction Cifarelli reported for thigh tissue VEGFC
(PMID 39652636) and sits alongside FLT4 down (−0.50, p = 0.018). **But it is down
just as far in control women (−0.72, p = 0.005).**

That kills the reading the first version of this work proposed — that lipedema
tissue shows a *blunted* macrophage buffering response — and replaces it with
something more interesting and more consistent with the rest of this repository:

> **Gluteofemoral fat is constitutionally a low-VEGF-C, high-GAG-initiation
> depot, in everyone.** If VEGF-C is the clearance arm for interstitial
> electrolyte and GAG chains are the store, then the leg is the depot with the
> smallest clearance capacity and the largest store — before any disease exists.
> That is a *positional* explanation for why tissue sodium in lipedema is
> regional: calf yes, forearm no, brain no (PMID 32270924, 32568462). It is the
> same answer this repository reached about targeting: the thing that makes leg
> fat different is positional identity, written in HOX genes
> ([targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md)).

**This is a hypothesis generated by a post-hoc reading of a pre-specified panel,
in nine women, against a ten-woman control cohort of isolated adipocytes rather
than whole tissue.** It predicts things that can be checked (§6), and it should
not be quoted as a finding.

### 5b. What this analysis cannot do

- **Composition.** Femoral samples carry ~8.1 percentage points more myeloid
  content than the same woman's abdominal sample
  ([depot-surfaceome](../data-processed/depot-surfaceome/)). Every myeloid row in
  the panel behaves accordingly (MSR1, ITGAX, TREM2, MRC1, CD163 all up), and
  genes expressed by macrophages elsewhere in the panel inherit that confound.
- **The control arm is cells, not tissue.** GSE143448 is isolated adipocytes;
  GSE274137 is whole tissue. "Flat in controls" can therefore mean "made by a
  cell type the control preparation discarded" — which is precisely how this
  repository's earlier candidate list died.
- **Transcript abundance is not sodium.** A store does not need a synthesis
  programme, and TonEBP works by translocation. A negative transcriptional result
  here is close to uninformative about the tissue's actual sodium handling, which
  is why §4's chemical measurement is the experiment that matters.

---

## 6. Which sodium pool is being measured, and what the kinetics say

This section exists because the page was asked a question it had not directly
answered: **if tissue sodium is the best-replicated abnormality in the disease,
is sodium itself something to target?** Answering it requires knowing which
sodium the scanner is seeing.

### 6a. Most skin sodium is bound, and most of it is invisible

The Titze model says sodium is stored osmotically inactive on the negatively
charged glycosaminoglycan scaffold of the dermis. **That has now been measured
directly in human skin**, and the result cuts two ways at once.

Hanson P et al., *JCI Insight* 2021, doi:10.1172/jci.insight.145470, PMID 34003801,
took skin biopsies from 9 people with type 2 diabetes and 8 euglycaemic controls
(statistics on 19 and 14 biopsies) at lower-limb amputation or abdominal skin
reduction, and applied **triple-quantum-filtered (TQF) ²³Na MRI and MRS at
9.4 T**, which separates sodium bound to macromolecules from free sodium in
solution, with ICP-MS for total sodium and Alcian blue for GAG distribution.

- **>90% of human dermal sodium is in the bound state**, and it colocates with
  the GAG scaffold. This is the strongest direct support the storage hypothesis
  has in human tissue, and it sits opposite Thowsen's rat result in §3.
- **MRI-derived concentrations badly undercount it.** The paper reports 41 mM
  free and 26 mM bound against an ICP-MS total of ~76 mM, and attributes the gap
  to signal loss from the bound pool. The authors state plainly that clinical
  3 T scanners may not detect the features they observed.
- In type 2 diabetes, **bound** sodium and the bound:free ratio were lower while
  **total** sodium by ICP-MS was unchanged — a redistribution between pools that
  a conventional scan would misread as "no difference" or, depending on
  weighting, as a rise.

**The consequence for every lipedema number on this page.** All four lipedema
imaging studies used conventional single-quantum ²³Na sequences on clinical 3 T
scanners. On Hanson's evidence, those sequences are weighted towards the
**free, mobile** fraction and lose much of the bound store. So "tissue sodium
concentration" in the lipedema literature is not a measurement of the proposed
GAG repository. It is closer to a measurement of mobile interstitial sodium —
which is to say, of interstitial fluid.

Caveats, stated plainly: this is **ex vivo, vacuum-packed tissue at 9.4 T in 17
people**, the control and diabetic biopsies came from different body sites, TQF
may overestimate the bound fraction because fast-exchanging sodium passes the
filter, and no part of it was done in lipedema.

### 6b. The kinetics point the same way

Put §2's therapy table next to §6a and the two agree.

| Observation | Time to change | What can change that fast |
|---|---|---|
| Nöll 2026 (PMID 42909292): skin sodium 17.7 → 14.8 mmol/L | **One 60-minute MLD session** | Fluid redistribution. The authors' own limitation 5 names the extra supine time before the second scan as a possible contributor |
| Bansal 2000 (PMID 10813863): calf ²³Na image intensity +34 ± 7%, decaying with a 30-minute half-life, **with no change in calculated sodium concentration** | Minutes of ankle exercise | A change in sodium–macromolecular interaction, explicitly not in content |
| Taylor 2026 (PMID 41883042): skin sodium −4.32 mmol/L in lymphedema | **≥5 CDT sessions over 9.2 ± 5.6 weeks** | Either pool |

**A glycosaminoglycan scaffold is a structural feature of the dermal matrix. It
does not assemble or disassemble in an hour.** Whatever fell during that single
massage session was not the store. Taken with §6a, the parsimonious reading of
the whole lipedema sodium literature is:

> **The raised ²³Na signal in lipedema legs is most consistent with a raised
> mobile interstitial sodium pool — i.e. with interstitial fluid load on a
> lymphatic bed that is already abnormal in this disease — rather than with a
> distinct sodium-storage pathology.**

That is a deflating conclusion for "sodium as a target", and it should be read
as deflating. It is **not** a reason to discount the measurement: if it indexes
interstitial fluid load regionally, non-invasively and in a way that tracks stage
(ρ = 0.82 and r = 0.775 in two independent cohorts), it is the best quantitative
instrument the field has. **Instrument, not target.**

It also makes a prediction that can falsify it — S6 in §8.

### 6c. What this does and does not do to the pain correlation

The coordinator's brief asked whether the pain correlation is plausible or the
kind of thing a small sample throws up. The fair answer is **more plausible than
a single small study deserves, for one specific reason**: it has appeared twice
in cohorts of 15 women, from groups on different continents, at near-identical
magnitude — ρ = 0.55 (PMID 32270924) and r = 0.656 (PMID 42909292) — and the
stage correlation did the same (ρ = 0.82, r = 0.775).

Three things still hold it back, and none are resolved by replication:

- **Neither study corrected for multiple comparisons**, and both tested several
  correlations in the same cohort.
- **Stage is the stronger correlate of the two, and stage and pain are not
  independent.** A sodium–pain association mediated entirely by "how advanced
  the leg is" would look exactly like this. No study has adjusted pain for stage.
- **The Donahue PT study is the natural test and it fails to support a coupling.**
  Pain fell from 4.6 to **0.0 in all five participants** while skin sodium fell
  1.2 mmol/L, non-significantly (p = 0.059) and far inside the 3.82 mmol/L
  reproducibility limit (PMID 34748408). Pain and sodium did not move together;
  pain moved and sodium barely did. Nöll reports the same shape acutely — NRS 2 → 0
  after one session. **Unblinded hands-on therapy with a pain endpoint is the
  setting where a placebo response is largest**, which is the more economical
  explanation for a whole cohort hitting zero.

**So: a real cross-sectional association, replicated; no evidence of a
longitudinal coupling; and a credible confound (stage) that nobody has adjusted
for.**

---

## 7. Drugs that demonstrably lower tissue sodium in humans

[drug-repurposing](drug-repurposing.md) stated that the sodium phenotype is
**"not addressable"** pharmacologically and that the only route to it is the
dietary-restriction trial. **That was wrong, and this section corrects it.** Two
randomised placebo-controlled trials have lowered skin sodium with a drug.

| Trial | Design | Population | Skin sodium | Muscle sodium |
|---|---|---|---|---|
| Karg MV, Schmieder RE et al., *Cardiovasc Diabetol* 2018, doi:10.1186/s12933-017-0654-z, PMID 29301520 | Randomised, double-blind, placebo-controlled **crossover**, 6 weeks each arm, n = 59 with full MRI (NCT02383238) | Type 2 diabetes, mean age 60, 39% female | Dapagliflozin 10 mg: **24.5 ± 7.2 → 22.7 ± 6.4 A.U., −5.8%, p = 0.013** vs baseline; placebo p = 0.314 | 20.6 → 20.4, **p = 0.801** |
| Kolwelter J, Schmieder RE et al., *Clin Res Cardiol* 2023, doi:10.1007/s00392-022-02119-7, PMID 36289063 | Randomised 2:1, double-blind, placebo-controlled, **parallel**, 3 months, n = 72 mITT | Chronic HF, NYHA II–III, EF ≤ 49% | Empagliflozin 10 mg: **22.9 ± 6.1 → 21.6 ± 6.1, p = 0.013**; **between-group difference −2.1 ± 0.9, p = 0.022** | Between-group **p = 0.536** |

**Read the limitations before reading the result.**

- **Neither trial was in lipedema, and neither enrolled anyone for leg pain.**
  One was type 2 diabetes, the other heart failure. Nothing here tells us what an
  SGLT2 inhibitor does to a woman with lipedema, to lipedema pain, or to leg fat.
- **Both report arbitrary units, not mmol/L.** The changes cannot be compared
  against the 3.82 mmol/L reproducibility coefficient in §2 directly. Scaled as a
  percentage onto lipedema's skin values (~16–18 mmol/L), a 5.8% fall is roughly
  **1 mmol/L — well inside that limit**, like every other drug or therapy effect
  on this page except the lymphedema CDT course.
- **Karg was explicitly not powered for a between-group comparison**, and is
  a within-arm result. Kolwelter's between-group result is the stronger of the two
  and is the one to cite.
- **Mechanism is unresolved in both papers.** Neither can say whether skin sodium
  fell because of a direct tissue effect or because of renal sodium handling, and
  Karg notes 24-h urinary sodium did not change.
- **Confounded by weight and glucose.** Dapagliflozin dropped weight 1 kg and
  fasting glucose 18 mg/dl in 6 weeks. In a disease where weight loss spares the
  affected depot ([diet-in-lipedema](diet-in-lipedema.md)), that is not a neutral
  background.
- **Not a benign class in this population.** SGLT2 inhibitors in non-diabetic
  women carry genital mycotic infection and euglycaemic ketoacidosis risk, the
  latter particularly relevant given how many women with lipedema use
  carbohydrate restriction. **Nothing on this page is a reason for anyone to take
  one.**

**What is nonetheless notable** is the *pattern*: both trials lowered **skin**
sodium and left **muscle** sodium untouched, and skin-but-not-muscle, calf-but-
not-forearm regional specificity is the same signature the lipedema studies
show. And §6's reading predicts why a drug acting on renal sodium and volume
would move the free interstitial pool first.

**For completeness, what else has been tried and what has not:**

- **Dietary sodium restriction**: lowers skin sodium in a double-blind RCT in
  early hypertension, where diuretics did not (PMID 35435017) — already the basis
  of E-10 in [proposed-experiments](../proposed-experiments/05-conservative-treatment-mechanisms.md#e-10--dietary-sodium-restriction-with-a-sodium-mri-endpoint).
- **GLP-1 receptor agonists**: **no skin sodium data exist.** The only ²³Na
  imaging in this class is a renal sodium signal endpoint (PMID 38219335), not
  tissue. Given how many women with lipedema are now on these drugs
  ([glp1-drugs-and-lipedema](glp1-drugs-and-lipedema.md)), this is a cheap
  add-on endpoint nobody has taken.
- **Mineralocorticoid receptor antagonism**: spironolactone is used anecdotally
  in lipedema ([09 §treatments](../knowledge-base/09-treatments.md)) and is the
  obvious test of the aldosterone arm, but **we could find no completed trial
  measuring tissue sodium under MR blockade.** WHYSKI (NCT06090617), which will
  measure skin Na⁺, K⁺, water and NFAT5 mRNA before and after surgical cure of
  primary aldosteronism, is **a published protocol with no results yet**.

---

## 8. What follows, as predictions

These replace and sharpen P2 in
[why-current-treatments-help](why-current-treatments-help.md).

**S1 — Measure sodium chemically in liposuction aspirate.** Paired femoral and
abdominal aspirate from the same patient, ion chromatography or dry ashing for
Na⁺ and K⁺, Alcian blue or uronic acid assay for GAG content, against the same
patient's pre-operative ²³Na MRI. *Falsified if* aspirate sodium does not differ
by depot, or does not track the imaging. *Why it is the best experiment on this
page:* the tissue is currently discarded by the litre, no new procedure or
patient risk is involved, and it is the only way to find out whether the entire
sodium literature in this disease is measuring sodium content or
sodium–macromolecular binding.

**S2 — Publish a reproducibility coefficient before claiming a therapy effect.**
Any site reporting a therapy-induced sodium change in lipedema should first scan
untreated participants twice, as Taylor et al. did (PMID 41883042). *Prediction:*
a correctly powered single-session MLD effect will not exceed the RPC, and a
multi-week decongestive course will, as in lymphedema.

**S3 — The leg is a low-VEGF-C depot in everyone.** Measure VEGF-C and VEGFR3
**protein** in paired femoral and abdominal adipose from women **with and
without** lipedema. *Falsified if* femoral VEGF-C protein is not lower than
abdominal in controls. *Predicted:* lower in the leg in both groups, with the
lipedema-specific question being whether the *macrophage* contribution differs.

**S4 — TonEBP localisation, not transcript.** Immunostain paired biopsies for
nuclear NFAT5 in CD68⁺ cells against measured tissue sodium. Our transcriptomic
test of NFAT5 is flat and is the wrong assay; this is the right one.

**S5 — XYLT1 is positional.** If XYLT1 protein and skin/SAT GAG content are
higher in the leg than the abdomen in women without lipedema, then the GAG-store
hypothesis explains *regionality* and not *disease*, and the disease-specific
question moves to what loads the store rather than what builds it.

---

**S6 — Split the pools before targeting either. The single most decisive
measurement on this page.** Run **triple-quantum-filtered ²³Na MRI** on the
lipedema calf, as Hanson et al. did ex vivo (PMID 34003801), against
weight-matched controls, to report **bound and free sodium separately** instead
of one conflated TSC. *Why it is decisive:* the two readings of this literature
make opposite predictions. If the lipedema elevation sits in the **bound** pool,
the GAG store is real and enlarged, §6's deflation is wrong, and the matrix is a
target — which converges on
[targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md). If it sits in
the **free** pool, sodium is an index of interstitial fluid load, the target is
lymphatic clearance, and nothing new is being pointed at.
*Falsified either way by the same scan.* **Nobody has run TQF ²³Na imaging in
lipedema, in vivo, at all.** It is a sequence on a scanner that already images
these patients, not a new cohort — the cheapest decisive experiment in this
document. It should be run **before** S1, and S1's aspirate should be assayed for
GAG content against it.

**S7 — Skin sodium is a free add-on endpoint to drug work already happening.**
Any lipedema trial already scheduling imaging — GLP-1 observational cohorts, the
liposuction trials, any SGLT2 pilot — should add skin ²³Na. *Prediction, from
§7:* an SGLT2 inhibitor lowers lipedema skin sodium by roughly 5%, **below the
individual reproducibility limit**, with no effect on muscle and no effect on
pain. *Falsified if* pain moves with it, which would be the first evidence that
the sodium–pain correlation is a coupling rather than a shared consequence of
stage.

---

## 9. Corrections this page makes to our own work

- **[why-current-treatments-help](why-current-treatments-help.md) §3.1** read the
  Cifarelli/Felmerer VEGF-C contradiction as a blunted local buffering response in
  lipedema. **Our own data does not support that**: VEGFC is down in the affected
  depot by the same amount in women without lipedema. The page has been amended.
- The same page's §3.3 relied on published macrophage phenotyping. **Our own
  depot data cannot speak to macrophage polarity at all** — CD163 rises *more* in
  control women (+0.83, p = 0.018) than in patients (+0.41, p = 0.030) in the same
  contrast, and the myeloid markers behave as the known composition shift
  predicts. The macrophage half of the sodium chain rests entirely on published
  histology and cytometry, not on anything we have computed.
- **[drug-repurposing](drug-repurposing.md) §"Interstitial sodium"** stated that
  the sodium phenotype is **"not addressable"** pharmacologically and that no
  drug route to it exists. **That was wrong.** Two randomised placebo-controlled
  trials lower skin sodium with an SGLT2 inhibitor (§7). The claim it was making —
  that *LINCS transcriptional signatures* cannot address sodium — remains true,
  and the error was generalising from "our tool cannot see it" to "nothing can
  move it". That page has been corrected.
- **This page's own §3 table** listed Thowsen's rat result as contradicting the
  GAG-store half of the Titze model, with no human counterweight. There is one:
  Hanson et al. found >90% of human dermal sodium bound and colocating with the
  GAG scaffold (§6a). The two are not reconciled, and this page no longer
  presents only the negative side.
- **Nothing here is medical advice**, and the dietary-sodium prediction least of
  all, nor is §7 a suggestion that anyone take an SGLT2 inhibitor. They are
  experiments someone should run, not treatments anyone should adopt.
