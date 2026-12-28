-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Join Customer and Address 

-- COMMAND ----------

select * from gizmobox.silver.customers_new

-- COMMAND ----------

select * from gizmobox.silver.address

-- COMMAND ----------

select c.customer_id,
c.customer_name,
c.email,
c.date_of_birth,
c.member_since,
a.shipping_address_line_1,
a.shipping_city,
a.shipping_state,
a.shipping_as as shipping_postcode,
a.billing_address_line_1,
a.billing_city,
a.billing_state,
a.billing_as as billing_postcode
from gizmobox.silver.customers_new c
inner join gizmobox.silver.address a on c.customer_id=a.customer_id

-- COMMAND ----------

create table if not exists gizmobox.gold.customer_address
as 
select c.customer_id,
c.customer_name,
c.email,
c.date_of_birth,
c.member_since,
a.shipping_address_line_1,
a.shipping_city,
a.shipping_state,
a.shipping_as as shipping_postcode,
a.billing_address_line_1,
a.billing_city,
a.billing_state,
a.billing_as as billing_postcode
from gizmobox.silver.customers_new c
inner join gizmobox.silver.address a on c.customer_id=a.customer_id

-- COMMAND ----------

select * from gizmobox.gold.customer_address