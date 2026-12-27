# Databricks notebook source
# MAGIC %md
# MAGIC ## Join Customer and Address 

# COMMAND ----------

df_customer=spark.table("gizmobox.silver.customers")
display(df_customer)

# COMMAND ----------

df_address=spark.table("gizmobox.silver.address")
display(df_address)

# COMMAND ----------

df_combined= df_address.join(
    df_customer,df_customer.customer_id==df_address.customer_id, "inner"
).select(
    df_customer.customer_id,
    "customer_name",
    "date_of_birth",
    "email",
    "member_since",
    "telephone",
    "shipping_address_line_1",
    "shipping_city",
    "shipping_state",
    "billing_address_line_1",
    "billing_city",
   "billing_state",
   
)
display(df_combined)


# COMMAND ----------

df_combined.writeTo("gizmobox.gold.py_customer_address").createOrReplace()
df = spark.table("gizmobox.gold.py_customer_address")
display(df)