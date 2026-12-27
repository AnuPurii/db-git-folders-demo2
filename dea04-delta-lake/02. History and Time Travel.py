-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## History and Time travel
-- MAGIC 1. Query Delta Lake table History
-- MAGIC 2. Query previous versions of Data
-- MAGIC 3. Query Data from a specific Time
-- MAGIC 4. Restore data to Specific Version

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Query Delta Lake table History

-- COMMAND ----------

describe  history demo.delta_lake.companies

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Query Data from a specific Version & time

-- COMMAND ----------

-- MAGIC %python
-- MAGIC select * from demo.delta_lake.companies VERSION AS OF 1
-- MAGIC select * from demo.delta_lake.companies Timestamp AS OF '2022-01-01 00:00:00'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Restore data in a table to Specific Version

-- COMMAND ----------

-- MAGIC %python
-- MAGIC RESTORE TABLE demo.delta_lake.companies VERSION AS OF 1

-- COMMAND ----------

select  * from demo.delta_lake.companies

-- COMMAND ----------

-- MAGIC %python
-- MAGIC desc history demo.delta_lake.companies

-- COMMAND ----------

-- MAGIC %md
-- MAGIC