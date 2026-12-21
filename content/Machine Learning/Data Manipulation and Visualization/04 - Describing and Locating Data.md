# 4.1 Descriptive statistics

A dashboard reports the average of a set of averages. Before recomputing anything, ask what was counted once. Did each observation, each day, or each site get one vote?

*Code environment for this chapter — NumPy 2.4.6. Each worked example runs independently.*

## Center and weighting

> [!abstract] Definition: Arithmetic and weighted means
> For $n>0$ values $x_i$ and nonnegative weights $w_i$ with positive total, the means are
> $$
> \begin{aligned}
> \bar x &= \frac1n\sum_{i=1}^n x_i,\\
> \bar x_w &= \frac{\sum_{i=1}^n w_i x_i}{\sum_{i=1}^n w_i}.
> \end{aligned}
> $$

A frequency weight of $w_i$ says the value represents $w_i$ observations. A duration weight instead describes exposure time. Both calculations use `np.average(x, weights=w)`, yet their units of observation differ. `np.mean(x)` gives each entry equal weight. Multiplying all weights by any positive constant leaves the weighted mean unchanged because the factor cancels. A zero total weight makes the weighted mean undefined.

> [!theorem] Pooling group means
> If disjoint nonempty groups partition a collection, weighting each group's arithmetic mean by its size recovers the arithmetic mean of the collection.

**Proof:** Let $G_j$ be group $j$ of size $n_j$ and mean $m_j$. The product $n_jm_j$ recovers that group's total, so

$$
\begin{aligned}
\frac{\sum_j n_jm_j}{\sum_j n_j}
&=\frac{\sum_j\sum_{i\in G_j}x_i}{\sum_j n_j}\\
&=\frac{\sum_i x_i}{n}.
\end{aligned}
$$

Each observation contributes exactly once because the groups partition the data. $\blacksquare$

> [!example] Example: Latency across regions
> Three regions handled $90,9,1$ requests with respective mean latencies $10,30,100$ ms. Compute the mean for a uniformly selected region and for a uniformly selected request.

**Solution:** Select a region uniformly and all three means matter equally. A uniformly selected request comes from the first region with probability $0.9$, so the second calculation should be closer to its mean.

```python
import numpy as np

means = np.array([10., 30., 100.])
counts = np.array([90, 9, 1])
print(means.mean(), np.average(means, weights=counts))
```

The results are approximately $46.67$ ms per uniformly selected region and $12.7$ ms per uniformly selected request. The gap is information about where the traffic is concentrated. $\blacksquare$

## Quantiles and robust spread

Sort $n$ values into zero-based order $x_{(0)},\ldots,x_{(n-1)}$. A quantile describes a position in that ordering. Different finite-sample conventions give different cutoffs. For the [NumPy linear method](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html), choose $q\in[0,1]$ and compute

$$
\begin{aligned}
h &= (n-1)q,\qquad j=\lfloor h\rfloor,\qquad f=h-j,\\
Q(q) &= (1-f)x_{(j)} + f x_{(\min(j+1,n-1))}.
\end{aligned}
$$

`np.quantile(x, q)` defaults to this interpolation. `method="lower"` and `method="higher"` choose observed values at the lower or upper position. `np.percentile` uses a scale from $0$ to $100$. The usual median is the central value for odd counts and the average of the two central values for even counts.

> [!abstract] Definition: Robust measures of spread
> The interquartile range is $Q(0.75)-Q(0.25)$. The unscaled median absolute deviation is $\operatorname{median}_i |x_i-\operatorname{median}(x)|$.

Both emphasize the center of the ordered observations. Changing one already extreme maximum can leave them unchanged while driving the mean arbitrarily high. A zero median absolute deviation can occur even with some genuine variation when repeated values dominate.

## Variance and degrees of freedom

The variance describes squared distance from the mean. The standard deviation restores the original units by taking a square root. NumPy's `var` and `std` accept a denominator adjustment `ddof`, here denoted $d$.

$$
v_d=\frac{\sum_i(x_i-\bar x)^2}{n-d},\qquad n>d.
$$

Use $d=0$ for the empirical variance of the values at hand. For independent, identically distributed observations with finite variance $\sigma^2$ and mean $\mu$, estimating the center from the same sample changes the expected squared residual total. Expanding around $\mu$ gives

