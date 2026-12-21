# 3.1 Universal functions

A scalar function often says exactly what should happen to one measurement. How do you apply it to a table while keeping control over exceptional cases, intermediate arrays, and the dtype of the result?

*Code environment for this chapter — NumPy 2.4.6. Each worked example runs independently.*

## What runs inside the loop

> [!abstract] Definition: Universal function
> A NumPy universal function, or ufunc, applies an operation to compatible arrays using type-specific loops. An ordinary elementwise ufunc computes each output position from the corresponding input values.

For equal-shaped numeric arrays $x$ and $y$, `x * y` calls elementwise multiplication. Thus $(x*y)_{ij}=x_{ij}y_{ij}$. No axis disappears. Functions such as `np.sqrt`, `np.exp`, and `np.abs` act on one operand. `np.add`, `np.maximum`, and `np.divide` act on two.

For built-in numerical dtypes, the loop usually runs in compiled code. A series of operations can still involve several passes through memory. For instance, `(x - center) / scale` may create a temporary difference before allocating the quotient. `np.vectorize` provides convenient array calling conventions around a Python function but ordinarily still invokes Python per element. Object arrays can likewise incur Python object operations.

Take care with in-place arithmetic. Writing `x /= 2` into an integer array asks NumPy to store a floating result back into integer storage under the ufunc's casting policy. Choose a suitable destination before performing the operation. See [NumPy's ufunc reference](https://numpy.org/doc/stable/reference/ufuncs.html).

## Conditions and destination buffers

Comparisons return Boolean arrays. To test whether entries lie in a half-open interval, use `(x >= low) & (x < high)`. Parentheses matter because bitwise operators bind more tightly than comparisons. On Boolean arrays, `&`, `|`, and `~` perform elementwise conjunction, disjunction, and negation. Python's `and` and `or` instead request a single truth value. For a whole-array decision use `np.any` or `np.all`.

Choose the operation that matches the policy. `np.clip(x, lo, hi)` replaces out-of-range entries by the closer boundary when `lo <= hi`. `np.where(condition, a, b)` selects between already evaluated inputs. This makes it useful for assembling values, but both arguments are evaluated before the call.

> [!warning] Conditional evaluation
> In `np.where(d != 0, n / d, 0)` the division runs even at zero denominators. A ufunc's `where=` argument controls which locations it computes. False locations retain the previous contents of `out=`. Without an initialized output, skipped entries can hold arbitrary values.

A destination must have a suitable shape and dtype. Reusing storage is particularly useful inside a repeated calculation. Consider which inputs must remain available later before allowing an output to overwrite one of them.

> [!example] Example: Rates with an undefined denominator
> A service records successes $[8,0,12,3]$ and attempts $[10,0,10,4]$. Compute rates only for positive attempts and success counts in the closed interval from zero to attempts. Mark all other rates missing and identify inconsistent counts separately.

**Solution:** An idle interval and a corrupt record both lack a usable rate, but they require different action. Retain a separate indicator for count errors.

```python
import numpy as np

success = np.array([8, 0, 12, 3])
attempt = np.array([10, 0, 10, 4])
bad = (success < 0) | (attempt < 0) | (success > attempt)
rate = np.full(attempt.shape, np.nan)
np.divide(success, attempt, out=rate, where=(attempt > 0) & ~bad)
print(rate.tolist(), bad.tolist())
```

The rates are `[0.8, nan, nan, 0.75]`. Only the third record has inconsistent counts, as shown by `[False, False, True, False]`. Clipping the third quotient to $1$ would silently turn a data error into a perfect success rate. $\blacksquare$

## 3.1 Exercises

### Problem 3.1.1: Conditional scoring

> [!abstract] Problem Statement
> For readings $[-4,0,1,9,16,25]$, a score is defined as the square root of the reading divided by $4$ for readings in $[0,16]$. Values above $16$ receive score $1$ and negative inputs remain missing. Implement the policy without loops or invalid square roots. Return a separate flag for readings above the allowed range.

### Problem 3.1.2: Truth-value failure

> [!abstract] Problem Statement
> A developer writes `x > 0 & x < 10 or x == 99` for a numeric array. Diagnose the expression's interpretation by Python and specify three corrected computations. Return the elementwise acceptance mask, whether any value qualifies, and whether all values qualify. Explain the last two outputs for an empty array.

### Problem 3.1.3: Reused output

> [!abstract] Problem Statement
> A floating output buffer initially contains $[8,8,8,8]$. Two successive batches have numerators $[6,8,10,12]$ and $[1,2,3,4]$, and denominators $[2,0,5,3]$ and $[0,2,0,4]$. Trace two masked divisions into the same buffer with nonzero denominators selected. Design an allocation-conscious implementation in which undefined ratios are always missing and previous results cannot leak into later batches.

### Problem 3.1.4: Calibration memory

> [!abstract] Problem Statement
> A read-only `float64` vector of length $10^7$ must be transformed by subtracting $3$, multiplying by $1.25$, taking the absolute value, and restricting the result to $[0,20]$. Allocate at most one additional vector of that length. Give an implementation, justify dtype safety and liveness of the buffers, and explain why replacing the computation by a scalar Python callback can change throughput.

---

# 3.2 Broadcasting

Suppose each feature has its own offset. How can one vector supply the correction for every observation without first constructing a full table of offsets?

## Compatibility from coordinates

> [!abstract] Definition: Broadcasting
> Broadcasting gives operands a common logical shape by aligning trailing dimensions and allowing lengths of one to supply values along a larger or empty dimension.

Write the shapes right-aligned. Missing leading axes behave like axes of length one. Along one axis, equal lengths allow the same coordinate in both operands. If an input length is one, its only available coordinate is zero, which can serve every output coordinate. Two distinct lengths both different from one have no such rule.

> [!theorem] Broadcasting criterion
> A collection of shapes is broadcast-compatible exactly when, in every aligned column, all lengths other than one agree. The output takes that common length, or one if no such length occurs.

**Proof:** Pick one aligned column. Every operand with a nonsingleton axis needs the result to follow its own coordinates along that axis. Distinct nonsingleton lengths therefore conflict. Conversely, when the lengths agree, assign each nonsingleton operand the output coordinate and each singleton operand coordinate zero. The choices are independent across axes, so this defines every required input coordinate. An output axis of length zero requires no lookups. $\blacksquare$

This last case explains why “take the maximum length” fails for lengths $0$ and $1$. `np.broadcast_shapes` checks metadata without allocating the arithmetic result. See [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).

## Choosing the axis deliberately

For $X$ of shape $(n,p)$, a vector of shape $(p,)$ aligns with features. To supply one correction per observation use a vector of length $n$ with shape $(n,1)$. The extra dimension is a statement about which coordinate the correction ignores.

For a batch $(b,t,p)$, corrections indexed by batch and feature should have shape $(b,1,p)$. Equal axis lengths can hide an error. Test with distinct lengths, then test an equal-length case with deliberately distinct values along each axis.

> [!example] Example: A successful subtraction on the wrong axis
> Two devices each record two channels, giving rows $[12,14]$ and $[40,44]$. Device offsets are $2$ and $10$ respectively. Compare direct subtraction of the offset vector with the intended correction.

**Solution:** The two possible meanings happen to fit the same matrix. Write out which quantity should depend on the row index before trusting either output.

```python
import numpy as np

x = np.array([[12, 14], [40, 44]])
offset = np.array([2, 10])
print((x - offset).tolist())
print((x - offset[:, None]).tolist())
```

The direct result `[[10, 4], [38, 34]]` subtracts the offsets by channel. The corrected result `[[10, 12], [30, 34]]` subtracts the same value across each device. Differences between channels now agree with the original within-device differences. $\blacksquare$

## Logical expansion and physical cost

`np.broadcast_to` returns a read-only view. A repeated axis can use stride zero so that many logical positions refer to the same address. `np.tile` and `np.repeat` generally allocate repeated data. Even if both inputs are views, a standard elementwise result typically needs separate storage.

For two matrices of shapes $(n,p)$ and $(m,p)$, `x[:, None, :] - y[None, :, :]` represents every cross-pair difference. The result has shape $(n,m,p)$ and each entry is $x_{ik}-y_{jk}$. With $n=m=10000$, $p=64$ and $8$ bytes per element, the difference alone requires $51.2$ GB. Squaring it into another array can double that payload. Process blocks when a downstream calculation needs only a small summary of each pair.

## 3.2 Exercises

### Problem 3.2.1: Compatibility audit

> [!abstract] Problem Statement
> For each pair $(0,3)$ and $(1,3)$, $(8,1,6,1)$ and $(7,1,5)$, $(3,4,5)$ and $(3,5)$, determine compatibility, output shape if any, and the exact axis responsible for any failure. For each compatible nonempty case give a coordinate map from output to both inputs.

### Problem 3.2.2: Three-way calibration

> [!abstract] Problem Statement
> Data have shape $(4,7,3)$ for device, time, and feature. A baseline has one value per device and feature, a gain has one value per feature, and a drift has one value per time. Subtract the baseline, multiply by the gain, then add the drift. Specify the shapes of all operands and design a numerical test that detects misalignment even if every axis later has length $4$.

### Problem 3.2.3: Read-only expansion

> [!abstract] Problem Statement
> A vector of $32$ double-precision weights must be exposed logically as a table of shape $(50000,32)$. Compare the storage, strides, and write semantics of a broadcast view and a physically repeated table. Specify how your choice changes if only one row must later receive independent edits and the consumer requires an ordinary writable dense matrix.

### Problem 3.2.4: Pairwise budget

> [!abstract] Problem Statement
> There are $12000$ query vectors and $3000$ reference vectors, each of length $48$ in `float32`. A block computation holds both the raw cross-pair differences and their squares as distinct arrays. Ignoring inputs and any further outputs, find the largest number of query vectors per block that keeps these two temporaries together within $192$ MiB. Specify the shapes and handling of the final block.

---

# 3.3 Reducing and accumulating

If a table has one row per observation, does a sum over rows return one value per row? Read “over” as the index that varies inside the sum. The coordinates outside the sum identify the result.

## What survives a reduction

> [!abstract] Definition: Reduction
> A reduction combines entries along specified axes into a summary for each combination of the remaining coordinates.

For $X$ with shape $(n,p)$, feature totals and observation totals have distinct free indices.

$$
\begin{aligned}
s_j &= \sum_{i=0}^{n-1}X_{ij},\\
r_i &= \sum_{j=0}^{p-1}X_{ij}.
\end{aligned}
$$

Write `x.sum(axis=0)` for the first and `x.sum(axis=1)` for the second. With `axis=None` the entire array contributes one total. Negative axes count from the right. A tuple such as `axis=(0, 2)` reduces several axes at once. `keepdims=True` leaves each reduced axis at length one in its original position, so the summary can be combined with the input using broadcasting.

The same reasoning applies to `min`, `max`, `mean`, `any`, `all` and `count_nonzero`. The mathematical operation determines which values contribute and what an empty selection means.

> [!example] Example: Shares within each observation
> Rows $[2,3,5]$, $[0,0,0]$, and $[1,1,2]$ contain nonnegative counts across three activities. Compute each activity's share of its row total. Leave shares undefined for an empty row and check the valid row totals.

**Solution:** A row total must retain its row and apply to all three activities. Keeping the feature axis at length one gives the required shape automatically.

```python
import numpy as np

x = np.array([[2, 3, 5], [0, 0, 0], [1, 1, 2]])
total = x.sum(axis=1, keepdims=True, dtype=np.float64)
share = np.full_like(x, np.nan, dtype=np.float64)
np.divide(x, total, out=share, where=total > 0)
print(total.shape, share.tolist())
print(share[total[:, 0] > 0].sum(axis=1).tolist())
```

The totals have shape $(3,1)$. The shares are `[[0.2, 0.3, 0.5], [nan, nan, nan], [0.25, 0.25, 0.5]]`. The valid rows sum to `[1.0, 1.0]`. A flat total vector would also fit this square table, making that check essential. $\blacksquare$

## Empty inputs and numerical precision

An empty sum is $0$ and an empty product is $1$. These identities let us combine partial results without special cases. Likewise `any` over an empty selection is false and `all` is true. A maximum over no observations has no natural finite answer. With `initial=` the initial value participates even when observations are present. Choosing zero for the maximum of negative temperatures can therefore change the answer.

Use `where=` to restrict contributions and report counts when a numeric identity could be mistaken for an observation. For a masked mean, a useful design computes the masked sum and count separately and defines a policy for zero count.

The accumulator dtype determines intermediate precision. NumPy widens many narrow integer sums to platform-sized integers, which can still overflow. A floating sum can lose small contributions to rounding. `dtype=np.float64` often helps with single-precision inputs. Different addition orders can give different rounded totals. See the [NumPy sum documentation](https://numpy.org/doc/stable/reference/generated/numpy.sum.html).

## Keeping order in the result

A cumulative sum retains a running history. A first difference answers how much changed between adjacent entries. For a vector of length $n$,

$$
\begin{aligned}
c_i &= \sum_{j=0}^{i}x_j,\\
d_i &= x_{i+1}-x_i \quad (0\le i<n-1).
\end{aligned}
$$

`np.cumsum(x, axis=j)` keeps the selected axis length. `np.diff(x, axis=j)` shortens a nonempty axis by one, and `prepend=` can supply an earlier observation. Widen unsigned inputs before differences if decreases are possible. `np.maximum.accumulate` keeps running maxima and `np.add.reduce` gives an addition reduction. Specify axes explicitly because defaults differ between these interfaces.

A useful identity follows by writing adjacent differences of cumulative sums. Every prior term cancels, leaving the current contribution. Prepending the additive identity before differencing recovers the first contribution too. In floating-point arithmetic, a contribution lost to rounding may be unrecoverable.

## 3.3 Exercises

### Problem 3.3.1: Grouped measurements

> [!abstract] Problem Statement
> An array of shape $(12,24,5)$ holds nonnegative measurements by station, hour, and pollutant. Compute totals per pollutant, maxima per station and pollutant, and each hour's fraction of the station's daily amount for each pollutant. Give all intermediate shapes and define the treatment of a zero daily amount.

### Problem 3.3.2: No observations

> [!abstract] Problem Statement
> A table contains rows $[-4,-2,-9]$, $[-3,-6,-1]$, and $[-2,-8,-5]$. The validity mask has rows $[1,0,1]$, $[0,0,0]$, and $[1,1,0]$, with $1$ meaning valid. Return valid counts, sums, means, and maxima by row without loops. Represent absent means and maxima as missing. Justify every identity and initialization choice.

### Problem 3.3.3: Counter recovery

> [!abstract] Problem Statement
> Cumulative unsigned $8$-bit counters sampled over time read $[250,254,3,3,12]$. Assume a counter wraps after $255$, never resets, and each interval contains fewer than $256$ events. Recover interval counts and the unwrapped cumulative sequence in a safe dtype. Explain which answers become ambiguous if the event bound is removed.

### Problem 3.3.4: Precision experiment

> [!abstract] Problem Statement
> A vector contains $10^6$ copies of $0.1$ in `float32`. Compare its mathematical decimal total with a single-precision sum, a double-precision sum of the stored values, and the last single-precision cumulative sum. Explain the sources of disagreement, distinguish representation from accumulation error, and design a second input that exposes a dependence on addition order.

---

# Skeleton Index

## 3.1 Universal functions

### What runs inside the loop

- Define a universal function and distinguish elementwise computation from operations that combine coordinates.
- Compare compiled loops, Python callbacks, temporaries, and the casting constraints of in-place arithmetic.

### Conditions and destination buffers

- Compose Boolean masks with the correct precedence and distinguish elementwise from whole-array logic.
- Compare clipping, conditional selection, and masked execution. Explain initialization and destination requirements.

**Example: Rates with an undefined denominator**

- A service records successes $[8,0,12,3]$ and attempts $[10,0,10,4]$. Compute rates only for positive attempts and success counts in the closed interval from zero to attempts. Mark all other rates missing and identify inconsistent counts separately.

### 3.1 Exercises

**Problem 3.1.1: Conditional scoring**

- For readings $[-4,0,1,9,16,25]$, a score is defined as the square root of the reading divided by $4$ for readings in $[0,16]$. Values above $16$ receive score $1$ and negative inputs remain missing. Implement the policy without loops or invalid square roots. Return a separate flag for readings above the allowed range.

**Problem 3.1.2: Truth-value failure**

- A developer writes `x > 0 & x < 10 or x == 99` for a numeric array. Diagnose the expression's interpretation by Python and specify three corrected computations. Return the elementwise acceptance mask, whether any value qualifies, and whether all values qualify. Explain the last two outputs for an empty array.

**Problem 3.1.3: Reused output**

- A floating output buffer initially contains $[8,8,8,8]$. Two successive batches have numerators $[6,8,10,12]$ and $[1,2,3,4]$, and denominators $[2,0,5,3]$ and $[0,2,0,4]$. Trace two masked divisions into the same buffer with nonzero denominators selected. Design an allocation-conscious implementation in which undefined ratios are always missing and previous results cannot leak into later batches.

**Problem 3.1.4: Calibration memory**

- A read-only `float64` vector of length $10^7$ must be transformed by subtracting $3$, multiplying by $1.25$, taking the absolute value, and restricting the result to $[0,20]$. Allocate at most one additional vector of that length. Give an implementation, justify dtype safety and liveness of the buffers, and explain why replacing the computation by a scalar Python callback can change throughput.

## 3.2 Broadcasting

### Compatibility from coordinates

- Define broadcasting and state and prove its compatibility criterion, including empty dimensions.
- Determine the input coordinate corresponding to a chosen output coordinate and explain how to validate shapes without allocating the result.

### Choosing the axis deliberately

- Specify axis placement for per-observation, per-feature, and per-batch adjustments and explain how equal lengths can hide mistakes.

**Example: A successful subtraction on the wrong axis**

- Two devices each record two channels, giving rows $[12,14]$ and $[40,44]$. Device offsets are $2$ and $10$ respectively. Compare direct subtraction of the offset vector with the intended correction.

### Logical expansion and physical cost

- Explain stride-zero views, physical repetition, and why an inexpensive view can lead to an expensive operation.
- Derive the shape and temporary memory requirements of pairwise differences.

### 3.2 Exercises

**Problem 3.2.1: Compatibility audit**

- For each pair $(0,3)$ and $(1,3)$, $(8,1,6,1)$ and $(7,1,5)$, $(3,4,5)$ and $(3,5)$, determine compatibility, output shape if any, and the exact axis responsible for any failure. For each compatible nonempty case give a coordinate map from output to both inputs.

**Problem 3.2.2: Three-way calibration**

- Data have shape $(4,7,3)$ for device, time, and feature. A baseline has one value per device and feature, a gain has one value per feature, and a drift has one value per time. Subtract the baseline, multiply by the gain, then add the drift. Specify the shapes of all operands and design a numerical test that detects misalignment even if every axis later has length $4$.

**Problem 3.2.3: Read-only expansion**

- A vector of $32$ double-precision weights must be exposed logically as a table of shape $(50000,32)$. Compare the storage, strides, and write semantics of a broadcast view and a physically repeated table. Specify how your choice changes if only one row must later receive independent edits and the consumer requires an ordinary writable dense matrix.

**Problem 3.2.4: Pairwise budget**

- There are $12000$ query vectors and $3000$ reference vectors, each of length $48$ in `float32`. A block computation holds both the raw cross-pair differences and their squares as distinct arrays. Ignoring inputs and any further outputs, find the largest number of query vectors per block that keeps these two temporaries together within $192$ MiB. Specify the shapes and handling of the final block.

## 3.3 Reducing and accumulating

### What survives a reduction

- Define a reduction and derive the output shape for individual, multiple, negative, and unspecified axes.
- Explain how preserved dimensions affect later arithmetic and compare common reduction operations.

**Example: Shares within each observation**

- Rows $[2,3,5]$, $[0,0,0]$, and $[1,1,2]$ contain nonnegative counts across three activities. Compute each activity's share of its row total. Leave shares undefined for an empty row and check the valid row totals.

### Empty inputs and numerical precision

- Explain empty reductions, the role of initial values, and how to distinguish absent data from numeric summaries.
- Analyze accumulator dtype, overflow, and sensitivity to addition order.

### Keeping order in the result

- Derive cumulative sums, adjacent differences, and their relationship. Discuss length, boundary conditions, ordering, and finite precision.
- Compare running maxima, additive reductions, and cumulative totals.

### 3.3 Exercises

**Problem 3.3.1: Grouped measurements**

- An array of shape $(12,24,5)$ holds nonnegative measurements by station, hour, and pollutant. Compute totals per pollutant, maxima per station and pollutant, and each hour's fraction of the station's daily amount for each pollutant. Give all intermediate shapes and define the treatment of a zero daily amount.

**Problem 3.3.2: No observations**

- A table contains rows $[-4,-2,-9]$, $[-3,-6,-1]$, and $[-2,-8,-5]$. The validity mask has rows $[1,0,1]$, $[0,0,0]$, and $[1,1,0]$, with $1$ meaning valid. Return valid counts, sums, means, and maxima by row without loops. Represent absent means and maxima as missing. Justify every identity and initialization choice.

**Problem 3.3.3: Counter recovery**

- Cumulative unsigned $8$-bit counters sampled over time read $[250,254,3,3,12]$. Assume a counter wraps after $255$, never resets, and each interval contains fewer than $256$ events. Recover interval counts and the unwrapped cumulative sequence in a safe dtype. Explain which answers become ambiguous if the event bound is removed.

**Problem 3.3.4: Precision experiment**

- A vector contains $10^6$ copies of $0.1$ in `float32`. Compare its mathematical decimal total with a single-precision sum, a double-precision sum of the stored values, and the last single-precision cumulative sum. Explain the sources of disagreement, distinguish representation from accumulation error, and design a second input that exposes a dependence on addition order.
