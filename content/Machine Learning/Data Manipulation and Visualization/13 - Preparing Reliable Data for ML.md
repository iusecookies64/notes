# 13.1 Defining the learning table

Suppose you can predict next week's failures almost perfectly from an operational database. How would you tell whether the historical query accidentally read information written after each prediction?

Run the examples in order in a fresh Python session. Tested with Python $3.11.15$, pandas $3.1.0$, and NumPy $2.4.6$.

## One row per decision

A transaction log records events. A model consumes decisions. One customer may produce thousands of events yet require only a single prediction each month. Start with a **decision table** containing the population that would actually receive scores. Include the entity identifier, prediction time, and anything else required to identify one decision uniquely. Assert that the complete key is nonmissing and unique. A row number is a convenient implementation identifier only after the decision grain is established.

> [!abstract] Definition: Point-in-time feature
> A feature for a decision at time $t$ is point-in-time correct if its value can be reproduced using only information available to the scoring process at that decision.

Write $e_i$ for when event $i$ occurred and $a_i$ for when it became usable. Suppose our scoring service runs immediately before records stamped $t$ are published. With a history length $L$, the eligible event set for entity $g$ is
$$
\mathcal H(g,t)=\{i:g_i=g,\ t-L\le e_i<t,\ a_i<t\}.
$$
The first time condition controls relevance. The second controls knowledge. If a source guarantees publication before scoring at the same timestamp, document a different equality rule. A mutable customer record may have several revisions. Choose the version available at the decision before extracting its fields. A current snapshot seldom contains enough information to reconstruct an earlier version.

A binary outcome might indicate whether a fault occurs in $[t,t+H)$, where $H$ is the outcome horizon. Define its endpoints explicitly. The fault record belongs to the label calculation. Any feature that directly or indirectly uses that future information creates target leakage.

> [!example] Example: A delayed observation
> A device has decisions at hours $6$ and $10$. Measurements (event hour, publication hour, value) are $(1,2,4),(4,7,8),(5,6,12),(8,9,16)$. Compute the sum and count from the preceding $5$ event hours, including the lower endpoint. Require publication strictly before the decision. Retain both decisions.

**Solution:** For these small tables enumerate candidate pairs. The intentional many-to-many merge makes the two eligibility conditions easy to examine.

```python
import pandas as pd

decisions = pd.DataFrame({"device": ["a", "a"], "t": [6, 10]})
events = pd.DataFrame({"device": ["a"] * 4, "event": [1, 4, 5, 8],
                       "published": [2, 7, 6, 9], "value": [4, 8, 12, 16]})
pairs = decisions.merge(events, on="device", validate="many_to_many")
ok = (pairs.event.ge(pairs.t - 5) & pairs.event.lt(pairs.t)
      & pairs.published.lt(pairs.t))
key = ["device", "t"]
stats = pairs.loc[ok].groupby(key, as_index=False).agg(
    total=("value", "sum"), count=("value", "size")
)
features = decisions.merge(stats, on=key, how="left", validate="one_to_one")
features["count"] = features["count"].fillna(0).astype("int64")
print(features)
```

At hour $6$, only the first measurement qualifies, giving total $4$ and count $1$. At hour $10$, the last two qualify, giving $28$ and $2$. The value $8$ is never used. It arrived too late for the first decision and became too old for the second. At scale, avoid enumerating every candidate pair when a grouped or time-indexed computation can preserve the same rules. $\blacksquare$

## Eligibility and label maturity

A model used on all active accounts needs historical rows for accounts active **then**. Restricting the table to accounts still active at extraction can exclude exactly those that failed. Even an innocent inner join to purchases drops everyone with no purchase history. Begin with the decision population and attach feature summaries at its grain using validated left joins. Reconcile unique decision IDs after each operation.

A negative outcome requires evidence that the entire horizon was observable. If the extract is complete only for events strictly before $C$, a decision with $t+H>C$ lacks complete follow-up. Such a row is right-censored. Retaining early positives from incomplete windows while dropping unresolved cases biases the observed rate. A straightforward training policy waits for complete windows for everyone. When publication is delayed, use a completeness boundary supplied by the label source or a defensible delay rule.

