# Databricks Data Engineering Projects
Hands-on work with Azure Databricks, PySpark, Spark SQL, Delta Lake and Unity Catalog.

**Tech stack:** Azure Databricks, Unity Catalog, Delta Lake, PySpark, Spark SQL, Structured Streaming, Auto Loader, Lakeflow Spark Declarative Pipelines, Lakehouse Federation (Azure SQL Database), Azure Data Lake Storage Gen2, Git folders

## Gizmobox: ETL with Apache Spark
- Extracts customer, order, payment, address, membership and refund data (JSON, CSV, images, JDBC)
- Organises data into landing, bronze, silver and gold schemas
- Handles nested JSON, joins, higher-order functions and UDFs
- Code: [05-gizmobox-etl](05-gizmobox-etl) (most steps written in both Spark SQL, `sql/`, and PySpark, `python/`)

```mermaid
flowchart LR
  A["Landing<br/>UC volume + ADLS<br/>JSON, CSV, PNG"] --> B["Bronze<br/>gizmobox.bronze"]
  S["Azure SQL Database<br/>refunds (Lakehouse Federation)"] --> B
  B --> C["Silver<br/>gizmobox.silver<br/>cleaned, deduplicated, typed"]
  C --> D["Gold<br/>gizmobox.gold<br/>customer_address, orders"]
```

## Circuitbox: Lakeflow Spark Declarative Pipelines
- Builds bronze and silver streaming tables for customer and order data
- Creates a gold materialized view summarising customer orders
- Code: [06-circuitbox-declarative-pipeline](06-circuitbox-declarative-pipeline)

```mermaid
flowchart LR
  L1["addresses CSV"] -->|Auto Loader| B1[bronze_addresses] --> C1[silver_addresses_clean] -->|SCD Type 2| S1[silver_addresses]
  L2["orders JSON"] -->|Auto Loader| B2[bronze_orders] --> C2[silver_orders_clean] -->|explode items| S2[silver_orders]
  L3["customers JSON"] -->|Auto Loader| B3[bronze_customers] --> C3[silver_customers_clean] -->|APPLY CHANGES| S3[silver_customers]
  S1 --> G["gold_customer_order_summary<br/>(materialized view)"]
  S2 --> G
  S3 --> G
```

Successful run of pipeline `pl-etl-circuitbox-lakehouse`:

![Successful run of the Circuitbox pipeline](06-circuitbox-declarative-pipeline/image_1798467742785.png)

## Other topics
Notebooks, Unity Catalog, Structured Streaming and Delta Lake (time travel, MERGE, COPY INTO)

## Repository structure

| Folder | Contents |
| --- | --- |
| [01-notebook-basics](01-notebook-basics) | Magic commands, `dbutils`, debugger |
| [02-unity-catalog](02-unity-catalog) | Metastore, storage credentials, external locations |
| [03-spark-streaming](03-spark-streaming) | Structured Streaming ingestion into Delta Lake |
| [04-delta-lake](04-delta-lake) | History, time travel, CTAS, INSERT OVERWRITE, COPY INTO, MERGE |
| [05-gizmobox-etl](05-gizmobox-etl) | Gizmobox medallion ETL project (SQL and PySpark) |
| [06-circuitbox-declarative-pipeline](06-circuitbox-declarative-pipeline) | Circuitbox Lakeflow Spark Declarative Pipeline |

Each folder has its own README that explains its notebooks.

## How to run
1. In Databricks, create a Git folder from this repository (Workspace → Create → Git folder).
2. Run the set-up notebook of each project first: `05-gizmobox-etl/01. Set-up project environment` and `06-circuitbox-declarative-pipeline/01. Set-up Project Environment`. They create the external location, catalog, schemas and volume. Change the storage account and credential names to your own.
3. Gizmobox: run the notebooks in `sql/` or `python/` in number order.
4. Circuitbox: create an ETL pipeline with notebooks 02–05 as its source code, then run it.
