# 30.1 Advanced aggregation

Two dashboards agree on the number of orders and disagree on the average order value. Did they summarize the same population, at the same grain, with the same treatment of missing values?

The examples run independently. Tested with Python $3.11.15$ and DuckDB $2.0.1$. Interoperability examples use pandas $3.1.0$, Polars $2.2.0$, and PyArrow $26.0.1$.

## One scan, several populations

In Chapter $10$ you built denominators explicitly in pandas. SQL gives each aggregate its own optional `FILTER` clause. A `WHERE` clause removes records before every aggregate sees them. By comparison, `count(*) FILTER (WHERE status = 'paid')` changes just the population used for that count. A store with only unpaid orders can still appear in the same report with a paid count of zero.

| Expression | What contributes |
| --- | --- |
| `count(*)` | Every row in the current group |
| `count(cost)` | Rows with a known cost |
| `count(DISTINCT buyer)` | Distinct non-null buyer identifiers |
| `sum(cost) FILTER (WHERE passed)` | Known costs among rows whose condition is true |
| `list(id ORDER BY cost DESC, id)` | IDs ordered within the aggregate |

Most numerical aggregates ignore null inputs. An empty sum returns null, while an empty count returns zero. `list`, `first`, and `last` can retain nulls, so specify a filter when your goal is the first known observation. `CASE WHEN ... THEN 1 ELSE 0 END` folds unknown conditions into the alternative branch. That may change the denominator if you average the indicator. Carry known-outcome counts and use `NULLIF(denominator, 0)` when no rate is defined.

For sorted values indexed from zero, `quantile_cont(x, p)` interpolates at position $p(n-1)$. `quantile_disc` selects an observed value according to the empirical cumulative distribution. An interpolated midpoint can be meaningful for a duration but awkward for a discrete priority level. An outer `ORDER BY` controls output groups. Specify ordering inside the aggregate for lists and other order-sensitive summaries.

