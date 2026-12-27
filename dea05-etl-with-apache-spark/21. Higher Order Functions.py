-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Higher Order Functions
-- MAGIC - Higher Order functions- operate on complex data types like Arrays or Maps
-- MAGIC - They allow you to pass functions as arguments (such as lambda expressions), apply transformations and return arrays or maps
-- MAGIC - they are extremely useful for manipulationg arrays without exploding them

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Commonly used High Order Array()s are-
-- MAGIC - TRANFORM
-- MAGIC - FILTER
-- MAGIC - EXISTS
-- MAGIC - AGGREGATE
-- MAGIC

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **syntax**: <function_name> (array_column, lambda expression)
-- MAGIC
-- MAGIC _lambda_expression: element-> expression_

-- COMMAND ----------

create or replace temporary view order_items as
Select * from 
values(1,array('smartphone','laptop','monitor')),
      (2,array('tablet','headphone','smartphone')),
      (3,array('keyboard','mouse'))
as orders(order_id, items);


-- COMMAND ----------

select * from order_items

-- COMMAND ----------

--try the output for Explode
select explode(items) from order_items

-- COMMAND ----------

--Conevrt all the items name to upper case
select order_id, transform(items, item -> upper(item)) as items_upper from order_items

-- COMMAND ----------

--Filter items with 'Smart'
---Case 1:  
select order_id, filter(items_upper,items_upper-> items_upper like '%SMART%') as items_smart from (select order_id, transform(items, item -> upper(item)) as items_upper from order_items);


--case2:
select order_id, filter(items,items-> items like '%smart%') as items_smart from order_items;



-- COMMAND ----------

--EXISTS
--Case 1:
select order_id,exists(items, items -> items like '%mouse%') as items_smart from order_items;
--Case 2:
select order_id,exists(items, items -> items ='keyboard') as items_smart from order_items;
--arrays are case-sensitive

-- COMMAND ----------

create or replace temporary view order_items as
select * from values(
1, array(
     named_struct('name', 'smartphone', 'price', 699),
     named_struct('name', 'laptop', 'price', 1199),
     named_struct('name', 'monitor', 'price', 399)
)),
(2, array(
     named_struct('name', 'tablet', 'price', 599),
     named_struct('name', 'headphone','price', 199),
     named_struct('name', 'smartwatch', 'price', 299)
)),
(3, array(
     named_struct('name', 'keyboard', 'price', 89),
     named_struct('name', 'mouse', 'price', 59)
))
as orders(order_id, items);







-- COMMAND ----------

select *  from order_items

-- COMMAND ----------

--Convert all items name to UPPERCASE and add 10% tax to the price
-- named_struct is used when TRANSFORM (or another higher-order function) must return
-- a struct (row) with named fields instead of a single scalar value.
-- Without named_struct, TRANSFORM can only return one value per element.
-- named_struct('key1', val1, 'key2', val2, ...) lets you build a new struct
-- with explicit field names, preserving the array-of-structs shape of the column.

  select order_id, Transform(items, items-> named_struct('name', upper(items.name),
   'price', round(items.price*1.1,2))) as items_with_tax from order_items


-- COMMAND ----------

--calculate the total order amount for each of the order(AGGREGATE())
-- AGGREGATE(array, initial_value, (acc, element) -> expression)
-- The 'initial_value' (here 0) sets the starting value and type for the accumulator (acc).
-- It does NOT have to be 0 or an integer. It can be any value/type:
--   0              -> starts summing from 0 (integer)
--   0.0            -> starts summing from 0.0 (double)
--   100            -> starts summing from 100 (adds to a base value)
--   ''             -> starts with empty string (for string concatenation)
--   array()        -> starts with empty array (to collect elements)
--   named_struct() -> starts with a struct (to build complex results)
-- The type of the initial value determines the type of acc throughout the fold.

-- Example 1: Start from 0 (integer accumulator)
select order_id, aggregate(items, 0,(acc,items)->acc+items.price) as total_amount from order_items;

-- Example 2: Start from 0.0 (double accumulator)
-- select order_id, aggregate(items, cast(0.0 as double),(acc,items)->acc+items.price) as total_amount_double from order_items;

-- Example 3: Start from a base value of 100 (e.g., adding a flat fee)
-- select order_id, aggregate(items, 100,(acc,items)->acc+items.price) as total_with_base from order_items;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Map functions()
-- MAGIC A map is a collection of key:value pairs like a dictionary
-- MAGIC {'laptop': 12000, 'phone':34000}

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## # commonly used Higher Order Map()s are: 
-- MAGIC 1. TRANSFORM_VALUES
-- MAGIC 2. TRANSFORM_KEYS
-- MAGIC 3. MAP_FILTER

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Syntax
-- MAGIC function(column_name,lambda expression)
-- MAGIC
-- MAGIC _lambda expression: (key, value)-> expression_

-- COMMAND ----------

create or replace temporary view order_items_prices as 
select * from values(
    1, map('smartphone', 699, 'laptop', 1199, 'monitor', 399)),
    (2, map('tablet',599,'headphone',199,'smartwatch',299)),
    (3, map('keyboard',89,'mouse',59))
as order(order_id,items_prices);

-- COMMAND ----------

select * from order_items_prices

-- COMMAND ----------

--convert all the keys to uppercase
select order_id, transform_keys(items_prices, (item,prices)-> upper(item)) as items_prices from order_items_prices

-- COMMAND ----------

--Add 10% tax to the values:
select order_id,transform_values(items_prices, (item,price)-> Round(price*1.1,2)) as items_prices from (
select order_id, transform_keys(items_prices, (item,prices)-> upper(item)) as items_prices from order_items_prices)

-- COMMAND ----------

--filter only items with price above $500 (MAP_FILTER())
select order_id, map_filter(items_prices, (item,price)-> price>500) as items_prices from (
select order_id,transform_values(items_prices, (item,price)-> Round(price*1.1,2)) as items_prices from (
select order_id, transform_keys(items_prices, (item,prices)-> upper(item)) as items_prices from order_items_prices)
)

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Difference between Map Higher-Order Functions and Array Higher-Order Functions
-- MAGIC
-- MAGIC | Feature | Array Higher-Order Functions | Map Higher-Order Functions |
-- MAGIC |---|---|---|
-- MAGIC | **Data Structure** | Operates on `ARRAY` columns | Operates on `MAP` (key-value pair) columns |
-- MAGIC | **Lambda Expression** | `element -> expression` (single parameter) | `(key, value) -> expression` (two parameters) |
-- MAGIC | **Common Functions** | `TRANSFORM`, `FILTER`, `EXISTS`, `AGGREGATE` | `TRANSFORM_KEYS`, `TRANSFORM_VALUES`, `MAP_FILTER` |
-- MAGIC | **Use Case** | Transform, filter, or reduce elements in a list | Transform keys, values, or filter entries in a dictionary-like structure |
-- MAGIC | **Return Type** | Returns an `ARRAY` (or scalar for `EXISTS`/`AGGREGATE`) | Returns a `MAP` |
-- MAGIC | **Access Pattern** | Access each element directly: `item -> upper(item)` | Access key & value separately: `(item, price) -> price > 500` |
-- MAGIC
-- MAGIC ### Key Takeaway
-- MAGIC - **Array functions** work on **lists** of values and use a **single-parameter** lambda.
-- MAGIC - **Map functions** work on **key-value pairs** and use a **two-parameter** lambda `(key, value)`.
-- MAGIC - Maps give you **granular control** — you can transform keys independently (`TRANSFORM_KEYS`), values independently (`TRANSFORM_VALUES`), or filter based on either or both (`MAP_FILTER`).