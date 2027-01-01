#!/usr/bin/env bash
# Fetch, quantify and hotspot-scan one or more public RNA-seq runs, one at a time.
# Several copies can run side by side on the same list; each run is locked.
# Needs kallisto and sra-tools on PATH, a kallisto index, and ~40 GB of scratch.
#
#   gcc -O2 -o kmer_scan methods/whole-tissue-control/kmer_scan.c
#   kallisto index -i refseq.idx GCF_000001405.40_GRCh38.p14_rna.fna.gz
#   WORK=... IDX=refseq.idx KMERS=hotspot_kmers.tsv SCAN=./kmer_scan quantify.sh RUN...
#
# Writes $WORK/q/RUN/{abundance.tsv,run_info.json} from the first 10M read pairs
# and $WORK/hot/RUN.tsv from every read.
set -euo pipefail
: "${WORK:?}" "${IDX:?}" "${KMERS:?}" "${SCAN:?}"
PAIRS=${PAIRS:-10000000}
mkdir -p "$WORK"/{q,hot,dl,lock}
cd "$WORK"
get() { [ -s "dl/$1.sra" ] || {
  curl -sfL --retry 5 -o "dl/$1.part" "https://sra-pub-run-odp.s3.amazonaws.com/sra/$1/$1" && mv "dl/$1.part" "dl/$1.sra"; }; }
for r in "$@"; do
  [ -s "q/$r/abundance.tsv" ] && [ -s "hot/$r.tsv" ] && continue
  mkdir "lock/$r" 2>/dev/null || continue      # another worker has it
  get "$r"
  fasterq-dump -q -e 4 --split-files -O dl -t "dl/tmp_$r" "dl/$r.sra"
  "$SCAN" "$KMERS" "dl/${r}_1.fastq" "dl/${r}_2.fastq" > "hot/$r.part"
  mv "hot/$r.part" "hot/$r.tsv"
  rm -rf "q/$r.part"
  kallisto quant -i "$IDX" -t 4 -o "q/$r.part" \
    <(head -n $((PAIRS*4)) "dl/${r}_1.fastq") <(head -n $((PAIRS*4)) "dl/${r}_2.fastq") \
    2> "q/$r.log"
  rm -f "q/$r.part/abundance.h5"; rm -rf "q/$r"; mv "q/$r.part" "q/$r"
  rm -f "dl/$r.sra" "dl/${r}_1.fastq" "dl/${r}_2.fastq"
  echo "$(date +%T) $r $(grep -E '"(n_processed|p_pseudoaligned)"' "q/$r/run_info.json" | tr -d ' \n')"
done
