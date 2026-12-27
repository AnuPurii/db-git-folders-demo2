# Databricks notebook source
# MAGIC %md
# MAGIC **Configure Accss to Cloud Storage via Unity Catalog**

# COMMAND ----------

# MAGIC %md
# MAGIC **Access Cloud Storage**

# COMMAND ----------

# MAGIC %fs ls 'abfss://demo@deacoursextdl3.dfs.core.windows.net/'

# COMMAND ----------

# MAGIC %md
# MAGIC **Create External Location**

# COMMAND ----------

# MAGIC %sql
# MAGIC create external location if not exists dea_course_ext_dl3_demo
# MAGIC url 'abfss://demo@deacoursextdl3.dfs.core.windows.net/'
# MAGIC with (STORAGE CREDENTIAL `databrick-course-ext-sc`)
# MAGIC COMMENT 'DEA Course Demo External Location'