> [!note] Absence has several meanings
> A complete event feed with no matching events supports a zero count. An outage can make the same empty join mean unknown coverage. Keep coverage indicators, feature missingness, and label maturity separate. Record exclusion reasons independently from model inputs.

> [!example] Example: An unfinished outcome window
> A device has decisions at days $1,4,7,9$. Predict whether a failure occurs in the next three days, including the decision day and excluding the upper endpoint. Recorded failures occur on days $4$ and $9$. Outcomes are complete strictly before day $10$. Attach a nullable binary label, withholding all incomplete windows.

**Solution:** Determine maturity independently of the failure records. This prevents an early positive from changing which rows qualify for evaluation.

```python
import pandas as pd

day = pd.Series([1, 4, 7, 9], name="decision")
failures = pd.Series([4, 9])
mature = day.add(3).le(10)
hit = day.map(lambda t: failures.between(t, t + 3, inclusive="left").any())
label = hit.astype("Int64").where(mature)
print(label.tolist())
```

The labels are $[0,1,1,\text{missing}]$. Day $4$ is excluded from the first window and included in the second. Day $9$ supplies a failure for the mature day-$7$ decision. The day-$9$ decision itself has insufficient follow-up under the stated policy. $\blacksquare$

## 13.1 Exercises

### Problem 13.1.1: A reproducible population

> [!abstract] Problem Statement
> Accounts (ID, activation day, deactivation day) are $(a,1,8),(b,3,\varnothing),(c,5,6),(d,10,\varnothing)$. Activation is inclusive, deactivation exclusive, and $\varnothing$ means still active. Construct all active-account decisions at days $2,5,8,11$. Purchases (account, day) are $(a,3),(b,7),(d,11)$. Attach counts strictly before each decision and quantify the population changes caused by using current accounts or requiring a prior purchase.

### Problem 13.1.2: Corrected measurements

> [!abstract] Problem Statement
> Rows (event ID, event hour, publication hour, value) are $(a,2,3,8),(b,4,8,5),(a,2,6,10),(c,6,7,3),(b,4,10,0)$. Later publications replace earlier versions of the same event. At hours $5,7,9,11$, calculate the total for events in the previous $6$ hours, including the lower endpoint. Only publications strictly before scoring may be used. Compare with a calculation using the final version of each event throughout.

### Problem 13.1.3: The late label

> [!abstract] Problem Statement
> An extract at day $20$ contains all failures occurring strictly before day $17$ and some later failures. Decisions occur at days $9,12,13,15,18$. Known failures are on days $12,16,18$. The horizon is $5$ days including decision day and excluding its upper boundary. Build a mature-label table and a separate pending table. Quantify the effect on the measured positive fraction of also retaining each pending case with a known positive.

### Problem 13.1.4: Can history be recovered?

> [!abstract] Problem Statement
> A customer table contains only the current plan, the date of the last plan change, and customer ID. On day $30$, customer $a$ is on the premium plan, with last change at day $22$. A scoring rule needs the number of premium days in the ten days immediately before day $20$. Establish whether the feature is identifiable from the table. Specify a minimal historical record design that supports delayed updates and reconstructs this feature.

---

# 13.2 Splitting and fitting transformations

If the test labels stay hidden but the test features determine the scaling constants, what information has already crossed the evaluation boundary?

## Choosing what must be held out

A partition describes what you intend to generalize to. A random row split targets comparable independent observations drawn under similar conditions. A group split asks about unseen entities. A chronological split asks about later decisions. If deployment involves future decisions on new entities, both time and identity restrictions may be necessary.

In a random split, permute stable row identifiers using a seeded generator, then select the desired fractions. For a group split, permute distinct group IDs and map the assignments back to rows. Uneven group sizes can make the realized row fractions quite different. Sorting the IDs before permutation removes incidental dependence on input order. Persist the mapping, since even a fixed seed can yield different assignments when the population changes.

