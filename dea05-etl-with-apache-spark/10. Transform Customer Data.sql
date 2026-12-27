-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Transform Customer Data
-- MAGIC 1. Remove records with null customer_id
-- MAGIC 2. Remove exact duplicate records
-- MAGIC 3. Remove Duplicate records based on created_timestamp
-- MAGIC 4. Cast the columns to correct data types
-- MAGIC 5. Write transformed data to silver schema
-- MAGIC

-- COMMAND ----------

-- 1. Remove records with null Customer_id
Select *  from gizmobox.bronze.v_customers
where customer_id is not null
--order by customer_id-using in next query cell

-- COMMAND ----------

-- Remove exact duplicate records
Select *  from gizmobox.bronze.v_customers
where customer_id is not null
order by customer_id

-- COMMAND ----------

--exact duplicates
Select  distinct *  from gizmobox.bronze.v_customers
where customer_id is not null
order by customer_id

-- COMMAND ----------

create or replace temporary view v_customers_distinct as
Select  distinct *  from gizmobox.bronze.v_customers
where customer_id is not null
order by customer_id

-- COMMAND ----------

select customer_id, max(created_timestamp) as max_created_timestamp
from v_customers_distinct
--where customer_id is not null
group by customer_id

-- COMMAND ----------

With cte_max as 
(select customer_id, max(created_timestamp) as max_created_timestamp
from gizmobox.bronze.v_customers
--where customer_id is not null
group by customer_id)

Select t.*
From v_customers_distinct t join cte_max m ON t.customer_id = m.customer_id and t.created_timestamp = m.max_created_timestamp

-- COMMAND ----------

-- MAGIC %md
-- MAGIC

-- COMMAND ----------

--cast the column values to correct data types: 
With cte_max as 
(select customer_id, max(created_timestamp) as max_created_timestamp
from gizmobox.bronze.v_customers
--where customer_id is not null
group by customer_id)

Select Cast(t.created_timestamp as timestamp) as timestamp, t.customer_id, t.customer_name , Cast(t.date_of_birth as date) as date_of_birth, t.email, Cast(member_since as date) as member_since, t.telephone, t.file_path
--Select t.*
--From v_customers_distinct t join cte_max m ON t.customer_id = m.customer_id)
From v_customers_distinct t join cte_max m ON t.customer_id = m.customer_id and t.created_timestamp = m.max_created_timestamp

-- COMMAND ----------

--write data to delta table 
create table  gizmobox.silver.customers
as
With cte_max as 
(select customer_id, max(created_timestamp) as max_created_timestamp
from gizmobox.bronze.v_customers
--where customer_id is not null
group by customer_id)

Select Cast(t.created_timestamp as timestamp) as timestamp, t.customer_id, t.customer_name , Cast(t.date_of_birth as date) as date_of_birth, t.email, Cast(member_since as date) as member_since, t.telephone, t.file_path
--Select t.*
--From v_customers_distinct t join cte_max m ON t.customer_id = m.customer_id)
From v_customers_distinct t join cte_max m ON t.customer_id = m.customer_id and t.created_timestamp = m.max_created_timestamp

-- COMMAND ----------

select * from gizmobox.silver.customers

-- COMMAND ----------

describe extended gizmobox.silver.customers

-- COMMAND ----------

