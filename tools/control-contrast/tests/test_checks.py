"""Fine, wrong, and could not be checked stay three different things, each with a reason and a fix."""
import pandas as pd
import pytest

import control_contrast as cc
from control_contrast import checks, genes, published, report
from control_contrast.cli import main

FAST = cc.Settings(max_relabellings=200)


def states(result):
    return {c.check.split(" (")[0]: c.state for c in result.checks}


def edit(path, kind, change):
    file = path.with_name(f"{path.stem}.{kind}.csv")
    change(pd.read_csv(file, index_col=0 if kind == "counts" else None)).to_csv(file, index=kind == "counts")


def test_a_check_must_say_why_and_how_to_fix_it():
    for bad in (("x", "problem", "why", ""), ("x", "not_checked", "why", ""), ("x", "ok", ""), ("x", "fine", "why", "fix")):
        with pytest.raises(ValueError):
            checks.Check(*bad)


@pytest.mark.parametrize("ages, bmis, age, bmi", [
    ((40, 41), (30, 31), "ok", "ok"),
    ((40, 60), (30, 38), "problem", "problem"),
    ((40, None), (None, 30), "not_checked", "not_checked"),
])
def test_matching_on_age_and_bmi(make, ages, bmis, age, bmi):
    path = make(case=4, control=4)
    lipedema = lambda s: s["arm"] == "lipedema"  # noqa: E731
    edit(path, "samples", lambda s: s.assign(
        age=[ages[0] if x else ages[1] for x in lipedema(s)], bmi=[bmis[0] if x else bmis[1] for x in lipedema(s)]))
    found = states(cc.run(path, settings=FAST))
    assert (found["Groups matched on age"], found["Groups matched on BMI"]) == (age, bmi)


def test_missing_age_is_not_reported_as_matched(make):
    check = next(c for c in cc.run(make(case=4, control=4), settings=FAST).checks if c.check == "Groups matched on age")
    assert check.state == "not_checked" and "0 of 4 women" in check.why and "Ask the authors" in check.fix


def test_different_site_study_and_status_are_each_named(make):
    a = make("CASES", arms=("lipedema",), fields={"leg_site": "femoral"})
    b = make("CONTROLS", arms=("control",), fields={"leg_site": "calf", "control_basis": "not_recorded"})
    found = states(cc.run(a, b))
    assert found["Both groups from one study"] == found["Same sampling site on the leg"] == "problem"
    assert found["Controls examined for lipedema"] == found["Blood in the samples"] == "not_checked"


def test_too_few_women_is_a_problem_with_a_number(make):
    check = next(c for c in cc.run(make(case=3, control=3, noise=0.5)).checks if c.check == "Enough women")
    assert check.state == "problem" and "women in each group" in check.fix


def test_labels_that_cannot_be_checked_are_not_called_fine(make):
    path = make(case=4, control=4)
    edit(path, "counts", lambda c: c.drop(index=[genes.HOXA5, genes.HOXC10, genes.XIST]))
    found = states(cc.run(path, settings=FAST))
    assert found["Leg and abdomen labels"] == found["Samples are from women"] == "not_checked"


def test_women_with_one_site_are_named_not_dropped_in_silence(make):
    path = make(case=5, control=4)
    edit(path, "samples", lambda s: s[s["library"] != "W00_leg"])
    check = cc.run(path, settings=FAST).checks[0]
    assert check.state == "problem" and "1 of 5 women" in check.why and "W00" in check.why


def test_report_and_summary_keep_the_states_apart(make, tmp_path):
    result = cc.run(make(case=4, control=4), settings=FAST)
    folder = report.write(result, tmp_path / "o")
    text, table = (folder / "report.md").read_text(), pd.read_csv(folder / "checks.csv")
    assert "INCOMPLETE" in text and not result.summary["complete"]
    assert {"## Problems found", "## What could not be checked", "## Checked and fine"} <= set(text.split("\n"))
    assert table["state"].value_counts().to_dict() == {k: v for k, v in result.summary["checks"].items() if v}
    assert table.loc[table["state"] != "ok", ["why", "fix"]].notna().all(axis=None)


def test_every_gene_has_one_answer(make):
    result = cc.run(make(case=4, control=4, effects={"CYP19A1": (1.0, 0.0)}), settings=FAST)
    assert set(result.table["answer"]) <= set(cc.ANSWERS) - {"not_checked"}
    assert sum(result.summary["answers"].values()) == len(result.table) + len(result.untestable)
    assert result.gene("CYP19A1").answer == "not_supported"
    absent = result.gene("OR4F5")
    assert absent.answer == "not_checked" and absent.why and absent.fix and absent.row.get("lipedema_log2FC") is None


def test_an_error_carries_its_fix():
    for name in cc.__all__:
        if isinstance(getattr(cc, name), type) and issubclass(getattr(cc, name), cc.ControlContrastError):
            assert getattr(cc, name)("x").fix


def test_validate_says_what_is_missing(make, capsys):
    assert main(["validate", str(make("ALONE", arms=("lipedema",), case=4))]) == 0
    text = capsys.readouterr().out
    assert "[COULD NOT BE CHECKED] control group present" in text and "To fix it" in text
    assert main(["validate", str(make("SWAPPED", swap_labels=True, case=4, control=4))]) == 2
    assert "NOT USABLE as it stands" in capsys.readouterr().out


def test_numbers_that_cannot_be_recomputed_are_not_called_right_or_wrong(monkeypatch):
    def offline(*_):
        raise cc.DatasetError("could not download it", "Check the internet connection and run again.")
    for part in ("_lipedema_alone", "_whole_tissue"):
        monkeypatch.setattr(published, part, offline)
    table = published.check()
    assert set(table["state"]) == {"not_checked"}
    assert table["why"].str.contains("could not download").all() and table["fix"].str.contains("internet").all()


def test_reproduce_goes_on_past_a_comparison_that_cannot_run(monkeypatch, make, capsys):
    from control_contrast import cli
    good = str(make("GOOD", case=3, control=3))
    monkeypatch.setattr(cli, "COMPARISONS", [("GSE274137", None), (good, None)])
    monkeypatch.setattr(cli.report, "manifest", lambda used: {})
    monkeypatch.setattr(cli.published, "check", lambda: pd.DataFrame(
        columns=["key", "printed", "recomputed", "decimals", "state", "why", "fix", "file", "quote"]))
    assert main(["reproduce"]) == 1
    text = capsys.readouterr().out
    assert "1 of 2 ran, 1 could not be run" in text and "GOOD" in text and "no control women" in text
