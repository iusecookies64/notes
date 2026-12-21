# 27.1 Group and window semantics

A warehouse needs one running balance per transaction and a closing balance per account. The same payments enter both calculations. What should determine the number and order of output rows?

*Code environment for this chapter — Polars 2.2.0. Each worked example runs independently.*

## Partitions and output grain

> [!abstract] Definition: Window expression
> A window expression evaluates a computation within partitions of rows and specifies how its results map to output positions. Partition keys identify which rows can contribute to each calculation.

An ordinary grouped summary `df.group_by("account").agg(pl.col("amount").sum())` gives one row for each account. The expression `pl.col("amount").sum().over("account")` in `with_columns` attaches the account total to every transaction. This permits within-group comparisons without an explicit join. Multiple partition keys, such as account and currency, can prevent meaningless combinations.

A group total repeated across rows is a contextual attribute. Adding that repeated column again counts large groups many times. If group $g$ has $n_g$ rows and total $T_g$, the sum over repeated totals is $\sum_g n_g T_g$. A distinct-account report needs $\sum_g T_g$. Both results are easy to compute, so always state the intended grain first.

| Computation | Typical output |
| --- | --- |
| Grouped reduction | One scalar cell per partition |
| Grouped unreduced expression | One list cell per partition |
| Windowed scalar with default mapping | The partition scalar repeated at member positions |
| Windowed row expression with default mapping | One value returned to each original position |

## Ordering and placement

A partition defines membership. An ordering expression inside `over` defines the sequence for a running sum, previous entry, or other ordered computation. Sorting the resulting report afterward changes its display order. It cannot correct a previously misordered cumulative calculation. Use a stable event identifier as a secondary ordering key when timestamps tie, if the domain actually defines that sequence.

For values $x_{g,1},\ldots,x_{g,n_g}$ ordered within a group, the cumulative sum at position $j$ is $\sum_{i=1}^j x_{g,i}$. By contrast, a rank is derived from value order. `rank("dense", descending=True)` assigns consecutive ranks to distinct values from largest downward. `"min"` assigns the first occupied position to a tie and leaves a gap afterward. `"average"` gives the mean occupied position. `"ordinal"` gives distinct positions according to occurrence order.

