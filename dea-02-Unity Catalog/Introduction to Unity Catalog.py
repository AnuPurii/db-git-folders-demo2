# Databricks notebook source
# MAGIC %md
# MAGIC **check whether the Databricks workspace is connected to Unity Catalog Metastore**

# COMMAND ----------

# MAGIC %sql
# MAGIC select current_metastore()