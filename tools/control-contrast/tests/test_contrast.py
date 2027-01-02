"""The analysis on invented cohorts whose answer is known."""
import numpy as np
import pytest

import control_contrast as cc

FAST = cc.Settings(max_relabellings=200)      # the relabelling test is the slow part, and has tests of its own
TRUE = {"PRG4": (0.0, 2.0), "CYP19A1": (1.0, 0.0), "GREB1": (0.0, 1.5)}


@pytest.fixture(scope="module")
def planted(tmp_path_factory):
    from conftest import Recipe, build, write_dataset
    return cc.run(write_dataset(tmp_path_factory.mktemp("p"), "PLANTED", *build(Recipe(effects=TRUE))), settings=FAST)


def test_a_real_difference_is_found(planted):
    """Without this, a package that always says no would pass every other test."""
    for symbol in ("PRG4", "GREB1"):
        g = planted.gene(symbol)
        assert g.verdict == "candidate", str(g)
        assert g.row["difference_ci_low"] < TRUE[symbol][1] < g.row["difference_ci_high"]


def test_normal_leg_biology_is_not_a_candidate(planted):
    assert planted.gene("CYP19A1").verdict == "in_controls_too"


def test_intervals_cover_the_truth_at_their_stated_rate(planted):
    """Every unplanted gene has a true difference of zero, so 95% of intervals should contain it."""
    t = planted.table[~planted.table["symbol"].isin(TRUE)]
    covered = ((t["difference_ci_low"] < 0) & (t["difference_ci_high"] > 0)).mean()
    assert 0.93 < covered < 0.97


def test_no_difference_gives_no_candidates(make):
    """Six null cohorts: at a 5% false discovery rate, most should report nothing at all."""
    found = [len(cc.run(make(f"NULL{seed}", seed=seed, case=8, control=6), settings=FAST).candidates())
             for seed in range(10, 16)]
    assert sum(n > 0 for n in found) <= 2, found
    assert max(found) <= 3, found


def test_whole_transcriptome_test_sees_a_broad_difference_and_not_an_absent_one(make):
    null = cc.run(make("NULL", seed=3, case=8, control=6)).summary["whole_transcriptome_test"]
    assert null["p"] > 0.05 and null["exhaustive"] and null["relabellings"] == 3003
    shifted = cc.run(make("MYELOID", seed=3, case=8, control=6, myeloid_extra=0.3)).summary["whole_transcriptome_test"]
    assert shifted["p"] < 0.01


def test_a_cell_mix_shift_is_not_reported_as_gene_regulation(make):
    """More myeloid cells in the lipedema leg raises CD163. The unadjusted test fires; the gate must stop it."""
    result = cc.run(make("MIX", myeloid_extra=0.3), settings=FAST)
    raised = result.table[(result.table["difference_fdr"] < 0.05)]
    assert len(raised) > 100
    for symbol in ("CD163", "MRC1", "CSF1R", "TYROBP"):
        g = result.gene(symbol)
        assert g.row["difference_fdr"] < 0.05 and g.verdict == "differs_but_gated", str(g)
        assert "composition" in g.row["failed_gates"]
    assert len(result.candidates()) <= 0.001 * len(raised)


def test_across_studies_nothing_can_be_a_candidate(make):
    """The same planted effect, but the arms are in two datasets: study and disease are the same variable."""
    a = make("CASES", arms=("lipedema",), effects=TRUE)
    b = make("CONTROLS", arms=("control",), effects=TRUE)
    result = cc.run(a, b)
    assert result.summary["design"] == "two studies"
    assert result.summary["verdicts"]["candidate"] == 0
    assert result.gene("PRG4").verdict == "differs_but_gated"
    assert "same_study" in result.gene("PRG4").row["failed_gates"]


def test_one_woman_cannot_make_a_candidate(make, tmp_path):
    import pandas as pd
    path = make("ONE", effects={"PRG4": (0.0, 0.0)}, case=9, control=9, noise=0.05)
    counts = pd.read_csv(tmp_path / "ONE.counts.csv", index_col=0)
    from control_contrast import genes
    gene = genes.resolve("PRG4")
    counts.loc[gene, "W00_leg"] *= 400
    counts.to_csv(tmp_path / "ONE.counts.csv")
    assert cc.run(path, settings=FAST).gene("PRG4").verdict != "candidate"


def test_a_recorded_contaminant_is_allowed_for(make, tmp_path):
    """A liver gene that rises only with recorded mouse reads must not pass."""
    import pandas as pd

    from control_contrast import genes
    path = make("MOUSE", effects={"PRG4": (0.0, 0.0), "APOA1": (0.0, 0.0)}, fields={"covariates": ["mouse"]})
    counts = pd.read_csv(tmp_path / "MOUSE.counts.csv", index_col=0)
    sheet = pd.read_csv(tmp_path / "MOUSE.samples.csv")
    rng = np.random.default_rng(0)
    hit = (sheet["arm"] == "lipedema") & (sheet["depot"] == "leg")
    sheet["mouse"] = np.where(hit, rng.integers(200, 9000, len(sheet)), rng.integers(0, 4, len(sheet)))
    gene = genes.resolve("APOA1")
    counts.loc[gene] = (counts.loc[gene].to_numpy() * (sheet["mouse"].to_numpy() + 1) ** 0.5).astype(int)
    counts.to_csv(tmp_path / "MOUSE.counts.csv")
    sheet.to_csv(tmp_path / "MOUSE.samples.csv", index=False)
    g = cc.run(path, settings=FAST).gene("APOA1")
    assert g.row["difference_fdr"] < 0.05
    assert g.verdict == "differs_but_gated" and "contamination" in g.row["failed_gates"]