Reserve training data for fitting, validation data for comparing choices, and a final test partition for evaluating the selected procedure. Fitting includes unsupervised estimates such as a median. Repeatedly choosing feature rules after viewing test results makes the test set part of development.

In chronological evaluation, freeze the fitting process at a boundary $B$. Earlier decisions can still have unresolved labels. If the outcome horizon is $H$ and all labels have a guaranteed additional reporting delay of at most $D$, a sufficient maturity condition under an inclusive completion rule is
$$
t+H+D\le B.
$$
Evaluate the rule using the actual information cutoff. Historical records used for a later prediction may also have been used in training. This is permissible when production would have that history. Requiring entity separation is a distinct choice tied to the deployment question.

> [!example] Example: Which rows can train?
> Decisions occur at days $1,4,6,7,9,11$. At the start of day $9$ a model is frozen to score subsequent decisions including day $9$. Labels require a three-day outcome horizon and one additional day for complete publication. A label ready exactly at the freeze may be used. Partition the decisions into training, pending, and evaluation rows.

**Solution:** Separate the date of a decision from the date its label is ready. Assign the split once and retain it with the row key.

```python
import pandas as pd

d = pd.DataFrame({"day": [1, 4, 6, 7, 9, 11]})
d["ready"] = d.day + 3 + 1
d["split"] = "pending"
d.loc[d.ready.le(9), "split"] = "train"
d.loc[d.day.ge(9), "split"] = "evaluation"
print(d.groupby("split").day.agg(list).to_dict())
```

Days $1,4$ can train. Days $6,7$ precede deployment but have pending outcomes. Days $9,11$ belong to evaluation. Their labels can be assessed later when mature. $\blacksquare$

## Learning and reusing preprocessing state

Think of preprocessing as two operations. A fitting function reads training rows and returns a compact state. An application function reads rows and that state, returning exactly the same feature schema regardless of the batch. Store the state with the model. Repeat fitting independently within each training fold if comparing across multiple splits.

Take a numeric column $x$. Learn an imputation value from observed training entries. Replace missing entries, then compute the mean $\mu$ and population standard deviation $\sigma$ on that filled training column. This ordering matters because an imputed value contributes to both statistics. The resulting transformation for any row is
$$
z=\frac{x_{\mathrm{filled}}-\mu}{\sigma}.
$$
A constant training feature needs an explicit decision, such as dropping the column or retaining it with unit scale. An all-missing training column has no empirical median. Reject it or supply a documented external fallback.

