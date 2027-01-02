#!/usr/bin/env bash
# Rebuild the PRJNA940039 count matrix from the public reads.
#
# Nobody needs to run this to use the package: the matrix ships with it. It is here so that the one
# input that is our own processing, and not a file from a public archive, can be checked.
#
#   micromamba create -n quant --file quantification.lock
#   micromamba run -n quant bash counts_from_reads.sh WORKDIR [WORKERS]
#
# Linux, 4 cores and 16 GB of memory or more, about 60 GB of free disk. With 3 workers on 4 cores it took us
# about an hour and a half. It can be stopped and started again.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${1:?usage: counts_from_reads.sh WORKDIR [WORKERS]}
workers=${2:-3}
pairs=10000000                                  # the first 10 million read pairs of each library
sheet=$here/../src/control_contrast/registry/PRJNA940039.samples.csv
ncbi=https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/001/405/GCF_000001405.40_GRCh38.p14/GCF_000001405.40_GRCh38.p14
mkdir -p "$work"/{ref,reads,quant}
cd "$work"

reference() {                                   # file, sha256
  [ -s "ref/$1" ] || { curl -fL --retry 5 -o "ref/$1.part" "${ncbi}_$1" && mv "ref/$1.part" "ref/$1"; }
  echo "$2  ref/$1" | sha256sum -c -
}
reference rna.fna.gz     a169c8ee1f21cb72b08d9ceaf787de1aacbe161d67f19c336a16045b7c45a4d0
reference genomic.gtf.gz 158e532b9ee2632ee605aaac8081d85180d4933b0eff0b128a6e52dde8d6b11a
[ -s ref/index ] || { kallisto index -i ref/index.part ref/rna.fna.gz && mv ref/index.part ref/index; }

quantify() {
  local run=$1
  [ -s "quant/$run/abundance.tsv" ] && return
  curl -sfL --retry 5 -o "reads/$run.sra" "https://sra-pub-run-odp.s3.amazonaws.com/sra/$run/$run"
  fastq-dump -X "$pairs" --split-files -O reads "reads/$run.sra" > /dev/null
  rm -rf "quant/$run.part"
  kallisto quant -i ref/index -t 2 -o "quant/$run.part" "reads/${run}_1.fastq" "reads/${run}_2.fastq" 2> "quant/$run.log"
  rm -f "quant/$run.part/abundance.h5" "reads/$run.sra" "reads/${run}"_[12].fastq
  mv "quant/$run.part" "quant/$run"
  echo "$run done"
}
export -f quantify
export pairs
tail -n +2 "$sheet" | cut -d, -f1 | xargs -P "$workers" -I{} bash -euo pipefail -c 'quantify "$1"' _ {}

python3 -I "$here/pack_counts.py" ref/genomic.gtf.gz quant "$sheet" PRJNA940039_counts.csv.gz
sha256sum PRJNA940039_counts.csv.gz
echo "Compare with the sha256 in src/control_contrast/registry/PRJNA940039.toml"
