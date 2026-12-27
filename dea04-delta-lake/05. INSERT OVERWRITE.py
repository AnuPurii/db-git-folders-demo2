-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Insert Overwrite
-- MAGIC 1. replace all the data in the table.
-- MAGIC 2. replace all the data froma  specific partition
-- MAGIC 3. how to handle schema changes
-- MAGIC

-- COMMAND ----------

-- MAGIC %md
-- MAGIC INSERT OVERWRITE: overwrites the existing data in the table or a specific partition with the new data.<br>
-- MAGIC Insert into: appends new data to the table or a specific partition

-- COMMAND ----------

-- MAGIC %md
-- MAGIC MERGE INTO: updates the existing data in the table or a specific partition with the new data.<br>
-- MAGIC TRUNCATE TABLE: removes all data from the table, but keeps the table structure.<br>
-- MAGIC DROP TABLE: removes the table and all its data.<br>
-- MAGIC VACUUM: removes all data that is no longer referenced by any table.<br>
-- MAGIC OPTIMIZE: rewrites the data in the table to optimize for performance.<br>
-- MAGIC CACHE TABLE: caches the data in the table in memory for faster access.<br>
-- MAGIC UNCACHE TABLE: removes the data from the cache.<br>
-- MAGIC REPAIR TABLE: repairs the table if it is corrupted or in an inconsistent state.<br>
-- MAGIC ALTER TABLE: modifies the table schema, such as adding or dropping columns.<br>
-- MAGIC DESCRIBE TABLE: displays the table schema and other metadata.<br>
-- MAGIC SHOW TABLES: lists all tables in the current database.<br>
-- MAGIC SHOW PARTITIONS: lists all partitions in the table.<br>
-- MAGIC SHOW COLUMNS: lists all columns in the table.<br>
-- MAGIC SHOW CREATE TABLE: displays the SQL statement used to create the table.<br>
-- MAGIC SHOW VACUUM: displays the history of vacuum operations on the table.<br>
-- MAGIC SHOW OPTIMIZATIONS: displays the history of optimize operations on the table.<br>
-- MAGIC SHOW CONSTRAINTS: displays the constraints on the table.<br>
-- MAGIC SHOW FUNCTIONS: lists all functions in the current  database.

-- COMMAND ----------

drop table if exists demo.delta_lake.gold_companies;

create table demo.delta_lake.gold_companies
(company_name String,
founded_date date,
country string
);

insert into demo.delta_lake.gold_companies(
    company_name,
    founded_date,
    country
)
values('apple','1976-04-01','USA'),
('tencent','1998-04-01','China'
);

select * from demo.delta_lake.gold_companies

-- COMMAND ----------

drop table if exists demo.delta_lake.bronze_companies;

create table demo.delta_lake.bronze_companies
(company_name String,
founded_date date,
country string
);

insert into demo.delta_lake.gold_companies(
    company_name,
    founded_date,
    country
)
values('apple','1976-04-01','USA'),
('tencent','1998-04-01','China'),
('google','1998-09-01','USA'),
('facebook','2004-02-04','USA'),
('linkedin','2003-01-01','USA')
;

select * from demo.delta_lake.bronze_companies

-- COMMAND ----------

insert overwrite table  demo.delta_lake.gold_companies
select * from demo.delta_lake.bronze_companies;

-- COMMAND ----------

desc history demo.delta_lake.gold_companies

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **Replace all the data from a specific  partition**

-- COMMAND ----------

drop table if exists demo.delta_lake.gold_companies_partitioned;

create table demo.delta_lake.gold_companies
(company_name String,
founded_date date,
country string,
Partitioned by(country)
);

insert into demo.delta_lake.gold_companies_partitioned(
    company_name,
    founded_date,
    country
)
values('apple','1976-04-01','USA'),
('tencent','1998-04-01','China'
);


select*  from demo.delta_lake.gold_companies_partitioned

-- COMMAND ----------

describe extended demo.delta_lake.gold_companies_partitioned

-- COMMAND ----------

drop table if exists demo.delta_lake.bronze_companies_usa;

create table demo.delta_lake.bronze_companies_usa
(company_name String,
founded_date date,
country string,
Partitioned by(country)
);

insert into demo.delta_lake.bronze_companies_usa(
    company_name,
    founded_date,
    country
)
values('apple','1976-04-01','USA'),
('google','1998-09-01','USA'),
('facebook','2004-02-04','USA'),
('linkedin','2003-01-01','USA');


select*  from demo.delta_lake.gold_companies_partitioned

-- COMMAND ----------

insert overwrite table demo.delta_lake.gold_companies_partitioned
partitioned by (country='USA')
select company_name, founded_date from demo.delta_lake.bronze_companies_usa


-- COMMAND ----------

select * from demo.delta_lake.gold_companies_partitioned

-- COMMAND ----------

-- MAGIC %md
-- MAGIC **how to handle schema changes**

-- COMMAND ----------

-- MAGIC %md
-- MAGIC insert overwrite: use to overwrite the data in a table or partition where there are no schema changes <br>create or replace table : use when there are schema changes