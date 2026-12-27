# Databricks notebook source
# MAGIC %md
# MAGIC ## Extract Data from Memberships - Image Files
# MAGIC 1. Query memberships files  using Binary file Format
# MAGIC 2. create memberships vview in Bronze Schema

# COMMAND ----------

# MAGIC %md
# MAGIC ### Query Memberships data using Binary file format

# COMMAND ----------

# MAGIC %fs ls /Volumes/gizmobox/landing/operational_data/memberships/
# MAGIC

# COMMAND ----------

df=spark.read.format("binaryFile").load("/Volumes/gizmobox/landing/operational_data/memberships/*/*.png")
display(df)

# COMMAND ----------

df.writeTo('gizmobox.bronze.py_memberships').createOrReplace() #V2version- Dataframe Reader API
spark.table("gizmobox.bronze.py_memberships").display()