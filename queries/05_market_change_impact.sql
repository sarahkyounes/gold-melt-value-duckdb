WITH monthly_values AS (
    SELECT
        g.date,
        k.karat,
        ROUND(
            (g.gold_price_usd_per_oz / 31.1035) * (k.purity_percent / 100),
            2
        ) AS melt_value_per_gram
    FROM gold_prices g
    CROSS JOIN karats k
),

value_changes AS (
    SELECT
        date,
        karat,
        melt_value_per_gram,
        LAG(melt_value_per_gram) OVER (
            PARTITION BY karat
            ORDER BY date
        ) AS previous_period_value
    FROM monthly_values
)

SELECT
    date,
    karat,
    melt_value_per_gram,
    previous_period_value,
    ROUND(melt_value_per_gram - previous_period_value, 2) AS value_change,
    ROUND(
        100.0 * (melt_value_per_gram - previous_period_value) / previous_period_value,
        2
    ) AS value_change_percent
FROM value_changes
WHERE previous_period_value IS NOT NULL
ORDER BY date DESC, karat;