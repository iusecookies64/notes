A reader can create a perfectly usable DataFrame from the wrong interpretation of a file. Work backwards from what must survive the import. The spreadsheet and Parquet examples also use openpyxl 3.1.5 and PyArrow 26.0.1.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6.

# 7.1 Reading delimited data

How could an import finish with the expected number of rows while silently changing which customers those rows represent?

## Describe the file before reading it

> [!abstract] Definition: Parsing contract
> A parsing contract specifies how bytes become characters, characters become fields and records, and field text becomes typed values. A schema adds the meanings and constraints those values must satisfy.

A delimited file is a small language. A comma inside a quoted address belongs to the address. A newline inside a quoted field need not start a record. Specify `encoding` from the producer's contract, commonly `utf-8` or `utf-8-sig` for a UTF-8 byte-order mark. A successful decode under a permissive encoding offers little evidence of correctness. Check recognizable text and fail on unexpected bytes.

| Decision | pandas arguments | Risk to test |
| --- | --- | --- |
| Field syntax | `sep`, `quotechar`, `doublequote`, `escapechar` | Literal separators and embedded quotes |
| Table start | `header`, `names`, `skiprows`, `comment` | Metadata interpreted as data, first row lost |
| Numeric convention | `decimal`, `thousands` | A magnitude changed by a punctuation rule |
| Projection | `usecols` | Ignored unexpected fields or reordered columns |
| Interpretation | `dtype`, `na_values`, `keep_default_na` | Destroyed leading zeros or legal codes |

With `header=0`, the header is the first eligible line after handling comments and blank lines under ordinary defaults. With `header=None`, supply names if the source lacks them. Supplying `names` for a file that already has a header requires an explicit header policy. Select final column order with an explicit column list after `usecols`.

A dtype controls conversion, while missing-token recognition has its own rules. For identifiers that can literally equal `NA`, specify a string dtype and choose the missing vocabulary separately. Read the data dictionary before letting the parser reinterpret short codes.

> [!example] Example: A valid region called NA
> A UTF-8 semicolon-delimited export has a hash-prefixed metadata line and fields `id, region, price, label`. Its records are `001;NA;1,50;"x;y"` and `010;EU;?;z`. Preserve the three-character IDs, both regions and the label punctuation. Interpret `?` only in price and use a decimal comma.

**Solution:** Work from bytes so the encoding is tested. Declare text and numeric conventions independently.

```python
import pandas as pd

from io import BytesIO

payload = '# export\nid;region;price;label\n001;NA;1,50;"x;y"\n010;EU;?;z\n'
frame = pd.read_csv(
    BytesIO(payload.encode("utf-8")), encoding="utf-8",
    sep=";", comment="#", quotechar='"', decimal=",",
    dtype={"id": "string", "region": "string", "price": "Float64"},
    keep_default_na=False, na_values={"price": ["?"]}
)
print(frame["id"].tolist(), frame["region"].tolist(), frame.at[0, "label"])
print(frame["price"].tolist())
```

The identifiers remain `001` and `010`, and `NA` survives alongside `EU`. The first label contains the literal semicolon in `x;y`. The numerical column holds $1.5$ and a missing value. Converting a previously parsed integer to text would already have lost the original ID width. $\blacksquare$

## Bounded reads and global checks

`on_bad_lines="error"` makes certain malformed records, notably excess fields, fail loudly. Short rows can be padded, and projecting columns can conceal malformed trailing fields. A field count check, value validation and reconciliation to the source manifest answer different questions. If records may be rejected, preserve the original input, the source location where available and a reason for rejection. Silently skipping rows changes the population.

`chunksize` makes `read_csv` return an iterator. Keep only the state required for the final computation. Setting `low_memory` controls internal parsing in the C engine and alone does not turn a full read into a stream. Declare dtypes across chunks to avoid inference drift.

For chunks with observed totals $s_j$ and nonmissing counts $n_j$, the pooled mean is

$$
\bar{x}=\frac{\sum_j s_j}{\sum_j n_j}
$$

when the denominator is positive. The mean of chunk means weights chunks equally, giving individual observations different weights when counts differ. Exact distinct counts, uniqueness checks and medians generally need more state than a pair of counters.

