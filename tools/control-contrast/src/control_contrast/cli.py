"""Command line: ``control-contrast <command>``."""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from functools import partial
from pathlib import Path

from . import checks, prose, published, report
from .checks import Check, attempt
from .contrast import require_usable, run
from .datasets import CONTROL_BASIS, MATERIALS, available, describe, load
from .errors import ControlContrastError

# What `reproduce` runs, strongest design first.
COMPARISONS = [("PRJNA940039", None), ("PRJNA940039", "GSE306796"), ("GSE274137", "GSE306796"),
               ("GSE274137", "PRJNA940039"), ("GSE274137", "GSE143448"), ("GSE274137", "GSE193812")]


def _list(_args) -> int:
    for name in available():
        d = describe(name)
        print(f"{d.id:<12} {d.title}")
        if d.unusable:
            print(f"{'':<12} NOT USABLE\n{'':<14} Why: {d.unusable}\n{'':<14} To fix it: {d.fix}")
            continue
        print(f"{'':<12} {MATERIALS[d.material]}; paired women: {len(d.pairs('lipedema'))} lipedema, "
              f"{len(d.pairs('control'))} control ({CONTROL_BASIS[d.control_basis]})")
    return 0


def _run(args) -> int:
    result = run(args.case, args.control, exclude=tuple(args.exclude))
    print(report.markdown(result))
    if args.out:
        print(f"Written to {report.write(result, args.out)}")
    return 0


def _gene(args) -> int:
    pairs = [(args.case, args.control)] if args.case else COMPARISONS
    for case, control in pairs:
        result = run(case, control)
        for name in args.gene:
            print(result.gene(name), end="\n\n")
    return 0


def _validate(args) -> int:
    """Report on a dataset. Every check ends as fine, a problem, or not possible, with the reason and the fix."""
    data = describe(args.dataset)
    cohort = load(data.id if args.dataset in available() else args.dataset)
    print(f"{data.id}: {cohort.counts.shape[0]:,} genes, {cohort.counts.shape[1]} libraries")
    done, refusals = [], []
    for arm in ("lipedema", "control"):
        if not data.has(arm):
            done.append(Check(f"{arm} group present", "not_checked", f"{data.id} has no {arm} women, so on its own it cannot say "
                              "anything about lipedema.", f"Pair it with a dataset that has a {arm} group: see `control-contrast list`."))
            continue
        done += checks.of_arm(cohort, arm)
        refusals += [gap for gap in (attempt(f"The {arm} group can be analysed", partial(require_usable, cohort, arm))[1],) if gap]
    for check in [*refusals, *sorted(done, key=lambda c: list(checks.STATES).index(c.state), reverse=True)]:
        print(check)
    print("\n" + checks.headline(done + refusals))
    print("NOT USABLE as it stands: see the first entries." if refusals else "USABLE. Anything listed above as a problem or not "
          "checked will be repeated in every report that uses it.")
    return 2 if refusals else 0


def _print_claims(table, everything: bool) -> bool:
    n = {state: int((table["state"] == state).sum()) for state in checks.STATES}
    for r in table.itertuples():
        if r.state != "ok":
            print(checks.Check(f"{r.key} in {r.file}", r.state, r.why, r.fix))
        elif everything:
            print(f"ok   {r.key:<44} printed {r.printed:<10g} recomputed {r.recomputed:.6g}")
    print(f"Printed numbers: {n['ok']} of {len(table)} reproduce, {n['problem']} do not, {n['not_checked']} could not be checked.")
    return n["ok"] == len(table)


def _claims(_args) -> int:
    return 0 if _print_claims(published.check(), True) else 1


