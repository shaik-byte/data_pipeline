# Databricks notebook source

spark.sql("""
CREATE OR REPLACE TABLE mlops.gold.customer_churn_training
USING DELTA
LOCATION 'abfss://gold@test62565.dfs.core.windows.net/customer_churn_training'
AS
SELECT
    customer_id,
    age,
    city,
    monthly_charges,
    tenure_months,
    tenure_months / 12.0 AS tenure_years,
    support_calls,
    churn AS label
FROM mlops.silver.customer_churn
""")

print("Gold transformation completed")