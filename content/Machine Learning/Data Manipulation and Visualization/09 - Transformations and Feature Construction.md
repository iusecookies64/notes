A feature is a claim about a row. Once you can state the claim, decide what evidence it requires, which parameters must stay fixed, and what should happen if the evidence is missing. Those decisions are the substance of a transformation. The pandas syntax is how we make them executable.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6.

# 9.1 Column expressions

A rate column is easy to compute. What is the rate for a row that had no opportunity for an event?

## Write the contract for a derived column

> [!abstract] Definition: Row-preserving transformation
> A transformation is row-preserving when every input observation has one corresponding output observation, with identity retained. A separate ordering guarantee specifies whether positions also remain fixed.

A column expression combines aligned Series and scalars. Before coding it, state the unit, legal domain, expected missingness and grain of its result. Adding durations requires common units. Dividing event counts by exposure gives events per chosen exposure unit. Mixing a daily numerator and an hourly denominator without a conversion produces a plausible but wrong scale.

For $k$ events observed during $t$ seconds, the hourly rate for positive exposure is

$$
r=\frac{k}{t/3600}.
$$

When $k=0$ and $t>0$, the measured rate is zero. At $t=0$ there is no measured rate. At $t<0$ the duration violates the domain. A sensible pipeline can emit the same missing rate for all unusable rows while preserving different reasons.

`assign` returns a frame and evaluates its keyword arguments in order. A callable receives the frame as built so far, including preceding additions. A noncallable expression is computed before the method receives it. Use `rename(columns=..., errors="raise")` at the source boundary to state unit changes clearly, and check for collisions with names already present.

> [!example] Example: Throughput without infinities
> Four jobs have event counts $[9,0,4,2]$ and elapsed times in milliseconds $[1800000,900000,0,\mathrm{NA}]$. Preserve every job and derive duration in hours, an hourly event rate, and separate indicators for missing and zero exposure.

**Solution:** First normalize units. Supply the division with a denominator that is present only when it is valid.

```python
import pandas as pd
import numpy as np

raw = pd.DataFrame({"events": [9, 0, 4, 2],
                    "elapsed": pd.array([1800000, 900000, 0, None], dtype="Int64")})
jobs = (raw.rename(columns={"elapsed": "elapsed_ms"}, errors="raise")
        .assign(hours=lambda d: d["elapsed_ms"] / 3_600_000,
                unknown=lambda d: d["hours"].isna(),
                zero=lambda d: d["hours"].eq(0).fillna(False),
                per_hour=lambda d: d["events"] / d["hours"].where(d["hours"].gt(0))))
print(jobs["per_hour"].tolist())
print(jobs["unknown"].tolist(), jobs["zero"].tolist())
```

The first two exposures are $0.5$ and $0.25$ hours, so their rates are $18$ and $0$. Both later rates are missing. The final row alone has unknown duration, while the third row has zero exposure. Its nonzero events deserve investigation before any pooling. $\blacksquare$

## Selection and conditional replacement

Filtering with `loc` changes the population. `x.where(valid, other)` retains the original value at true positions and uses the replacement elsewhere. `x.mask(invalid, other)` replaces values at true positions. With a missing condition either method can perform a replacement. Settle how the third state should behave before deciding which method reads most naturally.

Combine elementwise comparisons with `&` for conjunction and `|` for disjunction. Parenthesize each comparison because Python's operator precedence can otherwise change the expression. Python `and` and `or` ask for a single truth value and cannot decide independently for each row.

A dictionary in `Series.map` defines a lookup. Unknown keys usually map to missing values. `replace` with a dictionary makes selective substitutions while leaving unmatched values intact. A mapping produces a feature only after you define what an unseen or missing value should mean.

> [!warning] Conditional selection is not lazy evaluation
> The expressions passed as alternatives to `np.where` are evaluated before NumPy chooses values. Selecting the safe result afterwards cannot prevent invalid arithmetic or the cost of computing an expensive branch. Restrict inputs first when a computation has a limited domain.

> [!example] Example: A triage rule
> Requests have plan codes `[P,S,X,P]` and nullable elapsed milliseconds $[80,250,90,\mathrm{NA}]$. The thresholds are $100$ ms for `P` and $200$ ms for `S`. Retain a nullable breach flag, list all confirmed breaches, and list the unclassifiable requests separately.

**Solution:** Use nullable comparisons so a missing threshold cannot silently become a successful request. Preserve the raw code for diagnosing unseen plans.

