# dea05 ETL with Apache Spark (Gizmobox project)

An end-to-end batch ETL project for the fictional **Gizmobox** retailer, using a medallion design in the `gizmobox` catalog:

* **Landing:** raw files in the Unity Catalog volume `/Volumes/gizmobox/landing/operational_data/` and the ADLS `gizmobox` container
* **Bronze:** raw views and tables (`gizmobox.bronze.*`)
* **Silver:** cleaned and transformed tables (`gizmobox.silver.*`)

Most steps exist twice: the numbered notebooks use **SQL**, and the `PyNN` notebooks do the same step with **PySpark** (their tables are prefixed `py_`).

## Set-up

| Notebook | What it covers |
| --- | --- |
| 01. Set-up project environment | Lists the `gizmobox` container, creates the external location `dea_course_ext_dl3_gizmobox`, and creates the `gizmobox` catalog, schemas and volume. |

## Extract (Bronze)

| SQL notebook | PySpark notebook | What it covers |
| --- | --- | --- |
| 02. Extract Customers data-JSON | Py02. Extract Customers data-JSON | Query one file, several files or a whole folder of customer JSON; read file metadata; create the bronze customers object. |
| 03. Extract Orders data-Complex JSON to text | Py03. Extract Orders data-Complex JSON to text | Read orders as JSON and as TEXT (to keep malformed JSON), then create the orders view or table in bronze. |
| 04. Extract Memberships Data-Images | Py04. Extract Memberships Data-Images | Read membership PNG images with the `binaryFile` format and create the bronze memberships object. |
| 05. Extract  addresses Data- csv via Table functions | Py05. Extract  addresses Data- csv via Table functions | Limits of the CSV format in `SELECT`; use `read_files()` (tab-delimited, with header) and create the bronze address object. |
| 06. Extract Payment Data-CSV using External Tables | Py06. Extract Payment Data-CSV using External Tables | Create an external payments table over ADLS CSV files and show what happens when files are added, updated or deleted, or the table is dropped. PySpark version reads the files with an explicit schema. |
| 07. Extract Refunds Data via JDBC | Py07. Extract Refunds Data via JDBC | Read the refunds table from Azure SQL Database through Lakehouse Federation (a Unity Catalog connection plus a foreign catalog) and load it into bronze. The password is a `secret('<scope>', '<password-key>')` placeholder; replace it with your own secret. |
| 08. Extract Data using Python | | Run SQL from Python with `spark.sql()`, the DataFrame reader API, and `spark.table()`. |
| 09. Data Profiling | | Profile data in the UI, with `dbutils.data.summarize()`, and by hand (count, count_if, min, max, and so on). |

## Transform (Silver)

| SQL notebook | PySpark notebook | What it covers |
| --- | --- | --- |
| 10. Transform Customer Data | Py10. Transform Customer Data | Drop null `customer_id`s, remove exact duplicates, keep the latest record by `created_timestamp`, cast types, and write to silver. |
| 10. Transform Addresses Data | Py15. Transform Addresses Data | Pivot addresses by `address_type` so each customer has one row, and write to silver. |
| 11. Transform Payments Data | Py11. Transform Payments Data | Split `payment_timestamp` into date and time, map `payment_status` codes to labels (Success, Pending, Cancelled, Failed), and write to silver. |
| 12. Transform Refunds Data | Py12. Transform Refunds Data | Parse `refund_reason` with `split()` and `regexp_extract()`, extract date and time, and write to silver. |
| 14. Transform Membership Data | Py14. Transform Membership Data | Get `customer_id` from the image file path with a regex and create `gizmobox.silver.memberships`. |
| 15. Query Orders Data-JSON strings | | Query JSON strings directly with the `:` path syntax: top-level fields, array elements, nested values and casts. |
| 16. Transform Orders Data- Convert String to JSON | Py16. Transform Orders Data- Convert String to JSON | Fix malformed `order_date` values with `regexp_replace`, then turn the JSON string into a structured JSON object. |
| 17. How to work with JSON Objecs and Explode Arrays | Py17. How to work with JSON Objecs and Explode Arrays | Read fields from JSON objects, deduplicate and explode the `items` array, and write orders to silver. |

## Analysis and advanced SQL

| SQL notebook | PySpark notebook | What it covers |
| --- | --- | --- |
| 18. Create Customer Address Joins | Py18. Create Customer Address Joins | Join silver customers with silver addresses. |
| 19. Montlhly Order Summary | Py19. Montlhly Order Summary | Monthly totals per customer: orders, items bought and amount spent. |
| 20. UDF in Spark | | Create and use SQL user-defined functions (for example `gizmobox.default.get_full_name`), and why SQL UDFs are preferred over Python UDFs. |
| 21. Higher Order Functions | | Work with arrays without exploding them: `TRANSFORM`, `FILTER`, `EXISTS`, and others. |

**Suggested order:** 01, then the Extract notebooks (02–09), then Transform (10–17), then Analysis (18–21).
