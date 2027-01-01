"""The statistics against edgeR and limma. Reference values: rebuild/make_r_fixture.R."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from control_contrast import stats

HERE = Path(__file__).parent / "r_reference"


@pytest.fixture(scope="module")
def data():
    counts = pd.read_csv(HERE / "counts.csv", index_col=0)
    design = pd.read_csv(HERE / "design.csv").to_numpy(dtype=float)
    level = stats.log_cpm(counts, 0, min_cpm=0)
    return counts, design, level.iloc[:, 1::2].to_numpy() - level.iloc[:, ::2].to_numpy()


def test_tmm_matches_edger(data):
    expected = pd.read_csv(HERE / "tmm.csv")["tmm"]
    np.testing.assert_allclose(stats.tmm(data[0]), expected, rtol=1e-12)


@pytest.mark.parametrize("name, columns, coefficient", [
    ("one_arm", [0], 0), ("two_arms", [0, 1], 1), ("two_arms_covariates", [0, 1, 2, 3], 1)])
def test_moderated_t_matches_limma(data, name, columns, coefficient):
    _, design, shift = data
    expected = pd.read_csv(HERE / f"limma_{name}.csv")
    result = stats.moderated_t(shift, design[:, columns], coefficient)
    for column in ("log2FC", "ci_low", "ci_high", "t", "p"):
        np.testing.assert_allclose(result[column], expected[column], rtol=1e-7, atol=1e-12, err_msg=column)
    np.testing.assert_allclose(stats.fdr(result["p"]), expected["fdr"], rtol=1e-7)


def test_arm_helpers_are_those_models(data):
    _, design, shift = data
    case = design[:, 1].astype(bool)
    pd.testing.assert_frame_equal(stats.two_arms(shift, case), stats.moderated_t(shift, design[:, :2], 1))
    adjusted = stats.two_arms(shift, case, design[:, 2:])
    np.testing.assert_allclose(adjusted["p"], pd.read_csv(HERE / "limma_two_arms_covariates.csv")["p"], rtol=1e-7)


def test_relabelling_test_agrees_with_refitting_every_label(data):
    import itertools
    _, design, shift = data
    case = design[:, 1].astype(bool)
    fast = stats.relabelling_test(shift, case)
    counts = []
    for chosen in itertools.combinations(range(len(case)), int((~case).sum())):
        label = np.ones(len(case), bool)
        label[list(chosen)] = False
        counts.append(int((stats.two_arms(shift, label)["p"] < 0.01).sum()))
    observed = int((stats.two_arms(shift, case)["p"] < 0.01).sum())
    assert fast["genes_p01"] == observed
    assert fast["null_median"] == np.median(counts)
    assert fast["p"] == np.mean(np.array(counts) >= observed)
    assert fast["exhaustive"] and fast["relabellings"] == 462
