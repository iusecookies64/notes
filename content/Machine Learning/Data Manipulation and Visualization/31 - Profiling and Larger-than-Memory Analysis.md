# 31.1 Reading execution plans

You ask for four totals and get four totals. Can you tell whether DuckDB combined four hundred rows or four hundred million along the way? More importantly, can you tell whether it combined the *right* rows?

Each example runs independently. The reference environment uses Python $3.11.15$, DuckDB $2.0.1$, pandas $3.1.0$, Polars $2.2.0$, and PyArrow $26.0.1$. Exact estimates, plan shapes, spill volumes, and timings depend on the engine build, hardware, and data.

## Start at the leaves

Your SQL describes a result. The engine can rearrange joins, simplify expressions and move filters, provided it preserves the required semantics. To investigate performance we need to know which operations the engine actually chose.

> [!abstract] Definition: Physical plan and operator cardinality
> A physical plan connects concrete operations, called operators, that produce a query result. An operator's **output cardinality** is the number of rows it emits. Its estimated cardinality is the planner's prediction of that number before execution.

Prefix a statement with `EXPLAIN` to see the plan without running the data-processing pipeline. Planning can still involve opening files to inspect schemas or metadata. Prefix it with `EXPLAIN ANALYZE` to execute the statement and collect a profile. For a `SELECT`, you receive the profile in place of the ordinary result. Fetch the ordinary result separately if you need it. Take particular care with statements that write data, since profiling can carry out the write.

In DuckDB's text plan, begin at the bottom. A leaf reads a table, file, or generated relation. Follow its output toward the root. At a branch, account for each input separately before following the combined stream. The [DuckDB profiling guide](https://duckdb.org/docs/2.0/guides/meta/explain_analyze.html) explains the execution statistics.

| Operator | What to look for |
| --- | --- |
| Scan | Source, projected columns, filters inside the scan, row groups visited, rows emitted |
| Filter | Which rows survive and whether the predicate could run closer to the source |
| Projection | Selected fields, casts, computed values, and the width carried into later work |
| Hash join | Join type, conditions, the two input sizes, and the number of matching pairs |
| Group by | Group keys, aggregate state, and the number of distinct groups |
| Order by | Number and width of records requiring order, sort keys, and tie rules |

A projected column list at the scan can omit a field used only for filtering. Likewise, a filter applied inside the scan may have no separate filter box. Compare the number of records **emitted** with the amount of data **examined**. For example, a file reader may inspect every row group to return a handful of records when no useful statistics allow pruning. Chapter $25$ explains where that extra work comes from.

## Follow the row counts

If a filter accepts $m$ of $n>0$ input rows, its selectivity is $m/n$. If a join produces $j$ rows from $m>0$ surviving facts, the ratio $j/m$ describes the average number of output rows per surviving fact. The two ratios answer different questions. A selective filter can be followed by an expansive join.

For an ordinary inner equality join, write $L_k$ and $R_k$ for the input frequencies of a non-null key $k$. Each left row of that key pairs with every right row of that key, so

$$
J=\sum_k L_kR_k.
$$

This is also a correctness check. A lookup that promises exactly one result for every fact needs coverage and uniqueness. A total ratio of $1$ can conceal missing keys balanced by extra matches elsewhere.

> [!example] Example: A four-row bill
> Events have integer IDs $0$ through $9999$, zone equal to the remainder of the ID modulo $4$, and usage equal to the remainder modulo $10$. Prices as (zone, cents per unit) are $(0,10),(1,20),(1,22),(2,30),(3,40)$. Every event should be billed once. For IDs below $400$, join by zone and report count and total cents by zone in ascending order. Compare the estimated and measured plan. Can the bill be released?

**Solution:** Run the same query in three modes. Inspect the row counts around the join before interpreting the four totals.

```python
import duckdb

with duckdb.connect() as con:
    con.execute("""
        CREATE TABLE events AS
        SELECT i AS id, i % 4 AS zone, i % 10 AS units
        FROM range(10000) t(i)
    """)
    con.execute("""
        CREATE TABLE prices AS SELECT * FROM
        (VALUES (0,10), (1,20), (1,22), (2,30), (3,40)) p(zone,cents)
    """)
    q = """
        SELECT zone, count(*) AS n, sum(units * cents) AS bill
        FROM events JOIN prices USING (zone)
        WHERE id < 400 GROUP BY zone ORDER BY zone
    """
    for prefix in ("EXPLAIN ", "EXPLAIN ANALYZE "):
        print(con.execute(prefix + q).fetchone()[1])
    rows = con.execute(q).fetchall()
    print(rows)
    assert sum(n for _, n, _ in rows) == 500
```

The plan from the reference run gave these counts. The estimates in your plan may differ.

| Stage | Estimated output | Observed output |
| --- | ---: | ---: |
| Filtered event scan | $2000$ | $400$ |
| Price scan | $5$ | $5$ |
| Inner join | $2500$ | $500$ |
| Grouping | $4$ | $4$ |
| Ordering | $4$ | $4$ |

