# DuckDB Experimentation Repo

This repo is for experimenting with DuckDB and its features. [Official documentation](https://duckdb.org/docs/stable/)

## Install DuckDB

Install the duckdb CLI using the following command:

```
winget install DuckDB.cli
```

visit here for details:
https://duckdb.org/install/?platform=windows&environment=cli

## Start a DuckDB ui in local browser

- duckdb -ui (terminal)
- CALL start_ui() (DuckDB client)

This will automatically start a DuckDB ui in local browser in localhost:4213 as the default port.

You can then attach to the database and start querying the database using something called a notebook.
