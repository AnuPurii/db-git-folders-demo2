-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## **Extract data from Orders JSON file**
-- MAGIC 1. Query Orders file using JSON format
-- MAGIC 2. Query JSON file using TEXT format
-- MAGIC 3. Create Orders View in Bronze Schema

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Query Orders file using JSON Format

-- COMMAND ----------

select * from json.`/Volumes/gizmobox/landing/operational_data/orders/`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Query Orders using TEXT file format

-- COMMAND ----------

select * from text.`/Volumes/gizmobox/landing/operational_data/orders/`

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Create Orders View in Bronze schema for text format file

-- COMMAND ----------

create or replace view gizmobox.bronze.v_orders
as select * from text.`/Volumes/gizmobox/landing/operational_data/orders/`;
select * from gizmobox.bronze.v_orders
