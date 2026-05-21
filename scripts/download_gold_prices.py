import pandas as pd
from pathlib import Path

DATAHUB_GOLD_CSV_URL = "https://datahub.io/core/gold-prices/_r/-/data/monthly-processed.csv"

def main():
    Path("data").mkdir(exist_ok=True)

    df = pd.read_csv(DATAHUB_GOLD_CSV_URL)

    print("Columns downloaded:")
    print(df.columns.tolist())

    df = df.rename(columns={
        "Date": "date",
        "Price": "gold_price_usd_per_oz"
    })

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["gold_price_usd_per_oz"] = pd.to_numeric(
        df["gold_price_usd_per_oz"],
        errors="coerce"
    )

    df = df.dropna(subset=["date", "gold_price_usd_per_oz"])

    df = df.sort_values("date")

    df.to_csv("data/gold_prices.csv", index=False)

    print()
    print("Saved real historical monthly gold price data to data/gold_prices.csv")
    print()
    print(df.tail())

if __name__ == "__main__":
    main()