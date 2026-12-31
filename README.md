# Databricks Data Engineering Projects
Hands-on work with Azure Databricks, PySpark, Spark SQL, Delta Lake and Unity Catalog.

**Tech stack:** Azure Databricks, Unity Catalog, Delta Lake, PySpark, Spark SQL, Structured Streaming, Auto Loader, Lakeflow Spark Declarative Pipelines, Lakehouse Federation (Azure SQL Database), Azure Data Lake Storage Gen2, Git folders, Declarative Automation Bundles, Lakeflow Jobs, GitHub Actions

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
Notebooks, Unity Catalog, Structured Streaming and Delta Lake (time travel, MERGE, COPY INTO, OPTIMIZE, Z-ORDER, VACUUM)

## Dev and prod environments (CI/CD)
The deployable parts of the projects are packaged as a **Declarative Automation Bundle** ([databricks.yml](databricks.yml)) with two targets. The same code runs in both; only the catalog changes.

| | dev | prod |
| --- | --- | --- |
| Bundle mode | `development` (resources prefixed `[dev <user>]`, schedules paused) | `production` |
| Catalogs | `demo`, `gizmobox`, `circuitbox` | `demo_prod`, `gizmobox_prod`, `circuitbox_prod` |
| Schemas | created by the course set-up notebooks | created by the bundle (`bronze`, `silver`, `gold`, `lakehouse`, `delta_lake`) |
| Storage | catalog managed locations in ADLS | separate `/prod` managed locations in ADLS |
| Deployed by | developer, from the Git folder | GitHub Actions on push to `main` |

Raw landing data (UC volumes and the external payments folder) is a shared, read-only source zone. Both environments read the same files and write only to their own catalog.

**Deployed resources** ([resources/](resources)):

| Resource | Type | What it does |
| --- | --- | --- |
| `gizmobox-etl-medallion` | Job (10 tasks, serverless) | Bronze views -> 6 silver tables -> 2 gold tables -> validation task that fails the run on empty outputs or duplicate keys |
| `gizmobox-customers-stream-ingest` | Job | Structured Streaming (`availableNow`) incremental load with a checkpoint |
| `delta-lake-optimize-zorder-demo` | Job | Runs [04-delta-lake/07](04-delta-lake) against the environment catalog |
| `circuitbox-lakehouse` | Lakeflow Spark Declarative Pipeline | Notebooks 02-05 of [06-circuitbox-declarative-pipeline](06-circuitbox-declarative-pipeline); landing path passed as pipeline configuration |

```mermaid
flowchart LR
  B[bronze_views] --> C1[silver_customers] & C2[silver_addresses] & C3[silver_payments] & C4[silver_refunds] & C5[silver_memberships] & C6[silver_orders]
  C1 --> G1[gold_customer_address]
  C2 --> G1
  C6 --> G2[gold_monthly_orders]
  G1 & G2 & C3 & C4 & C5 --> V[validate_outputs]
```

The production notebooks in [src/](src) are clean, parameterized versions of the course SQL notebooks: catalog passed as a job parameter, idempotent `CREATE OR REPLACE`, no exploratory cells, input validation before values are used in SQL. The course notebooks stay unchanged as learning material.

**CI/CD** ([.github/workflows/bundle-ci-cd.yml](.github/workflows/bundle-ci-cd.yml)): pull requests to `main` validate both targets; a push to `main` deploys `prod`. Authentication uses a service principal (OAuth M2M) through the repository secrets `DATABRICKS_HOST`, `DATABRICKS_CLIENT_ID` and `DATABRICKS_CLIENT_SECRET`.

**Known limitation:** the refunds branch reads Azure SQL through Lakehouse Federation. It is switched off (`refunds_enabled: false`) until the server is reachable and its credential is stored in a secret scope. Credentials are never committed.

## Repository structure

| Folder | Contents |
| --- | --- |
| [01-notebook-basics](01-notebook-basics) | Magic commands, `dbutils`, debugger |
| [02-unity-catalog](02-unity-catalog) | Metastore, storage credentials, external locations |
| [03-spark-streaming](03-spark-streaming) | Structured Streaming ingestion into Delta Lake |
| [04-delta-lake](04-delta-lake) | History, time travel, CTAS, INSERT OVERWRITE, COPY INTO, MERGE |
| [05-gizmobox-etl](05-gizmobox-etl) | Gizmobox medallion ETL project (SQL and PySpark) |
| [06-circuitbox-declarative-pipeline](06-circuitbox-declarative-pipeline) | Circuitbox Lakeflow Spark Declarative Pipeline |
| [src](src) | Production notebooks deployed by the bundle (GizmoBox ETL, streaming ingestion) |
| [resources](resources) | Bundle resource definitions (jobs, pipeline) |
| [.github/workflows](.github/workflows) | GitHub Actions CI/CD for the bundle |

Each folder has its own README that explains its notebooks.

## How to run
1. In Databricks, create a Git folder from this repository (Workspace → Create → Git folder).
2. Run the set-up notebook of each project first: `05-gizmobox-etl/01. Set-up project environment` and `06-circuitbox-declarative-pipeline/01. Set-up Project Environment`. They create the external location, catalog, schemas and volume. Change the storage account and credential names to your own.
3. Gizmobox: run the notebooks in `sql/` or `python/` in number order.
4. Circuitbox: create an ETL pipeline with notebooks 02–05 as its source code, and set the pipeline configuration `landing_path` to `/Volumes/circuitbox/landing/operational_data`. Then run it.
5. Or deploy everything with the bundle from the repository root: `databricks bundle validate --strict -t dev`, `databricks bundle deploy -t dev`, `databricks bundle run gizmobox_etl -t dev` (use `-t prod` for production).
