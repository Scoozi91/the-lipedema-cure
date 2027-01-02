"""What was checked, what was found, and what could not be checked.

Every check ends in exactly one of three states, and the third is never folded into the first:

- ``ok``: checked, and fine
- ``problem``: checked, and not fine
- ``not_checked``: could not be checked

Anything but ``ok`` carries a plain-language reason and what would fix it.
"""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from . import genes, qc, stats
from .datasets import MATERIALS, Cohort

STATES = {"ok": "Checked, fine", "problem": "Checked, problem found", "not_checked": "Could not be checked"}
WORTH_FINDING = float(np.log2(1.5))
"""A comparison is called large enough if a gene-by-gene search would usually find a 1.5-fold difference."""
MATCHED = {"age": (5.0, "years"), "bmi": (3.0, "kg/m2")}
"""Arms whose means are further apart than this are called unmatched. Conventions, not laws."""


@dataclass(frozen=True)
class Check:
    """One question asked of a dataset or a comparison."""

    check: str
    state: str
    why: str
    fix: str = ""

    def __post_init__(self) -> None:
        if self.state not in STATES:
            raise ValueError(f"unknown state {self.state!r}")
        if not self.why or (self.state != "ok" and not self.fix):
            raise ValueError(f"{self.check}: a check needs a reason, and a fix unless it is ok")

    def __str__(self) -> str:
        text = f"[{STATES[self.state].upper()}] {self.check}\n    Why: {self.why}"
        return text + (f"\n    To fix it: {self.fix}" if self.fix else "")


def table(checks: list[Check]) -> pd.DataFrame:
    """Checks as a table: ``check``, ``state``, ``why``, ``fix``."""
    return pd.DataFrame([asdict(c) for c in checks], columns=["check", "state", "why", "fix"])


def count(checks: list[Check]) -> dict[str, int]:
    """How many checks ended in each state."""
    return {state: sum(c.state == state for c in checks) for state in STATES}


def headline(checks: list[Check]) -> str:
    """One line that says whether anything is missing."""
    n = count(checks)
    word = "COMPLETE" if n["ok"] == len(checks) else "INCOMPLETE"
    return f"{word}: {n['ok']} checks fine, {n['problem']} found a problem, {n['not_checked']} could not be done"


def of_arm(cohort: Cohort, arm: str) -> list[Check]:
    """The checks that need only one arm of one dataset."""
    data = cohort.dataset
    mine, where = data.samples[data.samples["arm"] == arm], f"{data.id}, {arm} women"
    out = []

    pairs = data.pairs(arm)
    alone = sorted(set(mine["subject"]) - set(pairs))
    out.append(Check(f"Both sites sampled ({where})", "problem",
                     f"{len(alone)} of {len(alone) + len(pairs)} women have only one site and are left out: {', '.join(alone)}.",
                     "Nothing can replace the missing sample. Ask the authors whether it exists.") if alone else
               Check(f"Both sites sampled ({where})", "ok", f"All {len(pairs)} women have a leg and an abdominal sample."))

    have = [n for n, g in (("HOXA5", genes.HOXA5), ("HOXC10", genes.HOXC10)) if g in cohort.counts.index]
    name = f"Leg and abdomen labels ({where})"
    ask = "Ask the authors to confirm where each sample was taken."
    if len(have) < 2:
        out.append(Check(name, "not_checked", "The count table lacks "
                         + " and ".join(sorted({"HOXA5", "HOXC10"} - set(have))) + ", the genes that mark body position.", ask))
    elif bad := qc.label_failures(cohort, arm):
        out.append(Check(name, "problem", f"Position-marking genes disagree with the labels of {', '.join(bad)}. "
                         "The samples are still used.",
                         f"Run again with --exclude {' --exclude '.join(bad)} to see whether the result depends on them. {ask}"))
    else:
        out.append(Check(name, "ok", "Position-marking genes agree with the labels of every woman."))

    libraries = qc.library_checks(cohort, arm)
    shallow = libraries.loc[libraries["warnings"].str.contains("low depth"), "subject"]
    out.append(Check(f"Sequencing depth ({where})", "problem",
                     f"{len(shallow)} libraries have under half the usual number of reads, from {', '.join(sorted(set(shallow)))}.",
                     "Run again without these women using --exclude, or ask the authors for deeper sequencing.") if len(shallow) else
               Check(f"Sequencing depth ({where})", "ok", "No library is below half its group's median."))

    name = f"Samples are from women ({where})"
    if not {genes.XIST, genes.RPS4Y1} <= set(cohort.counts.index):
        out.append(Check(name, "not_checked", "The count table lacks XIST or RPS4Y1, the genes that show sex.",
                         "Use a count table that includes every annotated gene."))
    elif len(male := libraries.loc[libraries["warnings"].str.contains("male genes"), "subject"]):
        out.append(Check(name, "problem", f"Samples from {', '.join(sorted(set(male)))} express male genes.",
                         "Ask the authors whether samples were swapped or mixed, and run again with --exclude."))
    elif len(neither := libraries.loc[~(libraries["XIST_cpm"] >= qc.XIST_PRESENT), "subject"]):
        out.append(Check(name, "not_checked", f"Samples from {', '.join(sorted(set(neither)))} show neither the female gene XIST nor "
                         "the male gene RPS4Y1.", "Ask the authors to confirm the sex of these samples, or whether the genes were removed."))
    else:
        out.append(Check(name, "ok", "Every sample expresses the female gene XIST, and none expresses male genes."))

    if arm == "control":
        name = f"Controls examined for lipedema ({data.id})"
        out.append(Check(name, "ok", "The source records them as controls in a lipedema study.")
                   if data.control_basis == "diagnosis" else
                   Check(name, "not_checked", "The public record does not say whether anyone looked. Lipedema is often undiagnosed, and "
                         "a woman who has it among the controls would hide real differences.",
                         "Ask the authors whether participants were examined. If they were, set control_basis to \"diagnosis\"."))
    return out


