"""The script that turns reads into the shipped PRJNA940039 counts."""
import gzip
import runpy
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "rebuild" / "pack_counts.py"


def test_copies_of_a_gene_on_other_assemblies_are_one_gene(tmp_path):
    """RefSeq names the copy of B2M on an alternate assembly B2M_1. Counted by name, about 600 genes were split in two."""
    line = 'chr\tx\ttranscript\t1\t2\t.\t+\t.\tgene_id "{}"; transcript_id "{}"; db_xref "GeneID:{}";\n'
    with gzip.open(tmp_path / "g.gtf.gz", "wt") as out:
        out.write("#!header\n" + line.format("B2M", "NM_1", 567) + line.format("B2M_1", "NM_1_2", 567) + line.format("HBB", "NM_2", 3043))
    (tmp_path / "q" / "RUN").mkdir(parents=True)
    (tmp_path / "q" / "RUN" / "abundance.tsv").write_text("target_id\test_counts\nNM_1\t10.4\nNM_1_2\t5.3\nNM_2\t2.2\n")
    (tmp_path / "s.csv").write_text("library,subject\nRUN,W\n")
    runpy.run_path(str(SCRIPT))["main"](*(str(tmp_path / x) for x in ("g.gtf.gz", "q", "s.csv", "o.csv.gz")))
    assert gzip.open(tmp_path / "o.csv.gz", "rt").read() == "gene_id,RUN\n567,16\n3043,2\n"
