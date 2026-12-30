# Statin use in lipedema — survey instrument

**Status: draft, never fielded.** Written to be handed to an organisation that
already runs surveys of this kind. Read
[`ethics-and-approvals.md`](ethics-and-approvals.md) first — it explains why this
should not be self-administered.

## Why this question

Pravastatin is the strongest reproducible anti-fibrotic hit in
[our LINCS screen of adipose-derived stem cells](../../findings/drug-repurposing.md)
(selectivity +2.85, lowest across replicate signatures +2.47, 181 registered
trials, approved). The hypothesis is that statins reduce the fibrotic programme in
lipedema stroma.

**Mean age in the GLP-1 lipedema survey was 52.4 years.** Statin prescribing is
common in that group for ordinary cardiovascular reasons. So a substantial number
of women with lipedema have been taking a candidate drug for years, incidentally,
and nobody has asked them anything. This costs a question set, not a trial.

## Design

A near-exact replication of the GLP-1/GIP survey (PMID 42656629): cross-sectional,
patient-reported, online, **stratified by exposure into current users,
discontinued users and never-users**, with PROMIS Global-10 as the health measure.
Reusing that design is deliberate — it is already validated in this population,
the comparison between the two drug classes becomes possible, and the recipient
does not have to learn a new instrument.

**Two additions to that design**, both aimed at the same weakness:

1. **A negative-control exposure.** Never-users of statins who take another
   long-term daily medication for a chronic condition (levothyroxine, an
   antihypertensive, a PPI) form a fourth group. If statin users report
   improvement and this group reports the same improvement, the finding is about
   taking a pill and being under medical care, not about statins. **Without this
   group a positive result is close to uninterpretable**, which is the main
   methodological criticism of surveys of this type.
2. **A concurrent-treatment block** (Q24–Q26). Liposuction during the same window
   is the obvious confounder in a population where
   [two thirds of surgical patients improve](../../findings/lipleg-by-stage.md),
   and a respondent attributing that to a statin is an entirely natural error.

### Primary outcome, pre-specified

Difference in **current leg pain (Q18a, 0–10)** between current statin users and
never-users, adjusted for age, BMI category, menopausal status, diabetes, lipedema
stage and concurrent lipedema treatment.

### What would count as a signal worth acting on

A ≥1.5-point lower pain score in current users **that is not matched in the
negative-control exposure group**, and that survives adjustment. Anything less is
noise. State this before fielding, not after seeing the data.

### Target and power

≥800 respondents with ≥150 current statin users. The GLP-1 survey drew 2,852, so
this is attainable through the same channels. At 150 versus 400 a 1.5-point
difference on a 0–10 scale is detectable comfortably; a 0.5-point difference is
not, and the study is not designed to find one.

---

# The instrument

Notation: **[single]** one answer, **[multi]** all that apply, **[NRS 0–10]**
slider or radio scale. Items marked **(screener)** route respondents out.
Items marked **(PROMIS)** must be reproduced exactly as published, unmodified —
altering wording or recall window invalidates the scoring.

## Front page — before any question

> **What this is.** A research survey about whether women with lipedema who happen
> to take cholesterol-lowering medication (statins) report different symptoms from
> those who do not. It takes about 12 minutes.
>
> **Who is asking.** [Name], an independent researcher with no institutional
> affiliation and no commercial funding. The analysis behind this question, and
> the things it got wrong, are public at [repository URL].
>
> **What this survey cannot tell us.** It cannot show whether statins help
> lipedema. People who take statins are older, heavier and have more other
> illnesses than people who do not — that is why they were prescribed them. No
> amount of analysis removes that difference. At best this tells us whether a
> proper trial is worth arguing for.
>
> **Please do not start or stop any medication because of this survey or anything
> it finds.** That is a conversation with your own doctor.
>
> **Your answers are anonymous.** We do not ask for your name or email and do not
> record your IP address. Because of that, we cannot find your responses again,
> so they cannot be withdrawn after you submit.
>
> **Questions or complaints:** [contact]. Reviewed by: [ethics body, or state
> plainly that none has reviewed it].