def of_pair(case: Cohort, control: Cohort, half_width: float, df: float, untestable: int, tested: int) -> list[Check]:
    """The checks that need both arms. ``half_width`` is the median 95% half-width of a gene's difference, on
    ``df`` degrees of freedom."""
    a, b = case.dataset, control.dataset
    same_study = a.id == b.id
    out = [Check("Control women present", "ok", f"{len(b.pairs('control'))} control women from {b.id} are compared with "
                 f"{len(a.pairs('lipedema'))} women with lipedema.")]

    def add(name: str, passed: bool, fine: str, why: str, fix: str) -> None:
        out.append(Check(name, "ok", fine) if passed else Check(name, "problem", why, fix))

    add("Both groups from one study", same_study, "They were recruited and sequenced in the same study.",
        f"Lipedema women are from {a.id} and controls from {b.id}. A difference between them could come from the laboratory, the "
        "method or the recruitment as easily as from lipedema, so no gene can be called a candidate.",
        "Use a dataset that holds both groups, or sequence control women alongside the lipedema group.")
    add("Same kind of material", a.material == b.material, f"Both are {MATERIALS[a.material]}.",
        f"Lipedema is {MATERIALS[a.material]}; the controls are {MATERIALS[b.material]}. Genes of cell types that only one of them "
        "contains will look different for that reason alone.",
        "Use controls made from the same material.")
    add("Same sampling site on the leg", a.leg_site == b.leg_site, f"Both are recorded as {a.leg_site}.",
        f"Recorded as {a.leg_site} in lipedema and {b.leg_site} in controls. Genes differ from one part of the leg to another.",
        "Use controls sampled at the same site, or ask the authors whether the two descriptions mean the same place.")
    for column, (limit, unit) in MATCHED.items():
        out.append(_matched(case, control, column, limit, unit))

    finds = stats.detectable(half_width, df)        # 80% of the time, at p < 0.0001
    n = [len(a.pairs("lipedema")), len(b.pairs("control"))]
    need = int(np.ceil(2 / ((1 / n[0] + 1 / n[1]) * (WORTH_FINDING / finds) ** 2)))
    add("Enough women", finds <= WORTH_FINDING, f"For a typical gene, a search of every gene would usually find a {2 ** finds:.1f}-fold difference.",
        f"With {n[0]} and {n[1]} women, a search of every gene would usually miss any difference smaller than about "
        f"{2 ** finds:.1f}-fold. Finding nothing does not show that nothing is there.",
        f"Roughly {need} women in each group would be needed to find a 1.5-fold difference, if they vary as much as these do.")

    out += _contamination(case, control, same_study)

    tissue = a.material == b.material == "whole_tissue"
    out.append(Check("Cell composition allowed for", "ok", "Estimated in both groups, and the comparison is repeated allowing for it. "
                     "The shares are estimates, not cell counts.") if tissue else
               Check("Cell composition allowed for", "not_checked", "It can only be estimated when both groups are whole tissue.",
                     "Use whole-tissue controls."))
    out.append(Check("Every gene has a control value", "not_checked",
                     f"{untestable:,} of {untestable + tested:,} genes cannot be measured in the controls. They are named in "
                     "untestable.csv, each with its reason, and their lipedema value is withheld.",
                     "Look these genes up against another control dataset; for some it is the material that lacks them.")
               if untestable else Check("Every gene has a control value", "ok", "No gene is missing from the controls."))
    return out


