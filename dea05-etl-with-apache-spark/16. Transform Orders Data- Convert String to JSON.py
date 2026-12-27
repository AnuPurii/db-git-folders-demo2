-- Databricks notebook source
select * from gizmobox.bronze.v_orders

-- COMMAND ----------

select  regexp_replace(value, '"order_date": (\\d{4}-\\d{2}-\\d{2})', '"order_date":"\$1"') as Fiexed_value , value
from 
gizmobox.bronze.v_orders

-- COMMAND ----------

--creating a temp view so that we can use it in the next step
--drop table if exists gizmobox.bronze.v_orders_fixed
create or replace temp view tv_orders_fixed
as 
select  regexp_replace(value, '"order_date": (\\d{4}-\\d{2}-\\d{2})', '"order_date":"\$1"') as Fiexed_value , value
from 
gizmobox.bronze.v_orders

-- COMMAND ----------

--transform JSON string to JSON object
--**Use: schema_of_json & from_json

--from_json-- converts a column containing a JSON string into a struct with the specified schema.
--schema_of_json-- returns the schema of JSON string.
--from_json(Fiexed_value,schema_of_json(Fiexed_value)) as json
select schema_of_json(Fiexed_value) as schema_of_json
from tv_orders_fixed
--transform JSON string to JSON object
--**Use: schema_of_json & from_json

-- COMMAND ----------

select from_json(fiexed_value,
'STRUCT<customer_id: BIGINT, items: ARRAY<STRUCT<category: STRING, details: STRUCT<brand: STRING, color: STRING>, item_id: BIGINT, name: STRING, price: BIGINT, quantity: BIGINT>>, order_date: STRING, order_id: BIGINT, order_status: STRING, payment_method: STRING, total_amount: BIGINT, transaction_timestamp: STRING>') as json_Value, fiexed_value
from tv_orders_fixed


-- COMMAND ----------

create table if not exists gizmobox.silver.orders_json
as select from_json (fiexed_value,
'STRUCT<customer_id: BIGINT, items: ARRAY<STRUCT<category: STRING, details: STRUCT<brand: STRING, color: STRING>, item_id: BIGINT, name: STRING, price: BIGINT, quantity: BIGINT>>, order_date: STRING, order_id: BIGINT, order_status: STRING, payment_method: STRING, total_amount: BIGINT, transaction_timestamp: STRING>') as json_Value
from tv_orders_fixed

-- COMMAND ----------

select * from gizmobox.silver.orders_json