**Q0 (screener) [single]** — Have you been diagnosed with lipedema by a
healthcare professional?
`Yes` / `No, but I believe I have it` / `No`
→ Route 2 and 3 to a thank-you page. Say why: the question is about diagnosed
disease and mixing in self-identification makes the answer unusable.

**Q1 (screener) [single]** — Are you 18 or older? `Yes` / `No`

---

## Block A — About you

**Q2 [single]** Age: `18–29` / `30–39` / `40–49` / `50–59` / `60–69` / `70+`

**Q3 [single]** Sex at birth: `Female` / `Male` / `Prefer not to say`

**Q4 [single]** Country of residence: *(drop-down)*

**Q5 [single]** Height and weight, or BMI if you know it: *(numeric, optional —
"skip if you would rather not")*

**Q6 [single]** Menopausal status: `Pre-menopausal` / `Peri-menopausal` /
`Post-menopausal` / `Surgical menopause` / `Not sure`

**Q7 [multi]** Have you been diagnosed with any of these?
`Type 2 diabetes` / `High blood pressure` / `High cholesterol` /
`Heart disease` / `Hypothyroidism` / `Lipoedema-related lymphoedema` /
`None of these` / `Prefer not to say`

## Block B — Your lipedema

**Q8 [single]** Year of diagnosis: *(numeric)*

**Q9 [single]** Stage, if you have been told one:
`Stage 1` / `Stage 2` / `Stage 3` / `Stage 4` / `I have not been told a stage`

**Q10 [multi]** Which areas are affected? `Lower legs` / `Thighs` / `Hips` /
`Upper arms` / `Lower arms` / `Trunk`

**Q11 [multi]** Which treatments have you ever had? `Compression garments` /
`Manual lymphatic drainage` / `Liposuction` / `Dietary change` /
`GLP-1 or GLP-1/GIP medication (e.g. semaglutide, tirzepatide)` /
`None` / `Other (please specify)`

## Block C — Statin use

**Q12 [single]** Have you ever taken a statin — a cholesterol-lowering medicine
such as atorvastatin (Lipitor), simvastatin (Zocor), rosuvastatin (Crestor),
pravastatin (Pravachol), lovastatin or fluvastatin?
`Yes, I take one now` → **Block D**
`Yes, but I stopped` → **Block D**
`No, never` → **Block E**
`Not sure` → **Block E**

> Brand names matter here. Many respondents know "Lipitor" and not "atorvastatin",
> and a question that only uses generic names will undercount exposure.

## Block D — Statin users (current and former)

**Q13 [single]** Which statin are you taking, or did you take most recently?
`Atorvastatin (Lipitor)` / `Simvastatin (Zocor)` / `Rosuvastatin (Crestor)` /
**`Pravastatin (Pravachol)`** / `Lovastatin (Mevacor, Altoprev)` /
`Fluvastatin (Lescol)` / `Pitavastatin (Livalo)` / `More than one over time` /
`I don't remember which`

> Pravastatin is the hypothesis. It is also one of the least prescribed, so expect
> a small cell and **do not drop it into "other"** — that would discard the only
> drug-specific signal the survey could produce.

**Q14 [single]** Daily dose, if you know it: *(free numeric + "don't know")*

**Q15 [single]** How long have you taken it, in total?
`Under 6 months` / `6–12 months` / `1–2 years` / `3–5 years` / `Over 5 years`

**Q16 [single]** Why was it prescribed? `High cholesterol` /
`Heart attack or stroke prevention` / `Diabetes` /
`Specifically for lipedema` / `Other` / `Don't know`

**Q17 (former users only) [multi]** Why did you stop? `Muscle pain or weakness` /
`Other side effects` / `It wasn't working` / `My doctor stopped it` /
`Cost or access` / `Other`

