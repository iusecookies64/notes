You can move a table between libraries without changing its meaning yet pay for a complete copy. To predict that cost, separate logical values, their physical buffers and the interface expected by the next consumer.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6. The Arrow examples use PyArrow 26.0.1.

# 24.1 Physical representation

If a million rows have twenty fields each, how much unrelated data must a program touch to sum just one field?

## Values and validity

A row-oriented layout groups fields of an observation together. That arrangement suits retrieving most attributes of one record. A columnar layout stores values of a field together. A scan over one numerical field can traverse contiguous values without stepping past unrelated fields. A full record now requires consulting several arrays. Access pattern matters more than an unconditional preference for either layout.

> [!abstract] Definition: Arrow array
> An Arrow array represents a typed logical sequence using a length, a logical offset, a null count, physical buffers and, for some types, child arrays or a dictionary. The type determines how those buffers are interpreted.

In a simple fixed-width integer array the values buffer reserves $w$ bytes per position. A validity bitmap, when present, uses one bit per position. A set bit means valid. Bits within each byte are addressed from the least significant end. A null still occupies a position. Its value bytes carry no usable meaning.

For a fresh unsliced array of $n$ fixed-width values with a bitmap, the logical payload excluding allocation padding and object overhead is

$$
B=nw+\left\lceil\frac{n}{8}\right\rceil .
$$

The bitmap can be omitted when every position is valid. Arrow Boolean values themselves use packed bits. The fixed-byte model above applies to byte-width types, not every Arrow type.

A slice can reference the same allocation at a new logical offset. For visible position $i$ and array offset $o$, inspect bitmap byte $\lfloor(o+i)/8\rfloor$ at bit $(o+i)\bmod 8$. A tiny slice can keep a much larger allocation alive. The visible row count alone cannot tell you what memory is reclaimable.

> [!example] Example: Reading a bitmap across a byte boundary
> Construct a signed $16$-bit array containing $[7,\mathrm{null},2,8,4,1,0,\mathrm{null},6,9]$. Inspect its buffers and decode validity for a four-element slice beginning at position six. Determine whether the slice reuses the values buffer.

**Solution:** Use the physical offset of the slice when looking up validity bits. Compare addresses within this process while both arrays are alive.

```python
import pyarrow as pa

a = pa.array([7, None, 2, 8, 4, 1, 0, None, 6, 9], type=pa.int16())
view = a.slice(6, 4)
bitmap, values = a.buffers()
raw = bitmap.to_pybytes()
bits = [(raw[j // 8] >> (j % 8)) & 1 for j in range(view.offset, view.offset + len(view))]
print(bitmap.size, values.size, bits)
print(view.to_pylist(), values.address == view.buffers()[1].address)
```

The buffers expose $2$ validity bytes and $20$ value bytes. The bits are $[1,0,1,1]$, giving $[0,\mathrm{null},6,9]$. The addresses match. The valid zero and the adjacent null have completely different meanings even when inspecting value bytes might suggest otherwise. $\blacksquare$

## Offsets, dictionaries and floating-point gaps

For ordinary Arrow `string` values, each element occupies a span of the UTF-8 data buffer. A fresh array of length $n$ has $n+1$ signed $32$-bit offsets. Value $i$ spans the half-open interval $[o_i,o_{i+1})$. The terminal offset makes the final length computable. `large_string` uses wider offsets. Count encoded bytes, not characters. An empty string has a valid zero-length span. Validity distinguishes a null, whose span must not be interpreted as a string.

Dictionary encoding replaces repeated values with integer indices into a separate array. If $k$ distinct long strings recur in $n$ rows, compare the storage of the $k$ dictionary entries and $n$ indices with the original offsets and repeated bytes. Near-unique short strings can make the dictionary more expensive. Index codes are local to their dictionary. Two chunks may map code zero to different labels.

Floating-point NaN is a representable value. Arrow can store it at a **valid** position independently of a null. Ordinary `pa.array` construction from a Python list preserves a floating NaN by default. Conversion using pandas semantics can classify it as missing. Choose the convention explicitly when that distinction matters.

