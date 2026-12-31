# Databricks notebook source

spark.sql("""
CREATE OR REPLACE TABLE mlops.silver.customer_churn
USING DELTA
LOCATION 'abfss://silver@test62565.dfs.core.windows.net/customer_churn'
AS
SELECT
    customer_id,
    age,
    TRIM(city) AS city,
    monthly_charges,
    tenure_months,
    support_calls,
    churn,
    updated_at
FROM mlops.bronze.customer_churn
WHERE customer_id IS NOT NULL
    AND age BETWEEN 18 AND 120
    AND monthly_charges >= 0
    AND tenure_months >= 0
    AND support_calls >= 0
    AND churn IN (0, 1)
    AND city IS NOT NULL
    AND TRIM(city) <> ''
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY customer_id
    ORDER BY updated_at DESC
) = 1
""")

print("Silver transformation completed")