> Muscle pain is the commonest reason for statin discontinuation and overlaps with
> lipedema pain. Discontinued users are therefore **not** a clean comparison group
> — they are enriched for people in whom the drug caused pain, which biases the
> comparison against the hypothesis. Analyse them separately and say so.

## Block E — Symptoms now (everyone)

> Ask about the present, before asking anyone to recall the past. Recalled change
> is the weaker measure and putting it first contaminates the stronger one.

**Q18 [NRS 0–10]** In the past 7 days, on average:
- **a. Leg pain** — `0 = none` to `10 = worst imaginable` *(primary outcome)*
- b. Tenderness when pressed
- c. Swelling or heaviness
- d. Easy bruising
- e. How much your legs limited what you could do

**Q19 (PROMIS) [single ×10]** — PROMIS Global Health v1.2 (Global-10),
administered verbatim, scored to Global Physical Health and Global Mental Health.

## Block F — Change over time

**Q20 [single]** *(statin users)* Since starting the statin, your lipedema
symptoms overall have:
`Much worse` / `Somewhat worse` / **`No change`** / `Somewhat better` /
`Much better` / `I can't tell`

> `No change` sits in the middle and `I can't tell` is offered explicitly.
> Respondents asked whether something helped tend to say yes; the honest options
> have to be as easy to pick as the gratifying one.

**Q21 [single]** *(never-users)* Over the past 2 years your lipedema symptoms
overall have: *(same scale)*

**Q22 [single]** *(statin users)* How confident are you that any change was due to
the statin rather than something else?
`Not at all` / `A little` / `Moderately` / `Very` / `Completely`

## Block G — Negative-control exposure *(never-users of statins only)*

**Q23 [single]** Do you take any other prescribed medicine every day for a
long-term condition — for example levothyroxine, a blood pressure medicine, or a
stomach-acid medicine?
`Yes` / `No`
→ Yes forms the negative-control group. If this group reports the same
improvement as statin users, the result is about medication and medical attention
in general, not about statins.

## Block H — Concurrent treatment

**Q24 [single]** In the past 2 years, have you had liposuction for lipedema?
`Yes` / `No`

**Q25 [single]** *(if yes)* Was that before, during, or after the period you were
taking the statin? `Before` / `During` / `After` / `Not applicable`

**Q26 [multi]** In the past 12 months, have you started any of these?
`Compression` / `Lymphatic drainage` / `A new diet` /
`GLP-1 or GLP-1/GIP medication` / `Significant weight loss (10%+)` /
`None of these`

## Close

**Q27 [free text, optional]** Anything else we should know? *(300 characters,
with "please do not include your name or anything identifying")*

**Q28 [single]** May we use your anonymous answers in a published analysis?
`Yes` / `No`

---

## Analysis plan, fixed in advance

1. **Primary:** Q18a compared across current users / discontinued users /
   never-users / negative-control, adjusted for Q2, Q5, Q6, Q7, Q9, Q24–Q26.
2. **Secondary:** PROMIS Global Physical and Mental Health by the same strata.
3. **Drug-specific:** pravastatin versus all other statins on Q18a. Underpowered
   by design and reported as exploratory, with the cell size printed next to it.
4. **Recalled change:** Q20 versus Q21 versus the negative-control group's Q21.
   Reported last, because it is the weakest evidence in the study and the most
   quotable — those two facts together are how this sort of survey gets misused.
5. **Pre-register before fielding.** OSF is free. Without it, every negative
   result will be suspected of being a hidden positive and every positive result
   of being fished for.

## What gets reported even if it is dull

A null result is the useful case: **it retires pravastatin for the cost of a
questionnaire instead of $40,000**, and
[this project has already published four negative results](../../findings/control-tests-and-retractions.md).
Committing to publish the null before fielding is the thing that makes the
positive believable if it happens.
