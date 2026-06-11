"""
stats_toolkit.cusum
===================
Reusable CUSUM (Cumulative Sum Control Chart) functions for anomaly and
shift detection in any time-series or sequential dataset.

CUSUM is a sequential analysis technique that accumulates deviations from
a target mean. It is highly sensitive to small, sustained shifts in the
process mean — making it ideal for quality control, IoT sensor monitoring,
financial signal detection, and any domain where gradual drift matters.

Functions
---------
cusum_detect        : Core CUSUM algorithm — returns signals and cumulative sums
cusum_summary       : Returns a summary dict (signal count, first signal index, etc.)
plot_cusum          : Matplotlib static CUSUM chart with signal annotations
plot_cusum_plotly   : Interactive Plotly CUSUM chart
plot_cusum_dual     : Side-by-side comparison of two series on same chart

Author : Niraj Arun Patil
GitHub : https://github.com/nirajpatil0298/statistical-toolkit
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Tuple, Optional, Union


# ---------------------------------------------------------------------------
# Core Algorithm
# ---------------------------------------------------------------------------

def cusum_detect(
    data: Union[pd.Series, np.ndarray, list],
    threshold: float = 5.0,
    drift: float = 0.5,
    target_mean: Optional[float] = None,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Detect shifts in a time series using the CUSUM (Cumulative Sum) algorithm.

    The CUSUM algorithm accumulates deviations from a target mean. A signal
    is raised when the cumulative sum exceeds the threshold `h`. The drift
    parameter `k` (allowance) controls sensitivity — small `k` catches tiny
    shifts but raises more false alarms.

    Parameters
    ----------
    data : array-like
        Input time-series data (1D). Can be a pandas Series, numpy array, or list.
    threshold : float, optional
        Decision threshold `h` in units of standard deviations (default = 5.0).
        A signal fires when CUSUM crosses ±threshold × std(data).
    drift : float, optional
        Allowance parameter `k` — half the minimum shift size to detect,
        expressed as a fraction of std(data) (default = 0.5).
        Rule of thumb: k = delta/2 where delta is the shift size to detect.
    target_mean : float, optional
        Reference mean µ₀. If None, uses np.mean(data).

    Returns
    -------
    signals : np.ndarray of bool
        True at every index where a CUSUM signal was raised.
    cusum_pos : np.ndarray of float
        Upper CUSUM statistic (detects upward shifts).
    cusum_neg : np.ndarray of float
        Lower CUSUM statistic (detects downward shifts).

    Notes
    -----
    Upper CUSUM: C⁺ᵢ = max(0, C⁺ᵢ₋₁ + (xᵢ − µ₀ − k))
    Lower CUSUM: C⁻ᵢ = max(0, C⁻ᵢ₋₁ − (xᵢ − µ₀ − k))
    Signal when C⁺ᵢ > h or C⁻ᵢ > h

    Examples
    --------
    >>> import numpy as np
    >>> from stats_toolkit.cusum import cusum_detect
    >>> np.random.seed(42)
    >>> data = np.concatenate([np.random.normal(0, 1, 100),
    ...                        np.random.normal(2, 1, 50)])  # shift at idx 100
    >>> signals, c_pos, c_neg = cusum_detect(data, threshold=5, drift=0.5)
    >>> print(f"Signals raised at: {np.where(signals)[0][:5]}")
    """
    # --- Input validation and conversion ---
    data = np.asarray(data, dtype=float)
    if data.ndim != 1:
        raise ValueError(f"data must be 1D. Got shape: {data.shape}")
    if len(data) < 2:
        raise ValueError("data must have at least 2 observations.")
    if np.all(np.isnan(data)):
        raise ValueError("data contains only NaN values.")

    # Remove NaN for stats but keep original length for alignment
    clean = data[~np.isnan(data)]
    mu = target_mean if target_mean is not None else np.mean(clean)
    sigma = np.std(clean, ddof=1)

    if sigma == 0:
        raise ValueError("Standard deviation of data is 0 — cannot run CUSUM.")

    # Scaled threshold and drift
    h = threshold * sigma
    k = drift * sigma

    # --- CUSUM recursion ---
    n = len(data)
    cusum_pos = np.zeros(n)
    cusum_neg = np.zeros(n)
    signals = np.zeros(n, dtype=bool)

    for i in range(1, n):
        xi = data[i]
        if np.isnan(xi):
            cusum_pos[i] = cusum_pos[i - 1]
            cusum_neg[i] = cusum_neg[i - 1]
        else:
            cusum_pos[i] = max(0.0, cusum_pos[i - 1] + (xi - mu - k))
            cusum_neg[i] = max(0.0, cusum_neg[i - 1] - (xi - mu + k))

        if cusum_pos[i] > h or cusum_neg[i] > h:
            signals[i] = True

    return signals, cusum_pos, cusum_neg


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