```python
import pandas as pd
import numpy as np

requests = pd.DataFrame({"plan": list("PSXP"),
                         "ms": pd.array([80, 250, 90, None], dtype="Int64")})
limit = requests["plan"].map({"P": 100, "S": 200}).astype("Int64")
breach = requests["ms"].gt(limit)
known = breach.notna()
print(breach.tolist())
print(requests.loc[known & breach].index.tolist())
print(requests.loc[breach.isna()].index.tolist())
```

The flags are false, true, unknown and unknown. Only index $1$ is a confirmed breach. Index $2$ needs a threshold and index $3$ needs a measurement. These belong to different repair queues. $\blacksquare$

**Further reading** · [DataFrame.assign](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.assign.html) · [Selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)

## 9.1 Exercises

### Problem 9.1.1: Costs in incompatible units

> [!abstract] Problem Statement
> A table contains run IDs `a,b,c,d`, CPU durations in milliseconds $[1500,500,0,\mathrm{NA}]$, billed wall durations in seconds $[1,2,0,8]$, and charges in cents $[3,1,0,4]$. Derive CPU seconds per wall second and currency units per CPU hour. Distinguish zero from unknown exposure, reconcile units, and explain whether a CPU-to-wall ratio above one must be an error when multiple cores can run concurrently.

### Problem 9.1.2: Overlapping rules

> [!abstract] Problem Statement
> A package is blocked when weight exceeds $20$ kg, discounted by $10\%$ for a member, and surcharged $5$ currency units for a remote destination. A block overrides pricing and the surcharge follows the discount. Weights are $[21,10,12,\mathrm{NA}]$, base prices $[20,30,40,50]$, member flags `[True,True,False,False]` and remote flags `[False,True,True,True]`. Withhold prices when eligibility is unresolved. Produce a row-preserving result and test each precedence rule.

### Problem 9.1.3: Unseen codes

> [!abstract] Problem Statement
> The lookup `{a: 1, b: 0, c: -1}` is applied to `[a,b,x,None,c,x]`. Preserve all rows and distinguish absent codes, unmapped codes and recognized neutral scores. Compare mapping and selective replacement for these data. Define a strict mode that rejects only genuinely unseen codes and returns their frequencies.

### Problem 9.1.4: A false equivalence

> [!abstract] Problem Statement
> An analyst transforms a column `x` with nullable Boolean condition `p` by retaining `x` only when `p` is true and substituting $-1$ otherwise. Another first treats missing `p` as true and then performs the same operation. Characterize precisely when the outputs agree for every row, including missing `x`. Verify the characterization on all combinations of `p` with values $[-1,0,\mathrm{NA}]$ and show how a filter before replacement changes row identity.

---

# 9.2 Encoding and scaling

If a category disappears from tomorrow's batch, should yesterday's model receive fewer columns?

## A stable vocabulary

> [!abstract] Definition: Fitted transformation
> A fitted transformation estimates a state from an authorized reference sample and applies that same state to later rows. Its state can include category levels, column order, boundaries, centers, scales and missing-value policies.

Nominal categories have no natural precedence. Ordinal categories have a meaningful order, but the distance between adjacent levels may be unspecified. `pd.CategoricalDtype(categories=..., ordered=True)` records such an order. The integer codes used for storage depend on the vocabulary. They are dangerous as direct model inputs when arithmetic differences have no interpretation.

An indicator column for category $c$ records $1$ when the observation belongs to $c$ and $0$ otherwise. With one category per row and explicit representations for missing and unseen inputs, the indicators sum to $1$. If one category is dropped as a reference, the all-zero pattern denotes it. Allowing unknowns to share that pattern loses information.

Choose categories on training data or from an independent fixed contract. Reserve labels for unknown and missing values that cannot collide with real categories. Use `get_dummies` on a categorical Series with the frozen levels so even absent categories receive columns. Store the final feature names and order. A vocabulary with many distinct values can produce a very wide frame. Consider the memory implications before expansion.

> [!example] Example: Absent, unseen and missing are different
> Training channels are `web, app, web`. A later batch contains `app, kiosk` and a missing value. Produce one indicator per known channel plus separate unknown and missing indicators. Reserve `OTHER` and `MISSING` for system use.

**Solution:** Freeze a deterministic ordering, then translate out-of-vocabulary values before converting them to a categorical.

