# Databricks Data Engineering Projects
Hands-on work with Azure Databricks, PySpark, Spark SQL, Delta Lake and Unity Catalog.

## Gizmobox: ETL with Apache Spark
- Extracts customer, order, payment, address, membership and refund data (JSON, CSV, images, JDBC)
- Organises data into landing, bronze, silver and gold schemas
- Handles nested JSON, joins, higher-order functions and UDFs
- Code: [05-gizmobox-etl](05-gizmobox-etl)

## Circuitbox: Lakeflow Spark Declarative Pipelines
- Builds bronze and silver streaming tables for customer and order data
- Creates a gold materialized view summarising customer orders
- Code: [06-circuitbox-declarative-pipeline](06-circuitbox-declarative-pipeline)

![Successful run of the Circuitbox pipeline](06-circuitbox-declarative-pipeline/image_1798467742785.png)

## Other topics
Notebooks, Unity Catalog, Structured Streaming and Delta Lake (time travel, MERGE, COPY INTO)
