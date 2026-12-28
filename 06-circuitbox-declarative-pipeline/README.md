# 06 Circuitbox: Lakeflow Spark Declarative Pipelines

A Lakeflow Spark Declarative Pipeline (SDP, formerly Delta Live Tables) for the fictional **Circuitbox** retailer. Data moves from bronze to silver to gold in the `circuitbox` catalog.

Notebook 01 is run on its own, once, to create the environment. Notebooks 02–05 are the pipeline's source code: add them as source files to a single pipeline rather than running them cell by cell.

| Notebook | Language | What it covers |
| --- | --- | --- |
| 01. Set-up Project Environment | SQL | Creates the external location `dea_corse_ext_dl_circuitbox` (ADLS `circuitbox` container), the `circuitbox` catalog, the `landing` and `lakehouse` schemas, and the `operational_data` volume. |
| 02. Process Customers data | SQL | `bronze_customers` streaming table (raw ingest with ingestion time and file path), `silver_customers_clean` with data quality checks, then `APPLY CHANGES INTO` to build `silver_customers`. |
| 03. Process Addresses Data | Python | `bronze_addresses`, then `silver_addresses_clean` with data quality checks, then `silver_addresses` as an SCD Type 2 table, so each address change is kept as history. |
| 04. Process Orders Data | SQL | `bronze_orders` streaming table, `silver_orders_clean` with data quality checks, then `silver_orders`, which explodes the `items` array into one row per item. |
| 05. Create customer Order Summary | SQL | Gold materialized view `gold_customer_order_summary`: joins customers, their current address (`__END_AT IS NULL`) and orders, then calculates total orders, total items ordered and total order value per customer. |

The `image_*.png` files are diagrams and screenshots used inside the notebooks, including the Circuitbox data model.

## Successful pipeline run

Pipeline `pl-etl-circuitbox-lakehouse`, run on Dec 28, 2026, with status **Completed**. All bronze, silver and gold tables refreshed:

![Successful run of the Circuitbox pipeline](./image_1798467742785.png)

**Data flow:** landing files → bronze streaming tables → silver (clean, then change data capture or SCD2) → gold materialized view.