def _reproduce(args) -> int:
    with tempfile.TemporaryDirectory() as scratch:
        out = Path(args.out or scratch)
        results, gaps = [], []
        for case, control in COMPARISONS:
            name = f"{case} against {control or 'its own controls'}"
            print(f"running {name} ...", flush=True)
            result, gap = attempt(name, partial(run, case, control))
            if gap:
                gaps.append(gap)
            else:
                results.append(result)
                report.write(result, out)
        print("recomputing the numbers printed in the findings pages ...", flush=True)
        table = published.check()
        report._csv(table.set_index("key"), out / "printed_numbers.csv")
        used = sorted({x for pair in COMPARISONS for x in pair if x})
        (out / "manifest.json").write_text(json.dumps(report.manifest(used), indent=2) + "\n", encoding="utf-8", newline="\n")
        print("\n" + report.overview(results) + "\n")
        for gap in gaps:
            print(gap)
        print(f"Comparisons: {len(results)} of {len(COMPARISONS)} ran, {len(gaps)} could not be run.")
        good = _print_claims(table, False) and not gaps
        folder = Path(args.check) if args.check else None
        if folder and folder.resolve() == out.resolve():
            print("Published outputs: not compared, because this run has just replaced them.")
        elif folder:
            problems = report.differences(out, folder) if folder.is_dir() else []
            if not folder.is_dir():
                print(Check("Published outputs", "not_checked", f"{folder} does not exist.", "Give the folder that holds them."))
                good = False
            elif problems:
                print(f"Published outputs: {len(problems)} difference(s) from {folder}")
                for p in problems[:50]:
                    print("  " + p)
                good = False
            else:
                print("Published outputs: every one reproduces.")
    return 0 if good else 1


def _lint(args) -> int:
    if args.evidence:
        evidence = prose.read_evidence(args.evidence)
    else:
        with tempfile.TemporaryDirectory() as scratch:
            paths = [report.write(run(*pair), Path(scratch)) / "contrast.csv.gz" for pair in COMPARISONS]
            evidence = prose.read_evidence(paths)
    allowed = prose.read_allowlist(args.allow) if args.allow else {}
    found = prose.check_tree(args.path, evidence, allowed, args.skip, prose.known_genes())
    print(prose.describe(found))
    return 1 if found.missing else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="control-contrast", description="Leg-versus-abdomen differences in lipedema, never without the "
        "control number beside them.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="the datasets shipped with the package").set_defaults(go=_list)
    p = sub.add_parser("run", help="one comparison")
    p.add_argument("case", help="dataset with the lipedema arm: an identifier or a .toml file")
    p.add_argument("control", nargs="?", help="dataset with the control arm (default: the same one)")
    p.add_argument("--exclude", action="append", default=[], metavar="SUBJECT", help="leave a woman out")
    p.add_argument("-o", "--out", help="folder to write the full tables to")
    p.set_defaults(go=_run)
    p = sub.add_parser("gene", help="look genes up in every shipped comparison, or in one")
    p.add_argument("gene", nargs="+")
    p.add_argument("--case")
    p.add_argument("--control")
    p.set_defaults(go=_gene)
    p = sub.add_parser("validate", help="check a dataset description, sample sheet and counts")
    p.add_argument("dataset")
    p.set_defaults(go=_validate)
    p = sub.add_parser("reproduce", help="regenerate every published output and printed number")
    p.add_argument("-o", "--out", help="folder to write to (default: nothing is kept)")
    p.add_argument("--check", metavar="FOLDER", help="published outputs to compare with")
    p.set_defaults(go=_reproduce)
    sub.add_parser("claims", help="only recompute the numbers printed in the findings pages").set_defaults(go=_claims)
    p = sub.add_parser("lint", help="find gene claims in Markdown that omit the control result")
    p.add_argument("path")
    p.add_argument("--evidence", action="append", metavar="TABLE", help="contrast table (default: compute them)")
    p.add_argument("--allow", metavar="TSV", help="mentions that are not claims: file, symbol, reason")
    p.add_argument("--skip", action="append", default=[], metavar="FILE")
    p.set_defaults(go=_lint)

    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")        # Windows consoles default to something narrower
    try:
        return args.go(args)
    except ControlContrastError as error:
        print(f"NOT RUN ({type(error).__name__})\n  Why: {error}\n  To fix it: {error.fix}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0
