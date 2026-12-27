# Databricks notebook source
# MAGIC %md
# MAGIC ## Monthly Order Summary
# MAGIC 1. total orders
# MAGIC 2. total items brought
# MAGIC 3. total amount spent

# COMMAND ----------

df=spark.table("gizmobox.silver.orders")
display(df)

# COMMAND ----------

from pyspark.sql import functions as F
df=(
    df.withColumn("order_month",F.date_format("order_date", "yyyy-MM"))
    .groupby("customer_id","order_month")
    .agg(
        F.countDistinct('order_id').alias('total_orders'),
        F.sum('quantity').alias('total_items'),
        F.sum(F.col("price")*F.col("quantity")).alias("totalAmount")                       )                        
                                

    )
display(df)