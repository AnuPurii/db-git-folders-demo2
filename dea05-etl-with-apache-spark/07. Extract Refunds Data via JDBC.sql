-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Extract Data from the Refunds SQL table
-- MAGIC 1. Create Brnonze Schema in Hive metastore
-- MAGIC 2. Create External table

-- COMMAND ----------

show catalogs

-- COMMAND ----------

show schemas in hive_metastore

-- COMMAND ----------

-- DBTITLE 1,Lakehouse Federation steps
-- MAGIC %md
-- MAGIC ## Read Refunds from Azure SQL Database via Lakehouse Federation (Unity Catalog)
-- MAGIC Hive metastore is disabled in this workspace, so we use Unity Catalog instead:
-- MAGIC 1. Create a Unity Catalog **connection** to the Azure SQL Database
-- MAGIC 2. Create a **foreign catalog** that mirrors the database
-- MAGIC 3. Query the refunds table with `catalog.schema.table`
-- MAGIC 4. Expose it in the `gizmobox.bronze` schema as a view
-- MAGIC
-- MAGIC Before running: replace every `<...>` placeholder, and make sure the Azure SQL server firewall allows Databricks serverless (or enable "Allow Azure services and resources to access this server").

-- COMMAND ----------

-- DBTITLE 1,Create SQL Server connection
-- Replace placeholders. Recommended: store credentials in a secret scope and use secret('<scope>', '<key>') instead of literals
CREATE CONNECTION IF NOT EXISTS gizmobox_azure_sql_conn TYPE sqlserver
OPTIONS (
  host 'gizmobox-srvv9.database.windows.net',
  port '1433',
  user 'gizmoboxadm',
  password secret('<scope>', '<password-key>')
);

-- COMMAND ----------

-- DBTITLE 1,Create foreign catalog
CREATE FOREIGN CATALOG IF NOT EXISTS gizmobox_azure_sql
USING CONNECTION gizmobox_azure_sql_conn
OPTIONS (database 'gizmobox-db');

-- COMMAND ----------

-- DBTITLE 1,List federated tables
SHOW TABLES IN gizmobox_azure_sql.dbo;

-- COMMAND ----------

-- DBTITLE 1,Query refunds table
SELECT * FROM gizmobox_azure_sql.dbo.refunds LIMIT 10;

-- COMMAND ----------

-- DBTITLE 1,Create bronze view over refunds
CREATE OR REPLACE VIEW gizmobox.bronze.v_refunds AS
SELECT * FROM gizmobox_azure_sql.dbo.refunds;

SELECT * FROM gizmobox.bronze.v_refunds LIMIT 10;