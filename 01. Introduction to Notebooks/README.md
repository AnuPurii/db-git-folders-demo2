# 01. Introduction to Notebooks

Getting started with Databricks notebooks: running cells, magic commands, built-in utilities and the debugger.

| Notebook | What it covers |
| --- | --- |
| 1.Notebooks Introduction | First notebook: simple `print` cells to show how cells run. |
| Magic commands | `%python`, `%scala`, `%sql` (cell language), `%fs` (file system), `%sh` (shell), `%pip` (install packages), `%run` (include another notebook). |
| Environment variables | Defines an `env` variable and a `print_env_info()` helper (the Magic commands notebook calls `print_env_info()`). |
| Databricks Utilities | `dbutils` overview: file system, secrets, widgets and notebook workflow utilities; lists `/databricks-datasets` with `dbutils.fs.ls`. |
| Databricks debugger | Demo of breakpoints, stepping line by line, the variable explorer and the debug console on a small price/tax calculation. |

**How to use:** import the folder into a Databricks workspace and run the notebooks on any cluster or serverless compute.