> [!example] Example: A duplicate spanning chunks
> The records `(id,x)` are `(a,4)`, `(b,8)`, `(c,NA)`, `(a,12)`, `(d,20)`. Read at most two rows per chunk. Report the overall mean of recorded values before deduplication, the number of rows and every repeated ID.

**Solution:** Track a running sum and count alongside two sets. Check keys one by one so repeats inside a chunk also count.

```python
import pandas as pd

from io import StringIO

source = StringIO("id,x\na,4\nb,8\nc,NA\na,12\nd,20\n")
seen, repeated = set(), set()
total = count = rows = 0
with pd.read_csv(source, chunksize=2, dtype={"id": "string", "x": "Int64"}) as reader:
    for chunk in reader:
        assert chunk["id"].notna().all()
        rows += len(chunk)
        total += int(chunk["x"].sum())
        count += int(chunk["x"].count())
        for key in chunk["id"]:
            if key in seen:
                repeated.add(key)
            seen.add(key)
print(rows, total / count if count else None, sorted(repeated))
```

Five rows contribute four values totaling $44$, giving $11$. The second appearance of `a` crosses a chunk boundary. This calculation retains each recorded value because the requested statistic precedes any decision on conflicting records. The key sets grow with the number of distinct IDs. $\blacksquare$

**Further reading** · [pandas.read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)

## 7.1 Exercises

### Problem 7.1.1: A codebook in conflict

> [!abstract] Problem Statement
> A comma-separated source contains header `sku,market,units,note` and records `0009,NA,0,"red, large"`, `0010,EU,-,NA`, `0011,NA,4,"a ""quote"""`. The token `-` is missing only in units. All other text is literal. Import just `market, sku, units` in that order, then independently verify all notes. Compare with default inference and quantify any change in market coverage.

### Problem 7.1.2: Counting records

> [!abstract] Problem Statement
> Create a UTF-8 CSV with a metadata row, one header, two valid observations including one quoted multiline field, one short record, and one record with an extra field. Deliver a strict import and a diagnostic import. Reconcile the number of physical lines, logical records, accepted rows, and rejected records while preserving raw evidence for every rejection.

### Problem 7.1.3: A streaming variance

> [!abstract] Problem Statement
> A stream contains readings $[8,\mathrm{NA},12,100,100,\mathrm{NA},9]$. Compute the population mean and variance with bounded numerical state and no second pass. Verify invariance to every chunk size from one through seven. Specify behavior for empty and entirely missing input and investigate precision after adding $10^{12}$ to each observed reading.

### Problem 7.1.4: What a preview can miss

> [!abstract] Problem Statement
> Design a file with $1003$ data rows whose first $1000$ support an incorrect type inference for each of an identifier, an optional integer count, and a category. Give explicit contracts, produce a reader that enforces them for any chunk size, and classify each late record as valid or rejected. Explain which information cannot be recovered after a lossy first import.

---

# 7.2 Structured and relational sources

When a document contains an array of objects, which table should contain a document with an empty array?

## Parent records and child collections

A JSON object can nest attributes and repeat children. Flattening an attribute such as a city adds a column. Expanding a list of items changes the grain to one row per item. These operations have different conservation rules. If parent $i$ owns $k_i$ items, expect $\sum_i k_i$ child rows and a separate parent record even when $k_i=0$.

A Python list of flat dictionaries can go directly to `DataFrame.from_records`. For one JSON object per line, `read_json(..., lines=True)` reads the stream as records and supports chunking. Supply explicit types for fragile identifiers. Use `json_normalize` with `record_path` for the child list and `meta` for parent fields. Prefix names when both levels share field names.

> [!warning] Independent arrays
> Expanding two unrelated arrays per parent into all pairings changes their individual counts. Keep separate child tables unless a position or identifier genuinely links the arrays. Preserve a stable parent key, a child key or ordinal, and source provenance.

> [!example] Example: Deliveries with no packages
> A line-delimited JSON batch `B7` contains shipment `s1` for zone `N` with packages `p1` and `p2`, and shipment `s2` for zone `S` with no packages. Create parent and child tables, preserving batch, zone and shipment identity. Verify both grains.

**Solution:** Read the document stream once, then form two projections. Both levels use the field name `id`, so prefix package keys.

