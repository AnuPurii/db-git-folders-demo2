# Databricks notebook source
# MAGIC %md
# MAGIC ## Extract data from Payments file
# MAGIC 1. List files from Payment folder
# MAGIC 2. Create Schema
# MAGIC 3. Read file using Schema
# MAGIC 4. Write data  to Bronze layer

# COMMAND ----------

# MAGIC %md
# MAGIC ### List the files from Payments folder

# COMMAND ----------

# MAGIC %fs ls 'abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments'

# COMMAND ----------

## need to add the schema as the file doesn't have a header
# METHOD 1: use DDL approach, first
payment_schema='''payment_id Integer,
    order_id integer,
    payment_Timestamp TIMESTAMP,
    Payment_status integer, Payment_method string'''


# COMMAND ----------

#METHOD 2: add a schema
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType

schema = StructType([ \
    StructField("payment_id",IntegerType(),True), \
    StructField("order_id",IntegerType(),True), \
    StructField("payment_Timestamp",TimestampType(),True), \
    StructField("Payment_status",IntegerType(),True), \
    StructField("Payment_method",StringType(),True)
])

# COMMAND ----------

df=(spark.read.format("csv")
    .option("inferSchema","true")
    #.schema(payment_schema)#***** METHOD 1
    .schema(schema)#***** METHOD 2
    .load('abfss://gizmobox@deacoursextdl3.dfs.core.windows.net/Landing/External data/payments'))
display(df)

# COMMAND ----------

df.writeTo("gizmobox.bronze.py_payments").createOrReplace()
spark.table('gizmobox.bronze.py_payments').display()
                                                                