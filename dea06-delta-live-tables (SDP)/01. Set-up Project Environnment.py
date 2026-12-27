-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Set-up Project environment for circuitbox project
-- MAGIC 1. create external location-dea_course_ext_dl_circuitbox
-- MAGIC 2. create catlog circuitbox
-- MAGIC 3. create schemas: landing & lakehouse
-- MAGIC 4. create Volume- operational data

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## create external location
-- MAGIC _External Location_: dea_corse_ext_dl_circuitbox<br>
-- MAGIC _ADLS path_: "abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/"<br>
-- MAGIC _Storage creds_: databrick-course-ext-sc

-- COMMAND ----------

create external location if not exists dea_corse_ext_dl_circuitbox
url 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'
with(storage credential `databrick-course-ext-sc`)
comment 'external location for circuitbox data lakehouse'

-- COMMAND ----------

-- MAGIC %fs ls 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## create Catalog
-- MAGIC Catalog name: circuitbox
-- MAGIC managed location: 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'

-- COMMAND ----------

create catalog if not exists circuitbox
managed location 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'
comment 'catalog for circuitbox data lakehouse'


-- COMMAND ----------

show catalogs;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## create schemas
-- MAGIC schema: landing
-- MAGIC Managed location: 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'<br>
-- MAGIC schema: lakehouse<br>
-- MAGIC managed location: 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/'
-- MAGIC

-- COMMAND ----------

use catalog circuitbox;
create schema if not exists landing
managed location 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/landing';

create schema if not exists lakehouse
managed location 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/lakehouse';

-- COMMAND ----------

show schemas;



-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## create volume
-- MAGIC Volume name: operational_data<br>
-- MAGIC ADLS path : 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/landing/operational_data/'

-- COMMAND ----------

use catalog circuitbox;
use schema landing;
create external volume if not exists operational_data
    location 'abfss://circuitbox@deacoursextdl3.dfs.core.windows.net/landing/operational_data/';

-- COMMAND ----------

-- MAGIC %fs ls /Volumes/circuitbox/landing/operational_data

-- COMMAND ----------

-- MAGIC %md
-- MAGIC