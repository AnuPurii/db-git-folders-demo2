# dea-02 Unity Catalog

Connecting a Databricks workspace to Unity Catalog and governing access to cloud storage.

| Notebook | What it covers |
| --- | --- |
| Introduction to Unity Catalog | Checks that the workspace is attached to a Unity Catalog metastore (`select current_metastore()`). |
| Configure access to Cloud Storage | Lists an ADLS Gen2 container (`abfss://demo@deacoursextdl3...`) and creates the external location `dea_course_ext_dl3_demo` using the storage credential `databrick-course-ext-sc`. |

**Prerequisites:** a Unity Catalog-enabled workspace, an Azure storage account, and a storage credential with access to it.
