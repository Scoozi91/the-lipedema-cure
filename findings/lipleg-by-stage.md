# Does operating earlier work better? The stage-stratified read of LIPLEG

**Short answer: the treatment effect is identical at every stage — but patients operated early end
up in a much better place, and it costs far less to get them there. Those two statements are both
true and they are usually confused with each other.**

LIPLEG (Podda M, Schmidt J, Cornely ME et al., *Lancet* 2026, doi:10.1016/S0140-6736(26)00910-4,
PMID 42692034) stratified randomisation by lipoedema stage and was powered to demonstrate the effect
**within each of stages I, II and III** (~135 patients per stage, 90% power). That makes it the only
dataset in existence that can speak to whether earlier surgery is better — the pivot of the
"is early intervention disease-modifying?" question in
[Route C](../knowledge-base/13-three-routes-to-a-cure.md) and the premise of NCT05284266.

All numbers transcribed from the published paper (Tables 1–3, Figure 2) and the supplementary
appendix, both in [`literature/`](../literature/). Reproduce with `python3 -I stage_heterogeneity.py`.

---

## 1. The treatment effect does not vary by stage

| Stage | Liposuction | Conservative | OR (95% CI) |
|---|---|---|---|
| **I** | 61/90 (**67.8%**) | 4/42 (9.5%) | 20.0 (6.5–61.3) |
| **II** | 69/95 (**72.6%**) | 3/45 (6.7%) | 37.2 (10.6–130.3) |
| **III** | 60/93 (**64.5%**) | 3/45 (6.7%) | 25.5 (7.3–88.5) |
| **Total** | 190/278 (68.3%) | 10/132 (7.6%) | **26.3 (13.2–52.6)** — our crude OR from these counts; the paper reports **26.2 (13.1–52.5)** |

- **Woolf test for homogeneity of odds ratios: χ² = 0.52, df = 2, p = 0.770.** No evidence whatever
  that the treatment effect differs by stage.
- **Liposuction response rates 67.8% / 72.6% / 64.5%: χ² = 1.45, p = 0.484.** Indistinguishable.
- Inverse-variance pooled OR = 26.0, against the paper's reported 26.2 — a check that the
  transcription is sound.

**So: surgery is not more effective in early disease.** Anyone arguing for early operation on the
grounds that it "works better" is not supported by this trial. The authors' own conclusion is that
liposuction "can be considered in patients at all stages", and that is exactly what the data say.

## 2. What the odds ratios hide: where patients actually end up

This is the part that matters and that a forest plot of odds ratios conceals completely.

| Stage | Baseline pain | Pain at 12 months | Change (descriptive) | Change (MMRM) | Treatment difference (95% CI) |
|---|---|---|---|---|---|
| **I** | 5.5 | **1.8** | −3.87 | −3.76 | −4.24 (−4.99 to −3.49) |
| **II** | 6.4 | 2.7 | −3.69 | −3.68 | −3.85 (−4.58 to −3.12) |
| **III** | 6.8 | **3.1** | −3.67 | −3.41 | −3.98 (−4.87 to −3.09) |

MMRM estimated marginal means at 12 months: **1.85 / 2.37 / 2.92**; all-stage mean change −3.74.

- **The pain reduction is near-constant: −3.87 / −3.69 / −3.67 descriptively (spread 0.2), and
  −3.76 / −3.68 / −3.41 in the MMRM — where stage III gets the smallest reduction, not the
  largest.** An earlier version of this table printed "−3.7" in all three rows, which rounded two
  of the trial's three figures wrongly.
- **The pain patients are left with is not near-constant: 1.8 at stage I, 3.1 at stage III**
  (MMRM 1.85 vs 2.92).

The reason is simply that stage I patients start lower (5.5 vs 6.8). Liposuction subtracts a roughly
fixed amount of pain; where you finish depends on where you started.

**A 1.3-point difference in residual pain is not a rounding error** — the trial's own definition of
success was a 2-point reduction, so this is most of a clinically meaningful unit, permanently, for
the rest of the patient's life.

### What this does and does not mean

**It is a strong clinical argument for operating earlier.** Not because surgery works better, but
because the disease accrues pain over time and surgery removes a fixed quantity of it. Catch someone
at stage I and they end up near-painless; catch them at stage III and they do not.

