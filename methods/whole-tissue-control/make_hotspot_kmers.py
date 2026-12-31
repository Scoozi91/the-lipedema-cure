#!/usr/bin/env python3
"""25-mers centred on nine overgrowth hotspot substitutions, from RefSeq mRNA.

For every hotspot base, all four bases are written: the reference (`wt`), the
hotspot change (`mut`) and the remaining substitutions (`bg`), which
measure the sequencing error rate at the same position. The reference codon is
checked against the expected amino acid, so a wrong coordinate stops the script.

Run:  python3 -I make_hotspot_kmers.py GCF_000001405.40_GRCh38.p14_rna.fna.gz > hotspot_kmers.tsv
"""
import gzip
import re
import sys
from itertools import product

GENES = {'NM_006218': 'PIK3CA', 'NM_005163': 'AKT1', 'NM_000516': 'GNAS', 'NM_004985': 'KRAS'}
# hotspot -> position within codon (0-based), mutant base; standard coding changes:
# PIK3CA c.3140A>G/T, c.1624G>A, c.1633G>A; AKT1 c.49G>A; GNAS c.601C>T, c.602G>A; KRAS c.35G>A/T
HOT = [('PIK3CA', 'H1047R', 1, 'G'), ('PIK3CA', 'H1047L', 1, 'T'), ('PIK3CA', 'E542K', 0, 'A'),
       ('PIK3CA', 'E545K', 0, 'A'), ('AKT1', 'E17K', 0, 'A'), ('GNAS', 'R201C', 0, 'T'),
       ('GNAS', 'R201H', 1, 'A'), ('KRAS', 'G12D', 1, 'A'), ('KRAS', 'G12V', 1, 'T')]
CODON = {''.join(c): a for c, a in zip(
    product('TCAG', repeat=3),
    'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG')}


def translate(s):
    return ''.join(CODON[s[i:i + 3]] for i in range(0, len(s) - 2, 3)).split('*')[0]


def main(path):
    seq, cur = {}, None
    with gzip.open(path, 'rt') as fh:
        for line in fh:
            if line[0] == '>':
                cur = GENES.get(line[1:].split()[0].split('.')[0])
                if cur:
                    seq[cur] = []
            elif cur:
                seq[cur].append(line.strip().upper())
    seq = {g: ''.join(s) for g, s in seq.items()}
    start = {g: max((m.start() for m in re.finditer('ATG', s)),
                    key=lambda i: len(translate(s[i:]))) for g, s in seq.items()}
    sites = {}
    for gene, change, off, alt in HOT:
        aa = int(change[1:-1])
        i = start[gene] + 3 * (aa - 1)
        codon = seq[gene][i:i + 3]
        mutant = codon[:off] + alt + codon[off + 1:]
        assert CODON[codon] == change[0] and CODON[mutant] == change[-1], (gene, change, codon)
        sites.setdefault((gene, i + off), {})[alt] = change
    for (gene, i), muts in sorted(sites.items()):
        s = seq[gene]
        for b in 'ACGT':
            kind = 'wt' if b == s[i] else 'mut' if b in muts else 'bg'
            name = '%s:%s:%s:%s' % (gene, '/'.join(sorted(muts.values())), kind,
                                    muts.get(b, b))
            print('%s\t%s' % (name, s[i - 12:i] + b + s[i + 1:i + 13]))


if __name__ == '__main__':
    main(sys.argv[1])
