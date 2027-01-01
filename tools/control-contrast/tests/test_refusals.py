"""Everything the package must refuse to do."""
import inspect

import numpy as np
import pandas as pd
import pytest

import control_contrast as cc
from control_contrast import report


def test_no_control_arm_no_result(make):
    path = make("ALONE", arms=("lipedema",))
    with pytest.raises(cc.MissingControlError, match="normal anatomy"):
        cc.run(path)
    with pytest.raises(cc.MissingControlError):
        cc.run("GSE274137")
    with pytest.raises(cc.MissingControlError, match="has no control women"):
        cc.run("GSE274137", control=path)


def test_every_effect_column_has_its_control_column(make):
    result = cc.run(make(case=4, control=4))
    for column in [c for c in result.table if c.startswith("lipedema_")]:
        assert column.replace("lipedema_", "control_") in result.table
    shown = result.table[["lipedema_log2FC", "control_log2FC", "difference_log2FC"]]
    assert shown.notna().all(axis=None)


def test_untestable_genes_are_named_without_a_value(make):
    a, b = make("CASES", arms=("lipedema",), effects={"TRPV4": (0, 2.0)}), make("CONTROLS", arms=("control",))
    from control_contrast import genes
    gene = genes.resolve("TRPV4")
    file = b.with_name("CONTROLS.counts.csv")
    counts = pd.read_csv(file, index_col=0)
    counts.drop(index=gene).to_csv(file)
    result = cc.run(a, b)
    assert gene in result.untestable.index and gene not in result.table.index
    assert list(result.untestable.columns) == ["symbol", "answer", "reason", "fix"]
    text = str(result.gene("TRPV4"))
    assert "COULD NOT BE CHECKED" in text and "does not list this gene" in text and "log2  (95%" not in text
    assert np.isnan(report.panel(result, ["TRPV4"]).at["TRPV4", "lipedema_log2FC"])


def test_a_gene_prints_with_its_control_number(make):
    text = str(cc.run(make(case=4, control=4, effects={"CYP19A1": (1, 0)})).gene("CYP19A1"))
    shown = [text.index(x) for x in ("leg - abdomen, lipedema", "leg - abdomen, control", "difference between")]
    assert shown == sorted(shown)


def test_nothing_public_returns_one_arm():
    """The package-level API has one analysis function, and it takes a control."""
    functions = [n for n in cc.__all__ if inspect.isfunction(getattr(cc, n))]
    assert sorted(functions) == ["available", "describe", "load", "run"]


def test_swapped_depot_labels(make):
    with pytest.raises(cc.DepotLabelError, match="HOXA5"):
        cc.run(make("SWAPPED", swap_labels=True))


def test_too_few_women(make):
    with pytest.raises(cc.TooFewPairsError, match="2 women"):
        cc.run(make("TINY", case=5, control=2))


@pytest.mark.parametrize("name", ["PRJEB94074", "PRJNA946154"])
def test_known_unusable_datasets(name):
    for call in (lambda: cc.load(name), lambda: cc.run(name), lambda: cc.run("GSE274137", control=name)):
        with pytest.raises(cc.UnusableDatasetError):
            call()


def test_control_dataset_as_the_case():
    with pytest.raises(cc.ControlContrastError, match="no lipedema arm"):
        cc.run("GSE143448", control="GSE306796")


@pytest.mark.parametrize("change, message", [
    (lambda c: np.log2(c + 1), "log-transformed"),
    (lambda c: c / c.sum() * 1e6, "already normalised"),
    (lambda c: c.where(c != c.iloc[5, 0]), "missing or negative"),
    (lambda c: c - 5, "missing or negative"),
    (lambda c: c.assign(W00_leg=0), "no counts"),
    (lambda c: c.assign(W00_leg="x"), "non-numeric"),
    (lambda c: c.drop(columns="W00_leg"), "not in the counts"),
])
def test_counts_that_are_not_raw_counts(make, change, message):
    path = make("BAD", case=3, control=3)
    file = path.with_name("BAD.counts.csv")
    change(pd.read_csv(file, index_col=0)).to_csv(file)
    with pytest.raises(cc.DatasetError, match=message):
        cc.load(path)


