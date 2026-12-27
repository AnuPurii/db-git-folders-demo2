# Databricks notebook source
# MAGIC %md
# MAGIC ## **Extract data from Orders JSON file**
# MAGIC 1. Query Orders file using JSON format
# MAGIC 2. Query JSON file using TEXT format
# MAGIC 3. Create Orders View in Bronze Schema

# COMMAND ----------

# MAGIC %md
# MAGIC ## Query Orders file using JSON Format

# COMMAND ----------

df=spark.read.format("json").load("/Volumes/gizmobox/landing/operational_data/orders/")
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Query Orders using TEXT file format

# COMMAND ----------

df=spark.read.text("/Volumes/gizmobox/landing/operational_data/orders/")
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create Orders View in Bronze schema for text format file

# COMMAND ----------

#V2-Dataframe Reader API
df.writeTo('gizmobox.bronze.py_orders').createOrReplace()
spark.table("gizmobox.bronze.py_orders").display()
##V1 version
#df.write.format("delta").saveAsTable('gizmobox.bronze.py_orders')