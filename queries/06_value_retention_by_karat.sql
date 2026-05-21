SELECT
    karat,
    purity_percent,
    ROUND((purity_percent / 99.9) * 100, 2) AS value_retention_vs_24k_percent
FROM karats
ORDER BY value_retention_vs_24k_percent DESC;