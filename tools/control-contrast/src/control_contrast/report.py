"""Write results to disk, and compare a fresh run with published outputs."""
from __future__ import annotations

import gzip
import json
import platform
from importlib import metadata
from pathlib import Path

import numpy as np
import pandas as pd

from . import checks
from .contrast import ANSWERS, GATES, UNTESTABLE, VERDICTS, DepotContrast
from .datasets import describe

# Genes this repository has argued about, kept in one readable table.
PANEL = ["CYP19A1", "GREB1", "ESR1", "AKR1C1", "AKR1C2", "PIK3CG", "VEGFC", "FLT4", "CD163", "MRC1", "TREM2",
         "SCN7A", "HPSE", "HAS2", "HS3ST2", "PRG4", "COL4A4", "COL8A1", "CCN2", "CD248", "CACNA2D1", "ANGPTL8", "TRPV4"]


def _round(table: pd.DataFrame, digits: int = 5) -> pd.DataFrame:
    out = table.copy()
    for column in out.select_dtypes("float"):
        out[column] = [float(f"{x:.{digits}g}") if np.isfinite(x) else x for x in out[column]]
    return out


def _csv(table: pd.DataFrame, path: Path) -> None:
    data = _round(table).to_csv(lineterminator="\n").encode()
    if path.suffix == ".gz":
        with open(path, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            gz.write(data)
    else:
        path.write_bytes(data)


def slug(result: DepotContrast) -> str:
    """Folder name for a comparison, e.g. ``GSE274137_v_GSE306796``."""
    s = result.summary
    name = f"{s['lipedema']['dataset']}_v_{s['control']['dataset']}"
    return name + ("_without_" + "_".join(s["excluded"]) if s["excluded"] else "")


def panel(result: DepotContrast, names: list[str] = PANEL) -> pd.DataFrame:
    """The genes this repository has argued about. Untestable genes keep their row and lose their numbers."""
    rows = {}
    for name in names:
        g = result.gene(name)
        keep = ["lipedema_log2FC", "lipedema_p", "control_log2FC", "control_p", "difference_log2FC",
                "difference_ci_low", "difference_ci_high", "difference_p", "difference_fdr",
                "difference_adjusted_log2FC", "difference_adjusted_p"]
        rows[name] = {k: g.row.get(k, np.nan) for k in keep} | {
            "verdict": g.verdict, "answer": g.answer, "why": g.why.replace("\n    - ", " Also: "), "to_settle_it": g.fix}
    table = pd.DataFrame(rows).T.infer_objects()
    table.index.name = "symbol"
    for column in table.columns[:-4]:
        table[column] = pd.to_numeric(table[column])
    return table


def markdown(result: DepotContrast) -> str:
    """A one-page account of one comparison."""
    s, lines = result.summary, [f"# {result.name}", ""]
    for label, side in (("Lipedema arm", s["lipedema"]), ("Control arm", s["control"])):
        basis = f"; {side['basis_text']}" if "basis_text" in side else ""
        lines.append(f"- **{label}:** {side['dataset']}, {side['women']} women, {side['material']}, "
                     f"{side['leg_site']} v abdomen{basis}")
    lines += [f"- **Design:** {s['design']}", f"- **Genes:** {s['genes_tested']:,} tested in both arms, "
              f"{s['genes_untestable']:,} that could not be checked, named with no value given",
              f"- **Checks:** {checks.headline(result.checks)}", ""]
    lines += ["## Is the question answered?", "", "| Answer | Genes | Meaning |", "|---|---|---|"]
    lines += [f"| **{a.replace('_', ' ')}** | {n:,} | {ANSWERS[a]} |" for a, n in s["answers"].items()]
    lines += [""]
    for state, title in (("problem", "Problems found"), ("not_checked", "What could not be checked"), ("ok", "Checked and fine")):
        mine = [c for c in result.checks if c.state == state]
        if mine and state != "ok":
            lines += [f"## {title}", "", "| What | Why | To fix it |", "|---|---|---|"]
            lines += [f"| {c.check} | {c.why} | {c.fix} |" for c in mine] + [""]
        elif mine:
            lines += [f"## {title}", "", *[f"- {c.check}: {c.why}" for c in mine], ""]
    lines += ["## Results", ""]
    lines += ["| Genes at FDR < 0.05 | Count |", "|---|---|"]
    for key, label in (("lipedema", "Leg-abdomen difference, lipedema"), ("control", "Leg-abdomen difference, control"),
                       ("difference", "Difference between the two"),
                       ("difference_adjusted", "The same, composition-adjusted")):
        value = s["genes_fdr"][key]
        if key == "difference_adjusted" and result.table["difference_adjusted_p"].isna().all():
            value = "not possible: it needs whole tissue in both groups"
        lines.append(f"| {label} | {value} |")
    lines += ["", "| Verdict | Genes | Meaning |", "|---|---|---|"]
    lines += [f"| `{v}` | {n:,} | {VERDICTS[v]} |" for v, n in s["verdicts"].items()]
    lines += [f"| `untestable` | {s['genes_untestable']:,} | {UNTESTABLE} |"]
    if a := s["agreement_over_lipedema_significant_genes"]:
        lines += ["", f"Over the {a['genes']:,} genes that differ between leg and abdomen in lipedema, the control arm "
                  f"gives r = {a['r']:.3f}, and {a['same_direction']:.1%} point the same way."]
    if t := s.get("whole_transcriptome_test"):
        how = "every possible" if t["exhaustive"] else "a random"
        lines += ["", f"Whole-transcriptome test: {t['genes_p01']} genes have p < 0.01 for the real labels, against a "
                  f"median of {t['null_median']:g} over {how} relabelling ({t['relabellings']:,}); p = {t['p']:.3g}."]
    lines += ["", f"The 95% interval around a gene's difference has a median half-width of "
              f"{s['median_half_width_of_difference_ci']:.2f} log2. Effects smaller than that are not excluded.", ""]
    flagged = result.libraries[result.libraries["warnings"] != ""]
    if len(flagged):
        lines += ["## Sample warnings", "", "| Library | Warning |", "|---|---|"]
        lines += [f"| {i} ({r['subject']}) | {r['warnings']} |" for i, r in flagged.iterrows()] + [""]
    if len(result.imbalance):
        lines += ["## Contamination, lipedema against control", "", "| Measure | Depot | log2 ratio | p |", "|---|---|---|---|"]
        lines += [f"| {r.measure} | {r.depot} | {r.log2_ratio_lipedema_to_control:+.2f} | {r.p:.2g} |"
                  for r in result.imbalance.itertuples()] + [""]
    gated = result.table[result.table["verdict"].isin(["candidate", "differs_but_gated"])].sort_values("difference_p")
    if len(gated):
        lines += ["## Genes whose difference passes FDR < 0.05", "",
                  "| Gene | Lipedema | Control | Difference | Verdict | Failed gates |", "|---|---|---|---|---|---|"]
        lines += [f"| {r.symbol} | {r.lipedema_log2FC:+.2f} | {r.control_log2FC:+.2f} | {r.difference_log2FC:+.2f} "
                  f"| `{r.verdict}` | {r.failed_gates.replace(';', ', ') or 'none'} |" for r in gated.head(50).itertuples()]
        if len(gated) > 50:
            lines += ["", f"The first 50 of {len(gated)}; all are in `contrast.csv.gz`."]
        lines += ["", *[f"- `{k}`: {v}" for k, v in GATES.items()], ""]
    lines += ["## What to know about these data", ""]
    lines += [f"- {side['dataset']}: {c}" for side in ({x["dataset"]: x for x in (s["lipedema"], s["control"])}).values()
              for c in side["caveats"]]
    return "\n".join(lines) + "\n"


def write(result: DepotContrast, folder: Path) -> Path:
    """Write one comparison to ``folder/<case>_v_<control>/`` and return that path."""
    target = Path(folder) / slug(result)
    target.mkdir(parents=True, exist_ok=True)
    _csv(result.table, target / "contrast.csv.gz")
    _csv(result.untestable, target / "untestable.csv")
    _csv(result.libraries, target / "libraries.csv")
    if len(result.composition):
        _csv(result.composition, target / "composition.csv")
    _csv(panel(result), target / "panel.csv")
    _csv(checks.table(result.checks).set_index("check"), target / "checks.csv")
    (target / "summary.json").write_text(json.dumps(result.summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    (target / "report.md").write_text(markdown(result), encoding="utf-8", newline="\n")
    return target


def manifest(datasets: list[str]) -> dict:
    """What a run used: package versions, and the checksum of every input file."""
    inputs = {}
    for name in datasets:
        data = describe(name)
        for f in data.files:
            inputs[f.url or f.path] = f.sha256
    return {"control_contrast": metadata.version("control-contrast"), "python": platform.python_version(),
            **{p: metadata.version(p) for p in ("numpy", "pandas", "scipy")}, "inputs_sha256": inputs}


def overview(results: list[DepotContrast]) -> str:
    """All comparisons side by side."""
    lines = ["| Lipedema arm | Control arm | Women | Genes tested | Agreement with controls, r | Same direction "
             "| Genes whose difference passes FDR | Candidates | Checks: fine / problem / could not be done |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        s, a = r.summary, r.summary["agreement_over_lipedema_significant_genes"]
        lines.append(f"| {s['lipedema']['dataset']} | {s['control']['dataset']} ({s['control']['material']}) "
                     f"| {s['lipedema']['women']} v {s['control']['women']} | {s['genes_tested']:,} "
                     f"| {a['r']:.2f} | {a['same_direction']:.0%} | {s['genes_fdr']['difference']} "
                     f"| {s['verdicts']['candidate']} | {' / '.join(str(n) for n in s['checks'].values())} |")
    return "\n".join(lines)


def differences(fresh: Path, published: Path, rel: float = 1e-3, absolute: float = 1e-6) -> list[str]:
    """Every way a fresh run departs from published outputs. Empty means it reproduces them."""
    fresh, published, out = Path(fresh), Path(published), []
    names = {p.relative_to(published) for p in published.rglob("*") if p.is_file()} - {Path("README.md"), Path("manifest.json")}
    made = {p.relative_to(fresh) for p in fresh.rglob("*") if p.is_file()} - {Path("README.md"), Path("manifest.json")}
    out += [f"{n}: published but not produced" for n in sorted(names - made)]
    out += [f"{n}: produced but not published" for n in sorted(made - names)]
    for name in sorted(names & made):
        a, b = fresh / name, published / name
        if name.name.endswith((".csv", ".csv.gz")):
            out += _table_differences(str(name), pd.read_csv(a), pd.read_csv(b), rel, absolute)
        elif name.suffix == ".json":
            out += _value_differences(str(name), json.loads(a.read_text(encoding="utf-8")), json.loads(b.read_text(encoding="utf-8")), rel, absolute)
        elif a.read_text(encoding="utf-8") != b.read_text(encoding="utf-8"):
            out.append(f"{name}: text differs")
    return out


def _text(column: pd.Series) -> pd.Series:
    """Cells as text. Git on Windows may turn the line breaks inside a quoted cell into CRLF."""
    return column.fillna("").astype(str).str.replace("\r\n", "\n", regex=False)


def _table_differences(name, a, b, rel, absolute) -> list[str]:
    if list(a.columns) != list(b.columns) or len(a) != len(b):
        return [f"{name}: shape or columns differ ({a.shape} against {b.shape})"]
    out = []
    for column in a:
        if pd.api.types.is_numeric_dtype(a[column]) and pd.api.types.is_numeric_dtype(b[column]):
            bad = ~np.isclose(a[column].astype(float), b[column].astype(float), rtol=rel, atol=absolute, equal_nan=True)
        else:
            bad = (_text(a[column]) != _text(b[column])).to_numpy()
        if bad.any():
            i = int(np.argmax(bad))
            out.append(f"{name}: {column} differs in {int(bad.sum())} rows, first {a[column][i]} against {b[column][i]}")
    return out


def _value_differences(name, a, b, rel, absolute) -> list[str]:
    if isinstance(a, dict) and isinstance(b, dict):
        return [x for k in sorted(set(a) | set(b))
                for x in (_value_differences(f"{name}:{k}", a[k], b[k], rel, absolute) if k in a and k in b
                          else [f"{name}:{k} is in only one of the two"])]
    if isinstance(a, float) and isinstance(b, (int, float)):
        return [] if np.isclose(a, b, rtol=rel, atol=absolute) else [f"{name}: {a} against {b}"]
    return [] if a == b else [f"{name}: {a} against {b}"]