def _matched(case: Cohort, control: Cohort, column: str, limit: float, unit: str) -> Check:
    label = {"age": "age", "bmi": "BMI"}[column]
    name, means, gaps = f"Groups matched on {label}", [], []
    for cohort, arm in ((case, "lipedema"), (control, "control")):
        data = cohort.dataset
        women = data.samples[data.samples["subject"].isin(data.pairs(arm))].drop_duplicates("subject")
        values = pd.to_numeric(women[column], errors="coerce") if column in women else pd.Series(np.nan, women.index)
        if values.isna().any():
            gaps.append(f"{data.id} ({arm}): recorded for {values.notna().sum()} of {len(values)} women")
        means.append(values.mean())
    if gaps:
        return Check(name, "not_checked", f"{label[0].upper() + label[1:]} is missing. {'; '.join(gaps)}.",
                     f"Ask the authors for it and add a column named {column} to the sample sheet.")
    text = f"The means are {means[0]:.1f} {unit} in lipedema and {means[1]:.1f} in controls."
    if abs(means[0] - means[1]) <= limit:
        return Check(name, "ok", text)
    return Check(name, "problem", f"{text} That is more than {limit:g} apart, and {label} changes gene activity in fat by itself.",
                 f"Use controls of similar {label}, or leave out the most extreme women with --exclude.")


def _contamination(case: Cohort, control: Cohort, same_study: bool) -> list[Check]:
    shared = [c for c in case.dataset.covariates if c in control.dataset.covariates]
    if not same_study:
        out = [Check("Blood in the samples", "not_checked", "Blood content can be measured, but between two studies a difference "
                     "cannot be told from a difference in laboratory method.", "Use a dataset that holds both groups.")]
    else:
        out, found = [], qc.arm_imbalance(case, control)
        for measure, rows in found.groupby("measure", sort=False):
            bad = rows[rows["p"] < 0.05]
            is_blood = measure.startswith("blood")
            name = "Blood in the samples" if is_blood else f"Recorded contaminant: {measure}"
            if rows["log2_ratio_lipedema_to_control"].isna().any():
                out.append(Check(name, "not_checked", "The haemoglobin genes are missing from the count table, or have no reads in any "
                                 "sample, so blood content is unknown." if is_blood else "It is not recorded for every sample.",
                                 "Use a count table that still includes HBB, HBA1 and HBA2." if is_blood else
                                 f"Measure it in every sample and complete the {measure} column of the sample sheet."))
            elif len(bad):
                text = "; ".join(f"{2 ** abs(r.log2_ratio_lipedema_to_control):.1f} times as much in the "
                                 f"{'lipedema' if r.log2_ratio_lipedema_to_control > 0 else 'control'} {r.depot} samples "
                                 f"(p = {r.p:.2g})" for r in bad.itertuples())
                out.append(Check(name, "problem", f"The groups differ: {text}. The comparison is repeated allowing for it, which "
                                 "cannot fully undo it.", "Samples collected the same way in both groups. "
                                 "For RNA of another species, filter it from the raw reads before counting."))
            else:
                out.append(Check(name, "ok", "No clear difference between the groups."))
    if lopsided := sorted(set(case.dataset.covariates) ^ set(control.dataset.covariates)):
        holder, other = (case, control) if set(lopsided) & set(case.dataset.covariates) else (control, case)
        out.append(Check("Other contaminants", "not_checked", f"{holder.dataset.id} is known to contain {', '.join(lopsided)}, and nobody has "
                         f"measured it in {other.dataset.id}. Genes of the contaminant will look different between the groups.",
                         f"Measure it in {other.dataset.id} too, or filter it from the raw reads of both."))
    elif not shared:
        out.append(Check("Other contaminants", "not_checked", "No measurement of RNA from other species or tissues is recorded for both "
                         "groups. One public lipedema dataset turned out to contain mouse RNA.",
                         "Scan the raw reads for other species and add the amounts as a column named in covariates."))
    return out


def attempt(name: str, action: Callable[[], object]) -> tuple[object | None, Check | None]:
    """Run ``action``; turn a refusal into a ``not_checked`` entry that keeps its reason and its fix."""
    from .errors import ControlContrastError
    try:
        return action(), None
    except ControlContrastError as error:
        return None, Check(name, "not_checked", str(error), error.fix)
