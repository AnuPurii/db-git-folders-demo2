# Databricks notebook source
# MAGIC %md
# MAGIC # Extract dtaa from Customers JSON files
# MAGIC 1. Query single file
# MAGIC 2. Query list of files using wildcard characters
# MAGIC 3. Query Multiple files in a folder
# MAGIC 4. select file metadata. 
# MAGIC 5. Create table in bronze Schema
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ###Query single JSON file

# COMMAND ----------

# MAGIC %fs ls /Volumes/gizmobox/landing/operational_data/customers

# COMMAND ----------

## in order to query data or read data from a file or table, we use Dataframe Reader API

spark.read.format ('json').load('/Volumes/gizmobox/landing/operational_data/customers/customers_2024_10.json').display()

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC
# MAGIC select * from json.`/Volumes/gizmobox/landing/operational_data/customers/customers_2024_10.json`

# COMMAND ----------

# MAGIC %md
# MAGIC ### Extract multiple files

# COMMAND ----------

spark.read.json('/Volumes/gizmobox/landing/operational_data/customers/customers_2024_*.json').display()


# COMMAND ----------

# MAGIC %md
# MAGIC ### Query folder

# COMMAND ----------

## spark.read.json ('/Volumes/gizmobox/landing/operational_data/customers').display()**************Another approach

# COMMAND ----------

df=spark.read.format('json').load('/Volumes/gizmobox/landing/operational_data/customers')
display(df)

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from json.`/Volumes/gizmobox/landing/operational_data/customers`

# COMMAND ----------

# MAGIC %md
# MAGIC ### if want to query data for selective months like 2024-11 and 2025-01

# COMMAND ----------

df_new=df.select("_metadata.file_path","*")
display(df_new)


# COMMAND ----------

df_new.write.format("delta").mode("overwrite").saveAsTable("gizmobox.bronze.py_customers")
spark.table("gizmobox.bronze.py_customers").display()



# COMMAND ----------

##  same thing using Dataframe V2 API
## No, you cannot use spark.writeTo(). The writeTo() method belongs to the DataFrame API, not the SparkSession.
## It must be called on a DataFrame object (e.g., df_new.writeTo()), not on spark.
df_new.writeTo("gizmobox.bronze.py_customers").createOrReplace()