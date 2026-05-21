# Gold Melt Value Analytics with DuckDB

A data analytics project that estimates gold jewelry melt value using live gold spot pricing, historical gold market data, karat purity, and item weight.

## Overview

Gold Melt Value Analytics helps users estimate the fair melt value of gold jewelry before accepting resale offers. The project combines DuckDB, SQL, Python, historical gold price data, a live gold price API, and a Streamlit dashboard.

The main goal is to turn raw market and purity data into a simple decision-support tool for understanding gold value by karat and weight.

## Main Question

How do real gold market prices and karat purity affect melt value per gram and seller payout scenarios?

## Features

- Loads historical gold price data into a DuckDB database
- Uses a live gold spot price API for current dashboard estimates
- Calculates melt value per gram for 10K, 14K, 18K, 21K, 22K, and 24K gold
- Estimates item melt value from user-entered karat and weight
- Shows 70%, 80%, and 90% buyer offer scenarios
- Calculates seller loss below melt value
- Exports SQL analysis results to CSV

## Tools Used

- DuckDB
- SQL
- Python
- pandas
- Streamlit
- requests
- CSV data
- GitHub
- VS Code

## Data Sources

### `gold_prices.csv`

Historical gold price data in USD per troy ounce.

### `karats.csv`

Reference table for gold purity levels.

| Karat | Purity |
|---|---:|
| 10K | 41.7% |
| 14K | 58.3% |
| 18K | 75.0% |
| 21K | 87.5% |
| 22K | 91.7% |
| 24K | 99.9% |

The dashboard uses a live gold spot price API for current melt value estimates. The historical dataset is used for SQL-based trend analysis.

## Core Formula

Gold is priced per troy ounce.

```text
1 troy ounce = 31.1035 grams
```

Melt value per gram:

```text
(gold price per troy ounce / 31.1035) × karat purity
```

Estimated item melt value:

```text
melt value per gram × item weight in grams
```

## SQL Analysis

The SQL queries answer:

- What is the melt value per gram for each karat over time?
- What is the latest historical melt value per gram by karat?
- How much does a seller lose when accepting 70%, 80%, or 90% of melt value?
- How has melt value changed over time?
- Which karat retains the most value compared to 24K?

## Project Structure

```text
gold-melt-value-analytics-duckdb/
│
├── data/
│   ├── gold_prices.csv
│   └── karats.csv
│
├── queries/
│   ├── 01_create_tables.sql
│   ├── 02_melt_value_by_karat.sql
│   ├── 03_latest_melt_values.sql
│   ├── 04_offer_loss_scenarios.sql
│   ├── 05_market_change_impact.sql
│   └── 06_value_retention_by_karat.sql
│
├── outputs/
│   ├── melt_value_by_karat.csv
│   ├── latest_melt_values.csv
│   ├── offer_loss_scenarios.csv
│   ├── market_change_impact.csv
│   └── value_retention_by_karat.csv
│
├── scripts/
│   ├── download_gold_prices.py
│   ├── build_database.py
│   ├── run_query.py
│   └── export_outputs.py
│
├── dashboard/
│   └── app.py
│
├── screenshots/
│   ├── dashboard.png
│   └── query_output.png
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
└── README.md
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Download historical gold price data:

```bash
python scripts/download_gold_prices.py
```

Build the DuckDB database:

```bash
python scripts/build_database.py
```

Run a sample SQL query:

```bash
python scripts/run_query.py
```

Export SQL outputs:

```bash
python scripts/export_outputs.py
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Dashboard Preview

![Dashboard Screenshot](screenshots/dashboard.png)

## Query Output Preview

![Query Output Screenshot](screenshots/query_output.png)
