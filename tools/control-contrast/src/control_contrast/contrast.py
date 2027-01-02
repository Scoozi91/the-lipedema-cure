"""The analysis: a leg-versus-abdomen difference, always beside the same difference in control women.

There is deliberately no public function that returns the lipedema arm alone.
"""
from __future__ import annotations

import os
from dataclasses import asdict, dataclass, field

import numpy as np
import pandas as pd

from . import checks, composition, genes, qc, stats
from .datasets import CONTROL_BASIS, MATERIALS, Cohort, describe, load
from .errors import ControlContrastError, MissingControlError, TooFewPairsError

VERDICTS = {
    "candidate": "The lipedema and control differences differ, and the gene passed every gate. "
                 "A lead to replicate, not a finding.",
    "differs_but_gated": "The two differences differ statistically, but at least one gate failed. See failed_gates.",
    "in_controls_too": "Women in the control arm show a leg-versus-abdomen difference in the same direction (p < 0.05).",
    "not_established": "Present in the lipedema arm and not significant in controls, but the difference between the two "
                       "does not pass correction for the number of genes tested. This does not establish a lipedema effect.",
    "no_difference_detected": "No leg-versus-abdomen difference was detected in the lipedema arm.",
}
ANSWERS = {
    "supported": "Checked, and the data support a difference between women with and without lipedema. It still needs repeating.",
    "not_supported": "Checked, and the data do not support one. Small differences are not excluded.",
    "undecided": "Checked, but these data cannot settle it.",
    "not_checked": "Could not be checked.",
}
"""Where each gene stands. The four never overlap, and "could not be checked" is never counted as "not supported"."""
_ANSWER = {"candidate": "supported", "in_controls_too": "not_supported", "no_difference_detected": "not_supported",
           "not_established": "undecided"}
_EXPLAINED = ("composition", "one_woman", "contamination")     # gates that, on failing, say what else explains a difference
_SETTLE = {
    "candidate": "Repeat it in other women, sampled and processed the same way.",
    "in_controls_too": "",
    "no_difference_detected": "More women, if a small difference would matter. The interval above shows what is not excluded.",
    "not_established": "More women in both groups, from one study.",
}
_SETTLE_GATE = {
    "same_study": "Lipedema and control women from one study.",
    "same_material": "Controls made from the same material.",
    "composition": "Single-cell data, or sorted cells, from both groups.",
    "one_woman": "More women.",
    "contaminant_unmeasured": "The same contaminant measured in both groups, or filtered out of the raw reads.",
    "contamination": "Samples collected the same way in both groups, and free of the contaminant.",
}
UNTESTABLE = "Not measurable in the control arm. The lipedema value is withheld."
GATES = {
    "same_study": "the arms come from different studies, so study and diagnosis cannot be separated",
    "same_material": "the arms are different materials, so cell content and diagnosis cannot be separated",
    "composition": "does not pass FDR after allowing for estimated cell composition, or that could not be done",
    "one_woman": "p is not below 0.05 when one particular woman is left out",
    "contamination": "does not pass FDR after allowing for blood or a recorded contaminant",
    "contaminant_unmeasured": "blood, or a contaminant known to be in one group, was not measured in both, so it could not be "
                              "allowed for",
}
_SHOWN = ("log2FC", "ci_low", "ci_high", "p", "fdr")


@dataclass(frozen=True)
class Settings:
    """Every adjustable choice. The defaults are the ones the published outputs used."""

    fdr: float = 0.05
    p: float = 0.05
    min_cpm: float = 1.0
    min_pairs: int = 3
    min_control_libraries: int = 3
    """A gene needs ``min_cpm`` in this many of the control libraries compared, or its lipedema value is withheld. It is
    lenient on purpose: a noisy control number has a wide interval, but a missing one hides the gene."""
    max_relabellings: int = 10_000
    """Every relabelling is tried when there are no more than this many; otherwise this many random ones."""