```python
import pandas as pd
import numpy as np

train = pd.Series(["web", "app", "web"], dtype="string")
batch = pd.Series(["app", "kiosk", None], dtype="string")
known = sorted(train.dropna().unique())
levels = known + ["OTHER", "MISSING"]
assert len(set(levels)) == len(levels)
codes = batch.where(batch.isin(known) | batch.isna(), "OTHER").fillna("MISSING")
channels = codes.astype(pd.CategoricalDtype(categories=levels))
flags = pd.get_dummies(channels, dtype="int8")
assert flags.sum(axis=1).eq(1).all()
print(flags.columns.tolist(), flags.values.tolist())
```

The columns are `app, web, OTHER, MISSING`. The rows are $[1,0,0,0]$, $[0,0,1,0]$ and $[0,0,0,1]$. The absent `web` channel still has a column. A later reader can distinguish an observation with no reported channel from an observation reporting a new one. $\blacksquare$

## Intervals and numerical scales

`cut` uses intervals in measurement space. Explicit edges give reproducible thresholds. With right-closed intervals the value at an interior edge belongs to the lower interval. `include_lowest=True` includes the first edge. An integer bin count asks pandas to infer equal-width bins from the range, with boundary adjustment to include extremes.

`qcut` instead estimates edges from sample quantiles to aim for comparable counts. Tied values can make several edges coincide. The default error alerts you to this. `duplicates="drop"` allows fewer intervals. Inspect the actual edges and revise labels accordingly. A constant reference sample may leave no useful interval. Save numerical boundaries with `retbins=True`, since displayed interval labels can be rounded. Reapply those boundaries with `cut` and decide whether out-of-range values should be flagged, rejected, or assigned to open-ended extreme bins.

For a feature $x$ with training minimum $a$, maximum $b$, mean $\mu$, population standard deviation $\sigma$, median $m$ and interquartile range $I$, three common choices are

$$
\begin{aligned}
x_{\text{min–max}} &= \frac{x-a}{b-a} \\
x_{\text{standard}} &= \frac{x-\mu}{\sigma} \\
x_{\text{robust}} &= \frac{x-m}{I}.
\end{aligned}
$$

Subtracting a center shifts the origin. Dividing by a spread defines a unit of comparison. Use `std(ddof=0)` for the stated population convention. A later min–max value can fall outside $[0,1]$. A robust scale resists some extreme values but does not bound the result. Zero spread makes the corresponding formula undefined. An interquartile range can vanish even for a nonconstant feature. Define a fallback or omit the feature and monitor subsequent changes.

Row normalization answers a different question. Replacing a nonzero vector $v$ by $v/\lVert v\rVert_2$ preserves direction and discards magnitude. A zero vector needs its own policy. Feature scaling works down columns. Row normalization works across each observation's features.

> [!example] Example: Fixed boundaries in a changing population
> Reference values are $[0,2,4,6,8]$. Split them into two quantile bins and standardize using their population moments. Apply both transformations to $[-1,4,10]$ without extending the bins. Identify observations outside the fitted range.

**Solution:** Estimate boundaries and moments only once. Compare interval membership with a continuous score that can extrapolate.

```python
import pandas as pd
import numpy as np

ref = pd.Series([0., 2., 4., 6., 8.])
later = pd.Series([-1., 4., 10.])
_, edges = pd.qcut(ref, q=2, retbins=True)
group = pd.cut(later, bins=edges, labels=False, include_lowest=True)
center, scale = ref.mean(), ref.std(ddof=0)
assert scale > 0
z = (later - center) / scale
print(edges.tolist(), group.tolist(), z.round(3).tolist())
print(later.index[later.notna() & group.isna()].tolist())
```

The edges are $0,4,8$. Only the middle value is assigned, to bin $0$ because the internal boundary belongs to the lower interval. The mean is $4$ and the population variance is $8$. The standardized values are approximately $[-1.768,0,2.121]$. Rows $0$ and $2$ exceed the fitted range. Recomputing the quantiles on the new batch would hide that change. $\blacksquare$

