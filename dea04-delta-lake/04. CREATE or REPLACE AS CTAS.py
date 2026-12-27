-- Databricks notebook source
-- MAGIC %md
-- MAGIC ## CREATE or REPLACE as CTAS
-- MAGIC 1.. Difference bwteen this & Drop Table<br>
-- MAGIC 2.. CTAS statement

-- COMMAND ----------

-- MAGIC %md
-- MAGIC _difference between CREATE or REPLACE and DROP and CREATE - is the way da+elta lake maintains the history of the table._

-- COMMAND ----------

DROP TABLE IF EXITS demo.delta_lake.companies;
create table demo.delta_lake.companies
(company_id bigint not null generated always as identity (start with 1 increment by 1),
company_name string,
country string,
founded_date date
)

insert into demo.delta_lake.companies(company_name, country, founded_date)
values
('Databricks', 'USA', '2012-01-01'),
('Zoom', 'USA', '2011-01-01'),
('TikTok', 'China', '2016-03-01'),
('WeChat', 'China', '2011-01-01');


-- COMMAND ----------

--CTAS
CREATE table demo.delta_lake.companies_china
AS
select * from demo.delta_lake.companies 
where country = 'China'

-- COMMAND ----------

select * from demo.delta_lake.companies_china

-- COMMAND ----------

-- MAGIC %md
-- MAGIC _you cannot give column properties in CTAS statements, instead you can only make changes in the SELECT statement only._
-- MAGIC

-- COMMAND ----------

desc demo.delta_lake.companies_china

-- COMMAND ----------

CREATE table demo.delta_lake.companies_china
AS
select cast(company_id as INT) as company_id,
compnay_name,
founded_date
from demo.delta_lake.companies 
where country = 'China'

-- COMMAND ----------

desc delta_lake.companies_china

-- COMMAND ----------

--  to add COMMENT , use ALTER table
alter table delta_lake.companies_china
alter column founded_date COMMENT 'date the company was founded'

-- COMMAND ----------

select * from delta_lake.companies_china

-- COMMAND ----------

desc extended delta_lake.companies_china

-- COMMAND ----------

--setting NOT NULL
alter table delta_lake.companies_china
alter column company_id set not null;
