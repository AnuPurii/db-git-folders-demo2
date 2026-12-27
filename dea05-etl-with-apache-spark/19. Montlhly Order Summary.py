-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Monthly Order Summary
-- MAGIC 1. total orders
-- MAGIC 2. total items brought
-- MAGIC 3. total amount spent

-- COMMAND ----------

select * from gizmobox.silver.orders

-- COMMAND ----------

select date_format(order_date, "yyyy-MM") as  Month,
customer_id,
count(distinct order_id) as total_Orders,
sum(quantity) as Total_items,
sum(price*quantity) as total_Amount
from gizmobox.silver.orders 
---where customer_id='9179'
GROUP BY date_format(order_date, "yyyy-MM"), customer_id

-- COMMAND ----------

create table if not exists gizmobox.gold.orders 
as
select date_format(order_date, "yyyy-MM") as  Month,
customer_id,
count(distinct order_id) as total_Orders,
sum(quantity) as Total_items,
sum(price*quantity) as total_Amount
from gizmobox.silver.orders 
---where customer_id='9179'
GROUP BY date_format(order_date, "yyyy-MM"), customer_id

-- COMMAND ----------

select * from gizmobox.gold.orders