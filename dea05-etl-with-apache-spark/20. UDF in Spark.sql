-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## User Defined Functions in Spark
-- MAGIC - UDF in Spark are custom functions created by users to extend the capabilities of Spark SQL and Pyspark
-- MAGIC - UDFs allow us to perform calculations or transformations to apply business logic that are not possible with built-in functions
-- MAGIC - you define the functions once and use it across multiple queries
-- MAGIC - SQL UDFs are recommended over Python UDFs due to better Optimization

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Syntax
-- MAGIC **CREATE FUNCTION** <CATALOG_NAME.SCHEMA_NAME.UDF_NAME>(P1, data_type)   
-- MAGIC **RETURNS** return_type        
-- MAGIC **Return**  expression

-- COMMAND ----------

--Write a function to concate first and last name
create or replace function gizmobox.default.get_full_name(first_name string, last_name string) 
returns string
return concat(initcap(first_name), '', initcap(last_name))

-- COMMAND ----------

select gizmobox.default.get_full_name('John ', 'Doe')

-- COMMAND ----------

select payment_id, order_id, 
--payment_timestamp,
CAST(date_format(payment_timestamp,"yyyy-MM-dd") AS date) as Payment_date,
date_format(payment_timestamp,"HH:mm:ss") as Payment_time,
Case payment_status
when 1 then 'Success'
when 2 then 'Pending'
when 3 then 'Refund'
when 4 then 'Failed'
end as Payment_status,
payment_method
from gizmobox.bronze.payments

-- COMMAND ----------

create or replace function gizmobox.default.get_Payment_status(payment_status int) 
returns string
return
Case payment_status
when 1 then 'Success'
when 2 then 'Pending'
when 3 then 'Refund'
when 4 then 'Failed'
end;



-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Let us take an expample from payment

-- COMMAND ----------

select payment_id, order_id, 
--payment_timestamp,
CAST(date_format(payment_timestamp,"yyyy-MM-dd") AS date) as Payment_date,
date_format(payment_timestamp,"HH:mm:ss") as Payment_time,
gizmobox.default.get_Payment_status(payment_status) as Payment_Status,
payment_method
from gizmobox.bronze.payments