Use integer minor units or an appropriate `DECIMAL` type for exact base-ten totals and inspect the type produced by later arithmetic. Division of decimals can return floating-point values. Floating sums can vary with accumulation order. DuckDB provides `fsum` for compensated summation, which reduces some rounding error but still depends on order. See the [aggregate function reference](https://duckdb.org/docs/2.0/sql/functions/aggregates.html).

> [!example] Example: A queue with unresolved jobs
> Jobs (queue, ID, operator, delay in seconds, passed) are $(A,1,u,5,1),(A,2,u,8,0),(A,3,v,12,1),(A,4,\varnothing,19,\varnothing),(B,5,w,7,\varnothing)$. Report attempts, distinct known operators, known outcomes, pass rate among known outcomes, both median conventions over all delays, and passing IDs by decreasing delay with ID as a tie-breaker.

**Solution:** Leave all rows in scope for the queue statistics. Restrict only the success numerator and the list of successful jobs.

```python
import duckdb

with duckdb.connect() as con:
    rows = con.sql("""
        WITH jobs(q, id, op, delay, passed) AS (
            VALUES ('A',1,'u',5,1), ('A',2,'u',8,0), ('A',3,'v',12,1),
                   ('A',4,NULL,19,NULL), ('B',5,'w',7,NULL)
        )
        SELECT q, count(*), count(DISTINCT op), count(passed),
               count(*) FILTER (WHERE passed = 1) / nullif(count(passed), 0) AS rate,
               quantile_cont(delay, 0.5), quantile_disc(delay, 0.5),
               list(id ORDER BY delay DESC, id) FILTER (WHERE passed = 1)
        FROM jobs GROUP BY q ORDER BY q
    """).fetchall()
print(rows)
```

Queue $A$ has four jobs, two distinct known operators, and three resolved outcomes. Its rate is $2/3$. The continuous median is $10$, the discrete median is $8$, and the passing IDs are $[3,1]$. Queue $B$ has one job and no resolution. Its rate and list are null, while both medians equal $7$. $\blacksquare$

## Several grains in one result

A weekly report may need individual store totals, region subtotals, and one overall total. Writing separate queries risks drifting predicates. `GROUP BY GROUPING SETS ((region, store), (region), ())` states the three required grains together. The empty tuple requests the grand total. `ROLLUP(region, store)` expands to these prefixes. A cube also includes the independent store-only grouping, which is sensible only if the store key has meaning across regions.

A column removed by a grouping set appears as null in that output row. A source record may already have a null in the same column. `grouping(column)` indicates whether a key was aggregated away. `grouping_id(region, store)` packs such flags into a bit mask with the last argument contributing the least significant bit. Name the levels before plotting or exporting. See [DuckDB grouping sets](https://duckdb.org/docs/2.0/sql/query_syntax/grouping_sets.html).

For additive measures, each complete level should reconcile independently to the base total. Adding across levels counts the same facts repeatedly. Distinct users, ratios, and medians may need to be recomputed at each grain even when ordinary sums reconcile.

> [!example] Example: A subtotal that resembles a missing store
> Sales (region, store, units) are $(E,a,5),(E,\varnothing,3),(W,b,7)$. Return store totals, region subtotals, and a grand total. Distinguish the real missing store from a subtotal and reconcile the units.

**Solution:** Retain the grouping metadata in the result instead of replacing every null with the same display string.

```python
import duckdb

with duckdb.connect() as con:
    rows = con.sql("""
        WITH sales(region, store, units) AS (
            VALUES ('E','a',5), ('E',NULL,3), ('W','b',7)
        )
        SELECT region, store, grouping_id(region, store) AS level_id,
               sum(units) AS units
        FROM sales GROUP BY ROLLUP(region, store)
        ORDER BY level_id, region, store NULLS LAST
    """).fetchall()
print(rows)
assert all(sum(row[3] for row in rows if row[2] == k) == 15 for k in (0, 1, 3))
```

The real missing store is at level $0$ with $3$ units. The east subtotal at level $1$ has $8$ units. The grand total at level $3$ is $15$. Summing the entire output would produce $45$, a consequence of mixing three complete levels. $\blacksquare$

## 30.1 Exercises

### Problem 30.1.1: Three denominators

> [!abstract] Problem Statement
> Records (site, user, outcome) are $(A,u,1),(A,u,0),(A,v,\varnothing),(A,\varnothing,1),(B,w,\varnothing)$. Compute success fractions per attempt, per resolved attempt, and per distinct known user with at least one resolved attempt. A user succeeds if any of their resolved attempts succeeds. Preserve sites with undefined metrics. Explain how missing IDs and unresolved attempts enter each denominator.

### Problem 30.1.2: A reproducible percentile report

> [!abstract] Problem Statement
> Durations (job, seconds) are $(b,7),(a,7),(c,12),(d,18),(e,31),(f,42)$. Compute continuous and discrete quartiles by hand and in SQL. Return job IDs ordered by duration descending, then alphabetical ID. Verify identical results under an input permutation and justify the choice of percentile convention for a service guarantee.

### Problem 30.1.3: Overlapping customers

> [!abstract] Problem Statement
> Sales (region, store, customer, amount) are $(E,a,x,10),(E,b,x,20),(E,\varnothing,y,5),(W,c,y,7),(W,c,z,8)$. Report amount, unique customers, and average amount per unique customer for store, regional, and grand-total levels. Identify which statistics reconcile by simple addition and quantify each discrepancy. Keep unknown stores separate from subtotals.

### Problem 30.1.4: A numerical contract

> [!abstract] Problem Statement
> A ledger contains one entry of $10^{16}$ cents, $1{,}000$ entries of one cent each, and one entry of $-10^{16}$ cents. Compute the exact total and compare integer, decimal, floating, and compensated sums under two explicit accumulation orders. Explain which conclusions depend on the implementation. Propose a schema and verification rule for totals and average amounts.

---

# 30.2 Window queries

How can a row carry its own measurement, a running total, and its position within a group without joining several summary tables back to the source?

## Partition, ordering, and frame

> [!abstract] Definition: Window calculation
> A window calculation associates a value with each input row using a specified collection of related rows. A partition identifies the population, the ordering establishes sequence or peers, and the frame selects the portion visible to a frame-sensitive function.

In `sum(amount) OVER (PARTITION BY account ORDER BY t)`, each account has its own history. An ordered aggregate without an explicit frame normally sees the range from the beginning of the partition through the current ordering value, including its peers. With no window ordering the default covers the entire partition. The final query's `ORDER BY` controls presentation independently.

`ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` means this record and at most two predecessors in the chosen order. It requires a meaningful tie-breaker if timestamps can tie. `RANGE BETWEEN 2 PRECEDING AND CURRENT ROW` with a numeric minute key uses the last two minutes including both endpoints. With timestamps, use an interval such as `INTERVAL '2 minutes' PRECEDING`. A value-offset range needs an appropriate ordering expression for the subtraction.

If simultaneous rows should share a result, make them peers by ordering the time window on time alone. If they represent a sequence, order by time and a stable sequence key for a row frame. Inventing a sequence within a timestamp might produce deterministic but historically invalid features. DuckDB also supports `EXCLUDE GROUP` to exclude the current row and all its ordering peers from the frame. See [window functions](https://duckdb.org/docs/2.0/sql/functions/window_functions.html).

> [!example] Example: A tie at the window boundary
> One account has transactions (ID, minute, amount) $(1,0,4),(2,2,5),(3,2,7),(4,5,9)$. Compute the sum of the last two records including the current one, the sum over the last two minutes inclusive, and the sum in that same time range strictly before the current minute. Order simultaneous records by ID only for the record-based rule.

**Solution:** Use three explicit frames. The first operates on record positions. The other two keep equal times together.

```python
import duckdb

with duckdb.connect() as con:
    rows = con.sql("""
        WITH tx(id, t, amount) AS (VALUES (1,0,4),(2,2,5),(3,2,7),(4,5,9))
        SELECT id,
          sum(amount) OVER (ORDER BY t, id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW),
          sum(amount) OVER (ORDER BY t RANGE BETWEEN 2 PRECEDING AND CURRENT ROW),
          sum(amount) OVER (ORDER BY t RANGE BETWEEN 2 PRECEDING AND CURRENT ROW
                            EXCLUDE GROUP)
        FROM tx ORDER BY id
    """).fetchall()
print(rows)
```

The positional sums are $[4,9,12,16]$. The inclusive time sums are $[4,16,16,9]$. Strictly earlier sums are $[\text{null},4,4,\text{null}]$. No row at minute $2$ can see a same-minute transaction under the last rule. Minute $5$ has no earlier event within two minutes. $\blacksquare$

## Ranking, offsets, and filtering

`row_number()` assigns successive positions. Use a total order for exactly one reproducible winner. `rank()` gives ties the same position and leaves gaps afterward. `dense_rank()` assigns consecutive positions to distinct ordering values. If score ties matter, adding a unique ID to the rank ordering breaks those ties. Put that secondary ordering in the final output or in a separate `row_number` calculation instead.

`lag(x)` and `lead(x)` normally refer to the adjacent record in the partition ordering and return null when the requested record is absent. A missing measurement and an absent predecessor may therefore need separate flags. `first_value` and `last_value` are frame-sensitive. To obtain the final record's value on every row, order by a deterministic sequence and specify `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`. The default frame often ends much earlier. A future last value is inappropriate for a historical prediction feature.

The logical population changes as the statement proceeds. `WHERE` filters rows before grouping and window evaluation. `HAVING` filters groups after aggregation. [QUALIFY](https://duckdb.org/docs/2.0/sql/query_syntax/qualify.html) filters after window evaluation. If the best score must come from eligible attempts, remove ineligible attempts before ranking. If you need to ask whether the overall winner was eligible, inspect eligibility afterward. These are different questions even when the output columns look identical.

> [!example] Example: Ranking only supported averages
> In one region, store $a$ sells units $[7,9]$, store $b$ sells $[8,8]$, store $c$ sells $[15]$, and store $d$ sells $[5,7,-2]$. Negative rows are returns. Exclude returns, require two qualifying sales, then select all stores tied for the highest mean. Also report their first-sale units in the given within-store order.

**Solution:** Attach the sequence to each sale and perform the ordered retrieval within the aggregate. Rank the resulting eligible stores without adding a tie-breaker to the score.

```python
import duckdb

with duckdb.connect() as con:
    print(con.sql("""
        WITH sales(store, seq, units) AS (
            VALUES ('a',1,7),('a',2,9),('b',1,8),('b',2,8),
                   ('c',1,15),('d',1,5),('d',2,7),('d',3,-2)
        )
        SELECT store, avg(units) AS mean_units, first(units ORDER BY seq) AS first_units
        FROM sales WHERE units >= 0
        GROUP BY store HAVING count(*) >= 2
        QUALIFY rank() OVER (ORDER BY avg(units) DESC) = 1
        ORDER BY store
    """).fetchall())
```

Stores $a$ and $b$ both average $8$ units, with first sales of $7$ and $8$. Store $c$ would have won before the support requirement, but its single qualifying sale is insufficient. The final alphabetical order keeps the tie intact. $\blacksquare$

## 30.2 Exercises

### Problem 30.2.1: A point-in-time report

> [!abstract] Problem Statement
> Rows (account, minute, sequence, amount) are $(a,1,1,3),(a,3,2,8),(a,3,3,5),(b,3,1,10),(a,7,4,6),(b,7,2,2)$. For every row compute the previous record's amount, the cumulative account sum through the current sequence, and the total for the previous four minutes including the lower endpoint but excluding all simultaneous records. Derive each result manually and verify it in SQL.

### Problem 30.2.2: A final value too early

> [!abstract] Problem Statement
> A device reports (minute, sequence, status) $(1,1,A),(2,2,B),(2,3,C),(5,4,D)$. Compare the last value under time-only default framing, sequence-resolved default framing, and the entire partition. Explain which results are guaranteed under unspecified peer order. Construct a deterministic historical status and a separate retrospective final status.

### Problem 30.2.3: Eligibility and winners

> [!abstract] Problem Statement
> Candidate rows (team, ID, score, eligible) are $(X,a,9,0),(X,b,8,1),(X,c,8,1),(X,d,7,1),(Y,e,6,1),(Y,f,6,0)$. Compare the top two eligible places with all boundary ties, the top two distinct eligible scores, and eligible members of the original top two positions with alphabetical tie-breaking. Explain every differing membership.

### Problem 30.2.4: Two grains

> [!abstract] Problem Statement
> A product has daily totals $[1,5,7,6,12]$ built from daily transaction counts $[1,2,1,3,2]$. Construct two different nonnegative integer transaction tables meeting both constraints. Compute the trailing three-day mean of daily totals and the trailing three-transaction mean in deterministic order for both tables. Establish which outputs are identifiable from the original summaries and justify your answer.

---

# 30.3 Analytical joins and reshaping

When matching a decision to a lookup table, should the lookup provide a yes-or-no answer, one applicable row, or every matching interval?

## Existence, time, and range

A `SEMI JOIN` keeps each left row for which at least one right match exists. An `ANTI JOIN` keeps each left row with no match. A duplicated right key cannot replicate the left output in either case. Under ordinary equality, a null left key has no equal right key, so it survives an anti join. If unknown keys belong in a quarantine, separate them first. A nullable `NOT IN` subquery can yield unknown when no matching value is found and the candidate list includes null. A correlated `NOT EXISTS` with an explicit predicate states the intended condition more directly.

For a prior measurement, `ASOF LEFT JOIN` can select at most one preceding right row per left observation. Use equality for the entity and `decision >= published` for an inclusive deadline, or `>` for a strict one. Resolve duplicate publication times in a prior stage. Test age after choosing the candidate, preserving left rows with no usable match. Filtering the final table by a right-side condition can inadvertently drop unmatched rows.

For a validity interval, write both bounds explicitly, for example `start_time <= t AND t < end_time`. An ordinary range join returns every matching interval. Overlaps may produce multiple rows, even if all starting times are unique. State whether overlaps are meaningful or erroneous. See [DuckDB joins](https://duckdb.org/docs/2.0/sql/query_syntax/from.html).

A [common table expression](https://duckdb.org/docs/2.0/sql/query_syntax/with.html) gives a name to a stage inside one statement. Use each stage to expose a grain such as one revision per publication or one reading per decision. During development, replace the final selection with counts grouped by the expected key. A named stage alone is no guarantee of a particular physical execution strategy.

> [!example] Example: One eligible revision
> Decision minutes for device $a$ are $[2,5,9,13]$. Readings (publication minute, revision, value) are $(2,1,7),(5,1,10),(5,2,12),(9,1,18)$. Use the highest revision per publication, require strictly earlier publication, and permit an age of at most three minutes. Retain every decision and display the closest prior publication even if stale.

**Solution:** Separate revision choice, temporal matching, and freshness. Keeping the original publication on a stale match makes the missing feature diagnosable.

```python
import duckdb

with duckdb.connect() as con:
    rows = con.sql("""
        WITH decisions(device, t) AS (
            VALUES ('a',2),('a',5),('a',9),('a',13)
        ), revisions(device, published, rev, reading) AS (
            VALUES ('a',2,1,7),('a',5,1,10),('a',5,2,12),('a',9,1,18)
        ), current_revision AS (
            SELECT * FROM revisions
            QUALIFY row_number() OVER (
                PARTITION BY device, published ORDER BY rev DESC) = 1
        )
        SELECT d.t, r.published,
               CASE WHEN d.t - r.published <= 3 THEN r.reading END AS feature
        FROM decisions d ASOF LEFT JOIN current_revision r
          ON d.device = r.device AND d.t > r.published
        ORDER BY d.t
    """).fetchall()
print(rows)
```

The first decision has no prior publication. Minute $5$ receives $7$ from minute $2$. Minute $9$ finds the revised minute-$5$ reading but its age is $4$, and minute $13$ likewise finds a stale reading from minute $9$. The last two rows retain the prior time with a null feature. $\blacksquare$

## Nested and rectangular forms

A DuckDB `LIST` holds a sequence of values. A `STRUCT` holds named fields. A list of structs is useful for preserving the association between a product and its quantity. In a select list, `unnest(items)` expands the list into rows. `unnest` on a struct expands fields into columns. Preserve the parent key and, when sequence matters, `generate_subscripts(items, 1)` for one-based element positions.

Multiple select-list unnests expand side by side, padding a shorter list with nulls. Independent cross joins against unnested lists instead form combinations. A lone null or empty list contributes zero child rows to a select-list unnest. pandas `explode` may retain an empty parent as a missing placeholder. Decide whether a child table or a parent report is wanted before comparing row counts. See the [unnesting reference](https://duckdb.org/docs/2.0/sql/query_syntax/unnest.html).

[PIVOT](https://duckdb.org/docs/2.0/sql/statements/pivot.html) moves selected values into column names and uses an aggregate for collisions. Name grouping columns explicitly, or retained identifiers may create a finer grain than intended. [UNPIVOT](https://duckdb.org/docs/2.0/sql/statements/unpivot.html) restores a variable column and a value column. Decide whether null cells should survive. Even when shape is restored, earlier aggregation may have erased duplicates.

For cross-engine checks, compare the same row keys, ordering, dtypes, units, and null policy. pandas merges can match null keys while SQL equality does not. SQL output order is unspecified without an ordering clause. Sort by a complete key and compare exact counts before applying tolerances to floating quantities.

> [!example] Example: From baskets to a product matrix
> Store $a$ has one basket with items $(x,2),(y,1),(x,3)$. Store $b$ has one basket with $(y,4)$. Store $c$ has an empty basket. Construct store totals by product $x,y$, retaining every store. A missing product in a known basket means zero units. Verify the result against a pandas calculation.

**Solution:** Keep a separate store roster before unnesting. Pivot only actual line items, then join the totals back to the roster.

```python
import duckdb
import pandas as pd

with duckdb.connect() as con:
    out = con.sql("""
        WITH baskets(store, items) AS (
            VALUES ('a', [{'sku':'x','qty':2}, {'sku':'y','qty':1}, {'sku':'x','qty':3}]),
                   ('b', [{'sku':'y','qty':4}]), ('c', [])
        ), lines AS (
            SELECT store, unnest(items) AS item FROM baskets
        ), flat AS (
            SELECT store, item.sku AS sku, item.qty AS qty FROM lines
        ), totals AS (
            PIVOT flat ON sku IN ('x','y') USING sum(qty) GROUP BY store
        )
        SELECT store, coalesce(x,0)::BIGINT AS x, coalesce(y,0)::BIGINT AS y
        FROM (SELECT DISTINCT store FROM baskets) LEFT JOIN totals USING (store)
        ORDER BY store
    """).df()
lines = pd.DataFrame({"store": list("aaab"), "sku": list("xyxy"), "qty": [2,1,3,4]})
reference = (lines.groupby(["store","sku"]).qty.sum().unstack(fill_value=0)
             .reindex(["a","b","c"], fill_value=0))
assert out.store.tolist() == reference.index.tolist()
assert out[["x","y"]].to_numpy().tolist() == reference.to_numpy().tolist()
print(out)
```

The store rows are $a:(5,1)$, $b:(0,4)$, and $c:(0,0)$. The two lines for product $x$ at store $a$ have become one total. Unpivoting this matrix cannot recover the original quantities $2$ and $3$. $\blacksquare$

## 30.3 Exercises

### Problem 30.3.1: Membership and missing IDs

> [!abstract] Problem Statement
> A left table has IDs $[a,a,b,c,\varnothing]$ in that order and a reference has IDs $[a,a,c,\varnothing]$. Compare ordinary inner, semi, anti, and nullable exclusion queries under equality. Preserve left row identity. Verify which operations partition the original rows and specify a separate policy that quarantines unknown IDs.

### Problem 30.3.2: Overlapping validity

> [!abstract] Problem Statement
> Contracts for one customer apply on day intervals $[0,4),[3,7),[8,10)$. Events occur at days $[0,3,4,7,8,10]$. Return all applicable contracts per event and separately the most recently started applicable contract. Preserve unmatched events. Compare both outputs with an as-of join on contract start alone and explain all differences.

### Problem 30.3.3: Paired lists

> [!abstract] Problem Statement
> Three orders have item and quantity lists $([a,b],[2,3])$, $([a,c],[5])$, and $([],[])$. Determine the outcomes of side-by-side unnesting and separate product expansion. Build a validated line table preserving item positions, audit invalid orders, and reconstruct valid orders including empty ones. Compare your policy with pandas multi-column explosion.

### Problem 30.3.4: A reversible pivot

> [!abstract] Problem Statement
> The long table (station, day, reading) contains $(a,1,3),(a,1,5),(a,2,\varnothing),(b,2,0)$. Build a station-by-day report preserving the distinction between absent combinations, missing measurements, and observed zero. Construct a separate representation that can be pivoted and unpivoted back to the original rows, including their input sequence. Verify equivalence independently in pandas.

---

# Skeleton Index

## 30.1 Advanced aggregation

### One scan, several populations

- Distinguish input filtering from per-aggregate filtering.
- Compare row counts, known values, distinct values, and conditional counts under SQL null semantics.
- Describe continuous and discrete quantiles, deterministic ordered aggregation, and numerical precision choices.

**Example: A queue with unresolved jobs**

- Jobs (queue, ID, operator, delay in seconds, passed) are $(A,1,u,5,1),(A,2,u,8,0),(A,3,v,12,1),(A,4,\varnothing,19,\varnothing),(B,5,w,7,\varnothing)$. Report attempts, distinct known operators, known outcomes, pass rate among known outcomes, both median conventions over all delays, and passing IDs by decreasing delay with ID as a tie-breaker.

### Several grains in one result

- Define a grouping set and expand a rollup into its constituent grains.
- Explain how grouping metadata distinguishes subtotals from actual null keys.
- State how to reconcile a mixed-grain result without double counting.

**Example: A subtotal that resembles a missing store**

- Sales (region, store, units) are $(E,a,5),(E,\varnothing,3),(W,b,7)$. Return store totals, region subtotals, and a grand total. Distinguish the real missing store from a subtotal and reconcile the units.

### 30.1 Exercises

**Problem 30.1.1: Three denominators**

- Records (site, user, outcome) are $(A,u,1),(A,u,0),(A,v,\varnothing),(A,\varnothing,1),(B,w,\varnothing)$. Compute success fractions per attempt, per resolved attempt, and per distinct known user with at least one resolved attempt. A user succeeds if any of their resolved attempts succeeds. Preserve sites with undefined metrics. Explain how missing IDs and unresolved attempts enter each denominator.

**Problem 30.1.2: A reproducible percentile report**

- Durations (job, seconds) are $(b,7),(a,7),(c,12),(d,18),(e,31),(f,42)$. Compute continuous and discrete quartiles by hand and in SQL. Return job IDs ordered by duration descending, then alphabetical ID. Verify identical results under an input permutation and justify the choice of percentile convention for a service guarantee.

**Problem 30.1.3: Overlapping customers**

- Sales (region, store, customer, amount) are $(E,a,x,10),(E,b,x,20),(E,\varnothing,y,5),(W,c,y,7),(W,c,z,8)$. Report amount, unique customers, and average amount per unique customer for store, regional, and grand-total levels. Identify which statistics reconcile by simple addition and quantify each discrepancy. Keep unknown stores separate from subtotals.

**Problem 30.1.4: A numerical contract**

- A ledger contains one entry of $10^{16}$ cents, $1{,}000$ entries of one cent each, and one entry of $-10^{16}$ cents. Compute the exact total and compare integer, decimal, floating, and compensated sums under two explicit accumulation orders. Explain which conclusions depend on the implementation. Propose a schema and verification rule for totals and average amounts.

## 30.2 Window queries

### Partition, ordering, and frame

- Define a window by partition, ordering, and frame.
- Distinguish row-based and value-based frames and explain peer behavior.
- Derive the default accumulated frame for an ordered aggregate and compare it with a whole-partition window.
- Explain when a deterministic tie-breaker changes the intended question.

**Example: A tie at the window boundary**

- One account has transactions (ID, minute, amount) $(1,0,4),(2,2,5),(3,2,7),(4,5,9)$. Compute the sum of the last two records including the current one, the sum over the last two minutes inclusive, and the sum in that same time range strictly before the current minute. Order simultaneous records by ID only for the record-based rule.

### Ranking, offsets, and filtering

- Compare row number, rank, and dense rank under ties.
- Explain how lag, lead, first value, and last value select observations.
- Distinguish input filtering, group filtering, and post-window filtering.
- Explain how nested stages affect the meaning of a ranking.

**Example: Ranking only supported averages**

- In one region, store $a$ sells units $[7,9]$, store $b$ sells $[8,8]$, store $c$ sells $[15]$, and store $d$ sells $[5,7,-2]$. Negative rows are returns. Exclude returns, require two qualifying sales, then select all stores tied for the highest mean. Also report their first-sale units in the given within-store order.

### 30.2 Exercises

**Problem 30.2.1: A point-in-time report**

- Rows (account, minute, sequence, amount) are $(a,1,1,3),(a,3,2,8),(a,3,3,5),(b,3,1,10),(a,7,4,6),(b,7,2,2)$. For every row compute the previous record's amount, the cumulative account sum through the current sequence, and the total for the previous four minutes including the lower endpoint but excluding all simultaneous records. Derive each result manually and verify it in SQL.

**Problem 30.2.2: A final value too early**

- A device reports (minute, sequence, status) $(1,1,A),(2,2,B),(2,3,C),(5,4,D)$. Compare the last value under time-only default framing, sequence-resolved default framing, and the entire partition. Explain which results are guaranteed under unspecified peer order. Construct a deterministic historical status and a separate retrospective final status.

**Problem 30.2.3: Eligibility and winners**

- Candidate rows (team, ID, score, eligible) are $(X,a,9,0),(X,b,8,1),(X,c,8,1),(X,d,7,1),(Y,e,6,1),(Y,f,6,0)$. Compare the top two eligible places with all boundary ties, the top two distinct eligible scores, and eligible members of the original top two positions with alphabetical tie-breaking. Explain every differing membership.

**Problem 30.2.4: Two grains**

- A product has daily totals $[1,5,7,6,12]$ built from daily transaction counts $[1,2,1,3,2]$. Construct two different nonnegative integer transaction tables meeting both constraints. Compute the trailing three-day mean of daily totals and the trailing three-transaction mean in deterministic order for both tables. Establish which outputs are identifiable from the original summaries and justify your answer.

## 30.3 Analytical joins and reshaping

### Existence, time, and range

- Compare semi joins, anti joins, and ordinary joins under duplicate and null keys.
- Define as-of eligibility, including exact-match and age rules.
- Distinguish a single nearest match from all interval matches.
- Explain how to expose and check grain changes through common table expressions.

**Example: One eligible revision**

- Decision minutes for device $a$ are $[2,5,9,13]$. Readings (publication minute, revision, value) are $(2,1,7),(5,1,10),(5,2,12),(9,1,18)$. Use the highest revision per publication, require strictly earlier publication, and permit an age of at most three minutes. Retain every decision and display the closest prior publication even if stale.

### Nested and rectangular forms

- Explain the grain and ordering consequences of unnesting lists and structs.
- Distinguish side-by-side from product expansion, including empty lists.
- Explain when pivot and unpivot are reversible and how SQL and pandas can differ.
- Design a cross-engine result comparison.

**Example: From baskets to a product matrix**

- Store $a$ has one basket with items $(x,2),(y,1),(x,3)$. Store $b$ has one basket with $(y,4)$. Store $c$ has an empty basket. Construct store totals by product $x,y$, retaining every store. A missing product in a known basket means zero units. Verify the result against a pandas calculation.

### 30.3 Exercises

**Problem 30.3.1: Membership and missing IDs**

- A left table has IDs $[a,a,b,c,\varnothing]$ in that order and a reference has IDs $[a,a,c,\varnothing]$. Compare ordinary inner, semi, anti, and nullable exclusion queries under equality. Preserve left row identity. Verify which operations partition the original rows and specify a separate policy that quarantines unknown IDs.

**Problem 30.3.2: Overlapping validity**

- Contracts for one customer apply on day intervals $[0,4),[3,7),[8,10)$. Events occur at days $[0,3,4,7,8,10]$. Return all applicable contracts per event and separately the most recently started applicable contract. Preserve unmatched events. Compare both outputs with an as-of join on contract start alone and explain all differences.

**Problem 30.3.3: Paired lists**

- Three orders have item and quantity lists $([a,b],[2,3])$, $([a,c],[5])$, and $([],[])$. Determine the outcomes of side-by-side unnesting and separate product expansion. Build a validated line table preserving item positions, audit invalid orders, and reconstruct valid orders including empty ones. Compare your policy with pandas multi-column explosion.

**Problem 30.3.4: A reversible pivot**

- The long table (station, day, reading) contains $(a,1,3),(a,1,5),(a,2,\varnothing),(b,2,0)$. Build a station-by-day report preserving the distinction between absent combinations, missing measurements, and observed zero. Construct a separate representation that can be pivoted and unpivoted back to the original rows, including their input sequence. Verify equivalence independently in pandas.
