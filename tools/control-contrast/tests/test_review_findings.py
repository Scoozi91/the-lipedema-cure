"""Found by review before release: places where something missing was reported as fine, or passed over in silence."""
import numpy as np
import pandas as pd
import pytest
from scipy import stats as st

import control_contrast as cc
from control_contrast import genes, stats

FAST = cc.Settings(max_relabellings=200)
BLOOD = [genes.HBB, genes.HBA1, genes.HBA2]


def edit(path, kind, change):
    file = path.with_name(f"{path.stem}.{kind}.csv")
    change(pd.read_csv(file, index_col=0 if kind == "counts" else None)).to_csv(file, index=kind == "counts")


def check(result, name):
    return next(c for c in result.checks if c.check.startswith(name))


def planted(make, **recipe):
    return make(effects={"TRPV4": (0.0, 2.5)}, **recipe)


@pytest.mark.parametrize("left", [0, 2])
def test_lipedema_libraries_cannot_stand_in_for_a_missing_control(make, left):
    """Within one study, one filter served both groups, so lipedema samples alone could carry a gene through."""
    path, trpv4 = planted(make), genes.resolve("TRPV4")

    def wipe(counts):
        control = [c for c in counts if int(c[1:3]) >= 9]
        counts.loc[trpv4, control[left:]] = 0
        return counts
    edit(path, "counts", wipe)
    result = cc.run(path, settings=FAST)
    g = result.gene("TRPV4")
    assert (g.verdict, g.answer) == ("untestable", "not_checked")
    assert trpv4 not in result.table.index and "log2" not in str(g) and "control samples" in g.why
    assert check(result, "Every gene has a control value").state == "not_checked"


def test_a_woman_left_out_cannot_supply_the_control_reading(make):
    """A control woman with one site only is not compared, so her sample does not count."""
    path, trpv4 = planted(make, control=5), genes.resolve("TRPV4")

    def only_unpaired(counts):
        counts.loc[trpv4, [c for c in counts if int(c[1:3]) >= 9 and c not in ("W09_abdomen", "W10_abdomen", "W11_abdomen")]] = 0
        return counts
    edit(path, "counts", only_unpaired)
    edit(path, "samples", lambda s: s[~s["library"].isin(["W09_leg", "W10_leg"])])
    assert cc.run(path, settings=FAST).gene("TRPV4").verdict == "untestable"


@pytest.mark.parametrize("how", ["absent", "no reads"])
def test_blood_that_cannot_be_measured_is_not_called_fine(make, how):
    path = planted(make)

    def remove(counts):
        if how == "absent":
            return counts.drop(index=BLOOD, errors="ignore")
        counts.loc[counts.index.intersection(BLOOD)] = 0
        return counts
    assert cc.run(path, settings=FAST).gene("TRPV4").verdict == "candidate"
    edit(path, "counts", remove)
    result = cc.run(path, settings=FAST)
    found = check(result, "Blood in the samples")
    assert found.state == "not_checked" and "HBB" in found.fix
    g = result.gene("TRPV4")
    assert g.verdict == "differs_but_gated" and g.row["failed_gates"] == "contaminant_unmeasured" and g.answer == "undecided"


def test_another_contaminant_does_not_hide_missing_blood(make):
    """The gate used to pass on the recorded contaminant alone."""
    path = planted(make, fields={"covariates": ["mouse"]})
    rng = np.random.default_rng(0)
    edit(path, "samples", lambda s: s.assign(mouse=rng.integers(1, 50, len(s))))
    edit(path, "counts", lambda c: c.drop(index=BLOOD, errors="ignore"))
    result = cc.run(path, settings=FAST)
    assert "contaminant_unmeasured" in result.gene("TRPV4").row["failed_gates"]
    assert check(result, "Blood in the samples").state == "not_checked"
    assert check(result, "Recorded contaminant: mouse").state == "ok"


def test_a_sample_with_male_and_female_genes_is_a_problem(make):
    path = make(case=4, control=4)

    def mix(counts):
        row = pd.DataFrame(0, index=[genes.RPS4Y1], columns=counts.columns)
        counts = pd.concat([counts.drop(index=genes.RPS4Y1, errors="ignore"), row])
        counts.loc[genes.RPS4Y1, "W01_leg"], counts.loc[genes.XIST, "W01_leg"] = 1000, 40        # about 50 and 2 CPM
        return counts
    edit(path, "counts", mix)
    found = check(cc.run(path, settings=FAST), "Samples are from women (INVENTED, lipedema")
    assert found.state == "problem" and "W01" in found.why


def test_a_sample_with_neither_sex_gene_is_not_called_female(make):
    path = make(case=4, control=4)

    def neither(counts):
        counts.loc[genes.RPS4Y1] = 0
        counts.loc[genes.XIST, "W01_leg"] = 0
        return counts
    edit(path, "counts", neither)
    found = check(cc.run(path, settings=FAST), "Samples are from women (INVENTED, lipedema")
    assert found.state == "not_checked" and "W01" in found.why


def test_the_detectable_difference_uses_the_t_distribution():
    """Checked by simulation: a true difference of this size is found about 80% of the time."""
    df, se = 13, 1.0
    size = stats.detectable(st.t.isf(0.025, df) * se, df)
    rng = np.random.default_rng(0)
    t = (size + rng.normal(size=200_000)) / np.sqrt(rng.chisquare(df, 200_000) / df)
    assert abs((t > st.t.isf(0.5e-4, df)).mean() - 0.8) < 0.01
