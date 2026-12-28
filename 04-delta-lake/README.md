# 04 Delta Lake

Core Delta Lake features, demonstrated on tables in the `demo.delta_lake` schema (for example `demo.delta_lake.companies`).

| Notebook | What it covers |
| --- | --- |
| 01. Transaction Log | Placeholder for the Delta transaction log topic (currently empty). |
| 02. History and Time Travel | `DESCRIBE HISTORY`, querying earlier versions and timestamps, and restoring a table to a specific version. |
| 03. CREATE Table- Table & Column Properties | Table properties (`COMMENT`, `TBLPROPERTIES`) and column properties (`NOT NULL`, comments, and more). |
| 04. CREATE or REPLACE AS CTAS | `CREATE OR REPLACE` vs `DROP` + `CREATE` (how history is kept), identity columns, and CTAS statements. |
| 05. INSERT OVERWRITE | Replacing all data or one partition, handling schema changes, and how it compares with `INSERT INTO`, `MERGE INTO` and `TRUNCATE`. |
| 06. COPY INTO & MERGE commands | Incremental, idempotent batch loads from cloud storage with `COPY INTO` (JSON stock prices), then upserts with `MERGE`. |

**Prerequisites:** a `demo` catalog with a `delta_lake` schema, and an external location for the `demo` container (see `02-unity-catalog`).