```python
import pandas as pd

from io import StringIO

payload = (
    '{"id":"s1","zone":"N","boxes":[{"id":"p1"},{"id":"p2"}]}\n'
    '{"id":"s2","zone":"S","boxes":[]}\n'
)
docs = pd.read_json(StringIO(payload), lines=True, dtype={"id": "string"})
docs["batch"] = "B7"
parents = docs.drop(columns="boxes")
children = pd.json_normalize(docs.to_dict("records"), record_path="boxes",
                             meta=["batch", "id", "zone"], record_prefix="box_")
assert not parents.duplicated(["batch", "id"]).any()
assert not children.duplicated(["batch", "id", "box_id"]).any()
assert len(children) == docs["boxes"].str.len().sum()
print(parents["id"].tolist(), children[["id", "box_id"]].values.tolist())
```

The parents are `s1` and `s2`. The package pairs are `(s1,p1)` and `(s1,p2)`. Counting distinct shipment IDs in the child table would miss an entire shipment. Both output tables happen to have two rows, which demonstrates why row counts alone are a weak check. $\blacksquare$

## Spreadsheets and queries

A worksheet combines values, formulas, formats, headings and often totals. Choose a sheet by name, locate the true header, project fields, and remove footers only when their role has been verified. An Excel cell storing $7$ with display format `000` is different from one containing the characters `007`. A string conversion of the first cell cannot recover the intended width without an external rule. Confirm whether computed cells have current cached results.

For a relational extract, use `read_sql_query` with an explicit projection and parameter binding supported by the driver. SQLite uses question marks in the example below. Bind data values, choose identifiers from vetted names, and request a deterministic `ORDER BY` when order matters. Use a stable database snapshot for multiple related queries. Record the query version, parameter values, extraction time and source snapshot alongside the output.

Parquet is useful for intermediate typed tables. `to_parquet(..., index=False)` writes only columns. Move a meaningful index into columns first. `read_parquet(..., columns=...)` can read a projection. Confirm the schema after reloading, particularly when crossing tools.

> [!example] Example: A spreadsheet with a title row
> A workbook sheet `Counts` has a title above the header, text codes `007` and `010`, counts $4$ and $9$, and a trailing total of $13$. Construct the workbook in memory and read only the observations. Reconcile the total.

**Solution:** Write the header one row below the title. The producer guarantees exactly one footer. Read it separately so a stale total can be detected.

```python
import pandas as pd

from io import BytesIO

book = BytesIO()
data = pd.DataFrame({"code": ["007", "010", "TOTAL"], "count": [4, 9, 13]})
with pd.ExcelWriter(book, engine="openpyxl") as writer:
    data.to_excel(writer, sheet_name="Counts", startrow=1, index=False)
    writer.sheets["Counts"]["A1"] = "Stock count"
sheet = pd.read_excel(book, sheet_name="Counts", header=1,
                      dtype={"code": "string", "count": "Int64"},
                      engine="openpyxl")
assert sheet.iloc[-1]["code"] == "TOTAL"
items = sheet.iloc[:-1]
assert items["count"].notna().all()
assert items["count"].sum() == sheet.iloc[-1]["count"]
print(items["code"].tolist(), items["count"].sum())
```

The body preserves `007` and `010`, and its sum of $13$ agrees with the footer. Reading the entire sheet as observations would double the reported stock. $\blacksquare$

> [!example] Example: A parameterized extract
> An SQLite table contains orders `(id, zone, cents)` given by `(3,N,80)`, `(1,N,40)`, `(2,S,95)`. Return zone `N` orders worth at least $40$ cents in increasing ID order, then verify a Parquet projection of IDs.

**Solution:** Use a disposable in-memory database and buffer. The query explicitly defines which records and columns survive.

```python
import pandas as pd

from contextlib import closing
from io import BytesIO
import sqlite3

with closing(sqlite3.connect(":memory:")) as conn:
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, zone TEXT, cents INTEGER)")
    conn.executemany("INSERT INTO orders VALUES (?,?,?)",
                     [(3, "N", 80), (1, "N", 40), (2, "S", 95)])
    result = pd.read_sql_query(
        "SELECT id, cents FROM orders WHERE zone = ? AND cents >= ? ORDER BY id",
        conn, params=("N", 40)
    )
buffer = BytesIO()
result.to_parquet(buffer, engine="pyarrow", index=False)
ids = pd.read_parquet(buffer, columns=["id"], engine="pyarrow")
pd.testing.assert_frame_equal(ids, result[["id"]])
print(ids["id"].tolist(), result["cents"].sum())
```

