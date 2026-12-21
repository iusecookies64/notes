Suppose a dashboard says that response time improved after a software release. Did the service become faster, or did a new logger stop recording slow requests? A cleaning decision can move the very quantity you are trying to estimate. This chapter keeps the original observations, a reason for each change, and enough counts to measure the consequences.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6.

# 8.1 Missingness

If two cells both appear blank, do they belong in the same denominator?

## What the missing marker means

> [!abstract] Definition: Missing measurement and structural absence
> A measurement is **missing** when it applies to an observation but its value is unavailable. A quantity is **structurally absent** when the question does not apply to that observation.

A parcel awaiting delivery has no recorded delivery time yet. A pickup order may never have a delivery time. Both can be encoded with the same marker. Recovering the distinction requires a field such as delivery mode or workflow state, or information from the provider. A zero-minute delivery would be a third, measured outcome.

| Input marker | Typical use | What to watch for |
| --- | --- | --- |
| `None` | Python absence, often in object data | Construction may convert it to a dtype-specific marker. |
| `np.nan` | Floating-point NaN | It compares unequal to itself. A computation can produce it too. |
| `pd.NaT` | Missing datetime or duration | Datetime arithmetic can propagate it. |
| `pd.NA` | Nullable pandas types such as `Int64` and `boolean` | Comparisons can themselves be unknown. |

Use `isna()` and `notna()` across types. An empty string, a string spelling `"NaN"`, infinity and zero are present in an already constructed Series unless an earlier parsing or cleaning rule changed them. A measurement audit therefore needs domain checks alongside null checks.

A nullable `Int64` column can represent missing counts without losing integer semantics. A NumPy integer array lacks an ordinary integer NaN. Constructing a Series from integers and `None` without a dtype can therefore yield floating-point values. Decide how you want comparisons to behave before creating a mask.

> [!example] Example: A misleading instrument health report
> A log has operating modes `[on, off, on, on, off, on]`, sensors `[a, a, a, b, b, b]`, and readings `[8, NA, NA, 0, NA, 4]`. Only an active sensor owes a reading. Report the blank fraction in the reading column and the failure rate per sensor among eligible observations.

**Solution:** Create an eligibility mask before counting failures. An average of Boolean failure flags estimates a fraction only when its rows represent the intended population.

```python
import pandas as pd
import numpy as np

log = pd.DataFrame({
    "mode": ["on", "off", "on", "on", "off", "on"],
    "sensor": list("aaabbb"),
    "reading": pd.array([8, None, None, 0, None, 4], dtype="Int64")
})
absent = log["reading"].isna()
eligible = log["mode"].eq("on")
audit = log.assign(failed=absent).loc[eligible]
print(absent.mean(), audit["failed"].mean())
print(audit.groupby("sensor")["failed"].mean().to_dict())
```

Half the rows are blank. Of the four expected readings only one is missing, giving $25\%$ overall. Sensor `a` missed one of two, sensor `b` neither. A sensor that was always off would have no eligible rate and would disappear from this grouped output. Preserve the inventory separately if such sensors must appear. $\blacksquare$

## Unknown truth and incomplete totals

A missing comparison on a nullable dtype can produce `pd.NA`. The Boolean operators `&`, `|` and inversion then use three-valued logic. Ask whether the known input already settles the result.

| Known input | AND with unknown | OR with unknown |
| --- | --- | --- |
| True | Unknown | True |
| False | False | Unknown |

Inverting an unknown leaves it unknown. Python cannot use `bool(pd.NA)` to choose a branch. A nullable Boolean mask used for pandas selection treats unknown entries as unselected. Record an explicit third group with `mask.isna()` if those records need investigation. A comparison on a float NaN can instead produce an ordinary false value. That may erase the distinction before you inspect the mask.

Arithmetic normally propagates missing operands. Reductions such as `mean()` and `sum()` usually skip them. For a partially observed total, skipping missing values computes a **subtotal**. With no observations, the default sum can return the additive identity, $0$. Use `min_count=1` to require evidence, `min_count` equal to an expected count when completeness is required, or `skipna=False` to propagate a recorded gap. Missing rows absent from the table require a separate completeness check.

