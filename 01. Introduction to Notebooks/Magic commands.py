# Databricks notebook source
# MAGIC %md
# MAGIC # Magic commands

# COMMAND ----------

# MAGIC %md
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC - %python,%scala,%sql- to choose the language for a cell
# MAGIC - **%md**- markdown for documenting
# MAGIC - **%fs**- run databricks file system commands
# MAGIC - **%sh**- run shell commands
# MAGIC - **%pip**- install Python packages and libraries
# MAGIC - **%run**- using one notebook into current or another notebook

# COMMAND ----------

# MAGIC %fs
# MAGIC ls /databricks-datasets/
# MAGIC  
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC %sh- Shell Magic Command

# COMMAND ----------

# MAGIC %sh ps

# COMMAND ----------

# MAGIC %pip list
# MAGIC

# COMMAND ----------

# MAGIC %pip install faker

# COMMAND ----------


env

# COMMAND ----------

# MAGIC %run "/Workspace/Users/anu.puri9999@outlook.com/Databricks-course/Introduction to Notebooks/Environment variables"
# MAGIC

# COMMAND ----------

print_env_info()

# COMMAND ----------

