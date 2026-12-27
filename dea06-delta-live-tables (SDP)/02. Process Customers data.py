-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## process the Customers data
-- MAGIC 1. ingest the data into the lakehouse - bronze_customers
-- MAGIC 2. perform data quality checks and transform the data required - silver_customers_clean
-- MAGIC 3. apply changes to the Customers data- silver_customers

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## ingest the data into the data lakehouse: bronze_customers

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ![image_1798155102167.png](./image_1798155102167.png "image_1798155102167.png")

-- COMMAND ----------

create or refresh streaming table bronze_customers
comment 'Raw customers data ingested from the source system operational_data'
tblproperties('quality'='bronze')
as select *, current_timestamp() as ingestion_time,
_metadata.file_path as input_file_path
from stream cloud_files('/Volumes/circuitbox/landing/operational_data/customer/','json',
map('cloudfiles.infercolumnTypes', 'true')
)

-- COMMAND ----------

select * from bronze_customers

-- COMMAND ----------

-- MAGIC %md
-- MAGIC