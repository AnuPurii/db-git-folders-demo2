# Databricks notebook source
# MAGIC %md
# MAGIC Transform Refunds data
# MAGIC 1. extract specific portions of the string from refund_reason using split()
# MAGIC 2. extract specific portion of the string from refund_reason using regexp_extract()
# MAGIC 3. extract date & time from refund_timestamp
# MAGIC 4. write transformed data to the silver schema

# COMMAND ----------

df=spark.table("gizmobox.bronze.py_refunds")
display(df)

# COMMAND ----------

from pyspark.sql import functions as F
df= (df
     .select(
         "refund_id",
         "payment_id",
         (F.date_format("refund_timestamp", "yyyy-MM-dd")).cast('date').alias("refund_date"),
         F.date_format("refund_timestamp", "HH:mm:ss").alias("refund_timestamp"),
         F.split("refund_reason", ":")[0].alias("refund_reason"),
         F.split("refund_reason", ":")[1].alias("refund_source")



)
display(df)

# COMMAND ----------

#using regexp
df= (df
     .select(
         "refund_id",
         "payment_id",
         (F.date_format("refund_timestamp", "yyyy-MM-dd")).cast('date').alias("refund_date"),
         F.date_format("refund_timestamp", "HH:mm:ss").alias("refund_timestamp"),
         F.regexp_extract("refund_reason", "^([^:]+):",1).alias("refund_reason"),
         F.regexp_extract("refund_reason", "^([^:]+:(.*)$",1).alias("refund_source")
)


)
display(df)

# COMMAND ----------

df= df.writeTo("gizmobox.silver.py_refunds").createorReplace()