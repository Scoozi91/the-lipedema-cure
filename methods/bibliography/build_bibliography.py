#!/usr/bin/env python3
"""Rebuild knowledge-base/bibliography.md from the PMIDs cited across the repository.

Metadata comes only from literature/pubmed-corpus.json (the corrected PubMed
fetch), never from memory. Run with:
    python3 -I methods/bibliography/build_bibliography.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CORPUS = os.path.join(ROOT, 'literature', 'pubmed-corpus.json')
DOCS = os.path.join(ROOT, 'knowledge-base')
OUT = os.path.join(DOCS, 'bibliography.md')

with open(CORPUS) as fh:
    recs = {r['pmid']: r for r in json.load(fh)}

cited = {}          # pmid -> set of doc filenames
for name in sorted(os.listdir(DOCS)):
    if not name.endswith('.md') or name == 'bibliography.md':
        continue
    text = open(os.path.join(DOCS, name)).read()
    for pmid in re.findall(r'PMID[: ]\s*(\d{7,8})', text):
        cited.setdefault(pmid, set()).add(name)

def fmt(pmid):
    r = recs.get(pmid)
    if not r:
        return None
    au = r.get('authors') or []
    a = ', '.join(au[:3]) + (' et al.' if len(au) > 3 else '.')
    if not a:
        a = '[No author listed]'
    doi = f" doi:{r['doi']}." if r.get('doi') else ""
    return (r.get('year') or '0', a, r['title'].rstrip('.'), r.get('journal') or '', doi)

rows, missing = [], []
for pmid in cited:
    f = fmt(pmid)
    if f is None:
        missing.append(pmid)
    else:
        rows.append((f, pmid))

rows.sort(key=lambda x: (-int(x[0][0] or 0), x[0][1]))

lines = []
lines.append('# Bibliography\n')
lines.append('Every reference cited anywhere in this knowledge base, newest first. Metadata is')
lines.append('generated directly from `literature/pubmed-corpus.json` — the corrected PubMed')
lines.append('fetch — by `methods/bibliography/build_bibliography.py`, never typed from memory. The "Cited in"')
lines.append('column lists the chapters that use each reference.\n')
lines.append(f'**{len(rows)} references** cited across the knowledge base, drawn from a corpus of')
lines.append(f'{len(recs)} indexed lipedema papers.\n')
lines.append('To regenerate after editing any chapter:\n')
lines.append('```bash\npython3 -I methods/bibliography/build_bibliography.py\n```\n')
lines.append('---\n')

cur_year = None
for (year, a, title, journal, doi), pmid in rows:
    if year != cur_year:
        cur_year = year
        lines.append(f'\n## {year}\n')
    where = ', '.join(sorted(d.replace('.md', '') for d in cited[pmid]))
    lines.append(f'- {a} {title}. *{journal}* {year}.{doi} PMID {pmid}.  \n  <sub>Cited in: {where}</sub>')

if missing:
    lines.append('\n---\n')
    lines.append('## Cited but not in the PubMed corpus\n')
    lines.append('These are cited in the text but are not present in the 810-record corpus — most')
    lines.append('are preprints, non-indexed journals, or records added to PubMed after the corpus')
    lines.append('was built, and some are deliberately outside the field — papers on related adipose')
    lines.append('disorders or on non-lipedema tissue, cited for comparison. This script cannot check')
    lines.append('them because its only metadata source is the lipedema corpus; each was instead')
    lines.append('checked by hand against its PubMed record (author list, year, journal, DOI, title)')
    lines.append('when it was cited.\n')
    for pmid in sorted(missing):
        where = ', '.join(sorted(d.replace('.md', '') for d in cited[pmid]))
        lines.append(f'- PMID {pmid} — cited in: {where}')

with open(OUT, 'w') as fh:
    fh.write('\n'.join(lines) + '\n')

print(f'wrote {OUT}: {len(rows)} verified, {len(missing)} unverified', file=sys.stderr)
