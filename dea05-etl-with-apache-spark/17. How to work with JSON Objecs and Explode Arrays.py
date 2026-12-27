-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Transform Orders Data- Explode Arrays
-- MAGIC 1. access elements from JSon Objects
-- MAGIC 2. deduplicate array elements
-- MAGIC 3. explode Arrays
-- MAGIC 4. Write the transformed data to the Silver Layer

-- COMMAND ----------

select * from gizmobox.silver.orders_json

-- COMMAND ----------

select json_value.customer_id, json_value.order_id, json_value.order_date, json_value.order_status, json_value.items
from gizmobox.silver.orders_json


-- COMMAND ----------

--order_id: 29 has duplicate items
--Lets deduplicate the array

select json_value.customer_id, 
json_value.order_id, 
json_value.order_date, 
json_value.order_status, 
array_distinct(json_value.items) as items
from gizmobox.silver.orders_json

-- COMMAND ----------

--if we see details for order_id: 2, there are multiple records which are not duplicate, so we here use, Explore_array function to explore the array
select json_value.customer_id, 
json_value.order_id, 
json_value.order_date, 
json_value.order_status, 
explode(json_value.items) as newItem
from gizmobox.silver.orders_json


-- COMMAND ----------


select customer_id, 
order_id, 
order_date, 
order_status, 
newItem.category,
newItem.details.brand,
newItem.details.color,
newItem.item_id,
newItem.name,
newItem.quantity,
newItem.price
from (
select json_value.customer_id, 
json_value.order_id, 
json_value.order_date, 
json_value.order_status, 
explode(json_value.items) as newItem
from gizmobox.silver.orders_json
)

-- COMMAND ----------

create table if not exists gizmobox.silver.orders
AS
select customer_id, 
order_id, 
order_date, 
order_status, 
newItem.category,
newItem.details.brand,
newItem.details.color,
newItem.item_id,
newItem.name,
newItem.quantity,
newItem.price
from (
select json_value.customer_id, 
json_value.order_id, 
json_value.order_date, 
json_value.order_status, 
explode(json_value.items) as newItem
from gizmobox.silver.orders_json
)

-- COMMAND ----------

select* from gizmobox.silver.orders