**It is not evidence of disease modification.** The pattern is exactly what you would see if
lipoedema progresses on its own schedule and surgery simply subtracts a constant. To show that
early surgery *alters the course*, you would need to randomise **timing**, follow for years, and show
that operated stage I patients do not become stage III patients. LIPLEG randomised treatment
**within** stage, so it cannot address this, and the 36-month follow-up — still ongoing — is the
nearest thing that will.

**A confound worth naming:** stage is cross-sectional, not a clock. Stage I patients were also
younger (mean 39 vs 44 in stages II and III, from the Table 3 model covariates). Some of the
"better outcome at stage I" could be age, not stage.

## 3. What it costs to treat late

Same benefit, substantially more surgery.

| Stage | Needed all 4 liposuctions | Cumulative aspirate | Course length |
|---|---|---|---|
| **I** | 50/85 (**59%**) | 13.8 L | 106 days |
| **II** | 51/92 (55%) | 16.5 L | 105 days |
| **III** | 76/88 (**86%**) | **18.7 L** | **126 days** |

- **Stage III vs stage I, odds of needing all four procedures: OR 4.4 (2.1–9.4), Fisher p = 6.6×10⁻⁵.**
- **+4.8 litres** of cumulative aspirate, and a course three weeks longer.

Across the trial, 47% of liposuction patients had an adverse event and 8% a serious one. Those harms
scale with the number of procedures and the volume removed. The trial protocol itself caps aspirate
at 6 L per procedure (8 L above 80 kg body weight) and notes this limit "is particularly important
for patients in stage III".

**So treating late means the same pain relief, more residual pain, significantly more surgery, more
litres aspirated, and proportionally more exposure to the harms** — set against the field's other
hard datum, a mean 19.9-year diagnostic delay
([02 §2.4](../knowledge-base/02-epidemiology.md#24-diagnostic-delay)).

## 4. The one place stage I does worse

| Endpoint | Stage I | Stage II | Stage III |
|---|---|---|---|
| SF-36 physical | 18.3 (6.2–53.6) | 16.3 (5.8–46.1) | 21.4 (7.5–60.4) |
| **SF-36 mental** | **2.1 (0.9–4.9) — not significant** | 3.5 (1.5–8.5) | 2.5 (1.1–5.9) |
| DLQI | 5.7 (2.1–15.2) | 5.9 (2.1–16.4) | 6.5 (2.5–17.3) |
| PHQ-9 depression | 10.3 (2.3–46.7) | 11.3 (2.6–50.1) | 11.4 (2.6–50.7) |
| **Weight** | **3.1 (0.6–14.9) — not significant** | 9.5 (1.2–74.0) | 9.2 (1.2–72.6) |

In stage I, neither the **mental-health component** nor **weight reduction** reached significance.
The paper also notes no improvement in the WHOQOL-BREF social domain in stages I and III.

Most likely a floor effect — stage I patients are less distressed and less heavy to begin with, so
there is less to recover. It is a caution against promising early patients a psychological benefit,
and it is a reason the case for early surgery should rest on **pain and avoided surgical burden**,
not on quality-of-life claims.

---

## 5. Bottom line

| Claim | Verdict |
|---|---|
| "Liposuction works better in early lipoedema" | **No.** p = 0.77 for any difference in effect |
| "Patients operated early end up better off" | **Yes.** 1.8 vs 3.1 residual pain, a 1.3-point gap |
| "Treating late costs more surgery" | **Yes.** OR 4.4 for needing all four procedures, +4.8 L |
| "Early surgery is disease-modifying" | **Unknown, and this trial cannot tell us.** It randomised treatment within stage, not timing |
| "Early patients also gain psychologically" | **Not shown.** Mental health and weight both non-significant at stage I |

**The practical conclusion:** the case for operating early is real but it is an *arithmetic* case,
not a biological one — less accrued pain to remove and less tissue to remove it from. The biological
question, whether intervening early changes what the disease does next, is still open and needs a
trial that randomises timing. **NCT05284266 (The National Lipedema Study, Haraldsplass, n=220, early
vs late vs conservative) is the only study in the world positioned to answer it**, and on this
evidence it is the single most important trial currently running in lipedema.

A secondary conclusion worth carrying into any future trial design: **because the pain reduction is
near-constant at roughly 3.7 points regardless of stage, the primary endpoint should be residual
pain, not pain reduction.** Reduction is insensitive to exactly the thing we want to detect.
