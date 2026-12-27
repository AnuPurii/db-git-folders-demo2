-- Databricks notebook source
-- MAGIC %md
-- MAGIC **COPY INTO & MERGE COMMANDS**

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## COPY INTO command
-- MAGIC - incrementally loads data into Delta lake tables from cloud storage
-- MAGIC - supoorts schema evolution
-- MAGIC - supports wide range of file formats (csv, json, parquet, Delta)
-- MAGIC - alternative to Auto loader for batch ingestion

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Create the table to copy the data into

-- COMMAND ----------

create table if not exists demo.delta_lake_raw_stock_prices;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ### Incrementally load new files into the table

-- COMMAND ----------

COPY INTO demo.delta_lake_raw_stock_prices
from 'abfss://demo@deacoursextdl3.dfs.core.windows.net/stock-prices'
FILEFORMAT = json
FORMAT_OPTIONS('inferschma'='true')
COPY_OPTIONS=('mergeSchema'='true')
select * from demo.delta_lake_raw_stock_prices

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## MERGE Statements
-- MAGIC - used for upserts(inserts, delete and update operationn in a single statement)
-- MAGIC - allows merging new data into a  target table based on matching condition

-- COMMAND ----------

create table if not exists demo.delta_lake_stock_prices
(
    stock_id string,
    price double, 
    trading_date date
);


-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## MERGE the source data into target table
-- MAGIC - insert new stocks received
-- MAGIC - update price and trading_date if updates received
-- MAGIC - delete stocks which are de-listed from the exchange (status='DELISTED')

-- COMMAND ----------

merge into demo.delta_lake_stock_prices as target
using 
demo.delta_lake_raw_stock_prices as Source
on target.stock_id = source.stock_id
when matched and source.status='Active'
then update set target.price=Source.price, target.trading_date=Source.trading_date
when matched and source.status='DELISTED' 
then delete
when not matched and source.status='Active'
then insert (stock_id, price, trading_date) values (Source.stock_id, Source.price, Source.trading_date)


-- COMMAND ----------

select * from demo.delta_lake_stock_prices

-- COMMAND ----------

--on adding a new file 
--before running this statement on thrid file merging, we will have to copy the data into raw table but bbefore thta deletion is important so that no duplicates are created
--as we are merging the data into the table
delete from demo.delta_lake_raw_stock_prices;

COPY INTO demo.delta_lake_raw_stock_prices
from 'abfss://demo@deacoursextdl3.dfs.core.windows.net/stock-prices'
FILEFORMAT = json
FORMAT_OPTIONS('inferschma'='true')
COPY_OPTIONS=('mergeSchema'='true');

select * from demo.delta_lake_raw_stock_prices;



-- COMMAND ----------

merge into demo.delta_lake_stock_prices as target
using 
demo.delta_lake_raw_stock_prices as Source
on target.stock_id = source.stock_id
when matched and source.status='Active'
then update set target.price=Source.price, target.trading_date=Source.trading_date
when matched and source.status='DELISTED' 
then delete
when not matched and source.status='Active'
insert (stock_id, price, trading_date) values (Source.stock_id, Source.price, Source.trading_date)

-- COMMAND ----------

select * from demo.delta_lake_raw_stock_prices;