> [!example] Example: An approval queue with unknowns
> Order values in cents are $[30,70,\mathrm{NA},\mathrm{NA}]$. Identity verification flags are true, unknown, false and true respectively. An order is approved when its value is at most $50$ cents and verification is true. Classify all four, then compare the available subtotal and the required complete total.

**Solution:** Preserve unknowns through the conjunction. Compute the sum under two different contracts.

```python
import pandas as pd
import numpy as np

amount = pd.Series([30, 70, None, None], dtype="Int64")
verified = pd.Series([True, None, False, True], dtype="boolean")
decision = amount.le(50) & verified
print(decision.tolist())
print(amount.sum(min_count=1), amount.sum(min_count=len(amount)))
print(amount.iloc[2:].sum(), amount.iloc[2:].sum(min_count=1))
```

The decisions are true, false, false, and unknown. The second order exceeds the threshold regardless of verification. The third cannot pass verification at any price. The known subtotal is $100$ cents and the complete total is unknown. Over the two entirely missing amounts a default sum yields $0$, whereas requiring one observation yields an unknown. $\blacksquare$

**Further reading** · [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

## 8.1 Exercises

### Problem 8.1.1: Warranty claims

> [!abstract] Problem Statement
> Eight purchases have plans `[Y,N,Y,Y,N,Y,Y,N]`, providers `[a,a,b,b,b,a,a,b]` and claim counts `[0,NA,NA,2,NA,1,NA,0]`. Only covered purchases owe a count. Produce a provider audit of coverage, absent expected fields, and unexpected present fields. Define and calculate two different missingness rates and explain which decision each supports.

### Problem 8.1.2: Two storage choices

> [!abstract] Problem Statement
> Represent the sequence $[2,\mathrm{NA},8]$ as both NumPy-backed `float64` and nullable `Int64` Series. Compare the predicates “below five” and its logical complement. For each representation track the row IDs selected by both predicates. Construct a representation-independent classification with three disjoint outputs and verify full coverage.

### Problem 8.1.3: Operational logic

> [!abstract] Problem Statement
> Access is granted when a valid token and an active subscription are present, or an emergency override is true. Each of the three input flags may independently be true, false or unknown. Enumerate all inputs, justify every decision under incomplete information, and calculate the number requiring manual review. Test whether replacing all unknown inputs by false before evaluation preserves those review decisions.

### Problem 8.1.4: A total that never arrived

> [!abstract] Problem Statement
> Three stations owe four daily production records each. Station A reports $[2,0,3,1]$, station B reports $[4,\mathrm{NA},2]$ for the first three days, and station C supplies no rows. For every station report row coverage, measured coverage, observed subtotal, and complete total. Construct a second input where a duplicate disguises an absent day, and ensure your audit detects it.

---

# 8.2 Repairing values

Can a parser recover a measurement without concealing the evidence that its source was malformed?

## Standardize spelling before deciding meaning

Keep three representations where the distinction matters. The **raw** field reproduces supplied text. A **normalized** field applies documented equivalences such as case folding and whitespace cleanup. A **canonical** field belongs to the vocabulary accepted by the analysis.

Use `astype("string")` to request nullable strings before applying the `str` accessor. `str.strip()` removes edge whitespace. `str.replace(r"\s+", " ", regex=True)` also collapses internal runs. `str.casefold()` is designed for caseless matching. Unicode NFC brings canonically equivalent spellings together. NFKC additionally folds compatibility variants such as full-width digits. That stronger equivalence can change meaningful symbols in an identifier.

> [!warning] A many-to-one transformation needs review
> Compare the distinct raw spellings that land on each canonical key. A normalization suitable for a product description may collapse two valid case-sensitive account names. A dictionary of aliases is a data decision whose version should accompany the cleaned data.

A failed lookup in `map` yields a missing result. Test whether the original value was present before labeling a failure as an unknown category. Blank text may need its own category in an audit.

> [!example] Example: A vocabulary with a collision
> The permitted tiers are `basic` and `pro`. The source contains `" PRO "`, `"ＰＲＯ"`, `"Entry  level"`, `"trial"`, and a missing value. The owner permits compatibility normalization and maps `entry level` to `basic`. Return the canonical tiers, unknown spellings, and counts of distinct raw spellings per matched tier.

**Solution:** Use normalization for surface differences and a separate map for business equivalence. Restrict the collision count to successful matches.

```python
import pandas as pd
import numpy as np

raw = pd.Series([" PRO ", "ＰＲＯ", "Entry  level", "trial", None],
                dtype="string")
norm = (raw.str.normalize("NFKC").str.strip()
        .str.replace(r"\s+", " ", regex=True).str.casefold())
tier = norm.map({"basic": "basic", "entry level": "basic", "pro": "pro"})
unknown = raw.notna() & tier.isna()
print(tier.fillna("?").tolist(), raw[unknown].tolist())
print(raw.groupby(tier).nunique().to_dict())
```

The display becomes `[pro, pro, basic, ?, ?]`. Only `trial` is unknown. There are two raw spellings for `pro` and one for `basic`. The display placeholder is temporary because it conceals two different states. $\blacksquare$

## A grammar for numeric text

Removing every character except digits can turn a negative quantity into a positive one or combine two separate readings. Write down what a complete valid field looks like. Match the entire field with `str.fullmatch` or anchored capture groups in `str.extract`. A named group such as `(?P<unit>...)` produces a named output column.

Separate four tests. Did the text conform to the grammar? Does the unit exist in the conversion table? Can the numeric part be represented as a finite value? Is the converted measurement physically plausible? These checks let a producer distinguish a new unit from a broken number.

`pd.to_numeric(errors="coerce")` is useful when failed records stay visible in an audit. Preserve a mask of present inputs whose conversions failed. For money, specify exact decimal or integral minor-unit rules. For physical quantities, record the canonical unit and the precision appropriate to the instrument.

> [!example] Example: Mixed latency units
> Accept nonnegative durations written as signed or unsigned decimal numbers with at least one digit before any decimal point and a unit `ms` or `s`. Allow surrounding spaces. Parse `"40 ms"`, `"0.25s"`, `"3m"`, `"-2ms"`, `"1s late"`, and a missing field. Return milliseconds and one status per input.

**Solution:** Capture a general alphabetic unit to distinguish an unrecognized unit from malformed syntax. Assign a status in increasing order of precedence.

```python
import pandas as pd
import numpy as np

source = pd.Series(["40 ms", "0.25s", "3m", "-2ms", "1s late", None],
                   dtype="string")
parts = source.str.strip().str.extract(
    r"\A(?P<number>[+-]?[0-9]+(?:\.[0-9]+)?)\s*(?P<unit>[A-Za-z]+)\Z"
)
number = pd.to_numeric(parts["number"], errors="coerce").astype("Float64")
scale = parts["unit"].map({"ms": 1, "s": 1000})
ms = number * scale
status = pd.Series("ok", index=source.index, dtype="string")
status.loc[ms.lt(0)] = "negative"
status.loc[np.isfinite(ms.fillna(np.inf)).eq(False)] = "invalid number"
status.loc[scale.isna()] = "unit"
status.loc[parts["number"].isna()] = "syntax"
status.loc[source.isna()] = "missing"
audit = pd.DataFrame({"raw": source, "status": status,
                      "ms": ms.where(status.eq("ok"))})
print(audit["status"].tolist(), audit["ms"].dropna().tolist())
```

The statuses in source order are `ok, ok, unit, negative, syntax, missing`. The surviving values are $40$ and $250$ ms. The conversion rule multiplies seconds by $1000$. A negative value was syntactically legal and failed the later physical constraint. $\blacksquare$

**Further reading** · [Series.str.extract](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.extract.html) · [Missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

## 8.2 Exercises

### Problem 8.2.1: Identity versus spelling

> [!abstract] Problem Statement
> A source provides `"AB"`, `"ＡＢ"`, `"ab"`, `"A B"`, `"A  B"`, `"é"`, and the two-code-point text `"e\u0301"`. Treat the last entry as a decomposed accented character. Compare equivalence classes after NFC, NFKC, case folding and whitespace normalization. Design separate policies for case-sensitive usernames and human-entered display categories. Report every merge in each policy.

### Problem 8.2.2: Amounts with local conventions

> [!abstract] Problem Statement
> A supplier sends prices `"1,234.50"`, `"1.234,50"`, `"12,34"`, `"1,234"`, `"-0.15"`, and `""` with locale tags `US, DE, US, unknown, US, DE` respectively. US and DE use opposite thousands and decimal marks. Permit zero or two fractional digits and reject unverified locales. Return exact signed cents and reason codes. Explain how the policy avoids guessing ambiguous amounts.

### Problem 8.2.3: Concentration measurements

> [!abstract] Problem Statement
> An assay system accepts decimal concentrations from $0$ to $10$ mg/L inclusive in `mg/L` or `ug/L`, where $1000$ ug/L equals $1$ mg/L. Inputs are `"8mg/L"`, `"250 ug/L"`, `"0"`, `"12mg/L"`, `"2.4.5 mg/L"`, `"<1ug/L"`, `"5mg/mL"` and null. Define a grammar, retain censored observations as distinct from syntax errors, and deliver a complete audit table with canonical values where possible.

### Problem 8.2.4: A versioned dictionary

> [!abstract] Problem Statement
> Source IDs $1$ through $7$ carry region strings `["N"," n ","North","NE","N.E.","",None]`. Version one accepts `n` and `north` as `North`. Version two adds `ne` and `n.e.` as `North East`. Both ignore surrounding spaces and case. Produce an auditable migration, quantify changed assignments and newly usable rows, and state and test an idempotence requirement for the second version when canonical labels are entered again.

---

# 8.3 Duplicates, anomalies, and imputation

What evidence justifies deleting a row, replacing a value, or leaving a conspicuous measurement alone?

## Resolving competing records

> [!abstract] Definition: Duplicate relative to a key
> Two rows collide when their selected key fields agree. Whether they describe a replay, competing versions, or legitimate repeated observations depends on the meaning of that key.

`duplicated(subset=key, keep=False)` marks every row in a collision. `drop_duplicates` compares data columns, ignoring the index. Its `first` and `last` choices refer to current order. A shuffled file therefore needs an explicit ranking rule. Quarantine incomplete keys before grouping or deduplicating. Two unknown identities need not be the same person.

Start with exact replay detection, then inspect differing payloads at one key. Rank records using a trusted revision, event time or correction authority. If the top-ranked records disagree and the source provides no further rule, report a conflict. An arbitrary tie-breaker can make an outcome reproducible without making it correct.

> [!example] Example: Corrections that arrive out of order
> Records `(event, revision, quantity)` arrive as `(a,2,9)`, `(b,1,4)`, `(a,1,6)`, `(a,2,9)`, `(b,1,5)`, `(c,1,4)`. The highest revision wins unless it contains conflicting quantities. Count exact replays and report accepted and quarantined events.

**Solution:** Preserve distinct payloads at the highest revision before deciding whether that revision is usable.

```python
import pandas as pd
import numpy as np

events = pd.DataFrame([("a", 2, 9), ("b", 1, 4), ("a", 1, 6),
                       ("a", 2, 9), ("b", 1, 5), ("c", 1, 4)],
                      columns=["event", "rev", "qty"])
distinct = events.drop_duplicates()
latest = distinct.groupby("event")["rev"].transform("max")
top = distinct.loc[distinct["rev"].eq(latest)]
dispute = top.duplicated("event", keep=False)
print(len(events) - len(distinct), top.loc[dispute, "event"].unique().tolist())
print(top.loc[dispute.eq(False)].set_index("event")["qty"].to_dict())
```

One exact replay disappears. Event `b` has incompatible claims at its winning revision. Events `a` and `c` contribute $9$ and $4$. Equal quantities across unrelated events were never grounds for deletion. $\blacksquare$

## Outliers and the cost of filling gaps

An unusual value can be evidence of a unit error, an instrument fault, a rare event, or a distinct population. A familiar flagging rule uses the interquartile range. For lower and upper quartiles $Q_1,Q_3$ define

$$
\begin{aligned}
I &= Q_3-Q_1 \\
L &= Q_1-1.5I \\
U &= Q_3+1.5I .
\end{aligned}
$$

Investigate observations outside $[L,U]$. The rule describes a sample distribution. It says nothing about a sensor's physical limits. With many ties the spread $I$ can vanish. In a skewed process, genuine extremes can be precisely what the analysis needs.

| Action | Assumption to examine |
| --- | --- |
| Drop incomplete rows with `dropna(subset=...)` | Remaining observations still represent the target population. |
| Fill a constant or a median with `fillna` | A common replacement is appropriate despite reduced variation. |
| Carry a value forward with `ffill(limit=...)` | The last measurement stays relevant over the permitted gap. |
| Use `bfill` or interpolate | The future endpoint is available at the time of use. |
| Keep a flag alongside a replacement | Downstream consumers should distinguish inferred values from observed ones. |

Linear interpolation treats successive positions as equally spaced by default. On a sorted numerical index use `method="index"` for actual spacing. On a DatetimeIndex use `method="time"`. For endpoints $(t_a,x_a)$ and $(t_b,x_b)$ with $t_a<t<t_b$, the interpolant is

$$
\widehat{x}(t)=x_a+\frac{t-t_a}{t_b-t_a}(x_b-x_a).
$$

Interpolate within a single entity after resolving duplicate times. Restrict extrapolation with `limit_area="inside"`. A limit on rows does not directly bound elapsed time. Estimate any learned fill values and outlier thresholds on the training partition only. A historical reconstruction may use the next endpoint. A live prediction cannot use a measurement it has yet to receive.

> [!example] Example: The cost of smoothing a short trace
> A sensor records $[0,\mathrm{NA},12,30]$ volts at elapsed hours $[0,1,4,5]$. Compare available-case, median-filled and elapsed-time interpolated means. Preserve a flag for the gap and determine which values were actually available at hour $1$.

**Solution:** Put elapsed hours on the index so that interpolation uses the measurement times. Keep the observed fraction separate from the fraction with a usable value after filling.

```python
import pandas as pd
import numpy as np

trace = pd.Series([0., np.nan, 12., 30.], index=[0, 1, 4, 5])
gap = trace.isna()
median_fill = trace.fillna(trace.median())
linear = trace.interpolate(method="index", limit_area="inside")
print(gap.tolist(), trace.notna().mean(), linear.notna().mean())
print(trace.mean(), median_fill.mean(), linear.mean(), linear.loc[1])
```

The observed coverage is $3/4$. Filling raises usable coverage to $1$ while the gap flag remains true at hour $1$. The means are $14$, $13.5$ and $11.25$ volts. Interpolation gives $3$ volts because one quarter of the interval has elapsed. At hour $1$ only the initial reading of $0$ was known. Neither the full-trace median nor the interpolated value was available then. These are arithmetic means over readings with no elapsed-time weighting. $\blacksquare$

**Further reading** · [Removing duplicate rows](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html) · [Series.interpolate](https://pandas.pydata.org/docs/reference/api/pandas.Series.interpolate.html)

## 8.3 Exercises

### Problem 8.3.1: One event, multiple claims

> [!abstract] Problem Statement
> Rows `(id,rev,value)` are `(u,1,3)`, `(u,1,8)`, `(u,2,4)`, `(v,3,7)`, `(v,3,6)`, `(w,1,5)`, `(w,1,5)`, `(NA,1,9)`. The highest revision is authoritative if unanimous. Store one decision per input row, output uncontested winners, and prove that shuffling cannot change their values. Specify whether each diagnostic count is by row or by event.

### Problem 8.3.2: The nearly constant process

> [!abstract] Problem Statement
> Batch A has values $[5,5,5,5,5,5,6,50]$ and batch B has $[40,41,42,43,44,45,46,47]$. Values in $[0,60]$ are physically possible. Apply quartile fences with linear quantiles separately and jointly. Identify disagreements, calculate the impact of deletion on both batch means, and defend a policy for a study of rare peaks.

### Problem 8.3.3: Irregular histories

> [!abstract] Problem Statement
> At hours $[0,1,7,9,10]$ two independent instruments report $[1,\mathrm{NA},8,\mathrm{NA},9]$ and $[\mathrm{NA},4,\mathrm{NA},10,\mathrm{NA}]$. Build a retrospective history allowing interpolation only between observations separated by at most six hours. Build a real-time history allowing observations at most two hours old. Preserve provenance and compare coverage by instrument.

### Problem 8.3.4: A sign reversal after cleaning

> [!abstract] Problem Statement
> Construct two groups of six observations each, with complete nonnegative integer values bounded by $20$. Hide exactly two values per group so that the ordering of the groups by observed mean is the reverse of the complete-data ordering. Compare complete-case analysis, filling by group medians, and filling by a pooled median. Derive the tightest possible bounds on the complete mean difference using only the visible records, the group sizes and the stated range.

---

# Skeleton Index

## 8.1 Missingness

### What the missing marker means

- Define structural absence and missing measurement. Explain how each affects eligibility.
- Compare pandas and Python missing markers, detection, representation, and the limits of a null check.

**Example: A misleading instrument health report**

- A log has operating modes `[on, off, on, on, off, on]`, sensors `[a, a, a, b, b, b]`, and readings `[8, NA, NA, 0, NA, 4]`. Only an active sensor owes a reading. Report the blank fraction in the reading column and the failure rate per sensor among eligible observations.

### Unknown truth and incomplete totals

- Reconstruct three-valued Boolean operations and discuss selection semantics across dtypes.
- Contrast arithmetic propagation with reduction defaults. Define meaningful policies for partial, empty and absent records.

**Example: An approval queue with unknowns**

- Order values in cents are $[30,70,\mathrm{NA},\mathrm{NA}]$. Identity verification flags are true, unknown, false and true respectively. An order is approved when its value is at most $50$ cents and verification is true. Classify all four, then compare the available subtotal and the required complete total.

### 8.1 Exercises

**Problem 8.1.1: Warranty claims**

- Eight purchases have plans `[Y,N,Y,Y,N,Y,Y,N]`, providers `[a,a,b,b,b,a,a,b]` and claim counts `[0,NA,NA,2,NA,1,NA,0]`. Only covered purchases owe a count. Produce a provider audit of coverage, absent expected fields, and unexpected present fields. Define and calculate two different missingness rates and explain which decision each supports.

**Problem 8.1.2: Two storage choices**

- Represent the sequence $[2,\mathrm{NA},8]$ as both NumPy-backed `float64` and nullable `Int64` Series. Compare the predicates “below five” and its logical complement. For each representation track the row IDs selected by both predicates. Construct a representation-independent classification with three disjoint outputs and verify full coverage.

**Problem 8.1.3: Operational logic**

- Access is granted when a valid token and an active subscription are present, or an emergency override is true. Each of the three input flags may independently be true, false or unknown. Enumerate all inputs, justify every decision under incomplete information, and calculate the number requiring manual review. Test whether replacing all unknown inputs by false before evaluation preserves those review decisions.

**Problem 8.1.4: A total that never arrived**

- Three stations owe four daily production records each. Station A reports $[2,0,3,1]$, station B reports $[4,\mathrm{NA},2]$ for the first three days, and station C supplies no rows. For every station report row coverage, measured coverage, observed subtotal, and complete total. Construct a second input where a duplicate disguises an absent day, and ensure your audit detects it.

## 8.2 Repairing values

### Standardize spelling before deciding meaning

- Distinguish raw, normalized, and canonical representations. Compare Unicode, whitespace, and case policies.
- Design a collision audit for category mappings and distinguish different causes of missing output.

**Example: A vocabulary with a collision**

- The permitted tiers are `basic` and `pro`. The source contains `" PRO "`, `"ＰＲＯ"`, `"Entry  level"`, `"trial"`, and a missing value. The owner permits compatibility normalization and maps `entry level` to `basic`. Return the canonical tiers, unknown spellings, and counts of distinct raw spellings per matched tier.

### A grammar for numeric text

- Specify a measurement grammar and explain how capture groups, conversion, and domain validation interact.
- Explain how to preserve evidence and count conversion failures without counting original gaps as parse errors.

**Example: Mixed latency units**

- Accept nonnegative durations written as signed or unsigned decimal numbers with at least one digit before any decimal point and a unit `ms` or `s`. Allow surrounding spaces. Parse `"40 ms"`, `"0.25s"`, `"3m"`, `"-2ms"`, `"1s late"`, and a missing field. Return milliseconds and one status per input.

### 8.2 Exercises

**Problem 8.2.1: Identity versus spelling**

- A source provides `"AB"`, `"ＡＢ"`, `"ab"`, `"A B"`, `"A  B"`, `"é"`, and the two-code-point text `"e\u0301"`. Treat the last entry as a decomposed accented character. Compare equivalence classes after NFC, NFKC, case folding and whitespace normalization. Design separate policies for case-sensitive usernames and human-entered display categories. Report every merge in each policy.

**Problem 8.2.2: Amounts with local conventions**

- A supplier sends prices `"1,234.50"`, `"1.234,50"`, `"12,34"`, `"1,234"`, `"-0.15"`, and `""` with locale tags `US, DE, US, unknown, US, DE` respectively. US and DE use opposite thousands and decimal marks. Permit zero or two fractional digits and reject unverified locales. Return exact signed cents and reason codes. Explain how the policy avoids guessing ambiguous amounts.

**Problem 8.2.3: Concentration measurements**

- An assay system accepts decimal concentrations from $0$ to $10$ mg/L inclusive in `mg/L` or `ug/L`, where $1000$ ug/L equals $1$ mg/L. Inputs are `"8mg/L"`, `"250 ug/L"`, `"0"`, `"12mg/L"`, `"2.4.5 mg/L"`, `"<1ug/L"`, `"5mg/mL"` and null. Define a grammar, retain censored observations as distinct from syntax errors, and deliver a complete audit table with canonical values where possible.

**Problem 8.2.4: A versioned dictionary**

- Source IDs $1$ through $7$ carry region strings `["N"," n ","North","NE","N.E.","",None]`. Version one accepts `n` and `north` as `North`. Version two adds `ne` and `n.e.` as `North East`. Both ignore surrounding spaces and case. Produce an auditable migration, quantify changed assignments and newly usable rows, and state and test an idempotence requirement for the second version when canonical labels are entered again.

## 8.3 Duplicates, anomalies, and imputation

### Resolving competing records

- Distinguish an exact replay, a correction, and a repeated measurement.
- Design a deterministic collision policy, including incomplete identity and unresolved precedence.

**Example: Corrections that arrive out of order**

- Records `(event, revision, quantity)` arrive as `(a,2,9)`, `(b,1,4)`, `(a,1,6)`, `(a,2,9)`, `(b,1,5)`, `(c,1,4)`. The highest revision wins unless it contains conflicting quantities. Count exact replays and report accepted and quarantined events.

### Outliers and the cost of filling gaps

- Derive a quartile-based diagnostic and state its limitations.
- Compare deletion, filling, propagation, and interpolation. Derive linear interpolation on an irregular axis.
- Specify a before-and-after audit and distinguish historical reconstruction from prediction-time availability.

**Example: The cost of smoothing a short trace**

- A sensor records $[0,\mathrm{NA},12,30]$ volts at elapsed hours $[0,1,4,5]$. Compare available-case, median-filled and elapsed-time interpolated means. Preserve a flag for the gap and determine which values were actually available at hour $1$.

### 8.3 Exercises

**Problem 8.3.1: One event, multiple claims**

- Rows `(id,rev,value)` are `(u,1,3)`, `(u,1,8)`, `(u,2,4)`, `(v,3,7)`, `(v,3,6)`, `(w,1,5)`, `(w,1,5)`, `(NA,1,9)`. The highest revision is authoritative if unanimous. Store one decision per input row, output uncontested winners, and prove that shuffling cannot change their values. Specify whether each diagnostic count is by row or by event.

**Problem 8.3.2: The nearly constant process**

- Batch A has values $[5,5,5,5,5,5,6,50]$ and batch B has $[40,41,42,43,44,45,46,47]$. Values in $[0,60]$ are physically possible. Apply quartile fences with linear quantiles separately and jointly. Identify disagreements, calculate the impact of deletion on both batch means, and defend a policy for a study of rare peaks.

**Problem 8.3.3: Irregular histories**

- At hours $[0,1,7,9,10]$ two independent instruments report $[1,\mathrm{NA},8,\mathrm{NA},9]$ and $[\mathrm{NA},4,\mathrm{NA},10,\mathrm{NA}]$. Build a retrospective history allowing interpolation only between observations separated by at most six hours. Build a real-time history allowing observations at most two hours old. Preserve provenance and compare coverage by instrument.

**Problem 8.3.4: A sign reversal after cleaning**

- Construct two groups of six observations each, with complete nonnegative integer values bounded by $20$. Hide exactly two values per group so that the ordering of the groups by observed mean is the reverse of the complete-data ordering. Compare complete-case analysis, filling by group medians, and filling by a pooled median. Derive the tightest possible bounds on the complete mean difference using only the visible records, the group sizes and the stated range.
