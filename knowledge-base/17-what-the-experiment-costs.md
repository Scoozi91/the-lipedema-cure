# 17 — What the spheroid experiment actually costs, for one person

> **Verdict first: the experiment costs roughly $7,000–9,000 in materials and
> $30,000–75,000 to have run properly. One person with no lab, no institution and
> no grant cannot do it alone — and the binding constraint is not money, it is
> that human primary cells legally require a containment level and an
> institutional approval that a private individual cannot obtain. The realistic
> route is a collaborating academic lab, where the cash cost drops to roughly
> $0–8,000 and the real cost is months of persuasion. The cheapest genuinely
> useful next step costs about $200.**

All prices are US list, Fisher Scientific or the named vendor, checked
December 2026. Items marked **(est.)** are vendors who hide prices behind a
sign-in; those are honest estimates, not quotes. Nothing here is a quote.

---

## 1. The experiment

**[Read this as a website](https://scoozi91.github.io/the-lipedema-cure/knowledge-base/17-what-the-experiment-costs.html#1-the-experiment)**

### What it tests

The LINCS screen ([the repurposing screen](../findings/drug-repurposing.md))
produced three mechanistically distinct anti-fibrotic candidates in adipose-derived
stem cells: **pravastatin**, a **ROCK inhibitor**, and **pictilisib (PI3K)**. All
three are transcriptional hints in flat culture. This experiment asks whether any
of them reduces actual collagen in a three-dimensional adipose-stromal tissue.

### Design

| Element | Specification | Why |
|---|---|---|
| Cells | Human adipose-derived MSC, **3 unrelated female donors**, passage ≤5 | Donor variation in ASC behaviour is large. One donor is not a result |
| Format | **Spheroids**, 5,000 cells/well, ultra-low-attachment round-bottom 96-well, 100 µL | The 2026 Frontiers review (PMID 42093722) showed responses invert between 2D and 3D. 2D would not be worth running |
| Fibrotic stimulus | **TGF-β1, 10 ng/mL**, from day 3, refreshed every 48 h | Without it there is no fibrosis to reduce. This is the single most commonly omitted control in this kind of work |
| Compounds | Pravastatin 0.1–30 µM; ROCK inhibitor 0.03–10 µM; pictilisib 0.01–3 µM — **5 half-log concentrations each**, DMSO ≤0.1% | A single concentration cannot distinguish a real effect from a toxic one |
| Treatment | Day 3 → day 10 (7 days) | Long enough for matrix turnover |
| **Primary readout** | **Hydroxyproline per µg DNA**, on pools of 6 spheroids | Collagen protein, not mRNA. The whole point is to stop measuring transcription |
| **Mandatory co-readout** | **CellTiter-Glo 3D viability** on parallel wells | **Non-negotiable.** Our own screen was initially topped by thiostrepton and puromycin because they kill the cell and collagen falls with it. Any result without a viability arm is uninterpretable |
| Free extra | Brightfield spheroid diameter, days 0/3/7/10 | Costs nothing, catches gross toxicity early |
| Success criterion | ≥30% reduction in hydroxyproline/DNA with <20% viability loss, in **≥2 of 3 donors** | |

**This is a pilot, not a powered study.** Three donors with six-spheroid pools
detects a large effect reliably and a moderate one not at all. It is designed to
kill candidates cheaply, which is what it should do at this stage.

### Scale

16 conditions (3 compounds × 5 doses + TGF-β1-alone control) × 3 donors, with
6 spheroids per hydroxyproline pool and 6 replicate wells for viability
→ **~8 spheroid plates**, ~48 hydroxyproline samples, ~300 viability wells.

---

## 2. Materials, itemised

| Item | Vendor / catalogue | Unit price | Needed | Cost |
|---|---|---|---|---|
| Human adipose-derived MSC | [ATCC PCS-500-011 via Fisher 502382303](https://www.fishersci.com/shop/products/adiposederived-mesenchymal-ste/502382303) | **$722.75** | 3 donors | **$2,168** |
| MSC growth medium + supplement kit | ATCC PCS-500-030 / Lonza MSCGM | ~$350 **(est.)** | 3 × 500 mL | ~$1,050 |
| Recombinant human TGF-β1 | [PeproTech 100-21C via Fisher 10021C10UG](https://www.fishersci.com/shop/products/human-tgf-beta-1-recombinant-protein-peprotech-4/10021C10UG) | **$224.00** / 10 µg | 1 | **$224** |
| 96-well ULA spheroid microplate | [Corning 7007 via Fisher 12456721](https://www.fishersci.com/shop/products/corning-96-well-ultra-low-attachment-treated-spheroid-microplate/12456721) | **$346.00** / 5 plates | 2 cases | **$692** |
| Pictilisib (GDC-0941) | [MedChemExpress via Fisher 501873849](https://www.fishersci.com/shop/products/pictilisib-10mg/501873849) | **$67.32** / 10 mg | 1 | **$67** |
| Pravastatin sodium | Sigma P4498 | ~$100 **(est.)** | 1 | ~$100 |
| ROCK inhibitor (GSK-429286A or fasudil) | MedChemExpress / Selleck | ~$150 **(est.)** | 1 | ~$150 |
| CellTiter-Glo 3D | [Promega G9681 via Fisher PRG9681](https://www.fishersci.com/shop/products/celltiter-glo-3d-cell-viability-assay-3/PRG9681) | **$197.23** / 10 mL | 4 | **$789** |
| Hydroxyproline assay kit | Sigma MAK008 (100 tests) | ~$450 **(est.)** | 1 | ~$450 |
| dsDNA quantitation (normaliser) | Qubit / PicoGreen | ~$300 **(est.)** | 1 | ~$300 |
| Plasticware, tips, flasks, TrypLE, DPBS, FBS, DMSO, hydrolysis vials | — | — | — | ~$1,200 **(est.)** |
| Cold-chain shipping on cells and cytokine | — | ~$150 each | 4 shipments | ~$600 |
| Plate-reader time (absorbance + luminescence) | [UW Carbone SMSF rate](https://cancer.wisc.edu/research/resources/ddc/smsf/equipment-services/) | **$84 / hour** | ~6 h | **$504** |
| | | | **Total** | **≈ $8,300** |

Call it **$7,000–9,000** depending on how much glassware and medium a host lab
already has. **This is consumables only. It buys no labour, no equipment and no
lab.**

### Time

Roughly **6–8 weeks of hands-on work** for someone who already knows primary cell
culture: 2–3 weeks thawing and expanding three donors to passage 4, 1 week forming
and treating spheroids, 1 week of assays, 1–2 weeks of analysis and repeats.
Nobody does that full-time, so **3–4 calendar months** is realistic.

---

## 3. The three routes, priced honestly

### Route 1 — Pay a contract research organisation: **$30,000–75,000, 4–7 months**

Materials are under 20% of this. The rest is a skilled scientist's time at a
fully-loaded commercial rate: roughly 250–400 hours at $150–250/hour.

A minimal version — **one** donor, hydroxyproline and viability only, three
compounds at three concentrations — would come in around **$15,000–25,000**. It
would also be a weaker experiment than the one above, because single-donor ASC
results are the main reason this literature contradicts itself
([chapter 11, contradiction 3](11-open-questions-and-gaps.md)).

For scale, academic core facilities publish their rates:
[Harvard ICCB-Longwood](https://iccb.med.harvard.edu/small-molecule-fees) charges
a **$6,541 set-up fee at academic rates and $14,718 at industry rates** before any
wells are screened, and explicitly excludes reagents and consumables, which the
customer pays for. A private individual is charged industry rates, not academic
ones. Cores are also built for large library screens, not three compounds in
primary spheroids, so a dedicated CRO is the right customer here.

**Get three written quotes.** The numbers above are derived from published core
rates and standard commercial multiples, not from anyone's price list, and real
quotes vary by more than twofold.

### Route 2 — Find an academic lab to run it as a collaboration: **$0–8,000 cash, 3–12 months to land it**

**This is the realistic route and it is not close.** A lab that already does
adipose 3D culture has the cells, the incubators, the biosafety approval and the
trained hands. What it does not have is a reason to spend a student's time on
somebody else's idea. The cash you might contribute is the materials bill above;
the real cost is months of persuasion and giving up control of timing, priority
and authorship.

Three named, non-speculative targets, in order:

> **Corrected December 2026.** An earlier version of this list named "Rebecca
> Abbott (Rutgers)" and "the Strohmeier / Salzburg group". Both were wrong. The
> names and institutions below were checked against the lab's own page and against
> the affiliations printed on the paper. Getting a prospective collaborator's name
> and university wrong in the first line is the one error that guarantees no reply.

1. **Prof. Rosalyn D. Abbott** — Associate Professor of **Biomedical Engineering,
   Carnegie Mellon University**, with a **courtesy** appointment in Materials
   Science and Engineering ([faculty
   page](https://bme.engineering.cmu.edu/directory/bios/abbott-rosalyn.html),
   [lab page](https://www.cmu.edu/bme/abbott-lab/index.html)). An earlier version
   of this line gave the two as joint departments; PubMed lists the primary
   appointment only. Senior author of
   the 2026 Frontiers review of in vitro lipedema models (PMID 42093722), and her
   group built the **silk-fibroin adipose scaffold that sustains lipid-laden cells
   from liquefied human adipose tissue for more than three months**, with
   triglyceride content and glycerol secretion maintained (Abbott et al. 2016,
   PMID 27197588). Best single
   fit in the world for this experiment.
2. **Sara Al-Ghadban, PhD** — Senior Research Scientist, Department of Plastic
   Surgery, Maxillofacial & Oral Health, **University of Virginia**
   ([profile](https://med.virginia.edu/plastic-surgery-and-oral-health/research-activities/basic-science-research-program-scott-hollenbeck-md/laboratory-scientist/)).
   The only group that has published **lipedema ASC spheroids** (2020b, 2024),
   including the 2D-versus-3D estrogen reversal. Has the exact assay and the
   exact cells — lipedema donors, not generic ASCs.
3. **Dr Eleni Priglinger** (corresponding author) and **Karin Strohmeier** (first
   author) — **Ludwig Boltzmann Institute for Traumatology in cooperation with the
   AUVA, Vienna**, and the Austrian Cluster for Tissue Regeneration, with
   co-authors at the University of Applied Sciences Upper Austria (Linz) and the
   Austrian Center for Lipedema. Produced the CDH5 endothelial barrier result
   (2022) that
   [Route A](13-three-routes-to-a-cure.md#route-a--break-the-self-reinforcing-stromal-loop)
   rests on. **Not Salzburg**, as this chapter previously said.

What to send is **not** a request. It is the protocol in section 1, the
[LINCS analysis](../findings/drug-repurposing.md) with its caveats intact, and
an offer to fund the consumables. The thing that makes this credible is that the
analysis is already done, already documented, and already
[says what is wrong with itself](../findings/control-tests-and-retractions.md).

### Route 3 — Do it yourself: **not viable, and not a money problem**

**Human primary cells require BSL-2 containment.** Institutional policy is
uniform on this: human cell cultures "shall be handled in accordance with the
OSHA Bloodborne Pathogens Standard and under BSL-2 containment" unless the
researcher has documented screening for bloodborne pathogens
([UT Austin biosafety guidance](https://research.utexas.edu/resources/research-integrity-and-compliance/biosafety/policies-and-procedures/guidelines-for-working-safely-with-human-cell-lines)),
and the work requires a biosafety form approved by an **Institutional Biosafety
Committee**. A private individual has no IBC and cannot obtain one.

The obvious workaround does not work either. **[BioCurious](https://biocurious.org/membership/),
the best-known community biology lab, charges $130/month plus a $120 setup fee,
with tissue culture as a $100/month add-on — and its tissue culture lab is
explicitly "BSL1 only!"** It is not permitted for this work and says so. Community
labs are genuinely valuable; they are not a route to human primary cell culture.

Most suppliers also require an institutional or business account and will not
ship primary human cells to a residential address.

Equipping a compliant space privately means a Class II biosafety cabinet, a CO₂
incubator, a refrigerated centrifuge, an inverted microscope, a luminescence and
absorbance plate reader, a −80 °C freezer and liquid nitrogen storage —
**roughly $50,000–90,000 in capital**, before the certification, the waste
contract and the training. And doing human-cell work untrained is a real hazard to
whoever is in the building, not a paperwork problem.

**Do not attempt this route.** It is the one place in this whole project where
the answer is simply no.

---

## 4. So what should one person actually do

### The honest summary

You can afford the reagents. You cannot afford the labour, and you cannot legally
obtain the lab. **A partner is not optional.** Every version of this that works
runs through somebody who already has a certified tissue-culture facility — a
university lab, a hospital research unit, or a CRO you pay. The money question
("can I fund this?") has a better answer than the access question ("can I run
this?"), and the access question is the one that decides it.

That is not a reason to stop. It changes what you spend effort on: **the next
move is recruitment, not procurement.**

### The cheapest genuinely useful next step: about $200

Two things, in order.

**(a) Free — send the protocol.** Section 1 is already a complete, specified,
costed protocol with a success criterion and an offer to fund consumables. The
three targets above are named. Sending it costs nothing and addresses the actual
bottleneck. Most unsolicited research approaches fail because they ask for
something; this one arrives with the analysis done, the costs worked out, and its
own weaknesses listed.

**(b) Not ~$200, and not by you — propose the statin question to the people who
already run this survey.**

> **Corrected December 2026.** This section previously said a statin survey would
> cost "about $200 and some time", citing the 2026 GLP-1 lipedema survey
> (PMID 42656629) as precedent for an individual running one. Checking the
> authorship of that paper: **every author is affiliated to the Lipedema
> Foundation**. It is not a precedent for an individual. It is evidence that an
> organisation already runs this exact design, with 2,852 respondents and the
> ethics apparatus in place. Two costs were also missing — an ethics review, which
> an unaffiliated person must buy from an independent board for more than the
> survey costs, and electronic PROMIS administration, which is
> [fee-exempt for non-profits and not for individuals](https://www.healthmeasures.net/explore-measurement-systems/promis/obtain-administer-measures).
> **The right move is to hand a drafted instrument to the Foundation, not to
> field it.** The reasoning is in
> [`outreach/statin-survey/ethics-and-approvals.md`](../outreach/statin-survey/ethics-and-approvals.md),
> and the instrument itself is
> [drafted and free to take](../outreach/statin-survey/instrument.md).

Our top candidate is **pravastatin**. A substantial fraction of women with
lipedema are over 50 and some are **already taking statins** for ordinary
cardiovascular reasons. That is an accidental natural experiment sitting in the
patient population, and nobody has looked at it.

A structured survey — statin use, which statin, duration, and symptom course —
is cheap to design and the field already accepts the design: the GLP-1 survey
above drew 2,852 respondents using PROMIS Global-10 and a three-way exposure
stratification, and [15](15-what-i-need-from-you.md) notes recruitment is not this
field's bottleneck. What is not cheap is the apparatus around it, which is why
[the drafted instrument](../outreach/statin-survey/instrument.md) is written to be
handed over rather than hosted.

- If women on long-term statins report no difference in course, **pravastatin
  dies for the price of a questionnaire instead of $40,000.**
- If they report a difference, that is the single strongest argument available for
  funding the real experiment — and it is the kind of result that makes a lab
  return your email.

**The caveats are serious and belong on the front page of any such survey.**
Statin users are older, heavier and have more comorbidity than non-users, so
confounding by indication is severe; recall of symptom change over years is poor;
and self-selected survey samples are not representative. **This cannot establish
that pravastatin does anything.** It is a screening step that tells you whether
the expensive experiment is worth arguing for. Treat a positive result as a reason
to ask a question, never as evidence of benefit, and say so to anyone you show it
to.

### What not to spend money on

- **Buying cells "to have them ready."** They have a shelf life, they need liquid
  nitrogen, and without a lab they are a $722 vial of nothing.
- **A fourth re-analysis of public data.** The last two both came back negative
  ([control test](../findings/control-tests-and-retractions.md),
  [no-floor model](../findings/metabolic-model.md)). The public molecular
  footprint of this disease is two GEO datasets and one proteomics deposit; it is
  close to exhausted, and that is itself the finding. *(Updated 1 January 2027: that count missed four
  sequencing projects. A fourth re-analysis has since used them and was
  [also negative](../findings/whole-tissue-control.md).)*
- **Paywalled papers**, mostly. Fifteen of the twenty key papers are free in PMC
  ([15](15-what-i-need-from-you.md)).
