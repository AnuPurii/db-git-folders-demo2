# Databricks notebook source
# MAGIC %md
# MAGIC ## Extract Data using Pyspark
# MAGIC 1. Run SQL commands using Python- sparl.sql ()
# MAGIC 2. Spark Dataframe reader API
# MAGIC 3. Read tables using spark.table()
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### Run SQL commands using Python- spark.sql()

# COMMAND ----------

spark.sql('Select * from json.`/Volumes/gizmobox/landing/operational_data/customers`')

# COMMAND ----------

df= spark.sql('Select * from json.`/Volumes/gizmobox/landing/operational_data/customers`')
display(df)

# COMMAND ----------

df= spark.sql(''' create or replace temp view tvt_customer 
              as
              Select * from json.`/Volumes/gizmobox/landing/operational_data/customers`
              ''')

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from tvt_customer

# COMMAND ----------

# MAGIC %md
# MAGIC ### Spark Dataframe Reader API- Pyspark

# COMMAND ----------

spark.read.format('json').load('/Volumes/gizmobox/landing/operational_data/customers')

# COMMAND ----------

df=spark.read.format('json').load('/Volumes/gizmobox/landing/operational_data/customers')
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### spark.table()

# COMMAND ----------

df=spark.table('gizmobox.bronze.v_customers')
display(df)