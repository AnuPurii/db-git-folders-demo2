# Databricks notebook source
# MAGIC %md
# MAGIC ## Transform Orders Data- Explode Arrays
# MAGIC 1. access elements from JSon Objects
# MAGIC 2. deduplicate array elements
# MAGIC 3. explode Arrays
# MAGIC 4. Write the transformed data to the Silver Layer

# COMMAND ----------

df_orders=spark.table("gizmobox.silver.py_orders_json")
display(df_orders)

# COMMAND ----------

from pyspark.sql import functions as F
df_orders_normalized = (
    df_orders
    .select(
        "json_value.customer_id", 
        "json_value.order_id", 
        "json_value.order_date", 
        "json_value.order_status", 
        "json_value.items"
    )



)
display(df_orders_normalized)  

# COMMAND ----------

df=df_orders_normalized

# COMMAND ----------


#order_id: 29 has duplicate items
#Lets deduplicate the array

df_orders_normalized = (
    df_orders
    .select(
        "json_value.customer_id", 
        "json_value.order_id", 
        "json_value.order_date", 
        "json_value.order_status", 
       F.array_distinct("json_value.items").alias("items")
    )



)
display(df_orders_normalized)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Explode arrays
# MAGIC

# COMMAND ----------

df_orders_exploded = (
    df_orders_normalized
    .select("customer_id", 
            "order_id", 
            "order_date", 
            "order_status", 
            F.explode("items").alias("item"))
)
display(df_orders_exploded)
#order_Id=34

# COMMAND ----------

df_order_items= (
    df_orders_exploded
    .select("order_id", 
            "order_status",
            "customer_id",
            "item.item_id", 
            "item.name",
            "item.category", 
            "item.details.brand",
            "item.price"
            )
)
display(df_order_items)


# COMMAND ----------

df_order_items.write.mode("overwrite").saveAsTable("gizmobox.silver.py_orders_items")
display(spark.table("gizmobox.silver.py_orders_items"))
   