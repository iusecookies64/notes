You can sum a column perfectly and still count the wrong thing. Start by finishing the sentence “One row records …” and then ask what identifies that row. We will use that answer to predict when pandas can safely put two values together.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6.

# 6.1 Series, DataFrames, and indexes

If a table contains ticket numbers and prices, can you tell whether adding up the prices gives revenue?

## The observation comes first

> [!abstract] Definition: Grain and candidate key
> The **grain** is the precise unit represented by one record, including any relevant time or version. A **candidate key** is a minimal collection of nonmissing fields guaranteed to distinguish records at that grain. Removing any field from the collection loses that guarantee.

A purchase may have several tickets. A ticket may have several scans. A purchase total stored beside each scan still measures a purchase. Its column name, type and currency can all be correct while its repetition makes a sum meaningless. Write down the grain of each measure as well as the grain of the table.

Treat identifiers, attributes, measurements and outcomes as different roles. A postal code and a count may both arrive as integers. Only the count has a meaningful arithmetic mean. A duration needs a unit, and a rate needs an exposure and a time interval. Decide these before interpreting any summaries.

An observed unique column can disprove very little about the next batch. A repeated value can refute a proposed single-column key, whereas a unique sample merely passes one check. A row number assigned on arrival can identify a row of this file without identifying a real-world event across exports.

## From labeled vectors to tables

> [!abstract] Definition: Series, DataFrame and Index
> A `Series` associates a one-dimensional sequence of values of one dtype with an ordered axis of labels, its `Index`. A `DataFrame` has a row index and a column index. Its columns share the row axis and can have different dtypes.

A useful mental model for a frame with unique column names is a mapping of names to aligned Series. Construct it from a list of mappings when the source delivers records. Missing fields become missing values. A mapping of equal-length lists describes columns positionally. A mapping of Series asks pandas to reconcile their row labels. A two-dimensional NumPy array supplies positional rows and columns to which you attach labels.

Use `shape` to check the number of records and fields, `dtypes` to inspect representation and `info()` to see nonmissing counts for ordinary small tables. Request `show_counts=True` explicitly on wide or long tables. Inspect both ends with `head` and `tail`, then sample with `sample(n=..., random_state=...)` to escape the source ordering. Small samples can miss rare violations. Test key constraints over all rows.

`describe()` summarizes numerical columns by default in a mixed table. `describe(include="all")` also includes summaries such as distinct counts and the most frequent category. Its `count` excludes missing values. `memory_usage(index=True, deep=True)` estimates bytes by column and includes the index. Deep inspection is useful for object-backed strings but cannot predict process memory or the peak cost of a transformation.

> [!example] Example: A fare repeated at every gate
> Each journey is charged once, at its stated fare in cents. A gate log contains triples `(journey, gate, fare)` given by `("a", "in", 250)`, `("a", "out", 250)`, and `("b", "in", 400)`. Each journey has at most one event of each gate type. Audit the proposed event key and calculate the charge for all journeys seen.

**Solution:** The event grain gives us two checks. The key must be complete and each combination may appear only once. Before collapsing records, also test the business rule that each journey has one fare.

```python
import pandas as pd

gates = pd.DataFrame.from_records(
    [("a", "in", 250), ("a", "out", 250), ("b", "in", 400)],
    columns=["journey", "gate", "fare"]
)
key = ["journey", "gate"]
assert gates[key].notna().all().all() and not gates.duplicated(key).any()
fares = gates[["journey", "fare"]].drop_duplicates()
assert fares["journey"].is_unique and fares["fare"].notna().all()
print(gates.shape, gates["fare"].sum(), fares["fare"].sum())
```

The frame has shape $(3,3)$. Adding event rows gives $900$ cents. The distinct journey–fare pairs give $650$ cents. If two records for the same journey disagreed, the uniqueness assertion would stop us from silently selecting a fare. The missing exit for journey `b` does not change the stated billing rule. $\blacksquare$

> [!example] Example: Two sensors return in different orders
> Sensor A reports $10$ and $20$ at sites `w` and `e` respectively. Sensor B reports $21$ and $11$ at sites `e` and `w` respectively. Construct a frame from Series and a second equivalent frame from a matrix. Report the sitewise difference B minus A.

**Solution:** Give each sensor its own labels. Explicitly choose a presentation order for both constructions.

