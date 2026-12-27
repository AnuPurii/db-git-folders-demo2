-- Databricks notebook source
select * from gizmobox.bronze.v_memberships

-- COMMAND ----------

select regexp_extract(path, '.*/([0-9]+)\\.png$', 1) as customer_id, content as Memebership_card
 from gizmobox.bronze.v_memberships

-- COMMAND ----------

create table gizmobox.silver.memberships as
select regexp_extract(path, '.*/([0-9]+)\\.png$', 1) as customer_id, content as Memebership_card
 from gizmobox.bronze.v_memberships

-- COMMAND ----------

select * from gizmobox.bronze.v_memberships