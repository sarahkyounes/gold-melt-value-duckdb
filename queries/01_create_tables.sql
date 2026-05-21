CREATE OR REPLACE TABLE gold_prices AS
SELECT
    CAST(date AS DATE) AS date,
    CAST(gold_price_usd_per_oz AS DOUBLE) AS gold_price_usd_per_oz
FROM read_csv_auto('data/gold_prices.csv');

CREATE OR REPLACE TABLE karats AS
SELECT
    CAST(karat AS INTEGER) AS karat,
    CAST(purity_percent AS DOUBLE) AS purity_percent
FROM read_csv_auto('data/karats.csv');