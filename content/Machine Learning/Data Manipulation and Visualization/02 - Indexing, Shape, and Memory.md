# 2.1 Basic indexing and slicing

You select a small interval, correct a bad reading, and later discover that the original record changed. Was that a bug? It depends on whether you promised to return an independent array or a window into the original.

*Code environment for this chapter — NumPy 2.4.6. Each worked example runs independently.*

## Reading an index axis by axis

Let `x` have shape $(b,t,p)$, with axes batch member, time, and feature. For a basic selection, walk through the index from left to right. An integer consumes an input axis and contributes no output axis. A slice consumes one input axis and contributes an output axis even if its length is zero or one. Omitted trailing axes are taken in full.

| Selection | Output shape | Meaning |
| --- | --- | --- |
| `x[0]` | $(t,p)$ | First member |
| `x[0:1]` | $(1,t,p)$ | Batch containing only the first member |
| `x[..., -1]` | $(b,t)$ | Last feature |
| `x[:, ::-1, :]` | $(b,t,p)$ | Reverse time within each member |
| `x[:, None, :, :]` | $(b,1,t,p)$ | Insert a length-one axis |

The table assumes positive axis lengths. Integer indices start at zero. A negative index counts from the end. An ellipsis expands to as many complete slices as needed, and `None` or `np.newaxis` introduces an axis without consuming one. Selecting all coordinates with integers on an ordinary numeric array returns a NumPy scalar.

In `start:stop:step` the stop is excluded. Python clips slice bounds to the available range. An out-of-bounds integer raises instead. With a negative step the omitted stop means “continue past index zero”. An explicit stop of `-1` refers to the last element, which explains why `x[::-1]` and `x[:-1:-1]` behave differently. A step of zero is invalid.

## Who owns a change?

> [!abstract] Definition: Alias, view, and copy
> An alias is another name for the same array object. A view is a distinct array object whose data refers to storage in the original buffer. A numeric copy stores its own element values independently.

With `b = a` the two names designate the same object. A basic slice such as `b = a[::2]` creates a view. Assigning `b[...] = 0` writes to the selected coordinates of `a`. Rebinding `b = np.zeros_like(b)` merely changes the object named by `b`. To establish independence at a boundary, use `a[::2].copy()`.

