-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## # Set-up environment for Gizmobox project

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Access the Gizmobox container

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/'

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing'

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments/'

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments/'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **Create External location**

-- COMMAND ----------

create external location if not exists dea_course_ext_dl3_gizmobox
url 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/'
with (STORAGE CREDENTIAL `databrick-course-ext-sc`)
COMMENT 'External Location for Gizmobox Data Lakehouse'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **Create the Catalog using SQL - Gizmobox**
-- MAGIC

-- COMMAND ----------

-- MAGIC %sql show catalogs

-- COMMAND ----------

create catalog if not exists Gizmobox
managed location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC Create the schemas now- 
-- MAGIC - Landing
-- MAGIC - Bronze
-- MAGIC - Silver
-- MAGIC - Gold

-- COMMAND ----------

SELECT current_catalog()

-- COMMAND ----------


    
use catalog gizmobox

-- COMMAND ----------

select current_catalog()

-- COMMAND ----------

create schema if not exists Landing
managed location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/landing';
use schema Landing;
select current_schema()

-- COMMAND ----------

create schema if not exists Bronze
managed location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Bronze';

-- COMMAND ----------

--Drop schema if exists Silver cascade
create schema if not exists Silver
managed location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/silver';

-- COMMAND ----------

create schema if not exists Gold
managed location 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Gold';

-- COMMAND ----------

use catalog gizmobox;
use schema landing;
create external volume if not exists operational_data 
LOCATION 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/operational data/'

-- COMMAND ----------

-- MAGIC %fs ls '/Volumes/gizmobox/landing/operational_data'