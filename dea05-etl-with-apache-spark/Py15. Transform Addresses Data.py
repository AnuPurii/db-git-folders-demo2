# Databricks notebook source
df=spark.table("gizmobox.bronze.py_adderess")
display(df)

# COMMAND ----------

from pyspark.sql import functions as F
df=(
    df
    .groupby("customer_id")
    .pivot("address_type",['billing','shipping'])
    .agg(
        F.max("address_line_1").alias("address_line_1"),
        F.max("city").alias("city"),
        F.max("state").alias("state"),
        F.max("postcode").alias("postcode")
        )
)
display(df)


# COMMAND ----------

df.writeTo("gizmobox.silver.py_address")
display(df)