A view can be cheap to construct and expensive to keep. A small slice retained in a cache may keep its entire parent allocation alive. Check overlapping storage with `np.shares_memory(a, b)`. `np.may_share_memory` gives a conservative test, so an affirmative answer can require further examination. The `base` attribute may refer to an earlier owner in the chain. See [NumPy's discussion of views and copies](https://numpy.org/doc/stable/user/basics.copies.html).

> [!example] Example: Correcting a backwards time window
> A table stores pairs $[10,11],[20,21],[30,31],[40,41],[50,51]$ in chronological order. Select the second feature of every other row starting from the end, retaining a column axis. Replace the middle selected value by $-1$. What changes in the original, and how can the correction be isolated?

**Solution:** The row slice visits indices $4,2,0$. A one-column slice preserves the feature axis, so the middle entry has coordinates $(1,0)$ in the window.

```python
import numpy as np

x = np.array([[10, 11], [20, 21], [30, 31], [40, 41], [50, 51]])
w = x[::-2, 1:2]
isolated = w.copy()
print(w.shape, np.shares_memory(x, w))
w[1, 0] = -1
print(x[:, 1].tolist(), isolated[:, 0].tolist())
```

The window reports `(3, 1) True`. The original second column becomes `[11, 21, -1, 41, 51]` while the copy still contains `[51, 31, 11]`. Writing to `isolated` instead of `w` would confine the change to the copy. $\blacksquare$

## 2.1 Exercises

### Problem 2.1.1: Coordinate tracing

> [!abstract] Problem Statement
> For a batch of shape $(3,7,5)$ with values $x_{ijk}=100i+10j+k$, determine the shape and values of `x[-2, 5:0:-2, None, 1::2]`. Give the input coordinates of every output element and construct a selection that retains the original batch axis.

### Problem 2.1.2: Boundary behavior

> [!abstract] Problem Statement
> Let `a = np.arange(8)`. Compare `a[7::-3]`, `a[7:-1:-3]`, `a[-20:20:3]`, and `a[20]`. Specify results or exceptions and justify each. Write a slice returning exactly the elements at positive even indices in descending order for any vector length.

### Problem 2.1.3: Aliasing audit

> [!abstract] Problem Statement
> Start with `a = np.arange(10)`, `b = a[1::2]`, `c = b[::-1]`, and `d = c.copy()`. Execute `c[1:4] = -3`, then `b = d`, then `b[0] = 90`. Determine all final arrays, which names are identical, and which pairs share elements.

### Problem 2.1.4: Cache design

> [!abstract] Problem Statement
> A process receives separate `float64` arrays of shape $(4096,2048)$ and keeps the first $4$ rows of each after dropping every other reference. Under a $256$ MiB payload budget, compare how many cached entries are feasible with ordinary slices and independent copies. Ignore temporary allocations. Define an interface that also protects cached values from subsequent writes by the producer.

---

# 2.2 Advanced indexing

What changes when the desired rows have no regular spacing? NumPy can gather arbitrary coordinates into a result, but a gathered result has different mutation semantics from a basic slice.

## Gathering points and rectangles

> [!abstract] Definition: Advanced indexing
> A non-tuple sequence of indices, an integer or Boolean index array, or a tuple containing such an index triggers advanced indexing. Reading with advanced indexing produces a copy of the selected data.

For a matrix $A$, compare `A[1, 3]` and `A[[1, 3]]`. The first asks for one coordinate. The second asks for two rows. Two equal-length integer arrays in `A[rows, cols]` pair corresponding entries. For all combinations, `A[np.ix_(rows, cols)]` constructs an open grid by giving the row and column indices distinct axes.

More generally, integer index arrays are combined into a common shape. Align dimensions from the right, expanding axes of length one as necessary. Adjacent advanced indices insert that common shape where they occur. If separated by a slice, an ellipsis, or an inserted axis, the common shape moves to the front. In mixed indexing, scalar integer indices also participate in deciding whether the index group is separated. Chapter 3 develops the general expansion rule.

A Boolean mask must match the dimensions it selects. A row mask of length $n$ applied to an $(n,p)$ matrix gives $(k,p)$ for $k$ true entries. A full matrix mask produces a vector of selected values in row-major coordinate order. `np.nonzero(mask)` gives one integer vector per axis, retaining the locations. Consult [NumPy indexing](https://numpy.org/doc/stable/user/basics.indexing.html) for mixed cases.

> [!example] Example: Auditing selected scores
> Rows of $A$ are $[8,4,3]$, $[7,9,2]$, and $[5,1,6]$. Review rows $2,0$ and columns $1,2$ in that order. Return both the paired scores and the full review rectangle. Locate every score below $4$.

**Solution:** The paired request asks two questions, whereas the rectangle contains four cells. Retaining coordinates for the threshold check lets us identify the responsible rows later.

```python
import numpy as np

a = np.array([[8, 4, 3], [7, 9, 2], [5, 1, 6]])
r, c = [2, 0], [1, 2]
print(a[r, c].tolist())
print(a[np.ix_(r, c)].tolist())
rows, cols = np.nonzero(a < 4)
print(rows.tolist(), cols.tolist(), a[rows, cols].tolist())
```

The paired result is `[1, 3]`. The rectangle is `[[1, 6], [4, 3]]`. The low scores are `[3, 2, 1]` at $(0,2),(1,2),(2,1)$, in the traversal order of the original table. $\blacksquare$

## Writing back and repeated coordinates

In `a[mask] = value`, Python asks the original array to perform an indexed assignment. In `a[mask][0] = value`, the first read creates a temporary copy, and the second operation writes into that temporary. The distinction is easy to miss when the program runs without an exception.

An augmented assignment such as `a[idx] += 1` reads selected values, modifies a temporary result, and writes it back. When an index occurs several times the temporary entries start from the same old value. For independent contributions use `np.add.at(a, idx, weights)`, which performs unbuffered indexed updates. For repeated ordinary assignments with differing right-hand values, avoid depending on an iteration order.

> [!example] Example: Counting retries
> Four retries target server IDs $[2,0,2,2]$ among three servers numbered from zero. Starting from zero, compare indexed increment with independent accumulation.

**Solution:** Every occurrence of server $2$ should contribute separately. We can test the result by checking whether the counters account for four events.

```python
import numpy as np

ids = np.array([2, 0, 2, 2])
a = np.zeros(3, dtype=np.int64)
b = a.copy()
a[ids] += 1
np.add.at(b, ids, 1)
print(a.tolist(), b.tolist())
```

The buffered result `[1, 0, 1]` accounts for only two events. The unbuffered result `[1, 0, 3]` accounts for all four. $\blacksquare$

## 2.2 Exercises

### Problem 2.2.1: Review matrix

> [!abstract] Problem Statement
> For $A_{ij}=10i+j$ with shape $(5,6)$, select rows $[4,1,4]$ and columns $[2,5,0]$. Compute both the paired and Cartesian results and explain the effect of repeated rows. Construct an independent copy of the Cartesian result and demonstrate whether an extra copy operation is required.

### Problem 2.2.2: Mask provenance

> [!abstract] Problem Statement
> A matrix has rows $[2,-1,4]$, $[-3,0,5]$, and $[6,-2,-4]$. Return the negative entries and their original coordinates, the rows whose first entry is positive, and a corrected independent matrix in which only negatives in those selected rows are zeroed. Preserve the original.

### Problem 2.2.3: Mixed selectors

> [!abstract] Problem Statement
> An array has shape $(4,5,6,7)$. Let `i = np.array([1, 3])` and `j = np.array([2, 0])`. Predict the shape and give a coordinate map back to the input for `x[:, i, j, :]`, `x[:, i, :, j]`, and `x[:, i[:, None], j, :]`. Justify the position of every output axis.

### Problem 2.2.4: Event ledger

> [!abstract] Problem Statement
> Accounts start at $[12,4,7,0]$. A batch contains account indices $[1,3,1,0,3,1]$ with signed deltas $[5,2,-2,-1,9,3]$. Apply the batch without Python loops, verify conservation of the total change, and explain the failure risk in a buffered update. Specify how you would reject a batch containing a negative account ID before any balance changes.

---

# 2.3 Reshaping and layout

Can changing the shape of a million-element array be practically free? Work out whether the new coordinates can still describe the old buffer with a fixed step along each axis.

## Strides and traversal

> [!abstract] Definition: Stride
> A stride $s_j$ is the signed change in byte address when coordinate $j$ increases by one with all other coordinates fixed.

If $P$ is the address of the first logical element, the data address for a coordinate is

$$
P(i_0,\ldots,i_{k-1}) = P + \sum_{j=0}^{k-1}i_js_j.
$$

For a C-contiguous $(m,n)$ array of $w$-byte elements, moving to the next column skips $w$ bytes and the next row skips $nw$ bytes. For Fortran-contiguous storage, the corresponding strides are $mw$ for columns and $w$ for rows. Singleton and empty axes can admit multiple equivalent descriptions. Inspect `a.strides` and the `c_contiguous` and `f_contiguous` entries of `a.flags`.

Reversing an axis changes the starting address and flips the corresponding stride. A transpose permutes shape and strides together, explaining how a logical reordering can share data. `a.T` reverses all axes, `np.swapaxes` exchanges two, and `np.moveaxis` moves specified axes while preserving the order of the others. A one-dimensional transpose still has one dimension.

## Changing shape without changing meaning

`reshape` preserves element count. One dimension can be inferred using `-1` if the other lengths determine it uniquely. Think of reading values in the requested traversal order and filling the result in that same order. `order="C"` varies the last index fastest and `order="F"` the first. These specify indexing order even if the input has another physical layout.

A reshape shares the buffer when the target traversal permits suitable strides. Otherwise the default may copy. In NumPy 2.4, `np.reshape(a, shape, copy=False)` raises when copying would be required. `ravel` requests a contiguous vector and can share data. `flatten` always copies. A one-dimensional reshape can sometimes keep a non-unit stride where `ravel` needs a copy.

> [!warning] Equal element counts
> A reshape can mix observations without any numerical error. Use an axis permutation when coordinates should exchange roles. A reshape simply regroups the traversal.

> [!example] Example: Following a transpose through flattening
> Take the integers $0$ through $11$ as a C-order $3$ by $4$ matrix of `int32`. Transpose it. Predict the strides and flattened values under both C and Fortran traversal. Determine which flattened result shares data with the original.

**Solution:** The original row occupies $16$ bytes. The transpose advances by $4$ bytes down its first axis and $16$ across the second.

```python
import numpy as np

a = np.arange(12, dtype=np.int32).reshape(3, 4)
t = a.T
print(a.strides, t.strides)
for order in ("C", "F"):
    flat = t.ravel(order=order)
    print(order, flat.tolist(), np.shares_memory(a, flat))
```

The strides change from $(16,4)$ to $(4,16)$. C traversal produces `[0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7, 11]` in independent storage. Fortran traversal gives $0$ through $11$ in order and shares the buffer. The contiguous walk follows the original physical sequence. $\blacksquare$

## Combining and separating observations

`np.concatenate(parts, axis=j)` extends an existing axis. All other lengths must agree. `np.stack(parts, axis=j)` inserts a new axis indicating which identically shaped input supplied each entry. Both normally allocate a combined output. Repeatedly concatenating growing prefixes recopies early data many times, so collect parts and concatenate once when feasible.

`np.split(a, k, axis=j)` requires equal lengths when given an integer count. `np.array_split` permits uneven lengths, assigning extra entries to earlier parts. Explicit cut positions allow custom boundaries. The resulting slices can share storage, so pass copies to workers that need independent write ownership.

## 2.3 Exercises

### Problem 2.3.1: Stride detective

> [!abstract] Problem Statement
> A C-contiguous `float64` matrix has shape $(6,8)$. For `b = a[5:0:-2, 1::3].T`, derive the shape, strides, and byte offset of its first element from the original start. Give the address offset of `b[1, 2]` and identify its original coordinates.

### Problem 2.3.2: Layout conversion

> [!abstract] Problem Statement
> An image batch has shape $(2,3,4,5)$ representing image, channel, height, and width. Produce shape $(2,4,5,3)$ with correct pixel identity, then a table of pixels with channels as columns. State the coordinate mapping. Design a test that distinguishes the correct conversion from a direct reshape to the same output shape.

### Problem 2.3.3: Fragmented vectors

> [!abstract] Problem Statement
> Let `a = np.arange(48, dtype=np.int32).reshape(6, 8)`. For `a[:, ::2]` and `a[::2, :]`, determine whether a C-order one-dimensional reshape can share storage. Compare each with `ravel` and `flatten`. Justify the results from addresses before checking overlap.

### Problem 2.3.4: Distributed assembly

> [!abstract] Problem Statement
> Three workers deliver arrays of shapes $(5,4)$, $(3,4)$, and $(6,4)$ in worker order. Preserve each record and its source, form a single table, then reconstruct the original groups. Separately divide the table among four workers with sizes differing by at most one. Decide which arrays can share writable storage under a requirement that worker updates leave the combined table unchanged.

---

# Skeleton Index

## 2.1 Basic indexing and slicing

### Reading an index axis by axis

- Predict shapes under integers, slices, ellipses, omitted axes, and inserted axes.
- Explain the boundary and direction rules for slices, including negative steps and errors.

### Who owns a change?

- Distinguish aliasing, shared views, copies, in-place writes, and rebinding.
- Explain when a small selection retains a large allocation and evaluate tools for testing overlap.

**Example: Correcting a backwards time window**

- A table stores pairs $[10,11],[20,21],[30,31],[40,41],[50,51]$ in chronological order. Select the second feature of every other row starting from the end, retaining a column axis. Replace the middle selected value by $-1$. What changes in the original, and how can the correction be isolated?

### 2.1 Exercises

**Problem 2.1.1: Coordinate tracing**

- For a batch of shape $(3,7,5)$ with values $x_{ijk}=100i+10j+k$, determine the shape and values of `x[-2, 5:0:-2, None, 1::2]`. Give the input coordinates of every output element and construct a selection that retains the original batch axis.

**Problem 2.1.2: Boundary behavior**

- Let `a = np.arange(8)`. Compare `a[7::-3]`, `a[7:-1:-3]`, `a[-20:20:3]`, and `a[20]`. Specify results or exceptions and justify each. Write a slice returning exactly the elements at positive even indices in descending order for any vector length.

**Problem 2.1.3: Aliasing audit**

- Start with `a = np.arange(10)`, `b = a[1::2]`, `c = b[::-1]`, and `d = c.copy()`. Execute `c[1:4] = -3`, then `b = d`, then `b[0] = 90`. Determine all final arrays, which names are identical, and which pairs share elements.

**Problem 2.1.4: Cache design**

- A process receives separate `float64` arrays of shape $(4096,2048)$ and keeps the first $4$ rows of each after dropping every other reference. Under a $256$ MiB payload budget, compare how many cached entries are feasible with ordinary slices and independent copies. Ignore temporary allocations. Define an interface that also protects cached values from subsequent writes by the producer.

## 2.2 Advanced indexing

### Gathering points and rectangles

- Define advanced indexing and compare pairwise and Cartesian integer selections.
- Predict the position of advanced index dimensions in mixed indexing.
- Determine mask compatibility, output shape, traversal order, and recovery of coordinates.

**Example: Auditing selected scores**

- Rows of $A$ are $[8,4,3]$, $[7,9,2]$, and $[5,1,6]$. Review rows $2,0$ and columns $1,2$ in that order. Return both the paired scores and the full review rectangle. Locate every score below $4$.

### Writing back and repeated coordinates

- Contrast indexed assignment with assignment through a chained selection.
- Explain repeated-index behavior under augmented assignment and choose a mechanism for accumulating contributions.

**Example: Counting retries**

- Four retries target server IDs $[2,0,2,2]$ among three servers numbered from zero. Starting from zero, compare indexed increment with independent accumulation.

### 2.2 Exercises

**Problem 2.2.1: Review matrix**

- For $A_{ij}=10i+j$ with shape $(5,6)$, select rows $[4,1,4]$ and columns $[2,5,0]$. Compute both the paired and Cartesian results and explain the effect of repeated rows. Construct an independent copy of the Cartesian result and demonstrate whether an extra copy operation is required.

**Problem 2.2.2: Mask provenance**

- A matrix has rows $[2,-1,4]$, $[-3,0,5]$, and $[6,-2,-4]$. Return the negative entries and their original coordinates, the rows whose first entry is positive, and a corrected independent matrix in which only negatives in those selected rows are zeroed. Preserve the original.

**Problem 2.2.3: Mixed selectors**

- An array has shape $(4,5,6,7)$. Let `i = np.array([1, 3])` and `j = np.array([2, 0])`. Predict the shape and give a coordinate map back to the input for `x[:, i, j, :]`, `x[:, i, :, j]`, and `x[:, i[:, None], j, :]`. Justify the position of every output axis.

**Problem 2.2.4: Event ledger**

- Accounts start at $[12,4,7,0]$. A batch contains account indices $[1,3,1,0,3,1]$ with signed deltas $[5,2,-2,-1,9,3]$. Apply the batch without Python loops, verify conservation of the total change, and explain the failure risk in a buffered update. Specify how you would reject a batch containing a negative account ID before any balance changes.

## 2.3 Reshaping and layout

### Strides and traversal

- Derive the address formula and contiguous strides in both memory orders.
- Explain reversed axes, singleton dimensions, and the storage effects of axis permutations.

### Changing shape without changing meaning

- Explain how traversal order and inferred dimensions govern a reshape.
- Compare reshape, ravel, and flatten by contiguity, copy guarantees, and preservation of semantics.

**Example: Following a transpose through flattening**

- Take the integers $0$ through $11$ as a C-order $3$ by $4$ matrix of `int32`. Transpose it. Predict the strides and flattened values under both C and Fortran traversal. Determine which flattened result shares data with the original.

### Combining and separating observations

- Compare stacking and concatenation, their shape constraints, and the cost of repeated growth.
- Explain equal, uneven, and boundary-based splits and the ownership of their results.

### 2.3 Exercises

**Problem 2.3.1: Stride detective**

- A C-contiguous `float64` matrix has shape $(6,8)$. For `b = a[5:0:-2, 1::3].T`, derive the shape, strides, and byte offset of its first element from the original start. Give the address offset of `b[1, 2]` and identify its original coordinates.

**Problem 2.3.2: Layout conversion**

- An image batch has shape $(2,3,4,5)$ representing image, channel, height, and width. Produce shape $(2,4,5,3)$ with correct pixel identity, then a table of pixels with channels as columns. State the coordinate mapping. Design a test that distinguishes the correct conversion from a direct reshape to the same output shape.

**Problem 2.3.3: Fragmented vectors**

- Let `a = np.arange(48, dtype=np.int32).reshape(6, 8)`. For `a[:, ::2]` and `a[::2, :]`, determine whether a C-order one-dimensional reshape can share storage. Compare each with `ravel` and `flatten`. Justify the results from addresses before checking overlap.

**Problem 2.3.4: Distributed assembly**

- Three workers deliver arrays of shapes $(5,4)$, $(3,4)$, and $(6,4)$ in worker order. Preserve each record and its source, form a single table, then reconstruct the original groups. Separately divide the table among four workers with sizes differing by at most one. Decide which arrays can share writable storage under a requirement that worker updates leave the combined table unchanged.
