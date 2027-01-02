# Why do the treatments that help, help?

**The question.** Women with lipedema are offered compression, manual lymphatic
drainage, decongestive therapy, exercise, diet and a growing list of devices —
vibration plates among them. Some of this demonstrably helps, mostly with pain.
None of it is a cure, and the mechanism of none of it has been established. This
page asks a narrower and more useful question than "does it work?": **if it
works, what is it doing to the tissue, and does that mechanism touch any of the
molecular findings this repository has already assembled** — interstitial
fibrosis, raised tissue sodium, macrophage enrichment, matrix glycosaminoglycans?

**Verdict in one line: exactly one mechanism connects a conservative therapy to a
measured tissue abnormality in lipedema, and it is sodium.** One
imaging study shows that hands-on therapy moves skin and subcutaneous tissue
sodium in the same session in which pain falls; a second, in five women, points the same
way without reaching significance. Nothing else in
conservative care has been shown to change anything measurable inside lipedema
tissue. Everything else on this page is mechanism imported from another disease,
another depot or a dish.

| Claim | Verdict |
|---|---|
| A conservative therapy has been shown to change a measured tissue abnormality in lipedema | **Reported twice, and weaker than it looks.** MLD (n=15, PMID 42909292) and multimodal physical therapy (n=5, PMID 34748408) both reported lower skin and SAT sodium on ²³Na MRI while pain fell — but the fall in the second was not significant (p = 0.059 and 0.12), and the MLD change (2.9 mmol/L) is **smaller than the only published reproducibility limit** for skin sodium (3.82 mmol/L). Examined in full in [the-sodium-observation](the-sodium-observation.md) |
| A conservative therapy has been shown to reduce fibrosis or collagen in lipedema | **No.** The one study with biopsies before and after, of 9% diet-induced weight loss (n=8), found most collagen and matrix genes unchanged (PMID 39652636). No study of compression, drainage or exercise has taken a biopsy *(corrected 2 January 2027)* |
| A conservative therapy has been shown to change macrophage phenotype in lipedema | **No.** Unchanged after diet-induced weight loss (n=7, PMID 39652636); never measured around any other conservative therapy |
| Compression's benefit in lipedema rests on randomised evidence | **Partly.** Seven small randomised trials, 202 women, mostly unblinded; only two (30 women) compare garments with none. Examined in full in [compression-therapy](compression-therapy.md). *(Corrected 2 January 2027: this row said three trials)* |
| Manual lymphatic drainage adds to compression | **Not in lymphedema, where it has been tested properly** (PMID 42700942, 36209432, 43055979). Untested as a separable component in lipedema |
| Whole-body vibration (vibration plates) has been studied in lipedema | ~~No. Zero records.~~ **Corrected 2 January 2027: yes, in two small randomised trials**, neither with a sham or untreated group. See [whole-body-vibration](whole-body-vibration.md) |
| Localised vibration has been studied in lipedema | ~~Once~~ **None found.** The trial we listed here (PMID 29847188) used a vibration table and is counted in the row above |
| The hyaluronan story connects to any therapy | **There is no hyaluronan story.** PubMed returns **zero** records for lipedema and hyaluronan. Nothing to connect |

New code: [`methods/conservative-coverage/`](../methods/conservative-coverage/).
New table:
[`data-processed/conservative-coverage/therapy_title_counts.csv`](../data-processed/conservative-coverage/therapy_title_counts.csv).

> **This is not medical advice and contains none.** Several therapies discussed
> here are in routine clinical use; nothing on this page is a reason to start,
> stop or change any of them. Where this page says a mechanism is unproven, that
> is a statement about the literature, not a judgement about whether a given
> patient should be using a treatment their clinician recommends.

---

## 1. Why this question is worth asking at all

Three facts from elsewhere in this repository set it up.

