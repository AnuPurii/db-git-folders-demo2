# Databricks notebook source
# MAGIC %md
# MAGIC ## Transform Customer Data
# MAGIC 1. Remove records with null customer_id
# MAGIC 2. Remove exact duplicate records
# MAGIC 3. Remove Duplicate records based on created_timestamp
# MAGIC 4. Cast the columns to correct data types
# MAGIC 5. Write transformed data to silver schema
# MAGIC

# COMMAND ----------

## Remove records with null Customer_id
df=spark.table("gizmobox.bronze.v_customers")
df = df.filter(df.customer_id.isNotNull()) # using .filter()/ .where() is same
df.display()


# COMMAND ----------

## remove exact Duplicates
df = df.dropDuplicates() # df=df.distict()
df.display()

# COMMAND ----------

# Remove duplicates based on created timestamp
from pyspark.sql import functions as F #groupby() and agg() work on df but we need to import functions for max
df_max_Timestamp=df.groupby('customer_id').agg(F.max('created_timestamp').alias('max_created_timestamp'))
df_max_Timestamp.display()


# COMMAND ----------

df_new = (df.join(df_max_Timestamp, 
                 (df.customer_id==df_max_Timestamp.customer_id) & (df.created_timestamp==df_max_Timestamp.max_created_timestamp), 
                                                                   'inner')
#on=['customer_id','created_timestamp'], how='inner')
.select(df["*"])
) 
display(df_new)


# COMMAND ----------

# cast the column to corrcet datatype
df_new= (
            df_new
            .select(df_new.created_timestamp.cast('timestamp'), 
                    df_new.customer_id, 
                    df_new.customer_name, 
                    df_new.date_of_birth.cast('date'), 
                    df_new.email, 
                    df_new.member_since.cast('date'), 
                    df_new.telephone, 
                    df_new.file_path
                    )

)
display(df_new)

# COMMAND ----------

# write data to Silver layer
df_new.writeTo('gizmobox.silver.py_customers').createOrReplace()
display(df_new)