@dataclass(frozen=True)
class GeneResult:
    """One gene. Its text form always carries the control number, or says there is none."""

    symbol: str
    gene_id: int
    comparison: str
    verdict: str
    row: dict = field(repr=False)

    @property
    def answer(self) -> str:
        """One of ``ANSWERS``."""
        return self.row.get("answer", "not_checked")

    @property
    def why(self) -> str:
        """The reason for the verdict, in words."""
        if self.answer == "not_checked":
            return self.row["reason"]
        gates = [GATES[g] for g in self.row["failed_gates"].split(";") if g]
        if self.answer == "undecided" and self.verdict in ("in_controls_too", "no_difference_detected"):
            return (VERDICTS[self.verdict] + " But its size may differ between the groups: that comparison has p < 0.05 and does not pass "
                    "correction for the number of genes tested.")
        return VERDICTS[self.verdict] + "".join(f"\n    - {g}" for g in gates)

    @property
    def fix(self) -> str:
        """What would settle the question, or an empty string when it is settled."""
        if self.answer == "not_checked":
            return self.row["fix"]
        if gates := [g for g in self.row["failed_gates"].split(";") if g]:
            return " ".join(_SETTLE_GATE[g] for g in gates)
        return _SETTLE["not_established" if self.answer == "undecided" else self.verdict]

    def __str__(self) -> str:
        head = f"{self.symbol} (GeneID {self.gene_id}), {self.comparison}"
        if self.answer == "not_checked":
            return f"{head}\n  COULD NOT BE CHECKED\n  Why: {self.why}\n  To settle it: {self.fix}"
        r = self.row

        def line(label: str, key: str) -> str:
            return (f"  {label:<24}{r[key + '_log2FC']:+.2f} log2  (95% CI {r[key + '_ci_low']:+.2f} to "
                    f"{r[key + '_ci_high']:+.2f}, p = {r[key + '_p']:.2g})")
        lines = [head, line("leg - abdomen, lipedema", "lipedema"), line("leg - abdomen, control", "control"),
                 line("difference between them", "difference")]
        if not np.isnan(r["difference_adjusted_log2FC"]):
            lines.append(line("  composition-adjusted", "difference_adjusted"))
        lines += [f"  {self.answer.replace('_', ' ').upper()} ({self.verdict})", f"  Why: {self.why}"]
        if self.fix:
            lines.append(f"  To settle it: {self.fix}")
        return "\n".join(lines)


@dataclass(frozen=True)
class DepotContrast:
    """The result of :func:`run`.

    ``table`` has one row per gene measured in both arms; ``untestable`` names
    the genes measured in the lipedema arm only, without their values.
    """

    name: str
    table: pd.DataFrame = field(repr=False)
    untestable: pd.DataFrame = field(repr=False)
    libraries: pd.DataFrame = field(repr=False)
    composition: pd.DataFrame = field(repr=False)
    imbalance: pd.DataFrame = field(repr=False)
    checks: list[checks.Check] = field(repr=False)
    summary: dict = field(repr=False)
    _counted: pd.Index = field(repr=False)

    def gene(self, name: str) -> GeneResult:
        """Look one gene up by symbol, former symbol, Ensembl ID or GeneID."""
        g = genes.resolve(name)
        symbol = genes.symbols([g]).iloc[0]
        if g in self.table.index:
            row = self.table.loc[g].to_dict()
            return GeneResult(symbol, g, self.name, row["verdict"], row)
        if g in self.untestable.index:
            return GeneResult(symbol, g, self.name, "untestable", self.untestable.loc[g].to_dict())
        case = self.summary["lipedema"]["dataset"]
        if g in self._counted:
            which = "samples" if self.summary["design"] == "one study" else "lipedema samples"
            why = f"Too little of it was found in the {which} of {case} to compare (the filter is in docs/METHODS.md)."
            fix = "Deeper sequencing, or a dataset in which it is expressed. It may simply not be active in this tissue."
        else:
            why = f"The count table of {case} does not list this gene, so nothing is known about it there."
            fix = "Recount the reads with an annotation that includes it, or look in another dataset."
        return GeneResult(symbol, g, self.name, "not_measured", {"reason": why, "fix": fix})

    def candidates(self) -> pd.DataFrame:
        """Genes that passed every gate, strongest first. Usually empty."""
        return self.table[self.table["verdict"] == "candidate"].sort_values("difference_p")


def _arm(cohort: Cohort, arm: str, settings: Settings) -> tuple[list[str], list[str], list[str]]:
    pairs = cohort.dataset.pairs(arm)
    if len(pairs) < settings.min_pairs:
        raise TooFewPairsError(f"{cohort.dataset.id}, {arm} arm: {len(pairs)} women have both depots; "
                               f"at least {settings.min_pairs} are needed")
    sheet = cohort.samples[cohort.samples["arm"] == arm]
    lib = {(r.subject, r.depot): i for i, r in sheet.iterrows()}
    return pairs, [lib[s, "leg"] for s in pairs], [lib[s, "abdomen"] for s in pairs]


def require_usable(cohort: Cohort, arm: str, settings: Settings = Settings()) -> None:
    """Raise, with the reason and the fix, if this arm could not be used in :func:`run`."""
    _arm(cohort, arm, settings)
    qc.require_depot_labels(cohort, arm)


