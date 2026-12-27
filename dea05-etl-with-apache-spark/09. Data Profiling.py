# Databricks notebook source
# MAGIC %md
# MAGIC ## Data profiling in Databricks
# MAGIC 1. profile data using UI
# MAGIC 2. profile data using DBUTILS Package (dbutils.data.summarize method)
# MAGIC 3. Profile data manually 
# MAGIC -    Count
# MAGIC -    Countif
# MAGIC -    Min
# MAGIC -    Max
# MAGIC -    Where clause

# COMMAND ----------

# MAGIC %md
# MAGIC ### Profile data using UI

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from gizmobox.bronze.v_customers

# COMMAND ----------

# MAGIC %md
# MAGIC ### Profile data using dbutils method(dbutils.data.summarize)

# COMMAND ----------

df=spark.table('gizmobox.bronze.v_customers')
dbutils.data.summarize(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Profile data manually

# COMMAND ----------

# MAGIC %md
# MAGIC ### Count()

# COMMAND ----------

# MAGIC %sql
# MAGIC select count(*), count(customer_id), count(email), count(telephone)from gizmobox.bronze.v_customers
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select count(*), count_if(customer_id is null), count_if(email is null), count_if(telephone is null)from gizmobox.bronze.v_customers

# COMMAND ----------

# MAGIC %sql
# MAGIC select count(*), count(customer_id)--, count(email), count(telephone)
# MAGIC from gizmobox.bronze.v_customers
# MAGIC where customer_id is null or email is null or telephone is null;
# MAGIC
# MAGIC select count(*)from gizmobox.bronze.v_customers
# MAGIC where customer_id is null 

# COMMAND ----------

# MAGIC %md
# MAGIC ### check Duplicate records

# COMMAND ----------

# MAGIC %sql
# MAGIC select count(*) as total_customers, 
# MAGIC count(distinct customer_id) as unique_customer_counts
# MAGIC from gizmobox.bronze.v_customers
# MAGIC where customer_id is not null

# COMMAND ----------

df=spark.table('gizmobox.bronze.v_customers')
dbutils.data.summarize(df)