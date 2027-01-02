"""Errors this repository made and published, or nearly published. Each must stay impossible.

These run on the real public data. The errors are described in
findings/control-tests-and-retractions.md, findings/whole-tissue-control.md and SYNTHESIS.md section 11.
"""
import functools

import numpy as np
import pytest

import control_contrast as cc
from control_contrast import qc

pytestmark = pytest.mark.data
run = functools.lru_cache(cc.run)
CONTROLS = ("GSE306796", "PRJNA940039", "GSE143448", "GSE193812")


@pytest.mark.parametrize("symbol, direction", [("CYP19A1", 1), ("GREB1", 1), ("VEGFC", -1), ("CD163", 1)])
def test_normal_leg_fat_announced_as_lipedema(symbol, direction):
    """Aromatase "switched on in the affected depot", and others, were announced from nine women and no controls."""
    for control in CONTROLS:
        g = run("GSE274137", control).gene(symbol)
        assert np.sign(g.row["lipedema_log2FC"]) == np.sign(g.row["control_log2FC"]) == direction
        assert g.verdict in ("in_controls_too", "not_established"), str(g)
    assert run("GSE274137", "GSE306796").gene(symbol).verdict == "in_controls_too"


def test_the_control_women_reproduce_the_whole_signature():
    for control in CONTROLS:
        a = run("GSE274137", control).summary["agreement_over_lipedema_significant_genes"]
        assert a["r"] > 0.6 and a["same_direction"] > 0.75, (control, a)


@pytest.mark.parametrize("symbol", ["HS3ST2", "HPSE", "HAS2"])
def test_flat_in_controls_is_not_evidence(symbol):
    """These were called the surviving lipedema signal because p was small in lipedema and large in controls.
    That compares two p-values, not two groups. Tested directly, the groups do not differ after correction."""
    g = run("GSE274137", "GSE143448").gene(symbol)
    assert g.row["lipedema_p"] < 0.01 and g.row["control_p"] > 0.05      # the trap is still there
    assert g.verdict == "not_established"
    assert "does not establish a lipedema effect" in str(g)


def test_a_drug_target_called_selectively_raised():
    """PIK3CG was called independent support for a drug target."""
    for control in CONTROLS:
        g = run("GSE274137", control).gene("PIK3CG")
        assert g.row["control_log2FC"] > 0.1 and g.row["difference_p"] > 0.05, str(g)
        assert g.verdict != "candidate"


def test_a_gene_that_follows_the_cell_mix():
    """CD248's leg difference loses most of its support once cell content is allowed for."""
    row = run("GSE274137", "GSE306796").gene("CD248").row
    assert row["lipedema_p"] < 1e-3
    assert row["lipedema_adjusted_p"] > 100 * row["lipedema_p"]


def test_a_gene_with_no_control_value():
    """TRPV4 was discussed with no way to say what it does in control women."""
    g = run("GSE274137", "GSE143448").gene("TRPV4")
    assert g.verdict == "untestable" and "log2FC" not in " ".join(g.row)


def test_samples_labelled_leg_that_are_not_leg():
    """PRJEB94074's controls are abdomen and breast, its lipedema samples arm and thigh, all recorded as "leg"."""
    with pytest.raises(cc.UnusableDatasetError, match="abdomen and breast"):
        cc.load("PRJEB94074")


def test_women_paired_by_the_wrong_number():
    """The authors' spreadsheets for GSE143448 number six women differently. Pairing is by GEO accession."""
    sheet = cc.describe("GSE143448").samples
    numbers = sheet.index.str.removeprefix("GSM").astype(int).to_numpy().reshape(-1, 2)
    assert (numbers[:, 1] - numbers[:, 0] == 1).all()
    assert (sheet["subject"].to_numpy().reshape(-1, 2) == [[s, s] for s in sheet["subject"][::2]]).all()


def test_shallow_libraries_nobody_noticed():
    flagged = run("GSE274137", "GSE143448").libraries["warnings"]
    assert {i.split("Pre")[0] for i in flagged.index[flagged.str.contains("low depth")]} >= {"LIP-11", "LIP-12"}


def test_pairs_whose_positional_genes_disagree():
    assert qc.label_failures(cc.load("GSE143448"), "control") == ["Sub9"]
    assert qc.label_failures(cc.load("PRJNA940039"), "lipedema") == ["UA0469"]


def test_hits_that_appear_only_after_adjustment():
    """In PRJNA940039, 26 genes passed once composition was adjusted for and none passed before."""
    result = run("PRJNA940039")
    assert result.summary["genes_fdr"]["difference"] == 0
    assert result.summary["genes_fdr"]["difference_adjusted"] > 0        # the trap is still there
    assert len(result.candidates()) == 0


@pytest.mark.parametrize("exclude", [(), ("UA0469",)])
def test_mouse_liver_rna_in_human_fat(exclude):
    """Mouse RNA sits in the lipedema thigh libraries. Without UA0469 its genes nearly passed as discoveries."""
    result = run("PRJNA940039", exclude=exclude)
    for symbol in ("APOA1", "FGG", "ALDOB"):
        assert result.gene(symbol).verdict != "candidate"
    assert len(result.candidates()) == 0
    t = result.imbalance.set_index(["measure", "depot"])
    assert t.loc[("mouse_pairs_per_500k", "leg"), "log2_ratio_lipedema_to_control"] > 2
    assert t.loc[("blood (haemoglobin)", "abdomen"), "p"] < 0.05


def test_mouse_rna_is_not_forgotten_when_the_controls_come_from_elsewhere():
    """Against GSE306796, where nobody measured mouse RNA, mouse liver genes pass the test itself. They must carry the reason."""
    result = run("PRJNA940039", "GSE306796")
    g = result.gene("ALDOB")
    assert g.row["difference_fdr"] < 0.05 and g.answer == "undecided"       # the trap is still there
    assert "contaminant_unmeasured" in g.row["failed_gates"]
    assert any(c.check == "Other contaminants" and c.state == "not_checked" and "mouse" in c.why for c in result.checks)


def test_no_shipped_comparison_has_a_candidate():
    """The repository's central negative result. If this changes, the findings pages must too."""
    assert len(run("PRJNA940039").candidates()) == 0
    for control in CONTROLS:
        assert len(run("GSE274137", control).candidates()) == 0


def test_copies_of_a_gene_counted_as_separate_genes():
    """RefSeq names copies on alternate assemblies HLA-A_1, HLA-A_2 and so on. Counting by name split one gene's
    reads over several rows, and 20,027 "genes" were tested where there are 19,487."""
    result = run("PRJNA940039")
    table = result.table
    assert len(table) + len(result.untestable) == 19487
    assert table.index.is_unique and table["symbol"].is_unique
    for symbol in ("HLA-A", "HLA-DRB1", "B2M", "PRRC2A"):
        assert sum(table["symbol"].str.fullmatch(symbol + r"(_\d+)?")) == 1, symbol
