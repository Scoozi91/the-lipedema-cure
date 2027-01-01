import pandas as pd
import pytest

from control_contrast import DatasetError, genes


def test_old_and_new_names_are_one_gene():
    assert genes.resolve("CCN2") == genes.resolve("CTGF") == genes.resolve("ENSG00000118523.6") == 1490


def test_an_ambiguous_old_name_is_refused():
    table = genes.gene_map()
    used = pd.Series([s for text in table["synonyms"] for s in text.split("|") if s])
    shared = used[used.duplicated()]
    name = next(s for s in shared if s not in set(table["symbol"]) and not s.isdigit())
    with pytest.raises(DatasetError, match="maps to one gene"):
        genes.resolve(name)


def test_a_current_symbol_beats_someone_elses_old_one():
    table = genes.gene_map()
    for symbol in ("HAS2", "MRC1", "APOA1"):
        assert table.at[genes.resolve(symbol), "symbol"] == symbol


def test_landmark_genes_are_what_the_code_says():
    names = dict(HBB=genes.HBB, HBA1=genes.HBA1, HBA2=genes.HBA2, HOXA5=genes.HOXA5, HOXC10=genes.HOXC10,
                 XIST=genes.XIST, RPS4Y1=genes.RPS4Y1)
    assert list(genes.symbols(names.values())) == list(names)


def test_rows_for_the_same_gene_are_summed():
    table = genes.gene_map()
    index = list(table["symbol"][~table["symbol"].duplicated(keep=False)][:1500])
    frame = pd.DataFrame({"a": 1}, index=[*index, "CTGF", "CCN2"])
    assert genes.collapse(frame, "symbol").loc[1490, "a"] >= 2
