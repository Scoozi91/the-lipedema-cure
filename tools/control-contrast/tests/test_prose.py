"""The Markdown checker, against passages this repository really published (tests/prose, verbatim from git history)."""
from pathlib import Path

import pytest

from control_contrast import prose

EVIDENCE = prose.read_evidence([Path(__file__).parent / "prose" / "evidence.csv"])


@pytest.mark.parametrize("passage, symbols", [
    ("pi3k_gamma_before", {"PIK3CG"}),          # stood uncorrected under a retraction at the top of its page
    ("collagen_bullet_before", {"COL8A1"}),     # one clause in the middle of a list
    ("vegfc_axis_before", {"VEGFC", "FLT4", "LYVE1", "PDPN"}),
])
def test_claims_this_repository_left_standing_are_found(prose_fixture, passage, symbols):
    assert {f.symbol for f in prose.check_text(prose_fixture(passage), EVIDENCE).missing} >= symbols


def test_the_corrected_passage_passes(prose_fixture):
    assert prose.check_text(prose_fixture("pi3k_gamma_after"), EVIDENCE).missing == []


def test_a_retraction_in_another_section_does_not_count(prose_fixture):
    page = "# Page\n\nRetracted: controls show the same.\n\n" + prose_fixture("pi3k_gamma_before")
    assert [f.symbol for f in prose.check_text(page, EVIDENCE).missing] == ["PIK3CG"]


def test_flat_in_controls_is_undecided_not_fine(prose_fixture):
    """The claim that outlived the first retraction: these enzymes were called lipedema-specific."""
    found = prose.check_text(prose_fixture("gag_programme_before"), EVIDENCE)
    assert {"HPSE", "HAS2", "HS3ST2"} <= {f.symbol for f in found.undecided}
    assert "CCN2" in {f.symbol for f in found.missing}
    assert all("does not show that the groups differ" in f.why for f in found.undecided)


def test_a_gene_with_no_control_value_is_reported_not_passed():
    found = prose.check_text("# X\nTRPV4 is raised.", EVIDENCE, known=prose.known_genes())
    assert [f.symbol for f in found.not_checked] == ["TRPV4"] and not found.missing
    assert "COULD NOT BE CHECKED" in prose.describe(found) and "To fix it" in prose.describe(found)
    assert prose.check_text("# X\nMRI is higher.", EVIDENCE, known=frozenset()).not_checked == []


def test_what_it_cannot_see():
    """Known blind spots, kept as tests so that the README stays true."""
    # Any mention of controls satisfies it, right or wrong.
    assert prose.check_text("# X\nCYP19A1 is raised +1.13; controls were not examined.", EVIDENCE).missing == []
    # A claim that names no gene.
    assert prose.check_text("# X\nAromatase is raised in the affected leg.", EVIDENCE).missing == []


def test_a_comment_in_a_code_block_is_not_a_heading():
    text = "# X\nCYP19A1 is raised.\n```bash\n# run\n```\nWomen without it, the controls, show the same."
    assert prose.check_text(text, EVIDENCE).missing == []


def test_allowlist_needs_a_reason(tmp_path):
    (tmp_path / "a.md").write_text("# X\nCYP19A1 is raised.\n")
    (tmp_path / "allow.tsv").write_text("a.md\tCYP19A1\tquotes another study\n")
    found = prose.check_tree(tmp_path, EVIDENCE, prose.read_allowlist(tmp_path / "allow.tsv"))
    assert not found.missing and len(found.allowed) == 1
    (tmp_path / "allow.tsv").write_text("a.md\tCYP19A1\n")
    with pytest.raises(ValueError, match="reason"):
        prose.read_allowlist(tmp_path / "allow.tsv")