> [!example] Example: Bytes are not characters
> Inspect the UTF-8 strings `["é", "", None, "é", "cat"]`. Report offsets, stored data bytes, the dictionary and codes. Separately compare Arrow and pandas-style null counts for `[1.0, NaN, None]`.

**Solution:** Read the offsets as native numerical values from the ordinary string array. Use a direct validity count on each floating array.

```python
import pyarrow as pa

import numpy as np

words = pa.array(["é", "", None, "é", "cat"], type=pa.string())
_, offsets, data = words.buffers()
encoded = words.dictionary_encode()
print(np.frombuffer(offsets, dtype=np.int32).tolist(), data.size)
print(encoded.dictionary.to_pylist(), encoded.indices.to_pylist())
v = [1.0, float("nan"), None]
print(pa.array(v, from_pandas=False).null_count, pa.array(v, from_pandas=True).null_count)
```

The offsets are $[0,2,2,2,4,7]$, covering seven bytes. Each accented character occupies two UTF-8 bytes. The dictionary is `["é", "", "cat"]` and the codes are `[0,1,None,0,2]`. The two floating arrays report one and two nulls respectively. The original spelling of a missing observation cannot be recovered from a null count. $\blacksquare$

**Further reading** · [Arrow columnar format](https://arrow.apache.org/docs/format/Columnar.html) · [In-memory data model](https://arrow.apache.org/docs/python/data.html)

## 24.1 Exercises

### Problem 24.1.1: The retained parent

> [!abstract] Problem Statement
> An unsliced array stores $1{,}000{,}003$ signed $32$-bit values with a validity bitmap. A slice retains $17$ positions beginning at offset $15$. Calculate the parent payload, the minimum bytes needed for an independent compact copy, and the bitmap bytes touched by the slice. State when materializing the small result could reduce process memory.

### Problem 24.1.2: Distinguishing absence

> [!abstract] Problem Statement
> Construct an Arrow string array containing `["A","猫","",None,"é","A"]`. Predict every offset and valid bit, verify them from buffers, and decode the slice starting at position one with length four. Explain which claims about the data bytes at the null position are safe to make for a general Arrow producer.

### Problem 24.1.3: When does a dictionary pay?

> [!abstract] Problem Statement
> A column has $100{,}000$ nonmissing UTF-8 strings of exactly $12$ bytes each. Compare plain $32$-bit offsets with dictionary storage using $32$-bit codes and a plain string dictionary. Derive the maximum number of distinct values for which the dictionary uses strictly less payload. Exclude object overhead and padding. Analyze what changes for a sliced column retaining all dictionary entries.

### Problem 24.1.4: Two kinds of invalidity

> [!abstract] Problem Statement
> Use floating observations $[0,\mathrm{NaN},\mathrm{null},+\infty,-2,\mathrm{NaN}]$. Construct an Arrow array retaining each distinct condition, define disjoint masks for the observed cases and then apply a policy accepting only finite measurements. Compare with construction under pandas semantics. Quantify what information the second path loses.

---

# 24.2 Logical structure

Can a table have a single schema even when its columns arrive in differently sized pieces?

## Fields and nested types

> [!abstract] Definition: Field and schema
> A field specifies a name, data type, declared nullability and optional metadata. A schema orders the fields of a record and can carry additional metadata applying to the whole collection.

A type specifies how to interpret values. `pa.decimal128(12, 2)` means twelve significant decimal digits in total with two fractional places. Construct monetary values from strings via `Decimal` to avoid silently introducing a binary floating-point approximation. `pa.timestamp("us", tz="UTC")` gives an integer time count interpreted with microsecond resolution and timezone metadata. A timezone-free source requires an independent interpretation before conversion.

`pa.list_(T)` describes a variable number of child values for each parent. Offsets partition a child array into lists. A missing list, an empty list and a present list containing one null describe three different states. `pa.struct` names child fields at the same logical row. A null parent struct masks its children even when their buffers contain values. A present struct whose fields are all missing still records a present parent.

Use field metadata for a unit and schema metadata for a version or source. Metadata keys and values are represented as bytes. Decide which metadata belongs to the compatibility contract. `schema.equals(other, check_metadata=True)` makes that decision explicit for exact comparisons.

> [!warning] Declarations and evidence
> A schema can declare a nonnullable key. Validate the resulting data's null count and uniqueness separately. Shape and buffer consistency checks do not establish domain constraints.

> [!example] Example: A typed receipt
> Define a receipt with required string ID, an amount of $12.30$ currency units, a UTC instant at midnight on January 1, 2025, an empty list of tags and a present destination struct with missing city. Use exact cents, microsecond timestamps, schema version `1` and unit metadata on the amount. Verify the ID and the distinctions in the nested fields.

**Solution:** Construct a schema first so inference from one empty collection and one missing city cannot decide their future types.

```python
import pyarrow as pa

from decimal import Decimal
from datetime import datetime, timezone

schema = pa.schema([
    pa.field("id", pa.string(), nullable=False),
    pa.field("amount", pa.decimal128(12, 2), metadata={b"unit": b"currency"}),
    pa.field("at", pa.timestamp("us", tz="UTC")),
    pa.field("tags", pa.list_(pa.string())),
    pa.field("destination", pa.struct([("city", pa.string())]))
], metadata={b"version": b"1"})
receipt = pa.Table.from_pylist([{
    "id": "r1", "amount": Decimal("12.30"),
    "at": datetime(2025, 1, 1, tzinfo=timezone.utc),
    "tags": [], "destination": {"city": None}
}], schema=schema)
receipt.validate(full=True)
assert receipt["id"].null_count == 0 and len(set(receipt["id"].to_pylist())) == len(receipt)
print(receipt["amount"][0].as_py(), receipt["tags"][0].as_py(),
      receipt["destination"][0].as_py())
print(receipt.schema.equals(schema.remove_metadata(), check_metadata=True))
```

The amount retains two decimal places. Tags return an empty list and destination returns `{"city": None}`. Both parents are present. Removing schema metadata fails the explicit metadata comparison even though it leaves the physical data unchanged. $\blacksquare$

## Arrays, chunks, batches and tables

An `Array` holds one typed sequence. A `ChunkedArray` presents several arrays of the same type as one logical sequence. The chunks preserve input boundaries and can often be assembled without copying the values. A `RecordBatch` combines equally long arrays under one schema. A `Table` combines equally long logical columns that may have different internal chunk boundaries.

Imagine column A has chunks of lengths $2,3$ while B has lengths $4,1$. Both have five rows. A record batch needs a single array per column, so a conversion that avoids merging buffers must respect the boundaries at rows $2$ and $4$. This gives batches of lengths $2,2,1$. A smaller `max_chunksize` can introduce additional boundaries. It is an upper bound.

`table.to_batches()` exposes batch views. `Table.from_batches` reconstructs a table from compatible batches. `combine_chunks()` can simplify downstream conversion but often allocates and copies. Very large binary columns may need multiple chunks for offset limits. Avoid consolidating a table merely to make its layout look regular.

> [!example] Example: One schema, two chunk schedules
> Column `a` consists of chunks `[1,2]` and `[3,4,5]`. Column `b` consists of `[10,20,30,40]` and `[50]`. Build a table, inspect its batch sizes, reconstruct it and check logical equality before and after consolidation.

**Solution:** Let both columns keep their original segmentation. Compare values rather than chunk identity when checking the reconstructed table.

```python
import pyarrow as pa

a = pa.chunked_array([[1, 2], [3, 4, 5]])
b = pa.chunked_array([[10, 20, 30, 40], [50]])
table = pa.table({"a": a, "b": b})
batches = table.to_batches()
again = pa.Table.from_batches(batches)
compact = table.combine_chunks()
assert again.equals(table) and compact.equals(table)
print([batch.num_rows for batch in batches])
print([column.num_chunks for column in compact.columns])
```

The batches contain $2,2,1$ rows. Consolidation gives one chunk in each column for these small integers. The reconstructed and compact tables compare equal even though their physical boundaries differ. $\blacksquare$

**Further reading** · [Arrow data structures](https://arrow.apache.org/docs/python/data.html) · [Nested physical layouts](https://arrow.apache.org/docs/format/Columnar.html)

## 24.2 Exercises

### Problem 24.2.1: An ambiguous first batch

> [!abstract] Problem Statement
> The first record batch contains two measurements with empty sample lists, no location values and prices `"0.10"` and `"12.00"`. A second contains samples $[1.5,2.0]$, a location with latitude and longitude, and price `"9.99"`. Specify an explicit schema admitting both batches, include units and version metadata and verify concatenation. Explain the risk of inferring the schema solely from the first batch.

### Problem 24.2.2: Nested missingness

> [!abstract] Problem Statement
> Create four rows with list values `None`, `[]`, `[None]` and `[3,None]`. Add a struct containing nullable fields `x` and `y` that distinguishes a null parent from a present parent with two missing children. Report parent and child counts under clearly stated denominators. Verify that reconstruction retains each distinction.

### Problem 24.2.3: A fragmented stream

> [!abstract] Problem Statement
> Three columns have chunk lengths $(3,4,2)$, $(1,5,3)$ and $(4,5)$. Predict the boundaries of the largest consecutive batches requiring no chunk merges. Construct the table and compare batch sizes with and without a maximum of two rows. Determine which original chunk boundaries survive reassembly.

### Problem 24.2.4: Compatible on paper

> [!abstract] Problem Statement
> Two schemas both describe `id: int64`, `amount: decimal128(10,2)` and `at: timestamp[us, UTC]`. The first requires IDs, records amount in USD and carries version `1`. The second allows missing IDs, records amount in EUR and carries version `2`. Define physical, logical and business compatibility tests. Specify which decisions require information outside either schema before a union can be authorized.

---

# 24.3 Interchange and computation

If two libraries display the same sequence of numbers, how can you tell whether they share the underlying storage?

## The requirements for sharing

> [!abstract] Definition: Zero-copy conversion
> A conversion is zero-copy with respect to a specified payload when the destination reuses that payload's storage. Creating a wrapper, metadata or another array in the same operation can still allocate memory.

A contiguous NumPy vector and an Arrow array of a compatible fixed-width primitive type can have the same physical layout. A strided NumPy view generally needs repacking because Arrow's primitive values follow one another at a fixed element width. Arrow's separate validity bitmap and packed Boolean representation cause further mismatches with ordinary NumPy arrays.

`array.to_numpy(zero_copy_only=True)` requests a failure if sharing is impossible. A borrowed view is normally read-only. Use a deliberate copy when the destination needs to mutate. In the other direction, a mutable source buffer can remain accessible to the original NumPy owner. Treat all aliases as immutable while Arrow uses the data.

Pandas adds another decision. NumPy-backed columns with missing integers may coerce to floating point on a default conversion. Pandas extension types, including Arrow-backed columns via `types_mapper=pd.ArrowDtype`, can retain richer semantics. A whole DataFrame may allocate even if one column could be shared. A claim about an individual buffer does not imply zero-copy conversion of an entire table.

> [!example] Example: Two outcomes from one conversion request
> Round-trip the contiguous NumPy vector $[2,4,6,8]$ of signed $64$-bit integers through Arrow. Test memory sharing and writeability. Try the same zero-copy return with Arrow values $[2,\mathrm{null},6,8]$ and supply a deliberate floating-point fallback.

**Solution:** Ask the consumer to enforce the sharing requirement, and make the fallback a separate explicit decision.

```python
import pyarrow as pa

import numpy as np

source = np.array([2, 4, 6, 8], dtype=np.int64)
arr = pa.array(source)
view = arr.to_numpy(zero_copy_only=True)
print(np.shares_memory(source, view), view.flags.writeable)
nullable = pa.array([2, None, 6, 8], type=pa.int64())
try:
    nullable.to_numpy(zero_copy_only=True)
except pa.ArrowInvalid:
    converted = nullable.to_numpy(zero_copy_only=False)
    print(converted.dtype, converted.tolist())
```

The contiguous vector shares storage and the returned NumPy view is read-only. The nullable conversion requires materialization and produces a floating array with a NaN in its second position. This fallback is acceptable for these small values. Large integer IDs can lose exactness in a floating representation. $\blacksquare$

## Kernel semantics and round-trip evidence

An Arrow compute kernel operates on typed arrays or scalars. `pc.filter` selects observations by a Boolean mask, dropping unknown selections by default. With `null_selection_behavior="emit_null"`, an unknown test contributes a null output slot. `pc.take` gathers positions in the supplied order and permits repeated positions. Selecting table columns by name with `table.select` changes the field set without filtering rows.

A safe `pc.cast` checks supported loss conditions such as out-of-range integers or timestamps that would discard finer time units. It cannot check whether seconds were mistakenly labeled milliseconds by the producer. Test precision with a value that really needs the finest unit. Comparing only whole-second timestamps cannot expose a lost microsecond.

`Table.from_pandas` can preserve index information in schema metadata and physical columns. The default commonly stores a RangeIndex as metadata. `preserve_index=True` requests stored index values and `False` excludes them. For interchange with consumers unaware of pandas metadata, move a business identifier into a named column and verify it after conversion.

> [!example] Example: Preserving identity and time
> A pandas frame indexed by `a,b,c` contains nullable counts $[3,\mathrm{NA},7]$ and UTC times $1,1000,2000$ microseconds after the Unix epoch. Filter counts above four under both unknown-selection policies, gather counts in order $[2,0,2]$, test a cast to milliseconds and verify a pandas round trip.

**Solution:** Request a physical index column and retain the pandas metadata. Pick a timestamp whose microseconds cannot survive millisecond storage.

```python
import pyarrow as pa

import pandas as pd
import pyarrow.compute as pc

frame = pd.DataFrame({
    "n": pd.array([3, None, 7], dtype="Int64"),
    "at": pd.to_datetime([1, 1000, 2000], unit="us", utc=True).as_unit("us")
}, index=pd.Index(list("abc"), name="id"))
table = pa.Table.from_pandas(frame, preserve_index=True)
counts = table["n"]
mask = pc.greater(counts, 4)
print(pc.filter(counts, mask).to_pylist())
print(pc.filter(counts, mask, null_selection_behavior="emit_null").to_pylist())
print(pc.take(counts, pa.array([2, 0, 2])).to_pylist())
try:
    pc.cast(table["at"], pa.timestamp("ms", tz="UTC"), safe=True)
except pa.ArrowInvalid:
    print("Loss of precision rejected")
pd.testing.assert_frame_equal(frame, table.to_pandas(), check_exact=True)
```

Filtering yields $[7]$ or $[\mathrm{null},7]$ depending on the policy. Gathering yields $[7,3,7]$. The first timestamp lies strictly between adjacent milliseconds, so safe conversion rejects it. The unchanged Arrow table returns the original index, nullable integers and time precision. $\blacksquare$

**Further reading** · [pandas integration](https://arrow.apache.org/docs/python/pandas.html) · [Arrow compute functions](https://arrow.apache.org/docs/python/compute.html)

## 24.3 Exercises

### Problem 24.3.1: A sharing matrix

> [!abstract] Problem Statement
> Use a contiguous NumPy vector of signed $32$-bit integers from zero through nine, its every-other-element slice, a Boolean array of the same length and a nullable Arrow integer array with one gap. For each applicable direction, test whether conversion shares memory, allocates or rejects a strict sharing request. State what each test proves about ownership.

### Problem 24.3.2: An identifier near the precision limit

> [!abstract] Problem Statement
> Create Arrow IDs $[2^{53},2^{53}+1,\mathrm{null},2^{53}+3]$ as signed integers. Convert them into ordinary NumPy storage and into an Arrow-backed pandas column. Compare exact observed IDs and missingness against the source. Recommend a handoff representation when the destination demands stable integer equality.

### Problem 24.3.3: Filter or gather?

> [!abstract] Problem Statement
> Values are $[3,\mathrm{null},8,2,9]$ and a review mask is `[True,None,False,None,True]`. Apply both Arrow filter policies and gather positions $[4,1,4,0]$. For each output report its row count, null count and surviving source identities. Determine what additional information would allow recovery of the original row correspondence after filtering.

### Problem 24.3.4: The insufficient round trip

> [!abstract] Problem Statement
> An event table contains a named index with repeated labels, nullable counts and timezone-aware timestamps at $0,999,1000,1001$ microseconds after the epoch. A consumer discards custom schema metadata and accepts only millisecond fields. Design a reproducible export that either preserves all information or explicitly rejects this contract. Demonstrate why a test using only the first and third rows is inadequate.

---

# Skeleton Index

## 24.1 Physical representation

### Values and validity

- Compare row and column layouts for point retrieval and scans.
- Define the components of an Arrow array. Derive payload and validity addressing for fixed-width values and slices.
- Explain why slice size and retained allocation size can differ.

**Example: Reading a bitmap across a byte boundary**

- Construct a signed $16$-bit array containing $[7,\mathrm{null},2,8,4,1,0,\mathrm{null},6,9]$. Inspect its buffers and decode validity for a four-element slice beginning at position six. Determine whether the slice reuses the values buffer.

### Offsets, dictionaries and floating-point gaps

- Derive variable-width addressing and compare empty strings with nulls.
- Explain dictionary representation, memory trade-offs and the scope of integer codes.
- Distinguish NaN and null semantics across input conventions.

**Example: Bytes are not characters**

- Inspect the UTF-8 strings `["é", "", None, "é", "cat"]`. Report offsets, stored data bytes, the dictionary and codes. Separately compare Arrow and pandas-style null counts for `[1.0, NaN, None]`.

### 24.1 Exercises

**Problem 24.1.1: The retained parent**

- An unsliced array stores $1{,}000{,}003$ signed $32$-bit values with a validity bitmap. A slice retains $17$ positions beginning at offset $15$. Calculate the parent payload, the minimum bytes needed for an independent compact copy, and the bitmap bytes touched by the slice. State when materializing the small result could reduce process memory.

**Problem 24.1.2: Distinguishing absence**

- Construct an Arrow string array containing `["A","猫","",None,"é","A"]`. Predict every offset and valid bit, verify them from buffers, and decode the slice starting at position one with length four. Explain which claims about the data bytes at the null position are safe to make for a general Arrow producer.

**Problem 24.1.3: When does a dictionary pay?**

- A column has $100{,}000$ nonmissing UTF-8 strings of exactly $12$ bytes each. Compare plain $32$-bit offsets with dictionary storage using $32$-bit codes and a plain string dictionary. Derive the maximum number of distinct values for which the dictionary uses strictly less payload. Exclude object overhead and padding. Analyze what changes for a sliced column retaining all dictionary entries.

**Problem 24.1.4: Two kinds of invalidity**

- Use floating observations $[0,\mathrm{NaN},\mathrm{null},+\infty,-2,\mathrm{NaN}]$. Construct an Arrow array retaining each distinct condition, define disjoint masks for the observed cases and then apply a policy accepting only finite measurements. Compare with construction under pandas semantics. Quantify what information the second path loses.

## 24.2 Logical structure

### Fields and nested types

- Define fields, schemas and metadata. Distinguish type parameters from application-level constraints.
- Compare nested lists and structs, including nulls at parent and child level.
- Specify monetary and temporal representations with explicit precision and meaning.

**Example: A typed receipt**

- Define a receipt with required string ID, an amount of $12.30$ currency units, a UTC instant at midnight on January 1, 2025, an empty list of tags and a present destination struct with missing city. Use exact cents, microsecond timestamps, schema version `1` and unit metadata on the amount. Verify the ID and the distinctions in the nested fields.

### Arrays, chunks, batches and tables

- Define an array, chunked array, record batch and table.
- Derive valid batch boundaries from independently chunked columns and explain the costs of consolidation.

**Example: One schema, two chunk schedules**

- Column `a` consists of chunks `[1,2]` and `[3,4,5]`. Column `b` consists of `[10,20,30,40]` and `[50]`. Build a table, inspect its batch sizes, reconstruct it and check logical equality before and after consolidation.

### 24.2 Exercises

**Problem 24.2.1: An ambiguous first batch**

- The first record batch contains two measurements with empty sample lists, no location values and prices `"0.10"` and `"12.00"`. A second contains samples $[1.5,2.0]$, a location with latitude and longitude, and price `"9.99"`. Specify an explicit schema admitting both batches, include units and version metadata and verify concatenation. Explain the risk of inferring the schema solely from the first batch.

**Problem 24.2.2: Nested missingness**

- Create four rows with list values `None`, `[]`, `[None]` and `[3,None]`. Add a struct containing nullable fields `x` and `y` that distinguishes a null parent from a present parent with two missing children. Report parent and child counts under clearly stated denominators. Verify that reconstruction retains each distinction.

**Problem 24.2.3: A fragmented stream**

- Three columns have chunk lengths $(3,4,2)$, $(1,5,3)$ and $(4,5)$. Predict the boundaries of the largest consecutive batches requiring no chunk merges. Construct the table and compare batch sizes with and without a maximum of two rows. Determine which original chunk boundaries survive reassembly.

**Problem 24.2.4: Compatible on paper**

- Two schemas both describe `id: int64`, `amount: decimal128(10,2)` and `at: timestamp[us, UTC]`. The first requires IDs, records amount in USD and carries version `1`. The second allows missing IDs, records amount in EUR and carries version `2`. Define physical, logical and business compatibility tests. Specify which decisions require information outside either schema before a union can be authorized.

## 24.3 Interchange and computation

### The requirements for sharing

- Define a payload-specific sharing guarantee. Identify the conditions required by ordinary NumPy arrays.
- Compare mutable ownership, read-only views, strided input, packed Booleans and nullable integer representations.

**Example: Two outcomes from one conversion request**

- Round-trip the contiguous NumPy vector $[2,4,6,8]$ of signed $64$-bit integers through Arrow. Test memory sharing and writeability. Try the same zero-copy return with Arrow values $[2,\mathrm{null},6,8]$ and supply a deliberate floating-point fallback.

### Kernel semantics and round-trip evidence

- Compare filtering, positional gathering and column selection. Explain both policies for a null predicate.
- Design tests for index identity, missingness and temporal precision. State what a safe cast cannot validate.

**Example: Preserving identity and time**

- A pandas frame indexed by `a,b,c` contains nullable counts $[3,\mathrm{NA},7]$ and UTC times $1,1000,2000$ microseconds after the Unix epoch. Filter counts above four under both unknown-selection policies, gather counts in order $[2,0,2]$, test a cast to milliseconds and verify a pandas round trip.

### 24.3 Exercises

**Problem 24.3.1: A sharing matrix**

- Use a contiguous NumPy vector of signed $32$-bit integers from zero through nine, its every-other-element slice, a Boolean array of the same length and a nullable Arrow integer array with one gap. For each applicable direction, test whether conversion shares memory, allocates or rejects a strict sharing request. State what each test proves about ownership.

**Problem 24.3.2: An identifier near the precision limit**

- Create Arrow IDs $[2^{53},2^{53}+1,\mathrm{null},2^{53}+3]$ as signed integers. Convert them into ordinary NumPy storage and into an Arrow-backed pandas column. Compare exact observed IDs and missingness against the source. Recommend a handoff representation when the destination demands stable integer equality.

**Problem 24.3.3: Filter or gather?**

- Values are $[3,\mathrm{null},8,2,9]$ and a review mask is `[True,None,False,None,True]`. Apply both Arrow filter policies and gather positions $[4,1,4,0]$. For each output report its row count, null count and surviving source identities. Determine what additional information would allow recovery of the original row correspondence after filtering.

**Problem 24.3.4: The insufficient round trip**

- An event table contains a named index with repeated labels, nullable counts and timezone-aware timestamps at $0,999,1000,1001$ microseconds after the epoch. A consumer discards custom schema metadata and accepts only millisecond fields. Design a reproducible export that either preserves all information or explicitly rejects this contract. Demonstrate why a test using only the first and third rows is inadequate.
