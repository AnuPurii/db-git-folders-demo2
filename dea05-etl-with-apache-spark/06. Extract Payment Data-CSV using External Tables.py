-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Extract data from Payments file
-- MAGIC 1. List files from Payment folder
-- MAGIC 2. Create External Table
-- MAGIC 3. Demonstrate the effect of Adding, Deleting and Updating files
-- MAGIC 4. Demonstrate the effect of Dropping the table

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### List the files from Payments folder

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### create External Table

-- COMMAND ----------

create table if not exists gizmobox.bronze.payments
(
    payment_id Integer,
    order_id integer,
    payment_Timestamp TIMESTAMP,
    Payment_status integer, Payment_method string


) using csv
options ( header "true", delimeter = ',', inferSchema "true")
location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments'

-- COMMAND ----------

select * from gizmobox.bronze.payments

-- COMMAND ----------

describe extended gizmobox.bronze.payments;
describe table gizmobox.bronze.payments

-- COMMAND ----------

select * from gizmobox.bronze.payments

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Case 1: Deletion- 
-- MAGIC If you delete a file from ADF and again execute the tablle, it will throw an error. 
-- MAGIC It is because the metadata expects that file as well while execution. 
-- MAGIC ### Case 2: Adding/ Updating-
-- MAGIC If you add a file and try to execute the table in Datatbricks, it won,t fetch the records of the new table. 
-- MAGIC
-- MAGIC **In order to get the latest and updated data, we need to REFRESH the table and then execute it. **
-- MAGIC
-- MAGIC _**REFRESH TABLE gizmobox.Bronze.Payments**_

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Drop table gizmobox.bronze.payments- 
-- MAGIC will drop the table from schema but not from the Storage (or where the file exists)

-- COMMAND ----------

