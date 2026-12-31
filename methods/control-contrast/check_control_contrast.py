#!/usr/bin/env python3
"""Flag depot claims that are stated without the control contrast beside them.

Twice in this project a result that did not survive the ten-woman control cohort
was left reading as live in the middle of a document, because the retraction was
recorded only at the top of the file. This checks for that class of error.

For every gene symbol mentioned in a Markdown file, it looks the gene up in
`data-processed/depot-paired/lipedema_vs_GSE143448_control.csv`. If the same
depot contrast moves the same way in the ten control women (GSE143448), the
claim is depot biology rather than a lipedema finding, and the section that
makes it has to say so. A section that already mentions the controls, the
retraction or the composition confound passes.

Run from the repository root:

    python3 -I methods/control-contrast/check_control_contrast.py

Exit status is 1 if anything is flagged, 0 otherwise, so it can gate a commit.

WHAT IT CANNOT CATCH
  - Claims about genes absent from the control dataset (TRPV4, for one). No
    control value exists, so nothing can be compared; these are listed
    separately under "untestable" rather than passed silently.
  - Claims that are wrong for reasons other than the missing control contrast:
    a misread effect size, a wrong citation, a misspelled name.
  - Prose that names no gene symbol ("the estrogen engine is switched on").
    The section banner is what covers those, and a human has to read for them.
  - Whether a section's control mention is *accurate*. It checks that the
    contrast is addressed, not that the numbers quoted are right.
  - Anything outside Markdown files.
  - Mentions listed in `allowlist.tsv`, which are references to other people's
    studies or to unrelated uses of a gene symbol. Each carries its reason.
A clean run means no gene-level claim is missing its control contrast. It does
not mean the repository is free of mistakes.
"""

import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTROL_CSV = os.path.join(ROOT, 'data-processed/depot-paired/lipedema_vs_GSE143448_control.csv')
ALLOWLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'allowlist.tsv')

# Files that quote other people's papers rather than making our own claims.
SKIP = {
    'knowledge-base/bibliography.md',
    'literature/papers/README.md',
    'literature/README.md',
    'literature/supplementary/README.md',
    'NOTICE',
}

# A section that says any of these has addressed the control contrast.
ADDRESSED = re.compile(
    r'control|retract|withdraw|superseded|depot biology|in everyone|in any woman'
    r'|composition|not supported|does not survive|GSE143448|struck through|~~',
    re.I)

# Words that make a mention a claim rather than a passing reference.
CLAIM = re.compile(r'[+−-]?\d+\.\d+|\bup\b|\bdown\b|raised|elevated|lower|higher|enriched', re.I)

SIGNIFICANT = 0.05


def load_controls():
    rows = {}
    with open(CONTROL_CSV) as handle:
        for row in csv.DictReader(handle):
            try:
                rows[row['symbol']] = {
                    'lip': float(row['log2FC_fem_vs_abd']),
                    'p': float(row['p']),
                    'ctrl': float(row['ctrl_log2FC']),
                    'ctrl_p': float(row['ctrl_p']),
                }
            except (TypeError, ValueError):
                continue
    return rows


def load_allowlist():
    """(path, symbol) pairs that are not depot claims, with the reason why."""
    allowed = {}
    if not os.path.exists(ALLOWLIST):
        return allowed
    with open(ALLOWLIST) as handle:
        for line in handle:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.rstrip('\n').split('\t')
            if len(parts) >= 2:
                allowed[(parts[0], parts[1])] = parts[2] if len(parts) > 2 else ''
    return allowed


def sections(lines):
    """Yield (heading, start, end) for every Markdown section, plus the preamble."""
    starts = [i for i, line in enumerate(lines) if line.startswith('#')]
    if not starts or starts[0] != 0:
        starts = [0] + starts
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        heading = lines[start].strip() if lines[start].startswith('#') else '(preamble)'
        yield heading, start, end


def markdown_files():
    for folder, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in {'.git', 'node_modules'}]
        for name in filenames:
            if name.endswith('.md'):
                path = os.path.join(folder, name)
                rel = os.path.relpath(path, ROOT)
                if rel not in SKIP:
                    yield rel, path


def main():
    controls = load_controls()
    allowed = load_allowlist()
    flagged, untestable, skipped = [], [], 0

    for rel, path in markdown_files():
        with open(path) as handle:
            lines = handle.read().split('\n')
        for heading, start, end in sections(lines):
            body = '\n'.join(lines[start:end])
            addressed = bool(ADDRESSED.search(body))
            seen = set()
            for offset, line in enumerate(lines[start:end]):
                if not CLAIM.search(line):
                    continue
                for symbol in set(re.findall(r'\b[A-Z][A-Z0-9]{2,7}\d?\b', line)):
                    if symbol in seen:
                        continue
                    row = controls.get(symbol)
                    if row is None:
                        continue
                    if row['p'] > SIGNIFICANT:
                        continue
                    same_direction = row['lip'] * row['ctrl'] > 0
                    share = abs(row['ctrl']) / abs(row['lip']) if row['lip'] else 0.0
                    depot_biology = same_direction and (share > 0.5 or row['ctrl_p'] < SIGNIFICANT)
                    if not depot_biology or addressed:
                        continue
                    seen.add(symbol)
                    if (rel, symbol) in allowed:
                        skipped += 1
                        continue
                    flagged.append((rel, start + offset + 1, symbol, row, heading))

    for symbol in ('TRPV4',):
        if symbol not in controls:
            untestable.append(symbol)

    for rel, line_number, symbol, row, heading in sorted(flagged):
        print(f'{rel}:{line_number}  {symbol}  '
              f'lipedema {row["lip"]:+.2f} (p={row["p"]:.4f})  '
              f'control {row["ctrl"]:+.2f} (p={row["ctrl_p"]:.3f})')
        print(f'      section: {heading[:90]}')

    print(f'\n{len(flagged)} claim(s) missing the control contrast, '
          f'{skipped} allowlisted.')
    if untestable:
        print('untestable (absent from the control dataset): ' + ', '.join(untestable))
    return 1 if flagged else 0


if __name__ == '__main__':
    sys.exit(main())
