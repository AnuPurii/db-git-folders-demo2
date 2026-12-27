# Databricks notebook source
# MAGIC %md
# MAGIC # Extract Data from the Refunds SQL table
# MAGIC 1. Create Brnonze Schema in Hive metastore
# MAGIC 2. Create External table

# COMMAND ----------

# MAGIC %sql
# MAGIC show catalogs

# COMMAND ----------

# MAGIC %sql
# MAGIC show schemas in hive_metastore

# COMMAND ----------

# DBTITLE 1,Lakehouse Federation steps
# MAGIC %md
# MAGIC ## Read Refunds from Azure SQL Database via Lakehouse Federation (Unity Catalog)
# MAGIC Hive metastore is disabled in this workspace, so we use Unity Catalog instead:
# MAGIC 1. Create a Unity Catalog **connection** to the Azure SQL Database
# MAGIC 2. Create a **foreign catalog** that mirrors the database
# MAGIC 3. Query the refunds table with `catalog.schema.table`
# MAGIC 4. Expose it in the `gizmobox.bronze` schema as a view
# MAGIC
# MAGIC Before running: replace every `<...>` placeholder, and make sure the Azure SQL server firewall allows Databricks serverless (or enable "Allow Azure services and resources to access this server").

# COMMAND ----------

# DBTITLE 1,Create SQL Server connection
# MAGIC %sql
# MAGIC -- Replace placeholders. Recommended: store credentials in a secret scope and use secret('<scope>', '<key>') instead of literals
# MAGIC CREATE CONNECTION IF NOT EXISTS gizmobox_azure_sql_conn TYPE sqlserver
# MAGIC OPTIONS (
# MAGIC   host 'gizmobox-srvv9.database.windows.net',
# MAGIC   port '1433',
# MAGIC   user 'gizmoboxadm',
# MAGIC   password secret('<scope>', '<password-key>')
# MAGIC );

# COMMAND ----------

# DBTITLE 1,Create foreign catalog
# MAGIC %sql
# MAGIC CREATE FOREIGN CATALOG IF NOT EXISTS gizmobox_azure_sql
# MAGIC USING CONNECTION gizmobox_azure_sql_conn
# MAGIC OPTIONS (database 'gizmobox-db');

# COMMAND ----------

# DBTITLE 1,List federated tables
# MAGIC %sql
# MAGIC SHOW TABLES IN gizmobox_azure_sql.dbo;

# COMMAND ----------

# DBTITLE 1,Query refunds table
# MAGIC %sql
# MAGIC SELECT * FROM gizmobox_azure_sql.dbo.refunds LIMIT 10;

# COMMAND ----------

# DBTITLE 1,Create bronze view over refunds
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW gizmobox.bronze.v_refunds AS
# MAGIC SELECT * FROM gizmobox_azure_sql.dbo.refunds;
# MAGIC
# MAGIC SELECT * FROM gizmobox.bronze.v_refunds;

# COMMAND ----------

# DBTITLE 1,Python: extract refunds to bronze
# MAGIC %md
# MAGIC ## Python: Extract Refunds and write to Bronze layer
# MAGIC 1. Read the refunds table from the Azure SQL Database (via the foreign catalog `gizmobox_azure_sql` created above)
# MAGIC 2. Write data to Bronze layer as `gizmobox.bronze.py_refunds`

# COMMAND ----------

# DBTITLE 1,Read refunds into a DataFrame
df = spark.read.table("gizmobox_azure_sql.dbo.refunds")
display(df)

# COMMAND ----------

# DBTITLE 1,Write refunds to bronze
df.writeTo("gizmobox.bronze.py_refunds").createOrReplace()
spark.table("gizmobox.bronze.py_refunds").display()