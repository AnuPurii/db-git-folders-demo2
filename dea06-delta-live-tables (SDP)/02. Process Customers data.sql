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

create or refresh streaming table silver_customers_clean(
constraint valid_customer_id expect(customer_id is not null) on violation fail update,
constraint valid_customer_name expect(customer_name is not null) on violation drop row,
constraint valid_telephone expect(length (telephone)>=10),
constraint valid_email expect(email is not null),
constraint valid_date_of_birth expect(date_of_birth>'1920-01-01')

)
comment 'Cleaned customers data'
tblproperties('quality'='silver')
as 
select customer_id,
       customer_name,
       Cast(date_of_birth As DATE) as date_of_birth,
       telephone,
       email,
      CAST(created_date as DATE) as created_date
from stream(live.bronze_customers) -- it means bronze_customers is a streaming source which gets us the incremental data. if you don't use Stream, it will load all the data from bronze_customers instead of incremental load


-- COMMAND ----------

-- MAGIC %md
-- MAGIC ![image_1798412207156.png](./image_1798412207156.png "image_1798412207156.png")

-- COMMAND ----------

-- MAGIC %md
-- MAGIC apply changes to silver_Customers table

-- COMMAND ----------

create or refresh streaming table silver_customers
comment'Scd type 1 customers data'
tblproperties('quality'='silver');



-- COMMAND ----------

apply changes into live.silver_customers
from stream(live.silver_customers_clean)
keys(customer_id)
sequence by(created_date)-- it must be a column which can be used for order by
stored as scd type 1 -- optional for type 1 as it is default


-- COMMAND ----------

-- MAGIC %md
-- MAGIC ![image_1798416060559.png](./image_1798416060559.png "image_1798416060559.png")

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ![image_1798416131700.png](./image_1798416131700.png "image_1798416131700.png")