def _shift(table: pd.DataFrame, leg: list[str], abdomen: list[str]) -> np.ndarray:
    return table.loc[leg].to_numpy(dtype=float) - table.loc[abdomen].to_numpy(dtype=float)


def _put(table: pd.DataFrame, name: str, result: pd.DataFrame) -> None:
    for column in ("log2FC", "ci_low", "ci_high", "p"):
        table[f"{name}_{column}"] = result[column].to_numpy()
    table[f"{name}_fdr"] = stats.fdr(result["p"])


def _blank(table: pd.DataFrame, name: str) -> None:
    for column in _SHOWN:
        table[f"{name}_{column}"] = np.nan


def run(case: str | os.PathLike | Cohort, control: str | os.PathLike | Cohort | None = None,
        *, exclude: tuple[str, ...] = (), settings: Settings = Settings()) -> DepotContrast:
    """Compare the leg-minus-abdomen difference in lipedema with the same difference in controls.

    ``case`` and ``control`` are shipped identifiers, paths to a dataset
    description, or loaded cohorts. Leave ``control`` out to use the control arm
    of ``case`` itself, which is the strongest design. ``exclude`` drops women by
    subject identifier, for sensitivity analyses.

    Raises :class:`MissingControlError` when there is no control arm.
    """
    for given in (case, control):       # refuse on the description alone, before any download
        if given is not None and not isinstance(given, Cohort) and describe(given).unusable:
            load(given)
    case_data = case.dataset if isinstance(case, Cohort) else describe(case)
    if control is None:
        if not case_data.has("control"):
            raise MissingControlError(
                f"{case_data.id} has no control women, so a leg-versus-abdomen difference in it cannot be told "
                "from normal anatomy. Name a control dataset, for example "
                f"run({case_data.id!r}, control='PRJNA940039').")
        control = case
    if not case_data.has("lipedema"):
        raise ControlContrastError(f"{case_data.id} has no lipedema arm; pass it as control=, not as the case")
    case, control = load(case), load(control)
    if not control.dataset.has("control"):
        raise MissingControlError(f"{control.dataset.id} has no control women and cannot be used as the control arm")
    same_study = case.dataset.id == control.dataset.id
    if exclude:
        everyone = set(case.samples["subject"]) | set(control.samples["subject"])
        if unknown := set(exclude) - everyone:
            raise ControlContrastError(f"cannot exclude unknown subject(s): {', '.join(sorted(unknown))}")
        case, control = _without(case, exclude), _without(control, exclude)

    case_pairs, case_leg, case_abd = _arm(case, "lipedema", settings)
    ctrl_pairs, ctrl_leg, ctrl_abd = _arm(control, "control", settings)
    qc.require_depot_labels(case, "lipedema")
    qc.require_depot_labels(control, "control")

    # Normalise. Within one study all libraries go together; across studies each arm is on its own.
    if same_study:
        fewest = min(len(case_pairs), len(ctrl_pairs))
        level_case = level_ctrl = stats.log_cpm(case.counts, fewest, settings.min_cpm)
    else:
        level_case = stats.log_cpm(case.counts[case.samples.index[case.samples["arm"] == "lipedema"]],
                                   len(case_pairs), settings.min_cpm)
        level_ctrl = stats.log_cpm(control.counts[control.samples.index[control.samples["arm"] == "control"]],
                                   settings.min_control_libraries, settings.min_cpm)
    # A gene needs a control reading of its own. Lipedema libraries, or women left out of the comparison, cannot supply it.
    found = (level_ctrl[ctrl_leg + ctrl_abd] > np.log2(settings.min_cpm + 1)).sum(axis=1)
    level_ctrl = level_ctrl[found >= settings.min_control_libraries]
    shared = level_case.index.intersection(level_ctrl.index)
    d_case = level_case.loc[shared, case_leg].to_numpy() - level_case.loc[shared, case_abd].to_numpy()
    d_ctrl = level_ctrl.loc[shared, ctrl_leg].to_numpy() - level_ctrl.loc[shared, ctrl_abd].to_numpy()
    d = np.hstack([d_case, d_ctrl])
    is_case = np.array([True] * len(case_pairs) + [False] * len(ctrl_pairs))

    table = pd.DataFrame(index=shared)
    table["symbol"] = genes.symbols(shared)
    result_case, result_ctrl = stats.one_arm(d_case), stats.one_arm(d_ctrl)
    _put(table, "lipedema", result_case)
    _put(table, "control", result_ctrl)
    result_difference = stats.two_arms(d, is_case)
    _put(table, "difference", result_difference)

    # Composition: only tissue is a mixture, so only tissue arms can be corrected.
    tissue = [c.dataset.material == "whole_tissue" for c in (case, control)]
    cells, shifts = [], {}
    for name, cohort, arm, leg, abdomen, is_tissue, d_arm in (
            ("lipedema", case, "lipedema", case_leg, case_abd, tissue[0], d_case),
            ("control", control, "control", ctrl_leg, ctrl_abd, tissue[1], d_ctrl)):
        if not is_tissue:
            _blank(table, f"{name}_adjusted")
            continue
        estimate = composition.fractions(cohort.counts[cohort.samples.index[cohort.samples["arm"] == arm]])
        cells.append(cohort.samples[["subject", "arm", "depot"]].join(estimate, how="inner")
                     .assign(dataset=cohort.dataset.id))
        shifts[name] = _shift(estimate[composition.COVARIATES], leg, abdomen)
        if len(leg) - 1 - len(composition.COVARIATES) >= 1:
            _put(table, f"{name}_adjusted", stats.one_arm(d_arm, shifts[name]))
        else:
            _blank(table, f"{name}_adjusted")
    if all(tissue) and len(is_case) - 2 - len(composition.COVARIATES) >= 1:
        _put(table, "difference_adjusted",
             stats.two_arms(d, is_case, np.vstack([shifts["lipedema"], shifts["control"]])))
    else:
        _blank(table, "difference_adjusted")
    table["worst_leave_one_out_p"] = (stats.worst_leave_one_out_p(d, is_case)
                                      if min(len(case_pairs), len(ctrl_pairs)) > 2 else np.nan)

    nuisance, unmeasured = _nuisance_shifts(case, control, (case_leg, case_abd), (ctrl_leg, ctrl_abd))
    worst = np.zeros(len(table))
    for values in nuisance.values():
        worst = np.maximum(worst, stats.fdr(stats.two_arms(d, is_case, values[:, None])["p"]))
    table["worst_contaminant_adjusted_fdr"] = worst if nuisance else np.nan

    unmeasured |= set(case.dataset.covariates) ^ set(control.dataset.covariates)
    _judge(table, same_study, case.dataset.material == control.dataset.material, settings, bool(unmeasured))

    only_case = level_case.index.difference(level_ctrl.index)
    untestable = pd.DataFrame({
        "symbol": genes.symbols(only_case),
        "answer": "not_checked",
        "reason": ["Too little of it was found in the control samples to compare. The lipedema value is withheld."
                   if g in control.counts.index else
                   "The control count table does not list this gene. The lipedema value is withheld." for g in only_case],
        "fix": ["Look it up against another control dataset, or sequence controls more deeply."
                if g in control.counts.index else
                "Look it up against another control dataset, or recount the control reads with a fuller annotation."
                for g in only_case]}, index=only_case)

    libraries = pd.concat([qc.library_checks(case, "lipedema"), qc.library_checks(control, "control")])
    half_width = float((table["difference_ci_high"] - table["difference_ci_low"]).median() / 2)
    done = [*checks.of_arm(case, "lipedema"), *checks.of_arm(control, "control"),
            *checks.of_pair(case, control, half_width, float(result_difference["df"].iloc[0]),
                             len(untestable), len(table))]
    name = (f"{case.dataset.id} lipedema v control" if same_study
            else f"{case.dataset.id} lipedema v {control.dataset.id} control")
    if exclude:
        name += f", without {' '.join(exclude)}"
    return DepotContrast(
        name=name, table=table, untestable=untestable, libraries=libraries,
        composition=pd.concat(cells) if cells else pd.DataFrame(),
        imbalance=qc.arm_imbalance(case, control) if same_study else pd.DataFrame(), checks=done,
        _counted=case.counts.index,
        summary=_summarise(name, case, control, same_study, table, untestable, libraries, d, is_case,
                           exclude, settings) | {"checks": checks.count(done), "complete": checks.count(done)["ok"] == len(done)})


