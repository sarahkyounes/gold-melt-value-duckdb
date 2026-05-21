WITH latest_melt_values AS (
    SELECT
        k.karat,
        k.purity_percent,
        g.date AS latest_price_date,
        g.gold_price_usd_per_oz,
        ROUND(
            (g.gold_price_usd_per_oz / 31.1035) * (k.purity_percent / 100),
            2
        ) AS melt_value_per_gram
    FROM karats k
    CROSS JOIN gold_prices g
    WHERE g.date = (SELECT MAX(date) FROM gold_prices)
)

SELECT
    karat,
    purity_percent,
    latest_price_date,
    gold_price_usd_per_oz,
    melt_value_per_gram,
    ROUND(melt_value_per_gram * 0.70, 2) AS payout_70_percent_per_gram,
    ROUND(melt_value_per_gram * 0.80, 2) AS payout_80_percent_per_gram,
    ROUND(melt_value_per_gram * 0.90, 2) AS payout_90_percent_per_gram,
    ROUND(melt_value_per_gram - (melt_value_per_gram * 0.70), 2) AS loss_at_70_percent_per_gram,
    ROUND(melt_value_per_gram - (melt_value_per_gram * 0.80), 2) AS loss_at_80_percent_per_gram,
    ROUND(melt_value_per_gram - (melt_value_per_gram * 0.90), 2) AS loss_at_90_percent_per_gram
FROM latest_melt_values
ORDER BY karat;