The estimated event count was five times the actual count, and that factor also appears in the join estimate. The measured join still violates our billing requirement. Each zone occurs $100$ times among eligible events. The two price records for zone $1$ produce $200$ matches for that zone alone.

The rows are `[(0, 100, 4000), (1, 200, 21000), (2, 100, 12000), (3, 100, 20000)]`. The aggregate hides the expansion. With no validity dates or authority rule, the correct price for zone $1$ cannot be inferred. Hold the bill and obtain the missing rule. Removing duplicate result rows would leave every displayed row unchanged. $\blacksquare$

## Read time in context

A query's elapsed time measures how long it took to complete. An operator's reported time can accumulate work across multiple threads. If two workers spend $0.4$ seconds each on simultaneous tasks, together they account for $0.8$ worker-seconds during roughly $0.4$ seconds of wall time. Operator times can also overlap across stages. Adding them is an unreliable way to recover elapsed time.

Small operators may display zero after rounding. For a real investigation, reproduce the workload with representative data. Look for the first surprising cardinality, then check which high-cost operation receives that stream. A modest scan followed by a very large sort suggests a different intervention from a file scan that visits every row group.

> [!example] Example: A long wait for a short query
> An analyzed read-only query reports $1.4$ seconds elapsed. The scan, join, and aggregation report $1.3$, $1.8$, and $0.5$ seconds of accumulated work respectively on four workers. The application takes $4.8$ seconds to produce a Python table on a separate ordinary run. Interpret these readings and design a measurement that separates result delivery from query execution.

**Solution:** The three operators account for $3.6$ worker-seconds. The ratio $3.6/1.4\approx2.57$ is consistent with overlapping work on four workers. It does not measure CPU utilization directly. The join deserves attention, though its timing alone cannot tell us how much faster the whole job would become if we changed it.

The difference between the application run and the profile is $3.4$ seconds. They are different runs with different output handling, so assigning the entire gap to conversion would be unjustified. On repeated ordinary runs, record the time from submission through the return of `execute` and then through the completion of `fetchdf`. Record the shape and memory usage of the returned frame. Compare the same result consumed as Arrow batches, finishing every batch. Keep both runs on the same data, connection configuration, and cache regime. Some execution and buffering can occur during consumption, so describe the intervals by their API boundaries. $\blacksquare$

## 31.1 Exercises

### Problem 31.1.1: A reassuring total

> [!abstract] Problem Statement
> A fact table contains key frequencies $A:60$, $B:20$, $C:20$. A reference table contains $A$ once, $B$ twice and no $C$. Each fact has a unique ID and should be enriched once. Predict the output cardinality of inner and left joins, classify affected fact IDs by multiplicity, and write a SQL audit that also works on future batches.

### Problem 31.1.2: Two layouts

> [!abstract] Problem Statement
> Two Parquet files each contain $10$ row groups of $1000$ rows. One stores integer keys $0$ through $9999$ in ascending order. The other stores the same keys grouped by last digit in increasing digit order and sorted within each group. Query keys in $[4200,4300)$. Determine which groups can be ruled out from min/max metadata alone in each file. Design a DuckDB experiment to compare the scans and explain what evidence would establish that pruning occurred.

### Problem 31.1.3: The slower improvement

> [!abstract] Problem Statement
> In a four-worker profile the scan, join, and sort account for $3.0$, $6.0$, and $1.0$ seconds of accumulated work and the query takes $4.0$ seconds elapsed. A rewrite reports $2.5$, $3.0$, and $2.0$ seconds with $4.4$ seconds elapsed. Assess what can be concluded about the rewrite. Specify further measurements and a decision criterion for a latency-sensitive application.

### Problem 31.1.4: The first wrong estimate

> [!abstract] Problem Statement
> Build $100000$ rows with integer IDs starting at zero and two Boolean flags that are both true exactly when the ID is divisible by $10$. Build a second table of the same size with the first flag unchanged and the second true exactly when the tens digit is zero. Query rows for which both flags are true. Derive the true counts, compare estimated and measured plans, and assess whether the estimates reveal sensitivity to dependence between columns.

---

# 31.2 Managing memory and disk

A machine can scan a table many times larger than its RAM and then run out of memory on a comparatively small query. What has to stay alive *at the same time*?

## Working state and blocking operations

A scan can deliver a batch of values, filter it, and pass the surviving values to the next operation before moving on. A running count requires very little accumulated state. The input file can be enormous while the state needed to compute the answer stays small.

> [!abstract] Definition: Blocking operation
> A blocking stage must consume its required input before it can emit the corresponding final output. A full global sort needs to establish the order of all values. A hash join typically completes a build stage on one input before probing with the other.

Blocking describes **when** a result can be emitted. The amount of retained information depends on the algorithm. A global count cannot finish until the end, yet one partial count per worker is tiny. A grouped sum usually needs state per distinct group. A window calculation may require partitioning, sorting, and retaining substantial portions of each partition. An ordered concatenation may have to preserve nearly all the original text.

