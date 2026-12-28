# Databricks notebook source
# MAGIC %md
# MAGIC ## Stream Customers Data from Cloud Files to Delta lake
# MAGIC 1. Read files from cloud storage using DataframeReader API
# MAGIC 2. Transform the data to add the columns
# MAGIC 3. Write the data to Delta lake table

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DateType, TimestampType
customer_schema= StructType([
  StructField("customer_id", IntegerType(), True),
  StructField("customer_name", StringType(), True),
  StructField("date_of_birth", StringType(), True),
  StructField("telephone", StringType(), True),
  StructField("email", StringType(), True),
   StructField("member_since", DateType(), True), 
   StructField("created_timestamp", TimestampType(), True)]
)

# COMMAND ----------

#  read Data using Dataframe Reader API
df = (     
        spark.readStream
          .format("json")
          .schema(customer_schema)# in SSS, schema is disabled by default to improve the performance and inconsistencies while reading continuously arriving data
          .load("/Volumes/gizmobox/landing/operational_data/customers_stream/")
    )


# COMMAND ----------

from pyspark.sql.functions import col, current_timestamp

## Add new columns:

# Add new columns:
df = df.withColumn("file_path", col("_metadata.file_path"))
df = df.withColumn("ingested_date", current_timestamp())

#  Write data using DataStream Writer API
streaming_query = (
    df.writeStream
      .format("delta")
      .option("checkpointLocation", "/Volumes/gizmobox/landing/operational_data/checkpoints/customers_stream")
      .trigger(availableNow=True)
      .option("mergeSchema", "true").toTable("gizmobox.bronze.customers_stream")
)
streaming_query.awaitTermination()

# COMMAND ----------

streaming_query.stop()

# COMMAND ----------

spark.sql("DROP TABLE IF EXISTS gizmobox.bronze.customers_stream")
dbutils.fs.rm("/Volumes/gizmobox/landing/operational_data/checkpoints/customers_stream", True)

# COMMAND ----------

spark.table("gizmobox.bronze.customers_stream").display()