For quantile bins, learn boundaries once from training. Repeated quantiles can collapse adjacent bins, so reject incompatible training data or reduce the number of bins and record the resulting edges. Extend the outer edges to infinity if all finite future values must be covered. Document where an exact boundary value belongs. The [pandas cut reference](https://pandas.pydata.org/docs/reference/api/pandas.cut.html) describes closure and interval labels.

For categories, retain an ordered vocabulary. Distinguish an absent value from an unseen label. A numeric code can serve as a lookup key, but treating arbitrary IDs as magnitudes introduces a fictitious ordering. For nominal data, consistent indicator columns are often easier to reason about.

> [!example] Example: Frozen preprocessing
> Training amounts are $[2,4,6,\varnothing]$ and cities $[x,y,x,y]$. A later batch has amounts $[\varnothing,10,2]$ and cities $[y,z,\varnothing]$. Impute by the training median, standardize using population spread after filling, and split amounts into two bins at the training median with equality in the lower bin. Encode known, unseen, and missing cities separately.

**Solution:** Fit a state object once. Reserve explicit unknown and missing indicators and generate the city columns in training order.

```python
import pandas as pd
import numpy as np

train = pd.DataFrame({"amount": [2, 4, 6, None], "city": list("xyxy")})
later = pd.DataFrame({"amount": [None, 10, 2], "city": ["y", "z", None]})

def fit(frame):
    median = frame.amount.median()
    if pd.isna(median):
        raise ValueError("no training amounts")
    x = frame.amount.fillna(median)
    return {"median": median, "mean": x.mean(), "scale": x.std(ddof=0) or 1.0,
            "cities": sorted(frame.city.dropna().unique())}

def transform(frame, state):
    x = frame.amount.fillna(state["median"])
    city = frame.city
    out = pd.DataFrame(index=frame.index)
    out["z"] = (x - state["mean"]) / state["scale"]
    out["bin"] = pd.cut(x, [-np.inf, state["median"], np.inf], labels=False)
    for i, name in enumerate(state["cities"]):
        out[f"city_{i}"] = city.eq(name).fillna(False).astype(int)
    out["unseen"] = (city.notna() & city.isin(state["cities"]).eq(False)).astype(int)
    out["missing"] = city.isna().astype(int)
    return out

state = fit(train)
print(transform(later, state).round(3))
```

The filled training mean is $4$ and its standard deviation is $\sqrt{2}$. The new standardized values are approximately $[0,4.243,-1.414]$, with bins $[0,1,0]$. Only the first row activates the indicator for $y$. The second activates unseen and the third activates missing. The large later amount never changes the definition of a feature. $\blacksquare$

## 13.2 Exercises

### Problem 13.2.1: A deployment question

> [!abstract] Problem Statement
> Six accounts $a,b,c,d,e,f$ contribute $[8,6,4,3,2,1]$ monthly decisions respectively. Design reproducible training, validation, and test assignments for scoring previously unseen accounts with at least one account per partition and target row fractions $1/2,1/4,1/4$. Determine whether exact fractions are achievable. Contrast the design with evaluation on future decisions from existing accounts.

### Problem 13.2.2: Rolling evaluation

> [!abstract] Problem Statement
> A service scores one decision each day from day $1$ to day $40$. Outcomes span $4$ days and arrive after an additional $2$ days. A model trains at the start of days $15,22,29$ and remains fixed for seven days including its training date. Outcomes available exactly at training time are permitted. Construct every training and evaluation set, list pending past decisions at each freeze, and determine when the final evaluation is complete.

### Problem 13.2.3: A transformation contract

> [!abstract] Problem Statement
> Training records (cost, category) are $(1,a),(1,a),(1,b),(9,\varnothing),(\varnothing,c)$. Later records are $(0,c),(100,d),(\varnothing,\varnothing)$. Design and apply median imputation, population scaling, quantile bins targeting four equally populated groups, and categorical indicators. Preserve input identity. Justify all policies for repeated boundaries, out-of-range values, and categories that lack a fitted column.

### Problem 13.2.4: An invariance requirement

> [!abstract] Problem Statement
> Training values are $[1,3,\varnothing,8]$. A held-out batch contains $[2,6,\varnothing]$. A second delivery appends $100$ observations of value $1000$ to that held-out batch. Construct two preprocessing procedures using imputation and scaling, one that preserves the first three held-out outputs under this change and one that fails. Quantify the effect on the original rows, explain its cause, and formulate a reusable automated test.

---

# 13.3 Validating the output

A feature matrix and its labels have exactly the expected dimensions. What evidence would convince you that every target still belongs to the correct observation?

## Identity, schema, and values

Treat the matrix $X$ and target vector $y$ as two views of the same ordered list of decision IDs. Preserve that key through feature construction, even if the actual model accepts only arrays. Converting to NumPy discards labels, so do it after validating the correspondence. A unique ordered index is valuable evidence only when it originated from the same trusted keys. Resetting both indexes after independent sorts can fabricate agreement.

Check for nonmissing unique keys and compare the sets before reordering. A blind `reindex` can hide unexpected IDs and create missing rows for absent IDs. After alignment, check the exact ordered feature names, unique column labels, dtypes, target domain, and allowed ranges. Check finiteness with `np.isfinite` after explicit conversion. Missingness checks alone do not catch infinities.

Enforce the split design as a separate invariant. Decision IDs must be disjoint across partitions. If the claim concerns new entities, verify disjoint entity sets as well. For chronological splits, compare the latest training label readiness with the earliest permitted prediction cutoff. These structural checks cannot establish that every feature was available on time. Retain the time audit from Section $13.1$.

> [!warning] Development assertions
> Short examples use assertions to expose invariants. Python can disable ordinary `assert` statements under optimization. Use explicit exceptions for mandatory production checks and preserve the rejected keys in audit records.

> [!example] Example: A silent permutation
> Feature rows indexed by decisions $[c,a,b]$ contain pairs (mean, count) $[(4,2),(1,1),(9,3)]$. Labels indexed by $[a,b,c]$ are $[0,1,1]$. Validate an ordered schema of float64 mean and int64 count, then construct correctly paired finite arrays without reordering features.

**Solution:** Start by validating the identities on both sides, then map labels to the matrix order. Preserve the IDs separately for downstream diagnostics.

```python
import pandas as pd
import numpy as np

X = pd.DataFrame({"mean": [4., 1., 9.], "count": [2, 1, 3]},
                 index=pd.Index(list("cab"), name="decision"))
y = pd.Series([0, 1, 1], index=pd.Index(list("abc"), name="decision"))
for ids in (X.index, y.index):
    if ids.hasnans or not ids.is_unique:
        raise ValueError("invalid decision IDs")
if not X.index.symmetric_difference(y.index).empty:
    raise ValueError("decision populations differ")
y = y.reindex(X.index)
pd.testing.assert_index_equal(X.index, y.index)
assert X.columns.tolist() == ["mean", "count"]
assert X.dtypes.astype(str).tolist() == ["float64", "int64"]
assert y.isin([0, 1]).all()
ids = X.index.copy()
matrix = X.to_numpy(dtype="float64")
labels = y.to_numpy(dtype="int64")
assert np.isfinite(matrix).all()
print(list(zip(ids, labels.tolist())))
```

The correct pairs are $(c,1),(a,0),(b,1)$. Exporting the two original objects positionally would assign the wrong label to the first two decisions without changing either array shape. $\blacksquare$

## Reproducibility and stage accounting

At every stage, record the input grain, output grain, row counts, unique key counts, and disposition of records. For a pure filter, disjoint retained, rejected, and pending sets should partition the input identities. Overlapping reason flags are useful for diagnosis, but summing them will double count some records. Give every excluded row one primary disposition for reconciliation. For a change of grain, compare the intended key populations and conserved totals instead of asserting equal row counts.

Estimate the stored size of a DataFrame with `frame.memory_usage(index=True, deep=True).sum()`. Include the index and record bytes before and after expensive operations. This describes the table's estimated footprint, not peak process memory. Temporary join buffers can dominate peak usage, and summing two objects' reported sizes can count shared storage twice.

For a repeatable run, record source snapshots and cutoffs, package versions, code revision, configuration, partition IDs, random seeds, learned transformation state, and the ordered export schema. Save row-level lineage outside the matrix. Reproduce the run in a fresh session to expose hidden notebook state.

Use [pandas.testing.assert_frame_equal](https://pandas.pydata.org/docs/reference/api/pandas.testing.assert_frame_equal.html) for a diagnostic comparison with an expected result. Require exact values for IDs, counts, categories, and deterministic transformations. For floating quantities, justify absolute and relative tolerances in the quantity's units. With reference $b$ and computed value $a$, a common tolerance criterion is
$$
|a-b|\le \mathrm{atol}+\mathrm{rtol}|b|.
$$
Near zero the absolute component dominates. Avoid relaxing ordering checks if feature positions have meaning. A rerun can consistently reproduce a bug, so pair reproducibility with hand-computed expectations and targeted changes to later or held-out data.

> [!example] Example: Reconciling a filter
> Decision IDs $[p,q,r,s,t]$ have measurements $[2,\text{missing},5,8,1]$ and label-ready flags $[1,0,1,0,1]$. Route incomplete labels to pending first. Reject mature decisions with absent measurements or values below $2$. Produce a sorted feature table of retained measurements, verify its contents, and record stage sizes.

**Solution:** Represent each decision's primary disposition explicitly. We can then check both the count balance and exactly which rows reached the matrix.

```python
import pandas as pd

source = pd.DataFrame({"value": [2., None, 5., 8., 1.],
                       "ready": [1, 0, 1, 0, 1]}, index=list("pqrst"))
status = pd.Series("retained", index=source.index)
status.loc[source.ready.eq(0)] = "pending"
invalid = source.value.isna() | source.value.lt(2)
status.loc[source.ready.eq(1) & invalid] = "rejected"
output = source.loc[status.eq("retained"), ["value"]].sort_index()
expected = pd.DataFrame({"value": [2., 5.]}, index=["p", "r"])
pd.testing.assert_frame_equal(output, expected, check_exact=True)
assert status.value_counts().sum() == len(source)
print(status.to_dict())
for stage, frame in [("input", source), ("output", output)]:
    print(stage, len(frame), frame.memory_usage(index=True, deep=True).sum())
```

Decisions $p,r$ survive, $q,s$ remain pending, and $t$ is rejected. The balance is $5=2+2+1$. The missing value on $q$ does not create a second exclusion. The byte counts are measurements of this environment and can vary with storage details. $\blacksquare$

## 13.3 Exercises

### Problem 13.3.1: False alignment

> [!abstract] Problem Statement
> Features (ID, score) are $(a,2),(b,7),(c,5)$ and targets (ID, label) are $(b,0),(c,1),(a,1)$. Independently sort the two tables in different orders and reset their indexes to demonstrate a silent pairing error. Build a validation function that also rejects duplicated IDs, a missing target, and an extra target. Provide a failing dataset for each case.

### Problem 13.3.2: A schema under attack

> [!abstract] Problem Statement
> The ordered feature schema is float64 temperature followed by int64 count. Temperatures must be finite and counts nonnegative. Valid rows are $(10.5,2),(0.0,0)$. Construct independent mutations covering an infinite value, negative count, wrong dtype, duplicate column name, swapped columns, and extra label column. Write a validator that accepts the original and identifies every mutation. Explain which checks must precede array conversion.

### Problem 13.3.3: Reconciling exclusions

> [!abstract] Problem Statement
> A run starts with $1000$ unique decisions. Of these, $100$ lack mature labels, $80$ lack measurements, and $30$ have both issues. Incomplete labels take precedence over measurement rejection. A subsequent enrichment reports $870$ rows containing $845$ distinct IDs, all from the eligible set. Reconcile primary dispositions, missing IDs, and additional rows beyond one per surviving ID. Specify the records and metrics required to diagnose the enrichment.

### Problem 13.3.4: An audit for release

> [!abstract] Problem Statement
> A training extract has decision days $1$ through $12$, label readiness exactly $3$ days after each decision, and a deployment freeze at day $15$ inclusive. An evaluation extract covers days $15$ through $18$. Each day has one decision for each of two recurring devices. The matrix includes a trailing mean of the previous three available daily readings and a training-standardized version of that mean. Design complete synthetic readings, a reproducible build, and an audit that detects future access, device mixing, accidental refitting, target permutation, and changes in feature order. State the policy for insufficient history and justify each numerical tolerance.

---

# Skeleton Index

## 13.1 Defining the learning table

### One row per decision

- Define the prediction unit, row key, target, observation window, and outcome horizon.
- Specify a feature's temporal eligibility in terms of event and availability time.
- Explain how publication delays, revisions, and equality at the cutoff affect reconstruction.

**Example: A delayed observation**

- A device has decisions at hours $6$ and $10$. Measurements (event hour, publication hour, value) are $(1,2,4),(4,7,8),(5,6,12),(8,9,16)$. Compute the sum and count from the preceding $5$ event hours, including the lower endpoint. Require publication strictly before the decision. Retain both decisions.

### Eligibility and label maturity

- Explain why historical population selection must respect decision time.
- Define a mature outcome and explain how to account for incomplete observation.
- Describe how to audit join attrition, repeated labels, and missing history.

**Example: An unfinished outcome window**

- A device has decisions at days $1,4,7,9$. Predict whether a failure occurs in the next three days, including the decision day and excluding the upper endpoint. Recorded failures occur on days $4$ and $9$. Outcomes are complete strictly before day $10$. Attach a nullable binary label, withholding all incomplete windows.

### 13.1 Exercises

**Problem 13.1.1: A reproducible population**

- Accounts (ID, activation day, deactivation day) are $(a,1,8),(b,3,\varnothing),(c,5,6),(d,10,\varnothing)$. Activation is inclusive, deactivation exclusive, and $\varnothing$ means still active. Construct all active-account decisions at days $2,5,8,11$. Purchases (account, day) are $(a,3),(b,7),(d,11)$. Attach counts strictly before each decision and quantify the population changes caused by using current accounts or requiring a prior purchase.

**Problem 13.1.2: Corrected measurements**

- Rows (event ID, event hour, publication hour, value) are $(a,2,3,8),(b,4,8,5),(a,2,6,10),(c,6,7,3),(b,4,10,0)$. Later publications replace earlier versions of the same event. At hours $5,7,9,11$, calculate the total for events in the previous $6$ hours, including the lower endpoint. Only publications strictly before scoring may be used. Compare with a calculation using the final version of each event throughout.

**Problem 13.1.3: The late label**

- An extract at day $20$ contains all failures occurring strictly before day $17$ and some later failures. Decisions occur at days $9,12,13,15,18$. Known failures are on days $12,16,18$. The horizon is $5$ days including decision day and excluding its upper boundary. Build a mature-label table and a separate pending table. Quantify the effect on the measured positive fraction of also retaining each pending case with a known positive.

**Problem 13.1.4: Can history be recovered?**

- A customer table contains only the current plan, the date of the last plan change, and customer ID. On day $30$, customer $a$ is on the premium plan, with last change at day $22$. A scoring rule needs the number of premium days in the ten days immediately before day $20$. Establish whether the feature is identifiable from the table. Specify a minimal historical record design that supports delayed updates and reconstructs this feature.

## 13.2 Splitting and fitting transformations

### Choosing what must be held out

- Compare random, group-aware, and chronological splitting by deployment objective.
- Explain how to assign reproducible partitions and distinguish validation from final testing.
- Derive a temporal eligibility rule for training labels and explain when repeated entities are permissible.

**Example: Which rows can train?**

- Decisions occur at days $1,4,6,7,9,11$. At the start of day $9$ a model is frozen to score subsequent decisions including day $9$. Labels require a three-day outcome horizon and one additional day for complete publication. A label ready exactly at the freeze may be used. Partition the decisions into training, pending, and evaluation rows.

### Learning and reusing preprocessing state

- Distinguish learned parameters from fixed rules.
- Specify the fitting and application order for imputation, scaling, bins, and category mappings.
- Design explicit policies for unseen values, empty or constant training columns, and repeated quantiles.
- Explain how preprocessing should change across evaluation folds.

**Example: Frozen preprocessing**

- Training amounts are $[2,4,6,\varnothing]$ and cities $[x,y,x,y]$. A later batch has amounts $[\varnothing,10,2]$ and cities $[y,z,\varnothing]$. Impute by the training median, standardize using population spread after filling, and split amounts into two bins at the training median with equality in the lower bin. Encode known, unseen, and missing cities separately.

### 13.2 Exercises

**Problem 13.2.1: A deployment question**

- Six accounts $a,b,c,d,e,f$ contribute $[8,6,4,3,2,1]$ monthly decisions respectively. Design reproducible training, validation, and test assignments for scoring previously unseen accounts with at least one account per partition and target row fractions $1/2,1/4,1/4$. Determine whether exact fractions are achievable. Contrast the design with evaluation on future decisions from existing accounts.

**Problem 13.2.2: Rolling evaluation**

- A service scores one decision each day from day $1$ to day $40$. Outcomes span $4$ days and arrive after an additional $2$ days. A model trains at the start of days $15,22,29$ and remains fixed for seven days including its training date. Outcomes available exactly at training time are permitted. Construct every training and evaluation set, list pending past decisions at each freeze, and determine when the final evaluation is complete.

**Problem 13.2.3: A transformation contract**

- Training records (cost, category) are $(1,a),(1,a),(1,b),(9,\varnothing),(\varnothing,c)$. Later records are $(0,c),(100,d),(\varnothing,\varnothing)$. Design and apply median imputation, population scaling, quantile bins targeting four equally populated groups, and categorical indicators. Preserve input identity. Justify all policies for repeated boundaries, out-of-range values, and categories that lack a fitted column.

**Problem 13.2.4: An invariance requirement**

- Training values are $[1,3,\varnothing,8]$. A held-out batch contains $[2,6,\varnothing]$. A second delivery appends $100$ observations of value $1000$ to that held-out batch. Construct two preprocessing procedures using imputation and scaling, one that preserves the first three held-out outputs under this change and one that fails. Quantify the effect on the original rows, explain its cause, and formulate a reusable automated test.

## 13.3 Validating the output

### Identity, schema, and values

- Define the structural and numerical checks required before exporting arrays.
- Explain the difference between index equality, membership equality, and semantic alignment.
- Specify tests for partition isolation that follow the deployment objective.

**Example: A silent permutation**

- Feature rows indexed by decisions $[c,a,b]$ contain pairs (mean, count) $[(4,2),(1,1),(9,3)]$. Labels indexed by $[a,b,c]$ are $[0,1,1]$. Validate an ordered schema of float64 mean and int64 count, then construct correctly paired finite arrays without reordering features.

### Reproducibility and stage accounting

- Design an audit that reconciles retained, rejected, and pending rows.
- Explain how to measure table memory and identify the limitations of that measurement.
- Distinguish exact from tolerance-based comparisons and specify reproducibility metadata.
- Design rerun and perturbation tests for a feature pipeline.

**Example: Reconciling a filter**

- Decision IDs $[p,q,r,s,t]$ have measurements $[2,\text{missing},5,8,1]$ and label-ready flags $[1,0,1,0,1]$. Route incomplete labels to pending first. Reject mature decisions with absent measurements or values below $2$. Produce a sorted feature table of retained measurements, verify its contents, and record stage sizes.

### 13.3 Exercises

**Problem 13.3.1: False alignment**

- Features (ID, score) are $(a,2),(b,7),(c,5)$ and targets (ID, label) are $(b,0),(c,1),(a,1)$. Independently sort the two tables in different orders and reset their indexes to demonstrate a silent pairing error. Build a validation function that also rejects duplicated IDs, a missing target, and an extra target. Provide a failing dataset for each case.

**Problem 13.3.2: A schema under attack**

- The ordered feature schema is float64 temperature followed by int64 count. Temperatures must be finite and counts nonnegative. Valid rows are $(10.5,2),(0.0,0)$. Construct independent mutations covering an infinite value, negative count, wrong dtype, duplicate column name, swapped columns, and extra label column. Write a validator that accepts the original and identifies every mutation. Explain which checks must precede array conversion.

**Problem 13.3.3: Reconciling exclusions**

- A run starts with $1000$ unique decisions. Of these, $100$ lack mature labels, $80$ lack measurements, and $30$ have both issues. Incomplete labels take precedence over measurement rejection. A subsequent enrichment reports $870$ rows containing $845$ distinct IDs, all from the eligible set. Reconcile primary dispositions, missing IDs, and additional rows beyond one per surviving ID. Specify the records and metrics required to diagnose the enrichment.

**Problem 13.3.4: An audit for release**

- A training extract has decision days $1$ through $12$, label readiness exactly $3$ days after each decision, and a deployment freeze at day $15$ inclusive. An evaluation extract covers days $15$ through $18$. Each day has one decision for each of two recurring devices. The matrix includes a trailing mean of the previous three available daily readings and a training-standardized version of that mean. Design complete synthetic readings, a reproducible build, and an audit that detects future access, device mixing, accidental refitting, target permutation, and changes in feature order. State the policy for insufficient history and justify each numerical tolerance.