def cusum_summary(
    data: Union[pd.Series, np.ndarray, list],
    signals: np.ndarray,
    cusum_pos: np.ndarray,
    cusum_neg: np.ndarray,
) -> dict:
    """
    Compute a summary dictionary of CUSUM results.

    Parameters
    ----------
    data : array-like
        Original input data used in cusum_detect.
    signals : np.ndarray of bool
        Signal array returned by cusum_detect.
    cusum_pos : np.ndarray of float
        Upper CUSUM statistics from cusum_detect.
    cusum_neg : np.ndarray of float
        Lower CUSUM statistics from cusum_detect.

    Returns
    -------
    dict with keys:
        total_points      : int   — total observations
        signal_count      : int   — number of signal points
        signal_rate_pct   : float — % of points that are signals
        first_signal_idx  : int or None — index of first signal
        max_cusum_pos     : float — peak of upper CUSUM
        max_cusum_neg     : float — peak of lower CUSUM
        data_mean         : float — mean of input data
        data_std          : float — std dev of input data

    Examples
    --------
    >>> signals, c_pos, c_neg = cusum_detect(data)
    >>> summary = cusum_summary(data, signals, c_pos, c_neg)
    >>> print(summary)
    """
    data = np.asarray(data, dtype=float)
    clean = data[~np.isnan(data)]
    signal_indices = np.where(signals)[0]

    return {
        "total_points": len(data),
        "signal_count": int(signals.sum()),
        "signal_rate_pct": round(100 * signals.sum() / len(signals), 2),
        "first_signal_idx": int(signal_indices[0]) if len(signal_indices) > 0 else None,
        "max_cusum_pos": round(float(cusum_pos.max()), 4),
        "max_cusum_neg": round(float(cusum_neg.max()), 4),
        "data_mean": round(float(np.mean(clean)), 4),
        "data_std": round(float(np.std(clean, ddof=1)), 4),
    }


# ---------------------------------------------------------------------------
# Matplotlib Plot
# ---------------------------------------------------------------------------

