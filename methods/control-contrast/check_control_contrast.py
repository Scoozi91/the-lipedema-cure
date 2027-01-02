#!/usr/bin/env python3
"""Flag gene claims in this repository that are stated without the control result beside them.

Run from anywhere, with nothing installed:

    python3 -I methods/control-contrast/check_control_contrast.py

It sorts claims into three lists: the control result is missing, the data cannot settle the claim, and the claim
could not be checked. Each entry says why and how to fix it. Exit status is 1 if the first list is not empty.

The rules live in tools/control-contrast/src/control_contrast/prose.py, where they are tested. This script
applies them to this repository: which control results to use, which files to skip, and which mentions are not
claims. What it cannot catch is in README.md beside this file.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# The control results a claim is checked against. Each has women without lipedema, leg against abdomen.
EVIDENCE = [
    ROOT / "data-processed/depot-paired/lipedema_vs_GSE143448_control.csv",
    *sorted((ROOT / "data-processed/control-contrast").glob("*/contrast.csv.gz")),
]
# Files that list other people's papers and make no claims of our own.
SKIP = [
    "knowledge-base/bibliography.md",
    "literature/papers/README.md",
    "literature/README.md",
    "literature/supplementary/README.md",
]


def load_rules():
    """Load prose.py by path: it needs only the standard library, the rest of the package does not."""
    path = ROOT / "tools/control-contrast/src/control_contrast/prose.py"
    spec = importlib.util.spec_from_file_location("control_contrast_prose", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    prose = load_rules()
    found = prose.check_tree(
        ROOT, prose.read_evidence(EVIDENCE), prose.read_allowlist(HERE / "allowlist.tsv"), SKIP, prose.known_genes())
    print(prose.describe(found))
    print(f"Checked against {len(EVIDENCE)} control comparisons.")
    return 1 if found.missing else 0


if __name__ == "__main__":
    sys.exit(main())
