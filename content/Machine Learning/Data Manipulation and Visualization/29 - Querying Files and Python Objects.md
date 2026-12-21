# 29.1 Execution and lifetime

Your analysis needs a SQL engine for thirty seconds, a reusable lookup next week, and no application server. Which parts of the work have to survive the Python process?

The examples run independently. Tested with Python $3.11.15$ and DuckDB $2.0.1$. Interoperability examples use pandas $3.1.0$, Polars $2.2.0$, and PyArrow $26.0.1$.

## The engine and its catalog

When a web application issues SQL to a database server, process boundaries, network connections, and a long-lived service shape the request. DuckDB can run inside the Python process that imports it. The connection does not need to point at a running service. The engine can evaluate a query over local files or objects already in memory.

An analytical workload often reads a few columns from many rows, groups them, and returns a small table. Reading the necessary columns together and processing batches of values suits this access pattern. An application handling many independent requests to update individual rows has different coordination needs. An embedded analytical query also competes with its host application for memory, CPU, and temporary disk space.

> [!abstract] Definition: Catalog
> A database catalog records named objects such as tables, views, and schemas. A connection determines which database and session-local objects a statement can address.

Use `duckdb.connect()` for an independent in-memory database. A path such as `duckdb.connect("analysis.duckdb")` opens or creates a persistent database file. Keep related work on an explicit connection. Mixing module-level convenience calls with an independent connection can send a query to the wrong catalog.

| Object | What it keeps | What happens after reconnecting to the same database file |
| --- | --- | --- |
| Ordinary table | Stored rows and their schema | Committed rows remain. |
| Temporary table | Session-local rows | The old temporary name is unavailable. |
| Persistent view | A named query | The definition remains, subject to its dependencies still existing. |
| Python relation | A query object owned through Python | Recreate it using the new connection. |