def plot_cusum(
    data: Union[pd.Series, np.ndarray, list],
    cusum_pos: np.ndarray,
    cusum_neg: np.ndarray,
    signals: np.ndarray,
    title: str = "CUSUM Control Chart",
    xlabel: str = "Index",
    ylabel_top: str = "Value",
    ylabel_bot: str = "CUSUM Statistic",
    threshold: float = 5.0,
    figsize: Tuple[int, int] = (14, 8),
    save_path: Optional[str] = None,
) -> plt.Figure:
    """
    Plot a two-panel CUSUM chart using Matplotlib.

    Top panel    : Raw data with signal points highlighted in red.
    Bottom panel : CUSUM+ and CUSUM− statistics with threshold lines.

    Parameters
    ----------
    data : array-like
        Original data series.
    cusum_pos : np.ndarray
        Upper CUSUM statistics from cusum_detect.
    cusum_neg : np.ndarray
        Lower CUSUM statistics from cusum_detect.
    signals : np.ndarray of bool
        Signal indicators from cusum_detect.
    title : str
        Chart title (default = "CUSUM Control Chart").
    xlabel : str
        Label for x-axis (default = "Index").
    ylabel_top : str
        Label for top panel y-axis.
    ylabel_bot : str
        Label for bottom panel y-axis.
    threshold : float
        Threshold used in cusum_detect — drawn as a reference line.
    figsize : tuple
        Figure size (width, height) in inches (default = (14, 8)).
    save_path : str, optional
        If provided, saves figure to this file path.

    Returns
    -------
    matplotlib.figure.Figure

    Examples
    --------
    >>> fig = plot_cusum(data, cusum_pos, cusum_neg, signals,
    ...                  title="Air Quality CUSUM", xlabel="Hour")
    >>> plt.show()
    """
    data = np.asarray(data, dtype=float)
    idx = np.arange(len(data))
    sigma = np.nanstd(data, ddof=1)
    h_line = threshold * sigma

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize, sharex=True)
    fig.suptitle(title, fontsize=15, fontweight="bold", y=1.01)

    # --- Top panel: raw data ---
    ax1.plot(idx, data, color="#2196F3", linewidth=1.2, label="Data", alpha=0.85)
    signal_idx = np.where(signals)[0]
    if len(signal_idx):
        ax1.scatter(
            signal_idx, data[signal_idx],
            color="#E53935", zorder=5, s=40, label=f"Signal ({len(signal_idx)} pts)"
        )
    ax1.set_ylabel(ylabel_top, fontsize=11)
    ax1.legend(loc="upper left", fontsize=9)
    ax1.grid(True, linestyle="--", alpha=0.4)
    ax1.set_title("Raw Data with CUSUM Signals", fontsize=11)

    # --- Bottom panel: CUSUM statistics ---
    ax2.plot(idx, cusum_pos, color="#43A047", linewidth=1.3, label="CUSUM+ (upward shifts)")
    ax2.plot(idx, cusum_neg, color="#FB8C00", linewidth=1.3, label="CUSUM− (downward shifts)")
    ax2.axhline(h_line, color="#E53935", linestyle="--", linewidth=1.5,
                label=f"Threshold h = {h_line:.2f}")
    ax2.fill_between(idx, 0, cusum_pos, alpha=0.08, color="#43A047")
    ax2.fill_between(idx, 0, cusum_neg, alpha=0.08, color="#FB8C00")
    ax2.set_xlabel(xlabel, fontsize=11)
    ax2.set_ylabel(ylabel_bot, fontsize=11)
    ax2.legend(loc="upper left", fontsize=9)
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_title("CUSUM Statistics (C+ and C−)", fontsize=11)

    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig


# ---------------------------------------------------------------------------
# Plotly Interactive Chart
# ---------------------------------------------------------------------------

def plot_cusum_plotly(
    data: Union[pd.Series, np.ndarray, list],
    cusum_pos: np.ndarray,
    cusum_neg: np.ndarray,
    signals: np.ndarray,
    title: str = "CUSUM Control Chart",
    xlabel: str = "Index",
    threshold: float = 5.0,
    index: Optional[Union[pd.Index, np.ndarray, list]] = None,
) -> go.Figure:
    """
    Create an interactive two-panel CUSUM chart using Plotly.

    Parameters
    ----------
    data : array-like
        Original data series.
    cusum_pos : np.ndarray
        Upper CUSUM from cusum_detect.
    cusum_neg : np.ndarray
        Lower CUSUM from cusum_detect.
    signals : np.ndarray of bool
        Signal indicators from cusum_detect.
    title : str
        Chart title.
    xlabel : str
        X-axis label.
    threshold : float
        Threshold value (used to draw horizontal reference line).
    index : array-like, optional
        Custom x-axis values (e.g., datetime index). Defaults to integer range.

    Returns
    -------
    plotly.graph_objects.Figure

    Examples
    --------
    >>> fig = plot_cusum_plotly(df["temperature"], c_pos, c_neg, sigs,
    ...                         title="Temp CUSUM", index=df.index)
    >>> fig.show()
    """
    data = np.asarray(data, dtype=float)
    x = index if index is not None else np.arange(len(data))
    sigma = np.nanstd(data, ddof=1)
    h_line = threshold * sigma
    signal_idx = np.where(signals)[0]

    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        subplot_titles=("Raw Data with CUSUM Signals", "CUSUM+ and CUSUM− Statistics"),
        vertical_spacing=0.10,
    )

    # Raw data
    fig.add_trace(
        go.Scatter(x=list(x), y=data, mode="lines", name="Data",
                   line=dict(color="#2196F3", width=1.5)),
        row=1, col=1
    )
    if len(signal_idx):
        fig.add_trace(
            go.Scatter(
                x=[x[i] for i in signal_idx],
                y=data[signal_idx],
                mode="markers",
                name=f"Signals ({len(signal_idx)})",
                marker=dict(color="#E53935", size=7, symbol="x"),
            ),
            row=1, col=1
        )

    # CUSUM statistics
    fig.add_trace(
        go.Scatter(x=list(x), y=cusum_pos, mode="lines", name="CUSUM+",
                   line=dict(color="#43A047", width=1.5)),
        row=2, col=1
    )
    fig.add_trace(
        go.Scatter(x=list(x), y=cusum_neg, mode="lines", name="CUSUM−",
                   line=dict(color="#FB8C00", width=1.5)),
        row=2, col=1
    )
    fig.add_hline(
        y=h_line, line_dash="dash", line_color="#E53935",
        annotation_text=f"h = {h_line:.2f}",
        annotation_position="bottom right",
        row=2, col=1
    )

    fig.update_layout(
        title=dict(text=title, font=dict(size=16)),
        xaxis2_title=xlabel,
        height=600,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        template="plotly_white",
    )

    return fig


