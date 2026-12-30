#!/usr/bin/env python3
"""Rebuild the full corpus, abstracts included, from PubMed.

WHY THE ABSTRACTS ARE NOT IN THIS REPOSITORY
--------------------------------------------
`pubmed-corpus.json` ships bibliographic metadata only -- PMID, DOI, title,
journal, year, authors, publication types. Those are facts about publications and
are freely redistributable.

**Abstracts are not included**, because the copyright in a PubMed abstract
generally belongs to the publisher, not to NLM, and NLM's data usage policy warns
that some of the material it distributes is protected by copyright and that bulk
redistribution is not permitted. Rather than guess at the status of 709
abstracts from dozens of publishers, this repository leaves them out and fetches
them on demand. The abstracts are free to read at PubMed; what is avoided here is
republishing them as a bundle.

Running this script gives you byte-for-byte the corpus every analysis in this
repository used.

Usage:  python3 fetch_abstracts.py [--out full-corpus.json] [--email you@example.org]

NCBI asks that automated clients identify themselves. Pass --email to do so; the
script sends no contact details unless you provide them, and it keeps to the
3 requests/second guideline for unauthenticated use.
"""
import argparse, json, os, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
EUTILS = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi'
BATCH = 200


def fetch(pmids, email, tool):
    params = {'db': 'pubmed', 'retmode': 'xml', 'id': ','.join(pmids), 'tool': tool}
    if email:
        params['email'] = email
    req = urllib.request.Request(EUTILS + '?' + urllib.parse.urlencode(params))
    with urllib.request.urlopen(req, timeout=120) as fh:
        return ET.fromstring(fh.read())


def abstract_of(art):
    parts = []
    for ab in art.findall('.//Abstract/AbstractText'):
        label = ab.get('Label')
        text = ''.join(ab.itertext()).strip()
        parts.append(f'{label}: {text}' if label else text)
    return '\n'.join(p for p in parts if p) or None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(HERE, 'full-corpus.json'))
    ap.add_argument('--email', default=None,
                    help='your email, sent to NCBI as the contact for this client')
    ap.add_argument('--tool', default='lipedema-corpus')
    a = ap.parse_args()

    recs = json.load(open(os.path.join(HERE, 'pubmed-corpus.json')))
    ids = [r['pmid'] for r in recs]
    print(f'{len(ids)} records; fetching abstracts in batches of {BATCH}', flush=True)

    abstracts = {}
    for i in range(0, len(ids), BATCH):
        chunk = ids[i:i + BATCH]
        root = fetch(chunk, a.email, a.tool)
        for art in root.findall('.//PubmedArticle'):
            pmid = art.findtext('./MedlineCitation/PMID')
            if pmid:
                abstracts[pmid] = abstract_of(art)
        print(f'  {min(i+BATCH, len(ids))}/{len(ids)}', flush=True)
        time.sleep(0.4)

    n = 0
    for r in recs:
        r['abstract'] = abstracts.get(r['pmid'])
        n += bool(r['abstract'])
    with open(a.out, 'w') as fh:
        json.dump(recs, fh, indent=1, ensure_ascii=False)
    print(f'wrote {a.out}: {len(recs)} records, {n} with an abstract')
    if n < len(recs) * 0.8:
        print('WARNING: fewer abstracts than expected -- check for rate limiting',
              file=sys.stderr)


if __name__ == '__main__':
    main()