A useful first estimate for $g$ active groups is

$$
M_{\mathrm{groups}}\approx g\,(b_{\mathrm{key}}+b_{\mathrm{state}}+b_{\mathrm{overhead}}).
$$

The overhead includes hash-table capacity, bookkeeping and alignment. Local worker tables, variable-length buffers, merging, and simultaneous operators can raise the peak further. For a sort, retained row width and the number of records in the working runs matter. For a join, examine the build side and then trace the size of its output into the next blocking stage.

> [!example] Example: Pair totals without a pair table
> Orders for accounts $A,A,B,C$ have amounts $100,250,80,20$ cents. Contacts belong to accounts $A,A,A,B,D$. For each account present on both sides, report the number of order–contact pairs and the sum of order amounts across those pairs. Compute both the direct join and a version that avoids constructing individual pairs. Establish when the rewrite is valid.

**Solution:** Every order for an account appears once for each of its contacts. If the account has $n$ orders, $m$ contacts, and order amounts $a_i$, the pair count and repeated sum are

$$
\begin{aligned}
N &= \sum_{i=1}^{n}\sum_{j=1}^{m}1=nm,\\
S &= \sum_{i=1}^{n}\sum_{j=1}^{m}a_i=m\sum_{i=1}^{n}a_i.
\end{aligned}
$$

This suggests retaining only a count and sum from the order side and a count from the contact side.

```python
import duckdb

with duckdb.connect() as con:
    con.execute("""
        CREATE TABLE orders AS SELECT * FROM
        (VALUES ('A',100), ('A',250), ('B',80), ('C',20)) o(k,amount)
    """)
    con.execute("""
        CREATE TABLE contacts AS SELECT * FROM
        (VALUES ('A'), ('A'), ('A'), ('B'), ('D')) c(k)
    """)
    direct = con.execute("""
        SELECT k, count(*), sum(amount) FROM orders
        JOIN contacts USING (k) GROUP BY k ORDER BY k
    """).fetchall()
    compact = con.execute("""
        WITH o AS (SELECT k, count(*) n, sum(amount) s FROM orders GROUP BY k),
             c AS (SELECT k, count(*) m FROM contacts GROUP BY k)
        SELECT k, n*m, s*m FROM o JOIN c USING (k) ORDER BY k
    """).fetchall()
    assert direct == compact == [('A', 6, 1050), ('B', 1, 80)]
    print(compact)
```

Account $A$ contributes $6$ pairs. Its $350$ cents of orders are represented three times, so the requested sum is $1050$ cents. Calling that number revenue would be a mistake. The grouped join needs only two matched summary rows. The derivation depends on every order matching every contact for the key. A condition that restricts matches to contacts *after* each order would invalidate the simple product. On a real workload, compare plans before attributing savings to the rewrite. $\blacksquare$

## Memory budgets and spilling

> [!abstract] Definition: Spilling
> A query spills when it transfers intermediate state to temporary storage so that execution can continue with a smaller amount of resident memory. Later stages can read those partitions or runs back for processing.

A sort can create ordered runs and merge them. A partitioned join can arrange for matching keys to meet in smaller partitions. These techniques exchange memory pressure for I/O and additional work. They also explain why the location and capacity of temporary storage matter, even for an in-memory database.

| Setting | Practical question |
| --- | --- |
| `threads` | How many workers can productively participate, and how much state can each create? |
| `memory_limit` | How much memory may DuckDB's buffer manager use? |
| `temp_directory` | Where may the engine put spill files, and how fast is that device? |
| `max_temp_directory_size` | How much temporary disk space may the engine consume before reaching its configured ceiling? |