1. **The dominant care pathway's measured benefit for pain is 8%.** In LIPLEG
   (*Lancet* 2026, PMID 42692034) the conservative arm achieved a ≥2-point pain
   reduction in 10/132 patients at 12 months, against 190/278 after liposuction
   ([09 §9.1](../knowledge-base/09-treatments.md#91-liposuction--the-only-level-1-evidence)).
   That 8% is a *post-failure* rate — everyone randomised had already completed
   up to seven months of conservative therapy — but it is still the only
   randomised number the field has for the care almost every patient receives.
2. **Two therapies reduce pain without plausibly reducing the disease**, and both
   have been argued to act through interstitial sodium: carbohydrate restriction
   (PMID 38627016) and manual lymphatic drainage (PMID 42909292).
3. **The affected depot has no druggable address.** The reproducible
   leg-versus-abdomen difference is a ~2-fold gradient in transcription factors
   ([targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md)). If
   nothing in the tissue can be aimed at pharmacologically, then a mechanism that
   a *physical* therapy already reaches is worth far more attention than it gets.

So the practical question is: **is any conservative therapy accidentally hitting
a real mechanism, and if so, can that be turned into a measurable, falsifiable
prediction?**

---

## 2. Therapy by therapy: what is actually known

Evidence tags follow the [root README](../README.md#how-to-read-the-evidence-markers).
Every citation below was fetched from PubMed metadata (E-utilities) while writing
this page; PMIDs, DOIs, journals and years are as PubMed reports them, not from
memory.

### 2.1 Compression — garments, bandaging, pneumatic devices

> **This section has its own page**, with every randomised trial, what has been measured
> in the fat itself, and what is borrowed from lymphedema:
> **[compression-therapy.md](compression-therapy.md)**.

**What the evidence is.**

| Study | Design | Result | Strength |
|---|---|---|---|
| Atan T, Bahar-Özdemir Y, *Lymphat Res Biol* 2021, doi:10.1089/lrb.2020.0019, PMID 33297826 | RCT, n=33 severe lipedema, 6 weeks; CDT+exercise vs IPC+exercise vs exercise alone | All three arms improved. **CDT+exercise beat exercise alone on limb volume, pain and SF-36 physical function** | **[L2]** small |
| Herbst KL, Zelaya C, Sommerville M et al., *Life* 2025, doi:10.3390/life15050725, PMID 40430153 | RCT, n=46, 30 days; advanced pneumatic compression device vs no device, all on 20–30 mmHg leggings | Left-leg volume (3D imaging only), extracellular **and intracellular** fluid, ultrasound SAT depth at thigh/knee/calf, tenderness and 87.5% of SF-36 domains improved within the device arm. **Compared between arms, symptoms differ and SAT depth does not** ([our calculation](compression-therapy.md#the-largest-pump-trial-with-its-two-groups-actually-compared)) | **[L2]** — **the first author is a paid contractor to the device manufacturer, declared** |
| Wright T, Scarfino CD, O'Malley EM, *Phlebology* 2023, doi:10.1177/02683555221145779, PMID 36519532 | Randomised proof-in-principle, industry-sponsored; pneumatic device + conservative care vs conservative care | Both arms improved; more improvement in circumference, bioimpedance and pain with the device | **[L4]** |
| Mendoza E, *Phlebology* 2026, doi:10.1177/02683555261503900, PMID 42960549 | Retrospective, 90 women already on garments **and** MLD, 10–14 days of home IPC | Pain 6.5 → 3.8 (mean reduction 2.7 points, p<0.001); no patient worsened; independent of stage | **[L4]** — uncontrolled, questionnaires supplied with a company device trial |
| Szolnoky G et al., *Lymphology* 2008, PMID 18581957 | Randomised pilot, n=24, 5 days; CDT vs CDT+IPC | Both reduced leg volume; **IPC added nothing** | **[L4]** |
| Mosti G, Benigni JP, Caggiati A, *Phlebology* 2026, doi:10.1177/02683555251410002, PMID 41432038 | Pressure-dose review | Lipedema and early venous disease benefit at **<30 mmHg**; lymphedema reduction needs **>50 mmHg** | Guideline-type review |
| Murden S, Welsh L, Macintyre L, *Br J Community Nurs* 2026, doi:10.12968/bjcn.2026.0060, PMID 42932247 | Survey, 373 patients + 24 practitioners | Most prescribing is RAL CCL1/CCL2 (18–32 mmHg); **satisfaction with fit is mixed on both sides** | **[ANEC]** |

**What it adds up to.** Compression is the one conservative modality with
repeated randomised support in lipedema, the effect is on pain, swelling and
limb volume rather than on disease, and **both randomised trials of a pump on top of
garments were paid for by the pump's maker, one wholly and one in part**. The 2026 scoping review of
physiotherapy in lipedema (Rotili BC et al., *Phlebology* 2026,
doi:10.1177/02683555261500186, PMID 42893453) found **15 records in total** and
concluded explicitly that its own findings should be read as a map of the
literature "rather than as evidence of treatment efficacy."

**Proposed mechanism, at the tissue level.** Compression raises interstitial
hydrostatic pressure, which reduces the net capillary filtration gradient and so
reduces the delivery of fluid, protein and sodium into the interstitium
(the general physiology is in Wiig H, Swartz MA, *Physiol Rev* 2012,
doi:10.1152/physrev.00037.2011, PMID 22811424). In lipedema specifically there
is an obvious reason this should matter that no one has tested: **the proximate
lesion in the best transfer experiment available is endothelial barrier failure**
— conditioned medium from lipedema stroma makes healthy endothelium leaky, with
reduced VE-cadherin (Strohmeier K et al., *Biomedicines* 2022, PMID 35625899,
[03 §3.3](../knowledge-base/03-pathophysiology.md#33-microvasculature-and-endothelial-barrier)).
Compression does not repair the barrier. It opposes the *consequence* of the
barrier being leaky, by making filtration less favourable. That is a coherent
story in which compression is genuinely mechanistic and still not
disease-modifying — and it predicts that compression's benefit should track
interstitial fluid and sodium, which bioimpedance in the two device trials is
consistent with and no one has measured directly.

### 2.2 Manual lymphatic drainage and complete decongestive therapy

**This is the most mechanistically interesting result in conservative care, and
it is also the therapy whose added value has been most clearly disproved
elsewhere.** Both halves of that sentence matter.

**The lipedema result.** Nöll E, Henkel A, Cornely ME, Dinnendahl R et al.,
*Front Cell Dev Biol* 2026, doi:10.3389/fcell.2026.1808579, PMID 42909292.
Fifteen women with lipedema (5 per stage), 13 with lymphedema, 5 controls;
multiparametric MRI including ²³Na before and after **one** standardised 1-hour
MLD session. **[L4]**

- Baseline skin sodium **17.7 mmol/L in lipedema vs 12.3 in controls** (p<0.001),
  and 32.1 in lymphedema — lipedema sits between the two.
- Skin T2 56 ms vs 37 ms.
- Tissue sodium correlated with **stage (r = 0.775, p = 0.001)** and with **pain
  intensity (r = 0.656, p = 0.01)**.
- After one session: skin sodium **17.7 → 14.8 mmol/L** (p = 0.001), skin T2
  56 → 43 ms (p = 0.001), pain NRS median **2 → 0** (p = 0.007).

**Read the pain number carefully.** A median baseline NRS of 2 is not the
population LIPLEG recruited (baseline leg pain 5.5–6.8). A 2-point scale cannot
fall much. The imaging change is the finding; the pain change is small in
absolute terms and unblinded in a hands-on therapy, which is the setting most
vulnerable to expectation effects.

**The second, independent sodium result — which chapter 09 does not currently
cite.** Donahue PMC, Crescenzi R, Petersen KJ et al., *Lymphat Res Biol* 2022,
doi:10.1089/lrb.2021.0039, PMID 34748408. Five women, stage 1–2 lipedema, **nine
visits of multimodal physical therapy over six weeks** (manual therapy,
compression, exercise, education), with ²³Na and water MRI before and after.
Pain VAS improved with Cohen's d = **−2.5**, patient-specific function d = 4.4,
**leg skin sodium d = −1.2 and SAT sodium d = −0.9.** **[L4]** *(Corrected 2 January
2027 from the full text: neither sodium change is statistically significant — skin 14.2 to
13.0 mmol/L, p = 0.059; SAT 10.5 to 9.7, p = 0.12.)* Five patients,
single arm, no control — but it is a *different* group, a *different* therapy
protocol, a *different* timescale, and the sodium moves in the same direction.

**And the disproof, from the disease next door.** Where MLD has been tested as a
separable component against proper comparators, it does not survive:

- Duygu-Yildiz E et al., *Arch Phys Med Rehabil* 2026,
  doi:10.1016/j.apmr.2026.09.001, PMID 42700942 — single-blind non-inferiority
  RCT, 31 limbs, stage 2–3 lower-limb lymphedema: **compression bandaging alone
  is non-inferior to bandaging + MLD** for volume (19.67% vs 22.23%, p = 0.466),
  and for tissue stiffness and subcutaneous thickness. **[L2]**
- De Vrieze T, Devoogdt N et al., *Phys Ther* 2022, doi:10.1093/ptj/pzac137,
  PMID 36209432 — three-arm double-blind RCT, fluoroscopy-guided vs traditional
  vs **placebo** MLD added to decongestive therapy: all three arms improved
  equally; adding MLD had limited value for tissue water, extracellular fluid,
  skin thickness, elasticity or fibrosis. **[L1]**
- Low JJY et al., *Support Care Cancer* 2026, doi:10.1007/s00520-026-11494-0,
  PMID 43055979 — component network meta-analysis: **adding pneumatic
  compression** helps limb volume (SMD 0.46, 0.16–0.76); **adding MLD** does not
  (SMD 0.06, −0.16 to 0.28). **[L1]**
- In lipedema itself, the one head-to-head component test — Szolnoky 2008 — found
  IPC added nothing to CDT.

**So the honest statement is uncomfortable and precise.** *Something in hands-on
decongestive care moves tissue sodium in lipedema.* In lymphedema, where the
dismantling trials have been done, **the hands are not the active component — the
compression is.** Nobody has run the equivalent dismantling trial in lipedema,
and it would be cheap: the Nöll protocol plus a sham-touch arm and a
compression-only arm, with sodium MRI as the endpoint.

### 2.3 Exercise

**The entire evidence base is six studies and 115 women.** Lanzi S, Porceddu E,
Pousaz A et al., *Vasa* 2026, doi:10.1024/0301-1526/a001250, PMID 41243294:
523 records screened, **six included, 115 women in total**; pain, quality of
life, limb volume and function "seem to" improve, heterogeneity is high, and
"the effects seem to be greater when combined with ongoing compression
therapy." **[L3]**

The largest single randomised contribution since: Sakizli Erdal E et al.,
*Phlebology* 2026, doi:10.1177/02683555251343148, PMID 40372970 — n=22, six
weeks of supervised aerobic plus strengthening twice weekly vs education.
Within-group improvements in pain, walking distance, strength and function;
**no significant between-group differences**, with medium-to-large effect sizes
the authors call clinical rather than statistical. **[L2]**, and underpowered by
construction (NCT06811961).

Also: LymphActiv, a digital activity intervention, 55 patients with lymphedema or
lipedema, uncontrolled service evaluation, limb volume −1.8%/−2.1% in completers
(Mortimer PS et al., *Lymphat Res Biol* 2024, doi:10.1089/lrb.2023.0033,
PMID 38394133). **[L4]** The Italian SISMeS–SIF consensus
(doi:10.1007/s13679-024-00579-8, PMID 38958868) recommends aquatic exercise and
strength training and attributes benefit to "improvements in mitochondrial
function, lymphatic drainage, and reduction of inflammation" — **none of which
has been measured in lipedema tissue before and after exercise.** It is a
consensus statement, and should be read as one.

**Proposed mechanisms, and the one that is testable here.**

- *Muscle pump and lymph propulsion.* Plausible, and the usual justification.
  But in early lipedema the lymphatics are **dilated with intravascular pooling
  yet propelling faster than controls, with no dermal backflow** (Rasmussen JC
  et al., *Obesity* 2022, PMID 35707862). Augmenting propulsion in a system that
  is already propelling faster than normal is the weakest mechanistic story in
  conservative care, and it is the one most often told.
- *Aquatic exercise adds uniform hydrostatic compression.* This is really
  compression (§2.1) with limb movement, and should be analysed as such.
- *Adipose remodelling.* The one human result that bears directly on this
  repository's findings: Ahn C, Horowitz JF et al., *Nat Metab* 2024,
  doi:10.1038/s42255-024-01103-x, PMID 39256590. Abdominal SAT from long-term
  exercisers with overweight/obesity has **higher capillary density, lower
  Col6a abundance and fewer macrophages** than well-matched non-exercisers.
  **[L3 — cross-sectional, abdominal depot, not lipedema.]** That is
  simultaneously the most encouraging and the most misleading datum on this page:
  it is exactly the direction lipedema needs (less collagen VI, fewer
  macrophages), in exactly the wrong depot, in a design that cannot establish
  causation, in people who do not have the disease.

### 2.4 Diet

Covered in full at
**[diet-in-lipedema](diet-in-lipedema.md)**. The single
fact that belongs on this page: in the only properly randomised **isocaloric**
dietary trial (Lundanes J et al., *Obesity* 2024, doi:10.1002/oby.24026,
PMID 38627016, n=70), low-carbohydrate eating reduced pain by 1.1 points more
than control (p = 0.009) **with no association between pain change and weight
loss**. **[L1]** The low-carbohydrate arm also lost 2.8 kg more and nobody was
blinded, so this does not prove the effect is independent of weight.

Three candidate mechanisms. The trial's own follow-up analyses found that neither
insulin measures, blood inflammation markers nor ketone levels tracked pain; the
sodium step in the first has not been tested:

1. **Insulin-driven renal sodium retention.** Carbohydrate restriction lowers
   insulin, insulin promotes distal tubular sodium reabsorption, and the disease
   has a regional sodium phenotype. This is the shortest path from the dietary
   result to the imaging result and nobody has walked it.
2. **Ketone signalling.** β-hydroxybutyrate inhibits the NLRP3 inflammasome, and
   a pilot RCT in MASLD reported reduced NLRP3 and caspase-1 expression with
   induced ketosis (PMID 42546517, **[L4]**, exploratory by the authors' own
   framing). Whether NLRP3 is even active in lipedema tissue is unknown.
3. **Osmotic load on a sodium-loaded interstitium.** Untested.

**Dietary sodium restriction has never been trialled in lipedema** — and in
hypertension it is the one intervention shown to lower skin sodium (§3.1). For a
disease whose strongest imaging–symptom correlation is tissue sodium, this is the
cheapest unperformed experiment in the field.

### 2.5 Whole-body vibration — a popular therapy with very little lipedema evidence

> **Corrected 2 January 2027. This section said there was no lipedema evidence at all, and that was wrong.**
> A 2012 randomised thesis tested a vibration platform in 50 people with lipedema, and the
> Schneider trial below used a vibration table, not a local device. The full
> account is in **[whole-body-vibration.md](whole-body-vibration.md)**. Two lines in the list below that
> said "zero records" have been removed.

This needs saying plainly, because vibration plates are widely recommended in
patient communities and sold for exactly this indication.

**In lipedema:**

- **Two small randomised trials**: the 2012 thesis, which PubMed does not index, and Schneider 2020.
  One of the 810 titles in our PubMed corpus names the therapy
  ([`therapy_title_counts.csv`](../data-processed/conservative-coverage/therapy_title_counts.csv)).
- `(lipedema OR lipoedema)[tiab] AND vibration` returns **8** records. Six are
  liposuction papers or reviews where the word is incidental; one is the
  quantitative sensory testing study where *vibration detection threshold* is a
  measurement, not a treatment (Dinnendahl R et al., *Pain Rep* 2024,
  PMID 38617100). **One is a trial.**
- That trial: **Schneider R, *Physiother Theory Pract* 2020,
  doi:10.1080/09593985.2018.1479474, PMID 29847188.** Thirty women, stage 2–3,
  randomised to six sessions of MLD or six of MLD + low-frequency vibrotherapy.
  Reported effect sizes for volume reduction of **d = 1.1 to 3.2** and d = 1.0
  for quality of life. **[L4 — and read with real scepticism.]** It is a
  single-author pragmatic trial from a consultancy, unblinded, n=30, and its
  effect sizes are larger than those of liposuction. Effects that size in a
  physical therapy trial are more often a sign of design than of biology. It has
  never been replicated in eight years.

**Outside lipedema, what vibration does and does not do:**

| Claim about WBV | Best evidence | Verdict |
|---|---|---|
| Reduces fat mass | Gou P et al., *Int J Obes* 2025, doi:10.1038/s41366-025-01894-3, PMID 40847071 — 20 RCTs, 585 participants | **No.** No significant effect on body mass, BMI, fat mass, fat-free mass or body-fat percentage. A 2019 meta-analysis found a 0.76 kg fat-mass difference the authors themselves called clinically insignificant (PMID 31789296) |
| Relieves chronic musculoskeletal pain | Dong Y et al., *Arch Phys Med Rehabil* 2019, PMID 31004565 — 16 RCTs | **Modestly, and not better than conventional treatment.** SMD −0.67 medium-term, −0.31 long-term; no benefit over traditional treatment |
| Helps fibromyalgia | Cochrane: Bidonde J et al. 2017, CD011755, PMID 28950401 (4 studies, 150 women, **very low** quality for every outcome); Chang PC et al., *Sci Rep* 2025, PMID 40998936 (7 RCTs: FIQ SMD −0.37, 6-minute walk SMD 1.65) | **Uncertain.** Cochrane could not determine superiority; the newer meta-analysis is positive and small. Its −0.37 is for overall impact of the illness (FIQ), not pain |
| Moves lymph | Stewart JM et al., *Am J Physiol Regul Integr Comp Physiol* 2005, PMID 15472009 — 18 women without lipedema | ~~No evidence~~ **Indirect only** (corrected 2 January 2027). Foot vibration raised the leg's swelling threshold; lymph flow was inferred, not imaged |
| Has anti-inflammatory tissue effects | Yu JC et al., *Int J Mol Sci* 2019, PMID 31247969 — murine omental macrophage polarisation (note: this paper carries a 2026 erratum); Moreira-Marconi E et al. 2022, PMID 36429572 — 4 RCTs, mixed populations | **[L5]/[L4].** A mouse result and a four-trial review in other diseases |
| Is an exercise mimetic | McGee-Lawrence ME et al., *Endocrinology* 2017, doi:10.1210/en.2016-1250, PMID 28323991 — db/db mice, 3 months | **In mice.** WBV matched treadmill exercise for glucose tolerance, insulin resistance, **visceral adipocyte hypertrophy** and hepatic lipid |
| Increases limb blood flow | Sañudo B et al., *Eur J Appl Physiol* 2013, PMID 23657766 — 12-week RCT, n=40, type 2 diabetes | **Yes, modestly.** Femoral artery blood flow and velocities increased vs control |
| Is harmless | Burström L et al., *Int Arch Occup Environ Health* 2015, doi:10.1007/s00420-014-0971-4, PMID 25142739; Krajnak K, *J Toxicol Environ Health B* 2018, PMID 30583715 | **Occupational WBV is an established risk factor for low back pain and sciatica.** Therapeutic doses are not occupational doses, but "vibration is biologically inert" is not a defensible prior |

**The one mechanistic thread worth keeping.** Vibration is a mechanical stimulus,
and adipose tissue is mechanosensitive. Low-frequency vibration triggers Piezo1-
dependent Ca²⁺ influx, GLUT4 translocation and glucose uptake in 3T3-L1
adipocytes, abolished by a Piezo1 inhibitor (Huang D et al., *Drug Discov Ther*
2025, doi:10.5582/ddt.2025.01061, PMID 40866219). Piezo1 in **adipose tissue
macrophages** links the mechanical state of fat to metabolic regulation via
Slit3–ROBO1 and sympathetic noradrenaline release (Leng S et al., *Metabolism*
2025, doi:10.1016/j.metabol.2025.156262, PMID 40204210). And cyclic
massage-like compression of injured muscle — delivered by an implanted,
magnetically actuated ferrogel, with no drug and no cells — **reduced fibrosis
and inflammation and tripled contractile force** (Cezar CA, Mooney DJ et al.,
*PNAS* 2016, doi:10.1073/pnas.1517517113, PMID 26811474).

That is a real mechanotransduction literature. It is also entirely about other
tissues, other species and other diseases. **It makes vibration a reasonable
thing to test in a lipedema spheroid model. It does not make a vibration plate a
treatment for lipedema, and this page should not be cited as if it did.**

### 2.6 Devices and modalities with thin or negative evidence

| Modality | Lipedema evidence | Verdict |
|---|---|---|
| **Extracorporeal shockwave (ESWT)** | An RCT found **no superiority over CDT** ([09 §9.6](../knowledge-base/09-treatments.md#96-conservative-therapy-cdt-compression-mld-devices)); Durmus H et al., *Phlebology* 2026, doi:10.1177/02683555261503720, PMID 42933366 — retrospective, 55 patients, ESWT+MLD+IPC after a 5-week lifestyle run-in reduced circumference at 5 of 6 sites more than the run-in | **[L4]**, non-randomised by the authors' own statement, and the comparator is the same patients' preceding weeks |
| **TECAR (capacitive/resistive energy transfer)** | Uzun Ö et al., *Turk J Phys Med Rehabil* 2025, doi:10.5606/tftrd.2025.17157, PMID 41717523 — RCT, n=30, six sessions added to compression + exercise | **[L2]** — total quality-of-life score improved (p = 0.002); **circumference reached sustained significance at one site only (supramalleolar)**, function p = 0.058 |
| **Kinesio taping** | 2 records in the whole corpus | **[ANEC]** |
| **Low-level laser** | 1 record in the whole corpus | **[ANEC]** |
| **Sauna, cryotherapy, dry brushing, rebounding** | **Zero records** in the corpus and zero on PubMed for lipedema | **No evidence of any kind.** Widely recommended in patient communities; not studied |

---

## 3. Does any of this touch the molecular findings?

This is the part the rest of the page exists for. Four candidate bridges, in
descending order of how well they hold.

### 3.1 Sodium — the one real bridge, and it is two-way

> **This section has its own page.** How skin sodium is measured, how
> reproducible ²³Na MRI is, whether the therapy effects clear that bar, what the
> TonEBP→VEGF-C axis rests on in humans, and what our own data says about
> sodium handling in the affected depot:
> **[the-sodium-observation.md](the-sodium-observation.md)**.

The lipedema sodium phenotype is the field's strongest quantitative
imaging–symptom link: tissue sodium is elevated in skin and SAT
(Crescenzi R et al., *Obesity* 2018, PMID 29280322), the elevation is **regional**
— calf yes, forearm no — and correlates with pain (ρ = 0.55) and stage (ρ = 0.82)
(PMID 32270924), while **brain** sodium is normal (PMID 32568462).
[03 §3.4](../knowledge-base/03-pathophysiology.md#34-extracellular-matrix-fibrosis-and-tissue-sodium).

**Why a physical therapy could move it.** The non-renal sodium literature says
skin stores sodium partly osmotically inactively, on negatively charged
glycosaminoglycans, and that this store is regulated:

- Titze J et al., *Am J Physiol Heart Circ Physiol* 2004,
  doi:10.1152/ajpheart.01237.2003, PMID 14975935 — salt loading raises skin GAG
  content and chondroitin synthase mRNA in rats.
- Fischereder M et al., *Am J Physiol Renal Physiol* 2017,
  doi:10.1152/ajprenal.00703.2016, PMID 28446462 — in **human** skin, muscle and
  artery biopsies, tissue sodium correlates with GAG staining (r = 0.588,
  p = 0.004) and with XYLT-1 expression in artery (r = 0.392).
- **[CONTESTED]** Thowsen IM, Wiig H et al., *J Physiol* 2022,
  doi:10.1113/JP282715, PMID 35377950 — in two rat salt models, sodium was
  shifted **intracellularly** and was **not** osmotically inactivated by GAGs.
  The GAG-buffer model is not settled, and this repository should not treat it
  as if it were.

**Why it connects to macrophages — the step that matters most here.** The tissue
sodium store is not passive: mononuclear phagocytes sense interstitial
hypertonicity, activate TonEBP/NFAT5, and secrete **VEGF-C**, which drives
lymphatic hyperplasia and electrolyte clearance (Machnik A, Titze J et al.,
*Nat Med* 2009, doi:10.1038/nm.1960, PMID 19412173; Wiig H et al., *J Clin Invest*
2013, doi:10.1172/JCI60113, PMID 23722907). Deleting TonEBP in myeloid cells, or
blocking VEGFR3, raises tissue sodium and blood pressure.

**That is a direct mechanistic link between the two best-replicated observations
in lipedema tissue — raised sodium and macrophage enrichment — and it has never
been tested in lipedema.** It also makes sense of the field's most annoying
contradiction: Cifarelli found **lower** VEGFC in thigh tissue while Felmerer
found **higher** serum VEGF-C
([11 §11.2](../knowledge-base/11-open-questions-and-gaps.md#112-the-four-direct-contradictions)).
On the Machnik model, low tissue VEGFC in a sodium-loaded depot is exactly the
lesion that would *allow* sodium to accumulate. We can find no paper testing
TonEBP/NFAT5 or the macrophage–VEGF-C axis in lipedema tissue.

> **Corrected after testing it on our own data.** The first version of this page
> read that as a lipedema-specific *failure* of macrophage buffering. **It is
> not.** `VEGFC` is down in the affected depot (−0.65, FDR 0.020) **and down by
> the same amount in women without lipedema** (−0.72, p = 0.005). Low VEGF-C in
> leg fat is normal gluteofemoral biology, which turns the hypothesis into a
> *positional* one — the leg may simply be the depot with the least electrolyte
> clearance capacity in everyone — and takes it out of this page.
> → [the-sodium-observation §5](the-sodium-observation.md#5-our-own-data-is-there-a-sodium-handling-programme-in-the-affected-depot)

**What the therapies do to this axis.**

| Intervention | Effect on tissue sodium | Evidence |
|---|---|---|
| Manual lymphatic drainage, one session | Skin sodium 17.7 → 14.8 mmol/L | PMID 42909292, lipedema, n=15 **[L4]** |
| Multimodal physical therapy, 6 weeks | Skin sodium −1.2 mmol/L (p = 0.059), SAT −0.8 (p = 0.12); neither significant | PMID 34748408, lipedema, n=5 **[L4]** |
| **Dietary sodium restriction, 8 weeks** | **Skin sodium fell vs placebo; diuretics did not lower it** | Alsouqi A, Crescenzi R, Ikizler TA et al., *J Am Heart Assoc* 2022, doi:10.1161/JAHA.121.022723, PMID 35435017 — double-blind RCT, n=54 completers, early hypertension **[L1, wrong disease]** |
| Salt loading, 7 days | Skin Na⁺:K⁺ rose (2.91 → 3.12, p = 0.01); plasma VEGF-C unchanged | Selvarajah V et al., *Hypertension* 2017, doi:10.1161/HYPERTENSIONAHA.117.10003, PMID 28974570 **[L1, wrong disease]** |
| Sodium restriction in animals | Lymphatic capillary density and size **regress**, reversibly | He L, McCluskey LP, *J Histochem Cytochem* 2018, doi:10.1369/0022155417749173, PMID 29268631 **[L5]** |
| Compression, exercise, vibration | **Never measured** | — |

The Alsouqi trial is the important import: **the only intervention shown in a
randomised, placebo-controlled human trial to reduce skin sodium is a low-sodium
diet**, and diuretics — which the lipedema literature correctly says are not
indicated — did not do it. In a disease where sodium correlates with pain at
ρ = 0.55 and with stage at ρ = 0.82, and where no drug trial has ever been run, a
sodium-restriction trial with a ²³Na MRI endpoint is close to free.

### 3.2 Collagen and fibrosis — no bridge exists yet

Interstitial collagen accumulates in the thigh and not the abdomen of the same
patient (Kruppa P et al., *Front Immunol* 2023, PMID 37575263), and
stage-dependent fibrosis is one of the few things the 2026 reviews agree on
(Gohlke S, Schulz TJ et al., *Front Cell Dev Biol* 2026,
doi:10.3389/fcell.2026.1893552, PMID 42889398).

**No conservative-therapy study in lipedema has measured collagen or taken a biopsy.**
*(Corrected 2 January 2027: this said nobody had measured stiffness either. Two small
shockwave studies did, and disagree. Shockwave with injections and taping reported
softer tissue in 15 women, uncontrolled (Michelini S et al., Lymphology 2023,
PMID 38019876); shockwave alone changed nothing in 12 women, each with one untreated leg
(Novo Rigueiro et al., Phlebology 2026, PMID 42109195). Nobody has measured it around
compression.)* The nearest evidence in either
direction:

- **For:** compression bandaging reduced *tissue stiffness* (SkinFibroMeter) with
  Cohen's d = 1.27 in lower-limb lymphedema, with or without MLD (PMID 42700942).
  Wrong disease; a device reading, not histology.
- **For:** long-term exercisers have **lower Col6a and fewer macrophages** in
  abdominal SAT (PMID 39256590). Wrong depot, cross-sectional, not lipedema.
- **For, in principle:** cyclic mechanical compression reduces fibrosis in
  injured mouse muscle (PMID 26811474). Wrong tissue, wrong species, implanted
  actuator.
- **Against:** in the paired-depot transcriptome, **no collagen gene, no lysyl
  oxidase and no hyaluronan synthase is up in the affected depot at FDR < 0.05**,
  and COL8A1 is lower — in the ten control women too (−1.55), so that part is leg-fat
  biology
  ([targeting-the-fibrotic-matrix](targeting-the-fibrotic-matrix.md)). The matrix
  phenotype is not an active biosynthetic programme at the time of biopsy, which
  is also a reason a short course of any therapy might not change it.

### 3.3 Macrophages — no bridge, and the direction is not even agreed

Macrophage enrichment is replicated; **polarity is contested** (M2/CD163⁺ in
Wolf 2022 PMID 36605202 and Kruppa 2023, more M1-like in Cifarelli 2025
PMID 39652636), and the most parsimonious reconciliation is stage
([11 §11.2](../knowledge-base/11-open-questions-and-gaps.md#112-the-four-direct-contradictions)).

**The macrophage half of this page rests entirely on published histology and
cytometry, not on anything this repository has computed.** Our own paired-depot
data cannot speak to polarity: in the same femoral-vs-abdominal contrast,
**CD163 rises *more* in women without lipedema (+0.83, p = 0.018) than in
patients (+0.41, p = 0.030)**, and every myeloid marker in the panel behaves as
the known +8.1-percentage-point myeloid composition shift predicts
([the-sodium-observation §5](the-sodium-observation.md#5-our-own-data-is-there-a-sodium-handling-programme-in-the-affected-depot)).

No conservative therapy has been shown to change macrophage phenotype in
lipedema, by any method. The available threads are the sodium–TonEBP–VEGF-C axis
in §3.1 (which is about macrophages, and is the strongest), Piezo1-mediated
mechanosensing in adipose tissue macrophages (PMID 40204210, mice), murine
omental repolarisation after WBV (PMID 31247969), and the exercisers' lower
macrophage content in abdominal SAT (PMID 39256590). **Not one of these is a
measurement in a person with lipedema.**

### 3.4 Hyaluronan — there is nothing here

PubMed returns **zero** records for `(lipedema OR lipoedema)[tiab] AND (hyaluronan
OR hyaluronic acid)` (queried 2026-12-31). No hyaluronan synthase is
differentially expressed in the paired-depot data. The skin-sodium literature
implicates sulfated glycosaminoglycans rather than hyaluronan specifically
(PMID 14975935, 28446462). **Any claim that a therapy works "by acting on
hyaluronan" in lipedema is, as of today, unsupported by a single measurement in
the disease.** It is worth measuring — but it is an open hole, not a bridge.

---

## 4. What this implies, stated as falsifiable predictions

Each prediction below is written so that a specific result would kill it. Costs
are in the same spirit as
[17 — what the experiment costs](../knowledge-base/17-what-the-experiment-costs.md):
what someone with access to the right instrument would spend, not a grant budget.

**P1 — The active ingredient of decongestive care is compression, not the hands.**
*Test:* the Nöll protocol as a three-arm randomised trial — MLD, sham light
touch, compression alone — with skin and SAT ²³Na MRI at 1 hour and 6 weeks.
*Falsified if* MLD lowers sodium more than compression alone. *Predicted:*
compression ≈ MLD > sham, by analogy with PMID 42700942, 36209432 and 43055979.
*Instrument:* one 3 T scanner with a sodium coil, ~40 participants.

**P2 — Dietary sodium restriction lowers tissue sodium in lipedema, and pain
tracks it.** *Test:* 8-week randomised low-sodium vs usual-sodium diet with
²³Na MRI and NRS pain, powered on the Alsouqi effect. *Falsified if* skin sodium
does not fall, or falls without any change in pain. *Why it is the best buy on
this page:* the intervention is free, the endpoint is objective, the effect has
already been demonstrated in another disease by a randomised trial
(PMID 35435017), and it tests the mechanism shared by the two conservative
therapies with the most interesting results.

**P3 — The macrophage sodium-buffering axis differs between the affected and
spared depot.** *Test:* stain paired thigh/abdomen biopsies for TonEBP/NFAT5
nuclear localisation in CD68⁺/CD163⁺ cells, and measure tissue VEGF-C protein,
against measured tissue sodium in the same patients — **in women with and without
lipedema**, because the transcript-level difference is present in both
(§3.1). *Falsified if* nuclear TonEBP and VEGF-C protein do not differ by depot
once controls are included. *Cost tier:* immunohistochemistry on existing banked
tissue. Sharpened, with four further predictions, in
[the-sodium-observation §6](the-sodium-observation.md#6-what-follows-as-predictions).

**P4 — Conservative therapy does not change fibrosis on any timescale patients
actually receive.** *Test:* shear-wave elastography (already validated against
pain in lipedema, PMID 41832313) before and after a 6-week decongestive course.
*Falsified if* stiffness falls and stays down at 3 months. *Predicted:* transient
change tracking fluid, reverting within weeks — because the matrix phenotype has
no active transcriptional programme to interrupt.

**P5 — Mechanical loading is anti-fibrotic in lipedema stromal cells, and that is
testable without a patient.** *Test:* add cyclic compressive or vibratory loading
as an arm to the 3D adipose spheroid screen this repository has already costed
([17](../knowledge-base/17-what-the-experiment-costs.md)), reading out collagen
deposition and myofibroblast markers, ± a Piezo1 inhibitor. *Falsified if*
loading does not reduce collagen deposition, or does so independently of Piezo1.
*Why it matters:* it is the only way to find out whether the vibration-plate
story has any biology behind it **before** anyone runs a clinical trial on it —
and if loading is anti-fibrotic only at parameters no consumer device produces,
that is a useful negative to publish.

**P6 — Pain relief from conservative care is a fluid/sodium effect, not an
analgesic one.** *Test:* co-register ²³Na MRI with quantitative sensory testing
(the Dinnendahl battery, PMID 38617100) before and after therapy. *Falsified if*
pressure pain threshold improves without any change in tissue sodium.
*Predicted:* pressure pain threshold tracks sodium; vibration detection threshold
— abnormal at the thigh in non-obese lipedema — does not move, because it
reflects a fibre abnormality rather than a loading state.

---

## 5. What this page does not claim

- **It does not claim any conservative therapy modifies the disease.** Every
  tissue change reported above is measured over hours to weeks and is compatible
  with fluid and electrolyte redistribution.
- **It does not claim vibration plates help, or that they do not.** It claims
  the lipedema evidence is two small, unreplicated trials without a sham
  ([whole-body-vibration](whole-body-vibration.md), corrected 2 January 2027), and that
  the mechanistic case is borrowed from other tissues.
- **It does not resolve the 8% problem.** LIPLEG's conservative arm remains the
  only randomised estimate of the care most patients receive, and the therapies
  on this page are what that arm consisted of.
- **It is not a recommendation about anyone's treatment**, including dietary
  sodium, which is a prediction to test and not advice to follow.

---

## 6. How the counts on this page were produced

[`methods/conservative-coverage/therapy_coverage.py`](../methods/conservative-coverage/therapy_coverage.py)
counts, for each therapy keyword, how many of the 810 records in
[`literature/pubmed-corpus.json`](../literature/pubmed-corpus.json) carry it **in
the title**. The stored corpus holds metadata only, so these are **lower bounds**
on coverage, used here to support only the claim a lower bound can support: that
some therapies are entirely absent from the titles of the lipedema literature.
Live PubMed counts quoted in §2.5 and §3.4 were run against E-utilities on
2026-12-31 with the queries written out in the text, so they can be re-run.

```bash
python3 -I methods/conservative-coverage/therapy_coverage.py
```

| Therapy keyword | Records with keyword in title | Share of corpus |
|---|---|---|
| Liposuction / surgery | 118 | 14.6% |
| Diet / nutrition / ketogenic / carbohydrate | 35 | 4.3% |
| Compression (garment, bandage, pneumatic) | 24 | 3.0% |
| Exercise / training / physical activity / aquatic | 16 | 2.0% |
| Manual lymphatic drainage / decongestive therapy | 12 | 1.5% |
| Extracorporeal shockwave therapy | 7 | 0.9% |
| Kinesio taping | 2 | 0.2% |
| Low-level laser | 1 | 0.1% |
| Massage (named as such) | 1 | 0.1% |
| Whole-body vibration / vibration plate | 1 (was 0: the pattern missed "vibrotherapy") | 0.1% |
| **Sauna / hyperthermia / cryotherapy** | **0** | **0%** |
| **Dry brushing** | **0** | **0%** |
| **Rebounding / trampoline** | **0** | **0%** |