The IDs return as $[1,3]$. The original query result totals $120$ cents. We checked only the projected column in the reload. A claim about preserved monetary values would require reading and checking those values too. $\blacksquare$

**Further reading** · [Normalizing JSON](https://pandas.pydata.org/docs/reference/api/pandas.json_normalize.html) · [Reading Excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html) · [SQL queries](https://pandas.pydata.org/docs/reference/api/pandas.read_sql_query.html) · [Writing Parquet](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_parquet.html)

## 7.2 Exercises

### Problem 7.2.1: Two independent arrays

> [!abstract] Problem Statement
> Two documents have fields `(id, items, tags)` with values `(a,[p,q],[hot,new,local])` and `(b,[],[new])`. No relationship exists between a particular tag and a particular item. Create a lossless relational representation preserving order and reconstruct both documents. Quantify how a single all-pairs table would distort counts.

### Problem 7.2.2: A changing worksheet

> [!abstract] Problem Statement
> Construct two workbook sheets with headers `code, qty`. The first has one title line, codes stored as text `001` and `012`, and a total row. The second has two title lines, codes stored as integers $1$ and $12$, and no total. Each sheet has quantities $3$ and $4$. All codes have width three by contract. Combine both sheets, preserve sheet identity and original representation, and demonstrate rejection of a third sheet containing an over-width code.

### Problem 7.2.3: Two pages of results

> [!abstract] Problem Statement
> An SQLite table initially holds IDs $2,4,6,8$ with payloads equal to their squared IDs. Read the first two rows by ascending ID. A row with ID $1$ and payload $1$ then arrives. Analyze an offset-based second page, compare it with a key-based continuation, and define a reproducible export contract when the required output is the original four rows.

### Problem 7.2.4: Missing, empty, or malformed

> [!abstract] Problem Statement
> Four JSON documents have IDs `a,b,c,d`. Their `children` fields respectively contain an empty list, null, no field, and a list with child IDs `x,x`. The contract requires an explicit list with unique child IDs per parent. A fifth document has ID `e` and list `[x,y]`. Design a parent and child ingestion audit that distinguishes each state, prevents partial acceptance of invalid documents, and reconciles all five inputs.

---

# 7.3 Schema checks and round trips

What would convince you that a table survived export and reload with its meaning intact?

## Separate representation from validity

> [!abstract] Definition: Schema
> A schema describes named fields, their representations and meanings, nullability and allowed domains, together with cross-field constraints and the key at the intended grain.

Use `Int64` for nullable whole counts, `boolean` for a binary flag that can be unknown, and `string` for nullable text. An ordered categorical encodes a finite vocabulary and its precedence. Date and time values need a precision, an interpretation of any timezone-free input, and a policy for conversion. `pd.to_datetime(..., utc=True)` treats naive inputs as UTC. That is correct only when it matches the source contract.

Validate vocabulary before coercing to a categorical, because unknown labels can become missing. Validate a key for completeness and uniqueness independently. A range rule such as `between(0, 100)` can itself return missing values. Decide how to handle those before a Boolean reduction whose default may skip them.

Report failures with the source row ID and rule, and distinguish batch-level failures such as a missing column from record-level failures. Use explicit exceptions for production checks that must remain active under Python optimization. The assertions here test example results.

> [!example] Example: A vocabulary check before conversion
> A batch contains rows `(id, state, score)` equal to `(x,new,50)`, `(x,done,101)`, `(y,pending,90)`, and `(z,done,NA)`. IDs must be unique and complete. Allowed states are `new` and `done`. Scores must be whole numbers from $0$ to $100$, but may be missing for `new` only. Report all failed rules per row.

**Solution:** Initialize one Boolean column per defect. Keep duplicate checks on the original batch so dropping an invalid occurrence cannot make its partner seem valid.

```python
import pandas as pd

batch = pd.DataFrame({"id": list("xxyz"), "state": ["new","done","pending","done"],
                      "score": pd.array([50, 101, 90, None], dtype="Int64")})
required = {"id", "state", "score"}
if not batch.columns.is_unique or not required.issubset(batch.columns):
    raise ValueError("Unexpected input schema")
score = batch["score"]
bad = pd.DataFrame({
    "key": batch["id"].isna() | batch["id"].duplicated(keep=False),
    "state": batch["state"].isin(["new", "done"]).eq(False),
    "range": score.notna() & score.between(0, 100).eq(False),
    "required": score.isna() & batch["state"].eq("new").fillna(False).eq(False)
})
print([bad.columns[row].tolist() for row in bad.to_numpy(dtype=bool)])
```

Row zero fails the key rule. Row one fails both key and range. Row two has an unknown state. Row three lacks a required score. Five violations affect four records. A sum of violation counts is not a rejected-row count. $\blacksquare$

## Define what equality means

A technical round trip compares a frame to what comes back after serialization. Before testing, define whether row order matters, whether the index is data, whether category order and unused levels matter, and what precision loss is acceptable. An exact integer ID deserves exact comparison. A measured float may justify specific tolerances in its own units.

`pd.testing.assert_frame_equal` reports differences in values, axes and types. Use `check_exact=True` for exact values and request strict index type checks where they matter. For floating-point approximations, set `check_exact=False` with explicit `rtol` and `atol` on only the appropriate columns. When row order is immaterial, verify the key before sorting both sides by that key.

A passed round trip proves fidelity to the supplied table under the chosen comparison. It cannot recover a code already destroyed during parsing. Check independent source totals and key sets at ingestion as well.

> [!example] Example: Preserving an operational index
> A frame indexed by named string key `job` contains IDs `a,b`, nullable attempt counts $[2,\mathrm{NA}]$, flags `[True,NA]`, ordered stages `[open,held]` with allowed order `open,held,closed`, and UTC dates January 1 and 2, 2025 at midnight. Write Parquet without an implicit index and restore the exact original frame.

**Solution:** Move the key into an ordinary column. Declare the time resolution so the test covers a known representation.

```python
import pandas as pd

from io import BytesIO

original = pd.DataFrame({
    "job": pd.array(["a", "b"], dtype="string"),
    "attempt": pd.array([2, None], dtype="Int64"),
    "flag": pd.array([True, None], dtype="boolean"),
    "stage": pd.Categorical(["open", "held"], ["open", "held", "closed"], ordered=True),
    "at": pd.to_datetime(["2025-01-01", "2025-01-02"], utc=True).as_unit("us")
}).set_index("job")
buf = BytesIO()
original.reset_index().to_parquet(buf, index=False, engine="pyarrow")
restored = pd.read_parquet(buf, engine="pyarrow").set_index("job")
pd.testing.assert_frame_equal(original, restored, check_exact=True, check_index_type=True)
print(restored.index.tolist(), restored["stage"].cat.categories.tolist())
```

The keys are `a,b` and the levels include the unused `closed`. Comparing only observed stage values would have missed the loss of that permitted future state. This check covers this particular pandas and PyArrow path. Other readers may interpret metadata differently. $\blacksquare$

**Further reading** · [DataFrame.to_parquet](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_parquet.html) · [Nullable types](https://pandas.pydata.org/docs/user_guide/missing_data.html)

## 7.3 Exercises

### Problem 7.3.1: Count records or violations?

> [!abstract] Problem Statement
> Validate rows `(id,kind,qty)` equal to `(a,issue,4)`, `(a,return,-3)`, `(b,issue,NA)`, `(NA,other,0)`, and `(c,return,4)`. IDs are required and unique, quantities are required whole numbers, issues are positive and returns negative. Unknown kinds have no sign rule. Report every defect by record and by rule, then repeat after removing the quantity column.

### Problem 7.3.2: Lossless vocabulary

> [!abstract] Problem Statement
> A priority field has ordered levels `low, normal, high, urgent`. The input is `[normal,low,critical,NA]`. Missing priorities are allowed. Demonstrate the information loss of premature casting and design a valid export with a separate rejection table. Preserve unused vocabulary and verify the distinction between missing and rejected values after reloading.

### Problem 7.3.3: Time semantics

> [!abstract] Problem Statement
> The records `2025-02-02T09:30:00+05:30`, `2025-02-02T04:00:00Z` and `2025-02-02 04:00:00` arrive with distinct IDs. The last source has no documented timezone. Create a strict import preserving original text and distinguish known instants from unresolved local times. Choose and verify a temporal representation through a Parquet round trip without collapsing IDs.

### Problem 7.3.4: Adversarial round trips

> [!abstract] Problem Statement
> Build a five-row table with a nonconsecutive unique integer index, a nullable Boolean, a nullable integer, a floating-point measurement accurate to $0.01$ units, and an ordered category. Construct separate altered copies with reordered rows, a changed key, reversed category order, a measurement displaced by $0.005$, and a true flag replaced by a gap. Specify the acceptable changes for an order-independent export and implement a comparison that enforces your specification.

---

# Skeleton Index

## 7.1 Reading delimited data

### Describe the file before reading it

- Define a parsing contract and explain why successful decoding and parsing are insufficient.
- Explain quoting, header discovery, column order, numeric conventions and missing-marker policy. 

**Example: A valid region called NA**

- A UTF-8 semicolon-delimited export has a hash-prefixed metadata line and fields `id, region, price, label`. Its records are `001;NA;1,50;"x;y"` and `010;EU;?;z`. Preserve the three-character IDs, both regions and the label punctuation. Interpret `?` only in price and use a decimal comma.

### Bounded reads and global checks

- Compare malformed-record handling, value checks, and reconciliation.
- Derive a chunked mean with gaps. Discuss which global checks require growing state.

**Example: A duplicate spanning chunks**

- The records `(id,x)` are `(a,4)`, `(b,8)`, `(c,NA)`, `(a,12)`, `(d,20)`. Read at most two rows per chunk. Report the overall mean of recorded values before deduplication, the number of rows and every repeated ID.

### 7.1 Exercises

**Problem 7.1.1: A codebook in conflict**

- A comma-separated source contains header `sku,market,units,note` and records `0009,NA,0,"red, large"`, `0010,EU,-,NA`, `0011,NA,4,"a ""quote"""`. The token `-` is missing only in units. All other text is literal. Import just `market, sku, units` in that order, then independently verify all notes. Compare with default inference and quantify any change in market coverage.

**Problem 7.1.2: Counting records**

- Create a UTF-8 CSV with a metadata row, one header, two valid observations including one quoted multiline field, one short record, and one record with an extra field. Deliver a strict import and a diagnostic import. Reconcile the number of physical lines, logical records, accepted rows, and rejected records while preserving raw evidence for every rejection.

**Problem 7.1.3: A streaming variance**

- A stream contains readings $[8,\mathrm{NA},12,100,100,\mathrm{NA},9]$. Compute the population mean and variance with bounded numerical state and no second pass. Verify invariance to every chunk size from one through seven. Specify behavior for empty and entirely missing input and investigate precision after adding $10^{12}$ to each observed reading.

**Problem 7.1.4: What a preview can miss**

- Design a file with $1003$ data rows whose first $1000$ support an incorrect type inference for each of an identifier, an optional integer count, and a category. Give explicit contracts, produce a reader that enforces them for any chunk size, and classify each late record as valid or rejected. Explain which information cannot be recovered after a lossy first import.

## 7.2 Structured and relational sources

### Parent records and child collections

- Contrast flattening with list expansion and derive expected row counts.
- Explain line-delimited JSON ingestion, metadata propagation, collisions, and independent child collections.

**Example: Deliveries with no packages**

- A line-delimited JSON batch `B7` contains shipment `s1` for zone `N` with packages `p1` and `p2`, and shipment `s2` for zone `S` with no packages. Create parent and child tables, preserving batch, zone and shipment identity. Verify both grains.

### Spreadsheets and queries

- Explain how worksheet formatting, headers, formulas and footers influence ingestion.
- Specify a reproducible database extraction, including parameter binding and order.
- Explain how projection and index storage affect a Parquet handoff.

**Example: A spreadsheet with a title row**

- A workbook sheet `Counts` has a title above the header, text codes `007` and `010`, counts $4$ and $9$, and a trailing total of $13$. Construct the workbook in memory and read only the observations. Reconcile the total.

**Example: A parameterized extract**

- An SQLite table contains orders `(id, zone, cents)` given by `(3,N,80)`, `(1,N,40)`, `(2,S,95)`. Return zone `N` orders worth at least $40$ cents in increasing ID order, then verify a Parquet projection of IDs.

### 7.2 Exercises

**Problem 7.2.1: Two independent arrays**

- Two documents have fields `(id, items, tags)` with values `(a,[p,q],[hot,new,local])` and `(b,[],[new])`. No relationship exists between a particular tag and a particular item. Create a lossless relational representation preserving order and reconstruct both documents. Quantify how a single all-pairs table would distort counts.

**Problem 7.2.2: A changing worksheet**

- Construct two workbook sheets with headers `code, qty`. The first has one title line, codes stored as text `001` and `012`, and a total row. The second has two title lines, codes stored as integers $1$ and $12$, and no total. Each sheet has quantities $3$ and $4$. All codes have width three by contract. Combine both sheets, preserve sheet identity and original representation, and demonstrate rejection of a third sheet containing an over-width code.

**Problem 7.2.3: Two pages of results**

- An SQLite table initially holds IDs $2,4,6,8$ with payloads equal to their squared IDs. Read the first two rows by ascending ID. A row with ID $1$ and payload $1$ then arrives. Analyze an offset-based second page, compare it with a key-based continuation, and define a reproducible export contract when the required output is the original four rows.

**Problem 7.2.4: Missing, empty, or malformed**

- Four JSON documents have IDs `a,b,c,d`. Their `children` fields respectively contain an empty list, null, no field, and a list with child IDs `x,x`. The contract requires an explicit list with unique child IDs per parent. A fifth document has ID `e` and list `[x,y]`. Design a parent and child ingestion audit that distinguishes each state, prevents partial acceptance of invalid documents, and reconciles all five inputs.

## 7.3 Schema checks and round trips

### Separate representation from validity

- Define a schema and select appropriate dtypes for nullable, categorical and temporal fields.
- Design a validation order that preserves evidence and distinguishes record defects from batch defects.

**Example: A vocabulary check before conversion**

- A batch contains rows `(id, state, score)` equal to `(x,new,50)`, `(x,done,101)`, `(y,pending,90)`, and `(z,done,NA)`. IDs must be unique and complete. Allowed states are `new` and `done`. Scores must be whole numbers from $0$ to $100$, but may be missing for `new` only. Report all failed rules per row.

### Define what equality means

- Define round-trip equality for dimensions, axes, labels, dtypes, categories, timestamps and numerical values.
- Explain which errors a successful reload cannot detect.

**Example: Preserving an operational index**

- A frame indexed by named string key `job` contains IDs `a,b`, nullable attempt counts $[2,\mathrm{NA}]$, flags `[True,NA]`, ordered stages `[open,held]` with allowed order `open,held,closed`, and UTC dates January 1 and 2, 2025 at midnight. Write Parquet without an implicit index and restore the exact original frame.

### 7.3 Exercises

**Problem 7.3.1: Count records or violations?**

- Validate rows `(id,kind,qty)` equal to `(a,issue,4)`, `(a,return,-3)`, `(b,issue,NA)`, `(NA,other,0)`, and `(c,return,4)`. IDs are required and unique, quantities are required whole numbers, issues are positive and returns negative. Unknown kinds have no sign rule. Report every defect by record and by rule, then repeat after removing the quantity column.

**Problem 7.3.2: Lossless vocabulary**

- A priority field has ordered levels `low, normal, high, urgent`. The input is `[normal,low,critical,NA]`. Missing priorities are allowed. Demonstrate the information loss of premature casting and design a valid export with a separate rejection table. Preserve unused vocabulary and verify the distinction between missing and rejected values after reloading.

**Problem 7.3.3: Time semantics**

- The records `2025-02-02T09:30:00+05:30`, `2025-02-02T04:00:00Z` and `2025-02-02 04:00:00` arrive with distinct IDs. The last source has no documented timezone. Create a strict import preserving original text and distinguish known instants from unresolved local times. Choose and verify a temporal representation through a Parquet round trip without collapsing IDs.

**Problem 7.3.4: Adversarial round trips**

- Build a five-row table with a nonconsecutive unique integer index, a nullable Boolean, a nullable integer, a floating-point measurement accurate to $0.01$ units, and an ordered category. Construct separate altered copies with reordered rows, a changed key, reversed category order, a measurement displaced by $0.005$, and a true flag replaced by a gap. Specify the acceptable changes for an order-independent export and implement a comparison that enforces your specification.
