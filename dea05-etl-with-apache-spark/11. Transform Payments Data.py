-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Transform Payments Data

-- COMMAND ----------

-- MAGIC %md
-- MAGIC 1. Extract Date & time from payment_timestamp and create new columns payment_date and payment_time
-- MAGIC 2. Map payment_status to contain descriptive values (1-Success2-Pending, 3-Cancelled, 4-Failed)
-- MAGIC 3. Write transformed data to the Silver Schema

-- COMMAND ----------

select payment_id, order_id, payment_timestamp,payment_status,payment_method
from gizmobox.bronze.payments

-- COMMAND ----------



-- COMMAND ----------

--Extract date and time
select payment_id, order_id, 
--payment_timestamp,
CAST(date_format(payment_timestamp,"yyyy-MM-dd") AS date) as Payment_date,
date_format(payment_timestamp,"HH:mm:ss") as Payment_time,
payment_status,
payment_method
from gizmobox.bronze.payments

-- COMMAND ----------

--Payment Status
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

--ingest data
create table gizmobox.silver.payment
as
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

select* from gizmobox.silver.payment