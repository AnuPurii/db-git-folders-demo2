# Databricks notebook source
# MAGIC %md
# MAGIC # Transform Payments Data

# COMMAND ----------

# MAGIC %md
# MAGIC 1. Extract Date & time from payment_timestamp and create new columns payment_date and payment_time
# MAGIC 2. Map payment_status to contain descriptive values (1-Success2-Pending, 3-Cancelled, 4-Failed)
# MAGIC 3. Write transformed data to the Silver Schema

# COMMAND ----------

df=spark.table('gizmobox.bronze.py_payments')
display(df)

# COMMAND ----------

# Extract date and time
from pyspark.sql import functions as F
df= (
    df
    .select(
        "payment_id", 
        "order_id", 
        (F.date_format("payment_Timestamp", "yyyy-MM-dd")).cast('date').alias("payment_date"), 
        F.date_format("payment_Timestamp", "HH:mm:ss").alias("payment_time"), 
        "Payment_status", 
        "Payment_method"
       )
)
display(df)


# COMMAND ----------


df= (
    df
    .select(
        "payment_id", 
        "order_id", 
        "payment_date", 
        "payment_time", 
        F.when(df.payment_status == 1,'Success')
        .when(df.payment_status==2,'Pending')
        .when(df.payment_status==3,'Refunded')
        .when(df.payment_status==4,'Failed')
        .alias("Payment_status"), 
        "Payment_method"
       )
)
display(df)


# COMMAND ----------

df=df.writeTo('gizmobox.silver.py_payments').createOrReplace()
display(df)

# COMMAND ----------

spark.table('gizmobox.silver.py_payments').display()