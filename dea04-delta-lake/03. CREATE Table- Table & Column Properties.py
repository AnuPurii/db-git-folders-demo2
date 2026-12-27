-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## Create Table- Table & Column Properties
-- MAGIC Demonstrate the table & column properties to the CREATE TABLE statement

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 1. Table Properties
-- MAGIC 1.1 COMMENT- allows you to document the purpose of the table<br>
-- MAGIC 1.2 TBLPROPERTIES- used to specify table level metadata or configuration settings

-- COMMAND ----------

-- DBTITLE 1,ies
drop table if exists demo.delta_lake.companies
create table demo.delta_lake.companies
(
    company_namme STRING,
    founded_date DATE,
    country STRING
)
COMMENT 'This table containes infom about some successful companies'
TBLPROPERTIES('sensitive' = 'true');

-- COMMAND ----------

DESC  EXTENDED demo.delta_lake.companies

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## 2. Column Properties
-- MAGIC 2.1 NOT NULL constraints- enforces data integrity & quality by ensuring that a specific  column connot conntain NULL  values <br> 2.2 Comment: allows you to document the purpose of a coloumn in the table

-- COMMAND ----------

drop table if exists demo.delta_lake.companies
create table demo.delta_lake.companies
(
    company_namme STRING NOT NULL,
    founded_date DATE COMMENT: 'this is the date the company was founded',
    country STRING
)
COMMENT 'This table containes infom about some successful companies'
TBLPROPERTIES('sensitive' = 'true');

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Column properties: 
-- MAGIC Generated columns: derived or computed columns, who values are computed at the time of inserting a new record<br>generated identity columns: used to generate an identity , Ex- Primary key<br>Generated computed column: automatically calculate and store derived values based on other columns in the same table  
-- MAGIC

-- COMMAND ----------

-- MAGIC %md
-- MAGIC Genrated Identity Columns: 
-- MAGIC GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY [([START WITH start] [INCREMENT BY step])]

-- COMMAND ----------

drop table if exists demo.delta_lake.companies
create table demo.delta_lake.companies
(   company_id BIGNIT NOT NULL GENERATED ALWAYS AS IDENTITY (START WITTH 1 INCREMENT BY 1 )
    company_namme STRING NOT NULL,
    founded_date DATE COMMENT: 'this is the date the company was founded',
    country STRING
)
COMMENT 'This table containes infom about some successful companies'
TBLPROPERTIES('sensitive' = 'true');

-- COMMAND ----------

insert into demo.delta_lake.companies 
values(company_namme, founded_date, country) values
('Databricks', '2012-01-01', 'USA'),
('Zoom', '2011-01-01', 'USA'),
('Shopify', '2004-01-01', 'Canada');
select * from demo.delta_lake.companies

-- COMMAND ----------

-- MAGIC %md
-- MAGIC Generate Computed Columns:
-- MAGIC GENRATED ALWAYS AS(expr)
-- MAGIC (expr) may be composed of literals, column identifiers within the table, and deterministic, built-in SQL functions or operators except:<br>
-- MAGIC
-- MAGIC Aggregate()s<br>
-- MAGIC Analytic window()<br>
-- MAGIC Ranking Window()<br>
-- MAGIC tbale valued generator()s<br>
-- MAGIC
-- MAGIC Also, (expr) must not contain any subquery

-- COMMAND ----------

drop table if exists demo.delta_lake.companies
create table demo.delta_lake.companies
(   company_id BIGNIT NOT NULL GENERATED ALWAYS AS IDENTITY (START WITTH 1 INCREMENT BY 1 )
    company_namme STRING NOT NULL,
    founded_date DATE COMMENT: 'this is the date the company was founded',
    founded_year INT GENERATED ALWAYS AS (YEAR(founded_date)),
    country STRING
)
COMMENT 'This table containes infom about some successful companies'
TBLPROPERTIES('sensitive' = 'true');

-- COMMAND ----------

insert into demo.delta_lake.companies 
values(company_namme, founded_date, country) values
('Databricks', '2012-01-01', 'USA'),
('Zoom', '2011-01-01', 'USA'),
('Shopify', '2004-01-01', 'Canada');
select * from demo.delta_lake.companies