**Further reading** · [Quantile bins](https://pandas.pydata.org/docs/reference/api/pandas.qcut.html) · [Indicator columns](https://pandas.pydata.org/docs/reference/api/pandas.get_dummies.html)

## 9.2 Exercises

### Problem 9.2.1: A frozen schema

> [!abstract] Problem Statement
> Training levels are `[gold,silver,bronze]` with that precedence, and training regions are `[east,west]` without order. A later batch contains pairs `(gold,west)`, `(platinum,east)`, `(None,north)`, `(silver,None)`. Design an encoding retaining the stated order without asserting equal distances between levels. Separate unknown from missing, fix output column order, and demonstrate stability when the batch is split into one-row inputs.

### Problem 9.2.2: Repeated quantile edges

> [!abstract] Problem Statement
> Measurements are $[0,0,0,0,0,1,1,2,8,20]$. Request four quantile bins and compare the result with four equal-width intervals spanning $[0,20]$. Explain the status of every repeated value and apply your frozen schemes to $[-1,0,1,20,25]$. Decide whether four equally populated nonempty bins are feasible without assigning equal values differently.

### Problem 9.2.3: Vanishing spread

> [!abstract] Problem Statement
> Training columns are $a=[3,3,3,3,3]$, $b=[0,0,0,0,50]$, and $c=[1,2,3,4,5]$. A future row is $(4,100,9)$. Calculate the parameters of all three column scales, identify every undefined transformation, and specify a policy that preserves evidence of unexpected values. Verify that adding future rows cannot alter previously transformed values.

### Problem 9.2.4: Order of operations

> [!abstract] Problem Statement
> Rows are $(1,2)$, $(3,4)$, $(2,1)$ and $(0,0)$. Compare population standardization followed by unit-length row normalization with the reverse order. Retain a zero row unchanged whenever row normalization encounters it. Derive the outputs, explain which properties survive each composition, and determine whether multiplying all original rows by the same positive scalar changes either final result.

---

# 9.3 Composable pipelines

If a final table is wrong, can you identify the first transformation that violated its contract?

## Small functions with explicit boundaries

> [!abstract] Definition: Pipeline invariant
> An invariant is a property required to hold at a specified stage, such as unique row keys, preservation of the input index, or a bound on a derived quantity.

A chain reads in execution order. `frame.pipe(f, arg)` means `f(frame, arg)`. It lets a named operation participate in the chain without turning every operation into a lambda. Use `assign` for local expressions and a function when a step has a policy to name, validate, reuse or test.

Aim for a transformation whose output depends only on its input frame and explicit parameters. Read files, fetch lookup data and write results at the boundary. Pass fitted parameters into the transformation instead of consulting global state or recomputing them per batch. A validation stage can raise an exception on failure and return the unchanged input on success.

Choose invariants according to what each step promises. A filter should preserve a specified subset of IDs. A row-preserving feature function should preserve all of them. An input frame can have a unique RangeIndex and still contain duplicate business keys. Test keys and indexes separately.

> [!note] Two useful behavioral tests
> A row-local function with fixed parameters should produce the same labeled result after a permutation and restoration of row order. It should also agree whether you transform the batch together or in independent pieces. A rank computed within the current batch has a different contract.

> [!example] Example: A testable duration pipeline
> Input rows have job IDs `b,a,c`, duration milliseconds $[2000,500,1000]$, and index $[9,2,5]$. Derive seconds and a flag for exceeding one second. Reject incomplete or repeated keys and missing, nonfinite or negative durations. Test original-row preservation, input immutability and independence of batch size.

**Solution:** Give validation its own function and keep the threshold an explicit argument. Test the output at the business boundary.

```python
import pandas as pd
import numpy as np

def validate(frame):
    if frame["job"].isna().any() or not frame["job"].is_unique:
        raise ValueError("Invalid job identity")
    ms = frame["ms"]
    if ms.isna().any() or not np.isfinite(ms).all() or ms.lt(0).any():
        raise ValueError("Invalid duration")
    return frame

def features(frame, threshold):
    return (frame.pipe(validate)
            .assign(seconds=lambda f: f["ms"] / 1000,
                    slow=lambda f: f["seconds"].gt(threshold)))

raw = pd.DataFrame({"job": list("bac"), "ms": [2000, 500, 1000]}, index=[9, 2, 5])
original = raw.copy(deep=True)
out = raw.pipe(features, threshold=1)
parts = [features(raw.iloc[:1], 1), features(raw.iloc[1:], 1)]
pd.testing.assert_frame_equal(out, pd.concat(parts))
pd.testing.assert_frame_equal(raw, original)
pd.testing.assert_series_equal(out["job"], raw["job"])
print(out["slow"].tolist())
```

The flags are true, false and false. A duration equal to the threshold is permitted. The feature values are row-local. Key validation still has a global requirement. Two individually valid partitions could contain the same job, so do not infer global uniqueness from successful chunk calls. $\blacksquare$

## Choose the execution unit and measure it

First decide what the function consumes. Can the task be expressed with a whole-array operation? Does it require one Python callback per scalar, per column, or per row? The convenience of a method chain does not tell you how much work occurs in Python.

| Interface | Unit of work | Typical use |
| --- | --- | --- |
| Arithmetic, comparisons and reductions | Arrays or blocks of values | Numeric elementwise logic and summaries |
| `Series.map` | Lookup or scalar callback | Codebooks and scalar transformations |
| `DataFrame.map` | Individual cells | A uniform scalar operation across fields |
| `DataFrame.apply(axis=0)` | One column per invocation by default | A custom column statistic |
| `DataFrame.apply(axis=1)` | One row per invocation by default | Logic needing multiple fields when no array operation fits |
| `itertuples(index=False, name=None)` | Positional row tuples | Explicit iteration for an external row-oriented interface |

By default, row-wise `apply` exposes Series objects and incurs Python dispatch. `raw=True` passes arrays instead, trading labels for positional assumptions and potential dtype coercion. `iterrows` also exposes a Series per row, whose dtype can differ from the original columns. Avoid writing back through an iterated row. Collect outputs with a defined ordering.

A vectorized-looking text operation may still invoke Python or allocate large temporary arrays. Profile the actual workload. Verify numerical values, missingness, index and dtype before timing. Construct representative input outside the timed function. Repeat runs, report the statistic and input size, and measure memory separately when intermediate arrays dominate.

> [!example] Example: Locating a row-wise bottleneck
> Construct $20{,}000$ rows with integer quantity equal to the row position modulo $7$ and unit price in cents equal to $100$ plus the position modulo $13$. Compute line cost with both a row callback and a column expression. Verify equality and measure each implementation over three single-call repetitions.

**Solution:** Keep construction and verification outside the timed region. Printing the first costs supplies a quick independent check of the formula.

```python
import pandas as pd
import numpy as np

from timeit import repeat

i = np.arange(20_000, dtype=np.int64)
lines = pd.DataFrame({"qty": i % 7, "cents": 100 + i % 13})

def callback():
    return lines.apply(lambda row: row["qty"] * row["cents"], axis=1)

def columns():
    return lines["qty"] * lines["cents"]

pd.testing.assert_series_equal(callback(), columns())
print(columns().head(4).tolist())
for method in (callback, columns):
    times = repeat(method, number=1, repeat=3)
    print(method.__name__, float(np.median(times)), "seconds")
```

The first four costs are $[0,101,204,309]$ cents. The callback visits rows individually while the column expression hands multiplication to the array implementation. Timing varies by machine and load. The comparison includes producing the output Series and excludes table construction. It makes no claim about peak memory or string workloads. $\blacksquare$

**Further reading** · [DataFrame.pipe](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pipe.html) · [Enhancing performance](https://pandas.pydata.org/docs/user_guide/enhancingperf.html)

## 9.3 Exercises

### Problem 9.3.1: A pipeline with a hidden dependency

> [!abstract] Problem Statement
> A function standardizes its input using the mean and population standard deviation of whatever rows arrive. The reference data are $[2,4,6,8]$ and the deployment batch is $[1,3,7,9]$. Compare transforming the deployment batch together and as two consecutive pairs. Redesign the interface to meet a fixed-reference contract. Test one-row batches, missing values, and accidental mutation of the reference data.

### Problem 9.3.2: Competing contracts

> [!abstract] Problem Statement
> A frame has IDs `[a,b,a,c]`, quantities $[3,1,4,0]$, and prices in cents $[50,50,40,20]$. The input contract requires globally unique IDs and nonnegative fields. A later step removes zero-quantity rows. Define named stages and checks for both requirements. Explain what must be checked globally when the input arrives in consecutive chunks of size two. Test one valid revision and two distinct invalid variants.

### Problem 9.3.3: Dtype fidelity under iteration

> [!abstract] Problem Statement
> Construct a frame with integer IDs $2^{53}+1$ and $2^{53}+3$ stored as signed $64$-bit integers and floating scores $0.25$ and $0.75$. Export pairs using row Series, unnamed row tuples and separate column access. Verify exact preservation of IDs against Python integers, investigate any differences, and write a test that rejects a corrupted export even if the displayed scores match.

### Problem 9.3.4: A performance claim under scrutiny

> [!abstract] Problem Statement
> A developer claims that a single transformation strategy is fastest for all workloads. Compare a column expression, a row-wise callback and explicit tuple iteration for a clipped line charge equal to quantity times price minus discount, bounded below by zero. Use deterministic tables of $100$, $10{,}000$ and $100{,}000$ rows, including missing discounts that must propagate. State your data generation and dtype choices, require identical labeled results, assess timing variability, and delimit exactly what the measurements justify.

---

# Skeleton Index

## 9.1 Column expressions

### Write the contract for a derived column

- Define row preservation, identity and order guarantees. Derive a rate with explicit units and domain.
- Explain alignment, evaluation order, and the difference between a callable and an already computed argument to assign.

**Example: Throughput without infinities**

- Four jobs have event counts $[9,0,4,2]$ and elapsed times in milliseconds $[1800000,900000,0,\mathrm{NA}]$. Preserve every job and derive duration in hours, an hourly event rate, and separate indicators for missing and zero exposure.

### Selection and conditional replacement

- Compare filtering, conditional retention, replacement, and dictionary lookup.
- Explain operator precedence, unknown conditions, and evaluation of alternative branches.

**Example: A triage rule**

- Requests have plan codes `[P,S,X,P]` and nullable elapsed milliseconds $[80,250,90,\mathrm{NA}]$. The thresholds are $100$ ms for `P` and $200$ ms for `S`. Retain a nullable breach flag, list all confirmed breaches, and list the unclassifiable requests separately.

### 9.1 Exercises

**Problem 9.1.1: Costs in incompatible units**

- A table contains run IDs `a,b,c,d`, CPU durations in milliseconds $[1500,500,0,\mathrm{NA}]$, billed wall durations in seconds $[1,2,0,8]$, and charges in cents $[3,1,0,4]$. Derive CPU seconds per wall second and currency units per CPU hour. Distinguish zero from unknown exposure, reconcile units, and explain whether a CPU-to-wall ratio above one must be an error when multiple cores can run concurrently.

**Problem 9.1.2: Overlapping rules**

- A package is blocked when weight exceeds $20$ kg, discounted by $10\%$ for a member, and surcharged $5$ currency units for a remote destination. A block overrides pricing and the surcharge follows the discount. Weights are $[21,10,12,\mathrm{NA}]$, base prices $[20,30,40,50]$, member flags `[True,True,False,False]` and remote flags `[False,True,True,True]`. Withhold prices when eligibility is unresolved. Produce a row-preserving result and test each precedence rule.

**Problem 9.1.3: Unseen codes**

- The lookup `{a: 1, b: 0, c: -1}` is applied to `[a,b,x,None,c,x]`. Preserve all rows and distinguish absent codes, unmapped codes and recognized neutral scores. Compare mapping and selective replacement for these data. Define a strict mode that rejects only genuinely unseen codes and returns their frequencies.

**Problem 9.1.4: A false equivalence**

- An analyst transforms a column `x` with nullable Boolean condition `p` by retaining `x` only when `p` is true and substituting $-1$ otherwise. Another first treats missing `p` as true and then performs the same operation. Characterize precisely when the outputs agree for every row, including missing `x`. Verify the characterization on all combinations of `p` with values $[-1,0,\mathrm{NA}]$ and show how a filter before replacement changes row identity.

## 9.2 Encoding and scaling

### A stable vocabulary

- Define fitted state and describe how to preserve it across datasets.
- Distinguish nominal and ordinal categories, storage codes and indicators. Explain reference-category ambiguity and unseen inputs.

**Example: Absent, unseen and missing are different**

- Training channels are `web, app, web`. A later batch contains `app, kiosk` and a missing value. Produce one indicator per known channel plus separate unknown and missing indicators. Reserve `OTHER` and `MISSING` for system use.

### Intervals and numerical scales

- Compare equal-width and quantile discretization. Specify boundary, tie, and deployment policies.
- Derive min–max, standard and robust scaling. Analyze constant features, extreme values and changes of range.
- Distinguish column scaling from vector normalization and handle degenerate inputs.

**Example: Fixed boundaries in a changing population**

- Reference values are $[0,2,4,6,8]$. Split them into two quantile bins and standardize using their population moments. Apply both transformations to $[-1,4,10]$ without extending the bins. Identify observations outside the fitted range.

### 9.2 Exercises

**Problem 9.2.1: A frozen schema**

- Training levels are `[gold,silver,bronze]` with that precedence, and training regions are `[east,west]` without order. A later batch contains pairs `(gold,west)`, `(platinum,east)`, `(None,north)`, `(silver,None)`. Design an encoding retaining the stated order without asserting equal distances between levels. Separate unknown from missing, fix output column order, and demonstrate stability when the batch is split into one-row inputs.

**Problem 9.2.2: Repeated quantile edges**

- Measurements are $[0,0,0,0,0,1,1,2,8,20]$. Request four quantile bins and compare the result with four equal-width intervals spanning $[0,20]$. Explain the status of every repeated value and apply your frozen schemes to $[-1,0,1,20,25]$. Decide whether four equally populated nonempty bins are feasible without assigning equal values differently.

**Problem 9.2.3: Vanishing spread**

- Training columns are $a=[3,3,3,3,3]$, $b=[0,0,0,0,50]$, and $c=[1,2,3,4,5]$. A future row is $(4,100,9)$. Calculate the parameters of all three column scales, identify every undefined transformation, and specify a policy that preserves evidence of unexpected values. Verify that adding future rows cannot alter previously transformed values.

**Problem 9.2.4: Order of operations**

- Rows are $(1,2)$, $(3,4)$, $(2,1)$ and $(0,0)$. Compare population standardization followed by unit-length row normalization with the reverse order. Retain a zero row unchanged whenever row normalization encounters it. Derive the outputs, explain which properties survive each composition, and determine whether multiplying all original rows by the same positive scalar changes either final result.

## 9.3 Composable pipelines

### Small functions with explicit boundaries

- Define pipeline invariants and design checks for filters and row-preserving transformations.
- Explain function composition with pipe, separation of side effects, and the scope of permutation and batch tests.

**Example: A testable duration pipeline**

- Input rows have job IDs `b,a,c`, duration milliseconds $[2000,500,1000]$, and index $[9,2,5]$. Derive seconds and a flag for exceeding one second. Reject incomplete or repeated keys and missing, nonfinite or negative durations. Test original-row preservation, input immutability and independence of batch size.

### Choose the execution unit and measure it

- Compare array expressions, scalar and frame mapping, axis-wise callbacks and row iteration.
- Design a fair benchmark and explain how Python dispatch, allocation and dtype conversions affect interpretation.

**Example: Locating a row-wise bottleneck**

- Construct $20{,}000$ rows with integer quantity equal to the row position modulo $7$ and unit price in cents equal to $100$ plus the position modulo $13$. Compute line cost with both a row callback and a column expression. Verify equality and measure each implementation over three single-call repetitions.

### 9.3 Exercises

**Problem 9.3.1: A pipeline with a hidden dependency**

- A function standardizes its input using the mean and population standard deviation of whatever rows arrive. The reference data are $[2,4,6,8]$ and the deployment batch is $[1,3,7,9]$. Compare transforming the deployment batch together and as two consecutive pairs. Redesign the interface to meet a fixed-reference contract. Test one-row batches, missing values, and accidental mutation of the reference data.

**Problem 9.3.2: Competing contracts**

- A frame has IDs `[a,b,a,c]`, quantities $[3,1,4,0]$, and prices in cents $[50,50,40,20]$. The input contract requires globally unique IDs and nonnegative fields. A later step removes zero-quantity rows. Define named stages and checks for both requirements. Explain what must be checked globally when the input arrives in consecutive chunks of size two. Test one valid revision and two distinct invalid variants.

**Problem 9.3.3: Dtype fidelity under iteration**

- Construct a frame with integer IDs $2^{53}+1$ and $2^{53}+3$ stored as signed $64$-bit integers and floating scores $0.25$ and $0.75$. Export pairs using row Series, unnamed row tuples and separate column access. Verify exact preservation of IDs against Python integers, investigate any differences, and write a test that rejects a corrupted export even if the displayed scores match.

**Problem 9.3.4: A performance claim under scrutiny**

- A developer claims that a single transformation strategy is fastest for all workloads. Compare a column expression, a row-wise callback and explicit tuple iteration for a clipped line charge equal to quantity times price minus discount, bounded below by zero. Use deterministic tables of $100$, $10{,}000$ and $100{,}000$ rows, including missing discounts that must propagate. State your data generation and dtype choices, require identical labeled results, assess timing variability, and delimit exactly what the measurements justify.
