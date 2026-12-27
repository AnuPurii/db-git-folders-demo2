# Databricks notebook source
env='dev'

# COMMAND ----------

import os
import platform

def print_env_info():
  # print(f"Platform: {platform.platform()}")
    print(f"Python: {platform.python_version()}")
# print Databricks Runtime version
runtime_version = os.environ.get("DATABRICKS_RUNTIME_VERSION")
print(f"DBR: {runtime_version}")