@pytest.mark.parametrize("change, message", [
    (lambda s: s.assign(arm="case"), "arm must be"),
    (lambda s: s.assign(depot=s["depot"].replace("leg", "thigh")), "depot must be"),
    (lambda s: s.assign(subject=s["subject"].replace("W01", "W00")), "more than one library"),
    (lambda s: pd.concat([s, s.iloc[:1]]), "listed twice"),
    (lambda s: s.assign(arm=["lipedema", "control"] * (len(s) // 2)), "both arms"),
    (lambda s: s.drop(columns="depot"), "missing column"),
    (lambda s: s.assign(subject=s["subject"].where(s["subject"] != "W00")), "empty cells"),
    (lambda s: s[s["arm"] == "lipedema"], "control_basis"),
])
def test_sample_sheets_that_do_not_add_up(make, change, message):
    path = make("BAD", case=3, control=3)
    file = path.with_name("BAD.samples.csv")
    change(pd.read_csv(file)).to_csv(file, index=False)
    with pytest.raises(cc.DatasetError, match=message):
        cc.describe(path)


@pytest.mark.parametrize("fields, message", [
    ({"material": "fat"}, "material must be"),
    ({"control_basis": "assumed"}, "control_basis must be"),
    ({"leg_site": None}, "missing field"),
    ({"colour": "blue"}, "unknown field"),
])
def test_descriptions_that_do_not_add_up(make, fields, message):
    with pytest.raises(cc.DatasetError, match=message):
        cc.describe(make("BAD", case=3, control=3, fields=fields))


def test_wrong_gene_identifier_type(make):
    with pytest.raises(cc.DatasetError, match="check gene_id"):
        cc.load(make("BAD", case=3, control=3, fields={"gene_id": "ensembl"}))


def test_a_changed_input_file(make):
    path = make("BAD", case=3, control=3)
    path.write_text(path.read_text() + f'sha256 = "{"0" * 64}"\n')
    with pytest.raises(cc.ChecksumError):
        cc.load(path)


def test_a_damaged_download_is_refused(tmp_path, monkeypatch):
    from control_contrast import datasets
    monkeypatch.setenv("CONTROL_CONTRAST_CACHE", str(tmp_path))
    (tmp_path / "file.tsv.gz").write_bytes(b"not what it was")
    with pytest.raises(cc.ChecksumError, match="damaged"):
        datasets.fetch("https://example.org/file.tsv.gz", "0" * 64)


def test_a_url_needs_a_checksum(make):
    path = make("BAD", case=3, control=3)
    path.write_text(path.read_text().replace('path = "BAD.counts.csv"', 'url = "https://example.org/x.csv"'))
    with pytest.raises(cc.DatasetError, match="sha256"):
        cc.describe(path)


def test_editing_your_own_files_is_noticed(make):
    path = make("MINE", case=3, control=3)
    before = cc.load(path).counts.sum().sum()
    file = path.with_name("MINE.counts.csv")
    (pd.read_csv(file, index_col=0) * 2).to_csv(file)
    assert cc.load(path).counts.sum().sum() == 2 * before


@pytest.mark.parametrize("name", cc.available())
def test_shipped_descriptions_parse(name):
    d = cc.describe(name)
    assert d.id == name and d.citation and d.url.startswith("https://")
    assert d.unusable or all(f.sha256 for f in d.files)


def test_the_template_for_a_new_dataset_is_valid():
    from pathlib import Path
    d = cc.describe(Path(__file__).resolve().parents[1] / "docs" / "template" / "MYDATA.toml")
    assert len(d.pairs("lipedema")) == len(d.pairs("control")) == 3
