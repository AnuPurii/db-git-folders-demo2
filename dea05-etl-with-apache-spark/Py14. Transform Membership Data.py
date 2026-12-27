# Databricks notebook source
df=spark.table("gizmobox.bronze.py_memberships")
display(df)

# COMMAND ----------

from pyspark.sql import functions as F
df=(
     df
     .select(
         F.regexp_extract(path, '.*/([0-9]+)\\.png$', 1).alias("customer_id"), 
        F.col("content").alias("Memebership_card")# renaming in Pyspark
     )


)

# COMMAND ----------

df.wiriteTo.("gizmobox.silver.py_membership").createorReplace()