# Databricks notebook source
# MAGIC %md
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Demo 1
# MAGIC
# MAGIC Demonstrate
# MAGIC 1. Breakpoints
# MAGIC 2. Step through code line by line
# MAGIC 3. Variable Explorer
# MAGIC 4. Debug Console
# MAGIC
# MAGIC

# COMMAND ----------

# calculate the final price of an item and print that value: 
item_price= 120.00
tax_rate= 20.00
disccount= 10.00

#Calculate the tax to be paid: 
tax= (item_price * tax_rate / 100)

#Apply tax to the item price
item_price_with_tax = item_price+tax

#Apply the flat discount to the item price
final_price= item_price_with_tax-disccount

print(final_price)