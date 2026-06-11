"""
Unit tests for stats_toolkit.cusum
Run from repo root: pytest tests/ -v
"""
import sys, os
sys.path.insert(0, os.path.abspath("."))

import numpy as np
import pytest
from stats_toolkit.cusum import cusum_detect, cusum_summary


def stable(n=100, seed=42):
    np.random.seed(seed)
    return np.random.normal(0, 1, n)

def shifted(n_stable=100, n_shift=50, shift=3.0, seed=42):
    np.random.seed(seed)
    return np.concatenate([np.random.normal(0, 1, n_stable),
                           np.random.normal(shift, 1, n_shift)])


# cusum_detect
def test_returns_three_arrays():
    assert len(cusum_detect(stable())) == 3

def test_output_length_matches_input():
    s, cp, cn = cusum_detect(stable(80))
    assert len(s) == len(cp) == len(cn) == 80

def test_detects_upward_shift():
    signals, c_pos, _ = cusum_detect(shifted(shift=4.0), threshold=5, drift=0.5)
    assert signals.sum() > 0
    assert c_pos.max() > 0

def test_no_signals_on_stable_data():
    signals, _, _ = cusum_detect(stable(), threshold=10, drift=0.5)
    assert signals.sum() == 0

def test_signals_dtype_is_bool():
    signals, _, _ = cusum_detect(stable())
    assert signals.dtype == bool

def test_cusum_stats_nonnegative():
    _, c_pos, c_neg = cusum_detect(stable())
    assert (c_pos >= 0).all() and (c_neg >= 0).all()

def test_accepts_list():
    signals, _, _ = cusum_detect([1.0, 2.0, 1.5, 2.5, 1.0, 2.0], threshold=5, drift=0.5)
    assert len(signals) == 6

def test_accepts_pandas_series():
    import pandas as pd
    data = pd.Series(stable())
    signals, _, _ = cusum_detect(data)
    assert len(signals) == len(data)

def test_custom_target_mean():
    data = stable()
    s_a, _, _ = cusum_detect(data, target_mean=0.0)
    s_b, _, _ = cusum_detect(data, target_mean=100.0)
    assert s_b.sum() >= s_a.sum()

def test_handles_nan_in_middle():
    data = np.array([1.0, 2.0, float("nan"), 2.0, 1.0, 2.0])
    signals, c_pos, c_neg = cusum_detect(data, threshold=5, drift=0.5)
    assert len(signals) == 6

def test_raises_single_element():
    with pytest.raises(ValueError):
        cusum_detect([1.0])

def test_raises_all_nan():
    with pytest.raises(ValueError):
        cusum_detect([float("nan"), float("nan")])

def test_raises_zero_std():
    with pytest.raises(ValueError):
        cusum_detect([5.0, 5.0, 5.0, 5.0])


# cusum_summary
def test_summary_keys():
    data = stable()
    s, cp, cn = cusum_detect(data)
    keys = set(cusum_summary(data, s, cp, cn).keys())
    assert keys == {"total_points","signal_count","signal_rate_pct",
                    "first_signal_idx","max_cusum_pos","max_cusum_neg",
                    "data_mean","data_std"}

def test_summary_total_points():
    data = stable(120)
    s, cp, cn = cusum_detect(data)
    assert cusum_summary(data, s, cp, cn)["total_points"] == 120
