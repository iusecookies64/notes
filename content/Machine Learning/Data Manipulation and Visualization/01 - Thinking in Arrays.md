# 1.1 From Python collections to arrays

If an endpoint promises “a list of numbers”, can you tell whether it contains many measurements of one quantity or one measurement of many quantities? Both interpretations fit. In numerical work, we need to make that distinction before performing arithmetic.

*Code environment for this chapter — NumPy 2.4.6. Each worked example runs independently.*

## What an array promises

A Python list stores references to objects. Its elements can have unrelated types, and multiplying a list by an integer repeats its contents. When we multiply a numerical NumPy array by an integer, we ask for a product at each position. What makes this operation practical at scale?

> [!abstract] Definition: Multidimensional array
> An `ndarray` describes a rectangular collection of elements with a common data type, or `dtype`. Its shape $(d_0,\ldots,d_{k-1})$ gives the length of each of its $k$ axes. A coordinate picks one position on every axis.

Think of a numeric array as a data buffer together with instructions for interpreting the bytes. Knowing the type lets NumPy choose arithmetic for a whole collection of values at once. Knowing the shape lets us describe where that arithmetic applies. The buffer can even be shared between several arrays. Chapter 2 explores when that happens.

| Object | Shape | Meaning under our convention |
| --- | --- | --- |
| Scalar array | $()$ | A single measurement |
| Vector | $(p,)$ | An ordered collection with no row or column orientation |
| Matrix | $(n,p)$ | $n$ observations, each with $p$ features |
| Batch of sequences | $(b,t,p)$ | $b$ sequences, $t$ time points per sequence, $p$ features per time point |

A Python scalar, a NumPy scalar and a zero-dimensional array can carry the same value. Only the last is an `ndarray` of shape $()$. A vector with one entry has shape $(1,)$, while a table with one row and one column has shape $(1,1)$. The comma in `(1,)` makes a Python tuple.

NumPy knows lengths, not meanings. Write down the role and units of each axis. In particular, the shape of a square table gives no evidence about which axis denotes observations.

## The cost of a shape

Read `a.ndim` as the number of axes and `a.shape` as their lengths in order. Each coordinate on the first axis can be combined with every coordinate on the second and so on. Counting those choices gives

$$
\begin{aligned}
\text{size} &= \prod_{i=0}^{k-1} d_i, \\
\text{nbytes} &= \text{size}\cdot\text{itemsize}.
\end{aligned}
$$

The empty product is $1$, so a scalar array holds one item. A zero-length axis, on the other hand, leaves no complete coordinates. An empty table can therefore preserve its feature count. This matters when one batch contains no qualifying observations.

`itemsize` counts bytes per element. `nbytes` counts logical payload, excluding the Python object header, metadata, and any separately allocated objects referenced by entries. Two views can report the same payload while occupying one shared allocation. Divide by $2^{20}$ for mebibytes (MiB), or by $10^6$ for megabytes (MB).

> [!example] Example: Reconstructing a sensor packet
> Two devices each report temperature in °C and pressure in kPa at two successive times. Device A reports $(20,100)$ then $(21,101)$, and B reports $(19,99)$ then $(20,100)$. Store device, time, and feature in that order with `float32`. Determine the metadata and explain what it cannot verify.

**Solution:** Keep each time sequence together. Each inner pair is a single observation, so the last coordinate chooses the quantity.

```python
import numpy as np

x = np.array([[[20, 100], [21, 101]],
              [[19,  99], [20, 100]]], dtype=np.float32)
print(x.ndim, x.shape, x.size, x.itemsize, x.nbytes)
print(x[1, 0, 1])
```

The first line prints `3 (2, 2, 2) 8 4 32`. The second prints `99.0`, the first pressure from B. Swapping device and time leaves every reported dimension unchanged. Checking this known coordinate can catch a mistake that a shape assertion would miss. $\blacksquare$

## 1.1 Exercises

### Problem 1.1.1: Packet contracts

> [!abstract] Problem Statement
> A service emits a scalar confidence for one request, a vector of confidences for a batch, or a table with one confidence column. Specify distinct shapes for all three contracts. Write a metadata-only validator for each and explain what happens for a batch of size $1$ or $0$.

### Problem 1.1.2: Batch accounting

> [!abstract] Problem Statement
> An input contains $48$ sequences of $120$ observations with $17$ features stored at $4$ bytes each. Each observation has a separate validity flag stored at $1$ byte. Specify both shapes and compute the combined payload in bytes and MiB. How many complete sequences fit in a $1$ MiB payload budget?

