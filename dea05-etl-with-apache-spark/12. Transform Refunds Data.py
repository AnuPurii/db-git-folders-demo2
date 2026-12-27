-- Databricks notebook source
-- MAGIC %md
-- MAGIC Transform Refunds data
-- MAGIC 1. extract specific portions of the string from refund_reason using split()
-- MAGIC 2. extract specific portion of the string from refund_reason using regexp_extract()
-- MAGIC 3. extract date & time from refund_timestamp
-- MAGIC 4. write transformed data to the silver schema

-- COMMAND ----------

select *
from gizmobox.bronze.v_refunds

-- COMMAND ----------

select refund_id,
payment_id, 
Cast(date_format(refund_timestamp, 'yyyy-MM-dd')AS timestamp) as refund_date,
Cast(date_format(refund_timestamp, 'HH:mm:ss')AS timestamp) as refund_time,
split(refund_reason, ':')[0] as reason,
split(refund_reason, ':')[1] as Source
from gizmobox.bronze.v_refunds

-- COMMAND ----------

select refund_id,
payment_id, 
Cast(date_format(refund_timestamp, 'yyyy-MM-dd')AS Date) as refund_date,
date_format(refund_timestamp, 'HH:mm:ss')as refund_time,
--split(refund_reason, ':')[0] as reason,
regexp_extract(refund_reason, '^([^:]+):', 1) as reason,
--regexp_extract(refund_reason, '([a-zA-Z]+)', 1) as reason,###### this si also correct
regexp_extract(refund_reason, '^[^:]+:(.*)$', 1) as Source
--split(refund_reason, ':')[1] as Source
from gizmobox.bronze.v_refunds

-- COMMAND ----------

create table gizmobox.silver.refunds as
select refund_id,
payment_id, 
Cast(date_format(refund_timestamp, 'yyyy-MM-dd')AS Date) as refund_date,
date_format(refund_timestamp, 'HH:mm:ss')as refund_time,
--split(refund_reason, ':')[0] as reason,
regexp_extract(refund_reason, '^([^:]+):', 1) as reason,
--regexp_extract(refund_reason, '([a-zA-Z]+)', 1) as reason,###### this si also correct
regexp_extract(refund_reason, '^[^:]+:(.*)$', 1) as Source
--split(refund_reason, ':')[1] as Source
from gizmobox.bronze.v_refunds

-- COMMAND ----------

select* from gizmobox.silver.refunds