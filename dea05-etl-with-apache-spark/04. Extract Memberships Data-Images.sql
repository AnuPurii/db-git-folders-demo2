-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Extract Data from Memberships - Image Files
-- MAGIC 1. Query memberships files  using Binary file Format
-- MAGIC 2. create memberships vview in Bronze Schema

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Query Memberships data using Binary file format

-- COMMAND ----------

-- MAGIC %fs ls /Volumes/gizmobox/landing/operational_data/memberships/
-- MAGIC

-- COMMAND ----------

--but these above are folders, we need to access the files:
select * from binaryFile.`/Volumes/gizmobox/landing/operational_data/memberships/*/*.png`


-- COMMAND ----------

create or replace view gizmobox.bronze.v_memberships
as
select * from binaryFile.`/Volumes/gizmobox/landing/operational_data/memberships/*/*.png`


-- COMMAND ----------

select * from gizmobox.bronze.v_memberships