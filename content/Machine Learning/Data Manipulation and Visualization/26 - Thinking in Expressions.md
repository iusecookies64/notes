# 26.1 Tables and schemas

What changes when you leave pandas for Polars? Start with a question you can ask of any transformation. Which observation does each output row represent, and what evidence survives to identify it?

*Code environment for this chapter — Polars 2.2.0. Each worked example runs independently.*

## Columns and row identity

> [!abstract] Definition: Series, DataFrame, and schema
> A Polars Series is a named, one-dimensional sequence of one data type. A DataFrame holds equal-length columns with distinct names. Its schema lists column names and types in column order.

Build a Series with `pl.Series("qty", [2, 3], dtype=pl.Int64)`. A dictionary of sequences gives one column per key. For records supplied as sequences of tuples, set `orient="row"` and state the schema so a square input cannot be misinterpreted. Check `df.schema`, `df.columns`, `df.dtypes`, `df.height`, and `df.width` before deriving values. An empty typed table can still communicate the expected schema.

Polars has no implicit pandas-style alignment by row labels. Pairing equal-length Series uses position. If two extracts order the same entities differently, a positional addition can give a plausible answer for the wrong people. Keep keys as explicit columns, verify uniqueness at the intended grain, and join when association depends on identity.

`df.with_row_index("source_row")` adds an ordinary positional identifier for that stage of processing. Assign it before filtering if you need the source positions. A reordered file can give different row numbers on the next run. For persistent identity, retain a stable business key or a source identifier together with an immutable record location. See [Polars data types and structures](https://docs.pola.rs/user-guide/concepts/data-types-and-structures/).

## Type conversion and missing data

A construction schema controls how values enter the frame. For a messy text source it may be safer to preserve text first. Applying `pl.col("raw").cast(pl.Int64)` creates an expression describing a strict conversion. Evaluate it inside `with_columns` to retain the source field. A conversion failure raises an error in strict mode. With `strict=False` an invalid cast can produce a null, which should be audited against the original value.

> [!warning] Conversion success is only the first check
> A floating value can convert to an integer by discarding its fractional part. A numeric code can lose leading zeros. Enforce integral values, ranges, and textual identity as separate domain rules. See [Polars casting](https://docs.pola.rs/user-guide/expressions/casting/).

A null is a missing entry in the validity information of a column. NaN is a floating-point value. `null_count` and `is_null` detect the former. `is_nan` tests floating values for the latter. `fill_null` and `fill_nan` act on different populations. Numeric means normally ignore nulls, while a NaN can propagate. An infinity is a third case. Require `is_finite` when only finite quantities qualify and decide separately how to handle a null predicate.

Retain separate flags for source absence, parsing failure, and domain failure. If all are converted to the same null before recording why, later audits cannot reconstruct the original distinction. The [Polars missing-data guide](https://docs.pola.rs/user-guide/expressions/missing-data/) describes the underlying representation.

> [!example] Example: Tracing a conversion failure
> An import contains queue IDs `["001", "008", "015", "023"]` and text delays `["12", None, "late", "NaN"]` in milliseconds. Retain the IDs and source positions. Distinguish source absence, failed conversion, and a parsed NaN. Compute the mean of finite entries.

**Solution:** Keep the raw text while parsing a second column. A failed conversion requires both a present source and a null result. Test NaNs on the parsed floating column.

```python
import polars as pl

d = pl.DataFrame({"queue": ["001", "008", "015", "023"],
                  "raw": ["12", None, "late", "NaN"]},
                 schema={"queue": pl.String, "raw": pl.String})
d = d.with_row_index("row").with_columns(ms=pl.col("raw").cast(pl.Float64, strict=False))
x = pl.col("ms")
d = d.with_columns(absent=pl.col("raw").is_null(),
                   failed=pl.col("raw").is_not_null() & x.is_null(),
                   nan=x.is_nan().fill_null(False))
print(d.select("row", "absent", "failed", "nan").rows())
print(d.filter(x.is_finite()).select(x.mean()).item())
```

Source row $1$ is absent, row $2$ fails conversion, and row $3$ contains a parsed NaN. Only row $0$ contributes, giving $12$ ms. A report based solely on the mean would hide the loss of three quarters of the input. $\blacksquare$

## 26.1 Exercises

### Problem 26.1.1: Typed intake

> [!abstract] Problem Statement
> Create a Polars table from row records `[("004", 2, 1.5), ("017", None, 2.0)]` for site code, visit count, and duration in hours. State the intended schema, construct an empty compatible table, and design independent checks for site-code width, integer count validity, and nonnegative finite duration.

### Problem 26.1.2: Positional hazard

> [!abstract] Problem Statement
> One extract lists customer keys `["a","b","c"]` with costs $[7,2,8]$. A second lists `["c","a","b"]` with credits $[1,5,2]$. Compute both positional and identity-correct net costs. Explain why a check of the overall total can fail to detect incorrect pairing, and state the necessary assumptions on keys.

### Problem 26.1.3: Parsing ledger

> [!abstract] Problem Statement
> A source field contains `["2", "0", "-4", "2.5", None, "NaN", "inf", "x"]`. A valid count is a finite nonnegative integer. Design an audit table that preserves the raw field and assigns one primary reason to every rejected entry. Specify how strict conversion, permissive conversion, and domain checks differ.

### Problem 26.1.4: Persistent identity

> [!abstract] Problem Statement
> Two daily files each contain $500$ readings with local row positions beginning at zero. Files can be revised, reordered, or redelivered. Design identifiers supporting both exact provenance and comparison of the same physical measurement across versions. Give a counterexample in which indexing rows after filtering defeats reconciliation.

---

# 26.2 Expressions and contexts

What does `pl.col("price").mean()` return? Without a table it describes a calculation. Inside a context it can produce one number for the table, one repeated column, or one number for each group.

## Building an expression

> [!abstract] Definition: Expression and context
> A Polars expression is a description of a computation over columns. A context supplies input columns, determines the rows on which it operates, and specifies how the results enter the output.

`pl.col("price")` refers to a column by name. `pl.lit(2)` supplies a scalar literal. In arithmetic, `pl.col("price") * 2` uses the same scalar value across the column. In contexts that interpret strings as column references, `pl.lit("paid")` unambiguously requests text data.

Construct Boolean expressions using parenthesized comparisons joined by `&`, `|`, and `~`. A Python `if` tries to decide immediately, while an expression needs data before any row's truth value is known. Use `.alias("net")` or a named argument such as `net=...` to name output explicitly. Many expressions inherit the first input column's name. Two unnamed calculations from the same column can therefore collide.

A selector can expand one expression into several. For instance, with `import polars.selectors as cs`, `df.select(cs.numeric().mean().name.suffix("_mean"))` asks for a mean for each numeric column. `pl.col("a", "b")` names a specific set and `pl.all()` selects every column. Numeric identifiers can satisfy type selectors while lacking a meaningful arithmetic interpretation. Check the expanded names when the source schema evolves.

## Predicting height

Write $n$ for input height and $g$ for the number of distinct groups. A row expression such as `pl.col("x") * 2` produces one value per input. A reduction such as `pl.col("x").mean()` produces a scalar within the current context.

| Context | What it does with a result |
| --- | --- |
| `select` | Keeps requested outputs. All-scalar selections normally have one row. Scalars broadcast alongside row expressions. |
| `with_columns` | Keeps the table height and existing fields. Adds or replaces named columns and broadcasts scalars. |
| `filter` | Keeps the original columns for rows where the predicate is true. False and null predicates discard rows. |
| `group_by(...).agg` | Produces a row per group. Scalar reductions give scalar cells. Unreduced values can become lists. |

Thus $g$ is the outer height of an ordinary grouped summary even when list cells contain many values. In `select`, an expression such as `unique` can change length. Selected nonscalar expressions must agree on output height. In `with_columns` a length-changing result generally violates the height contract. See [Polars expressions and contexts](https://docs.pola.rs/user-guide/concepts/expressions-and-contexts/).

Use `pl.len()` for row counts and `pl.col("x").count()` for non-null counts. Their difference measures missingness in that field. Define a missing predicate policy explicitly. For example, `(pl.col("x") > 0).fill_null(True)` preserves unknown values for later review.

> [!example] Example: One expression, four interpretations
> A table has teams `["A","B","A","B"]` and scores $[2,10,6,14]$. Define the deviation from the current mean once. Use it to select deviations, retain them alongside the source, filter above-average scores, and report deviations within each team.

**Solution:** The overall mean is $8$. Team means are $4$ and $12$. A reference to the mean inside an expression is evaluated on whichever population the context supplies.

```python
import polars as pl

d = pl.DataFrame({"team": ["A", "B", "A", "B"], "score": [2, 10, 6, 14]})
s = pl.col("score")
dev = (s - s.mean()).alias("dev")
print(d.select(dev).to_series().to_list())
print(d.with_columns(dev).shape)
print(d.filter(dev > 0)["score"].to_list())
print(d.group_by("team").agg(dev).sort("team").rows())
```

The selected deviations are $[-6,2,-2,6]$ as floating-point values. Augmentation produces shape $(4,3)$. Filtering retains scores $10,14$. Each team's list is $[-2,2]$ because the mean is evaluated within the group. The grouped result has two rows and a list-valued column. $\blacksquare$

## 26.2 Exercises

### Problem 26.2.1: Shape reconstruction

> [!abstract] Problem Statement
> Let `d` contain groups `["p","p","q","q","q"]` and values $[2,\mathrm{null},4,8,9]$ in column `v` of type Int64. Predict names, types, shapes, and values of a scalar mean selection, a selection of values with that mean, a mean added to the source, and a grouped report of row count, observed count, and mean. Verify the predictions in Polars.

### Problem 26.2.2: Three-valued review

> [!abstract] Problem Statement
> An approval record has a nullable numeric score and a nullable Boolean manual override. Approve if the score is at least $80$ or the override is true. Send unresolved cases to review and retain definitively rejected cases separately. Construct data covering all truth combinations, implement the three outputs, and prove each row appears once.

### Problem 26.2.3: Selector drift

> [!abstract] Problem Statement
> A dataset initially contains numeric columns `mass` and `length` and a textual `sensor`. A later version adds a numeric `sensor_id` and a second measurement `height`. Build one summary that follows all numeric columns and another restricted to approved measurements. Define how to detect and report the difference when the schema changes.

### Problem 26.2.4: Local versus global

> [!abstract] Problem Statement
> Teams A and B have scores $[1,2,3]$ and $[9,10,11]$ respectively. Compute global deviations, group-specific lists of deviations, and the number of strictly positive deviations under each definition. Construct another dataset where the counts agree but different records qualify. Explain the effect of moving the population boundary.

---

# 26.3 Composing transformations

If two new columns are written side by side, can the second use the first? Treat the inputs to a projection as one snapshot and dependencies become easier to reason about.

## Stages and conditional logic

Sibling expressions in `with_columns` are defined against the incoming schema. They can be evaluated independently. If one result requires another, either compose the underlying expression objects directly or introduce a new stage. Referencing a replaced column in a sibling expression still refers to its incoming values. Changing scheduling alone cannot create a dependency.

`pl.when(condition).then(value).otherwise(fallback)` builds a conditional expression. Chained conditions give priority to the first true condition. A null condition does not count as true. Provide an explicit fallback when unknown values need a particular interpretation.

> [!warning] Branch validity
> Polars can compute the candidate expressions before selecting their results. A condition checking that text looks numeric cannot guarantee that a strict conversion in a branch will only encounter numeric text. Make every branch valid on its inputs, and audit invalid values separately.

For a ratio, first define a denominator expression that replaces unusable values with a typed null. Dividing by that expression propagates unknowns. Keeping a flag for why the denominator was rejected prevents zero exposure and corrupt negative exposure from becoming indistinguishable.

## Across rows or across columns?

`pl.col("a").sum()` reduces down one column. `pl.sum_horizontal("a", "b")` adds entries across fields within each record. With the default `ignore_nulls=True`, absent components can be skipped. Set `ignore_nulls=False` when a missing component makes a total unknowable. A row of missing components deserves an explicit policy before interpreting any total.

String processing lives in the `str` namespace, including `str.strip_chars`, `str.to_lowercase`, `str.contains`, and `str.to_date`. Once a column has a temporal dtype, `dt.year`, `dt.month`, and `dt.truncate` operate on its calendar representation. Specify the expected parse format. Different valid strings can otherwise be interpreted under incompatible date conventions.

A Python helper returning `pl.Expr` runs while the expression is constructed. Native operations remain visible to the engine. In contrast, `map_elements` generally calls Python for individual values and can add conversion and interpreter overhead. If a necessary external function requires a callback, specify its return dtype, preserve purity, document null handling, and measure the cost on realistic data.

> [!example] Example: Preparing an invoice report
> Three invoices have region labels `[" UK ", "us", " uk"]`, dates `["2026-01-05", "bad", "2026-02-11"]`, base charges $[100,80,50]$ cents, and fees $[5,\mathrm{null},0]$ cents. Standardize region names, extract billing months, and label a record ready only when both date and total are available. A missing fee makes the total unknown.

**Solution:** Define the region operation as a reusable expression. The first projection parses and totals. The second can safely refer to the resulting columns.

```python
import polars as pl

def normalized(column: str) -> pl.Expr:
    return pl.col(column).str.strip_chars().str.to_lowercase()

d = pl.DataFrame({"region": [" UK ", "us", " uk"],
                  "date": ["2026-01-05", "bad", "2026-02-11"],
                  "base": [100, 80, 50], "fee": [5, None, 0]})
out = (d.with_columns(
           region=normalized("region"),
           day=pl.col("date").str.to_date("%Y-%m-%d", strict=False),
           total=pl.sum_horizontal("base", "fee", ignore_nulls=False))
        .with_columns(
           month=pl.col("day").dt.month(),
           state=pl.when(pl.col("day").is_not_null() & pl.col("total").is_not_null())
                   .then(pl.lit("ready")).otherwise(pl.lit("review"))))
print(out.select("region", "month", "total", "state").rows())
```

The results are `[('uk', 1, 105, 'ready'), ('us', None, None, 'review'), ('uk', 2, 50, 'ready')]`. The explicit zero fee preserves the third total. A real report spanning several years would retain year alongside month or use a month-start date. $\blacksquare$

## 26.3 Exercises

### Problem 26.3.1: Dependencies

> [!abstract] Problem Statement
> A table has prices $[10,20,30]$ and quantities $[1,2,3]$. Apply a $10\%$ discount to the price and calculate extended price from the discounted amount. Show what happens when both computations refer to `price` in a single projection replacing that column. Implement two correct alternatives and verify they agree.

### Problem 26.3.2: Branch failures

> [!abstract] Problem Statement
> Input strings are `["15"," 3 ","x",None,"-1","2.5"]`. The field is valid only for nonnegative integers written in decimal notation with optional surrounding whitespace. Write a conditional parser that cannot raise on these inputs, keeps raw text, and distinguishes missing, malformed, and negative entries. Explain why a conditional around a strict cast may be insufficient.

### Problem 26.3.3: Component accounting

> [!abstract] Problem Statement
> A bill contains optional discount and mandatory base and tax fields. A missing discount means zero, while either missing mandatory field invalidates the total. Generate every null-presence combination and build expressions for the total, the number of known components, and a review reason. Reconcile the result with a direct Python calculation.

### Problem 26.3.4: Reusable time keys

> [!abstract] Problem Statement
> Two sources contain columns `opened` and `closed` with dates in different declared formats. Design one Python function returning expressions for standardized dates, year-month keys, and parse-failure indicators. Demonstrate usage on both fields including a leap day, invalid text, and nulls. Explain which work occurs when the helper is called and which occurs when the expression is evaluated.

---

# Skeleton Index

## 26.1 Tables and schemas

### Columns and row identity

- Define the tabular objects and schema. Construct typed inputs from columns, row records, and empty data.
- Compare positional pairing with label alignment and distinguish source positions from persistent identifiers.

### Type conversion and missing data

- Compare strict and permissive conversion. Identify information lost by successful conversions.
- Distinguish nulls, NaNs, infinities, and domain-invalid values. Explain each case's effect on summaries.

**Example: Tracing a conversion failure**

- An import contains queue IDs `["001", "008", "015", "023"]` and text delays `["12", None, "late", "NaN"]` in milliseconds. Retain the IDs and source positions. Distinguish source absence, failed conversion, and a parsed NaN. Compute the mean of finite entries.

### 26.1 Exercises

**Problem 26.1.1: Typed intake**

- Create a Polars table from row records `[("004", 2, 1.5), ("017", None, 2.0)]` for site code, visit count, and duration in hours. State the intended schema, construct an empty compatible table, and design independent checks for site-code width, integer count validity, and nonnegative finite duration.

**Problem 26.1.2: Positional hazard**

- One extract lists customer keys `["a","b","c"]` with costs $[7,2,8]$. A second lists `["c","a","b"]` with credits $[1,5,2]$. Compute both positional and identity-correct net costs. Explain why a check of the overall total can fail to detect incorrect pairing, and state the necessary assumptions on keys.

**Problem 26.1.3: Parsing ledger**

- A source field contains `["2", "0", "-4", "2.5", None, "NaN", "inf", "x"]`. A valid count is a finite nonnegative integer. Design an audit table that preserves the raw field and assigns one primary reason to every rejected entry. Specify how strict conversion, permissive conversion, and domain checks differ.

**Problem 26.1.4: Persistent identity**

- Two daily files each contain $500$ readings with local row positions beginning at zero. Files can be revised, reordered, or redelivered. Design identifiers supporting both exact provenance and comparison of the same physical measurement across versions. Give a counterexample in which indexing rows after filtering defeats reconciliation.

## 26.2 Expressions and contexts

### Building an expression

- Define an expression and a context. Distinguish column references, scalar literals, operators, and output names.
- Explain expression expansion and analyze selector behavior under schema changes.

### Predicting height

- Predict output height, width, names, and types under projection, augmentation, filtering, and aggregation.
- Compare scalar broadcasting, length-changing expressions, list aggregation, and predicate null handling.
- Distinguish row counts and observed-value counts.

**Example: One expression, four interpretations**

- A table has teams `["A","B","A","B"]` and scores $[2,10,6,14]$. Define the deviation from the current mean once. Use it to select deviations, retain them alongside the source, filter above-average scores, and report deviations within each team.

### 26.2 Exercises

**Problem 26.2.1: Shape reconstruction**

- Let `d` contain groups `["p","p","q","q","q"]` and values $[2,\mathrm{null},4,8,9]$ in column `v` of type Int64. Predict names, types, shapes, and values of a scalar mean selection, a selection of values with that mean, a mean added to the source, and a grouped report of row count, observed count, and mean. Verify the predictions in Polars.

**Problem 26.2.2: Three-valued review**

- An approval record has a nullable numeric score and a nullable Boolean manual override. Approve if the score is at least $80$ or the override is true. Send unresolved cases to review and retain definitively rejected cases separately. Construct data covering all truth combinations, implement the three outputs, and prove each row appears once.

**Problem 26.2.3: Selector drift**

- A dataset initially contains numeric columns `mass` and `length` and a textual `sensor`. A later version adds a numeric `sensor_id` and a second measurement `height`. Build one summary that follows all numeric columns and another restricted to approved measurements. Define how to detect and report the difference when the schema changes.

**Problem 26.2.4: Local versus global**

- Teams A and B have scores $[1,2,3]$ and $[9,10,11]$ respectively. Compute global deviations, group-specific lists of deviations, and the number of strictly positive deviations under each definition. Construct another dataset where the counts agree but different records qualify. Explain the effect of moving the population boundary.

## 26.3 Composing transformations

### Stages and conditional logic

- Explain sibling dependencies, incoming schemas, and the difference between composing expressions and introducing stages.
- Describe conditional priority, null predicates, and candidate evaluation. Design safe policies for conversions and invalid denominators.

### Across rows or across columns?

- Contrast horizontal and vertical computation and state the consequences of skipping missing components.
- Build a transformation across string and temporal namespaces, explaining type transitions.
- Compare expression-generating helpers with Python callbacks in evaluation timing, optimization, and cost.

**Example: Preparing an invoice report**

- Three invoices have region labels `[" UK ", "us", " uk"]`, dates `["2026-01-05", "bad", "2026-02-11"]`, base charges $[100,80,50]$ cents, and fees $[5,\mathrm{null},0]$ cents. Standardize region names, extract billing months, and label a record ready only when both date and total are available. A missing fee makes the total unknown.

### 26.3 Exercises

**Problem 26.3.1: Dependencies**

- A table has prices $[10,20,30]$ and quantities $[1,2,3]$. Apply a $10\%$ discount to the price and calculate extended price from the discounted amount. Show what happens when both computations refer to `price` in a single projection replacing that column. Implement two correct alternatives and verify they agree.

**Problem 26.3.2: Branch failures**

- Input strings are `["15"," 3 ","x",None,"-1","2.5"]`. The field is valid only for nonnegative integers written in decimal notation with optional surrounding whitespace. Write a conditional parser that cannot raise on these inputs, keeps raw text, and distinguishes missing, malformed, and negative entries. Explain why a conditional around a strict cast may be insufficient.

**Problem 26.3.3: Component accounting**

- A bill contains optional discount and mandatory base and tax fields. A missing discount means zero, while either missing mandatory field invalidates the total. Generate every null-presence combination and build expressions for the total, the number of known components, and a review reason. Reconcile the result with a direct Python calculation.

**Problem 26.3.4: Reusable time keys**

- Two sources contain columns `opened` and `closed` with dates in different declared formats. Design one Python function returning expressions for standardized dates, year-month keys, and parse-failure indicators. Demonstrate usage on both fields including a leap day, invalid text, and nulls. Explain which work occurs when the helper is called and which occurs when the expression is evaluated.
