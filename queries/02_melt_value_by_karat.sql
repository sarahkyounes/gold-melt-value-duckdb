SELECT
    g.date,
    k.karat,
    k.purity_percent,
    ROUND(
        (g.gold_price_usd_per_oz / 31.1035) * (k.purity_percent / 100),
        2
    ) AS melt_value_per_gram
FROM gold_prices g
CROSS JOIN karats k
ORDER BY g.date DESC, k.karat;