### Problem 1.1.3: Ambiguous axes

> [!abstract] Problem Statement
> A laboratory sends data of shape $(4,4,3)$ with axes patient, visit, assay. A second system may have interchanged the first two axes. Devise a concrete dataset and a checking procedure that detects the interchange. Characterize the data for which comparison of all values would fail to detect it.

### Problem 1.1.4: Ragged histories

> [!abstract] Problem Statement
> Four clients have $0,2,5,1$ visits respectively and each visit has $3$ measurements. Design two rectangular storage schemes that preserve client identity, visit order, and empty histories. Real measurements can take any finite value. Specify metadata, auxiliary arrays, and payload in bytes under types you choose.

---

# 1.2 Constructing arrays

Should a program ask for a particular number of samples, or a fixed distance between samples? The answer determines which constructor expresses the intention reliably.

## Creating data or accepting it

Use `np.array(data, dtype=...)` when constructing an array with independent numeric storage. The default copies existing array data. Use `np.asarray(data, dtype=...)` at a function boundary when a compatible array can be reused. A list still requires conversion, and a change of dtype can force a new allocation. In NumPy 2, `np.asarray(x, copy=False)` requires a copy-free conversion and raises if one is impossible.

Rectangular nested lists give an axis for each nesting level. Ragged lists need an explicit representation decision. Padding and a validity mask preserve a rectangular numerical grid. Packing all observations together and recording boundaries can save space. An object array can hold separate lists but gives up the fixed numerical representation of each measurement. See [NumPy array creation](https://numpy.org/doc/stable/user/basics.creation.html).

| Initial state needed | Constructor | Typical use |
| --- | --- | --- |
| Additive identity | `np.zeros(shape, dtype=...)` | Counters or accumulated sums |
| Multiplicative identity | `np.ones(shape, dtype=...)` | Initial weights |
| Specific initial value | `np.full(shape, value, dtype=...)` | Explicit missing marker |
| Every entry about to be written | `np.empty(shape, dtype=...)` | Destination for a complete calculation |

The `_like` variants inherit shape and by default dtype from a prototype. For instance, `np.full_like(counts, np.nan, dtype=np.float64)` deliberately chooses a floating result even if counts are integers. Ordinary `zeros` and `ones` default to double precision, whereas `full` normally infers a type from its fill value.

> [!warning] Unwritten entries
> A numeric `empty` array may contain arbitrary existing bytes. Seeing zeros on one run proves nothing about the next allocation. If a branch can leave a coordinate unwritten, choose an initialized destination or prove that coordinate will never be read.

## Spacing and grids

For positive integer step $h$, `np.arange(a, b, h)` generates terms $a+ih$ while they stay strictly below $b$. A negative step reverses the inequality. Floating steps can interact with rounding near the boundary. For a fixed count $m>1$, `np.linspace(a, b, m)` places $m$ samples across $m-1$ intervals. Excluding the endpoint gives $m$ intervals instead.

$$
\begin{aligned}
h_{\mathrm{closed}} &= \frac{b-a}{m-1},\\
h_{\mathrm{half\ open}} &= \frac{b-a}{m}.
\end{aligned}
$$

The count is a contract even when binary arithmetic cannot represent every point exactly. A closed interval makes sense when both ends are distinct measurements. When sampling a periodic function over one cycle, including both ends repeats the same phase.

For coordinate vectors `u` and `v`, `np.meshgrid(u, v, indexing="ij")` constructs two grids. At position $(i,j)$ the first stores $u_i$ and the second $v_j$. Default `"xy"` indexing swaps the first two output dimensions to follow Cartesian plotting conventions. A non-square grid makes the distinction particularly easy to see.

> [!example] Example: Sampling one cycle at three radii
> Create a grid of radii $1,2,3$ cm and four equally spaced angles covering one revolution starting at zero without a repeated phase. Use radius first. Find the coordinates at index $(1,3)$ and the total payload of the two dense grids using double precision.

**Solution:** Use the count of distinct phases to choose the angular spacing. One complete revolution spans $2\pi$ radians, so each increment is $\pi/2$.

```python
import numpy as np

r = np.arange(1, 4, dtype=np.float64)
theta = np.linspace(0, 2*np.pi, 4, endpoint=False)
R, T = np.meshgrid(r, theta, indexing="ij")
print(R.shape, R[1, 3], T[1, 3] / np.pi)
print(R.nbytes + T.nbytes)
```

The output `(3, 4) 2.0 1.5` identifies radius $2$ cm and angle $3\pi/2$. Each grid holds $12$ doubles, so together they use $192$ bytes. The original coordinate vectors are separate allocations. $\blacksquare$

## 1.2 Exercises

### Problem 1.2.1: Sampling contracts

> [!abstract] Problem Statement
> Construct samples from $-2$ to $3$ seconds under three policies. The first requires a step of $0.4$ seconds and excludes the right endpoint. The second requires $13$ points including both endpoints. The third requires $13$ points excluding the right endpoint. State each count, spacing, and last ideal sample, and justify your choice of constructors.

### Problem 1.2.2: Initialization audit

> [!abstract] Problem Statement
> A routine receives a rectangular `int16` count array of unknown shape. It must allocate a Boolean validity array initially false, a floating score array initially missing, and a counter array initially zero with the original dtype. Scores may be written only for some rows. Implement the allocations and explain which could safely use uninitialized memory under this contract.

### Problem 1.2.3: Grid reconciliation

> [!abstract] Problem Statement
> Two teams use identical vectors of $6$ altitudes and $9$ wavelengths in that order. One generates matrix-indexed grids and the other Cartesian-indexed grids. Specify both coordinate lookup rules, calculate each team's combined grid payload for double precision, and design a test that still distinguishes the conventions when both vectors have equal length.

### Problem 1.2.4: Allocation budget

> [!abstract] Problem Statement
> A device stores $b$ independent acquisition blocks, each containing $501$ sample times including both ends of a $5$ second interval and $8$ channels. Times are shared across blocks in double precision. Measurements use `float32` and a separate Boolean flag per measurement occupies one byte. Under a total payload limit of $512$ KiB, find the largest $b$ and implement a safe initialization policy for interrupted acquisition.

---

# 1.3 Dtypes and numerical representation

Why can adding two positive measurements produce a negative answer? The operator does arithmetic within a representation, and every fixed-width representation has limits.

## Integer ranges and promotion

An unsigned $w$-bit integer has $2^w$ bit patterns representing values from $0$ to $2^w-1$. A signed two's-complement integer uses the same number of patterns over $[-2^{w-1},2^{w-1}-1]$. Inspect the limits with `np.iinfo(dtype)`. Python integers can grow as needed. A fixed-width array calculation can wrap when its result escapes the available range.

> [!abstract] Definition: Type promotion
> Promotion selects a common computation type for operands. Casting converts an existing value to a chosen representation. A later cast cannot restore information lost during the calculation.

Use `np.result_type` to inspect common types, and remember that a particular operation can impose additional rules. True division of integer inputs produces floating results. Comparisons produce Booleans. Under [NumPy 2 promotion rules](https://numpy.org/doc/stable/reference/arrays.promotion.html), a Python integer combined with a narrow integer array can leave the narrow dtype unchanged. A Python scalar that cannot itself be converted to that dtype can instead raise an error.

Mixing signed and unsigned operands can require a wider signed dtype. Even `int64` cannot hold every `uint64` value. Their common `float64` can lose integer detail. Choose a type by bounding the intermediate mathematical results, then check whether the output can be stored safely. `astype` defaults to permissive casting. Use `casting="safe"` for a dtype-level restriction and explicit value checks when safety depends on the actual data.

> [!example] Example: An impossible change in intensity
> Two frames have unsigned $8$-bit intensities $[250,10]$ and $[5,240]$ in time order. Compute the second frame minus the first and determine whether converting to signed $16$-bit after subtraction is sufficient.

**Solution:** Each difference can be as low as $-255$ or as high as $255$. We need arithmetic that represents this entire interval.

```python
import numpy as np

a = np.array([250, 10], dtype=np.uint8)
b = np.array([5, 240], dtype=np.uint8)
print((b - a).astype(np.int16).tolist())
print((b.astype(np.int16) - a.astype(np.int16)).tolist())
```

The first line prints `[11, 230]` because $-245$ wraps to $11$ modulo $256$. Widening both operands before the calculation gives `[-245, 230]`. The incorrect result even looks plausible as a small increase. $\blacksquare$

## Floating precision and nonnumeric fields

A binary floating value stores a finite number of significant binary digits and an exponent. The gap between consecutive representable values grows with magnitude. `np.finfo(dtype).eps` describes the gap just above $1$, while `np.spacing(x)` probes local spacing. Rounding occurs during input conversion as well as arithmetic. Printing fewer decimal places changes appearance without repairing precision.

A Boolean array is useful for validity information and ordinarily stores a byte per entry. Traditional fixed-width Unicode arrays such as `U4` reserve room for four code points per entry and truncate longer assignments. A mixed list of text and numbers can be inferred as text. Preserve identifiers as text when leading zeros matter and keep measured quantities in separate numeric arrays.

An `object` array holds references to Python objects. Its `nbytes` includes reference slots, excluding the objects behind them. Copying those slots can leave nested mutable objects shared. See [NumPy data types](https://numpy.org/doc/stable/user/basics.types.html) for dtype spellings and limits.

> [!example] Example: When two timestamps become one
> An instrument reports offsets $100000000$ and $100000001$ ms. A loader converts them directly to `float32`. Determine the observed difference and preserve the elapsed time in single precision using the original integers.

**Solution:** First compare the resolution of the representation with the $1$ ms difference that matters.

```python
import numpy as np

ticks = np.array([100000000, 100000001], dtype=np.int64)
f = ticks.astype(np.float32)
print(np.spacing(f[0]), f[1] - f[0])
elapsed = (ticks - ticks[0]).astype(np.float32)
print(elapsed.tolist())
```

The spacing is $8$ ms and the first difference is $0$ ms. Taking differences in integer arithmetic yields offsets `[0.0, 1.0]` after conversion. Keep the original time origin alongside the offsets if absolute time is required. $\blacksquare$

## 1.3 Exercises

### Problem 1.3.1: Safe calibration

> [!abstract] Problem Statement
> A sensor reports unsigned $12$-bit readings stored in `uint16`. Calibration subtracts a dark reading from the same range and multiplies the difference by $40$. Find the smallest standard signed NumPy integer width safe for all intermediate and final values. Demonstrate a failure of a narrower implementation.

### Problem 1.3.2: Identifier integrity

> [!abstract] Problem Statement
> A loader accepts the records `[("0007", 3.25), ("10243", 0.5)]`. Compare constructing one inferred array, using a fixed-width `U4` identifier field, and storing separate arrays. Specify tests that enforce identifier integrity and numeric arithmetic. Explain the consequences of a future six-character identifier.

### Problem 1.3.3: Precision budget

> [!abstract] Problem Statement
> A recorder writes microsecond counters near $2^{35}$ and must distinguish observations separated by $3$ microseconds. Compare `float32`, `float64`, and `int64` at that scale. Design a compact representation for a recording lasting $10$ seconds, justify its exactness, and explain the metadata required for reconstruction.

### Problem 1.3.4: Archive trade-offs

> [!abstract] Problem Statement
> An archive contains $10^6$ records, each with a five-code-point identifier, three signed integer measurements in $[-500,500]$, and one validity flag. Design a fixed-width representation and compute its payload. Compare it with a two-dimensional object array holding the same five fields per record on a system with $8$-byte references. State exactly what can and cannot be inferred about total memory from these figures.

---

# Skeleton Index

## 1.1 From Python collections to arrays

### What an array promises

- Define a multidimensional array and explain how numeric array arithmetic differs from Python list operations.
- Distinguish scalar values, scalar arrays, vectors, matrices, and batches by their indexing requirements.
- Explain what axis semantics must be supplied by the author of a dataset.

### The cost of a shape

- Derive the element count and logical payload from array metadata, including the scalar and empty cases.
- Explain how logical payload differs from actual allocated memory and compare common memory units.

**Example: Reconstructing a sensor packet**

- Two devices each report temperature in °C and pressure in kPa at two successive times. Device A reports $(20,100)$ then $(21,101)$, and B reports $(19,99)$ then $(20,100)$. Store device, time, and feature in that order with `float32`. Determine the metadata and explain what it cannot verify.

### 1.1 Exercises

**Problem 1.1.1: Packet contracts**

- A service emits a scalar confidence for one request, a vector of confidences for a batch, or a table with one confidence column. Specify distinct shapes for all three contracts. Write a metadata-only validator for each and explain what happens for a batch of size $1$ or $0$.

**Problem 1.1.2: Batch accounting**

- An input contains $48$ sequences of $120$ observations with $17$ features stored at $4$ bytes each. Each observation has a separate validity flag stored at $1$ byte. Specify both shapes and compute the combined payload in bytes and MiB. How many complete sequences fit in a $1$ MiB payload budget?

**Problem 1.1.3: Ambiguous axes**

- A laboratory sends data of shape $(4,4,3)$ with axes patient, visit, assay. A second system may have interchanged the first two axes. Devise a concrete dataset and a checking procedure that detects the interchange. Characterize the data for which comparison of all values would fail to detect it.

**Problem 1.1.4: Ragged histories**

- Four clients have $0,2,5,1$ visits respectively and each visit has $3$ measurements. Design two rectangular storage schemes that preserve client identity, visit order, and empty histories. Real measurements can take any finite value. Specify metadata, auxiliary arrays, and payload in bytes under types you choose.

## 1.2 Constructing arrays

### Creating data or accepting it

- Compare construction from existing arrays, lists, and ragged data. Explain when copying is unavoidable.
- Choose among initialized, uninitialized, and shape-preserving constructors and justify the dtype and initialization policy.

### Spacing and grids

- Derive the relationship between count, spacing, and endpoint policy. Compare integer and floating progressions.
- Explain the coordinate semantics and shape of a grid under each indexing convention.

**Example: Sampling one cycle at three radii**

- Create a grid of radii $1,2,3$ cm and four equally spaced angles covering one revolution starting at zero without a repeated phase. Use radius first. Find the coordinates at index $(1,3)$ and the total payload of the two dense grids using double precision.

### 1.2 Exercises

**Problem 1.2.1: Sampling contracts**

- Construct samples from $-2$ to $3$ seconds under three policies. The first requires a step of $0.4$ seconds and excludes the right endpoint. The second requires $13$ points including both endpoints. The third requires $13$ points excluding the right endpoint. State each count, spacing, and last ideal sample, and justify your choice of constructors.

**Problem 1.2.2: Initialization audit**

- A routine receives a rectangular `int16` count array of unknown shape. It must allocate a Boolean validity array initially false, a floating score array initially missing, and a counter array initially zero with the original dtype. Scores may be written only for some rows. Implement the allocations and explain which could safely use uninitialized memory under this contract.

**Problem 1.2.3: Grid reconciliation**

- Two teams use identical vectors of $6$ altitudes and $9$ wavelengths in that order. One generates matrix-indexed grids and the other Cartesian-indexed grids. Specify both coordinate lookup rules, calculate each team's combined grid payload for double precision, and design a test that still distinguishes the conventions when both vectors have equal length.

**Problem 1.2.4: Allocation budget**

- A device stores $b$ independent acquisition blocks, each containing $501$ sample times including both ends of a $5$ second interval and $8$ channels. Times are shared across blocks in double precision. Measurements use `float32` and a separate Boolean flag per measurement occupies one byte. Under a total payload limit of $512$ KiB, find the largest $b$ and implement a safe initialization policy for interrupted acquisition.

## 1.3 Dtypes and numerical representation

### Integer ranges and promotion

- Derive the ranges of signed and unsigned fixed-width integers and explain overflow.
- Distinguish promotion, operation-specific output types, and casting. Explain how Python scalars and mixed integer types affect precision.

**Example: An impossible change in intensity**

- Two frames have unsigned $8$-bit intensities $[250,10]$ and $[5,240]$ in time order. Compute the second frame minus the first and determine whether converting to signed $16$-bit after subtraction is sufficient.

### Floating precision and nonnumeric fields

- Explain local floating-point spacing, rounding at ingestion, and the limits of formatting.
- Compare Boolean, fixed-width text, and object storage. Explain truncation, inference, and shallow copying.

**Example: When two timestamps become one**

- An instrument reports offsets $100000000$ and $100000001$ ms. A loader converts them directly to `float32`. Determine the observed difference and preserve the elapsed time in single precision using the original integers.

### 1.3 Exercises

**Problem 1.3.1: Safe calibration**

- A sensor reports unsigned $12$-bit readings stored in `uint16`. Calibration subtracts a dark reading from the same range and multiplies the difference by $40$. Find the smallest standard signed NumPy integer width safe for all intermediate and final values. Demonstrate a failure of a narrower implementation.

**Problem 1.3.2: Identifier integrity**

- A loader accepts the records `[("0007", 3.25), ("10243", 0.5)]`. Compare constructing one inferred array, using a fixed-width `U4` identifier field, and storing separate arrays. Specify tests that enforce identifier integrity and numeric arithmetic. Explain the consequences of a future six-character identifier.

**Problem 1.3.3: Precision budget**

- A recorder writes microsecond counters near $2^{35}$ and must distinguish observations separated by $3$ microseconds. Compare `float32`, `float64`, and `int64` at that scale. Design a compact representation for a recording lasting $10$ seconds, justify its exactness, and explain the metadata required for reconstruction.

**Problem 1.3.4: Archive trade-offs**

- An archive contains $10^6$ records, each with a five-code-point identifier, three signed integer measurements in $[-500,500]$, and one validity flag. Design a fixed-width representation and compute its payload. Compare it with a two-dimensional object array holding the same five fields per record on a system with $8$-byte references. State exactly what can and cannot be inferred about total memory from these figures.
