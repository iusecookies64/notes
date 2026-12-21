# 5.1 Linear algebra in array notation

A table of features and a table of coefficients may both be rectangular. Which axes should meet, and which should survive in the result? Writing one output coordinate usually answers this faster than trying operators until one runs.

*Code environment for this chapter — NumPy 2.4.6. Each worked example runs independently.*

## Products and contractions

For real vectors $u$ and $v$, `u * v` pairs coordinates and retains each product. `u @ v` sums those products to a scalar. `np.outer(u, v)` pairs every coordinate of one vector with every coordinate of the other. Only the outer product can freely combine vectors of different lengths in this description.

> [!abstract] Definition: Tensor contraction
> A contraction sums a product over specified matching indices. The remaining indices determine the output axes.

For a matrix $X$ of shape $(n,p)$ and coefficients $W$ of shape $(p,k)$ the feature index disappears.

$$
Y_{ij}=\sum_{\ell=0}^{p-1} X_{i\ell}W_{\ell j}.
$$

Write `X @ W` or `np.einsum("ip,pk->ik", X, W)`. In [explicit Einstein notation](https://numpy.org/doc/stable/reference/generated/numpy.einsum.html), each input label names an axis. Labels omitted from the output are summed and the output labels specify the order. A repeated label within one input selects a diagonal. `np.einsum("ii->", A)` therefore computes the trace of a square matrix.

For arrays with at least two dimensions, `@` treats the last two as matrices and broadcasts preceding batch axes. With shapes $(b,n,p)$ and $(p,k)$, every batch shares one coefficient matrix. With $(b,n,p)$ and $(b,p,k)$ each batch can have its own matrix. `np.dot` has different higher-dimensional semantics and can introduce extra axes. For a one-dimensional operand, `@` temporarily supplies a row axis on the left or column axis on the right, dropping the added axis afterward.

> [!example] Example: Two scoring rules over a batch
> Two batches contain feature rows $[(1,2),(3,4)]$ and $[(2,0),(0,2)]$. Produce scores for coefficient vectors $(1,-1)$ and $(2,1)$ on every row. Verify the shape and both implementations.

**Solution:** Each coefficient vector becomes one column because the final index identifies which score was requested. The first output row should contain $1-2$ and $2+2$.

```python
import numpy as np

x = np.array([[[1, 2], [3, 4]], [[2, 0], [0, 2]]])
w = np.array([[1, 2], [-1, 1]])
y = x @ w
assert y.shape == (2, 2, 2)
assert np.array_equal(y, np.einsum("bnp,pk->bnk", x, w))
print(y.tolist())
```

The scores are `[[[-1, 4], [-1, 10]], [[2, 4], [-2, 2]]]`. Every axis has length two, so the hand calculation is especially important. A transposed coefficient matrix could have passed the shape assertion. $\blacksquare$

## Lengths, centering, and scaling

The Euclidean norm $\|x\|_2=\sqrt{\sum_j x_j^2}$ measures a vector's length. `np.linalg.norm(X, axis=1, keepdims=True)` computes a column of row lengths. Dividing rows by nonzero lengths retains their direction, while a zero vector has no defined unit direction.

Column standardization answers a different question. With observations in rows, let $\mu_j$ denote the mean of feature $j$ and $s_j$ its positive standard deviation. The centered and standardized coordinates are

$$
\begin{aligned}
C_{ij}&=X_{ij}-\mu_j,\\
Z_{ij}&=C_{ij}/s_j.
\end{aligned}
$$

Retain a singleton observation axis on each statistic so the subtraction and division broadcast down rows. For learning workflows estimate these quantities from training rows and retain them for future data. A constant training column has zero standard deviation. Decide whether to exclude it or record a specific fallback.

## Covariance and correlation

For $n>1$ observations, sample covariance between features $j$ and $k$ averages their paired centered products with the sample denominator. Writing the matrix product coordinate by coordinate gives

$$
\begin{aligned}
S_{jk}&=\frac{1}{n-1}\sum_i C_{ij}C_{ik},\\
S&=\frac{C^\top C}{n-1},\\
R_{jk}&=\frac{S_{jk}}{s_js_k},\qquad R=\frac{Z^\top Z}{n-1}.
\end{aligned}
$$

Here $s_j$ uses the same sample denominator. The diagonal of $S$ contains sample variances. Covariance carries product units, while correlation is dimensionless and undefined for a constant feature. In `np.cov` and `np.corrcoef` use `rowvar=False` when variables occupy columns.

> [!theorem] Nonnegative covariance quadratic form
> For every real feature-weight vector $v$, the sample covariance matrix satisfies $v^\top S v\ge0$.

**Proof:** The projected centered values are $Cv$. Thus $v^\top Sv=(Cv)^\top(Cv)/(n-1)=\|Cv\|_2^2/(n-1)$. Squared lengths are nonnegative, and the denominator is positive. $\blacksquare$

> [!example] Example: A feature measured on two scales
> Three observations have rows $[1,6],[2,4],[3,2]$. Compute sample covariance and correlation and explain the sign and scale.

**Solution:** As the first feature rises by one unit, the second falls by two. Centering should preserve this relationship while removing the offsets.

```python
import numpy as np

x = np.array([[1., 6.], [2., 4.], [3., 2.]])
c = x - x.mean(axis=0, keepdims=True)
z = c / x.std(axis=0, ddof=1, keepdims=True)
s = c.T @ c / (len(x) - 1)
r = z.T @ z / (len(x) - 1)
np.testing.assert_allclose(s, np.cov(x, rowvar=False))
np.testing.assert_allclose(r, np.corrcoef(x, rowvar=False))
print(s.tolist(), r.tolist())
```

The covariance rows are $[1,-2]$ and $[-2,4]$. The correlation rows are $[1,-1]$ and $[-1,1]$. The second centered feature is exactly $-2$ times the first. Standardization removes the factor of two while preserving the opposite direction. $\blacksquare$

## 5.1 Exercises

### Problem 5.1.1: Axis contracts

> [!abstract] Problem Statement
> Inputs have shape $(5,11,7)$ for batch, observation, and feature. Coefficients have shape $(5,3,7)$ for batch, output, and feature. Return the three scores for each observation using both matrix multiplication and explicit Einstein notation. Give the coordinate formula and construct a test that fails if coefficients are shared across batches.

### Problem 5.1.2: Direction and scale

> [!abstract] Problem Statement
> Rows $[3,4]$, $[6,8]$, $[0,0]$, and $[-3,-4]$ form a feature matrix. Compare row normalization with column standardization using empirical variance. Give explicit handling for undefined results, and identify which relationships among observations are preserved by each transformation.

### Problem 5.1.3: Covariance under changes of units

> [!abstract] Problem Statement
> For a real observation matrix with strictly positive sample feature variances, replace each column by $a_jX_j+b_j$ with $a_j\ne0$. Derive the transformed mean, covariance, and correlation matrices. Identify necessary and sufficient conditions for the full correlation matrix to remain unchanged.

### Problem 5.1.4: A singular feature table

> [!abstract] Problem Statement
> Observations are $[1,2,3]$, $[2,0,2]$, $[4,1,5]$, and $[0,3,3]$. Compute the sample covariance, exhibit a nonzero vector with zero quadratic form, and interpret its meaning for linear scores. Prove a general upper bound on the rank of a centered covariance matrix from its sample and feature counts.

---

# 5.2 Randomness and sampling

If two runs start with the same seed, why might they still draw different training rows? A seed identifies a starting point. Every draw advances state, so even the order of unrelated operations can matter.

## Generators and distributions

> [!abstract] Definition: Random generator
> A pseudorandom generator evolves a state deterministically to supply a sequence of values. NumPy separates the bit generator that supplies random bits from the `Generator` interface that transforms them into samples.

Create a local `rng = np.random.default_rng(seed)` and pass it to routines that need randomness. A second call on the same generator advances the sequence. Constructing a new generator from the same integer within every iteration restarts it. Both behaviors can be useful, but they describe different experiments.

| Call | Meaning of one draw |
| --- | --- |
| `rng.random()` | Uniform on $[0,1)$ |
| `rng.integers(low, high)` | Uniform integer with excluded upper bound by default |
| `rng.normal(loc, scale)` | Normal with specified mean and standard deviation |
| `rng.binomial(n, p)` | Count of successes in $n$ independent trials of probability $p$ |
| `rng.choice(items, p=prob)` | Select a member according to supplied probabilities |

The `size` argument specifies output shape. Distribution parameters may broadcast over that shape. Document whether a parameter is a standard deviation or variance. A plausible-looking sample can conceal a substantial scale error.

## Drawing a sample

With replacement, a selected position remains eligible for later draws. Without replacement, each position appears at most once in a draw. Duplicate values can still occur if the input contains duplicates. For weighted sampling, supply finite nonnegative probabilities normalized to sum to one. Without replacement the number requested cannot exceed the number of positive-probability positions.

If independent draws select item $i$ with probability $p_i$, the probability of missing it in $m$ draws is $(1-p_i)^m$. The chance of including it at least once is therefore $1-(1-p_i)^m$. Under uniform sampling of $m$ distinct positions from $n$ positions, each position instead has inclusion probability $m/n$ by symmetry. Weighted sampling without replacement generally has more complicated inclusion probabilities.

`rng.permutation(n)` returns an ordering of row positions. `rng.shuffle(x, axis=0)` mutates an array along the chosen axis. Generate one ordering and apply it to every related array. Shuffling features and targets with separate calls usually breaks their correspondence.

## Independent streams and repeatability

A single global state makes unrelated stages depend on one another's consumption. Use `SeedSequence.spawn` to derive child streams for separate tasks. Associate each child with a stable task identifier before scheduling work. Spawning is designed to make collisions extremely unlikely. It does not establish independence by a mathematical proof for one realized sample.

Record the seed, generator algorithm, library version, call order and parameters, and input order. For exact replay of a split, store row identifiers as well. Distribution algorithms and defaults can change across releases. See [NumPy parallel random generation](https://numpy.org/doc/stable/reference/random/parallel.html).

> [!example] Example: Separating a split from simulation noise
> Six records have IDs $0$ through $5$. The feature is ten times the ID and the target is its parity. Using root seed $2026$, select two validation positions uniformly without replacement. Demonstrate that changing the number of independent noise draws leaves the split and its aligned records unchanged.

**Solution:** Give simulation and splitting distinct streams before either task runs. Validate alignment against the original record identities.

```python
import numpy as np

def draw(noise_size):
    a, b = np.random.SeedSequence(2026).spawn(2)
    simulation = np.random.default_rng(a)
    splitter = np.random.default_rng(b)
    simulation.normal(size=noise_size)
    return splitter.permutation(6)[:2]

ids = np.arange(6)
x, y = 10 * ids, ids % 2
idx = draw(3)
assert np.array_equal(idx, draw(5000))
assert np.unique(idx).size == 2
assert np.array_equal(x[idx] // 10 % 2, y[idx])
print(idx.tolist(), x[idx].tolist(), y[idx].tolist())
```

With the recorded NumPy version both calls choose `[4, 2]`, yielding features `[40, 20]` and targets `[0, 0]`. The first assertion checks independence from the amount of simulated data in this design. The next two check distinctness and row alignment. Real validation splits may also need group or time constraints, which Chapter 13 addresses. $\blacksquare$

## 5.2 Exercises

### Problem 5.2.1: Inclusion probabilities

> [!abstract] Problem Statement
> A collection has $20$ distinct records. Compare the probability that a particular record appears at least once in $8$ uniform draws with replacement and in $8$ uniform draws without replacement. Derive the expected number of distinct records under each policy, then design a reproducible simulation to assess both predictions.

### Problem 5.2.2: Weighted selection

> [!abstract] Problem Statement
> Five labels have weights $[0,1,1,3,5]$. Request four draws under each replacement policy. Determine the possible sets of selected labels and whether the normalized weights can be interpreted as inclusion probabilities in either design. Specify the outcomes of requesting five distinct positions and of receiving an all-zero weight vector.

### Problem 5.2.3: Paired observations

> [!abstract] Problem Statement
> Arrays of $100$ IDs, $100$ feature rows, $100$ targets, and $100$ weights must be shuffled into batches of at most $16$ rows. Construct reproducible batches that cover each ID once. Give automated checks for alignment, completeness, and the final batch. Demonstrate an incorrect implementation that preserves every shape.

### Problem 5.2.4: Parallel simulation

> [!abstract] Problem Statement
> Four named simulations each require a normal noise matrix and a separate uniform sample of validation IDs. Design a scheme under which reversing job order, changing one noise matrix size, or rerunning one job leaves every unrelated result unchanged. State what metadata must survive a change of machine or library version and how you would test the guarantee.

---

# 5.3 Measuring and scaling array code

A vectorized implementation can be fast on a sample and run out of memory on real data. How do we estimate the danger before scheduling a large run, and how do we check that a faster rewrite still computes the intended result?

## Designing a useful benchmark

First define the output contract. Record shape, axis order, dtype, units, ordering, missing-value behavior, and acceptable numerical error. A comparison of two implementations makes sense only after checking agreement on these properties.

Separate input generation, allocation, calculation, and conversion. A timing that includes allocation answers an end-to-end question. Reusing a preallocated destination measures a different workload. For short operations use repeated calls with `timeit`, warm up each option, and report both per-call times and spread. Record relevant hardware, NumPy version, thread settings, input sizes, dtypes, and layout. Memory traffic, cache state, and parallel numerical libraries can dominate the apparent cost of a simple expression.

> [!warning] Unfair repetition
> A function that overwrites its own input can receive different values on each timing iteration. A disk-backed operation may encounter cold storage on the first run and cached pages thereafter. Decide what should be reset before comparing measurements.

> [!example] Example: What exactly does a timing include?
> For $200000$ equally spaced doubles from $-2$ to $2$, compare allocating a square array with writing squares into a reusable destination. Check numerical equivalence and report repeated per-call timings.

**Solution:** Both paths use the same inputs and computation. Only one returns a newly allocated result on each call.

```python
import numpy as np
from timeit import repeat

x = np.linspace(-2, 2, 200_000)
out = np.empty_like(x)
fresh = lambda: np.square(x)
reuse = lambda: np.square(x, out=out)
np.testing.assert_array_equal(fresh(), reuse())
for label, task in [("allocate", fresh), ("reuse", reuse)]:
    seconds = np.array(repeat(task, number=30, repeat=5)) / 30
    print(label, "microseconds", np.round(seconds * 1e6, 1).tolist())
```

The assertion checks exact agreement. Each line reports five measurements in microseconds per call. On the authoring run, the median was $27.4$ microseconds with allocation and $29.4$ microseconds with reuse. One allocation run took $51.9$ microseconds, a reminder to report variation. The reusable output contains $1600000$ bytes. It still has to be written on each pass. The timing difference therefore depends on the allocator and machine, and consumers retaining several outputs would need a different ownership policy. $\blacksquare$

## Estimating the live working set

Peak payload is the sum of simultaneously live buffers at the busiest point. A view adds little storage but may keep a larger buffer alive. Native kernels can require scratch memory, and the Python process, operating system, and allocator require additional headroom. Treat a payload calculation as a lower-level estimate rather than a guaranteed process limit.

Suppose a block of $b$ rows and $p$ columns needs $k$ simultaneous dense buffers at $w$ bytes per entry plus $F$ fixed bytes. Under a payload budget $M$ the block length must satisfy

$$
\begin{aligned}
F+kbpw &\le M,\\
b &\le \left\lfloor\frac{M-F}{kpw}\right\rfloor.
\end{aligned}
$$

Count full inputs and outputs only once. An in-memory input already included in $F$ does not cost another block allocation when sliced as a view. A blockwise mean needs both sums and counts if block sizes differ. Variance needs a justified combination rule. Sorting blocks independently does not produce a global ordering.

## Binary storage and bounded processing

`np.save` writes a single array to a `.npy` file including shape, dtype, and memory-order information. `np.savez` bundles named arrays into a `.npz` archive and `np.savez_compressed` trades compression work for potential storage savings. Keep numerical arrays free of Python objects and load with `allow_pickle=False`. Store names, units, row IDs, and generation history alongside the numerical data.

For selective reads use `np.load(path, mmap_mode="r")` on a compatible `.npy` file. The operating system can bring in pages as accessed. Mapping does not force a small resident footprint, particularly with random access. Ordinary arithmetic can still materialize a full result. For a new disk-backed output, [`open_memmap`](https://numpy.org/doc/stable/reference/generated/numpy.lib.format.open_memmap.html) writes a compatible header and provides an array view of the file. Use a new path for creation because write mode can replace existing contents.

Check exact values for codes and IDs. For floating outputs compare shapes and dtypes explicitly, then use `np.testing.assert_allclose` with justified tolerances and an explicit missingness policy. Include partial final blocks, singleton dimensions, and deliberately awkward layouts. A matching global mean cannot rule out row permutations.

> [!example] Example: A disk-backed row energy calculation
> Create a double-precision matrix containing $0$ through $19$ in row-major order, shape $(5,4)$. Store it as a binary array, compute the sum of squared entries for each row in blocks of two rows, and write a disk-backed result. Verify against a direct calculation.

**Solution:** The last block contains one row. Restrict the scratch array to the actual number read so earlier data cannot contaminate the final output. The small direct calculation is a reference for this test.

```python
import numpy as np
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    root = Path(folder)
    x = np.arange(20, dtype=np.float64).reshape(5, 4)
    np.save(root / "input.npy", x, allow_pickle=False)
    src = np.load(root / "input.npy", mmap_mode="r", allow_pickle=False)
    dst = np.lib.format.open_memmap(root / "energy.npy", mode="w+",
                                   dtype=np.float64, shape=(len(src),))
    scratch = np.empty((2, src.shape[1]), dtype=np.float64)
    for start in range(0, len(src), 2):
        block = src[start:start + 2]
        work = scratch[:len(block)]
        np.square(block, out=work)
        np.sum(work, axis=1, out=dst[start:start + len(block)])
    dst.flush()
    del block, src, dst
    result = np.load(root / "energy.npy", allow_pickle=False)
    reference = (x * x).sum(axis=1)
    assert result.shape == reference.shape and result.dtype == reference.dtype
    np.testing.assert_array_equal(result, reference)
    print(result.tolist())
```

The energies are `[14.0, 126.0, 366.0, 734.0, 1230.0]`. The scratch array holds only eight doubles. These particular integer squares and sums are exactly representable. For large data the reference calculation and full result reload belong in a small validation run, outside the production loop. $\blacksquare$

## 5.3 Exercises

### Problem 5.3.1: Benchmark diagnosis

> [!abstract] Problem Statement
> One routine accepts a ready-made contiguous array and returns a new result. Another converts a nested list, reuses an existing buffer, and prints a summary. A measurement claims that the first is faster. Design separate kernel and end-to-end experiments for computing row sums of squares, including controls, correctness tests, and criteria for interpreting timing variation.

### Problem 5.3.2: Working-set budget

> [!abstract] Problem Statement
> A block computation has $48$ MiB of fixed payload and a total budget of $160$ MiB. Each row has $2048$ features. The live block allocations are one `float32` input, two `float64` work arrays of the same shape, and one `float64` result per row. Derive the largest permitted block and the last block size for $100000$ rows. Discuss how mapping the input changes the interpretation of the budget.

### Problem 5.3.3: Streaming feature means

> [!abstract] Problem Statement
> A read-only `.npy` matrix of shape $(100003,19)$ contains finite values, NaNs, and infinities. Compute finite-only means and usable counts per feature with no more than $512$ rows processed at once. Specify the result for an entirely invalid feature, compare against a direct reference on a smaller matrix, and justify the numerical tolerance.

### Problem 5.3.4: Nearest references

> [!abstract] Problem Statement
> A disk-backed matrix contains $50000$ query vectors of length $64$, and an in-memory matrix contains $700$ reference vectors of the same length. All entries are finite `float64` with magnitude below $100$. Return each query's smallest squared Euclidean distance and the earliest reference index achieving it. Limit temporary arrays to $96$ MiB beyond inputs and final outputs. Derive a memory bound, implement the procedure, and design tests covering ties, a partial last block, and agreement with a direct calculation.

---

# Skeleton Index

## 5.1 Linear algebra in array notation

### Products and contractions

- Distinguish elementwise, inner, outer, and matrix products by coordinate definitions and shape requirements.
- Define tensor contraction and translate between explicit summations, Einstein notation, and batched matrix multiplication.
- Explain the behavior of diagonal indices, vectors, and higher-dimensional operands.

**Example: Two scoring rules over a batch**

- Two batches contain feature rows $[(1,2),(3,4)]$ and $[(2,0),(0,2)]$. Produce scores for coefficient vectors $(1,-1)$ and $(2,1)$ on every row. Verify the shape and both implementations.

### Lengths, centering, and scaling

- Define the Euclidean norm and explain row normalization, feature centering, and standardization, including degenerate cases and training boundaries.

### Covariance and correlation

- Derive the covariance and correlation matrices from centered and standardized data. State the assumptions, units, and axis conventions.
- State and prove the nonnegative quadratic form property for sample covariance.

**Example: A feature measured on two scales**

- Three observations have rows $[1,6],[2,4],[3,2]$. Compute sample covariance and correlation and explain the sign and scale.

### 5.1 Exercises

**Problem 5.1.1: Axis contracts**

- Inputs have shape $(5,11,7)$ for batch, observation, and feature. Coefficients have shape $(5,3,7)$ for batch, output, and feature. Return the three scores for each observation using both matrix multiplication and explicit Einstein notation. Give the coordinate formula and construct a test that fails if coefficients are shared across batches.

**Problem 5.1.2: Direction and scale**

- Rows $[3,4]$, $[6,8]$, $[0,0]$, and $[-3,-4]$ form a feature matrix. Compare row normalization with column standardization using empirical variance. Give explicit handling for undefined results, and identify which relationships among observations are preserved by each transformation.

**Problem 5.1.3: Covariance under changes of units**

- For a real observation matrix with strictly positive sample feature variances, replace each column by $a_jX_j+b_j$ with $a_j\ne0$. Derive the transformed mean, covariance, and correlation matrices. Identify necessary and sufficient conditions for the full correlation matrix to remain unchanged.

**Problem 5.1.4: A singular feature table**

- Observations are $[1,2,3]$, $[2,0,2]$, $[4,1,5]$, and $[0,3,3]$. Compute the sample covariance, exhibit a nonzero vector with zero quadratic form, and interpret its meaning for linear scores. Prove a general upper bound on the rank of a centered covariance matrix from its sample and feature counts.

## 5.2 Randomness and sampling

### Generators and distributions

- Define the roles of generator state, seed, and bit generator. Explain resetting and advancing a stream.
- Choose distributions and parameters for continuous, discrete, count, and categorical observations. Specify shape and endpoint semantics.

### Drawing a sample

- Compare replacement policies and probability constraints. Derive item inclusion probabilities under independent draws and uniform distinct draws.
- Explain permutation, in-place shuffling, and synchronization of related arrays.

### Independent streams and repeatability

- Explain the design of separate streams, reproducibility limits, and what to record for later replay.

**Example: Separating a split from simulation noise**

- Six records have IDs $0$ through $5$. The feature is ten times the ID and the target is its parity. Using root seed $2026$, select two validation positions uniformly without replacement. Demonstrate that changing the number of independent noise draws leaves the split and its aligned records unchanged.

### 5.2 Exercises

**Problem 5.2.1: Inclusion probabilities**

- A collection has $20$ distinct records. Compare the probability that a particular record appears at least once in $8$ uniform draws with replacement and in $8$ uniform draws without replacement. Derive the expected number of distinct records under each policy, then design a reproducible simulation to assess both predictions.

**Problem 5.2.2: Weighted selection**

- Five labels have weights $[0,1,1,3,5]$. Request four draws under each replacement policy. Determine the possible sets of selected labels and whether the normalized weights can be interpreted as inclusion probabilities in either design. Specify the outcomes of requesting five distinct positions and of receiving an all-zero weight vector.

**Problem 5.2.3: Paired observations**

- Arrays of $100$ IDs, $100$ feature rows, $100$ targets, and $100$ weights must be shuffled into batches of at most $16$ rows. Construct reproducible batches that cover each ID once. Give automated checks for alignment, completeness, and the final batch. Demonstrate an incorrect implementation that preserves every shape.

**Problem 5.2.4: Parallel simulation**

- Four named simulations each require a normal noise matrix and a separate uniform sample of validation IDs. Design a scheme under which reversing job order, changing one noise matrix size, or rerunning one job leaves every unrelated result unchanged. State what metadata must survive a change of machine or library version and how you would test the guarantee.

## 5.3 Measuring and scaling array code

### Designing a useful benchmark

- Define an output contract and design a benchmark separating setup, allocation, I/O, and computation.
- Explain how mutation, warm-up, layout, cache state, and thread settings can distort comparisons.

**Example: What exactly does a timing include?**

- For $200000$ equally spaced doubles from $-2$ to $2$, compare allocating a square array with writing squares into a reusable destination. Check numerical equivalence and report repeated per-call timings.

### Estimating the live working set

- Estimate peak live payload, derive an admissible block size, and identify costs outside the estimate.
- Explain which operations combine from block summaries and what additional information they require.

### Binary storage and bounded processing

- Compare binary formats and explain memory mapping, access patterns, and metadata requirements.
- Design exact and approximate validation for a block implementation, including boundary cases.

**Example: A disk-backed row energy calculation**

- Create a double-precision matrix containing $0$ through $19$ in row-major order, shape $(5,4)$. Store it as a binary array, compute the sum of squared entries for each row in blocks of two rows, and write a disk-backed result. Verify against a direct calculation.

### 5.3 Exercises

**Problem 5.3.1: Benchmark diagnosis**

- One routine accepts a ready-made contiguous array and returns a new result. Another converts a nested list, reuses an existing buffer, and prints a summary. A measurement claims that the first is faster. Design separate kernel and end-to-end experiments for computing row sums of squares, including controls, correctness tests, and criteria for interpreting timing variation.

**Problem 5.3.2: Working-set budget**

- A block computation has $48$ MiB of fixed payload and a total budget of $160$ MiB. Each row has $2048$ features. The live block allocations are one `float32` input, two `float64` work arrays of the same shape, and one `float64` result per row. Derive the largest permitted block and the last block size for $100000$ rows. Discuss how mapping the input changes the interpretation of the budget.

**Problem 5.3.3: Streaming feature means**

- A read-only `.npy` matrix of shape $(100003,19)$ contains finite values, NaNs, and infinities. Compute finite-only means and usable counts per feature with no more than $512$ rows processed at once. Specify the result for an entirely invalid feature, compare against a direct reference on a smaller matrix, and justify the numerical tolerance.

**Problem 5.3.4: Nearest references**

- A disk-backed matrix contains $50000$ query vectors of length $64$, and an in-memory matrix contains $700$ reference vectors of the same length. All entries are finite `float64` with magnitude below $100$. Return each query's smallest squared Euclidean distance and the earliest reference index achieving it. Limit temporary arrays to $96$ MiB beyond inputs and final outputs. Derive a memory bound, implement the procedure, and design tests covering ties, a partial last block, and agreement with a direct calculation.
