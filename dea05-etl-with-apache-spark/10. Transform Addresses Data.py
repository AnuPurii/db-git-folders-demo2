-- Databricks notebook source
select * from gizmobox.bronze.v_address

-- COMMAND ----------

select * from (
select customer_id, address_line_1, address_type,city, state, postcode from gizmobox.bronze.v_address)
Pivot(max(address_line_1) as address_line_1,
max(city) as city,
max(state) as state,
max(postcode) as for address_type in('billing','shipping')

)

-- COMMAND ----------

create table gizmobox.silver.address as

select * from (
select customer_id, address_line_1, address_type,city, state, postcode from gizmobox.bronze.v_address)
Pivot(max(address_line_1) as address_line_1,
max(city) as city,
max(state) as state,
max(postcode) as for address_type in('billing','shipping')

)

-- COMMAND ----------

select * from gizmobox.silver.address