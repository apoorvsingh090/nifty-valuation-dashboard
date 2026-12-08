"""Tests for analysis.py (pure pandas/numpy — no network, no Streamlit)."""
import numpy as np
import pandas as pd
import pytest

from analysis import era_stats, grade_metric, signal_from_pct, verdict_for_index


def _pe_frame(start="2020-01", months=48, pe_base=20.0):
    """Monthly PE/PB frame on a PeriodIndex, like data_loader produces."""
    idx = pd.period_range(start=start, periods=months, freq="M")
    pe = pe_base + np.sin(np.arange(months) / 6.0) * 2.0
    return pd.DataFrame(
        {"PE": pe, "PB": pe / 10.0, "DividendYield": 1.2}, index=idx
    )


# ---------- signal bands ----------

@pytest.mark.parametrize(
    "pct,expected",
    [(0, "Cheap"), (10, "Cheap"), (11, "Fair-cheap"), (30, "Fair-cheap"),
     (31, "Fair"), (70, "Fair"), (71, "Rich"), (90, "Rich"), (91, "Extreme")],
)
def test_signal_bands(pct, expected):
    assert signal_from_pct(pct) == expected


def test_signal_nan():
    assert signal_from_pct(float("nan")) == "—"


# ---------- grading ----------

def test_grade_no_data():
    label, _ = grade_metric(float("nan"), 1.0)
    assert label == "No data"


def test_grade_avoid_when_volatile_or_spiky():
    assert grade_metric(0.40, 1.5)[0] == "Avoid for timing"
    assert grade_metric(0.10, 3.5)[0] == "Avoid for timing"


def test_grade_context_only_band():
    assert grade_metric(0.30, 1.5)[0] == "Context only"


def test_grade_good_with_negative_forward_link():
    assert grade_metric(0.20, 1.5, corr_1y=-0.5)[0] == "Good sizing tool"
    assert grade_metric(0.20, 1.5, corr_3y=-0.5)[0] == "Good sizing tool"


def test_grade_fair_by_default():
    assert grade_metric(0.20, 1.5, corr_1y=0.1)[0] == "Fair sizing tool"


# ---------- era stats ----------

def test_era_stats_excludes_pre_2021_break():
    df = _pe_frame(start="2020-01", months=48)  # Jan-2020 .. Dec-2023
    st = era_stats(df)
    assert st is not None
    # Era starts Apr-2021: Jan-2020..Mar-2021 (15 months) excluded.
    assert st["n_era"] == 48 - 15
    assert st["cur_pe"] == pytest.approx(float(df["PE"].iloc[-1]))
    assert 0 <= st["pe_pct"] <= 100
    assert st["ey"] == pytest.approx(100.0 / st["cur_pe"])
    assert st["pe_med"] > 0 and st["pe_p90"] >= st["pe_p10"]


def test_era_stats_insufficient_history_returns_none():
    df = _pe_frame(start="2022-01", months=10)
    assert era_stats(df) is None


def test_era_stats_current_at_extreme_percentile():
    df = _pe_frame(start="2021-04", months=36)
    df.iloc[-1, df.columns.get_loc("PE")] = 999.0  # current is the max
    st = era_stats(df)
    assert st["pe_pct"] == 100.0


# ---------- verdict (valuation-only path) ----------

def test_verdict_no_price_history():
    v = verdict_for_index("nifty50", _pe_frame(), px_df=None)
    assert v["slug"] == "nifty50"
    assert v["stats"] is not None
    assert v["signal"] in {"Cheap", "Fair-cheap", "Fair", "Rich", "Extreme"}
    assert "entry" in v and "pe_label" in v


def test_verdict_no_data():
    v = verdict_for_index("tiny", _pe_frame(start="2022-01", months=5), px_df=None)
    assert v["stats"] is None
    assert v["verdict"] == "No data"
