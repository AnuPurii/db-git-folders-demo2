# Databricks notebook source
df=spark.table("gizmobox.bronze.py_orders")
display(df) #order_id=2

# COMMAND ----------


from pyspark.sql import functions as F
df=df.select(
    F.regexp_replace("value", '"order_date": (\\d{4}-\\d{2}-\\d{2})', '"order_date":"$1"').alias("Fixed_Value"),
        "value"
)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Transform JSON String to JSON Object

# COMMAND ----------

df_with_schema=(
    df.select(
        F.schema_of_json(F.col("Fixed_Value")).alias("schema")
    )
)
    
display(df_with_schema.limit(1))

# COMMAND ----------

orders_schema='''STRUCT<customer_id: BIGINT, items: ARRAY<STRUCT<category: STRING, details: STRUCT<brand: STRING, color: STRING>, item_id: BIGINT, name: STRING, price: BIGINT, quantity: BIGINT>>, order_date: STRING, order_id: BIGINT, order_status: STRING, payment_method: STRING, total_amount: BIGINT, transaction_timestamp: STRING>'''

# COMMAND ----------

df_json_orders=(
      df.select(
          F.from_json("Fixed_Value",orders_schema).alias("json_value")
      )

)

display(df_json_orders)

# COMMAND ----------

df_json_orders.writeTo("gizmobox.silver.py_orders_json").createOrReplace()