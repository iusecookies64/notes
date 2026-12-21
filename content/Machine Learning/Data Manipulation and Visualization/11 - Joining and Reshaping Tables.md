# 11.1 Combining records

A new file arrives every hour. Does it add observations, add attributes to existing observations, or change how those observations are encoded? Each interpretation calls for a different operation.

Run the examples in order in a fresh Python session. Tested with Python $3.11.15$, pandas $3.1.0$, and NumPy $2.4.6$.

## Choosing the concatenation axis

> [!abstract] Definition: Concatenation
> Concatenation places labeled objects end to end along one axis and aligns their labels along the other axis.

With `axis=0`, rows accumulate. If the inputs have $m$ and $n$ rows, the output has $m+n$ rows even when both inputs contain identical observations. The column labels determine where values land. By default `join="outer"` takes the union of columns and fills gaps with missing values. An inner concatenation keeps the intersection. A misspelled required field can therefore become two sparse columns under one policy or disappear altogether under the other.

Before combining batches, choose a canonical schema. Reconcile names, units, key types, and categorical vocabularies. Report unexpected fields before selecting columns. Cast to nullable types where necessary, since introducing a missing value into an ordinary integer column can change its dtype. A missing field in an old file may mean that the field was never collected. Retaining the file identifier lets you distinguish this from a missing observation in a file that did collect it.

With `axis=1`, columns accumulate and **row labels** align. Two default range indexes may happen to match while referring to entirely different individuals. If you have a reliable identifier, make it the index and check uniqueness before alignment. For an explicit key relationship with repeated labels, use the merges in the next section.

> [!example] Example: A measurement arrived late
> A table contains samples $[u,v,w]$ at temperatures $[18,22,20]$ degrees Celsius. A separate table contains samples $[w,u,z]$ at humidity readings $[40,60,55]$ percent. Produce a table covering all samples and identify the samples with both measurements.

**Solution:** The two files disagree on row order and population. Give their rows meaningful labels first.

```python
import pandas as pd

temp = pd.DataFrame({"sample": list("uvw"), "celsius": [18, 22, 20]})
humid = pd.DataFrame({"sample": list("wuz"), "humidity": [40, 60, 55]})
parts = [x.set_index("sample") for x in (temp, humid)]
assert all(part.index.is_unique for part in parts)
wide = pd.concat(parts, axis=1, join="outer").sort_index()
print(wide)
print(wide.dropna().index.tolist())
```

Samples $u$ and $w$ have the pairs $(18,60)$ and $(20,40)$. Sample $v$ has temperature alone, and $z$ has humidity alone. An inner alignment would produce the complete cases here because the source measurements themselves are complete. In general an intersection of keys does not guarantee nonmissing measurements. $\blacksquare$

## Record identity and cost

Two batches can both have a row numbered $0$. Choose `ignore_index=True` when those numbers have no meaning and the relevant identifiers already live in columns. Choose `keys=...` when the source and local row number form an audit trail. The resulting hierarchical index can be turned into ordinary columns with `reset_index()`. The option `verify_integrity=True` checks the resulting concatenation axis for duplicate labels. It does not check a business key stored in a value column.

Why accumulate DataFrames in a Python list before calling `concat`? Suppose every one of $k$ equal batches holds $b$ rows, and each extension materializes the entire result. The row volume copied is
$$
\begin{aligned}
V &= b + 2b + \cdots + kb \\
  &= \frac{bk(k+1)}{2}.
