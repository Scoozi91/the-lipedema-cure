"""The numbers printed in this repository, and the published outputs."""
from pathlib import Path

import pytest

from control_contrast import published

ROOT = Path(__file__).resolve().parents[3]
in_repository = pytest.mark.skipif(not (ROOT / "SYNTHESIS.md").exists(), reason="needs the whole repository")


@in_repository
def test_each_quoted_sentence_is_still_on_the_page():
    """If someone edits a printed number, this fails until claims.toml is updated, and then the next test judges it."""
    gone = [c["key"] for c in published.claims() if c["quote"] not in (ROOT / c["file"]).read_text(encoding="utf-8")]
    assert not gone


def test_each_quote_contains_its_number():
    for c in published.claims():
        number = f"{abs(c['value']):.{c['decimals']}f}"
        assert number in c["quote"].replace(",", ""), c["key"]


@pytest.mark.data
def test_every_printed_number_comes_out_of_the_public_data():
    table = published.check()
    wrong = table[table["state"] != "ok"]
    assert wrong.empty, wrong[["key", "state", "printed", "recomputed", "why"]].to_string()
