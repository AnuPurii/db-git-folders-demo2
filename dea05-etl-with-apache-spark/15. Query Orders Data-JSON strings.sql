-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Query Orders data as JSON Strings
-- MAGIC 1. Extract Top Level column values
-- MAGIC 2. Extract Array elements
-- MAGIC 3. Extract Nested Column Values
-- MAGIC 4. Cast Column values to specific Data types

-- COMMAND ----------

select * from gizmobox.bronze.v_orders

-- COMMAND ----------

-- MAGIC %md
-- MAGIC _**Databricks offers the capability to extract column values without converting the JSON string to JSON object.**_

-- COMMAND ----------

--let's say we want to extract the order_id from JSON string: <column name:extraction_path>
select value:order_id as order_id , value
from gizmobox.bronze.v_orders

-- COMMAND ----------

--Extract Array Elements--- column_name:extraction_path [Index]

select value:items[0] as items_1 
-- if  more items, select value:items[1] as items_2 
from gizmobox.bronze.v_orders

-- COMMAND ----------

-- extract nested column values. Ex- how to extract particular value for items...... using .

select value:items[0].item_id as items_id,
value:items[0].name as name,
value:items[1].item_id as items_id_2,value


-- if  more items, select value:items[1] as items_2 
from gizmobox.bronze.v_orders

-- COMMAND ----------

-- change the data types in an array Json*** USE ::
select value:items[0].item_id::INTEGER as items_id,
value:items[0].name as name,
value:items[1].item_id::INTEGER as items_id_2, value 
FROM gizmobox.bronze.v_orders
