# Pre-specified tests: the Santella 2026 methylation data against normal body-site differences

Written 1 January 2027 after reading the paper, its Table S1 and the sample sheet, and **before** opening any
value in the comparison dataset (GSE47512). What we had already seen: Table S1 is rich in
positional genes (TBX15, PITX2, HOXA3, HOXA5, HOXC10), and AKT1 has three 5′UTR sites near −0.30.
So "the positional genes differ" is an observation that prompted this, not a test of it.

**Data**

- E-MTAB-15365 (Santella 2026): 4 lipedema v 4 control, EPIC v2, authors' normalised values.
  The sample sheet says every sample is leg. The RNA from the same study says the
  controls are abdomen and breast (`findings/whole-tissue-control.md`).
- GSE47512: abdominal v gluteal subcutaneous fat from 6 women, 450K, 12 arrays, labelled "normal state".
  Here "site difference" means gluteal minus abdominal.

**Tests**

- **M0 — Reproduction.** Lipedema minus control, recomputed from the deposited values, should
  match the published difference for the published sites.
- **M1 — Is the published signature a body-site signature?** Over published sites present on the
  450K array: Pearson r between lipedema-minus-control and the site difference, and the share with
  the same sign. Null: every re-labelling of depot within the reference donors. Positive means
  r > 0 with exact p at the minimum attainable and sign agreement above 60%.
- **M2 — The same without positional genes.** M1 after removing HOX, TBX, PITX, IRX, EN, SHOX,
  SIM, EMX, MEIS, PRRX, NKX genes. If M1 survives only with them, the overlap is narrow.
- **M3 — AKT1.** Site difference at the three published AKT1 sites. This can show a body-site
  explanation. It cannot exclude one, because gluteal is not arm or lower leg and breast is not
  represented.
- **M4 — Layout.** Where each group sits on the chip, from the sample sheet.

**What this design cannot do:** separate lipedema from body site inside E-MTAB-15365. No sample
there is limb fat from a woman without lipedema, as far as the RNA shows.

## Added after the first run, before opening the data they use

M1 missed its bar: r = 0.55, but 7 of 64 relabellings do as well (p = 0.11). The bar was badly
designed, because r ignores scale and flipping one donor leaves most of the signal in place. We keep
that result as a miss and add, labelled **post hoc**:

- **M1b** — r computed separately in each of the six reference women. Positive means all six above 0.

None of the three AKT1 sites is on the 450K array, so M3 could not run. Two replacements:

- **M3b** — 450K sites within 1 kb of the published AKT1 sites, same site difference.
- **M5 — Is the AKT1 change a cell-mix change?** Methylation at the three sites in purified cells
  from the Loyfer 2023 atlas (GSE186458). Lipedema samples here carried more fat-cell RNA. If fat
  cells are unmethylated at these sites and the other fat-tissue cells are methylated, more fat
  cells alone lowers the reading. If fat cells are as methylated as the rest, cell mix is excluded.

M3b turned out uninformative before the site difference was looked at: the 450K sites within 1 kb of
the published AKT1 sites do not differ between groups in Santella's own data, so they
cannot stand in for the ones that do.

M5 uses these atlas samples, chosen by name before reading any value: three adipocyte; two
saphenous-vein and one aorta endothelium; one dermal and one heart fibroblast; one
coronary smooth muscle; two macrophage (colon, lung interstitial) and one monocyte; one CD3 T cell.
Coordinates come from the EPIC v1 manifest (hg19), so AKT1 cg20043402, which is new in v2, has no
coordinate here. Two extensions:

- **M5b** — over all published sites with a coordinate: r between lipedema-minus-control and
  adipocyte-minus-other-cells methylation.
- **M6 — Fat-cell share from the methylation itself.** Non-negative least squares on up to 100
  marker sites per cell class (adipocyte, endothelial, stromal, immune), chosen from the atlas alone
  among deposited sites, published sites excluded. Compare the adipocyte share between groups, then
  ask what AKT1 difference that share change predicts: share change × (adipocyte − other cells).
  Cell mix explains AKT1 if it predicts at least half of −0.30, and is rejected as the main
  explanation if it predicts less than a quarter.

Result of M5/M6 before the next step: cell mix is rejected for AKT1. Unexpectedly, purified fat, vessel
and stromal cells are all near 0.05 at these sites, close to the *lipedema* samples (0.07 to 0.25) and
far from the *controls* (0.33 to 0.55). That raises a question we had not planned:

- **M7 (post hoc) — Which group is unusual at AKT1?** Values at the same sites in other whole
  subcutaneous fat run on EPIC arrays. If ordinary fat reads 0.3 to 0.55, lipedema is the unusual
  group. If it reads 0.05 to 0.25, the controls are.

M7 result: the controls are the unusual group at AKT1. Last test, written before running it:

- **M8 (post hoc) — Do the paper's paired genes hold up where body site is matched?** The 150-odd
  genes in Table S3 change in both methylation and expression. Compare their published expression
  direction with lipedema v control **thigh** in PRJNA940039. Null: agreement expected from
  the same number of random genes with the same published up/down split, 10,000 draws. Agreement well
  above the null would say some of the signal is not body site.

M8's first null draws random genes, which ignores that genes move together and so overstates
significance. The reported p-value therefore comes from a second null: re-labelling the women of
PRJNA940039 10,000 times. Run for thigh, and for the spared abdomen as the comparison, each with and
without the cell-share covariates used in `methods/whole-tissue-control/`.