# ---------------------------------------------------------------------------
# Dual-Series Comparison Chart
# ---------------------------------------------------------------------------

def plot_cusum_dual(
    data1: Union[pd.Series, np.ndarray, list],
    data2: Union[pd.Series, np.ndarray, list],
    label1: str = "Series 1",
    label2: str = "Series 2",
    threshold: float = 5.0,
    drift: float = 0.5,
    title: str = "CUSUM Comparison",
    figsize: Tuple[int, int] = (16, 6),
) -> plt.Figure:
    """
    Compare CUSUM results for two different series side-by-side.

    Useful for comparing CUSUM behaviour across two datasets or two
    columns from the same dataset.

    Parameters
    ----------
    data1 : array-like
        First data series.
    data2 : array-like
        Second data series.
    label1 : str
        Legend label for first series.
    label2 : str
        Legend label for second series.
    threshold : float
        CUSUM threshold (same applied to both).
    drift : float
        CUSUM drift/allowance (same applied to both).
    title : str
        Overall figure title.
    figsize : tuple
        Figure size in inches.

    Returns
    -------
    matplotlib.figure.Figure

    Examples
    --------
    >>> fig = plot_cusum_dual(df["CO"], df["NO2"],
    ...                       label1="CO", label2="NO2",
    ...                       title="Air Quality: CO vs NO2 CUSUM")
    >>> plt.show()
    """
    fig, axes = plt.subplots(1, 2, figsize=figsize)
    fig.suptitle(title, fontsize=14, fontweight="bold")

    for ax, series, label in zip(axes, [data1, data2], [label1, label2]):
        arr = np.asarray(series, dtype=float)
        sigs, c_pos, c_neg = cusum_detect(arr, threshold=threshold, drift=drift)
        sigma = np.nanstd(arr, ddof=1)
        h_line = threshold * sigma
        idx = np.arange(len(arr))
        signal_idx = np.where(sigs)[0]

        ax.plot(idx, c_pos, color="#43A047", label="CUSUM+", linewidth=1.2)
        ax.plot(idx, c_neg, color="#FB8C00", label="CUSUM−", linewidth=1.2)
        ax.axhline(h_line, color="#E53935", linestyle="--",
                   label=f"Threshold h={h_line:.1f}")
        if len(signal_idx):
            ax.axvline(signal_idx[0], color="purple", linestyle=":",
                       label=f"1st signal @ {signal_idx[0]}")
        ax.set_title(f"{label}  |  {len(signal_idx)} signals", fontsize=11)
        ax.set_xlabel("Index")
        ax.set_ylabel("CUSUM Statistic")
        ax.legend(fontsize=8)
        ax.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    return fig
