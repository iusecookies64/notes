# 28.1 Building a lazy query

If you need only three columns from a large file, when should the reader learn that fact? With an eager read followed by a projection, the decision may come after the expensive work. A lazy scan gives the engine a chance to reason about the entire request.

*Code environment for this chapter — Polars 2.2.0. Each worked example runs independently.*

## Plans and materialization

> [!abstract] Definition: LazyFrame
> A LazyFrame represents a query plan describing how to produce tabular data. Materialization executes the necessary operations and makes their result available to a consumer.

`pl.read_parquet(path)` returns a DataFrame containing the requested data. `pl.scan_parquet(path)` returns a LazyFrame with a file source. Calling `.lazy()` on an existing DataFrame creates a plan starting from data already read. It can optimize subsequent transformations but cannot undo the original read. CSV and other supported formats have corresponding read and scan interfaces.

A chain of `filter`, `with_columns`, `select`, and `group_by` calls can extend a plan without materializing each intermediate. This makes small, composable Python functions practical. Each can accept and return a LazyFrame, leaving execution to a boundary where the desired output is known.

Use `collect_schema()` to resolve column names and types before committing to a full calculation. Resolution may need file metadata, a type-inference sample, or remote requests. Successful schema resolution says little about row counts, uniqueness, or whether every text field will parse successfully at execution. An absent column can fail during planning, while an invalid value in a late row can fail much later. See [Polars lazy API usage](https://docs.pola.rs/user-guide/lazy/using/).

## Choosing a consumer

`collect()` returns the full result as a DataFrame under ordinary synchronous use. This is convenient for a compact summary. A large returned table must still be represented in memory even if the upstream processing ran in batches.

`collect_batches(chunk_size=...)` provides DataFrame batches for an incremental consumer. Process each batch and discard it when possible. Keeping a Python list of every batch defeats much of the intended memory benefit. A requested chunk size should not be treated as a guarantee about internal operator memory or exact output batch boundaries.

A sink such as `sink_parquet` writes the result directly to storage. In the tested interface its ordinary call executes the sink. The output path, compression, schema, ordering, and handling of existing files are part of the delivery contract. For a reusable upstream plan, separate calls to collect and sink may each execute it. A LazyFrame variable does not promise a cached materialized result.

> [!example] Example: Three consumers of a single plan
> A temporary Parquet source contains route codes `["A","A","B","B","C"]` and delays $[3,8,4,\mathrm{null},10]$ ms. Select observed delays at least $4$ ms, retain a source-row key, and compare full collection, incremental counting, and direct Parquet output. Verify the resulting records.

**Solution:** Use a temporary directory for the source and result. Give each record an explicit identity before writing the source. This small equivalence test deliberately runs the query more than once.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import polars as pl
from polars.testing import assert_frame_equal

with TemporaryDirectory() as folder:
    source = Path(folder) / "source.parquet"
    target = Path(folder) / "qualified.parquet"
    pl.DataFrame({"route": list("AABBC"), "ms": [3, 8, 4, None, 10]}).with_row_index(
        "record").write_parquet(source)
    query = (pl.scan_parquet(source).filter(pl.col("ms") >= 4)
             .select("record", "route", "ms"))
    print(query.collect_schema())
    full = query.collect()
    count = sum(batch.height for batch in query.collect_batches(chunk_size=2))
    query.sink_parquet(target)
    assert_frame_equal(full, pl.read_parquet(target))
    assert count == full.height
    print(full.rows())
```

The output has a row index, a string route, and an integer delay. The records are `[(1, 'A', 8), (2, 'B', 4), (4, 'C', 10)]`. The null comparison did not pass the filter. The incremental consumer retained only a count, so it verifies height but cannot by itself establish equality of the records. $\blacksquare$

## 28.1 Exercises

### Problem 28.1.1: Late failure

> [!abstract] Problem Statement
> Construct a text-valued input with five valid integers and one malformed final string. Build a lazy strict conversion, inspect its schema, collect an initial preview, and collect the complete result. Document the stage at which each problem is detectable and explain why a preview cannot certify the input.

### Problem 28.1.2: Choosing the source

> [!abstract] Problem Statement
> A process reads a $40$-column Parquet file, converts the resulting DataFrame to lazy form, keeps three columns, and filters by a fourth. Compare this design with a scan-first plan and an eager read that explicitly requests selected columns. Identify which work is irrevocably complete at each boundary.

### Problem 28.1.3: Batch statistics

> [!abstract] Problem Statement
> A lazy result contains an unknown number of rows, one numeric column with missing entries, and a unique ID. Compute the mean and observed count through a batch consumer that retains no rows between batches. Provide deterministic test data with an all-null batch and an incomplete final batch. Establish agreement with full collection and define the all-null result.

### Problem 28.1.4: Delivery contract

> [!abstract] Problem Statement
> An overnight pipeline needs a complete file for downstream processing and a five-row dashboard of group counts. The source may change during the job. Design a workflow ensuring both products describe the same records. State where materialization occurs, how you verify agreement, and how a failure during writing affects what readers may consume.

---

# 28.2 Reading the optimizer's decisions

An optimized plan can look very different from the code you wrote. How can we tell whether moving a filter earlier is useful, legal, or both?

## What a plan records

> [!abstract] Definition: Logical and physical plans
> A logical plan describes the transformations required to produce a result. A physical plan describes the operators and execution strategy chosen to carry them out.

Use `query.explain(optimized=False)` for the unoptimized logical plan and `query.explain()` for the optimized plan. Trace input sources upward to the final result. For each operator record its required input fields, whether it changes height, and any ordering or grouping obligation. The textual representation is version-dependent. Compare operations and dependencies rather than relying on a particular string.

A plan describes intended work. Estimated row counts are not observed counts. A predicate attached to a scan means that the reader can apply the condition there. The actual amount of I/O saved depends on file format, layout, statistics, and how many records qualify.

## Three ways to push work toward a source

**Projection pushdown** requests only the source fields needed downstream. Start from output fields and work backward. A field used only to filter must be read unless metadata or partition information can answer the predicate. Derived columns contribute the dependencies of their expressions.

**Predicate pushdown** moves a condition closer to the source when doing so preserves meaning. In a columnar file, statistics may rule out entire row groups. A text reader may still need to traverse the input bytes. Whether fewer bytes are read and whether fewer rows enter later calculations are separate questions.

**Slice pushdown** moves a request for a limited number of rows toward the source. A prefix can move through an order-preserving row transformation. Applying the prefix before a selective filter can change which rows qualify. Applying it before a global sort can remove the eventual winners.

> [!theorem] Safe movement of a row filter
> Let $T$ be a total deterministic row transformation preserving one output row per input in input order. If predicate $P$ depends only on unchanged fields of each row, then filtering by $P$ commutes with $T$.

**Proof:** For each row $r$, the unchanged fields imply $P(T(r))=P(r)$. Both orders therefore retain the same rows and produce $T(r)$ for each retained row. The shared order assumption makes the output sequences identical. $\blacksquare$

A centered value depending on the population mean violates row independence. A strict parser that fails on a discarded row violates totality. A condition on a right-side field after a left join can remove unmatched rows, while applying it only to the right input can preserve those rows. These are reasons to verify semantics before manually rearranging operations.

## Other rewrites

Expression simplification can fold constant work and remove redundant logic. Common subexpression elimination can share a repeated calculation inside a projection. Common subplan elimination can reuse work when branches of a single plan read or derive the same intermediate table. Reuse may retain intermediate data and therefore affect peak memory.

Native expressions expose their dependencies. An arbitrary Python callback can obscure which columns or rows it requires. Treat optimizer configuration changes as experiments requiring equivalence tests. The [Polars optimizer guide](https://docs.pola.rs/user-guide/lazy/optimizations/) describes available transformations. Their presence in a particular plan depends on the query and engine.

> [!example] Example: A column that disappears only after filtering
> A file contains fields `site`, `ok`, `value`, and `extra`. The rows in those fields are `["A","B","A","A","B"]`, `[True,False,True,False,True]`, $[1,2,3,4,5]$, and five zeros respectively. Double each value, retain accepted rows, and return the first two site-and-double pairs. Which source fields does the optimized scan require?

**Solution:** The output depends on site and value, but the accepted subset also depends on the Boolean field. Compare the two plans before running the query.

```python
from tempfile import TemporaryDirectory
from pathlib import Path
import polars as pl

with TemporaryDirectory() as folder:
    path = Path(folder) / "events.parquet"
    pl.DataFrame({"site": list("ABAAB"), "ok": [True, False, True, False, True],
                  "value": [1, 2, 3, 4, 5], "extra": [0]*5}).write_parquet(path)
    q = (pl.scan_parquet(path).with_columns(double=2 * pl.col("value"))
         .filter(pl.col("ok")).select("site", "double").head(2))
    print(q.explain(optimized=False))
    print(q.explain())
    print(q.collect().rows())
```

In the tested version the optimized scan projects three of four columns and includes the acceptance predicate. The slice appears before the doubling calculation in execution order, while the scan supplies accepted rows. The result is `[('A', 2), ('A', 6)]`. A limit on the first two raw records would have supplied only one accepted record. $\blacksquare$

## 28.2 Exercises

### Problem 28.2.1: Dependency tracing

> [!abstract] Problem Statement
> A source contains timestamp, region, amount, tax, status, reviewer, and notes. The query filters paid records, derives gross from amount and tax, groups by region and calendar month, sums gross, and keeps the three largest totals. Predict the required source columns and identify how far a limit may safely move. Compare with an actual optimized plan from synthetic data.

### Problem 28.2.2: Order counterexamples

> [!abstract] Problem Statement
> Construct minimal tables showing how output changes if a limit moves ahead of a filter, a predicate moves ahead of a global mean subtraction, or a right-side predicate after a left join moves exclusively to the right input. State sufficient conditions that would make each rewrite safe.

### Problem 28.2.3: Equivalent expressions

> [!abstract] Problem Statement
> Create a plan that uses a nontrivial arithmetic expression in three output fields. Compare it with staged named calculations and with a Python callback implementation. Inspect plans, verify equality including null behavior, and explain what evidence would be needed to establish actual work reuse.

### Problem 28.2.4: File layout

> [!abstract] Problem Statement
> Two Parquet files contain identical records and row-group sizes. One is ordered by date while the other randomly mixes dates. Design a controlled experiment for a one-day filter, with and without an additional column projection. Predict which logical plan differences and file-level measurements could explain a timing difference. Avoid drawing I/O conclusions from wall time alone.

---

# 28.3 Resource-aware execution

Suppose a lazy query scans data in small batches but still exhausts memory. Which operation needs information that survives the current batch?

## State that crosses batch boundaries

A row filter or a simple projection can often process one batch at a time. A grouped sum can also consume batches incrementally, but it must retain partial totals. With $g$ distinct keys, even a simple implementation needs state related to $g$, the key widths, and the aggregate fields. A grouped list can retain nearly every input value. One enormous group can matter as much as a large group count.

A global ordering requires information across batches. An implementation might sort runs and merge them using temporary storage, or it might retain a substantial in-memory intermediate. A join can hold a build-side structure and produce many more matches than it reads. Chapter 27's key multiplicity calculation gives a useful estimate of that output before execution.

Request streaming with `collect(engine="streaming")`. The [Polars streaming guide](https://docs.pola.rs/user-guide/concepts/streaming/) describes supported execution strategies and possible in-memory fallbacks. In the tested release, `query.show_graph(plan_stage="physical", engine="streaming", raw_output=True, show=False)` returns the graph description as text. Use it to investigate potentially memory-intensive stages. Batch delivery or writing through a sink can reduce output retention without eliminating upstream state.

> [!warning] An execution request is not a memory bound
> Parallel workers, file buffers, hash tables, source data held by Python, and the materialized output can all be live together. Measure the exact plan and delivery mode under realistic key distributions.

## Measuring a pipeline

Start with semantic equivalence. Define the key, null matching policy, timestamp precision, category order, treatment of NaNs, and expected numerical tolerance. Sort on a complete key before comparing unordered outputs. If original order is part of the specification, check that order directly. `polars.testing.assert_frame_equal` checks schema and values and supports numerical tolerances.

Use `time.perf_counter` around actual execution, including result consumption when that is part of the workload. Report repeated measurements, input rows and bytes, output shape, engine setting, thread count, and cache conditions. For stage-level diagnosis, compare controlled variants or materialize selected boundaries and time each pass. This changes pushdown, cache behavior, and allocation. Subtracting two cumulative query times does not isolate an operator reliably.

On Linux, `resource.getrusage(resource.RUSAGE_SELF).ru_maxrss` reports the process's peak resident memory in KiB over its lifetime. Use a fresh process for each variant when comparing peaks. A high-water mark cannot decrease after an expensive earlier run. Python allocation trackers alone may miss native memory. `DataFrame.estimated_size()` estimates returned data size, a different quantity from the peak needed to produce it.

When a Python function is unavoidable, compare a native implementation on the same inputs and check null and type behavior. A batch callback can reduce Python crossings, but transforming arbitrary batches is valid only when concatenating independently transformed batches gives the intended result. A separate mean computed per batch seldom equals a global mean.

> [!example] Example: A measured equivalence check
> Create $100000$ integer IDs starting at zero. Group by the remainder modulo $100$, omit IDs divisible by $3$, and report each group's count and sum. Compare default and streaming execution, time both, and distinguish result payload from the Linux process peak.

**Solution:** Use a deterministic integer workload so reordering additions cannot introduce floating-point discrepancies. Sort the groups explicitly. Both variants run in one process here to demonstrate shared peak accounting, so this experiment cannot assign separate peaks.

```python
import resource
from time import perf_counter
from statistics import median
import polars as pl
from polars.testing import assert_frame_equal

data = pl.DataFrame({"id": range(100_000)})
q = (data.lazy().filter(pl.col("id") % 3 != 0)
     .with_columns(group=pl.col("id") % 100)
     .group_by("group").agg(pl.len().alias("n"), pl.col("id").sum().alias("total"))
     .sort("group"))
reference = q.collect()
for engine in ("auto", "streaming"):
    times = []
    for trial in range(4):
        start = perf_counter()
        result = q.collect(engine=engine)
        times.append(perf_counter() - start)
        assert_frame_equal(reference, result, check_exact=True)
    print(engine, "median seconds", median(times[1:]))
print(result.height, result["n"].sum(), result["total"].sum())
print("output bytes", result.estimated_size())
print("Linux peak KiB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

Both executions return $100$ groups with $66666$ retained rows and grand sum $3333266667$. The first trial for each setting is excluded from its timing summary. On the authoring run the output estimate was $2000$ bytes and the Linux peak was $94344$ KiB. Median times were about $0.87$ ms for automatic selection and $0.82$ ms for the streaming request. The automatic setting can itself select streaming, so these labels need not represent distinct engines. The process peak includes Python, libraries, the source, and all earlier calculations. Timing rankings on this small in-memory input do not predict scan performance on disk. $\blacksquare$

## 28.3 Exercises

### Problem 28.3.1: State budget

> [!abstract] Problem Statement
> A stream of $200$ million rows has $8$ million distinct keys. A hypothetical partial-sum implementation retains $24$ bytes of key data, $16$ bytes of aggregates, and $32$ bytes of overhead per distinct key. Estimate total state in MiB, compare with a $512$ MiB allowance, and explain how the analysis changes for a list of all measurements per key.

### Problem 28.3.2: Join amplification

> [!abstract] Problem Statement
> A left table has $50000$ rows with key A and $200$ with key B. A right table has $3000$ rows with A and $20$ with B. Estimate inner-join payload at $40$ bytes per output row. Design one alternative when only existence matters and another when the goal is a per-key sum over all matched pairs. State assumptions and verify both on a scaled-down input.

### Problem 28.3.3: Benchmark design

> [!abstract] Problem Statement
> Two candidate plans read the same Parquet files. One sorts all data before filtering. Another filters before sorting. The user requires a complete deterministic order and exact agreement on null placement. Construct a controlled benchmark with separate process peaks, repeated timings, input and output checks, and a way to tell if the optimizer produces equivalent plans. Explain the consequences of a nonunique sort key.

### Problem 28.3.4: Batch correctness

> [!abstract] Problem Statement
> A callback replaces each value by its deviation from the mean of its batch. The requested output is deviation from the global mean of observed values. Construct data showing sensitivity to batch boundaries including a null-only batch, specify a correct scalable alternative, and verify invariance under three batch sizes. Include a policy for an entirely null input.

---

# Skeleton Index

## 28.1 Building a lazy query

### Plans and materialization

- Define lazy plans and materialization. Compare eager reads, file scans, and in-memory lazy sources.
- Explain how to compose transformations and what schema resolution can and cannot establish.

### Choosing a consumer

- Compare materialization, batch iteration, and direct file output by ownership and memory.
- Explain why separate consumers can repeat work and how output requirements influence the choice.

**Example: Three consumers of a single plan**

- A temporary Parquet source contains route codes `["A","A","B","B","C"]` and delays $[3,8,4,\mathrm{null},10]$ ms. Select observed delays at least $4$ ms, retain a source-row key, and compare full collection, incremental counting, and direct Parquet output. Verify the resulting records.

### 28.1 Exercises

**Problem 28.1.1: Late failure**

- Construct a text-valued input with five valid integers and one malformed final string. Build a lazy strict conversion, inspect its schema, collect an initial preview, and collect the complete result. Document the stage at which each problem is detectable and explain why a preview cannot certify the input.

**Problem 28.1.2: Choosing the source**

- A process reads a $40$-column Parquet file, converts the resulting DataFrame to lazy form, keeps three columns, and filters by a fourth. Compare this design with a scan-first plan and an eager read that explicitly requests selected columns. Identify which work is irrevocably complete at each boundary.

**Problem 28.1.3: Batch statistics**

- A lazy result contains an unknown number of rows, one numeric column with missing entries, and a unique ID. Compute the mean and observed count through a batch consumer that retains no rows between batches. Provide deterministic test data with an all-null batch and an incomplete final batch. Establish agreement with full collection and define the all-null result.

**Problem 28.1.4: Delivery contract**

- An overnight pipeline needs a complete file for downstream processing and a five-row dashboard of group counts. The source may change during the job. Design a workflow ensuring both products describe the same records. State where materialization occurs, how you verify agreement, and how a failure during writing affects what readers may consume.

## 28.2 Reading the optimizer's decisions

### What a plan records

- Define logical and physical plans and explain how to trace an operator's dependencies.
- Distinguish estimated work, planned scan filtering, and measured I/O.

### Three ways to push work toward a source

- Derive required scan columns and distinguish the potential effects of projection, predicate, and slice pushdown.
- State and prove sufficient conditions under which filtering commutes with a transformation.
- Analyze the limits imposed by population statistics, partial functions, joins, sorting, and selective filters.

### Other rewrites

- Distinguish expression simplification, repeated expressions, and shared subplans.
- Assess how opacity and reuse affect optimization opportunities and memory.

**Example: A column that disappears only after filtering**

- A file contains fields `site`, `ok`, `value`, and `extra`. The rows in those fields are `["A","B","A","A","B"]`, `[True,False,True,False,True]`, $[1,2,3,4,5]$, and five zeros respectively. Double each value, retain accepted rows, and return the first two site-and-double pairs. Which source fields does the optimized scan require?

### 28.2 Exercises

**Problem 28.2.1: Dependency tracing**

- A source contains timestamp, region, amount, tax, status, reviewer, and notes. The query filters paid records, derives gross from amount and tax, groups by region and calendar month, sums gross, and keeps the three largest totals. Predict the required source columns and identify how far a limit may safely move. Compare with an actual optimized plan from synthetic data.

**Problem 28.2.2: Order counterexamples**

- Construct minimal tables showing how output changes if a limit moves ahead of a filter, a predicate moves ahead of a global mean subtraction, or a right-side predicate after a left join moves exclusively to the right input. State sufficient conditions that would make each rewrite safe.

**Problem 28.2.3: Equivalent expressions**

- Create a plan that uses a nontrivial arithmetic expression in three output fields. Compare it with staged named calculations and with a Python callback implementation. Inspect plans, verify equality including null behavior, and explain what evidence would be needed to establish actual work reuse.

**Problem 28.2.4: File layout**

- Two Parquet files contain identical records and row-group sizes. One is ordered by date while the other randomly mixes dates. Design a controlled experiment for a one-day filter, with and without an additional column projection. Predict which logical plan differences and file-level measurements could explain a timing difference. Avoid drawing I/O conclusions from wall time alone.

## 28.3 Resource-aware execution

### State that crosses batch boundaries

- Classify filters, grouped reductions, list aggregation, sorting, and joins by the state they retain.
- Explain how to request streaming, inspect a physical plan, and identify why output batching alone may be insufficient.

### Measuring a pipeline

- Design a correctness comparison with explicit ordering, types, nulls, and numerical tolerances.
- Explain how to time consumption, diagnose stages, and distinguish process peak memory from returned data size.
- Analyze Python callbacks, batching, and global dependencies.

**Example: A measured equivalence check**

- Create $100000$ integer IDs starting at zero. Group by the remainder modulo $100$, omit IDs divisible by $3$, and report each group's count and sum. Compare default and streaming execution, time both, and distinguish result payload from the Linux process peak.

### 28.3 Exercises

**Problem 28.3.1: State budget**

- A stream of $200$ million rows has $8$ million distinct keys. A hypothetical partial-sum implementation retains $24$ bytes of key data, $16$ bytes of aggregates, and $32$ bytes of overhead per distinct key. Estimate total state in MiB, compare with a $512$ MiB allowance, and explain how the analysis changes for a list of all measurements per key.

**Problem 28.3.2: Join amplification**

- A left table has $50000$ rows with key A and $200$ with key B. A right table has $3000$ rows with A and $20$ with B. Estimate inner-join payload at $40$ bytes per output row. Design one alternative when only existence matters and another when the goal is a per-key sum over all matched pairs. State assumptions and verify both on a scaled-down input.

**Problem 28.3.3: Benchmark design**

- Two candidate plans read the same Parquet files. One sorts all data before filtering. Another filters before sorting. The user requires a complete deterministic order and exact agreement on null placement. Construct a controlled benchmark with separate process peaks, repeated timings, input and output checks, and a way to tell if the optimizer produces equivalent plans. Explain the consequences of a nonunique sort key.

**Problem 28.3.4: Batch correctness**

- A callback replaces each value by its deviation from the mean of its batch. The requested output is deviation from the global mean of observed values. Construct data showing sensitivity to batch boundaries including a null-only batch, specify a correct scalable alternative, and verify invariance under three batch sizes. Include a policy for an entirely null input.