Leave room for the operating system, Python objects, other applications, and allocations outside the buffer manager. A $2$ GB buffer budget does not cap the Python process at $2$ GB. Nor does a disk quota reserve that amount of physical space. Check free space and competing workloads separately. The [DuckDB resource limits](https://duckdb.org/docs/2.0/operations_manual/limits.html) distinguish these settings.

Adding workers can increase simultaneous memory use. Even with plenty of memory, only a few workers may find useful scan work if a selective predicate leaves very few row groups. The opposite extreme, many tiny files, can spend substantial time opening files and reading metadata. Tune workers and layout together.

> [!example] Example: Did the sort spill?
> Sort integer IDs from $0$ through $1199999$ by DuckDB's hash of the ID and then by ID. Use one worker, a private temporary directory with a $256$ MB ceiling, and fresh in-memory connections with $24$ MB and $128$ MB buffer budgets. Compare the measured buffer peak, temporary storage peak, and spilled bytes. Avoid returning the sorted rows to Python.

**Solution:** A generated range avoids any dependence on external files. The irregular sort key forces us to establish an order quite different from the input. We request a JSON profile and read its system metrics. The field names here correspond to DuckDB $2.0.1$.

```python
import duckdb
import json
from tempfile import TemporaryDirectory

q = "SELECT i, hash(i) AS h FROM range(1200000) t(i) ORDER BY h, i"
for limit in ("24MB", "128MB"):
    with TemporaryDirectory() as folder, duckdb.connect() as con:
        con.execute("SET temp_directory = ?", [folder])
        con.execute("SET max_temp_directory_size = '256MB'")
        con.execute("SET threads = 1")
        con.execute("SET memory_limit = ?", [limit])
        raw = con.execute("EXPLAIN (ANALYZE, FORMAT JSON) " + q).fetchone()[1]
        system = json.loads(raw)["system"]
        print(limit, system["peak_buffer_memory"],
              system["peak_temp_dir_size"], system["total_bytes_spilled"])
```

One reference run reported the following byte counts.

| Budget | Peak buffer use | Peak temporary space | Spilled bytes |
| --- | ---: | ---: | ---: |
| $24$ MB | $23998464$ | $9273344$ | $5373952$ |
| $128$ MB | $31930368$ | $0$ | $0$ |

The smaller run spilled. The larger run needed considerably less than its allowance. Peak temporary directory size describes a high-water mark for storage, while spilled bytes measure data written by the spill mechanism. Allocated file space and bytes actually written can differ, and space can be reused. A directory inspected after completion may already be empty. This is why the profile is useful.

For scale, the two fixed-width output fields alone represent $1200000\cdot16=19200000$ logical bytes. The sort needs room beyond that payload. These measurements compare the two tested budgets. They do not establish a universal minimum for this row count. $\blacksquare$

## When temporary storage is insufficient

Spill support is operation-specific. DuckDB's [workload tuning guide](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads.html) documents limitations for aggregates such as `string_agg` and for combinations of multiple blocking stages. A single huge group can also defeat an approach that partitions only by group key.

Start by checking join multiplicity and carrying only the columns needed later. Move filters earlier when that preserves the question. Summarize before joining only if the algebra permits it. Next consider whether fewer workers leave enough room for each worker's state. If several expensive stages compete for memory, write one bounded intermediate and consume it in a subsequent query. Measure the extra read and write cost along with the reduced peak.

Finally, include the consumer in the budget. A streamed file scan followed by `fetchall()` on millions of wide records can exhaust Python memory. Consume batches and release them promptly, or send the result directly to a file. Batching the result alone cannot eliminate an upstream global sort.

## 31.2 Exercises

### Problem 31.2.1: Group state under pressure

> [!abstract] Problem Statement
> A grouped calculation has $8000000$ keys. A key occupies $16$ bytes, aggregate state $24$ bytes, and estimated per-entry overhead $40$ bytes. Four workers may each encounter every key. Compare fully disjoint and fully overlapping worker key sets under a $1.5$ GiB budget. Quantify what these calculations establish and identify what must still be measured.

### Problem 31.2.2: When the product breaks

> [!abstract] Problem Statement
> For one account, orders (day, cents) are $(1,50),(4,90),(8,20)$ and contact days are $1,4,5,8,10$. A pair qualifies when the contact occurs strictly after the order and at most two days later. Return the qualifying count and sum of order amounts over qualifying pairs. Develop an exact method for multiple accounts with repeated contact days and compare its intermediate size with an unrestricted join.

### Problem 31.2.3: An inconclusive disk reading

> [!abstract] Problem Statement
> A global sort reads $12$ million two-column records on eight workers. The process peaks at $2.6$ GB under a $2$ GB buffer limit and its temporary directory is empty immediately after the query. Assess whether the limit failed and whether the query spilled. Design a repeatable experiment to measure the effects of thread count and buffer budget separately.

### Problem 31.2.4: A hot account

> [!abstract] Problem Statement
> A table has $40$ million records with fields account, event time, unique event ID, and $200$-byte message. One account owns $60\%$ of the records. A consumer requests each account's complete message history ordered by time and then ID. Available RAM is $3$ GiB and free scratch space is $30$ GiB. Evaluate delivering one concatenated string per account versus an ordered stream of records. Specify a feasible output contract, a validation strategy, and the remaining resource risks.

---

# 31.3 Choosing an execution engine

If one implementation takes ten milliseconds and a second takes a hundred, which should you deploy? First ask where each stopwatch started and what each implementation had delivered when it stopped.

## Define equivalent work

A pandas frame already in memory, a Polars lazy query over Parquet, and an unconsumed DuckDB relation represent different amounts of completed work. Define a common starting representation and a common output. For a file-to-Python task, include reading, filtering, grouping, ordering, and conversion. For an in-memory transformation, prepare the inputs before timing and document how they arrived in memory.

Check semantics before speed. Include key coverage, handling of nulls, integer range, floating tolerances, ties, and required ordering in the specification. A pandas groupby can drop missing keys while an SQL group retains them. A sum over an all-null group can differ between engines. A comparison of the resulting times is meaningless until the desired behavior is explicit.

| Situation | Starting choice | Evidence that might change the choice |
| --- | --- | --- |
| Labeled frame in memory, downstream operations use pandas | pandas | Working copies exceed the budget or the operation spends most of its time in Python callbacks |
| A sequence of column expressions starting from files | Polars | The required operations limit streaming, or the consumer requires an expensive conversion |
| Relational joins, window queries, and direct file exports | DuckDB | The inputs are tiny, the result must return to another engine immediately, or an operator needs excessive state |

The recipient matters. Returning twenty totals to a Python service and returning every event as a Python object have different costs, even when their SQL differs only at the last stage.

## A reproducible comparison

Separate warm and cold measurements. A repeated read may find file pages in the operating system's cache and metadata or data inside a running engine. Reopening a connection does not necessarily evict file pages. Report the cache conditions you can establish. For cold-start latency, include process startup and imports if the real application pays for them. A repeated in-process experiment answers a different question.

> [!example] Example: One Parquet file, three implementations
> Generate $120000$ events with IDs $i$ starting at zero. Set region to $i\bmod 4$, cents to $i\bmod 100$, and retain events where $i\bmod 3=0$. Write one Parquet input containing these three fields as region, cents, and a Boolean keep flag. Compare pandas, Polars, and DuckDB on computing retained counts and total cents per region. Return sorted Python integer triples. Exclude generation, imports, and connection creation. Warm each implementation and measure six runs per engine with rotating order.

**Solution:** We can compute the answer independently. Across $300$ consecutive IDs beginning at a multiple of $300$, exactly $100$ survive. Within each region the cents advance by $12$ modulo $100$ and visit all $25$ amounts having that region's remainder modulo $4$. The mean is $48+r$ for region $r$. There are $400$ such blocks. We therefore expect $10000$ retained events in each region, and the expected sum is $10000(48+r)$ cents.

```python
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter
import duckdb
import numpy as np
import pandas as pd
import polars as pl

with TemporaryDirectory() as folder, duckdb.connect() as con:
    path = Path(folder) / "events.parquet"
    i = np.arange(120_000, dtype=np.int64)
    pd.DataFrame({"region": i % 4, "cents": i % 100,
                  "keep": i % 3 == 0}).to_parquet(path, index=False)

    def pandas_job():
        df = pd.read_parquet(path)
        result = (df.loc[df["keep"]].groupby("region", sort=True)["cents"]
                  .agg(["size", "sum"]).reset_index())
        return list(result.itertuples(index=False, name=None))

    def polars_job():
        return (pl.scan_parquet(path).filter(pl.col("keep"))
                .group_by("region").agg(pl.len(), pl.col("cents").sum())
                .sort("region").collect().rows())

    def duckdb_job():
        return con.execute("""
            SELECT region, count(*), sum(cents)
            FROM read_parquet(?) WHERE keep GROUP BY region ORDER BY region
        """, [str(path)]).fetchall()

    jobs = [pandas_job, polars_job, duckdb_job]
    expected = [(r, 10_000, 10_000 * (48 + r)) for r in range(4)]
    times = {job: [] for job in jobs}
    for job in jobs:
        assert job() == expected
    for trial in range(6):
        k = trial % len(jobs)
        for job in jobs[k:] + jobs[:k]:
            start = perf_counter()
            answer = job()
            elapsed = perf_counter() - start
            assert answer == expected
            times[job].append(1000 * elapsed)
    print(expected)
    for job, runs in times.items():
        print(job.__name__, "ms", [round(t, 2) for t in runs],
              "median", round(median(runs), 2))
```

The totals are $480000$, $490000$, $500000$, and $510000$ cents. The check runs outside each timed interval. Rotating the order gives each implementation two turns in each position. The final conversion to Python triples is inside the interval for every engine.

This comparison measures typical **warm, end-to-end latency for a small report** using the installed defaults. The engines can use different numbers of threads. For a fixed-resource comparison, record and control their respective worker pools, run in isolated processes, and measure peak resident memory as well as elapsed time. For a larger output, repeat the experiment with the actual delivery format. Six runs cannot establish reliable tail latency. $\blacksquare$

## Decide what to materialize

> [!abstract] Definition: Materialization
> To materialize a result is to evaluate it and retain its values in a concrete representation for later consumption. A temporary table lasts for the connection, a persistent database table can survive a restart, and a Parquet dataset can be consumed by multiple engines.

A view defines a computation. Reusing its name alone does not promise cross-query caching of the rows. A materialized summary eliminates repeated work at the cost of building it, reading it, and keeping it current. Its grain also limits future questions. Daily totals cannot recover the distribution of individual orders.

Let $B$ denote the build cost including the write, $R$ the cost of reading and using the stored result per request, $D$ the direct cost per request, and $n$ the number of requests before the next refresh. Compare costs over the **same refresh interval**.

$$
\begin{aligned}
T_{\mathrm{direct}} &= nD,\\
T_{\mathrm{stored}} &= B+nR,\\
T_{\mathrm{stored}}<T_{\mathrm{direct}}
&\iff n(D-R)>B.
\end{aligned}
$$

For $D>R$, the first strictly cheaper integer request count is $\lfloor B/(D-R)\rfloor+1$. If $D\le R$ and $B\ge0$, storage cannot win on these time costs alone. Reproducibility, isolation from source load, and freshness requirements can still determine the design.

> [!example] Example: A reusable daily export
> A source contains events (day, account, cents) $(1,A,50),(1,A,70),(1,B,30),(2,A,60),(2,B,10)$. Export one Parquet row per day and account with event count and total cents. Check key uniqueness, coverage and reconciliation, then return daily totals. For the production workload, building the export takes $18$ seconds, a direct report takes $5$ seconds and a report from the export takes $0.5$ seconds. Find the minimum number of requests per refresh that justifies the build on elapsed cost alone.

**Solution:** Let DuckDB write the grouped rows directly. We can verify the file from a fresh connection to establish that the result is independent of the temporary source table. Compare both directions of the key coverage check using a full join to the expected groups.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import duckdb

with TemporaryDirectory() as folder:
    path = str(Path(folder) / "daily.parquet")
    with duckdb.connect() as con:
        con.execute("""
            CREATE TEMP TABLE events AS SELECT * FROM
            (VALUES (1,'A',50),(1,'A',70),(1,'B',30),
                    (2,'A',60),(2,'B',10)) t(d,acct,cents)
        """)
        con.execute("""
            COPY (
                SELECT d, acct, count(*) n, sum(cents)::BIGINT total
                FROM events GROUP BY d, acct
            ) TO ? (FORMAT PARQUET, COMPRESSION ZSTD)
        """, [path])
    with duckdb.connect() as reader:
        reader.read_parquet(path).create_view("daily")
        errors = reader.execute("""
            WITH expected(d,acct,n,total) AS (
                VALUES (1,'A',2,120),(1,'B',1,30),(2,'A',1,60),(2,'B',1,10)
            )
            SELECT count(*) FROM expected e FULL JOIN daily x USING (d,acct)
            WHERE e.n IS NULL OR x.n IS NULL OR e.n <> x.n
               OR e.total IS DISTINCT FROM x.total
        """).fetchone()[0]
        duplicates = reader.execute("""
            SELECT d, acct FROM daily GROUP BY d, acct HAVING count(*) > 1
        """).fetchall()
        assert errors == 0 and not duplicates
        rows = reader.execute("""
            SELECT d, sum(n), sum(total) FROM daily GROUP BY d ORDER BY d
        """).fetchall()
        assert rows == [(1, 3, 150), (2, 2, 70)]
        print(rows)
```

The two days reconcile to $5$ events worth $220$ cents. The comparison of keys and group values catches errors that cancel in the overall total. The separate uniqueness check catches two identical export rows both matching a single expected group. The explicit integer cast assumes the per-group total fits a signed $64$-bit integer.

For the production estimates, solve $n(5-0.5)>18$. Four reports cost $20$ seconds either way. Five cost $25$ seconds directly and $20.5$ seconds from the stored result including the build. The first strict saving is at five requests per refresh.

The [DuckDB COPY reference](https://duckdb.org/docs/2.0/sql/statements/copy.html) covers writing query results to files. For a shared report, write to a new version, validate it, then publish the version identifier together with its input snapshot and refresh time. A reader must be able to distinguish a complete old result from an incomplete new one. $\blacksquare$

## 31.3 Exercises

### Problem 31.3.1: Unequal finish lines

> [!abstract] Problem Statement
> A benchmark reports $80$ ms for pandas reading a CSV and returning a sorted frame, $2$ ms for Polars building a lazy query over Parquet, and $7$ ms for DuckDB creating a relation over an existing table. The user needs a sorted Python list of key and count pairs from a CSV. Design a fair end-to-end comparison and a separate comparison for a service that ingests once and answers $100$ requests per file. Specify the timed boundaries and evidence needed to declare a winner.

### Problem 31.3.2: Equivalent semantics

> [!abstract] Problem Statement
> Input (key, amount) is $(A,2),(A,\mathrm{null}),(B,\mathrm{null}),(\mathrm{null},5),(\mathrm{null},-5)$. Keep missing keys as a group, count all rows and known amounts separately, and return a missing sum when every amount is absent. Sort keys ascending with missing last. Implement the report in pandas, Polars, and DuckDB and define a common comparison that preserves each distinction.

### Problem 31.3.3: Refresh economics

> [!abstract] Problem Statement
> Building a table takes $75$ seconds after each source change. A fresh direct report takes $9$ seconds and reading the table takes $1.5$ seconds. Four successive refresh intervals see $0$, $5$, $12$, and $30$ requests. Compare direct execution, rebuilding eagerly every interval, and building once on the first request in each nonempty interval. Find the best achievable total with perfect foreknowledge and explain the first-request latency of each policy.

### Problem 31.3.4: Delivery under a hard budget

> [!abstract] Problem Statement
> A nightly job reads $250$ GB of partitioned Parquet and produces $35$ million rows with $80$ bytes of fixed-width payload per row. The Python service has a $2$ GiB process budget. One client needs all records for independent processing. A second needs only $200$ grouped totals. Design a delivery plan, including engine choice, storage boundaries, restart behavior, correctness checks, and a benchmark capable of disproving your resource assumptions.

---

# Skeleton Index

## 31.1 Reading execution plans

### Start at the leaves

- Define physical plan and operator cardinality. Distinguish estimates from observations.
- Compare `EXPLAIN` and `EXPLAIN ANALYZE` in terms of execution, returned data and side effects.
- Explain how to follow an execution tree. Interpret a scan, filter, projection, hash join, grouped aggregation, and sort.
- Distinguish the work performed by a scan from the data passed downstream. Explain how to detect pruning.

### Follow the row counts

- Define filter selectivity and join expansion. Derive the inner equality join cardinality and state the requirements of a fact lookup.
- Explain how to locate an estimation error and how to distinguish it from a violation of the data contract.

**Example: A four-row bill**

- Events have integer IDs $0$ through $9999$, zone equal to the remainder of the ID modulo $4$, and usage equal to the remainder modulo $10$. Prices as (zone, cents per unit) are $(0,10),(1,20),(1,22),(2,30),(3,40)$. Every event should be billed once. For IDs below $400$, join by zone and report count and total cents by zone in ascending order. Compare the estimated and measured plan. Can the bill be released?

### Read time in context

- Interpret operator timing under parallelism. Explain the significance of timing precision and workload size.
- Design measurements for execution, result transfer, and Python conversion.

**Example: A long wait for a short query**

- An analyzed read-only query reports $1.4$ seconds elapsed. The scan, join, and aggregation report $1.3$, $1.8$, and $0.5$ seconds of accumulated work respectively on four workers. The application takes $4.8$ seconds to produce a Python table on a separate ordinary run. Interpret these readings and design a measurement that separates result delivery from query execution.

### 31.1 Exercises

**Problem 31.1.1: A reassuring total**

- A fact table contains key frequencies $A:60$, $B:20$, $C:20$. A reference table contains $A$ once, $B$ twice and no $C$. Each fact has a unique ID and should be enriched once. Predict the output cardinality of inner and left joins, classify affected fact IDs by multiplicity, and write a SQL audit that also works on future batches.

**Problem 31.1.2: Two layouts**

- Two Parquet files each contain $10$ row groups of $1000$ rows. One stores integer keys $0$ through $9999$ in ascending order. The other stores the same keys grouped by last digit in increasing digit order and sorted within each group. Query keys in $[4200,4300)$. Determine which groups can be ruled out from min/max metadata alone in each file. Design a DuckDB experiment to compare the scans and explain what evidence would establish that pruning occurred.

**Problem 31.1.3: The slower improvement**

- In a four-worker profile the scan, join, and sort account for $3.0$, $6.0$, and $1.0$ seconds of accumulated work and the query takes $4.0$ seconds elapsed. A rewrite reports $2.5$, $3.0$, and $2.0$ seconds with $4.4$ seconds elapsed. Assess what can be concluded about the rewrite. Specify further measurements and a decision criterion for a latency-sensitive application.

**Problem 31.1.4: The first wrong estimate**

- Build $100000$ rows with integer IDs starting at zero and two Boolean flags that are both true exactly when the ID is divisible by $10$. Build a second table of the same size with the first flag unchanged and the second true exactly when the tens digit is zero. Query rows for which both flags are true. Derive the true counts, compare estimated and measured plans, and assess whether the estimates reveal sensitivity to dependence between columns.

## 31.2 Managing memory and disk

### Working state and blocking operations

- Define blocking and distinguish the timing of output from the size of retained state.
- Analyze the working memory of filters, counts, grouped aggregates, joins, sorts, and windows. Derive a first estimate for grouped state and explain its limitations.
- Determine the conditions for a correct aggregation before a join.

**Example: Pair totals without a pair table**

- Orders for accounts $A,A,B,C$ have amounts $100,250,80,20$ cents. Contacts belong to accounts $A,A,A,B,D$. For each account present on both sides, report the number of order–contact pairs and the sum of order amounts across those pairs. Compute both the direct join and a version that avoids constructing individual pairs. Establish when the rewrite is valid.

### Memory budgets and spilling

- Define spilling and explain its mechanism for ordering and joining.
- Explain how worker count, file layout, and available scan work interact.
- Distinguish buffer memory, process memory, temporary disk space, and spill traffic. State how to configure and measure them.

**Example: Did the sort spill?**

- Sort integer IDs from $0$ through $1199999$ by DuckDB's hash of the ID and then by ID. Use one worker, a private temporary directory with a $256$ MB ceiling, and fresh in-memory connections with $24$ MB and $128$ MB buffer budgets. Compare the measured buffer peak, temporary storage peak, and spilled bytes. Avoid returning the sorted rows to Python.

### When temporary storage is insufficient

- Explain the limits of larger-than-memory execution. Analyze the effects of group skew, multiple blocking stages, and operator support.
- Evaluate strategies for reducing peak memory throughout an analysis, including its consumer.

### 31.2 Exercises

**Problem 31.2.1: Group state under pressure**

- A grouped calculation has $8000000$ keys. A key occupies $16$ bytes, aggregate state $24$ bytes, and estimated per-entry overhead $40$ bytes. Four workers may each encounter every key. Compare fully disjoint and fully overlapping worker key sets under a $1.5$ GiB budget. Quantify what these calculations establish and identify what must still be measured.

**Problem 31.2.2: When the product breaks**

- For one account, orders (day, cents) are $(1,50),(4,90),(8,20)$ and contact days are $1,4,5,8,10$. A pair qualifies when the contact occurs strictly after the order and at most two days later. Return the qualifying count and sum of order amounts over qualifying pairs. Develop an exact method for multiple accounts with repeated contact days and compare its intermediate size with an unrestricted join.

**Problem 31.2.3: An inconclusive disk reading**

- A global sort reads $12$ million two-column records on eight workers. The process peaks at $2.6$ GB under a $2$ GB buffer limit and its temporary directory is empty immediately after the query. Assess whether the limit failed and whether the query spilled. Design a repeatable experiment to measure the effects of thread count and buffer budget separately.

**Problem 31.2.4: A hot account**

- A table has $40$ million records with fields account, event time, unique event ID, and $200$-byte message. One account owns $60\%$ of the records. A consumer requests each account's complete message history ordered by time and then ID. Available RAM is $3$ GiB and free scratch space is $30$ GiB. Evaluate delivering one concatenated string per account versus an ordered stream of records. Specify a feasible output contract, a validation strategy, and the remaining resource risks.

## 31.3 Choosing an execution engine

### Define equivalent work

- Define the starting and finishing boundaries of comparable benchmarks. Explain how to verify semantic equivalence across engines.
- Compare pandas, Polars, and DuckDB for different starting representations, computation patterns, and consumers.

### A reproducible comparison

- Distinguish cold and warm measurements. Specify how to account for run order, initialization, parallel resources, conversion costs, output size and timing variability.

**Example: One Parquet file, three implementations**

- Generate $120000$ events with IDs $i$ starting at zero. Set region to $i\bmod 4$, cents to $i\bmod 100$, and retain events where $i\bmod 3=0$. Write one Parquet input containing these three fields as region, cents, and a Boolean keep flag. Compare pandas, Polars, and DuckDB on computing retained counts and total cents per region. Return sorted Python integer triples. Exclude generation, imports, and connection creation. Warm each implementation and measure six runs per engine with rotating order.

### Decide what to materialize

- Define materialization. Compare views, temporary tables, persistent tables and file exports for reuse and portability.
- Derive the strict break-even request count for a reusable result. Analyze the conditions on the costs and explain the role of refresh frequency.
- Specify a safe direct export, validation, and publication procedure.

**Example: A reusable daily export**

- A source contains events (day, account, cents) $(1,A,50),(1,A,70),(1,B,30),(2,A,60),(2,B,10)$. Export one Parquet row per day and account with event count and total cents. Check key uniqueness, coverage and reconciliation, then return daily totals. For the production workload, building the export takes $18$ seconds, a direct report takes $5$ seconds and a report from the export takes $0.5$ seconds. Find the minimum number of requests per refresh that justifies the build on elapsed cost alone.

### 31.3 Exercises

**Problem 31.3.1: Unequal finish lines**

- A benchmark reports $80$ ms for pandas reading a CSV and returning a sorted frame, $2$ ms for Polars building a lazy query over Parquet, and $7$ ms for DuckDB creating a relation over an existing table. The user needs a sorted Python list of key and count pairs from a CSV. Design a fair end-to-end comparison and a separate comparison for a service that ingests once and answers $100$ requests per file. Specify the timed boundaries and evidence needed to declare a winner.

**Problem 31.3.2: Equivalent semantics**

- Input (key, amount) is $(A,2),(A,\mathrm{null}),(B,\mathrm{null}),(\mathrm{null},5),(\mathrm{null},-5)$. Keep missing keys as a group, count all rows and known amounts separately, and return a missing sum when every amount is absent. Sort keys ascending with missing last. Implement the report in pandas, Polars, and DuckDB and define a common comparison that preserves each distinction.

**Problem 31.3.3: Refresh economics**

- Building a table takes $75$ seconds after each source change. A fresh direct report takes $9$ seconds and reading the table takes $1.5$ seconds. Four successive refresh intervals see $0$, $5$, $12$, and $30$ requests. Compare direct execution, rebuilding eagerly every interval, and building once on the first request in each nonempty interval. Find the best achievable total with perfect foreknowledge and explain the first-request latency of each policy.

**Problem 31.3.4: Delivery under a hard budget**

- A nightly job reads $250$ GB of partitioned Parquet and produces $35$ million rows with $80$ bytes of fixed-width payload per row. The Python service has a $2$ GiB process budget. One client needs all records for independent processing. A second needs only $200$ grouped totals. Design a delivery plan, including engine choice, storage boundaries, restart behavior, correctness checks, and a benchmark capable of disproving your resource assumptions.
