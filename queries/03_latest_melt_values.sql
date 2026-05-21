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
ORDER BY k.karat;