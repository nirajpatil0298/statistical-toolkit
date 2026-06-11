# 📂 Datasets

All datasets used in `statistical-toolkit` are **publicly available** and free to download.  
This file documents each dataset, where to get it, and how to place it for notebooks to find.

---

## Directory Layout

Place downloaded files here:

```
datasets/
├── README.md                    ← This file
├── AirQualityUCI.csv            ← Air Quality (UCI)
├── train_FD001.txt              ← NASA CMAPSS FD001
├── test_FD001.txt               ← NASA CMAPSS FD001 (test)
├── RUL_FD001.txt                ← NASA CMAPSS FD001 (RUL labels)
└── superstore_sales.csv         ← Superstore Sales (Kaggle)
```

Stock and weather data are fetched at runtime via APIs (no file needed).

---

## Dataset Details

### 1. Air Quality (UCI)
| | |
|---|---|
| **URL** | https://archive.ics.uci.edu/dataset/360/air+quality |
| **File** | `AirQualityUCI.csv` (or `.xlsx`) |
| **Size** | ~488 KB |
| **Used in** | Notebooks 01, 02, 05 |
| **Notes** | Semicolon-delimited; decimal comma; -200 encodes missing values |

Download the zip, extract, and place `AirQualityUCI.csv` in this folder.

---

### 2. Tesla / Apple Stock (Yahoo Finance)
| | |
|---|---|
| **API** | `yfinance` Python library |
| **Tickers** | TSLA, AAPL |
| **Fetched automatically** | Yes — `yf.download('TSLA', ...)` in notebook |
| **Used in** | Notebooks 01, 03, 10 |
| **Notes** | No file needed; requires internet connection |

---

### 3. NASA Turbofan Engine Degradation (CMAPSS FD001)
| | |
|---|---|
| **URL** | https://www.kaggle.com/datasets/behrad3d/nasa-cmaps |
| **Files** | `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` |
| **Size** | ~2 MB total |
| **Used in** | Notebooks 01, 07, 08 |
| **Notes** | Space-delimited, no header; column names assigned in notebook |

Requires free Kaggle account. Download the zip, extract the FD001 files here.

---

### 4. Superstore Sales (Kaggle)
| | |
|---|---|
| **URL** | https://www.kaggle.com/datasets/vivek468/superstore-dataset-final |
| **File** | `superstore_sales.csv` (rename if needed) |
| **Size** | ~1 MB |
| **Used in** | Notebooks 06, 07, 09 |
| **Notes** | Standard CSV with sales, category, region, profit columns |

---

### 5. Energy Consumption (UCI — Appliances Energy Prediction)
| | |
|---|---|
| **URL** | https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction |
| **File** | `energydata_complete.csv` |
| **Size** | ~3.3 MB |
| **Used in** | Notebooks 05, 08 |
| **Notes** | 10-minute interval readings; datetime column included |

---

### 6. Weather (Open-Meteo API)
| | |
|---|---|
| **API** | https://open-meteo.com/ |
| **Fetched automatically** | Yes — `requests.get(...)` in notebook |
| **Used in** | Notebooks 03, 10 |
| **Notes** | Free, no API key required; returns JSON with hourly data |

---

### 7. COVID-19 Time Series (Our World in Data)
| | |
|---|---|
| **URL** | https://ourworldindata.org/covid-cases |
| **Direct CSV** | https://covid.ourworldindata.org/data/owid-covid-data.csv |
| **Fetched automatically** | Yes — `pd.read_csv(url)` in notebook |
| **Used in** | Notebook 10 |
| **Notes** | Large file (~85 MB); notebook filters to specific countries |

---

## Quick Setup

```bash
# 1. Create datasets dir (already done if you cloned the repo)
mkdir -p datasets

# 2. Install yfinance for stock data
pip install yfinance

# 3. Download UCI Air Quality manually from:
#    https://archive.ics.uci.edu/dataset/360/air+quality

# 4. Download NASA CMAPSS from Kaggle:
#    https://www.kaggle.com/datasets/behrad3d/nasa-cmaps
```

All notebooks include fallback logic — if a file is not found locally, they either download it automatically or generate a synthetic proxy for demonstration.
