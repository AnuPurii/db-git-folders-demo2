-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Extract dtaa from Customers JSON files
-- MAGIC 1. Query single file
-- MAGIC 2. Query Multiple files
-- MAGIC 3. Query folder

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ###Query single JSON file

-- COMMAND ----------

-- MAGIC %fs ls /Volumes/gizmobox/landing/operational_data/customers

-- COMMAND ----------

select * from json.`/Volumes/gizmobox/landing/operational_data/customers/customers_2024_10.json`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Extract multiple files

-- COMMAND ----------

select * from json.`dbfs:/Volumes/gizmobox/landing/operational_data/customers/customers_2024_*.json`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Query folder

-- COMMAND ----------

select * from json.`/Volumes/gizmobox/landing/operational_data/customers`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### if want to query data for selective months like 2024-11 and 2025-01

-- COMMAND ----------

select * from json.`/Volumes/gizmobox/landing/operational_data/customers/customers_2024_10.json`
union all
select * from json.`/Volumes/gizmobox/landing/operational_data/customers/customers_2025_01.json`

-- COMMAND ----------

--adding a file_path() column
select input_file_name() as file_path, _metadata,_metadata.file_path as FilePath, * from json.`/Volumes/gizmobox/landing/operational_data/customers/customers_2024_10.json`



-- COMMAND ----------


--use catalog `gizmobox`;
--use schema `bronze`;

create or replace view gizmobox.bronze.v_customers
as 
select *, _metadata.file_path as file_path from json.`/Volumes/gizmobox/landing/operational_data/customers/`

-- COMMAND ----------

select * from gizmobox.bronze.v_customers

-- COMMAND ----------

-- MAGIC %md
-- MAGIC - **Views**
-- MAGIC - **Temporary View**- as a reference, destroys when a spark session(cluster) is ended
-- MAGIC - **Global Temporary View**- remain available till the spark application(cluster) remains active rather than the spark session

-- COMMAND ----------

--create temporary view tv_customers as select * from gizmobox.bronze.v_customers
-- we dont need catalog and schema to create temp view. 

create or replace temporary view tv_customers as select * from gizmobox.bronze.v_customers;
select * from tv_customers
-- if you detach the notebook from cluster, the temp view is gone and if you re-attach the notebook to a cluster, the temp view is created again. 

-- COMMAND ----------

-- to execute Global temporary view, system schema is used: global_temp

create or replace global temporary view gtv_customers
 as 
select *, _metadata.file_path as file_path from json.`/Volumes/gizmobox/landing/operational_data/customers/`;
select * from global_temp.gtv_customers