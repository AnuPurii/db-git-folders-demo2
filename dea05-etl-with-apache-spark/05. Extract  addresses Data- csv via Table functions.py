-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Extract data from addreses file
-- MAGIC 1. demonstrate limitations of csv file format in SELECT statement
-- MAGIC 2. use read_file() to overcome the limitation
-- MAGIC 3. Create Address view in Bronze schema

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Demonstrate Limitations of CSV file format in SELECT statement

-- COMMAND ----------

select * from csv.`/Volumes/gizmobox/landing/operational_data/addresses/`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Use read_file() to overcome the Limitation

-- COMMAND ----------

select * from read_files('/Volumes/gizmobox/landing/operational_data/addresses/',
  format => 'csv', 
  header =>True,
  delimiter =>'\t');

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Create view in Bronze schema

-- COMMAND ----------

create or replace view gizmobox.bronze.v_address as
select * from read_files('/Volumes/gizmobox/landing/operational_data/addresses/',
  format => 'csv', 
  header =>True,
  delimiter =>'\t');

-- COMMAND ----------

select * from gizmobox.bronze.v_address