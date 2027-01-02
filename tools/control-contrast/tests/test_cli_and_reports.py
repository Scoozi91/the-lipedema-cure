import json
import shutil

import pandas as pd
import pytest

import control_contrast as cc
from control_contrast import report
from control_contrast.cli import main


@pytest.fixture
def written(make, tmp_path):
    result = cc.run(make("MADE", case=4, control=4, effects={"CYP19A1": (1.0, 0.0)}))
    return result, report.write(result, tmp_path / "out")


def test_written_tables_carry_the_control(written):
    result, folder = written
    for name in ("contrast.csv.gz", "panel.csv"):
        columns = set(pd.read_csv(folder / name).columns)
        assert {"lipedema_log2FC", "control_log2FC", "difference_log2FC", "verdict"} <= columns
    untestable = pd.read_csv(folder / "untestable.csv")
    assert not any("log2FC" in c for c in untestable.columns)
    assert json.loads((folder / "summary.json").read_text())["verdicts"] == result.summary["verdicts"]


def test_writing_twice_gives_identical_files(written, tmp_path):
    result, folder = written
    again = report.write(result, tmp_path / "again")
    for path in folder.iterdir():
        assert path.read_bytes() == (again / path.name).read_bytes(), path.name


def test_the_comparison_of_outputs_notices_changes(written, tmp_path):
    _, folder = written
    copy = tmp_path / "copy"
    shutil.copytree(folder, copy)
    assert report.differences(folder, copy) == []
    table = pd.read_csv(copy / "panel.csv")
    table.loc[0, "control_log2FC"] += 0.01
    table.to_csv(copy / "panel.csv", index=False)
    (copy / "extra.csv").write_text("a\n1\n")
    (copy / "report.md").write_text("edited")
    found = "\n".join(report.differences(folder, copy))
    assert "panel.csv: control_log2FC differs in 1 rows" in found
    assert "extra.csv: published but not produced" in found and "report.md: text differs" in found


def test_command_line(make, tmp_path, capsys):
    path = str(make("MADE", case=4, control=4, effects={"CYP19A1": (1.0, 0.0)}))
    assert main(["run", path, "-o", str(tmp_path / "o")]) == 0
    assert "| Control arm" not in capsys.readouterr().out and (tmp_path / "o" / "MADE_v_MADE" / "report.md").exists()
    assert main(["gene", "aromatase-typo", "--case", path]) == 2
    assert main(["gene", "CYP19A1", "--case", path]) == 0
    assert "leg - abdomen, control" in capsys.readouterr().out
    assert main(["validate", path]) == 0
    assert main(["list"]) == 0
    assert "NOT USABLE" in capsys.readouterr().out


def test_command_line_refuses_with_a_message_not_a_traceback(capsys):
    assert main(["run", "GSE274137"]) == 2
    assert "Why: GSE274137 has no control women" in (text := capsys.readouterr().err)
    assert "NOT RUN (MissingControlError)" in text and "To fix it: Name a control dataset" in text


def test_windows_line_endings_are_not_a_difference(tmp_path):
    """Git on Windows checks text out with CRLF, which also changes line breaks inside quoted cells."""
    for name, newline in [("fresh", "\n"), ("published", "\r\n")]:
        (tmp_path / name).mkdir()
        (tmp_path / name / "t.csv").write_bytes(f'key,quote{newline}a,"one{newline}two"{newline}'.encode())
    assert report.differences(tmp_path / "fresh", tmp_path / "published") == []
