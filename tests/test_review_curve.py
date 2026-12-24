"""Curva de error por pieza revisada, contra la verdad oculta de las 1,941 placas."""
import numpy as np
import pandas as pd
import pytest

from quality_ml import review_curve as rc, review_intake as ri, review_policy as rp


@pytest.fixture(scope="module")
def case():
    raw = ri.example()
    df, _ = ri.validate(raw)
    full = df.assign(error=(raw["clase_real_oculta"] != raw["clase_predicha"]).to_numpy())
    return df, rc.curve(df, rp.weights(df)[0]), rc.curve(full, pd.Series(1.0, index=df.index))


def test_curve_starts_with_all_errors_and_ends_with_none(case):
    for c in case[1:]:
        assert len(c) == 1942 and c["quedan"].iloc[-1] == pytest.approx(0, abs=1e-6)
        assert c["quedan"].iloc[0] == c["quedan_al_azar"].iloc[0] and (np.diff(c["quedan"]) <= 1e-9).all()


def test_published_figures_against_the_hidden_truth(case):
    _, _, truth = case
    assert truth["quedan"].iloc[0] == 438
    assert [rc.needed(truth, s) for s in (0.5, 0.9, 1.0)] == [407, 1027, 1941 - (truth["quedan"] == 0).sum() + 1]
    assert truth["quedan_al_azar"].iloc[1027] / 438 == pytest.approx(0.47, abs=0.005)
    per = rc.effort(truth)["piezas_por_error"]
    assert per.iloc[0] < 2 and per.iloc[6] == pytest.approx(14.3, abs=0.1) and per.iloc[7] > 60


def test_sample_estimate_is_close_but_zero_observed_is_not_zero(case):
    """La muestra ya no ve errores después de 1,398 piezas; la verdad oculta todavía tiene algunos."""
    _, est, truth = case
    assert est["quedan"].iloc[0] == pytest.approx(438, rel=0.05)
    assert (est["quedan"] - truth["quedan"]).abs().max() / 438 < 0.12
    n = rc.needed(est, 1.0)
    assert n == 1398 and truth["quedan"].iloc[n] == 7


def test_confidence_without_information_gives_no_advantage():
    rng = np.random.default_rng(3)
    df = pd.DataFrame({"confianza": rng.random(20_000), "error": rng.random(20_000) < 0.2})
    c = rc.curve(df, pd.Series(1.0, index=df.index))
    assert (c["quedan"] - c["quedan_al_azar"]).abs().max() / c["quedan"].iloc[0] < 0.04