The default `mapping_strategy="group_to_rows"` maps group-length output back to corresponding rows, or repeats scalar results. With `"join"`, an unreduced group vector can become a list on every member row. This can create large logical outputs. With `"explode"`, group results are concatenated into group order. Use the latter in a coordinated projection where all fields follow the same ordering. Equal heights alone cannot establish correct alignment. See [Polars window functions](https://docs.pola.rs/user-guide/expressions/window-functions/).

> [!example] Example: Balances in arrival order
> Transactions arrive as $(A,2,-3),(B,1,8),(A,1,10),(A,3,5),(B,2,-2)$, with fields account, event order, and signed amount. Accounts start at zero. Report the balance after each transaction and the final account total alongside the original arrival rows.

**Solution:** Retain the input order but specify event order for the cumulative operation. A final total is insensitive to ordering for these exact integers.

```python
import polars as pl

d = pl.DataFrame({"account": ["A", "B", "A", "A", "B"],
                  "event": [2, 1, 1, 3, 2], "amount": [-3, 8, 10, 5, -2]})
a = pl.col("amount")
out = d.with_columns(balance=a.cum_sum().over("account", order_by="event"),
                     final=a.sum().over("account"))
print(out.select("balance", "final").rows())
print(d.group_by("account").agg(a.sum()).sort("account").rows())
```

The pairs are `[(7, 12), (8, 6), (10, 12), (12, 12), (6, 6)]`. The first arrival already follows A's deposit of $10$ in event time. The grouped report is `[('A', 12), ('B', 6)]`. These closing amounts would reveal future transactions if used as historical predictors. $\blacksquare$

## 27.1 Exercises

### Problem 27.1.1: Selection under ties

> [!abstract] Problem Statement
> A competition has groups A and B. A scores $[9,8,8,3]$ and B scores $[7,7,6,6,5]$ in arrival order. Compare the qualifying records under dense, minimum, average, and ordinal descending ranks at most $2$. Design a second policy that always admits exactly two people per group, with earlier arrivals preferred among ties.

### Problem 27.1.2: Event ordering

> [!abstract] Problem Statement
> For one account, arrival records contain event time, sequence, and delta $(4,2,10),(2,1,5),(4,1,-3),(6,1,-2)$. Order by time then sequence. Compute balances immediately before and after each event in original arrival order. Explain how the answer changes if simultaneous events must share one common pre-event balance.

### Problem 27.1.3: Repeated statistics

> [!abstract] Problem Statement
> Three stores have transaction totals $90,150,40$ over $2,5,1$ rows. Compute the total of the repeated store-total column and compare it with actual revenue. Design a dataset with signed amounts where the two totals happen to agree despite repeated groups. Explain why equality does not establish correctness.

### Problem 27.1.4: Mapping hazard

> [!abstract] Problem Statement
> Interleaved groups `["A","B","A","B","A"]` have readings $[9,1,3,5,2]$ and observation IDs $0$ through $4$. Produce one sorted list per group, the list repeated on member rows, and a flat group-ordered output preserving IDs with their readings. Compare output shapes and compute the number of logical numeric entries stored in the repeated lists.

---

# 27.2 Combining and restructuring

A join can duplicate an invoice, while an expansion can legitimately create several invoice lines. Both increase height. What distinguishes a mistake from a change in the unit of observation?

## Joining by keys

For a key $k$ with $l_k$ left rows and $r_k$ right rows, an equality match pairs every eligible left row with every eligible right row. Its inner contribution is $l_kr_k$ and its left-join contribution is $l_k\max(1,r_k)$. A missing key needs an explicit rule. Polars normally leaves nulls unmatched. `nulls_equal=True` permits matches between null keys and can create a large cross-product of unknowns.

Use `join(..., on="id", how="left", validate="m:1")` for an enrichment in which many left rows may use one lookup row. `"1:1"` requires unique keys on both sides. Validation does not ensure that every left key was found. For existence tests, a semi join retains left rows with a match and an anti join retains those without one. Neither produces one row per right-side duplicate. Count unique keys separately from left records.

Declare an ordering policy such as `maintain_order="left"` or sort by a complete key after the join. Matching keys with different names requires `left_on` and `right_on`. Check the output schema for suffixed overlapping fields and decide whether to coalesce key columns. See [Polars joins](https://docs.pola.rs/user-guide/transformations/joins/).

## Joining by availability

> [!abstract] Definition: As-of join
> An as-of join associates each left record with at most one eligible right record according to proximity and direction on an ordered key, optionally within matching partitions.

A backward search chooses the latest eligible right key less than or equal to the left key. A forward search uses the earliest eligible future key and a nearest search minimizes distance. Choose direction based on when information became available. Exclude equal keys using `allow_exact_matches=False` when same-time records were not yet known. A tolerance limits staleness.

Sort both sides by the comparison key within the relevant partitions. With `by=`, do not assume that a runtime sortedness check covers every group. Resolve duplicate right timestamps using an explicit policy before matching. Preserve both timestamps under distinct names when auditing age.

> [!example] Example: Prices known at purchase time
> Purchases occur at integer minutes $[2,4,7,12]$. Published prices are $100$ cents at minute $1$, $120$ at minute $4$, and $115$ at minute $8$. Publications are usable only strictly after their timestamp and expire when more than three minutes old. Match prices to purchases and retain the publication time.

**Solution:** Sort by availability. A price exactly three minutes old remains eligible, but a simultaneous announcement is unavailable.

```python
import polars as pl

orders = pl.DataFrame({"buy": [2, 4, 7, 12]})
prices = pl.DataFrame({"published": [1, 4, 8], "cents": [100, 120, 115]})
matched = orders.sort("buy").join_asof(
    prices.sort("published"), left_on="buy", right_on="published",
    strategy="backward", tolerance=3, allow_exact_matches=False, coalesce=False)
print(matched.rows())
```

The result is `[(2, 1, 100), (4, 1, 100), (7, 4, 120), (12, None, None)]`. The purchase at minute $4$ uses the prior price. At minute $12$ even the latest price has expired. $\blacksquare$

## Nested fields and changes of shape

A List column holds a variable number of elements of one inner type per row. A Struct holds named fields that can have different types. `pl.col("items").list.len()` measures list length, `.list.eval(pl.element() * 2)` transforms numeric children inside each list, and `.struct.field("sku")` extracts a named field from a struct.

`explode` expands list entries vertically and repeats the other fields. `unnest` expands struct fields horizontally. Preserve a parent key and, when order matters, a child position. Distinguish an empty list, a null list, and a list containing a null before expansion. In the tested Polars version, `empty_as_null` controls whether an empty list contributes a placeholder and `keep_nulls` controls retention of a null list. Use explicit arguments for reproducibility.

`unpivot(on=["q1", "q2"], index="id")` turns measured columns into variable-value rows. `pivot(on="variable", index="id", values="value")` reverses the layout when each output cell has a unique source. Duplicate cells need additional identifying fields or a stated aggregate. Comparing reconstructed records requires a declared row and column order.

> [!example] Example: From parcels to items
> Parcels P, Q, R have lists of items. P contains pen quantity $2$ and book quantity $1$, Q is empty, and R has an unknown list. Produce only real item rows while keeping a separate parent audit that distinguishes Q and R.

**Solution:** Compute the length before expansion. The parent table retains information that cannot be recovered from a child table with no placeholder rows.

```python
import polars as pl

d = pl.DataFrame({"parcel": ["P", "Q", "R"], "items": [
    [{"sku": "pen", "qty": 2}, {"sku": "book", "qty": 1}], [], None]})
audit = d.select("parcel", children=pl.col("items").list.len())
items = d.explode("items", empty_as_null=False, keep_nulls=False).unnest("items")
print(audit.rows())
print(items.select("parcel", "sku", "qty").rows())
```

The audit reports `[('P', 2), ('Q', 0), ('R', None)]`. The child records are `[('P', 'pen', 2), ('P', 'book', 1)]`. Summing a repeated parent shipping fee on that second table would charge P twice. $\blacksquare$

## 27.2 Exercises

### Problem 27.2.1: Lookup integrity

> [!abstract] Problem Statement
> Left keys are `["x","x","y",None,"z"]` and right keys are `["x","x","y",None,None]`. Compute inner, left, semi, and anti heights under each null policy. State which validation constraints fail and design a lookup audit that distinguishes ambiguous matches from absent keys.

### Problem 27.2.2: Availability by device

> [!abstract] Problem Statement
> Device A produces readings at minutes $2,5,9$ and B at $3,6$. Calibration records for A arrive at $1,5,5$ and for B at $2,7$. Later sequence numbers supersede earlier ones at equal times. Choose explicit calibration values and sequences. Match the latest calibration available strictly before each reading with maximum age three minutes. Audit that no match crosses devices or looks forward.

### Problem 27.2.3: Child identity

> [!abstract] Problem Statement
> Parents X, Y, Z, W hold lists $[4,4,1]$, an empty list, a null list, and a list containing one null respectively. Design a normalized parent and child representation that reconstructs the exact original lists, including ties and positions. Verify round-trip identity and explain the consequences of suppressing placeholder rows.

### Problem 27.2.4: Reshape conflict

> [!abstract] Problem Statement
> A table records region, quarter, revision, and sales. North has two revisions for Q1, one for Q2, and South only Q2. Construct a concrete input and two wide tables, one retaining every revision and one containing the latest figure per region-quarter. State which representation is reversible and how to distinguish absent observations from reported zeros.

---

# 27.3 Temporal aggregation

A monitoring dashboard needs a total every ten minutes. A prediction routine needs a total immediately before each event. They may use the same interval length while disagreeing about where intervals begin and which records belong.

## Event-anchored rolling groups

> [!abstract] Definition: Rolling time group
> A rolling time group attaches an interval to an observed index value. For anchor $t_i$, offset $o$, and period $p>0$, the endpoints are $t_i+o$ and $t_i+o+p$. The closure convention controls membership at each endpoint.

With the default offset $-p$ and right closure the interval is $(t_i-p,t_i]$. Past-only predictors often need $[t_i-p,t_i)$, expressed with `closed="left"`. The other choices `"both"` and `"none"` include or exclude both endpoints respectively. Empty sums can equal zero even when there was no evidence. Always carry a count if coverage matters.

Use `df.rolling("time", period="30m", group_by="device").agg(...)` for a separate timeline per device. Sort the time field within each partition first. Equal timestamps imply equal time-based windows. A strictly earlier condition excludes all records tied with the anchor. If an application needs a defined sequence within ties, a timestamp alone cannot express the distinction.

A duration-based window has variable row count when event intensity changes. A window over a fixed number of rows spans variable time under the same circumstances. Choose the one whose exposure corresponds to the analytical question.

## Scheduled groups

> [!abstract] Definition: Dynamic time group
> Dynamic grouping builds windows on a schedule. With initial boundary $s$, spacing $e>0$, and period $p>0$, window $k$ has endpoints $s+ke$ and $s+ke+p$.

`group_by_dynamic` uses `every` for spacing and `period` for width. Equal spacing and width tile the timeline under a half-open convention. Longer widths cause overlap and shorter widths leave gaps. With both endpoints included even neighboring intervals can count a boundary event twice.

`start_by="window"` bases the schedule on aligned calendar or index boundaries and an offset. `start_by="datapoint"` instead anchors at the first observation and ignores the offset. Independent first observations can misalign schedules across entities. `label="left"`, `"right"`, or `"datapoint"` chooses the displayed timestamp. The label determines how results are identified. Membership follows the actual bounds. Use `include_boundaries=True` to audit those bounds.

Polars emits occupied dynamic windows. Construct an explicit schedule and join when absent intervals must appear. Fill a missing count with zero only when observation coverage is known to be complete. Integer-index durations such as `"3i"` count index units. Calendar durations such as `"1d"` follow local calendar time and may span different elapsed hours during daylight-saving changes. A fixed `"24h"` denotes elapsed time. See [Polars time-series grouping](https://docs.pola.rs/user-guide/transformations/time-series/rolling/).

> [!example] Example: Three-minute histories and scheduled totals
> Events at minutes $[0,1,2,5,8]$ carry quantities $[4,7,3,2,5]$. Compute the three-minute total strictly before each event, including the lower endpoint. Then compute three-minute half-open totals on a schedule starting at zero every two minutes. Show counts and interval bounds.

**Solution:** The first calculation uses an event's time as its right endpoint. The second uses scheduled starts that continue even if there is no event exactly at a boundary.

```python
import polars as pl

d = pl.DataFrame({"minute": [0, 1, 2, 5, 8], "q": [4, 7, 3, 2, 5]}).sort("minute")
metrics = [pl.len().alias("events"), pl.col("q").sum().alias("total")]
past = d.rolling("minute", period="3i", closed="left").agg(metrics)
scheduled = d.group_by_dynamic(
    "minute", every="2i", period="3i", start_by="datapoint",
    closed="left", label="left", include_boundaries=True).agg(metrics)
print(past.rows())
print(scheduled.select("_lower_boundary", "_upper_boundary", "events", "total").rows())
```

The history rows are `[(0, 0, 0), (1, 1, 4), (2, 2, 11), (5, 1, 3), (8, 1, 2)]`. Scheduled totals are $14,3,2,5,5$ for windows starting at $0,2,4,6,8$ respectively. Their counts are $3,1,1,1,1$. The event at minute $8$ enters two windows. Summing scheduled totals would therefore overstate the actual quantity. $\blacksquare$

## 27.3 Exercises

### Problem 27.3.1: Boundary ledger

> [!abstract] Problem Statement
> Events at integer times $[0,2,2,4,5]$ carry quantities $[1,2,4,8,16]$. Compute rolling counts and sums at every event for width two under all four closure policies. Explain which histories are identical at tied timestamps and how strictly prior information differs from arrival-order history.

### Problem 27.3.2: Overlapping schedules

> [!abstract] Problem Statement
> A complete log records events at times $[0,1,4,10,11]$. Build schedules starting at zero with spacing three and widths two, three, and five. Use left closure throughout. Report each event's membership count, reconstruct every scheduled start through time $11$ including empty intervals, and state when summing window counts recovers the event total.

### Problem 27.3.3: Independent clocks

> [!abstract] Problem Statement
> Device A starts reporting at minute $1$ and B at minute $4$. Both report every three minutes through minute $19$ inclusive. Compare five-minute groups anchored to each first record with groups anchored to a shared clock at minute zero. Design a table suitable for cross-device comparison and distinguish true inactivity from unobserved time.

### Problem 27.3.4: Calendar consistency

> [!abstract] Problem Statement
> A local reporting day runs from midnight to the next midnight. One transition day lasts $23$ elapsed hours and another $25$. A sensor emits one observation at the beginning of each elapsed hour. Compare calendar-day and fixed-duration counts across each transition. Specify timestamp storage, grouping, labeling, and a validation rule that prevents misidentifying a legitimate clock change as data loss.

---

# Skeleton Index

## 27.1 Group and window semantics

### Partitions and output grain

- Define a window and compare its result grain with ordinary grouped aggregation.
- Derive the effect of reducing a repeated group statistic and explain multiple partition keys.

### Ordering and placement

- Distinguish partitioning, ordering within a window, and final presentation order.
- Derive running totals and compare tie strategies for ranks.
- Compare the window mapping strategies by shape, ordering, and memory implications.

**Example: Balances in arrival order**

- Transactions arrive as $(A,2,-3),(B,1,8),(A,1,10),(A,3,5),(B,2,-2)$, with fields account, event order, and signed amount. Accounts start at zero. Report the balance after each transaction and the final account total alongside the original arrival rows.

### 27.1 Exercises

**Problem 27.1.1: Selection under ties**

- A competition has groups A and B. A scores $[9,8,8,3]$ and B scores $[7,7,6,6,5]$ in arrival order. Compare the qualifying records under dense, minimum, average, and ordinal descending ranks at most $2$. Design a second policy that always admits exactly two people per group, with earlier arrivals preferred among ties.

**Problem 27.1.2: Event ordering**

- For one account, arrival records contain event time, sequence, and delta $(4,2,10),(2,1,5),(4,1,-3),(6,1,-2)$. Order by time then sequence. Compute balances immediately before and after each event in original arrival order. Explain how the answer changes if simultaneous events must share one common pre-event balance.

**Problem 27.1.3: Repeated statistics**

- Three stores have transaction totals $90,150,40$ over $2,5,1$ rows. Compute the total of the repeated store-total column and compare it with actual revenue. Design a dataset with signed amounts where the two totals happen to agree despite repeated groups. Explain why equality does not establish correctness.

**Problem 27.1.4: Mapping hazard**

- Interleaved groups `["A","B","A","B","A"]` have readings $[9,1,3,5,2]$ and observation IDs $0$ through $4$. Produce one sorted list per group, the list repeated on member rows, and a flat group-ordered output preserving IDs with their readings. Compare output shapes and compute the number of logical numeric entries stored in the repeated lists.

## 27.2 Combining and restructuring

### Joining by keys

- Derive inner and left join cardinalities and explain how null handling affects multiplicity.
- Compare equality, semi, and anti joins. Specify cardinality validation, coverage checks, and ordering guarantees.

### Joining by availability

- Define as-of matching and compare directions, exactness, tolerance, partitioning, and sorting requirements.

**Example: Prices known at purchase time**

- Purchases occur at integer minutes $[2,4,7,12]$. Published prices are $100$ cents at minute $1$, $120$ at minute $4$, and $115$ at minute $8$. Publications are usable only strictly after their timestamp and expire when more than three minutes old. Match prices to purchases and retain the publication time.

### Nested fields and changes of shape

- Distinguish List and Struct expressions and analyze how explosion and unnesting affect height and width.
- Explain the handling of null and empty collections and the identity needed to reconstruct parents and children.
- Specify when pivot and unpivot are reversible and analyze colliding cells.

**Example: From parcels to items**

- Parcels P, Q, R have lists of items. P contains pen quantity $2$ and book quantity $1$, Q is empty, and R has an unknown list. Produce only real item rows while keeping a separate parent audit that distinguishes Q and R.

### 27.2 Exercises

**Problem 27.2.1: Lookup integrity**

- Left keys are `["x","x","y",None,"z"]` and right keys are `["x","x","y",None,None]`. Compute inner, left, semi, and anti heights under each null policy. State which validation constraints fail and design a lookup audit that distinguishes ambiguous matches from absent keys.

**Problem 27.2.2: Availability by device**

- Device A produces readings at minutes $2,5,9$ and B at $3,6$. Calibration records for A arrive at $1,5,5$ and for B at $2,7$. Later sequence numbers supersede earlier ones at equal times. Choose explicit calibration values and sequences. Match the latest calibration available strictly before each reading with maximum age three minutes. Audit that no match crosses devices or looks forward.

**Problem 27.2.3: Child identity**

- Parents X, Y, Z, W hold lists $[4,4,1]$, an empty list, a null list, and a list containing one null respectively. Design a normalized parent and child representation that reconstructs the exact original lists, including ties and positions. Verify round-trip identity and explain the consequences of suppressing placeholder rows.

**Problem 27.2.4: Reshape conflict**

- A table records region, quarter, revision, and sales. North has two revisions for Q1, one for Q2, and South only Q2. Construct a concrete input and two wide tables, one retaining every revision and one containing the latest figure per region-quarter. State which representation is reversible and how to distinguish absent observations from reported zeros.

## 27.3 Temporal aggregation

### Event-anchored rolling groups

- Define rolling group endpoints, default anchoring, and closure policies.
- Analyze ties, absent history, multiple entities, and the difference between elapsed time and row count.

### Scheduled groups

- Derive scheduled window bounds and analyze overlap, gaps, and boundary duplication.
- Distinguish start policy, offset, output label, and membership. Explain how to retain missing intervals.
- Compare integer, elapsed, and calendar durations across irregular observations and time changes.

**Example: Three-minute histories and scheduled totals**

- Events at minutes $[0,1,2,5,8]$ carry quantities $[4,7,3,2,5]$. Compute the three-minute total strictly before each event, including the lower endpoint. Then compute three-minute half-open totals on a schedule starting at zero every two minutes. Show counts and interval bounds.

### 27.3 Exercises

**Problem 27.3.1: Boundary ledger**

- Events at integer times $[0,2,2,4,5]$ carry quantities $[1,2,4,8,16]$. Compute rolling counts and sums at every event for width two under all four closure policies. Explain which histories are identical at tied timestamps and how strictly prior information differs from arrival-order history.

**Problem 27.3.2: Overlapping schedules**

- A complete log records events at times $[0,1,4,10,11]$. Build schedules starting at zero with spacing three and widths two, three, and five. Use left closure throughout. Report each event's membership count, reconstruct every scheduled start through time $11$ including empty intervals, and state when summing window counts recovers the event total.

**Problem 27.3.3: Independent clocks**

- Device A starts reporting at minute $1$ and B at minute $4$. Both report every three minutes through minute $19$ inclusive. Compare five-minute groups anchored to each first record with groups anchored to a shared clock at minute zero. Design a table suitable for cross-device comparison and distinguish true inactivity from unobserved time.

**Problem 27.3.4: Calendar consistency**

- A local reporting day runs from midnight to the next midnight. One transition day lasts $23$ elapsed hours and another $25$. A sensor emits one observation at the beginning of each elapsed hour. Compare calendar-day and fixed-duration counts across each transition. Specify timestamp storage, grouping, labeling, and a validation rule that prevents misidentifying a legitimate clock change as data loss.