A view over a file generally reads that file again when queried. Moving the file can invalidate the view. A table created with `CREATE TABLE snapshot AS SELECT ...` stores the selected values at execution time. Record the input generation or cutoff if the snapshot is part of a reproducible analysis. See [DuckDB's Python overview](https://duckdb.org/docs/2.0/clients/python/overview.html) and [table creation reference](https://duckdb.org/docs/2.0/sql/statements/create_table.html).

## Transactions, results, and parameters

A transaction groups writes under one commit decision. Begin it explicitly when several updates must succeed together. On success issue `COMMIT`. On a processing failure roll back the transaction before propagating the error. Closing a connection and deciding which work to commit are separate concerns. A context manager handles connection lifetime, while explicit transaction boundaries make the intended write unit visible.

`con.execute(sql, parameters)` executes a statement. For a small result, `fetchall()` consumes the rows as Python tuples. In DuckDB $2.0.1$, reading one row with `fetchone()` can leave an outstanding result even if the query logically returns a single row. Before issuing another statement on the same connection, exhaust that result or explicitly finish it. By comparison, `con.sql("SELECT ...")` returns a relation describing the computation. Fetching, converting, displaying, or writing the relation requests results. Avoid assuming that assigning a relation has captured a snapshot. See the [Python DB API](https://duckdb.org/docs/2.0/clients/python/dbapi.html) and [relational API](https://duckdb.org/docs/2.0/clients/python/relational_api.html).

Bind data values using placeholders such as `WHERE region = ?` and a separate parameter sequence. This preserves type information and avoids treating a value containing punctuation as SQL text. Table names, column names, and sort directions are parts of query structure. For a selectable metric, map accepted names to a fixed set of trusted expressions before constructing the statement.

> [!example] Example: A failed daily import
> A persistent sales table starts with amounts $[12,17]$ for store $A$. Create a view returning its total and a temporary table holding the initial total. A trial import adds $90$ but must be rolled back. A reviewed import adds $21$ and is committed. Determine the two totals before disconnecting, then reopen the database and verify what survives.

**Solution:** Use an isolated temporary directory so the database file survives the first connection but disappears after the demonstration. Bind the store and amount separately from the insert statement.

```python
import duckdb
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = str(Path(folder) / "sales.duckdb")
    with duckdb.connect(path) as con:
        con.execute("CREATE TABLE sales(store VARCHAR, amount INTEGER)")
        con.execute("INSERT INTO sales VALUES ('A', 12), ('A', 17)")
        con.execute("""CREATE VIEW totals AS
                       SELECT store, sum(amount) AS gross FROM sales GROUP BY store""")
        con.execute("CREATE TEMP TABLE initial AS SELECT * FROM totals")
        for amount, accepted in [(90, False), (21, True)]:
            con.execute("BEGIN TRANSACTION")
            con.execute("INSERT INTO sales VALUES (?, ?)", ["A", amount])
            con.execute("COMMIT" if accepted else "ROLLBACK")
        print(con.sql("SELECT initial.gross, totals.gross FROM initial JOIN totals USING(store)").fetchall())
    with duckdb.connect(path) as con:
        print(con.execute("SELECT gross FROM totals WHERE store = ?", ["A"]).fetchall())
        print(con.sql("SHOW TABLES").fetchall())
```

The temporary snapshot holds $29$ and the view computes $50$. The rejected amount contributes nothing. Reconnecting exposes the committed table and the view, whose total is still $50$. The temporary table has disappeared. The directory lifetime is deliberately longer than either connection lifetime. $\blacksquare$

## 29.1 Exercises

### Problem 29.1.1: Separate catalogs

> [!abstract] Problem Statement
> Create two independent in-memory connections. Give each a table called `readings` with one integer column. The first holds $[2,4,6]$ and the second $[10,20]$. Verify which rows each query sees, close the first connection, and reconstruct the experiment with sequential connections to a shared database file. Explain how the results depend on object lifetime.

### Problem 29.1.2: Snapshot or view?

> [!abstract] Problem Statement
> A table starts with orders $(1,10),(2,20)$ representing ID and dollars. Create a view and a stored snapshot of orders valued at least $15$. Change order $1$ to $18$, delete order $2$, and insert order $3$ at $30$. Predict and verify both outputs. Design a method for retaining the original result and recording the extraction boundary.

### Problem 29.1.3: A batch with a duplicate

> [!abstract] Problem Statement
> A persistent table with primary key `id` starts with $(1,8)$ and receives the batch $(2,9),(3,12),(1,4)$ in sequence. The batch must be accepted in full or rejected in full. Implement the import, verify the final state after reconnecting, and demonstrate a successful retry with corrected final record $(4,4)$. Explain which operation controls atomicity.

### Problem 29.1.4: A report interface

> [!abstract] Problem Statement
> Rows (area, units, price) are `("North", 2, 5)`, `("O'Neil", 3, 7)`, and `("North", 4, 1)`. Implement a report taking an area, minimum units, and metric name. The only allowed metrics are total units and total revenue. Demonstrate both metrics, an area containing an apostrophe, a threshold excluding every row, and an unknown metric. State the return policy for empty inputs and show the connection remains reusable.

---

# 29.2 Files as tables

A directory contains two years of measurements. The old CSVs store a code as text, newer records arrive as JSON, and recent Parquet files are organized by region. What exactly should one SQL row mean?

## Establish the file contract

A file reader in the `FROM` clause produces a relation. A query can project, filter, and aggregate it without first making a database table. Importing with `CREATE TABLE ... AS SELECT` trades storage and write time for independence from the source and a reusable typed copy. Decide whether later queries should see source changes.

With CSV, types are interpretation. A worker code `007` could be an identifier or the number $7$. Reading it as an integer and subsequently casting to text does not recover the original spelling. When the schema is known, use `read_csv` with options for header, delimiter, quoting, null representation, and explicit `columns` or `types`. Specify date formats when a source uses ambiguous day and month order. For messy sources, read ambiguous fields as strings, preserve the raw values, and count failed `TRY_CAST` conversions separately from existing nulls. The [CSV import reference](https://duckdb.org/docs/2.0/data/csv/overview.html) lists the parsing options.

`read_json` can read a JSON array or a sequence of JSON records. Use `format='newline_delimited'` when one object occupies each line. Define `columns` if optional fields or divergent types make a sample unreliable. A JSON array inside one record can be kept as a list. Expanding it changes the observational grain. See [JSON loading](https://duckdb.org/docs/2.0/data/json/loading_json.html).

Parquet records physical types and metadata. `read_parquet` can read selected columns, use eligible predicates to skip irrelevant storage, and combine files. A typed field still needs semantic checks. Integer milliseconds and integer seconds share a type, and two decimal columns may use different currencies.

> [!example] Example: Keeping identifier spelling
> A CSV contains device codes `007` and `7` with readings $10$ and $15$. A newline-delimited JSON file adds reading $5$ for code `007`. The two codes represent different devices. Produce totals and the number of contributing source formats per code.

**Solution:** Specify the device field as text before any type inference can erase the distinction. Retain a source column through the union and aggregate only after both schemas agree.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import duckdb

with TemporaryDirectory() as folder, duckdb.connect() as con:
    csv = Path(folder) / "base.csv"
    js = Path(folder) / "extra.jsonl"
    csv.write_text("device,reading\n007,10\n7,15\n", encoding="utf-8")
    js.write_text('{"device":"007","reading":5}\n', encoding="utf-8")
    result = con.execute("""
        WITH readings AS (
            SELECT *, 'csv' AS src FROM read_csv(?, header=true,
                columns={'device':'VARCHAR', 'reading':'INTEGER'})
            UNION ALL
            SELECT *, 'json' AS src FROM read_json(?, format='newline_delimited',
                columns={'device':'VARCHAR', 'reading':'INTEGER'})
        )
        SELECT device, sum(reading), count(DISTINCT src)
        FROM readings GROUP BY device ORDER BY device
    """, [str(csv), str(js)]).fetchall()
    print(result)
```

Code `007` has total $15$ across two formats. Code `7` also totals $15$ but has one format. If the CSV identifiers had already collapsed, their readings could not be reliably assigned back to the original devices. $\blacksquare$

## Many files, one relation

A glob selects a population of files. A pattern as broad as `*.parquet` can accidentally include yesterday's derived output on the next run. Keep source and destination paths separate. Record the selected file set and its version or snapshot boundary. An explicit list is useful when reruns must process identical inputs.

`union_by_name=true` reconciles columns by field name. A column absent from an older file contributes nulls. A renamed column may quietly appear as two unrelated fields, and compatible types can still have incompatible units. Normalize known aliases before aggregation. Review the per-file schema when the distinction between an absent column and a recorded null affects a decision.

Hive-style directories encode values in names such as `region=east/day=2025-01-01/`. With `hive_partitioning=true`, these values become queryable columns. Eligible filters on partition keys can exclude files before reading their payload. Keep names distinct from payload fields and verify partition values against the expected population. The `filename` column provides a useful first layer of provenance. It identifies a file, not a unique observation inside it. See [multiple-file scans](https://duckdb.org/docs/2.0/data/multiple_files/overview.html) and [Hive partitioning](https://duckdb.org/docs/2.0/data/partitioning/hive_partitioning.html).

> [!example] Example: A new field in the second partition
> The east partition has two jobs with durations $3,6$ seconds and no quality field. The west partition has one job lasting $4$ seconds with quality `ok`. Each partition occupies one Parquet file under `region=<name>`. Report job count, total duration, known quality count, and distinct file count by region.

**Solution:** Generate the files inside an isolated directory. Derive region from the directory and inspect the new field independently of the overall job count.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow as pa
import pyarrow.parquet as pq
import duckdb

with TemporaryDirectory() as folder, duckdb.connect() as con:
    for region, data in [("east", {"seconds": [3, 6]}),
                         ("west", {"seconds": [4], "quality": ["ok"]})]:
        path = Path(folder) / f"region={region}"
        path.mkdir()
        pq.write_table(pa.table(data), path / "jobs.parquet")
    pattern = str(Path(folder) / "region=*" / "*.parquet")
    print(con.execute("""
        SELECT region, count(*), sum(seconds), count(quality),
               count(DISTINCT filename)
        FROM read_parquet(?, hive_partitioning=true, union_by_name=true, filename=true)
        GROUP BY region ORDER BY region
    """, [pattern]).fetchall())
```

East has $(2,9,0,1)$ and west has $(1,4,1,1)$ in the requested column order. The absent quality column leaves a zero known count in east. These totals alone cannot tell whether an older producer omitted the field or supplied all nulls. $\blacksquare$

## 29.2 Exercises

### Problem 29.2.1: A brittle parser

> [!abstract] Problem Statement
> Create a CSV with header `id,amount,day` and rows `004,3.25,03/04/2025`, `4,NA,04/04/2025`, and `021,bad,31/04/2025`. Dates are day-first, IDs preserve spelling, and `NA` is a missing amount. Build a typed report and a rejection audit that distinguishes missing, malformed, and impossible fields. Preserve the original record values for review.

### Problem 29.2.2: An evolving JSON feed

> [!abstract] Problem Statement
> A newline-delimited feed contains `{"id":"a","delay":5}`, `{"id":"b","delay":null}`, `{"id":"c"}`, and `{"id":"d","delay":"late"}`. Keep exactly one row per record. Derive a numeric-delay table and establish what raw information must be retained to distinguish a missing key, explicit null, and malformed string. Verify the category counts.

### Problem 29.2.3: A change of units

> [!abstract] Problem Statement
> Partition `day=1` has a Parquet file with columns `id,ms` and rows $(a,1000),(b,2500)$. Partition `day=2` has columns `seconds,id` and rows $(1.5,a),(2.0,c)$. Produce an auditable combined duration report in seconds with source day and filename. Distinguish a field rename from a change of unit and verify day totals.

### Problem 29.2.4: A replay in a glob

> [!abstract] Problem Statement
> File `raw/one.csv` has (event, amount) $(1,5),(2,8)$, `raw/two.csv` has $(2,8),(3,9)$, and `derived/summary.csv` has $(0,22)$ under the same header. Simulate a broad scan and quantify both accidental inclusion and replay. Design a repeatable source selection and event-level reconciliation. State and implement a policy if the second copy of event $2$ changes to amount $10$.

---

# 29.3 Python interoperability

If the inputs already live in pandas, Polars, and Arrow, which objects must be copied before SQL can compare them?

## Naming and lifetime across the boundary

DuckDB can scan supported Python tabular objects directly. In an interactive session a bare SQL name may resolve through a replacement scan to a Python object accessible in the caller's scope when the engine cannot find a catalog entry. This convenience ties the query to naming and scope. A new table with the same name can change resolution. Explicit registration with `con.register("incoming", frame)` makes the dependency visible to the reader.

Registration exposes an object through a connection-local name. Retain the source object and connection while dependent work runs, especially when the input is a stream or lazy dataset. A reader can be single-pass. Avoid concurrent mutation or replacing a registered input halfway through a computation. Use `con.unregister("incoming")` when it is no longer needed. Create a stored table if later queries must use an independent snapshot.

A pandas index may hold the business key. Move it to a named column before crossing the boundary. Check timestamp zones, nulls, decimals, categorical representations, and unsigned ranges after conversion. A pandas object column with heterogeneous Python values can require inference. Choose a typed representation before relying on equality or ordering. [SQL on Apache Arrow](https://duckdb.org/docs/2.0/guides/python/sql_on_arrow.html) describes querying tables and datasets, including pushed filters and projections.

> [!example] Example: Three inputs with different owners
> A pandas table indexed by item code holds quantities $a:2,b:3,c:1$. A Polars table holds prices in cents $a:50,b:60,c:90$. An Arrow table identifies active items $a,c$. Use SQL to return active items and their line totals as a pandas DataFrame in code order. Verify the integer amounts.

**Solution:** Expose the pandas index as a column. Use an existence join for eligibility so that repeated active flags would not multiply the monetary amounts.

```python
import duckdb
import pandas as pd
import polars as pl
import pyarrow as pa

items = pd.DataFrame({"qty": [2, 3, 1]}, index=pd.Index(list("abc"), name="code"))
prices = pl.DataFrame({"code": list("abc"), "cents": [50, 60, 90]})
active = pa.table({"code": ["a", "c"]})
with duckdb.connect() as con:
    con.register("item_rows", items.reset_index())
    con.register("price_rows", prices)
    con.register("active_rows", active)
    plan = con.sql("""
        SELECT i.code, i.qty * p.cents AS line_cents
        FROM item_rows i JOIN price_rows p USING (code)
        SEMI JOIN active_rows a USING (code)
        ORDER BY i.code
    """)
    result = plan.df()
print(result)
assert result.line_cents.tolist() == [100, 90]
```

The pandas result retains rows for $a,c$ with $100,90$ cents respectively and remains usable after the connection closes. Item $b$ has a price but fails the active-membership condition. A duplicate price would require separate validation because the ordinary price join can multiply matching items. $\blacksquare$

## Choose where the result will live

`fetchall()` is convenient for a few scalars or small result sets. Large Python tuple collections incur object overhead. A relation's `df()` and `pl()` produce pandas and Polars frames for further work, while `to_arrow_table()` requests a complete Arrow result. These choices move the output into the consumer's memory budget. Even if input buffers can be shared, transformations and conversion of output types may require allocation.

For incremental processing, `to_arrow_reader(batch_size=...)` exposes an Arrow RecordBatchReader. Consume it before closing the connection or starting other work on that connection. The batch-size argument limits the number of output rows requested per batch. It does not bound variable-length bytes, a large intermediate join, or state retained by your own application. Appending every batch to a list defeats the purpose.

If the next consumer is another job, write a Parquet dataset directly with a relation's `write_parquet` or SQL `COPY`. Avoid constructing a DataFrame solely to call its writer. Read back the schema, counts, and key invariants before treating the file as complete.

> [!example] Example: A bounded consumer
> A query produces integers from $0$ through $10{,}000$ inclusive. Compute their count and sum in a downstream Arrow consumer requesting batches of at most $2048$ rows, without storing previous batches. Verify the result mathematically.

**Solution:** Keep only two scalar accumulators. The SQL source is intentionally simple so that we can isolate what the transfer interface does.

```python
import duckdb
import pyarrow.compute as pc

count = total = 0
with duckdb.connect() as con:
    rel = con.sql("SELECT i FROM range(10001) AS t(i)")
    reader = rel.to_arrow_reader(batch_size=2048)
    for batch in reader:
        assert batch.num_rows <= 2048
        count += batch.num_rows
        total += pc.sum(batch.column(0)).as_py()
assert (count, total) == (10001, 10000 * 10001 // 2)
print(count, total)
```

The result is $10{,}001$ rows and $50{,}005{,}000$ in total. Individual batch lengths need not match a particular schedule. If the consumer needed only these two numbers, a SQL aggregate would reduce transfer further. The example isolates the case where downstream code needs to inspect rows. $\blacksquare$

## 29.3 Exercises

### Problem 29.3.1: A lost primary key

> [!abstract] Problem Statement
> A pandas DataFrame indexed by labels $[x,z,y]$ has values $[5,8,7]$. An Arrow table has keys $[y,x,z]$ and divisors $[7,5,4]$. Construct a SQL result in original pandas order with one ratio per key. Prove the result is invariant to permutations of the Arrow rows and reject a duplicated divisor key.

### Problem 29.3.2: Registration lifetime

> [!abstract] Problem Statement
> Register a Polars table of identifiers $[1,2,3]$ and balances $[5,7,9]$. Build a query relation, an independent stored SQL table, and a fully materialized Python result. Remove the registration, replace it with a table containing only $(4,11)$, and test the behavior of each artifact in your installed version. State which dependencies a reproducible report must retain.

### Problem 29.3.3: A bounded export

> [!abstract] Problem Statement
> Generate integers $0$ through $9999$ with a group equal to the remainder modulo $13$. Return a grouped sum in pandas and independently calculate the same sums from Arrow batches limited to $512$ rows. Do not store completed batches. Reconcile the two results including group order and explain how much per-group state your method needs.

### Problem 29.3.4: A portable handoff

> [!abstract] Problem Statement
> Build a five-row source with IDs $[1,2,3,4,5]$, optional text $[a,\varnothing,b,a,c]$, and integer amounts $[10,20,30,40,50]$. Preserve all rows with amounts at least $20$ in a Parquet handoff. Verify it from a fresh connection and a Python DataFrame, checking row identity, missingness, types, and totals. Specify how the process would change for an input larger than RAM and a consumer needing only per-category counts.

---

# Skeleton Index

## 29.1 Execution and lifetime

### The engine and its catalog

- Explain how an embedded analytical engine runs and how that affects deployment.
- Distinguish an in-memory catalog, an on-disk catalog, temporary tables, and views.
- Compare an analytical scan with a transactional point lookup and justify the choice of storage.

### Transactions, results, and parameters

- Explain the lifecycle of an explicit transaction and how to handle a failed batch.
- Describe when a relation is evaluated and how an outstanding result affects reuse of a connection.
- Distinguish bound values from query identifiers and state a safe identifier-selection rule.

**Example: A failed daily import**

- A persistent sales table starts with amounts $[12,17]$ for store $A$. Create a view returning its total and a temporary table holding the initial total. A trial import adds $90$ but must be rolled back. A reviewed import adds $21$ and is committed. Determine the two totals before disconnecting, then reopen the database and verify what survives.

### 29.1 Exercises

**Problem 29.1.1: Separate catalogs**

- Create two independent in-memory connections. Give each a table called `readings` with one integer column. The first holds $[2,4,6]$ and the second $[10,20]$. Verify which rows each query sees, close the first connection, and reconstruct the experiment with sequential connections to a shared database file. Explain how the results depend on object lifetime.

**Problem 29.1.2: Snapshot or view?**

- A table starts with orders $(1,10),(2,20)$ representing ID and dollars. Create a view and a stored snapshot of orders valued at least $15$. Change order $1$ to $18$, delete order $2$, and insert order $3$ at $30$. Predict and verify both outputs. Design a method for retaining the original result and recording the extraction boundary.

**Problem 29.1.3: A batch with a duplicate**

- A persistent table with primary key `id` starts with $(1,8)$ and receives the batch $(2,9),(3,12),(1,4)$ in sequence. The batch must be accepted in full or rejected in full. Implement the import, verify the final state after reconnecting, and demonstrate a successful retry with corrected final record $(4,4)$. Explain which operation controls atomicity.

**Problem 29.1.4: A report interface**

- Rows (area, units, price) are `("North", 2, 5)`, `("O'Neil", 3, 7)`, and `("North", 4, 1)`. Implement a report taking an area, minimum units, and metric name. The only allowed metrics are total units and total revenue. Demonstrate both metrics, an area containing an apostrophe, a threshold excluding every row, and an unknown metric. State the return policy for empty inputs and show the connection remains reusable.

## 29.2 Files as tables

### Establish the file contract

- Compare scanning a file with importing it into a table.
- Specify a CSV parsing contract and explain how inference can lose information.
- Compare newline-delimited JSON, JSON arrays, and Parquet by structure and type handling.

**Example: Keeping identifier spelling**

- A CSV contains device codes `007` and `7` with readings $10$ and $15$. A newline-delimited JSON file adds reading $5$ for code `007`. The two codes represent different devices. Produce totals and the number of contributing source formats per code.

### Many files, one relation

- Explain how file patterns, schema alignment, and partition directories define a relation.
- Distinguish absence of a column from a missing value.
- Design a provenance check for replays and schema evolution.

**Example: A new field in the second partition**

- The east partition has two jobs with durations $3,6$ seconds and no quality field. The west partition has one job lasting $4$ seconds with quality `ok`. Each partition occupies one Parquet file under `region=<name>`. Report job count, total duration, known quality count, and distinct file count by region.

### 29.2 Exercises

**Problem 29.2.1: A brittle parser**

- Create a CSV with header `id,amount,day` and rows `004,3.25,03/04/2025`, `4,NA,04/04/2025`, and `021,bad,31/04/2025`. Dates are day-first, IDs preserve spelling, and `NA` is a missing amount. Build a typed report and a rejection audit that distinguishes missing, malformed, and impossible fields. Preserve the original record values for review.

**Problem 29.2.2: An evolving JSON feed**

- A newline-delimited feed contains `{"id":"a","delay":5}`, `{"id":"b","delay":null}`, `{"id":"c"}`, and `{"id":"d","delay":"late"}`. Keep exactly one row per record. Derive a numeric-delay table and establish what raw information must be retained to distinguish a missing key, explicit null, and malformed string. Verify the category counts.

**Problem 29.2.3: A change of units**

- Partition `day=1` has a Parquet file with columns `id,ms` and rows $(a,1000),(b,2500)$. Partition `day=2` has columns `seconds,id` and rows $(1.5,a),(2.0,c)$. Produce an auditable combined duration report in seconds with source day and filename. Distinguish a field rename from a change of unit and verify day totals.

**Problem 29.2.4: A replay in a glob**

- File `raw/one.csv` has (event, amount) $(1,5),(2,8)$, `raw/two.csv` has $(2,8),(3,9)$, and `derived/summary.csv` has $(0,22)$ under the same header. Simulate a broad scan and quantify both accidental inclusion and replay. Design a repeatable source selection and event-level reconciliation. State and implement a policy if the second copy of event $2$ changes to amount $10$.

## 29.3 Python interoperability

### Naming and lifetime across the boundary

- Describe how explicit registration differs from a Python replacement scan.
- Explain how catalog names and Python variable scope can affect resolution.
- Distinguish a registered object, a lazy relation, and a materialized snapshot.
- Specify how to audit type conversions and hidden row identifiers.

**Example: Three inputs with different owners**

- A pandas table indexed by item code holds quantities $a:2,b:3,c:1$. A Polars table holds prices in cents $a:50,b:60,c:90$. An Arrow table identifies active items $a,c$. Use SQL to return active items and their line totals as a pandas DataFrame in code order. Verify the integer amounts.

### Choose where the result will live

- Compare tuple, DataFrame, Arrow batch, and file outputs.
- Explain what a batch-size bound controls and which costs remain.
- Describe the lifecycle of an Arrow reader and why a second consumption may require re-execution.

**Example: A bounded consumer**

- A query produces integers from $0$ through $10{,}000$ inclusive. Compute their count and sum in a downstream Arrow consumer requesting batches of at most $2048$ rows, without storing previous batches. Verify the result mathematically.

### 29.3 Exercises

**Problem 29.3.1: A lost primary key**

- A pandas DataFrame indexed by labels $[x,z,y]$ has values $[5,8,7]$. An Arrow table has keys $[y,x,z]$ and divisors $[7,5,4]$. Construct a SQL result in original pandas order with one ratio per key. Prove the result is invariant to permutations of the Arrow rows and reject a duplicated divisor key.

**Problem 29.3.2: Registration lifetime**

- Register a Polars table of identifiers $[1,2,3]$ and balances $[5,7,9]$. Build a query relation, an independent stored SQL table, and a fully materialized Python result. Remove the registration, replace it with a table containing only $(4,11)$, and test the behavior of each artifact in your installed version. State which dependencies a reproducible report must retain.

**Problem 29.3.3: A bounded export**

- Generate integers $0$ through $9999$ with a group equal to the remainder modulo $13$. Return a grouped sum in pandas and independently calculate the same sums from Arrow batches limited to $512$ rows. Do not store completed batches. Reconcile the two results including group order and explain how much per-group state your method needs.

**Problem 29.3.4: A portable handoff**

- Build a five-row source with IDs $[1,2,3,4,5]$, optional text $[a,\varnothing,b,a,c]$, and integer amounts $[10,20,30,40,50]$. Preserve all rows with amounts at least $20$ in a Parquet handoff. Verify it from a fresh connection and a Python DataFrame, checking row identity, missingness, types, and totals. Specify how the process would change for an input larger than RAM and a consumer needing only per-category counts.
