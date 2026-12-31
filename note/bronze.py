# Databricks notebook source

spark.sql("""
CREATE OR REPLACE TABLE mlops.bronze.customer_churn
USING DELTA
LOCATION 'abfss://bronze265@test62565.dfs.core.windows.net/customer_churn'
AS
SELECT *
FROM postgres_connection_catalog.public.customer_churn
""")

print("Bronze ingestion completed")