$$
\begin{aligned}
\sum_i(X_i-\bar X)^2 &= \sum_i(X_i-\mu)^2 - n(\bar X-\mu)^2,\\
\mathbb E\!\left[\sum_i(X_i-\bar X)^2\right]
&=n\sigma^2-n\operatorname{Var}(\bar X)\\
&=n\sigma^2-\sigma^2=(n-1)\sigma^2.
\end{aligned}
$$

The cross term simplifies because $\sum_i(X_i-\mu)=n(\bar X-\mu)$, and independence gives $\operatorname{Var}(\bar X)=\sigma^2/n$. This motivates $d=1$ for an unbiased variance estimate under those assumptions. Taking the square root does not preserve unbiasedness in general.

> [!example] Example: A tail that changes the story
> For waiting times $[1,2,2,3,42]$ minutes, compute the mean, quartiles, interquartile range, unscaled median absolute deviation, empirical variance, and sample variance. Explain their differing messages.

**Solution:** The center of the ordered sample is $2$. Its absolute deviations are $[1,0,0,1,40]$, so the middle deviation is $1$.

```python
import numpy as np

x = np.array([1., 2., 2., 3., 42.])
lo, mid, hi = np.quantile(x, [0.25, 0.5, 0.75])
print(x.mean(), lo, mid, hi, hi - lo, np.median(np.abs(x - mid)))
print(x.var(), x.var(ddof=1))
```

The mean is $10$ minutes, the quartiles are $2,2,3$ minutes, and both robust spreads are $1$ minute. The squared deviations about $10$ total $1282$, giving $256.4$ and $320.5$ square minutes respectively. Most waits are short, yet a capacity decision based only on the median could overlook a costly delay. $\blacksquare$

## 4.1 Exercises

### Problem 4.1.1: Pooled rates

> [!abstract] Problem Statement
> Departments A, B and C handle $12,48,240$ tasks. Their mean durations are $9,6,3$ minutes. Compute two defensible overall means and describe the population each represents. Characterize algebraically when an unweighted average of group means equals the pooled mean despite unequal sizes.

### Problem 4.1.2: Contractual percentile

> [!abstract] Problem Statement
> For latencies $[2,4,4,8,12,50]$ ms, compute the $90$th percentile under the linear, lower, and higher methods. A service passes when the reported percentile is at most $35$ ms. Evaluate the decision under each policy and explain how to write a reproducible specification.

### Problem 4.1.3: Stability under contamination

> [!abstract] Problem Statement
> Consider $[0,1,1,1,2,3,M]$ for $M\geq3$. Derive the mean, median, interquartile range under linear interpolation, unscaled median absolute deviation, and empirical variance as functions of $M$. Which summaries can distinguish this dataset from a constant one?

### Problem 4.1.4: Combining archives

> [!abstract] Problem Statement
> Two disjoint samples provide only sizes $n_1,n_2>1$, means $m_1,m_2$, and variances $s_1^2,s_2^2$ computed with `ddof=1`. Derive the exact pooled sample variance from those quantities. Test the expression for samples $[1,2,3]$ and $[10,10]$ and discuss whether the same inputs determine the pooled median in general.

---

# 4.2 Invalid values and numerical reliability

A report contains a blank, an infinity, and a zero. Which should contribute to its mean? Before choosing a reduction, decide how these entries arose.

## Missingness and arithmetic failure

> [!abstract] Definition: Finite observation
> A real floating-point entry is finite when it represents a real number other than an infinity or a NaN. Domain validity can impose additional constraints.

NaN can signal missing input or an invalid calculation. Positive and negative infinity may result from overflow or division of a nonzero number by zero. A legitimate zero contributes to a mean. An instrument that uses zero as a missing code needs an explicit decoding step before analysis.

Use `np.isnan`, `np.isinf`, and `np.isfinite` to classify entries. NaN fails even an equality comparison with itself. `np.nanmean`, `np.nanmedian`, and `np.nanquantile` skip NaNs while retaining infinities. An all-NaN mean returns NaN and emits a warning. `np.nansum` can return zero for an all-NaN group, so include usable counts.

