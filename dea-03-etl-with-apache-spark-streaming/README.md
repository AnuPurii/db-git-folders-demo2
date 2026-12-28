# dea-03 ETL with Apache Spark Structured Streaming

Incremental ingestion of files from cloud storage into Delta Lake with Spark Structured Streaming.

| Notebook | What it covers |
| --- | --- |
| 01. Ingest Customers Data | Streams customer files from cloud storage into a Delta table: defines an explicit schema (`StructType`), reads with the DataFrameReader API, adds columns, and writes to a Delta Lake table. |
