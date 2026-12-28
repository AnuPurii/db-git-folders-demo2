# Databricks notebook source
# MAGIC %md
# MAGIC # Extract data from addreses file
# MAGIC 1. read all the Address files
# MAGIC 2. create address tbale in Bronze layer
# MAGIC

# COMMAND ----------

df=(spark.read.format("csv")
        .option("header", "true")
        .option("inferSchema", "true")
.option("delimiter", "\t")
.load("/Volumes/gizmobox/landing/operational_data/addresses/"))
display(df)

# COMMAND ----------

df.writeTo("gizmobox.bronze.py_Adderess").createOrReplace()
spark.table("gizmobox.bronze.py_Adderess").display()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create view in Bronze schema