def test_direction_is_leg_minus_abdomen_and_lipedema_minus_control(planted):
    r = planted.gene("PRG4").row
    assert r["lipedema_log2FC"] > 1.5 and abs(r["control_log2FC"]) < 0.3
    assert r["difference_log2FC"] == pytest.approx(r["lipedema_log2FC"] - r["control_log2FC"])


def test_result_does_not_depend_on_file_order(make, tmp_path):
    import pandas as pd
    path = make("ORDER", effects=TRUE, case=5, control=5)
    first = cc.run(path).table
    counts = pd.read_csv(tmp_path / "ORDER.counts.csv", index_col=0)
    sheet = pd.read_csv(tmp_path / "ORDER.samples.csv")
    counts.sample(frac=1, random_state=1).sample(frac=1, axis=1, random_state=2).to_csv(tmp_path / "ORDER.counts.csv")
    sheet.sample(frac=1, random_state=3).to_csv(tmp_path / "ORDER.samples.csv", index=False)
    again = cc.run(path).table
    pd.testing.assert_frame_equal(first, again.loc[first.index], rtol=1e-9)


def test_leaving_a_woman_out(make):
    path = make("DROP", case=5, control=5)
    result = cc.run(path, exclude=("W00",))
    assert result.summary["lipedema"]["women"] == 4 and "without W00" in result.name
    with pytest.raises(cc.ControlContrastError, match="unknown subject"):
        cc.run(path, exclude=("nobody",))


def test_verdicts_and_gates_partition_the_genes(planted):
    t = planted.table
    assert set(t["verdict"]) <= set(cc.VERDICTS)
    assert (t.loc[t["verdict"] == "differs_but_gated", "failed_gates"] != "").all()
    assert (t.loc[t["verdict"] != "differs_but_gated", "failed_gates"] == "").all()
    assert sum(planted.summary["verdicts"].values()) == len(t)


PASSES = {"lipedema_log2FC": 1.0, "lipedema_p": 1e-6, "control_log2FC": 0.0, "control_p": 0.9, "difference_fdr": 0.001, "difference_p": 1e-6,
          "difference_adjusted_fdr": 0.001, "worst_leave_one_out_p": 0.001, "worst_contaminant_adjusted_fdr": 0.001}


@pytest.mark.parametrize("change, same_study, same_material, verdict, gates", [
    ({}, True, True, "candidate", ""),
    ({}, False, True, "differs_but_gated", "same_study"),
    ({}, True, False, "differs_but_gated", "same_material"),
    ({"difference_adjusted_fdr": 0.06}, True, True, "differs_but_gated", "composition"),
    ({"difference_adjusted_fdr": np.nan}, True, True, "differs_but_gated", "composition"),
    ({"worst_leave_one_out_p": 0.06}, True, True, "differs_but_gated", "one_woman"),
    ({"worst_contaminant_adjusted_fdr": 0.06}, True, True, "differs_but_gated", "contamination"),
    ({"difference_fdr": 0.06}, True, True, "not_established", ""),
    ({"difference_fdr": 0.06, "control_p": 0.01, "control_log2FC": 0.5}, True, True, "in_controls_too", ""),
    ({"difference_fdr": 0.06, "control_p": 0.01, "control_log2FC": -0.5}, True, True, "not_established", ""),
    ({"difference_fdr": 0.06, "lipedema_p": 0.06}, True, True, "no_difference_detected", ""),
])
def test_every_rule_decides_on_its_own(change, same_study, same_material, verdict, gates):
    import pandas as pd

    from control_contrast.contrast import _judge
    table = pd.DataFrame([PASSES | change])
    _judge(table, same_study, same_material, cc.Settings())
    assert (table.at[0, "verdict"], table.at[0, "failed_gates"]) == (verdict, gates)


@pytest.mark.parametrize("change, same_material, unmeasured, answer", [
    ({}, True, False, "supported"),
    ({}, True, True, "undecided"),                                          # a contaminant could not be allowed for
    ({}, False, False, "undecided"),
    ({"difference_adjusted_fdr": 0.5}, True, False, "not_supported"),       # explained by cell mix
    ({"difference_adjusted_fdr": np.nan}, False, False, "undecided"),       # cell mix could not be estimated
    ({"difference_fdr": 0.5, "difference_p": 0.5}, True, False, "undecided"),
    ({"difference_fdr": 0.5, "difference_p": 0.5, "control_p": 0.001, "control_log2FC": 0.9}, True, False, "not_supported"),
    ({"difference_fdr": 0.5, "difference_p": 0.01, "control_p": 0.001, "control_log2FC": 0.3}, True, False, "undecided"),
    ({"difference_fdr": 0.5, "difference_p": 0.5, "lipedema_p": 0.5}, True, False, "not_supported"),
])
def test_an_answer_says_no_only_when_the_data_do(change, same_material, unmeasured, answer):
    import pandas as pd

    from control_contrast.contrast import _judge
    table = pd.DataFrame([PASSES | change])
    _judge(table, True, same_material, cc.Settings(), unmeasured)
    assert table.at[0, "answer"] == answer


@pytest.mark.parametrize("gene", ["HOXA5", "HOXC10"])
def test_one_wrong_positional_gene_is_enough_for_a_warning(make, gene):
    import pandas as pd

    from control_contrast import genes, qc
    path = make("LABEL", case=4, control=4)
    file = path.with_name("LABEL.counts.csv")
    counts = pd.read_csv(file, index_col=0)
    pair = ["W01_abdomen", "W01_leg"]
    counts.loc[genes.resolve(gene), pair] = counts.loc[genes.resolve(gene), pair[::-1]].to_numpy()
    counts.to_csv(file)
    assert qc.label_failures(cc.load(path), "lipedema") == ["W01"]
    assert "positional" in cc.run(path).libraries.at["W01_leg", "warnings"]