For new calculations, `with np.errstate(divide="raise", invalid="raise", over="raise"):` turns selected floating-point conditions into exceptions for the enclosed scope. Underflow occurs when a nonzero result becomes too small to represent normally. Decide whether it matters at the application scale. Error handling controls arithmetic signals. It cannot establish why an input was already missing.

> [!example] Example: A finite-only report
> Three groups have values $[1,3,\mathrm{NaN}]$, $[+\infty,5,7]$, and $[\mathrm{NaN},-\infty,\mathrm{NaN}]$. Compute the mean of finite entries in each group, retaining usable counts and marking undefined means missing. Avoid invalid divisions.

**Solution:** A NaN-aware reduction would keep both infinities. Instead let the same admissibility decision govern both numerator and denominator.

```python
import numpy as np

x = np.array([[1, 3, np.nan], [np.inf, 5, 7],
              [np.nan, -np.inf, np.nan]])
valid = np.isfinite(x)
count = valid.sum(axis=1)
total = np.sum(x, axis=1, where=valid, dtype=np.float64)
mean = np.full(x.shape[0], np.nan)
with np.errstate(divide="raise", invalid="raise"):
    np.divide(total, count, out=mean, where=count > 0)
print(count.tolist(), mean.tolist())
```

Counts are `[2, 2, 0]` and means are `[2.0, 6.0, nan]`. A count of zero distinguishes the last group's lack of evidence from a measured zero. $\blacksquare$

## Choosing a tolerance

