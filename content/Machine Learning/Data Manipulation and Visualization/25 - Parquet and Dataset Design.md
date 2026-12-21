A selective query has two sizes. One is the number of rows it returns. The other is how much data it has to read, decode and test along the way. Good dataset design brings the two closer together.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6. The Arrow examples use PyArrow 26.0.1.

# 25.1 Inside a Parquet file

Two files contain the same rows, the same schema and the same number of row groups. Why might one require a much larger scan for the same predicate?

## Memory formats and storage formats

Arrow arrays describe values in memory. Arrow IPC provides a stream or file representation of schemas and record batches suited to transferring that structure. An IPC file can support direct access to compatible uncompressed buffers under appropriate conditions. Parquet organizes columns for storage, compression and selective analytical reads. A reader normally decodes Parquet data into new arrays before computation.

> [!abstract] Definition: Parquet storage hierarchy
> A **row group** is a horizontal subdivision of the table. For each physical leaf column, the group contains a **column chunk**. A column chunk contains pages, including data pages and possibly a dictionary page. File metadata records the schema, row groups and locations needed to find the chunks.

A flat table with $g$ row groups and $c$ columns has $gc$ column chunks. The same count for a nested table depends on its physical leaf paths. Lists and structs also require information to reconstruct nesting and missingness. A Parquet column chunk and an in-memory Arrow chunk are different objects. A reader can choose new batch boundaries.

**Encoding** describes how values are represented within pages. Dictionary encoding stores distinct values once and writes indices. Repeated runs of small integers can benefit from run-length and bit-packing techniques. **Compression** then reduces the encoded bytes using a codec such as Snappy or Zstandard. Different distributions favor different choices. Repeated strings may benefit from a dictionary, while nearly unique identifiers can make it expensive.

Read the footer metadata to find row counts, physical paths, compression, encodings, compressed sizes and available statistics. The sum of compressed chunk sizes does not include every byte of the file. Headers, footer metadata, indexes and alignment can affect totals. The reported uncompressed sizes describe encoded storage before compression and need not equal the memory use of a decoded table.

> [!example] Example: Inventory before decoding
> Write six records with IDs $0$ through $5$ and zones `A,A,B,B,A,A` into an in-memory Parquet file. Use two rows per group and Snappy compression. Report the physical column chunk count, the ID range of each group and the compressed size attributable to the zone chunks.

**Solution:** Read metadata through a Parquet file object. Select the known leaf positions in this flat schema.

```python
import pyarrow as pa

import pyarrow.parquet as pq

table = pa.table({"id": list(range(6)), "zone": list("AABBAA")})
sink = pa.BufferOutputStream()
pq.write_table(table, sink, row_group_size=2, compression="snappy", write_statistics=True)
payload = sink.getvalue()
meta = pq.ParquetFile(pa.BufferReader(payload)).metadata
groups = [meta.row_group(i) for i in range(meta.num_row_groups)]
print(meta.num_rows, sum(g.num_columns for g in groups))
print([(g.column(0).statistics.min, g.column(0).statistics.max) for g in groups])
print(sum(g.column(1).total_compressed_size for g in groups), payload.size)
```

Six rows split into three groups with two physical columns each, giving six column chunks. The ID intervals are $[0,1]$, $[2,3]$ and $[4,5]$. The zone chunks occupy $183$ compressed bytes in a $1420$-byte file in the tested environment. Tiny files make the surrounding metadata especially significant. $\blacksquare$

## What bounds can rule out

For a numerical column with reliable minimum $m$ and maximum $M$, consider a half-open query $a\leq x<b$. A group is impossible when

$$
M<a \quad\text{or}\quad m\geq b .
$$

The first condition puts every observed value below the interval. The second places all of them at or beyond its excluded endpoint. If neither holds, the interval overlaps the bounds, which does not imply that the group contains a match. Values may be sparse within the interval. Missing statistics require a conservative decision unless other information rules the group out.

Sorting or clustering by a frequently filtered field can narrow per-group ranges. Smaller groups can improve discrimination, but increase metadata and may reduce compression or add read overhead. Larger groups amortize some costs and can force decoding extra observations. Choosing a row count alone cannot control bytes when variable-length values or skew make row widths unpredictable.

> [!example] Example: An ordering experiment
> Write IDs $0$ through $11$ in ascending order and again in order $[0,3,6,9,1,4,7,10,2,5,8,11]$. Use groups of four. Which groups survive a metadata screen for $4\leq\mathrm{id}<6$? Compare candidate rows and actual matches.

