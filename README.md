# 📊 statistical-toolkit

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Notebooks](https://img.shields.io/badge/Notebooks-10-orange)

> A **production-grade, reusable statistical analysis library** with modular Python functions and Jupyter notebooks — tested on real public datasets across multiple domains.

Built by [Niraj Arun Patil](https://linkedin.com/in/niraj-patil-623128200) | Data Scientist & AI Engineer

---

## 🎯 What Is This?

`statistical-toolkit` is a domain-agnostic Python library for statistical analysis. Every function is:
- **Modular** — import only what you need
- **Reusable** — works on any dataset without modification
- **Documented** — full docstrings with parameters, returns, and examples
- **Tested** — validated across 2–3 real public datasets per method

Every topic ships with a companion Jupyter notebook that applies the functions on real data and delivers visual insights.

---

## 📁 Repository Structure

```
statistical-toolkit/
│
├── README.md                        ← You are here
├── requirements.txt                 ← All dependencies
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
│   └── time_series.py               ← Decomposition, ACF/PACF, ADF
│
├── notebooks/                       ← Jupyter notebooks (one per topic)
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
    └── README.md                    ← Dataset sources and download links
```

---

## 🧰 Topics Covered

| # | Topic | Module | Notebook |
|---|-------|--------|----------|
| 1 | CUSUM Control Chart | `cusum.py` | `01_cusum_analysis.ipynb` |
| 2 | Z-Score Anomaly Detection | `zscore.py` | `02_zscore_anomaly.ipynb` |
| 3 | Moving Average (SMA/WMA/EMA) | `moving_average.py` | `03_moving_average.ipynb` |
| 4 | Western Electric Rules | `western_electric.py` | `04_western_electric_rules.ipynb` |
| 5 | EWMA Control Chart | `ewma.py` | `05_ewma.ipynb` |
| 6 | Chi-Square Test | `chi_square.py` | `06_chi_square_test.ipynb` |
| 7 | Trimmed Mean & Std Dev | `trimmed_stats.py` | `07_trimmed_stats.ipynb` |
| 8 | Variance & Std Dev Analysis | `variance_analysis.py` | `08_variance_analysis.ipynb` |
| 9 | Distribution Techniques | `distribution.py` | `09_distribution_techniques.ipynb` |
| 10 | Time Series Techniques | `time_series.py` | `10_time_series_analysis.ipynb` |

---

## 📦 Datasets Used

| Dataset | Source | Used In |
|---------|--------|---------|
| Air Quality (UCI) | [UCI ML Repository](https://archive.ics.uci.edu/dataset/360/air+quality) | CUSUM, Z-Score, EWMA |
| Tesla / Apple Stock | [Yahoo Finance via yfinance](https://pypi.org/project/yfinance/) | CUSUM, Moving Average, Time Series |
| NASA Turbofan Engine | [Kaggle CMAPSS](https://www.kaggle.com/datasets/behrad3d/nasa-cmaps) | CUSUM, Predictive Stats |
| Superstore Sales | [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) | Chi-Square, Distribution |
| Energy Consumption (UCI) | [UCI ML Repository](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction) | EWMA, Variance |
| Weather (Open-Meteo) | [Open-Meteo API](https://open-meteo.com/) | Time Series, Moving Average |
| COVID-19 Time Series | [Our World in Data](https://ourworldindata.org/covid-cases) | Time Series, Distribution |

---

## 🚀 Quick Start

### 1. Clone the repo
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
df = pd.read_csv("your_data.csv")

signals, cusum_pos, cusum_neg = cusum_detect(df["value"], threshold=5, drift=0.5)
plot_cusum(df["value"], cusum_pos, cusum_neg, signals, title="My CUSUM Chart")
```

### 4. Run a notebook
```bash
jupyter notebook notebooks/01_cusum_analysis.ipynb
```

---

## 📐 Notebook Structure (Standard Template)

Every notebook follows the same 8-section structure:

1. **Title & Objective** — What technique, why it matters
2. **Dataset Description** — Source, shape, key columns
3. **Import Functions** — From `stats_toolkit`
4. **Dataset 1** — Apply function → Visualization → Bullet-point insights
5. **Dataset 2** — Apply function → Visualization → Bullet-point insights
6. **Dataset 3** — Apply function → Visualization → Bullet-point insights
7. **Cross-Dataset Comparison** — How results differ across domains
8. **Key Takeaways** — Consolidated bullet-point summary

---

## 🛠️ Tech Stack

- **Python** 3.10+
- **Core**: `pandas`, `numpy`, `scipy`, `statsmodels`
- **Visualization**: `matplotlib`, `plotly`
- **Data Sources**: `yfinance`, `requests`
- **ML Support**: `scikit-learn`
- **Notebooks**: `jupyter`

---

## 📄 License

MIT License — free to use, modify, and distribute with attribution.

---

## 🙋 Author

**Niraj Arun Patil** — Data Scientist | AI Engineer  
4+ years in commercial vehicle telematics, IoT analytics, and production AI systems at VE Commercial Vehicles Ltd.

- 🔗 [LinkedIn](https://linkedin.com/in/niraj-patil-623128200)
- 💻 [GitHub](https://github.com/nirajpatil0298)
- 📧 nickpatil0298@gmail.com