For finite values, [NumPy's closeness test](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html) accepts a candidate $a$ relative to reference $b$ when

$$
|a-b|\leq \mathrm{atol}+\mathrm{rtol}|b|.
$$

The absolute tolerance has the units of the data. The relative tolerance is dimensionless. Near zero the absolute allowance dominates. For large references a fixed fractional error can matter more. Swapping candidate and reference can change the decision.

`np.isclose` reports a mask and `np.allclose` aggregates it. Broadcasting occurs before comparison, so check shape separately when it matters. `equal_nan=True` allows matching NaNs, useful only if missingness is intended to match. Use exact equality for identifiers, indices, and integer counts.

A tolerance should follow the measurement process or an error budget. A sensor rounded to the nearest $0.01$ V already permits up to $0.005$ V of rounding error relative to an exact reference. Two separately rounded readings can differ by more. Increasing a tolerance solely to pass a failing test hides mistakes.

## 4.2 Exercises

### Problem 4.2.1: Failure taxonomy

> [!abstract] Problem Statement
> A pipeline emits $[0,-1,\mathrm{NaN},+\infty,3,-\infty,8]$ for nonnegative durations. Produce disjoint counts of valid, finite-invalid, missing-coded, and infinite entries, using NaN as the missing code. Report the valid mean and explain what provenance cannot be recovered from these values alone.

### Problem 4.2.2: Sensitivity audit

> [!abstract] Problem Statement
> Groups have readings $[0,0,\mathrm{NaN}]$, $[1,+\infty,2]$, and $[\mathrm{NaN},\mathrm{NaN},\mathrm{NaN}]$. Compare ordinary, NaN-aware, and finite-only means and sums, including warnings and usable counts. Design an output that distinguishes a genuine zero total from absent evidence.

### Problem 4.2.3: Asymmetric acceptance

> [!abstract] Problem Statement
> Construct two positive finite values and tolerances for which reversing the arguments to `np.isclose` changes the result. Derive a symmetric alternative with a stated reference scale, discuss its behavior near zero, and give a case where an absolute tolerance is necessary.

### Problem 4.2.4: Measurement contract

> [!abstract] Problem Statement
> A device reports voltages rounded to the nearest millivolt with an additional maximum proportional error of $0.2\%$ of the exact input. References in volts are $[0,0.01,2,100]$ and readings are $[0.001,0.010,2.004,100.202]$. Derive acceptance bounds and classify the readings. Specify how your validator handles a wrong shape, matching NaNs, and an infinite reference.

---

# 4.3 Ordering, searching, and counting

A sorted vector shows which values are large. How do we recover the original observations, preserve a tie policy, and avoid a full sort when only a few positions matter?

## Permutations and partial selection

`np.sort(x)` returns sorted values. `x.sort()` mutates the array. `np.argsort(x)` returns positions you can apply to every related field. On matrices use `np.take_along_axis(x, positions, axis=...)` to retrieve values along the same axis used for sorting.

> [!abstract] Definition: Stable ordering
> A sort is stable if items equal under the sorting key retain their original relative order.

Use [`np.argsort(x, stable=True)`](https://numpy.org/doc/stable/reference/generated/numpy.argsort.html) in NumPy 2 or `kind="stable"`. Reversing an ascending permutation also reverses ties. For finite floating scores, sorting their negation stably gives descending scores with original tie order. Avoid negating unsigned integers or the smallest signed integer without considering range. `np.lexsort((secondary, primary))` uses the last key as the primary criterion.

`argmin` and `argmax` return the first location of an extremum along the selected axis. Without an axis they return a flat index, convertible with `np.unravel_index`. Deal with missing values explicitly. A NaN-aware extremum location is undefined for an all-NaN group.

For a vector, `np.argpartition(x, k-1)[:k]` selects positions of the smallest $k$ entries for $1\le k\le n$. Partitioning puts a chosen order statistic in its sorted position while leaving the sides internally unordered. A tie crossing the boundary needs an explicit policy. Sorting only the selected subset cannot recover tied observations already excluded.

> [!example] Example: A shortlist with equal scores
> Applicants A through E have scores $[7,9,9,6,9]$ in arrival order. Return the best two with arrival order breaking ties. Also return everyone tied at or above the second score.

**Solution:** Decide whether the limit applies to people or distinct scores. Here the second person establishes the threshold for the expanded list.

```python
import numpy as np

names = np.array(list("ABCDE"))
scores = np.array([7., 9., 9., 6., 9.])
order = np.argsort(-scores, stable=True)
cut = scores[order[1]]
print(names[order[:2]].tolist())
print(names[order[scores[order] >= cut]].tolist())
```

The fixed shortlist is `['B', 'C']`. Including the entire boundary tie gives `['B', 'C', 'E']`. Both answers are reproducible because the input records preserve arrival order. $\blacksquare$

## Binary search and boundaries

For sorted values $a$, `np.searchsorted(a, v, side="left")` counts entries strictly below $v$. The right variant counts entries at most $v$. Their difference gives the multiplicity of $v$. Binary search repeatedly discards a half of the candidate interval, requiring logarithmic comparisons per lookup. The sorted-order precondition matters.

For strictly increasing finite edges $e_0,\ldots,e_m$, a left-closed bin $j$ covers $e_j\le x<e_{j+1}$. The right insertion position minus one supplies $j$ for an interior value. Guard underflow and overflow explicitly, since $-1$ is a valid NumPy index. `np.digitize` provides interval assignments. `np.histogram` includes the rightmost edge in its last bin, a convention to check before comparing counts.

## Categories, counts, and reconstruction

For a one-dimensional label vector, `np.unique(labels, return_inverse=True, return_counts=True)` returns distinct labels, one integer code per original entry, and frequencies in label order. Indexing the distinct labels by the codes reconstructs the observations. Codes derived independently from two batches need not describe the same vocabulary.

`np.bincount` counts nonnegative integer codes, with an optional weight per occurrence and a minimum output length. Its output length must cover the largest code even if most intervening values never occur. Dense codes make that cost predictable.

> [!example] Example: A compact category report
> Labels in event order are `["z","a","z","b","a"]` and costs are $[3,2,4,8,5]$. Compute counts and total cost per label, then check that event order can be recovered from the codes.

**Solution:** Use the same code vector both as the destination of every cost and as the link back to the original labels.

```python
import numpy as np

labels = np.array(["z", "a", "z", "b", "a"])
cost = np.array([3, 2, 4, 8, 5])
keys, code, freq = np.unique(labels, return_inverse=True, return_counts=True)
totals = np.bincount(code, weights=cost, minlength=keys.size)
print(keys.tolist(), freq.tolist(), totals.tolist())
assert np.array_equal(keys[code], labels)
```

In label order `['a', 'b', 'z']` the counts are `[2, 1, 2]` and costs are `[7.0, 8.0, 7.0]`. The assertion checks the mapping for every occurrence, including duplicates. $\blacksquare$

## 4.3 Exercises

### Problem 4.3.1: Ranked records

> [!abstract] Problem Statement
> Arrival IDs $[31,11,52,22,13,95]$ have scores $[8,9,8,9,8,7]$ and costs $[5,4,3,4,3,1]$. Rank by descending score, ascending cost, and then original arrival order. Return IDs and a vector of each original record's rank. Explain why reversing a stable ascending score order is insufficient.

### Problem 4.3.2: Cutoff ambiguity

> [!abstract] Problem Statement
> A vector contains $[4,1,3,3,3,0,6,2]$. Select the four smallest entries with earliest original position breaking ties. Develop an algorithm that avoids fully sorting the input. State the returned positions, show why the policy holds for any number of ties, and handle a request for zero entries.

### Problem 4.3.3: Interval reconciliation

> [!abstract] Problem Statement
> Edges are $[0,1,4,10]$ and observations are $[-1,0,1,1,3,4,10,11]$. Report counts for left-closed right-open bins, underflow, and overflow. Repeat under the histogram convention. For the sorted observations, compute the number in each of $[1,4]$, $(1,4)$, and $[1,4)$ without scanning all values per query.

### Problem 4.3.4: Vocabulary drift

> [!abstract] Problem Statement
> Two batches use identifiers $[1000000000,7,7,42]$ and $[42,1000000000,8]$. Design one reversible compact coding for both batches and return an aligned batch-by-category count matrix. Estimate the memory cost of directly counting raw IDs using $8$-byte counters. Explain how to preserve existing codes when a new, smaller ID arrives.

---

# Skeleton Index

## 4.1 Descriptive statistics

### Center and weighting

- Define the arithmetic and weighted means. Explain how weight semantics, rescaling, and zero total weight affect interpretation.
- State and prove the pooling theorem for group means.

**Example: Latency across regions**

- Three regions handled $90,9,1$ requests with respective mean latencies $10,30,100$ ms. Compute the mean for a uniformly selected region and for a uniformly selected request.

### Quantiles and robust spread

- Derive linear sample quantiles and compare available conventions, medians, and percentiles.
- Define and interpret robust measures of spread and discuss the consequences of ties and extreme observations.

### Variance and degrees of freedom

- Define variance and standard deviation, interpret their units, and derive the sample variance denominator under explicit assumptions.

**Example: A tail that changes the story**

- For waiting times $[1,2,2,3,42]$ minutes, compute the mean, quartiles, interquartile range, unscaled median absolute deviation, empirical variance, and sample variance. Explain their differing messages.

### 4.1 Exercises

**Problem 4.1.1: Pooled rates**

- Departments A, B and C handle $12,48,240$ tasks. Their mean durations are $9,6,3$ minutes. Compute two defensible overall means and describe the population each represents. Characterize algebraically when an unweighted average of group means equals the pooled mean despite unequal sizes.

**Problem 4.1.2: Contractual percentile**

- For latencies $[2,4,4,8,12,50]$ ms, compute the $90$th percentile under the linear, lower, and higher methods. A service passes when the reported percentile is at most $35$ ms. Evaluate the decision under each policy and explain how to write a reproducible specification.

**Problem 4.1.3: Stability under contamination**

- Consider $[0,1,1,1,2,3,M]$ for $M\geq3$. Derive the mean, median, interquartile range under linear interpolation, unscaled median absolute deviation, and empirical variance as functions of $M$. Which summaries can distinguish this dataset from a constant one?

**Problem 4.1.4: Combining archives**

- Two disjoint samples provide only sizes $n_1,n_2>1$, means $m_1,m_2$, and variances $s_1^2,s_2^2$ computed with `ddof=1`. Derive the exact pooled sample variance from those quantities. Test the expression for samples $[1,2,3]$ and $[10,10]$ and discuss whether the same inputs determine the pooled median in general.

## 4.2 Invalid values and numerical reliability

### Missingness and arithmetic failure

- Classify exceptional floating-point values and distinguish numerical finiteness from domain validity.
- Compare NaN-aware reductions and finite-only policies, including empty groups.
- Explain scoped handling of division, overflow, invalid operations, and underflow.

**Example: A finite-only report**

- Three groups have values $[1,3,\mathrm{NaN}]$, $[+\infty,5,7]$, and $[\mathrm{NaN},-\infty,\mathrm{NaN}]$. Compute the mean of finite entries in each group, retaining usable counts and marking undefined means missing. Avoid invalid divisions.

### Choosing a tolerance

- Derive the acceptance interval of a closeness test, explain asymmetry, and choose tolerances from units and precision.
- Design comparisons for exact and approximate results, including shapes and missing values.

### 4.2 Exercises

**Problem 4.2.1: Failure taxonomy**

- A pipeline emits $[0,-1,\mathrm{NaN},+\infty,3,-\infty,8]$ for nonnegative durations. Produce disjoint counts of valid, finite-invalid, missing-coded, and infinite entries, using NaN as the missing code. Report the valid mean and explain what provenance cannot be recovered from these values alone.

**Problem 4.2.2: Sensitivity audit**

- Groups have readings $[0,0,\mathrm{NaN}]$, $[1,+\infty,2]$, and $[\mathrm{NaN},\mathrm{NaN},\mathrm{NaN}]$. Compare ordinary, NaN-aware, and finite-only means and sums, including warnings and usable counts. Design an output that distinguishes a genuine zero total from absent evidence.

**Problem 4.2.3: Asymmetric acceptance**

- Construct two positive finite values and tolerances for which reversing the arguments to `np.isclose` changes the result. Derive a symmetric alternative with a stated reference scale, discuss its behavior near zero, and give a case where an absolute tolerance is necessary.

**Problem 4.2.4: Measurement contract**

- A device reports voltages rounded to the nearest millivolt with an additional maximum proportional error of $0.2\%$ of the exact input. References in volts are $[0,0.01,2,100]$ and readings are $[0.001,0.010,2.004,100.202]$. Derive acceptance bounds and classify the readings. Specify how your validator handles a wrong shape, matching NaNs, and an infinite reference.

## 4.3 Ordering, searching, and counting

### Permutations and partial selection

- Compare direct and indirect sorting, axis-based selection, stability, descending order, and multi-key ordering.
- Locate extrema and explain flat indices, ties, and missingness.
- Distinguish partial selection from a sorted ranking and analyze ties at a cutoff.

**Example: A shortlist with equal scores**

- Applicants A through E have scores $[7,9,9,6,9]$ in arrival order. Return the best two with arrival order breaking ties. Also return everyone tied at or above the second score.

### Binary search and boundaries

- Explain binary search, insertion positions, duplicate counts, and complexity.
- Derive interval assignments from edge conventions and handle boundary and out-of-range observations.

### Categories, counts, and reconstruction

- Explain distinct values, inverse mappings, reconstruction, and vocabulary consistency across batches.
- Compare frequency counting for compact and sparse nonnegative integer identifiers.

**Example: A compact category report**

- Labels in event order are `["z","a","z","b","a"]` and costs are $[3,2,4,8,5]$. Compute counts and total cost per label, then check that event order can be recovered from the codes.

### 4.3 Exercises

**Problem 4.3.1: Ranked records**

- Arrival IDs $[31,11,52,22,13,95]$ have scores $[8,9,8,9,8,7]$ and costs $[5,4,3,4,3,1]$. Rank by descending score, ascending cost, and then original arrival order. Return IDs and a vector of each original record's rank. Explain why reversing a stable ascending score order is insufficient.

**Problem 4.3.2: Cutoff ambiguity**

- A vector contains $[4,1,3,3,3,0,6,2]$. Select the four smallest entries with earliest original position breaking ties. Develop an algorithm that avoids fully sorting the input. State the returned positions, show why the policy holds for any number of ties, and handle a request for zero entries.

**Problem 4.3.3: Interval reconciliation**

- Edges are $[0,1,4,10]$ and observations are $[-1,0,1,1,3,4,10,11]$. Report counts for left-closed right-open bins, underflow, and overflow. Repeat under the histogram convention. For the sorted observations, compute the number in each of $[1,4]$, $(1,4)$, and $[1,4)$ without scanning all values per query.

**Problem 4.3.4: Vocabulary drift**

- Two batches use identifiers $[1000000000,7,7,42]$ and $[42,1000000000,8]$. Design one reversible compact coding for both batches and return an aligned batch-by-category count matrix. Estimate the memory cost of directly counting raw IDs using $8$-byte counters. Explain how to preserve existing codes when a new, smaller ID arrives.