\end{aligned}
$$
One final concatenation can instead assemble $bk$ rows in one pass over the payload. Actual copies depend on dtype and storage, so treat this as a cost model. When even a single complete result cannot fit in memory, plan incremental output to storage. The [pandas combining guide](https://pandas.pydata.org/docs/user_guide/merging.html) covers alignment and the cost of repeated concatenations.

> [!example] Example: A replayed event
> Batch $A$ contains events $[8,9]$ with delays $[100,250]$ milliseconds. Batch $B$ contains events $[9,10]$ with delays $[0.25,0.30]$ seconds. Each batch uses local row numbers starting at zero. Combine in milliseconds, preserve provenance, and locate all records with repeated event IDs.

**Solution:** Normalize the unit before stacking. Use one key to find source records and another to detect event replays.

```python
import pandas as pd

a = pd.DataFrame({"event": [8, 9], "ms": [100, 250]})
b = pd.DataFrame({"event": [9, 10], "seconds": [0.25, 0.30]})
b["ms"] = (1000 * b.pop("seconds")).round().astype("Int64")
events = pd.concat([a, b], keys=["A", "B"], names=["batch", "row"],
                   verify_integrity=True).reset_index()
print(events[events.duplicated("event", keep=False)])
```

The two occurrences of event $9$ come from $(A,1)$ and $(B,0)$ and both record $250$ milliseconds. Provenance is unique despite the repeated event. A rule for suppressing replays needs to establish whether the event identifier is globally unique. $\blacksquare$

## 11.1 Exercises

### Problem 11.1.1: Schema drift

> [!abstract] Problem Statement
> Day $1$ contains (id, energy in Wh) rows $(001,500),(002,0)$. Day $2$ contains (meter, energy in kWh, status) rows $(003,1.25,ok),(001,\varnothing,bad)$. IDs are three-character strings and $\varnothing$ is missing. Produce one typed table preserving day and local position, and distinguish unavailable status from explicitly missing energy. State the grain and verify each conversion.

### Problem 11.1.2: Matching labels

> [!abstract] Problem Statement
> File $P$ has rows (sample, mass) $(c,3),(a,2),(b,1)$. File $Q$ has rows (sample, volume) $(a,1),(d,4),(c,2)$. Both use default indexes. Compare the results of column concatenation on those indexes, outer sample alignment, and inner sample alignment. Compute density wherever justified and explain which errors would survive a row-count check.

### Problem 11.1.3: Idempotent reimport

> [!abstract] Problem Statement
> Sources $A$ and $B$ each contain two rows numbered $0,1$ with payloads $[p,q]$ and $[q,r]$ respectively. An ingestion run receives sources $A,B,A$ in that order. Design a process that keeps distinct source rows, suppresses identical replays, and rejects conflicting replays. Demonstrate both the original run and a final delivery of $A$ with payloads $[p,s]$.

### Problem 11.1.4: A copying budget

> [!abstract] Problem Statement
> A service receives $128$ equal batches of $50{,}000$ rows each. Assume each concatenation copies all input rows once into its output and releases inputs afterward. Compare total copies for a growing accumulator starting with the first batch, a balanced binary tree of pairwise merges, and a single final concatenation. Derive each cost for any power-of-two batch count. Explain the implications of a hard limit of $4$ million resident rows.

---

# 11.2 Join correctness

When enriching a transaction with customer details, how can the total amount change even though no expression touches the amount column?

## Counting matching pairs

> [!abstract] Definition: Equijoin
> An equijoin forms pairs of rows whose specified key values agree. With a composite key, every component must agree under the engine's equality rules.

Let $l_k$ and $r_k$ denote the numbers of occurrences of key $k$ in the left and right inputs. Every matching left row can pair with every matching right row. A left join additionally preserves each unmatched left row exactly once, supplying missing right attributes. Counting the pairs gives the following contributions per key.

| Join | Rows contributed by key $k$ |
| --- | --- |
| Inner | $l_k r_k$ |
| Left | $l_k\max(1,r_k)$ |
| Right | $r_k\max(1,l_k)$ |
| Full outer | $l_k r_k$ if both are positive, otherwise $l_k+r_k$ |

Sum over the union of keys for the total. A cross join ignores key equality and returns $mn$ pairs for table lengths $m,n$. It can construct an intentional grid of combinations. Estimate that grid before allocating it.

When both sides have unique keys, the relationship is one-to-one. A unique left key with repeated right keys gives one-to-many. A fact table joined to a unique lookup table usually wants many-to-one. With repetitions on both sides a many-to-many join can multiply the values being summarized. Even an inner join with unchanged row count can hide simultaneous losses and replications.

> [!example] Example: A deceptive row count
> Sales (account, dollars) are $(a,12),(b,7),(c,5)$. Account–tag assignments are $(a,x),(a,y),(b,z)$. Predict the size and dollar total of the inner join and determine whether a transaction-level report can use the result unchanged.

**Solution:** Account $a$ contributes twice, $b$ contributes once, and $c$ contributes nothing. Check row identity explicitly.

```python
import pandas as pd

sales = pd.DataFrame({"account": list("abc"), "dollars": [12, 7, 5]})
tags = pd.DataFrame({"account": list("aab"), "tag": list("xyz")})
pairs = sales.merge(tags, on="account", how="inner", validate="one_to_many")
print(len(pairs), sales.dollars.sum(), pairs.dollars.sum())
print(pairs.account.value_counts().to_dict())
```

There are $3$ output rows, but the total changes from $24$ to $31$. The joined records describe sale–tag pairs. A transaction report could attach one collection of tags per account instead, after deciding how an untagged sale should appear. $\blacksquare$

## Enforcing a join contract

Write the keys explicitly. `left.merge(right, on=["site", "id"], ...)` states which columns identify a match. Use `left_on` and `right_on` for different names. Omitting keys can silently recruit unrelated common columns. With overlapping non-key names, `suffixes=("_event", "_lookup")` preserves their origin while you decide which source is authoritative.

Pass `validate="one_to_one"`, `"one_to_many"`, or `"many_to_one"` to assert uniqueness on both sides, the left, or the right, respectively. The value `"many_to_many"` permits multiplicity without imposing uniqueness. Validation cannot guarantee coverage. Request `indicator=True` and examine `_merge` for `left_only`, `right_only`, and `both`. A left join cannot expose unused right keys. Use a full outer audit for that purpose. Count distinct keys separately if repeated rows would inflate the coverage statistic.

> [!warning] Missing keys can match
> Unlike ordinary SQL equality, [pandas.merge](https://pandas.pydata.org/docs/reference/api/pandas.merge.html) matches null keys to each other. If a missing ID conveys no identity, separate these records before joining or remove null lookup keys for a left enrichment. Filling both sides with the same sentinel still permits a match.

When order matters, preserve a unique left row ID and explicitly restore the required order after merging. A column-to-column merge does not carry the input indexes as identifiers.

> [!example] Example: Missing customer references
> Order customer IDs in sequence are $[2,1,2,\varnothing,4]$ and lookup rows (customer, tier) are $(1,G),(2,S),(\varnothing,X),(3,B)$. A missing customer must never receive a tier. Preserve all orders, verify lookup uniqueness, and distinguish unknown IDs from missing IDs.

**Solution:** Exclude unidentifiable lookup rows before the left join. Use the indicator independently of the tier value since a matched customer could itself have an unknown tier.

```python
import pandas as pd

orders = pd.DataFrame({"customer": pd.array([2, 1, 2, None, 4], dtype="Int64")})
lookup = pd.DataFrame({"customer": pd.array([1, 2, None, 3], dtype="Int64"),
                       "tier": list("GSXB")})
report = orders.assign(row_id=range(len(orders))).merge(
    lookup.dropna(subset=["customer"]), how="left", on="customer",
    validate="many_to_one", indicator=True,
).sort_values("row_id")
assert report.row_id.tolist() == list(range(len(orders)))
unmatched = report["_merge"].eq("left_only")
print(report.loc[unmatched, ["row_id", "customer"]])
```

Input row $3$ lacks an ID. Row $4$ supplies ID $4$, which the lookup lacks. The matched tiers in order are $S,G,S$. Lookup customer $3$ is unused and is outside the left report. $\blacksquare$

## 11.2 Exercises

### Problem 11.2.1: Predict allocation

> [!abstract] Problem Statement
> Keys $a,b,c,d$ occur $[3,0,2,4]$ times on the left and $[2,5,1,0]$ times on the right. Derive sizes for inner, left, right, full outer, and cross joins. Materialize both tables with unique row IDs and verify the predictions. Report how often each left row survives.

### Problem 11.2.2: A composite key

> [!abstract] Problem Statement
> Orders (site, customer, amount) are $(N,1,9),(S,1,6),(N,2,3),(S,3,7)$. Lookup rows (site, customer, tier) are $(S,1,x),(N,1,y),(N,2,z),(N,3,q)$. Produce an order-level report, a list of unmatched orders and a list of unused lookup records. Diagnose a join on customer alone and specify checks that would reject a duplicate lookup assignment.

### Problem 11.2.3: Anonymous records

> [!abstract] Problem Statement
> Two tables have key sequences $[1,1,\varnothing,\varnothing,3]$ and $[1,\varnothing,2,\varnothing,\varnothing]$. Predict and verify left and full outer sizes under pandas defaults and under a policy forbidding null matches. Preserve the identities of all unmatched records. Explain how your policy would extend to partially missing composite keys.

### Problem 11.2.4: Attribution

> [!abstract] Problem Statement
> Orders $(o_1,90),(o_2,60),(o_3,30)$ give dollars by order. Tags are $(o_1,A),(o_1,A),(o_1,B),(o_2,B),(o_2,C)$. Split order dollars equally among distinct tags, assigning untagged orders to a separate category. Produce category totals and prove conservation for arbitrary nonnegative order amounts. Explain how you would flag tags referencing nonexistent orders.

---

# 11.3 Changing table shape

Can a wide measurement table be converted into a long one and back without losing any information?

## Cells, keys, and invertibility

In a tidy representation, a row records one observation, a column records one variable, and a cell holds one value of that variable. Choosing the observation is part of the analysis. A station-day with several measurements may be a useful wide row for modeling. A station-day–measurement tuple is often more convenient for comparing variables in a graph.

`melt` keeps identifier columns and turns selected column names into values of a variable column. Melting $p$ columns of $n$ input rows gives $np$ rows, including explicit missing cells. `pivot` performs the reverse placement. Each combination of output row key and column key must identify at most one source row. Even identical duplicate values violate that requirement. If an original reading number distinguishes repeats, preserve it among the keys.

`stack` moves a column level into the row index. `unstack` moves a row-index level into columns. These are especially useful with hierarchical labels. When a reshape creates missing cells for absent combinations, an absence can become indistinguishable from an explicitly recorded missing value. Carry a presence indicator if that distinction matters. Exact reconstruction may also require storing original order, column dtypes, and index metadata.

> [!example] Example: A reversible temperature table
> Stations $b,a$ in that order record morning temperatures $[12,15]$ and evening temperatures $[18,19]$ in degrees Celsius. Produce one row per station and time of day, then reconstruct the original table including row and column order.

**Solution:** Use the unique station as an identifier. Save the order before moving labels between axes.

```python
import pandas as pd

wide = pd.DataFrame({"station": ["b", "a"], "am": [12, 15], "pm": [18, 19]})
long = wide.melt(id_vars="station", var_name="time", value_name="temp")
restored = (long.pivot(index="station", columns="time", values="temp")
            .reindex(index=wide.station.tolist(), columns=["am", "pm"])
            .rename_axis(columns=None).reset_index())
pd.testing.assert_frame_equal(wide, restored)
print(long)
```

The long table lists $(b,\mathrm{am},12)$ and $(a,\mathrm{am},15)$ followed by their evening measurements. Restoring the column axis name removes metadata created by the pivot. The exact table comparison confirms the round trip. $\blacksquare$

## Aggregation and expansion

Duplicate cell keys can reflect real replication. `pivot_table` summarizes such rows with a specified `aggfunc`. A mean per cell cannot recover the underlying values. Report counts alongside it to show the evidence behind each cell. Filling missing output cells with zero is defensible for some frequencies, but a zero measurement carries a different meaning from an absent measurement.

`pd.crosstab(a, b)` counts joint occurrences. With `normalize="index"` each nonempty row becomes a conditional distribution over columns. With `normalize="columns"` the conditioning direction reverses. With `normalize="all"` the denominator is the whole counted population. Decide how missing keys enter that population.

`explode` moves members of list-like values into separate rows and repeats the parent labels. In pandas an empty list produces a missing placeholder row. A scalar remains a single value. Exploding paired columns together requires equal lengths within each row. Exploding them sequentially can instead create a product of their lengths. Preserve parent IDs and member positions when order or duplicate members matter. See the [pandas reshaping guide](https://pandas.pydata.org/docs/user_guide/reshaping.html).

> [!example] Example: Counting memberships
> Projects $p,q,r$ have tags $[a,b]$, $[]$, and $[b,b]$ respectively. Count distinct projects per tag, retain an audit of projects with no tags, and give the fraction of tagged projects represented by each tag.

**Solution:** Decide the counting unit before exploding. Each project can contribute once to each tag. Preserve empty-list information in the parent table.

```python
import pandas as pd

projects = pd.DataFrame({"project": list("pqr"), "tags": [["a", "b"], [], ["b", "b"]]})
empty = projects.loc[projects.tags.str.len().eq(0), "project"]
pairs = projects.explode("tags").dropna(subset=["tags"]).drop_duplicates()
counts = pairs.groupby("tags").project.nunique()
print(empty.tolist(), counts.to_dict(), (counts / pairs.project.nunique()).to_dict())
```

Project $q$ has no tags. Tag $a$ covers one of the two tagged projects and $b$ covers both. Their fractions sum to $1.5$ because a project can belong to several tags. $\blacksquare$

## 11.3 Exercises

### Problem 11.3.1: A lossless round trip

> [!abstract] Problem Statement
> Rows (device, attempt, low, high) are $(B,1,3,6),(A,1,2,\varnothing),(A,2,2,5)$, with nullable integer measurements. Construct a long representation, then restore the exact input order, dtypes, labels, and missing cell. Demonstrate what happens when attempt is omitted from the reconstruction key.

### Problem 11.3.2: Replicates and gaps

> [!abstract] Problem Statement
> Readings (site, hour, value) are $(a,1,3),(a,1,7),(a,2,\varnothing),(b,2,0),(b,3,5)$. For sites $a,b$ and hours $1,2,3$, construct aligned matrices of means, row counts, and known counts. Distinguish an absent reading, an unknown reading, and an observed zero. Determine whether the three matrices identify the original data uniquely.

### Problem 11.3.3: Conditional distributions

> [!abstract] Problem Statement
> An audit contains $18$ accepted and $2$ rejected applications from channel $A$, $30$ accepted and $20$ rejected from $B$, and $2$ accepted and $8$ rejected from $C$. Construct counts and all three normalized cross-tabulations. Explain which channel has the greatest acceptance rate, contributes the most accepted applications, and accounts for the largest share of rejections. Reconcile the tables numerically.

### Problem 11.3.4: A nested invoice

> [!abstract] Problem Statement
> Invoice $i$ has products $[a,b,a]$ and quantities $[2,1,4]$, invoice $j$ has two empty lists, and invoice $k$ has products $[c,d]$ and quantities $[3]$. Reject malformed invoices, produce a line table for valid invoices, and reconstruct valid parents exactly, including member order and empty lists. Explain how your design would handle repeated identical lines.

---

# Skeleton Index

## 11.1 Combining records

### Choosing the concatenation axis

- Define concatenation along each axis and identify the axis subject to alignment.
- Explain the effects of outer and inner alignment on the reporting population.
- Describe how to reconcile a changing schema before concatenation.

**Example: A measurement arrived late**

- A table contains samples $[u,v,w]$ at temperatures $[18,22,20]$ degrees Celsius. A separate table contains samples $[w,u,z]$ at humidity readings $[40,60,55]$ percent. Produce a table covering all samples and identify the samples with both measurements.

### Record identity and cost

- Distinguish a source row identifier from a business key.
- Explain how keys, index replacement, and integrity checks affect provenance.
- Derive the potential data movement cost of repeatedly extending a table.

**Example: A replayed event**

- Batch $A$ contains events $[8,9]$ with delays $[100,250]$ milliseconds. Batch $B$ contains events $[9,10]$ with delays $[0.25,0.30]$ seconds. Each batch uses local row numbers starting at zero. Combine in milliseconds, preserve provenance, and locate all records with repeated event IDs.

### 11.1 Exercises

**Problem 11.1.1: Schema drift**

- Day $1$ contains (id, energy in Wh) rows $(001,500),(002,0)$. Day $2$ contains (meter, energy in kWh, status) rows $(003,1.25,ok),(001,\varnothing,bad)$. IDs are three-character strings and $\varnothing$ is missing. Produce one typed table preserving day and local position, and distinguish unavailable status from explicitly missing energy. State the grain and verify each conversion.

**Problem 11.1.2: Matching labels**

- File $P$ has rows (sample, mass) $(c,3),(a,2),(b,1)$. File $Q$ has rows (sample, volume) $(a,1),(d,4),(c,2)$. Both use default indexes. Compare the results of column concatenation on those indexes, outer sample alignment, and inner sample alignment. Compute density wherever justified and explain which errors would survive a row-count check.

**Problem 11.1.3: Idempotent reimport**

- Sources $A$ and $B$ each contain two rows numbered $0,1$ with payloads $[p,q]$ and $[q,r]$ respectively. An ingestion run receives sources $A,B,A$ in that order. Design a process that keeps distinct source rows, suppresses identical replays, and rejects conflicting replays. Demonstrate both the original run and a final delivery of $A$ with payloads $[p,s]$.

**Problem 11.1.4: A copying budget**

- A service receives $128$ equal batches of $50{,}000$ rows each. Assume each concatenation copies all input rows once into its output and releases inputs afterward. Compare total copies for a growing accumulator starting with the first batch, a balanced binary tree of pairwise merges, and a single final concatenation. Derive each cost for any power-of-two batch count. Explain the implications of a hard limit of $4$ million resident rows.

## 11.2 Join correctness

### Counting matching pairs

- Define join multiplicity and derive output sizes by key for the principal join types.
- Classify key relationships and derive conditions that preserve a left table's grain.
- Explain the effect of unmatched keys on conservation checks.

**Example: A deceptive row count**

- Sales (account, dollars) are $(a,12),(b,7),(c,5)$. Account–tag assignments are $(a,x),(a,y),(b,z)$. Predict the size and dollar total of the inner join and determine whether a transaction-level report can use the result unchanged.

### Enforcing a join contract

- Specify the uniqueness checks performed by each validation mode.
- Explain how to audit unmatched records, nullable keys, overlapping field names, and output order.
- Design separate checks for uniqueness and lookup coverage.

**Example: Missing customer references**

- Order customer IDs in sequence are $[2,1,2,\varnothing,4]$ and lookup rows (customer, tier) are $(1,G),(2,S),(\varnothing,X),(3,B)$. A missing customer must never receive a tier. Preserve all orders, verify lookup uniqueness, and distinguish unknown IDs from missing IDs.

### 11.2 Exercises

**Problem 11.2.1: Predict allocation**

- Keys $a,b,c,d$ occur $[3,0,2,4]$ times on the left and $[2,5,1,0]$ times on the right. Derive sizes for inner, left, right, full outer, and cross joins. Materialize both tables with unique row IDs and verify the predictions. Report how often each left row survives.

**Problem 11.2.2: A composite key**

- Orders (site, customer, amount) are $(N,1,9),(S,1,6),(N,2,3),(S,3,7)$. Lookup rows (site, customer, tier) are $(S,1,x),(N,1,y),(N,2,z),(N,3,q)$. Produce an order-level report, a list of unmatched orders and a list of unused lookup records. Diagnose a join on customer alone and specify checks that would reject a duplicate lookup assignment.

**Problem 11.2.3: Anonymous records**

- Two tables have key sequences $[1,1,\varnothing,\varnothing,3]$ and $[1,\varnothing,2,\varnothing,\varnothing]$. Predict and verify left and full outer sizes under pandas defaults and under a policy forbidding null matches. Preserve the identities of all unmatched records. Explain how your policy would extend to partially missing composite keys.

**Problem 11.2.4: Attribution**

- Orders $(o_1,90),(o_2,60),(o_3,30)$ give dollars by order. Tags are $(o_1,A),(o_1,A),(o_1,B),(o_2,B),(o_2,C)$. Split order dollars equally among distinct tags, assigning untagged orders to a separate category. Produce category totals and prove conservation for arbitrary nonnegative order amounts. Explain how you would flag tags referencing nonexistent orders.

## 11.3 Changing table shape

### Cells, keys, and invertibility

- Define a tidy table and explain how the unit of observation affects it.
- Compare melting, pivoting, stacking, and unstacking.
- State the conditions necessary to preserve information in a round trip.

**Example: A reversible temperature table**

- Stations $b,a$ in that order record morning temperatures $[12,15]$ and evening temperatures $[18,19]$ in degrees Celsius. Produce one row per station and time of day, then reconstruct the original table including row and column order.

### Aggregation and expansion

- Explain how aggregation affects the recoverability of a pivot.
- Interpret cross-tabulation normalization choices.
- Predict the output grain of an explosion and describe how to handle empty lists and paired lists.

**Example: Counting memberships**

- Projects $p,q,r$ have tags $[a,b]$, $[]$, and $[b,b]$ respectively. Count distinct projects per tag, retain an audit of projects with no tags, and give the fraction of tagged projects represented by each tag.

### 11.3 Exercises

**Problem 11.3.1: A lossless round trip**

- Rows (device, attempt, low, high) are $(B,1,3,6),(A,1,2,\varnothing),(A,2,2,5)$, with nullable integer measurements. Construct a long representation, then restore the exact input order, dtypes, labels, and missing cell. Demonstrate what happens when attempt is omitted from the reconstruction key.

**Problem 11.3.2: Replicates and gaps**

- Readings (site, hour, value) are $(a,1,3),(a,1,7),(a,2,\varnothing),(b,2,0),(b,3,5)$. For sites $a,b$ and hours $1,2,3$, construct aligned matrices of means, row counts, and known counts. Distinguish an absent reading, an unknown reading, and an observed zero. Determine whether the three matrices identify the original data uniquely.

**Problem 11.3.3: Conditional distributions**

- An audit contains $18$ accepted and $2$ rejected applications from channel $A$, $30$ accepted and $20$ rejected from $B$, and $2$ accepted and $8$ rejected from $C$. Construct counts and all three normalized cross-tabulations. Explain which channel has the greatest acceptance rate, contributes the most accepted applications, and accounts for the largest share of rejections. Reconcile the tables numerically.

**Problem 11.3.4: A nested invoice**

- Invoice $i$ has products $[a,b,a]$ and quantities $[2,1,4]$, invoice $j$ has two empty lists, and invoice $k$ has products $[c,d]$ and quantities $[3]$. Reject malformed invoices, produce a line table for valid invoices, and reconstruct valid parents exactly, including member order and empty lists. Explain how your design would handle repeated identical lines.
