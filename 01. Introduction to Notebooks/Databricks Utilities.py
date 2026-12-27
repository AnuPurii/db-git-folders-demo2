# Databricks notebook source
# MAGIC %md
# MAGIC **Databricks Utilites**

# COMMAND ----------

# MAGIC %md
# MAGIC - **file System Utilites**
# MAGIC - **Secret Utilities**
# MAGIC - **Widget Utilities**
# MAGIC - **Notebook Workflows Utilities**

# COMMAND ----------

# MAGIC %fs ls
# MAGIC

# COMMAND ----------

dbutils.fs.ls('/')


# COMMAND ----------

display(dbutils.fs.ls('/'))

# COMMAND ----------

display(dbutils.fs.ls('dbfs:/databricks-datasets/'))

# COMMAND ----------

c= dbutils.fs.ls('dbfs:/databricks-datasets/')
display(len(c))

# COMMAND ----------



# COMMAND ----------

# count folders and files using list comprehensions
folder_count= len([c for c in c if c.name.endswith("/")])
file_count= len([c for c in c if not c.name.endswith("/")])
# display the results
# display(folder_count, file_count
print(f"There are {folder_count} folders and {file_count} files in the databricks-datasets folder.")

# COMMAND ----------

dbutils.help()

# COMMAND ----------

dbutils.fs.help()

# COMMAND ----------

dbutils.fs.help('cp')