# Databricks notebook source

spark.sql("""
CREATE OR REPLACE TABLE mlops.ml.customer_churn_prepared
USING DELTA
AS
SELECT
    customer_id,
    age,
    LOWER(TRIM(city)) AS city,
    CAST(monthly_charges AS DOUBLE) AS monthly_charges,
    tenure_months,
    support_calls,

    CASE
        WHEN tenure_months <= 12 THEN 1
        ELSE 0
    END AS is_new_customer,

    label

FROM mlops.gold.customer_churn_training
""")

print("ML preprocessing completed")