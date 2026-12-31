# Databricks notebook source

result = spark.sql("""
SELECT
    COUNT(*) AS total_records,

    COUNT_IF(customer_id IS NULL) AS null_ids,

    COUNT(customer_id) -
    COUNT(DISTINCT customer_id) AS duplicate_ids,

    COUNT_IF(age IS NULL OR age NOT BETWEEN 18 AND 120)
        AS invalid_age,

    COUNT_IF(city IS NULL OR TRIM(city) = '')
        AS invalid_city,

    COUNT_IF(monthly_charges IS NULL OR monthly_charges < 0)
        AS invalid_charges,

    COUNT_IF(tenure_months IS NULL OR tenure_months < 0)
        AS invalid_tenure,

    COUNT_IF(support_calls IS NULL OR support_calls < 0)
        AS invalid_support_calls,

    COUNT_IF(churn IS NULL OR churn NOT IN (0, 1))
        AS invalid_churn,

    COUNT_IF(updated_at IS NULL)
        AS invalid_timestamp

FROM mlops.silver.customer_churn
""")

display(result)

metrics = result.collect()[0].asDict()

errors = {
    key: value
    for key, value in metrics.items()
    if key != "total_records" and value > 0
}

if metrics["total_records"] == 0 or errors:
    raise RuntimeError(f"Data quality failed: {errors}")

print("Data quality checks passed successfully")