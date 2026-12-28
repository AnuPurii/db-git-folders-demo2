# 05 Gizmobox: ETL with Apache Spark

An end-to-end batch ETL project for the fictional **Gizmobox** retailer, using a medallion design in the `gizmobox` catalog:

* **Landing:** raw files in the Unity Catalog volume `/Volumes/gizmobox/landing/operational_data/` and the ADLS `gizmobox` container
* **Bronze:** raw views and tables (`gizmobox.bronze.*`)
* **Silver:** cleaned and transformed tables (`gizmobox.silver.*`)
* **Gold:** joined and aggregated tables for reporting (`gizmobox.gold.*`), such as customer addresses and monthly orders

Folder layout:

* `01. Set-up project environment` (this folder): run once first; shared by both versions
* `sql/`: every step written in **Spark SQL**
* `python/`: the same steps written in **PySpark** (their tables are prefixed `py_`)

Notebooks with the same number do the same step, apart from Transform Addresses (`sql/10` and `python/15`).

## Set-up

| Notebook | What it covers |
| --- | --- |
| 01. Set-up project environment | Lists the `gizmobox` container, creates the external location `dea_course_ext_dl3_gizmobox`, and creates the `gizmobox` catalog, schemas and volume. |

## Extract (Bronze)

| SQL (`sql/`) | PySpark (`python/`) | What it covers |
| --- | --- | --- |
| 02. Extract Customers data-JSON | 02. Extract Customers data-JSON | Query one file, several files or a whole folder of customer JSON; read file metadata; create the bronze customers object. |
| 03. Extract Orders data-Complex JSON to text | 03. Extract Orders data-Complex JSON to text | Read orders as JSON and as TEXT (to keep malformed JSON), then create the orders view or table in bronze. |
| 04. Extract Memberships Data-Images | 04. Extract Memberships Data-Images | Read membership PNG images with the `binaryFile` format and create the bronze memberships object. |
| 05. Extract  addresses Data- csv via Table functions | 05. Extract  addresses Data- csv via Table functions | Limits of the CSV format in `SELECT`; use `read_files()` (tab-delimited, with header) and create the bronze address object. |
| 06. Extract Payment Data-CSV using External Tables | 06. Extract Payment Data-CSV using External Tables | Create an external payments table over ADLS CSV files and show what happens when files are added, updated or deleted, or the table is dropped. PySpark version reads the files with an explicit schema. |
| 07. Extract Refunds Data via JDBC | 07. Extract Refunds Data via JDBC | Read the refunds table from Azure SQL Database through Lakehouse Federation (a Unity Catalog connection plus a foreign catalog) and load it into bronze. The password is a `secret('<scope>', '<password-key>')` placeholder; replace it with your own secret. |
| | 08. Extract Data using Python | Run SQL from Python with `spark.sql()`, the DataFrame reader API, and `spark.table()`. |
| | 09. Data Profiling | Profile data in the UI, with `dbutils.data.summarize()`, and by hand (count, count_if, min, max, and so on). |

## Transform (Silver)

| SQL (`sql/`) | PySpark (`python/`) | What it covers |
| --- | --- | --- |
| 10. Transform Customer Data | 10. Transform Customer Data | Drop null `customer_id`s, remove exact duplicates, keep the latest record by `created_timestamp`, cast types, and write to silver. |
| 10. Transform Addresses Data | 15. Transform Addresses Data | Pivot addresses by `address_type` so each customer has one row, and write to silver. |
| 11. Transform Payments Data | 11. Transform Payments Data | Split `payment_timestamp` into date and time, map `payment_status` codes to labels (Success, Pending, Cancelled, Failed), and write to silver. |
| 12. Transform Refunds Data | 12. Transform Refunds Data | Parse `refund_reason` with `split()` and `regexp_extract()`, extract date and time, and write to silver. |
| 14. Transform Membership Data | 14. Transform Membership Data | Get `customer_id` from the image file path with a regex and create `gizmobox.silver.memberships`. |
| 15. Query Orders Data-JSON strings | | Query JSON strings directly with the `:` path syntax: top-level fields, array elements, nested values and casts. |
| 16. Transform Orders Data- Convert String to JSON | 16. Transform Orders Data- Convert String to JSON | Fix malformed `order_date` values with `regexp_replace`, then turn the JSON string into a structured JSON object. |
| 17. How to work with JSON Objects and Explode Arrays | 17. How to work with JSON Objects and Explode Arrays | Read fields from JSON objects, deduplicate and explode the `items` array, and write orders to silver. |

## Analysis and advanced SQL

| SQL (`sql/`) | PySpark (`python/`) | What it covers |
| --- | --- | --- |
| 18. Create Customer Address Joins | 18. Create Customer Address Joins | Join silver customers with silver addresses and save the result to gold. |
| 19. Monthly Order Summary | 19. Monthly Order Summary | Monthly totals per customer: orders, items bought and amount spent. The SQL version saves them to `gizmobox.gold.orders`. |
| 20. UDF in Spark | | Create and use SQL user-defined functions (for example `gizmobox.default.get_full_name`), and why SQL UDFs are preferred over Python UDFs. |
| 21. Higher Order Functions | | Work with arrays without exploding them: `TRANSFORM`, `FILTER`, `EXISTS`, and others. |

**Suggested order:** 01, then the Extract notebooks (02–09), then Transform (10–17), then Analysis (18–21).