**Solution:** Apply the exclusion rule to each file's stored bounds and verify the result with an actual filtered read.

```python
import pyarrow as pa

import pyarrow.parquet as pq

for ids in [list(range(12)), [0, 3, 6, 9, 1, 4, 7, 10, 2, 5, 8, 11]]:
    sink = pa.BufferOutputStream()
    pq.write_table(pa.table({"id": ids}), sink, row_group_size=4)
    buf = sink.getvalue()
    meta = pq.ParquetFile(pa.BufferReader(buf)).metadata
    candidates = []
    for j in range(meta.num_row_groups):
        stats = meta.row_group(j).column(0).statistics
        if stats.max >= 4 and stats.min < 6:
            candidates.append(j)
    matches = pq.read_table(pa.BufferReader(buf), filters=[("id", ">=", 4), ("id", "<", 6)])
    print(candidates, sorted(matches["id"].to_pylist()))
```

The sorted file leaves group $1$, or four candidate rows. The interleaved file leaves all three groups, or twelve candidates. Both return IDs $4$ and $5$. We measured candidate groups, not disk bytes or elapsed time. Caching and reader behavior can further influence actual work. $\blacksquare$

**Further reading** · [ParquetFile](https://arrow.apache.org/docs/python/generated/pyarrow.parquet.ParquetFile.html) · [Writing a Parquet table](https://arrow.apache.org/docs/python/generated/pyarrow.parquet.write_table.html)

## 25.1 Exercises

### Problem 25.1.1: An inventory of a nested file

> [!abstract] Problem Statement
> Write nine rows with fields `id`, `pair` containing integer fields `x,y`, and `tags` containing lists of strings, with no more than four rows per group. Define deterministic values including one empty list and one null struct. Predict and inspect the physical paths, row-group lengths and number of column chunks. Verify the original nested values after a read.

### Problem 25.1.2: Half-open boundaries

> [!abstract] Problem Statement
> Four groups have reliable bounds $[0,9]$, $[10,20]$, $[20,25]$ and $[7,21]$ respectively. A fifth has no statistics. Analyze pruning for $10\leq x<20$ and for $10<x\leq20$. For each surviving group determine whether the bounds force a matching value or merely permit one. Assume both reported extrema were observed.

### Problem 25.1.3: Dictionary economics

> [!abstract] Problem Statement
> Create two columns of $30{,}000$ equal-length strings, one cycling through five codes and one containing unique codes. Compare compressed chunk sizes under dictionary encoding enabled and disabled, using the same codec and group sizes. Inspect actual encoding metadata and distinguish what the experiment establishes from what would require a larger benchmark.

### Problem 25.1.4: Two competing orders

> [!abstract] Problem Statement
> A complete grid contains $12$ months, $20$ regions per month and $100$ records per region-month. A file uses groups of $1000$ rows. Compare month-major and region-major order for a query selecting one month and a query selecting one region. Derive candidate row counts under min–max pruning for month $5$ and region $7$ using one-based labels. Choose a layout when month queries occur four times as often as region queries under equal per-row scan cost.

---

# 25.2 Reading a dataset selectively

If the output contains only customer IDs, why might a reader also need to load an amount column?

## Discovery, projection and selection

> [!abstract] Definition: Dataset and fragment
> A Dataset is a logical collection of rows from sources exposed under a schema. A fragment is a scan unit within that collection, often a file. A fragment can carry a partition expression describing facts true of its rows.

`ds.dataset(root, format="parquet", partitioning="hive")` discovers files and recognizes directory components such as `year=2025/region=west` as partition values. A partition field may be absent from the file itself. Its value comes from the path. Confirm that the path describes the contents correctly and supply an explicit partition schema if inference could change the interpretation of a code.

A projection names required output columns. A filter names a condition on source rows. Building it with `ds.field` creates an expression for a future scan. Use parentheses around comparisons and combine them with elementwise operators. Python's scalar `and` cannot combine deferred expression objects.

Think in stages. Partition information can eliminate whole files. Stored column statistics can then eliminate row groups. The remaining data may require reading fields used only by the filter. Decode and test remaining rows, then return the requested projection. A scan returning only IDs can therefore touch an amount column to decide which IDs qualify. Missing predicate values do not count as true matches.

`get_fragments(filter=...)` reports fragments compatible with the expression based on available partition information. It cannot certify that all returned fragments contain matching rows. Inspect row-group information separately.

> [!example] Example: Two files, one qualifying ID
> Create Hive partitions `region=east` and `region=west`. The east records have IDs $1,2$ and amounts $[80,90]$. The west records have IDs $3,4$ and amounts $[25,70]$. Return only IDs in the west with amount at least $50$. Identify candidate files without reading their data values.

**Solution:** Use transient directories so the partition structure is real. Keep the partition key out of the files themselves.

```python
import pyarrow as pa

from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow.dataset as ds
import pyarrow.parquet as pq

with TemporaryDirectory() as root:
    for region, ids, amounts in [("east", [1, 2], [80, 90]), ("west", [3, 4], [25, 70])]:
        folder = Path(root) / f"region={region}"
        folder.mkdir()
        pq.write_table(pa.table({"id": ids, "amount": amounts}), folder / "part.parquet")
    dataset = ds.dataset(root, format="parquet", partitioning="hive")
    predicate = (ds.field("region") == "west") & (ds.field("amount") >= 50)
    print([Path(f.path).parent.name for f in dataset.get_fragments(filter=predicate)])
    result = dataset.to_table(columns=["id"], filter=predicate)
    print(result.to_pydict())
```

Only `region=west` survives the directory test. Within that file, ID $3$ fails the amount requirement and ID $4$ survives. The output dictionary contains only `id`. Reading the two physical files individually without their partition paths would omit the region field. $\blacksquare$

## Bounded scans and evidence of pruning

`dataset.to_table` materializes a complete result. For an incremental computation, construct a `scanner` and iterate through `to_batches()`. A requested batch size is a bound in rows. Bytes also depend on selected fields, variable lengths, decoding buffers, parallel reads and readahead. The last batch of any fragment can be short. Avoid accumulating batches in a list when the objective is bounded consumption.

For Parquet, a file fragment can be split by row group under a filter using `split_by_row_group`. This provides a direct view of eligible groups under the available metadata. Distinguish three observations in a performance report. Candidate group count describes what can be ruled out. Result count describes matches. Bytes fetched require a separate measurement at the I/O boundary.

For associative summaries, maintain mergeable state and combine it across batches. Retain counts with totals to distinguish no evidence from a genuine zero. Accumulating a sum into a Python integer does not undo overflow that already occurred inside a fixed-width batch reduction. Choose suitable types for both stages.

> [!example] Example: A scan smaller than a row group
> Write $12$ rows with IDs $0$ through $11$ and corresponding amounts $10$ times the ID, using four rows per group. Select amounts for IDs at least $7$. Use batches of at most two rows. Count eligible groups and calculate the sum and mean without collecting all output rows.

**Solution:** Use a row-group screen for the diagnostic and a scanner for the actual result. Avoid assuming the batch boundaries coincide with the filter boundary.

```python
import pyarrow as pa

from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow.compute as pc
import pyarrow.dataset as ds
import pyarrow.parquet as pq

with TemporaryDirectory() as root:
    table = pa.table({"id": list(range(12)), "amount": [10*i for i in range(12)]})
    pq.write_table(table, Path(root) / "a.parquet", row_group_size=4)
    dataset = ds.dataset(root, format="parquet")
    keep = ds.field("id") >= 7
    fragment = next(dataset.get_fragments())
    print(len(fragment.split_by_row_group(filter=keep)))
    scanner = dataset.scanner(columns=["amount"], filter=keep, batch_size=2)
    total = count = 0
    for batch in scanner.to_batches():
        assert batch.num_rows <= 2
        values = batch.column(0)
        total += pc.sum(values).as_py() or 0
        count += len(values) - values.null_count
    print(count, total, total / count if count else None)
```

Two groups remain eligible. Only the final row of the earlier one qualifies. The five amounts total $450$ and average $90$. The amount column is nonnullable in these data, but the count calculation also covers missing values. A zero count produces no mean. $\blacksquare$

**Further reading** · [Dataset scanning and filtering](https://arrow.apache.org/docs/python/dataset.html) · [Parquet metadata](https://arrow.apache.org/docs/python/generated/pyarrow.parquet.ParquetFile.html)

## 25.2 Exercises

### Problem 25.2.1: Disappearing partition keys

> [!abstract] Problem Statement
> Build directory partitions `city=001` and `city=010` with two rows each and no city column in the files. The city codes must retain three digits. Compare inferred and explicit partition schemas, then read only city `001` while returning both code and ID. Verify that reading a physical file directly has different semantics.

### Problem 25.2.2: An empty candidate

> [!abstract] Problem Statement
> Write one file with values $[1,10,1,10]$ in a single group and another with values $[20,21,22,23]$. Query for the value $5$. Inspect the dataset fragments, group-level candidates and output. Explain the discrepancy between the three counts and state whether an empty result proves no data bytes were read.

### Problem 25.2.3: The missing denominator

> [!abstract] Problem Statement
> A field `amount` contains $[1,\mathrm{null},3,\mathrm{null},8,0,\mathrm{null}]$ for IDs zero through six. Supply a batch computation of the available mean, complete total and number of missing amounts among IDs at least one. Verify results across batch sizes $1,2,4,9$. Define behavior when the filter selects no rows.

### Problem 25.2.4: Which work was avoided?

> [!abstract] Problem Statement
> Construct a dataset with two year partitions, three files per year, four groups per file and columns `id,day,amount,payload`. Choose deterministic day values and a large text payload. A query returns IDs for one year and a narrow day interval with positive amounts. Compare scanning with an early filter to reading all rows before filtering. Separate claims justified by metadata, output equality and direct I/O measurements. Explain how warm caches could distort a timing comparison.

---

# 25.3 Writing maintainable datasets

What happens if a successful write is retried after the producer loses its acknowledgement?

## Partition keys, row groups and file counts

A directory partition is a coarse index. Choose fields that appear in frequent selective predicates, have stable meanings and leave enough rows per directory for useful files. A date can be effective for daily retrieval. An individual request ID often creates an enormous number of near-empty directories. A high-frequency key can also concentrate most bytes in one partition even when the number of distinct keys looks reasonable.

For a partition containing $n_j$ rows, a file cap of $F$ rows implies at least $\lceil n_j/F\rceil$ nonempty files if rows do not cross partition directories. Sum over occupied partitions. This is a lower bound. Input ordering, independent writers, open-file limits and repeated appends can create extra files. Listing, opening and reading metadata can then dominate a selective scan.

`ds.write_dataset` can accept an explicit partition scheme, `max_rows_per_file`, `min_rows_per_group` and `max_rows_per_group`. Set the group maximum no higher than the file maximum. A minimum helps combine small incoming batches. Final groups can be smaller. A restrictive `max_open_files` can force writers to close files early when many partition keys are interleaved.

Estimate a starting file size from measured compressed bytes per row on representative data. Check the distribution across partitions after writing. A single average can hide unusually large strings or a dominant key. Compaction rewrites small fragments into larger ones. Verify the replacement against the original before publishing it.

> [!example] Example: Uneven partitions
> A table has twelve unique IDs from $0$ to $11$, with the first nine in zone `N` and the remainder in zone `S`. Write Hive partitions with at most four rows per file and two per row group. Report file sizes in rows, verify the group limit and check every ID and zone upon reading.

**Solution:** Declare the partition scheme so the file writer and scanner agree. Compare sorted key–zone pairs because parallel writes need not preserve order.

```python
import pyarrow as pa

from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow.dataset as ds
import pyarrow.parquet as pq

table = pa.table({"id": list(range(12)), "zone": ["N"] * 9 + ["S"] * 3})
parts = ds.partitioning(pa.schema([("zone", pa.string())]), flavor="hive")
with TemporaryDirectory() as root:
    ds.write_dataset(table, root, format="parquet", partitioning=parts,
                     max_rows_per_file=4, max_rows_per_group=2, use_threads=False)
    counts = []
    for path in Path(root).rglob("*.parquet"):
        meta = pq.ParquetFile(path).metadata
        counts.append((path.parent.name, meta.num_rows))
        assert meta.num_rows <= 4
        assert all(meta.row_group(i).num_rows <= 2 for i in range(meta.num_row_groups))
    restored = ds.dataset(root, format="parquet", partitioning=parts).to_table()
    assert restored.sort_by("id").equals(table.sort_by("id"))
    print(sorted(counts))
```

Zone `N` needs at least three files and zone `S` needs one. The resulting counts are $1,4,4$ in `N` and $3$ in `S`. The small file in the first zone follows directly from the cap. Increasing row-group size alone cannot remove it. $\blacksquare$

## Append, replacement and schema evolution

> [!abstract] Definition: Idempotent ingestion
> Repeating the same logical delivery produces the same published observations and schema as processing that delivery once.

A filename template such as `batch-17-{i}.parquet` adds batch context to a per-write sequence number. A fresh unique prefix prevents accidental collisions between distinct deliveries. A fresh prefix on every retry, however, can duplicate an entire delivery.

| `existing_data_behavior` | Effect and decision |
| --- | --- |
| `error` | Refuses an existing nonempty destination. Useful for a fresh snapshot. |
| `overwrite_or_ignore` | Replaces files whose names collide and leaves unrelated files. With new names it can append. Old unmatched files can survive a shorter retry. |
| `delete_matching` | Deletes a matching partition directory on its first encounter in that write. Use only when replacing complete partitions. |

These choices describe file operations. They do not provide a multi-file transaction. One robust publication design writes to a separate version, verifies it, then changes a single snapshot reference using the storage system's supported consistency mechanism. Readers must resolve a single version. Keep a delivery ledger keyed by source batch ID and content identity to detect a replay or a changed payload under an old ID.

Treat the schema as a versioned contract. An added nullable field can often be represented by nulls in older fragments. A renamed field requires explicit correspondence. A narrower integer type needs range checks, a unit change needs a conversion, and timezones need semantic agreement. Inspect incoming file schemas. Supplying a desired schema cannot establish that two fields with the same name mean the same thing.

Read back counts by partition, key completeness and uniqueness, types, field coverage and domain totals. Test exact key–value correspondence when possible. Counts and sums can agree even when two records have swapped values.

> [!example] Example: Adding a nullable field
> An old file has IDs $1,2$ with counts $4,8$. A new file has ID $3$, count $6$ and source `api`. The target requires $64$-bit integer IDs and counts and a nullable string source. Read both under a declared schema, inspect gaps, and verify the result against the intended records.

**Solution:** Write each delivery once into an isolated directory. Constrain the reader's projection to a known schema instead of relying on discovery order to decide whether the new field exists.

```python
import pyarrow as pa

from pathlib import Path
from tempfile import TemporaryDirectory
import pyarrow.dataset as ds
import pyarrow.parquet as pq

schema = pa.schema([("id", pa.int64()), ("count", pa.int64()), ("source", pa.string())])
old = pa.table({"id": [1, 2], "count": [4, 8]})
new = pa.table({"id": [3], "count": [6], "source": ["api"]})
with TemporaryDirectory() as root:
    for batch_id, table in [("old", old), ("new", new)]:
        path = Path(root) / f"{batch_id}.parquet"
        pq.write_table(table, path)
        incoming = pq.read_schema(path)
        assert {"id", "count"}.issubset(incoming.names)
        assert all(field.type == schema.field(field.name).type for field in incoming)
    data = ds.dataset(root, format="parquet", schema=schema).to_table().sort_by("id")
    expected = pa.table({"id": [1, 2, 3], "count": [4, 8, 6],
                         "source": [None, None, "api"]}, schema=schema)
    assert data.equals(expected) and data.schema.equals(schema)
    print(data.num_rows, data["source"].null_count, data["count"].to_pylist())
```

The read returns three rows and two missing sources. The counts remain $[4,8,6]$ in ID order. The old file made no source claim. Filling both missing entries with `api` would invent provenance. The checks establish this migration's intended result without claiming that future schema changes are automatically safe. $\blacksquare$

**Further reading** · [Dataset write policies](https://arrow.apache.org/docs/python/generated/pyarrow.dataset.write_dataset.html) · [Dataset discovery](https://arrow.apache.org/docs/python/dataset.html)

## 25.3 Exercises

### Problem 25.3.1: Too many files

> [!abstract] Problem Statement
> A daily delivery has $900{,}000$ rows for tenant A, $90{,}000$ for B and $10{,}000$ split evenly among $1000$ additional tenants. The file cap is $100{,}000$ rows. Compare lower bounds for partitioning by day alone and by day plus tenant. Most queries cover one day and all tenants. Propose a layout and a method to measure whether it remains suitable after tenant growth.

### Problem 25.3.2: The shorter retry

> [!abstract] Problem Statement
> A batch first writes three files containing key groups $[1,2]$, $[3,4]$ and $[5,6]$. A corrected delivery with the same logical batch ID contains only $[1,2]$ and $[3,4]$. Analyze the outcome of each PyArrow destination policy under identical filenames and under fresh names. Design a publication procedure that rejects accidental replays and supports authorized corrections without stale keys. Use only temporary test directories.

### Problem 25.3.3: Evolution with mixed units

> [!abstract] Problem Statement
> A version-one file records elapsed time as signed $32$-bit milliseconds. Version two uses the same field name for signed $64$-bit microseconds and introduces a nullable region. Values in the two versions are $[1,2500]$ and $[1001,8000]$ respectively. Define a common schema, implement a migration and prove that no precision was lost. Specify a policy for a file with no trustworthy version marker.

### Problem 25.3.4: Crash-safe compaction

> [!abstract] Problem Statement
> A partition contains ten files of five rows each with unique keys from $1$ to $50$ and amounts equal to the squared keys. Replace them with two files while readers continue to access the old snapshot. Specify the publication boundary and recovery action for failure before the first write, after one file, after verification and immediately after publication. Construct a corrupted replacement that passes row-count and total-amount checks and design a stronger test.

---

# Skeleton Index

## 25.1 Inside a Parquet file

### Memory formats and storage formats

- Contrast Arrow memory, IPC and Parquet. Define each level of the Parquet hierarchy.
- Derive the flat column-chunk count and explain nested columns.
- Distinguish encoding from compression and interpret metadata size measurements.

**Example: Inventory before decoding**

- Write six records with IDs $0$ through $5$ and zones `A,A,B,B,A,A` into an in-memory Parquet file. Use two rows per group and Snappy compression. Report the physical column chunk count, the ID range of each group and the compressed size attributable to the zone chunks.

### What bounds can rule out

- Derive a safe half-open interval pruning condition and explain why overlap is inconclusive.
- Explain how clustering, group size, data width and unavailable statistics influence selective reads.

**Example: An ordering experiment**

- Write IDs $0$ through $11$ in ascending order and again in order $[0,3,6,9,1,4,7,10,2,5,8,11]$. Use groups of four. Which groups survive a metadata screen for $4\leq\mathrm{id}<6$? Compare candidate rows and actual matches.

### 25.1 Exercises

**Problem 25.1.1: An inventory of a nested file**

- Write nine rows with fields `id`, `pair` containing integer fields `x,y`, and `tags` containing lists of strings, with no more than four rows per group. Define deterministic values including one empty list and one null struct. Predict and inspect the physical paths, row-group lengths and number of column chunks. Verify the original nested values after a read.

**Problem 25.1.2: Half-open boundaries**

- Four groups have reliable bounds $[0,9]$, $[10,20]$, $[20,25]$ and $[7,21]$ respectively. A fifth has no statistics. Analyze pruning for $10\leq x<20$ and for $10<x\leq20$. For each surviving group determine whether the bounds force a matching value or merely permit one. Assume both reported extrema were observed.

**Problem 25.1.3: Dictionary economics**

- Create two columns of $30{,}000$ equal-length strings, one cycling through five codes and one containing unique codes. Compare compressed chunk sizes under dictionary encoding enabled and disabled, using the same codec and group sizes. Inspect actual encoding metadata and distinguish what the experiment establishes from what would require a larger benchmark.

**Problem 25.1.4: Two competing orders**

- A complete grid contains $12$ months, $20$ regions per month and $100$ records per region-month. A file uses groups of $1000$ rows. Compare month-major and region-major order for a query selecting one month and a query selecting one region. Derive candidate row counts under min–max pruning for month $5$ and region $7$ using one-based labels. Choose a layout when month queries occur four times as often as region queries under equal per-row scan cost.

## 25.2 Reading a dataset selectively

### Discovery, projection and selection

- Define a dataset, fragment and partition expression. Describe the role of directory-derived fields.
- Trace a projection and a predicate from file discovery through decoding. Explain which columns and fragments might still be needed.

**Example: Two files, one qualifying ID**

- Create Hive partitions `region=east` and `region=west`. The east records have IDs $1,2$ and amounts $[80,90]$. The west records have IDs $3,4$ and amounts $[25,70]$. Return only IDs in the west with amount at least $50$. Identify candidate files without reading their data values.

### Bounded scans and evidence of pruning

- Compare materialization with batch scanning. Explain why a row bound cannot establish a byte bound.
- Distinguish candidate groups, matches and measured I/O. Specify state for an incremental summary.

**Example: A scan smaller than a row group**

- Write $12$ rows with IDs $0$ through $11$ and corresponding amounts $10$ times the ID, using four rows per group. Select amounts for IDs at least $7$. Use batches of at most two rows. Count eligible groups and calculate the sum and mean without collecting all output rows.

### 25.2 Exercises

**Problem 25.2.1: Disappearing partition keys**

- Build directory partitions `city=001` and `city=010` with two rows each and no city column in the files. The city codes must retain three digits. Compare inferred and explicit partition schemas, then read only city `001` while returning both code and ID. Verify that reading a physical file directly has different semantics.

**Problem 25.2.2: An empty candidate**

- Write one file with values $[1,10,1,10]$ in a single group and another with values $[20,21,22,23]$. Query for the value $5$. Inspect the dataset fragments, group-level candidates and output. Explain the discrepancy between the three counts and state whether an empty result proves no data bytes were read.

**Problem 25.2.3: The missing denominator**

- A field `amount` contains $[1,\mathrm{null},3,\mathrm{null},8,0,\mathrm{null}]$ for IDs zero through six. Supply a batch computation of the available mean, complete total and number of missing amounts among IDs at least one. Verify results across batch sizes $1,2,4,9$. Define behavior when the filter selects no rows.

**Problem 25.2.4: Which work was avoided?**

- Construct a dataset with two year partitions, three files per year, four groups per file and columns `id,day,amount,payload`. Choose deterministic day values and a large text payload. A query returns IDs for one year and a narrow day interval with positive amounts. Compare scanning with an early filter to reading all rows before filtering. Separate claims justified by metadata, output equality and direct I/O measurements. Explain how warm caches could distort a timing comparison.

## 25.3 Writing maintainable datasets

### Partition keys, row groups and file counts

- Choose partition keys from query patterns and skew. Derive a lower bound on file count.
- Explain how write limits, input ordering and repeated appends affect file and group sizes.
- Design a measurement and verification plan for compaction.

**Example: Uneven partitions**

- A table has twelve unique IDs from $0$ to $11$, with the first nine in zone `N` and the remainder in zone `S`. Write Hive partitions with at most four rows per file and two per row group. Report file sizes in rows, verify the group limit and check every ID and zone upon reading.

### Append, replacement and schema evolution

- Define idempotent ingestion and compare destination policies under retries and partial updates.
- Specify a versioned publication workflow and explain its consistency assumptions.
- Classify schema changes and design read-back checks that catch more than count discrepancies.

**Example: Adding a nullable field**

- An old file has IDs $1,2$ with counts $4,8$. A new file has ID $3$, count $6$ and source `api`. The target requires $64$-bit integer IDs and counts and a nullable string source. Read both under a declared schema, inspect gaps, and verify the result against the intended records.

### 25.3 Exercises

**Problem 25.3.1: Too many files**

- A daily delivery has $900{,}000$ rows for tenant A, $90{,}000$ for B and $10{,}000$ split evenly among $1000$ additional tenants. The file cap is $100{,}000$ rows. Compare lower bounds for partitioning by day alone and by day plus tenant. Most queries cover one day and all tenants. Propose a layout and a method to measure whether it remains suitable after tenant growth.

**Problem 25.3.2: The shorter retry**

- A batch first writes three files containing key groups $[1,2]$, $[3,4]$ and $[5,6]$. A corrected delivery with the same logical batch ID contains only $[1,2]$ and $[3,4]$. Analyze the outcome of each PyArrow destination policy under identical filenames and under fresh names. Design a publication procedure that rejects accidental replays and supports authorized corrections without stale keys. Use only temporary test directories.

**Problem 25.3.3: Evolution with mixed units**

- A version-one file records elapsed time as signed $32$-bit milliseconds. Version two uses the same field name for signed $64$-bit microseconds and introduces a nullable region. Values in the two versions are $[1,2500]$ and $[1001,8000]$ respectively. Define a common schema, implement a migration and prove that no precision was lost. Specify a policy for a file with no trustworthy version marker.

**Problem 25.3.4: Crash-safe compaction**

- A partition contains ten files of five rows each with unique keys from $1$ to $50$ and amounts equal to the squared keys. Replace them with two files while readers continue to access the old snapshot. Specify the publication boundary and recovery action for failure before the first write, after one file, after verification and immediately after publication. Construct a corrupted replacement that passes row-count and total-amount checks and design a stronger test.
