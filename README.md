# 📊 statistical-toolkit

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)
![Notebooks](https://img.shields.io/badge/Notebooks-10-F97316?style=for-the-badge&logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-22C55E?style=for-the-badge)

**A production-grade, domain-agnostic Python library for statistical analysis.**  
Modular functions · Real public datasets · Jupyter notebooks · Clean visualizations

*Built by [Niraj Arun Patil](https://linkedin.com/in/niraj-patil-623128200) — Data Scientist | AI Engineer*

</div>

---

## 🧭 What Is This?

`statistical-toolkit` is a reusable Python library covering 10 core statistical techniques.  
Every technique ships with:

- A **clean Python module** — importable anywhere, no domain coupling
- A **Jupyter notebook** — applied on 3 real public datasets with visualizations and insights
- **Full docstrings** — parameters, return types, and usage examples on every function

The same function that detects anomalies in an air quality sensor works identically on stock prices, engine degradation data, or sales trends — no modification needed. That's the design goal.

---

## 📁 Repository Structure

```
statistical-toolkit/
│
├── README.md
├── requirements.txt
│
├── stats_toolkit/                   ← Core Python library
│   ├── __init__.py
│   ├── cusum.py                     ← CUSUM Control Chart
│   ├── zscore.py                    ← Z-Score Anomaly Detection
│   ├── moving_average.py            ← SMA, WMA, EMA
│   ├── western_electric.py          ← Western Electric SPC Rules
│   ├── ewma.py                      ← EWMA Control Chart
│   ├── chi_square.py                ← Chi-Square Test
│   ├── trimmed_stats.py             ← Trimmed Mean & Std Dev
│   ├── variance_analysis.py         ← Variance & Std Dev Analysis
│   ├── distribution.py              ← Normal, Skewness, Kurtosis, KDE
│   └── time_series.py               ← Decomposition, ACF/PACF, ADF Test
│
├── notebooks/                       ← One notebook per technique
│   ├── 01_cusum_analysis.ipynb
│   ├── 02_zscore_anomaly.ipynb
│   ├── 03_moving_average.ipynb
│   ├── 04_western_electric_rules.ipynb
│   ├── 05_ewma.ipynb
│   ├── 06_chi_square_test.ipynb
│   ├── 07_trimmed_stats.ipynb
│   ├── 08_variance_analysis.ipynb
│   ├── 09_distribution_techniques.ipynb
│   └── 10_time_series_analysis.ipynb
│
└── datasets/
    └── README.md                    ← All dataset sources and download links
```

---

## 🧰 Techniques Covered

| # | Technique | Module | What It Detects |
|---|-----------|--------|-----------------|
| 1 | **CUSUM Control Chart** | `cusum.py` | Sustained mean shifts over time |
| 2 | **Z-Score Anomaly Detection** | `zscore.py` | Single-point outliers |
| 3 | **Moving Average** (SMA / WMA / EMA) | `moving_average.py` | Trends and smoothed signals |
| 4 | **Western Electric Rules** | `western_electric.py` | SPC rule violations (8 rules) |
| 5 | **EWMA Control Chart** | `ewma.py` | Small shifts with exponential weighting |
| 6 | **Chi-Square Test** | `chi_square.py` | Association between categorical variables |
| 7 | **Trimmed Mean & Trimmed Std Dev** | `trimmed_stats.py` | Robust central tendency (outlier-resistant) |
| 8 | **Variance & Std Dev Analysis** | `variance_analysis.py` | Spread, stability, and process variability |
| 9 | **Distribution Techniques** | `distribution.py` | Normality, skewness, kurtosis, KDE |
| 10 | **Time Series Techniques** | `time_series.py` | Decomposition, stationarity, ACF/PACF, ADF |

---

## 📦 Datasets Used

| Dataset | Source | Notebooks |
|---------|--------|-----------|
| **Air Quality** (UCI) | [UCI ML Repository](https://archive.ics.uci.edu/dataset/360/air+quality) | 01, 02, 05 |
| **Tesla / Apple Stock** | [Yahoo Finance via yfinance](https://pypi.org/project/yfinance/) | 01, 03, 10 |
| **NASA Turbofan Engine** (CMAPSS FD001) | [Kaggle](https://www.kaggle.com/datasets/behrad3d/nasa-cmaps) | 01, 07, 08 |
| **Superstore Sales** | [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) | 06, 07, 09 |
| **Appliances Energy Prediction** (UCI) | [UCI ML Repository](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction) | 05, 08 |
| **Weather** (Open-Meteo API) | [open-meteo.com](https://open-meteo.com/) | 03, 10 |
| **COVID-19 Time Series** | [Our World in Data](https://ourworldindata.org/covid-cases) | 10 |

All notebooks include fallback logic — if a dataset file is not found locally, the notebook either downloads it automatically or generates a synthetic proxy so the code always runs.

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/nirajpatil0298/statistical-toolkit.git
cd statistical-toolkit
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Import and use any function

```python
from stats_toolkit.cusum import cusum_detect, plot_cusum
import pandas as pd
import numpy as np

# Works on any 1D data — no domain coupling
data = pd.read_csv("your_data.csv")["value"].values

signals, cusum_pos, cusum_neg = cusum_detect(data, threshold=5, drift=0.5)
plot_cusum(data, cusum_pos, cusum_neg, signals, title="My CUSUM Chart")
```

### 4. Open a notebook

```bash
jupyter notebook notebooks/01_cusum_analysis.ipynb
```

---

## 📐 Notebook Template

Every notebook follows the same 8-section structure, making them consistent and easy to navigate:

```
1. Title & Objective          — technique summary, use cases, formula
2. Dataset Description        — source, shape, key columns, why chosen
3. Import Functions           — from stats_toolkit
4. Dataset 1                  → apply → visualize → bullet-point insights
5. Dataset 2                  → apply → visualize → bullet-point insights
6. Dataset 3                  → apply → visualize → bullet-point insights
7. Cross-Dataset Comparison   — how behaviour differs across domains
8. Key Takeaways              — tuning guidelines, limitations, what's next
```

---

## 🛠️ Tech Stack

| Category | Libraries |
|----------|-----------|
| **Core** | `pandas`, `numpy`, `scipy`, `statsmodels` |
| **Visualization** | `matplotlib`, `plotly` |
| **ML Support** | `scikit-learn` |
| **Data Fetching** | `yfinance`, `requests` |
| **Notebooks** | `jupyter`, `ipykernel` |
| **Python** | 3.10+ |

---

## 🔗 Related Work

The statistical methods in this library are grounded in real production systems:

- **CUSUM + Z-Score + Western Electric Rules** — applied to real-time IoT telemetry for 200,000+ commercial vehicles at VE Commercial Vehicles Ltd for anomaly detection and fleet efficiency monitoring.
- **EWMA + Variance Analysis** — used for engine sensor drift detection in predictive maintenance systems, delivering 24–48 hour advance failure alerts.
- **LLM + Statistical Signals** — CUSUM-based shift detection feeds directly into a hybrid ML+LLM proactive issue detection system that reduced vehicle issue identification cycles from ~320 days to ~160 days.

This repo extracts those methods into a clean, reusable, domain-agnostic library.

---

## 📄 License

MIT License — free to use, modify, and distribute with attribution.

---

## 🙋 Author

**Niraj Arun Patil**  
Data Scientist | AI Engineer · 4+ years in commercial vehicle telematics, IoT analytics, and production AI systems

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/niraj-patil-623128200)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/nirajpatil0298)
[![Email](https://img.shields.io/badge/Email-EA4335?style=flat&logo=gmail&logoColor=white)](mailto:nickpatil0298@gmail.com)