def _without(cohort: Cohort, subjects: tuple[str, ...]) -> Cohort:
    from dataclasses import replace
    keep = cohort.samples[~cohort.samples["subject"].isin(subjects)]
    return Cohort(replace(cohort.dataset, samples=keep), cohort.counts[keep.index])


def _nuisance_shifts(case: Cohort, control: Cohort, case_libs, ctrl_libs) -> tuple[dict[str, np.ndarray], set[str]]:
    """Leg-minus-abdomen shift in blood and in each contaminant both sample sheets record, and the names of any that
    could not be measured in every library compared."""
    def shift(a: pd.Series, b: pd.Series) -> np.ndarray:
        return np.concatenate([a[case_libs[0]].to_numpy() - a[case_libs[1]].to_numpy(),
                               b[ctrl_libs[0]].to_numpy() - b[ctrl_libs[1]].to_numpy()])
    out = {"blood": shift(qc.blood(case.counts), qc.blood(control.counts))}
    for name in case.dataset.covariates:
        if name in control.dataset.covariates:
            out[name] = shift(*(np.log2(c.samples[name].astype(float) + 1) for c in (case, control)))
    missing = {k for k, v in out.items() if np.isnan(v).any()}
    return {k: v for k, v in out.items() if k not in missing and np.ptp(v) > 0}, missing