```python
import pandas as pd
import numpy as np

a = pd.Series([10, 20], index=["w", "e"])
b = pd.Series([21, 11], index=["e", "w"])
sites = pd.DataFrame({"A": a, "B": b}, index=["w", "e"])
matrix = pd.DataFrame(np.array([[10, 11], [20, 21]]),
                      index=["w", "e"], columns=["A", "B"])
pd.testing.assert_frame_equal(sites, matrix)
print((sites["B"] - sites["A"]).to_dict())
```

Both differences are $1$. A matrix requires us to do the matching first. The Series constructor route preserves the identities through the match. $\blacksquare$

**Further reading** · [pandas data structures](https://pandas.pydata.org/docs/user_guide/dsintro.html)

## 6.1 Exercises

### Problem 6.1.1: Replayed grant payments

> [!abstract] Problem Statement
> A ledger has fields `(grant, installment, attempt, cents, status)` and rows `(A,1,1,80,failed)`, `(A,1,2,80,paid)`, `(A,2,1,80,paid)`, `(B,1,1,35,paid)`. Attempts restart at $1$ per installment. An installment may be paid at most once. Define the grains, justify minimal keys under the rules, audit the constraints, and report actual disbursement. Give a new row that breaks the payment rule while preserving the event key.

### Problem 6.1.2: Three constructors

> [!abstract] Problem Statement
> Channel `u` has labeled readings `p=3, q=7`. Channel `v` has `r=9, q=8`. Construct equivalent frames ordered `r, p, q` from a mapping of Series, a list of records and a floating-point matrix. Preserve absent readings, verify equivalence including dtypes, and explain the assumptions required by each representation.

### Problem 6.1.3: A deceptive profile

> [!abstract] Problem Statement
> Create two frames of $100$ rows with columns `id` and `amount`. They must have identical first and last five rows, the same shape and dtypes, and identical numerical summaries of `amount`. Exactly one must violate uniqueness of `id`. Design a deterministic audit and calculate the probability that a uniform sample of five rows without replacement exposes the collision when exactly two rows share an ID.

### Problem 6.1.4: Budgeting an import

> [!abstract] Problem Statement
> A file represents $2{,}000{,}000$ observations. Each contains an exact $12$-digit identifier that may start with zeros, three signed $32$-bit counts, and a status drawn from four labels. Propose two faithful in-memory representations, implement them on a deterministic smaller sample, and estimate total memory including indexes. Assess whether a $100$ MiB budget is defensible and identify which parts of your estimate depend on implementation or data.

---

# 6.2 Selecting and assigning

When the row labels are integers, how can you tell whether a request names a row or counts down from the top?

## Labels, positions, and multiplicity

Read a two-axis selection as `frame.loc[row_selector, column_selector]` or `frame.iloc[row_selector, column_selector]`. The first operates in the coordinate system of names. The second counts positions from zero, with negative positions counting back from the end.

| Intention | Label coordinates | Positional coordinates |
| --- | --- | --- |
| One cell on unique axes | `df.at["r", "fee"]` | `df.iat[0, 2]` |
| Several rows, one column | `df.loc[["r", "s"], "fee"]` | `df.iloc[[0, 1], 2]` |
| Preserve a column axis | `df.loc[:, ["fee"]]` | `df.iloc[:, [2]]` |
| Slice both axes | `df.loc["r":"t", "a":"c"]` | `df.iloc[0:3, 0:3]` |

A positional slice excludes its stop. A label slice includes both endpoints when present and traverses the stored order. A sorted index can locate absent bounds by order. On an unsorted index, missing or ambiguous bounds may fail. Sorting changes which records fall between two names.

`at` and `iat` express a scalar intention. Check axis uniqueness before relying on scalar label selection. If a label occurs twice, `loc` can return a Series or a frame where one value was expected. A list of labels can itself repeat a request. Inspect `index.is_unique` and `columns.is_unique` separately.

> [!example] Example: Ticket number versus row number
> The row labels are $20,10,30,10$ in that order and the fees are $7,8,9,11$. Retrieve the fees between labels $20$ and $30$ in stored order, the first two fees, and all fees labeled $10$. Explain the result types.

**Solution:** Use a scalar column key throughout so we can see what the row selection contributes.

```python
import pandas as pd

fees = pd.DataFrame({"fee": [7, 8, 9, 11]}, index=[20, 10, 30, 10])
print(fees.loc[20:30, "fee"].tolist())
print(fees.iloc[:2, 0].tolist())
print(fees.loc[10, "fee"].tolist(), fees.iat[-1, 0])
```

The two slices return Series containing $[7,8,9]$ and $[7,8]$. The scalar label $10$ also produces a Series, containing $[8,11]$. The last positional cell is the scalar $11$. $\blacksquare$

## Mask alignment and ownership

A Boolean Series carries an index. With unique labels, `loc` matches its truth values to the target rows by name. A mask missing a required label can raise an unalignable-index error. A plain Boolean array has only positions and must match the selected axis length. `iloc` accepts a positional Boolean array. Convert a labeled mask only after checking order and deciding how to handle unknowns.

Under pandas 3 Copy-on-Write, a frame or Series derived by indexing behaves independently when written to. Physical buffers may be shared until a write requires separation. Ordinary Python aliasing still applies. After `alias = df` there is only one object.

> [!warning] Chained assignment
> `df["fee"][mask] = 0` directs the write to an intermediate Series. With Copy-on-Write it cannot update `df`. Express the full target in one operation, `df.loc[mask, "fee"] = 0`. If a separate edited result is desired, give that object a name and write to it directly.

> [!example] Example: Corrections from a shuffled review queue
> A frame lists IDs `x, y, z` with fees $3,4,5$. A reviewer supplies flags `z=True, x=False, y=True` in that order. Waive flagged fees in the original frame and retain a pre-update fee Series. What should an alias and the retained Series show under pandas 3?

**Solution:** Keep the reviewer's IDs attached. Save both an alias of the frame and a selection from it.

```python
import pandas as pd

bill = pd.DataFrame({"fee": [3, 4, 5]}, index=["x", "y", "z"])
review = pd.Series([True, False, True], index=["z", "x", "y"])
alias, before = bill, bill["fee"]
bill.loc[review, "fee"] = 0
print(alias["fee"].tolist(), before.tolist())
```

The alias sees $[3,0,0]$. The earlier selection retains $[3,4,5]$. Dropping the mask labels before applying it would instead waive the fees for `x` and `z`. $\blacksquare$

**Further reading** · [Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html) · [Copy-on-Write migration](https://pandas.pydata.org/docs/user_guide/migration.html)

## 6.2 Exercises

### Problem 6.2.1: Two meanings of a range

> [!abstract] Problem Statement
> Use index $[8,2,6,4]$ and column `v` with values $[1,2,3,4]$. Predict and verify `loc[2:4]`, `iloc[2:4]`, and `loc[2:4]` after sorting the index. Then change the last label to $2$. Determine which earlier requests still have unambiguous interpretations and specify an exact replacement for each ambiguous request.

### Problem 6.2.2: A partial review

> [!abstract] Problem Statement
> A frame indexed by `q,r,s,t` contains balances $[11,17,23,31]$. A review Series has `s=True, q=False, u=True`. Reject foreign IDs, preserve unreviewed balances, and halve only approved balances in a floating-point result. Produce diagnostics for both foreign and unreviewed IDs. Specify how your procedure behaves on duplicate review IDs.

### Problem 6.2.3: Ownership audit

> [!abstract] Problem Statement
> Under pandas 3 create `f` with one column `v` containing $[1,2,3]$. Set `g = f`, `h = f.iloc[:2]`, `k = f["v"]`. Execute `g.iat[0,0] = 8`, `h.iat[1,0] = 9`, then `k.iat[2] = 7`. Predict the values in all four objects after each write, verify them, and redesign the sequence so all three writes affect `f` while a separate original is preserved.

### Problem 6.2.4: A stable selection interface

> [!abstract] Problem Statement
> A reporting function must accept a frame and a list of row IDs, preserve request order and repetitions, return exactly one column named `value` as a DataFrame, and reject ambiguous input. Define and test its behavior on empty requests, a single ID, unknown IDs, repeated input labels on either axis, and integer IDs that coincide with valid positions. Demonstrate why returning different types for different request lengths would be unsafe.

---

# 6.3 Alignment and index design

If two arrays have the same shape, what else must be true before you can compare them element by element?

## Arithmetic and assignment have different targets

> [!abstract] Definition: Alignment
> Alignment constructs a common set and order of labels for corresponding axes, then places each operand's values at the matching coordinates. A coordinate missing from an operand needs a missing value or an explicit fill policy.

With unique indexes, ordinary Series arithmetic uses the union of labels. Frame arithmetic matches both axes. A Series added to a frame ordinarily matches column names. Use `df.add(s, axis="index")` to match a Series to rows. In contrast, assigning a Series to a new column preserves the recipient's row axis. Unmatched source labels disappear and uncovered rows become missing.

Choose the target deliberately. `s.reindex(labels)` requests a specific axis and order. `a.align(b, join="inner")` returns two objects on their common labels. The other join policies are `outer`, `left`, and `right`. `fill_value` in `reindex` applies to newly introduced labels. It leaves pre-existing missing observations alone.

> [!warning] Repeated labels
> If indexes differ and the same label occurs repeatedly on both sides, alignment can multiply pairings. Identically ordered equal indexes can instead pair positionally. Reindexing from a nonunique source may fail. Establish uniqueness or an explicit matching rule before relying on a one-to-one comparison.

> [!example] Example: Which forecasts can we score?
> Observed demand is `a=8, b=12, c=6`. Forecasts are `c=9, a=7, d=4`. Compute mean absolute error where both values exist, identify coverage gaps on each side, and attach forecasts to the observed rows.

**Solution:** Establish coverage before discarding any labels. In general a matching label could still hold a missing measurement, so check the paired values too.

```python
import pandas as pd

obs = pd.Series({"a": 8, "b": 12, "c": 6}, name="actual")
pred = pd.Series({"c": 9, "a": 7, "d": 4})
print(obs.index.difference(pred.index).tolist(),
      pred.index.difference(obs.index).tolist())
left, right = obs.align(pred, join="inner")
errors = (left - right).abs().dropna()
assert not errors.empty
print(len(errors), errors.mean())
report = obs.to_frame()
report["forecast"] = pred
print(report["forecast"].tolist())
```

Only `b` lacks a forecast and only `d` lacks an observed row. The two absolute errors are $1$ and $3$, giving a mean of $2$. Assignment produces $[7,\mathrm{NaN},9]$ in observation order. The score describes two of the three observed sites. $\blacksquare$

## Composite identity and the NumPy boundary

An index is a choice of coordinates. Keep a default RangeIndex when row position is disposable and identifiers are ordinary columns. Use `set_index` when names drive repeated selection or alignment. Check key completeness separately from uniqueness. `reset_index()` restores the labels as columns, whereas `drop=True` discards them.

A `MultiIndex` stores tuples as levels and codes. A complete tuple can name a single row while a prefix selects a group. `sort_index()` orders the labels and enables ordered range slicing across levels. `sort_values()` orders by data values. They answer different questions even when their outputs happen to agree.

`to_numpy()` strips axis labels and may coerce columns to a common dtype. Supply a numeric dtype and a missing-value representation when necessary. `copy=False` cannot guarantee no copying, and an array sharing data with pandas may be read-only. Request `copy=True` for an independently writable array. Preserve the exact row and feature order alongside it.

> [!example] Example: A two-part row identity
> Measurements `(site, hour, kW)` are `(b,1,6)`, `(a,2,4)`, and `(a,1,3)`. Build a uniquely indexed table, retrieve site `a` in hour order, and pass all values through a positional routine that doubles each row's power. Restore the doubled values to the original order.

**Solution:** Save the unsorted key order. Use the sorted table's index to label the result of the positional routine before returning to that original order.

```python
import pandas as pd

raw = pd.DataFrame([("b", 1, 6), ("a", 2, 4), ("a", 1, 3)],
                   columns=["site", "hour", "kW"])
keys = ["site", "hour"]
assert raw[keys].notna().all().all() and not raw.duplicated(keys).any()
original = raw.set_index(keys)
ordered = original.sort_index()
print(ordered.loc["a", "kW"].tolist())
x = ordered[["kW"]].to_numpy(dtype=float, copy=True)
doubled = pd.Series(2 * x[:, 0], index=ordered.index)
restored = original.assign(double=doubled).reset_index()
print(restored["double"].tolist())
```

Site `a` gives $[3,4]$. The positional results are $[6,8,12]$, but the restored column reads $[12,8,6]$. Reattaching the sorted coordinates is what makes the last permutation possible. $\blacksquare$

**Further reading** · [DataFrame.align](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.align.html) · [Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)

## 6.3 Exercises

### Problem 6.3.1: Two definitions of coverage

> [!abstract] Problem Statement
> Actuals are `k=5, m=NA, n=7, p=9`. Predictions are `p=8, k=6, m=2, r=5`. Report key overlap, usable pairs, and mean squared error. Return one table on all actual keys and another on the union, distinguishing absence of a row from a missing value in an existing row. Define what the outputs mean if no pair is usable.

### Problem 6.3.2: The square-table trap

> [!abstract] Problem Statement
> A frame with both row and column labels `a,b` contains rows $[2,4]$ and $[8,16]$. A Series indexed `b,a` holds values $[2,4]$. Divide each row by its corresponding value, then divide each column by its corresponding value. Explain the default result, and design a test that exposes an axis error even when all shapes agree.

### Problem 6.3.3: A repeated identifier

> [!abstract] Problem Statement
> Series `u` has labels `a,a,b` and values $[1,3,8]$. Series `v` has labels `a,b,a` and values $[4,5,6]$. Predict and inspect the index and values of their sum. Compare the result with pairing by occurrence order within labels. State the additional business rule needed to justify the latter and propose a stronger key when such a rule is unavailable.

### Problem 6.3.4: Round-trip invariants

> [!abstract] Problem Statement
> Create an unsorted six-row frame with a unique composite key `(meter, day)`, two numeric features, and one nonnumeric attribute. A positional routine expects feature order `[load, temp]` and returns the first feature minus twice the second for each input row. Produce scores in original order after sorting by key. Test invariance to both row and column permutations, then show how to detect repeated keys and a result of unexpected length.

---

# Skeleton Index

## 6.1 Series, DataFrames, and indexes

### The observation comes first

- Define grain and candidate key. Explain how to establish minimality and what a sample can establish.
- Distinguish measurement grain, column role, unit, and record identity. Explain how each affects aggregation.

### From labeled vectors to tables

- Define the three pandas data structures and compare construction from records, arrays, lists, and Series.
- Design an inspection routine and explain what each summary, sample and memory estimate can miss.

**Example: A fare repeated at every gate**

- Each journey is charged once, at its stated fare in cents. A gate log contains triples `(journey, gate, fare)` given by `("a", "in", 250)`, `("a", "out", 250)`, and `("b", "in", 400)`. Each journey has at most one event of each gate type. Audit the proposed event key and calculate the charge for all journeys seen.

**Example: Two sensors return in different orders**

- Sensor A reports $10$ and $20$ at sites `w` and `e` respectively. Sensor B reports $21$ and $11$ at sites `e` and `w` respectively. Construct a frame from Series and a second equivalent frame from a matrix. Report the sitewise difference B minus A.

### 6.1 Exercises

**Problem 6.1.1: Replayed grant payments**

- A ledger has fields `(grant, installment, attempt, cents, status)` and rows `(A,1,1,80,failed)`, `(A,1,2,80,paid)`, `(A,2,1,80,paid)`, `(B,1,1,35,paid)`. Attempts restart at $1$ per installment. An installment may be paid at most once. Define the grains, justify minimal keys under the rules, audit the constraints, and report actual disbursement. Give a new row that breaks the payment rule while preserving the event key.

**Problem 6.1.2: Three constructors**

- Channel `u` has labeled readings `p=3, q=7`. Channel `v` has `r=9, q=8`. Construct equivalent frames ordered `r, p, q` from a mapping of Series, a list of records and a floating-point matrix. Preserve absent readings, verify equivalence including dtypes, and explain the assumptions required by each representation.

**Problem 6.1.3: A deceptive profile**

- Create two frames of $100$ rows with columns `id` and `amount`. They must have identical first and last five rows, the same shape and dtypes, and identical numerical summaries of `amount`. Exactly one must violate uniqueness of `id`. Design a deterministic audit and calculate the probability that a uniform sample of five rows without replacement exposes the collision when exactly two rows share an ID.

**Problem 6.1.4: Budgeting an import**

- A file represents $2{,}000{,}000$ observations. Each contains an exact $12$-digit identifier that may start with zeros, three signed $32$-bit counts, and a status drawn from four labels. Propose two faithful in-memory representations, implement them on a deterministic smaller sample, and estimate total memory including indexes. Assess whether a $100$ MiB budget is defensible and identify which parts of your estimate depend on implementation or data.

## 6.2 Selecting and assigning

### Labels, positions, and multiplicity

- Compare scalar, list, and slice selections on both axes for all four accessors.
- Discuss missing bounds, duplicate labels, negative positions, and dimensionality of results.

**Example: Ticket number versus row number**

- The row labels are $20,10,30,10$ in that order and the fees are $7,8,9,11$. Retrieve the fees between labels $20$ and $30$ in stored order, the first two fees, and all fees labeled $10$. Explain the result types.

### Mask alignment and ownership

- Explain the semantics of Boolean selectors with and without labels, including incomplete coverage.
- Trace ownership through aliasing, derived selections, and mutation. Explain why chained assignment is unreliable.

**Example: Corrections from a shuffled review queue**

- A frame lists IDs `x, y, z` with fees $3,4,5$. A reviewer supplies flags `z=True, x=False, y=True` in that order. Waive flagged fees in the original frame and retain a pre-update fee Series. What should an alias and the retained Series show under pandas 3?

### 6.2 Exercises

**Problem 6.2.1: Two meanings of a range**

- Use index $[8,2,6,4]$ and column `v` with values $[1,2,3,4]$. Predict and verify `loc[2:4]`, `iloc[2:4]`, and `loc[2:4]` after sorting the index. Then change the last label to $2$. Determine which earlier requests still have unambiguous interpretations and specify an exact replacement for each ambiguous request.

**Problem 6.2.2: A partial review**

- A frame indexed by `q,r,s,t` contains balances $[11,17,23,31]$. A review Series has `s=True, q=False, u=True`. Reject foreign IDs, preserve unreviewed balances, and halve only approved balances in a floating-point result. Produce diagnostics for both foreign and unreviewed IDs. Specify how your procedure behaves on duplicate review IDs.

**Problem 6.2.3: Ownership audit**

- Under pandas 3 create `f` with one column `v` containing $[1,2,3]$. Set `g = f`, `h = f.iloc[:2]`, `k = f["v"]`. Execute `g.iat[0,0] = 8`, `h.iat[1,0] = 9`, then `k.iat[2] = 7`. Predict the values in all four objects after each write, verify them, and redesign the sequence so all three writes affect `f` while a separate original is preserved.

**Problem 6.2.4: A stable selection interface**

- A reporting function must accept a frame and a list of row IDs, preserve request order and repetitions, return exactly one column named `value` as a DataFrame, and reject ambiguous input. Define and test its behavior on empty requests, a single ID, unknown IDs, repeated input labels on either axis, and integer IDs that coincide with valid positions. Demonstrate why returning different types for different request lengths would be unsafe.

## 6.3 Alignment and index design

### Arithmetic and assignment have different targets

- Define alignment and predict the target axes for Series arithmetic, frame arithmetic, and column assignment.
- Compare reindexing, alignment policies, and missing-value handling. Explain how duplicate labels complicate pairing.

**Example: Which forecasts can we score?**

- Observed demand is `a=8, b=12, c=6`. Forecasts are `c=9, a=7, d=4`. Compute mean absolute error where both values exist, identify coverage gaps on each side, and attach forecasts to the observed rows.

### Composite identity and the NumPy boundary

- Explain the consequences of setting, sorting, and resetting simple and hierarchical indexes.
- Specify a safe contract for crossing into NumPy and restoring labeled results.

**Example: A two-part row identity**

- Measurements `(site, hour, kW)` are `(b,1,6)`, `(a,2,4)`, and `(a,1,3)`. Build a uniquely indexed table, retrieve site `a` in hour order, and pass all values through a positional routine that doubles each row's power. Restore the doubled values to the original order.

### 6.3 Exercises

**Problem 6.3.1: Two definitions of coverage**

- Actuals are `k=5, m=NA, n=7, p=9`. Predictions are `p=8, k=6, m=2, r=5`. Report key overlap, usable pairs, and mean squared error. Return one table on all actual keys and another on the union, distinguishing absence of a row from a missing value in an existing row. Define what the outputs mean if no pair is usable.

**Problem 6.3.2: The square-table trap**

- A frame with both row and column labels `a,b` contains rows $[2,4]$ and $[8,16]$. A Series indexed `b,a` holds values $[2,4]$. Divide each row by its corresponding value, then divide each column by its corresponding value. Explain the default result, and design a test that exposes an axis error even when all shapes agree.

**Problem 6.3.3: A repeated identifier**

- Series `u` has labels `a,a,b` and values $[1,3,8]$. Series `v` has labels `a,b,a` and values $[4,5,6]$. Predict and inspect the index and values of their sum. Compare the result with pairing by occurrence order within labels. State the additional business rule needed to justify the latter and propose a stronger key when such a rule is unavailable.

**Problem 6.3.4: Round-trip invariants**

- Create an unsorted six-row frame with a unique composite key `(meter, day)`, two numeric features, and one nonnumeric attribute. A positional routine expects feature order `[load, temp]` and returns the first feature minus twice the second for each input row. Produce scores in original order after sorting by key. Test invariance to both row and column permutations, then show how to detect repeated keys and a result of unexpected length.