def _judge(table: pd.DataFrame, same_study: bool, same_material: bool, settings: Settings,
           contaminant_unmeasured: bool = False) -> None:
    """Assign a verdict and the gates that failed. The order of the rules is the definition."""
    differs = table["difference_fdr"] < settings.fdr
    failed = pd.DataFrame({
        "same_study": not same_study,
        "same_material": not same_material,
        "composition": ~(table["difference_adjusted_fdr"] < settings.fdr),   # NaN counts as failed
        "one_woman": ~(table["worst_leave_one_out_p"] < settings.p),
        # NaN means nothing was there to allow for, or nothing was measured; the next gate tells those apart.
        "contamination": table["worst_contaminant_adjusted_fdr"] >= settings.fdr,
        "contaminant_unmeasured": contaminant_unmeasured,
    }, index=table.index)[list(GATES)]
    present = table["lipedema_p"] < settings.p
    same_way = (table["lipedema_log2FC"] * table["control_log2FC"] > 0) & (table["control_p"] < settings.p)
    table["verdict"] = np.select(
        [differs & ~failed.any(axis=1), differs, present & same_way, present],
        ["candidate", "differs_but_gated", "in_controls_too", "not_established"], "no_difference_detected")
    names = np.array(list(GATES))
    table["failed_gates"] = [";".join(names[row]) if hit else ""
                             for row, hit in zip(failed.to_numpy(), differs & failed.any(axis=1), strict=True)]
    reasons = failed[list(_EXPLAINED)].copy()
    reasons["composition"] &= table["difference_adjusted_fdr"].notna()      # "could not be done" explains nothing
    explained = (table["verdict"] == "differs_but_gated") & reasons.any(axis=1) & same_material
    table["answer"] = table["verdict"].map(_ANSWER).fillna("undecided").mask(explained, "not_supported")
    hint = (table["answer"] == "not_supported") & ~differs & (table["difference_p"] < settings.p)
    table["answer"] = table["answer"].mask(hint, "undecided")       # not significant after correction is not the same as equal


def _summarise(name, case, control, same_study, table, untestable, libraries, d, is_case, exclude, settings) -> dict:
    sig = table[table["lipedema_fdr"] < settings.fdr]
    agree = {}
    if len(sig) >= 10:
        agree = {"genes": len(sig),
                 "r": float(np.corrcoef(sig["lipedema_log2FC"], sig["control_log2FC"])[0, 1]),
                 "same_direction": float((np.sign(sig["lipedema_log2FC"]) == np.sign(sig["control_log2FC"])).mean())}
    half_width = (table["difference_ci_high"] - table["difference_ci_low"]) / 2
    out = {
        "comparison": name,
        "design": "one study" if same_study else "two studies",
        "lipedema": _side(case, "lipedema"),
        "control": _side(control, "control") | {
            "basis": control.dataset.control_basis, "basis_text": CONTROL_BASIS[control.dataset.control_basis]},
        "excluded": list(exclude),
        "settings": asdict(settings),
        "genes_tested": len(table),
        "genes_untestable": len(untestable),
        "genes_fdr": {k: int((table[f"{k}_fdr"] < settings.fdr).sum())
                      for k in ("lipedema", "control", "difference", "difference_adjusted")},
        "answers": {a: int((table["answer"] == a).sum()) for a in list(ANSWERS)[:3]} | {"not_checked": len(untestable)},
        "verdicts": {v: int((table["verdict"] == v).sum()) for v in VERDICTS},
        "agreement_over_lipedema_significant_genes": agree,
        "median_half_width_of_difference_ci": float(half_width.median()),
        "label_failures": sorted(set(libraries.loc[libraries["warnings"].str.contains("positional"), "subject"])),
    }
    if same_study:
        out["whole_transcriptome_test"] = stats.relabelling_test(d, is_case, max_permutations=settings.max_relabellings)
    return out


def _side(cohort: Cohort, arm: str) -> dict:
    data = cohort.dataset
    return {"dataset": data.id, "women": len(data.pairs(arm)), "material": MATERIALS[data.material],
            "leg_site": data.leg_site, "caveats": list(data.caveats)}
