# 10.1 Forming groups

How many users visited each region? Before typing `groupby`, decide whether an unidentified visitor counts as a visit, as a person, or as neither.

Run the examples in order in a fresh Python session. Tested with Python $3.11.15$, pandas $3.1.0$, and NumPy $2.4.6$.

## The unit of a group

> [!abstract] Definition: Grouping key
> A grouping key assigns a label to each input row. With several keys, rows belong to the same group when their complete tuples of labels agree, subject to the chosen policy for missing labels.

Suppose each row represents a visit. Group by region and your summary describes regions. Add device and it describes region–device pairs. The original rows have exactly the same meanings in both calculations. The **grain** of a summary is what one output row represents.

Think of `df.groupby(["region", "device"])` as a plan for three steps. **Split** establishes membership. **Apply** computes something within each group. **Combine** assembles those results. You do not have to construct a separate DataFrame for every key. Keeping a GroupBy object lets you reuse the membership for several operations.

For a reduction, `as_index=True` normally places the grouping labels in the result index. Multiple labels give a MultiIndex. Choose `as_index=False` for ordinary columns you intend to join on later. With `sort=False`, observed groups appear in encounter order. Sorting group labels never sorts the visits inside each group. That distinction will matter when we accumulate values in Section $10.3$.

## Membership and counting

Two different kinds of absence deserve separate decisions. A missing key means a row exists but we lack its label. An unobserved category means a label exists in the declared vocabulary but has no corresponding rows. By default `dropna=True` excludes a row if any grouping key is missing. With `dropna=False`, missing values are retained as grouping labels. For categorical keys, `observed=True` reports observed combinations. Set it to `False` to request unused categories too. Multiple categorical keys can create a large grid. The [pandas groupby reference](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html) records the change to an observed-only default in pandas $3.0$.

Within a group, `size` counts rows, `count` counts nonmissing entries in a selected column, and `nunique` counts distinct nonmissing values by default. Passing `dropna=False` to `nunique` counts a missing marker as a distinct value for a uniform missing representation. That convention cannot tell you how many people the unidentified records represent.

If $G$ ranges over the groups, then each retained row contributes once to the sum
$$
\sum_G |G| = n_{\mathrm{retained}}.
$$
Audit the right-hand side against the original input. A discrepancy may be exactly the policy you intended, but you should be able to account for every excluded row.

> [!example] Example: A visitor ledger
> Six visits have region labels $[E,E,E,W,W,\text{missing}]$ and visitor IDs $[p,p,\text{missing},q,r,s]$ in order. Region $N$ is also valid. Report visits, identified visits, and distinct known visitors by region, retaining every visit and every valid region.

**Solution:** Give the region column a vocabulary so that pandas can distinguish an unused region from an unknown one.

```python
import pandas as pd

visits = pd.DataFrame({
    "region": pd.Categorical(["E", "E", "E", "W", "W", None],
                             categories=["E", "W", "N"]),
    "visitor": ["p", "p", None, "q", "r", "s"],
})
g = visits.groupby("region", observed=False, dropna=False)["visitor"]
ledger = pd.concat([g.size(), g.count(), g.nunique()], axis=1)
ledger.columns = ["visits", "identified", "people"]
assert ledger.visits.sum() == len(visits)
print(ledger)
```

Reading each row as visits, identified visits, and people, we obtain $E:(3,2,1)$, $W:(2,2,2)$, $N:(0,0,0)$, and the unknown region $(1,1,1)$. The repeated identifier changes the last count in $E$. The missing visitor reduces the middle count. The visit with a missing region still has a known visitor. $\blacksquare$

## 10.1 Exercises

### Problem 10.1.1: Two kinds of absence

> [!abstract] Problem Statement
> Rows of (branch, shift, worker) are $(A,D,u),(A,D,u),(A,N,\varnothing),(B,D,v),(\varnothing,N,w),(B,\varnothing,w)$. Here $\varnothing$ denotes missing data. Valid branches are $A,B,C$ and shifts are $D,N$. Produce a report for all valid combinations and a separate report for invalid keys. Give row counts, recorded workers, and distinct known workers in both. Reconcile the totals.

### Problem 10.1.2: The population of a report

> [!abstract] Problem Statement
> A table has one row per call. Grouping by channel gives $90$ calls and $64$ distinct known callers when counts are summed across groups. The complete table has $100$ calls and $53$ distinct known callers. Only the channel and caller columns can be missing. Construct data consistent with these observations under default grouping. Explain what can and cannot be concluded about repeat calls.

### Problem 10.1.3: A reproducible ordering contract

> [!abstract] Problem Statement
> Input (batch, station, sequence) records are $(b,2,7),(a,3,4),(b,1,9),(a,3,2),(b,2,6)$. Return one row per observed batch–station pair in first-appearance order, with both keys as columns and the sequence values as a list in ingestion order. Produce a second report with lexicographically ordered keys. Verify that the source table is unchanged.

### Problem 10.1.4: How many people?

> [!abstract] Problem Statement
> Region $A$ has known IDs $[p,q,p]$ and $3$ unidentified visits. Region $B$ has known IDs $[p,r]$ and $2$ unidentified visits. A person can visit repeatedly and across regions, and each known ID identifies exactly one distinct person. Derive sharp lower and upper bounds on the global number of people. Construct assignments attaining the bounds and give a general procedure for arbitrary regions.

---

# 10.2 Summarizing groups

If one team processes ten times as many requests as another, how much influence should it have on an overall success rate?

## A metric needs a denominator

With named aggregation each output name has a pair `(source_column, reduction)`. This lets one group calculation report a mean, a maximum, a count, and several other quantities without flattening a hierarchy of generated names afterward. For a quick exploratory table, `g["duration"].agg(["mean", "max"])` is convenient. For a durable report, name the values by what they measure.

If a measurement can be missing, make eligibility explicit. Let $e_i$ indicate that row $i$ is eligible and let $s_i$ indicate a confirmed success among eligible rows. A rate within group $g$ is
$$
r_g=\frac{\sum_{i\in g}s_i}{\sum_{i\in g}e_i}.
$$
A group's **share of all successes** uses the same numerator and a different denominator, $\sum_i s_i$. The first question asks how often a group succeeds. The second asks where successes occur. Either ratio is undefined when its denominator vanishes.

> [!warning] Empty sums
> The default sum of an all-missing numeric group can be zero. If zero would imply an actual observation, use `sum(min_count=1)` or carry an explicit observation count. Document the distinction between zero successes in known trials and no known trials.

> [!example] Example: Incomplete outcomes
> Attempts by queues $[A,A,A,B,B,C]$ have outcomes $[1,0,\text{missing},1,1,\text{missing}]$, where $1$ means success. Compute attempts, known outcomes, successes, success rate among known outcomes, and share of all confirmed successes for each queue.

**Solution:** Represent confirmed successes as a complete Boolean indicator while preserving the original nullable outcome to count known attempts.

```python
import pandas as pd

attempts = pd.DataFrame({
    "queue": list("AAABBC"),
    "outcome": pd.array([1, 0, None, 1, 1, None], dtype="Int64"),
})
summary = (
    attempts.assign(hit=attempts.outcome.eq(1).fillna(False))
    .groupby("queue", as_index=False)
    .agg(attempts=("hit", "size"), known=("outcome", "count"),
         successes=("hit", "sum"))
)
summary["rate"] = summary.successes / summary.known.where(summary.known.gt(0))
total = summary.successes.sum()
summary["share"] = summary.successes / total if total else pd.NA
print(summary)
```

Queue $A$ has $3$ attempts, $2$ known, and $1$ success. Its rate is $1/2$ and its share is $1/3$. Queue $B$ has $2$ known attempts, both successful, giving rate $1$ and share $2/3$. Queue $C$ contributes one attempt and no confirmed successes. Its share is zero and its rate is missing. $\blacksquare$

## Pooling and weighting

Imagine selecting a group uniformly and then a trial uniformly within that group. Compare this with drawing a trial uniformly from all trials. The second experiment gives large groups more influence. For $k$ nonempty groups with $n_g$ known trials and $s_g$ successes, the two expectations are
$$
\begin{aligned}
r_{\mathrm{equal}} &= \frac{1}{k}\sum_g r_g,\\
r_{\mathrm{pooled}} &= \frac{\sum_g s_g}{\sum_g n_g}
 = \sum_g \frac{n_g}{\sum_h n_h}r_g.
\end{aligned}
$$
This second expression also explains why a pooled rate can be reconstructed from counts. Rounding individual rates before pooling discards useful information.

For a general weighted mean, form $w_i x_i$ and sum it over the same valid rows as $w_i$. Divide the two sums. For frequency weights, reject negative values and require positive total weight. If $x_i$ is missing while its weight remains in the denominator, you have implicitly treated that observation as zero. Building the two columns explicitly usually makes the policy easier to inspect than a custom grouped function.

> [!example] Example: An apparent reversal
> System $A$ succeeds on $9$ of $10$ easy tasks and $36$ of $90$ hard tasks. System $B$ succeeds on $72$ of $90$ easy tasks and $3$ of $10$ hard tasks. Compare the systems within each difficulty, across all their tasks, and under a common equally balanced workload.

**Solution:** Preserve success and task counts. Calculate a row rate for the balanced comparison and use the original totals for the observed workload.

```python
import pandas as pd

runs = pd.DataFrame({
    "system": list("AABB"), "level": ["easy", "hard"] * 2,
    "wins": [9, 36, 72, 3], "tasks": [10, 90, 90, 10],
})
runs["rate"] = runs.wins / runs.tasks
rates = runs.groupby("system").agg(
    wins=("wins", "sum"), tasks=("tasks", "sum"), balanced=("rate", "mean")
)
rates["pooled"] = rates.wins / rates.tasks
print(rates)
```

Within the easy stratum $0.90>0.80$, and within the hard stratum $0.40>0.30$. Equal weighting gives $0.65$ for $A$ and $0.55$ for $B$. Yet the observed pooled rates are $0.45$ and $0.75$. This reversal, often called Simpson's paradox, occurs because each system faced a different mix. A deployment comparison needs a defensible workload distribution. $\blacksquare$

## 10.2 Exercises

### Problem 10.2.1: Unknown outcomes

> [!abstract] Problem Statement
> Records (team, eligible, outcome) are $(A,1,Y),(A,0,Y),(A,1,?),(B,1,N),(B,1,?),(C,0,N)$ where $?$ is unknown. For each team give the confirmed rate among eligible known outcomes, its share of all eligible confirmed successes, and sharp bounds on the eventual rate among all eligible rows. Specify every undefined entry.

### Problem 10.2.2: A weighted sensor report

> [!abstract] Problem Statement
> Readings (room, value, duration in minutes) are $(a,10,1),(a,20,3),(a,?,6),(b,8,0),(b,9,?),(c,7,-1)$. Unknowns are marked $?$ and negative durations are invalid. Build a duration-weighted report with an audit of excluded records, valid total durations, and the mean over all valid sensor-minutes. Preserve every room.

### Problem 10.2.3: Reconstructing totals

> [!abstract] Problem Statement
> Two regions publish success rates rounded to the nearest whole percent. They report $67\%$ on $150$ trials and $81\%$ on $210$ trials. Determine every compatible pooled rate and justify whether averaging the reported percentages can recover the precise pooled rate.

### Problem 10.2.4: Changing the workload

> [!abstract] Problem Statement
> Design two systems tested on two task types with positive integer trial counts and at least one success and one failure per cell. Each system must receive exactly $120$ trials. The first must lead by at least $5$ percentage points within each type yet trail by at least $15$ percentage points overall. Determine the range of differences under all common mixtures of the two task types.

---

# 10.3 Retaining row detail

What if every transaction needs the total for its own account beside it, while still preserving every original transaction?

## Choosing the output shape

An aggregation collapses groups. A transformation returns a value for each input row, in input order. A scalar returned per group is broadcast across that group's rows. A group filter evaluates one Boolean decision per group and normally retains all rows of the passing groups. A Boolean mask on the original table can instead keep only selected rows within each group.

| Need | Expression when `g = df.groupby("account")` | Expected output |
| --- | --- | --- |
| Total per account | `g["amount"].agg("sum")` | One number per group |
| Total alongside each row | `g["amount"].transform("sum")` | Input index and length |
| Accounts with multiple rows | `g.filter(lambda part: len(part) > 1)` | A subset of input rows |
| Custom result of varying shape | `g[["amount"]].apply(custom)` | Determined by the callable and combination rules |

Use `apply` when the output really requires custom logic. Inspect its index before assigning it back. `group_keys` controls whether group labels are added to the index for relevant combined results. In pandas $3$, grouping columns are excluded from the function input in [DataFrameGroupBy.apply](https://pandas.pydata.org/docs/reference/api/pandas.api.typing.DataFrameGroupBy.apply.html). Select the value columns explicitly and prefer built-in operations when they express the computation.

> [!example] Example: Each row's contribution
> In ingestion order, accounts $[a,b,a,c,b]$ have charges $[4,0,6,8,0]$ dollars. Attach each charge's fraction of its account total, preserving row identity. Separately retain accounts with at least two charges.

**Solution:** Broadcast each denominator before dividing. Keep the size rule separate from the rule for a well-defined fraction.

```python
import pandas as pd

charges = pd.DataFrame({"account": list("abacb"), "amount": [4, 0, 6, 8, 0]})
g = charges.groupby("account")
total = g.amount.transform("sum")
detail = charges.assign(fraction=charges.amount / total.where(total.gt(0)))
multiple = g.filter(lambda part: len(part) >= 2)
assert detail.index.equals(charges.index)
print(detail, multiple.index.tolist())
```

The fractions are $[0.4,\text{missing},0.6,1,\text{missing}]$. Rows $[0,1,2,4]$ survive the size rule. Account $b$ has multiple observations and a zero denominator. The two decisions are independent. $\blacksquare$

## Within-group order

A cumulative statistic needs an ordering contract. Within a group ordered by time, `cumcount()` gives the number of preceding rows and `cumsum()` includes the current value. If two rows share a timestamp, a record ID can break ties deterministically. That order has historical meaning only if the ID reflects what was known first.

Ranks answer a different question. With descending ranks and scores $[9,9,6]$, `method="min"` gives $[1,1,3]$, `"dense"` gives $[1,1,2]$, and `"average"` gives $[1.5,1.5,3]$. The `"first"` convention resolves ties in encounter order. To retain all ties at the boundary of the first $k$ places, use the minimum rank. To choose exactly $k$ rows when enough exist, define a total ordering and select the group's head. Exclude missing scores first if they may never qualify.

The [pandas grouping guide](https://pandas.pydata.org/docs/user_guide/groupby.html) distinguishes these row-preserving operations from reductions. Keep a unique row identifier when you need to restore the ingestion order after a sort.

> [!example] Example: Two orderings in one report
> Rows (team, turn, points) are $(x,3,5),(y,1,4),(x,1,5),(x,2,2),(y,2,4)$. Report each team's cumulative points through each turn in input order. Select one winner per team by points, breaking ties by earliest turn.

**Solution:** First sort for time. Only after attaching the cumulative totals do we sort for the contest.

```python
import pandas as pd

scores = pd.DataFrame({"team": list("xyxxy"), "turn": [3, 1, 1, 2, 2],
                       "points": [5, 4, 5, 2, 4]})
timeline = scores.sort_values(["team", "turn"])
timeline["running"] = timeline.groupby("team").points.cumsum()
board = timeline.sort_values(["team", "points", "turn"],
                             ascending=[True, False, True])
winners = board.groupby("team").head(1)
print(timeline.sort_index().running.tolist(), winners.index.tolist())
```

The running totals return to input order as $[12,4,5,7,8]$. Teams $x$ and $y$ select input rows $2$ and $1$ respectively using zero-based positions. Sorting by score first would have made the running totals describe a different history. $\blacksquare$

## 10.3 Exercises

### Problem 10.3.1: A group baseline

> [!abstract] Problem Statement
> Scores by group are $A:[3,5,7]$, $B:[8]$, and $C:[2,\varnothing,4]$, with $\varnothing$ missing. Attach to every row the mean of all other known scores in its group and its difference from that mean. Preserve the rows in their input order and state the undefined cases.

### Problem 10.3.2: At the selection boundary

> [!abstract] Problem Statement
> In input order, contestants $a,b,c,d,e,f,g$ belong to teams $[X,X,X,X,Y,Y,Y]$ with scores $[7,9,7,7,8,8,\varnothing]$ and elapsed seconds $[5,9,3,3,4,2,1]$. Unknown scores cannot qualify. Produce both the top two places including boundary ties and a roster of at most two per team, favoring shorter times and then alphabetical IDs. Return each result in original order.

### Problem 10.3.3: Credit limits

> [!abstract] Problem Statement
> Events (account, time, change) are $(a,3,-4),(b,2,5),(a,1,6),(b,1,-2),(a,2,7),(a,4,8)$. Both balances start at zero. For each account identify the first time the balance exceeds $10$, its largest balance, and the number of events strictly before its first crossing. Define the latter count as the full history length for a noncrossing account. Return the event table with the running balance attached.

### Problem 10.3.4: An unstable index

> [!abstract] Problem Statement
> A table with index $[2,2,1,1,2]$, team $[B,A,B,A,A]$, and points $[4,5,6,5,8]$ must gain within-team descending dense ranks and cumulative shares of team points in input order. An implementation sorts by team, computes per-group results, then assigns by index label. Construct a failure, implement a reliable alternative, and specify checks that detect row swaps even when the index labels agree.

---

# Skeleton Index

## 10.1 Forming groups

### The unit of a group

- Define the input and output grain of a grouped calculation.
- Describe split–apply–combine and explain what changes when another grouping key is added.
- Distinguish key order, row order, and index placement.

### Membership and counting

- Explain how missing keys, unobserved categories, and missing measurements affect a report.
- Distinguish group size, valid measurements, and distinct measurements.
- Derive a row-count reconciliation check.

**Example: A visitor ledger**

- Six visits have region labels $[E,E,E,W,W,\text{missing}]$ and visitor IDs $[p,p,\text{missing},q,r,s]$ in order. Region $N$ is also valid. Report visits, identified visits, and distinct known visitors by region, retaining every visit and every valid region.

### 10.1 Exercises

**Problem 10.1.1: Two kinds of absence**

- Rows of (branch, shift, worker) are $(A,D,u),(A,D,u),(A,N,\varnothing),(B,D,v),(\varnothing,N,w),(B,\varnothing,w)$. Here $\varnothing$ denotes missing data. Valid branches are $A,B,C$ and shifts are $D,N$. Produce a report for all valid combinations and a separate report for invalid keys. Give row counts, recorded workers, and distinct known workers in both. Reconcile the totals.

**Problem 10.1.2: The population of a report**

- A table has one row per call. Grouping by channel gives $90$ calls and $64$ distinct known callers when counts are summed across groups. The complete table has $100$ calls and $53$ distinct known callers. Only the channel and caller columns can be missing. Construct data consistent with these observations under default grouping. Explain what can and cannot be concluded about repeat calls.

**Problem 10.1.3: A reproducible ordering contract**

- Input (batch, station, sequence) records are $(b,2,7),(a,3,4),(b,1,9),(a,3,2),(b,2,6)$. Return one row per observed batch–station pair in first-appearance order, with both keys as columns and the sequence values as a list in ingestion order. Produce a second report with lexicographically ordered keys. Verify that the source table is unchanged.

**Problem 10.1.4: How many people?**

- Region $A$ has known IDs $[p,q,p]$ and $3$ unidentified visits. Region $B$ has known IDs $[p,r]$ and $2$ unidentified visits. A person can visit repeatedly and across regions, and each known ID identifies exactly one distinct person. Derive sharp lower and upper bounds on the global number of people. Construct assignments attaining the bounds and give a general procedure for arbitrary regions.

## 10.2 Summarizing groups

### A metric needs a denominator

- Explain named aggregation and derive a conditional rate from eligible observations.
- Distinguish an event rate from a share of events.
- Specify policies for missing outcomes and empty denominators.

**Example: Incomplete outcomes**

- Attempts by queues $[A,A,A,B,B,C]$ have outcomes $[1,0,\text{missing},1,1,\text{missing}]$, where $1$ means success. Compute attempts, known outcomes, successes, success rate among known outcomes, and share of all confirmed successes for each queue.

### Pooling and weighting

- Derive pooled and equal-group estimates and state the questions they answer.
- Explain how to handle weights and missing values in a weighted mean.
- Explain and diagnose a reversal between subgroup and pooled comparisons.

**Example: An apparent reversal**

- System $A$ succeeds on $9$ of $10$ easy tasks and $36$ of $90$ hard tasks. System $B$ succeeds on $72$ of $90$ easy tasks and $3$ of $10$ hard tasks. Compare the systems within each difficulty, across all their tasks, and under a common equally balanced workload.

### 10.2 Exercises

**Problem 10.2.1: Unknown outcomes**

- Records (team, eligible, outcome) are $(A,1,Y),(A,0,Y),(A,1,?),(B,1,N),(B,1,?),(C,0,N)$ where $?$ is unknown. For each team give the confirmed rate among eligible known outcomes, its share of all eligible confirmed successes, and sharp bounds on the eventual rate among all eligible rows. Specify every undefined entry.

**Problem 10.2.2: A weighted sensor report**

- Readings (room, value, duration in minutes) are $(a,10,1),(a,20,3),(a,?,6),(b,8,0),(b,9,?),(c,7,-1)$. Unknowns are marked $?$ and negative durations are invalid. Build a duration-weighted report with an audit of excluded records, valid total durations, and the mean over all valid sensor-minutes. Preserve every room.

**Problem 10.2.3: Reconstructing totals**

- Two regions publish success rates rounded to the nearest whole percent. They report $67\%$ on $150$ trials and $81\%$ on $210$ trials. Determine every compatible pooled rate and justify whether averaging the reported percentages can recover the precise pooled rate.

**Problem 10.2.4: Changing the workload**

- Design two systems tested on two task types with positive integer trial counts and at least one success and one failure per cell. Each system must receive exactly $120$ trials. The first must lead by at least $5$ percentage points within each type yet trail by at least $15$ percentage points overall. Determine the range of differences under all common mixtures of the two task types.

## 10.3 Retaining row detail

### Choosing the output shape

- Compare the result grain and indexing of aggregation, transformation, filtering, and arbitrary group application.
- Describe conditions under which normalized group contributions are defined.
- Explain how to check identity after broadcasting a summary.

**Example: Each row's contribution**

- In ingestion order, accounts $[a,b,a,c,b]$ have charges $[4,0,6,8,0]$ dollars. Attach each charge's fraction of its account total, preserving row identity. Separately retain accounts with at least two charges.

### Within-group order

- Describe how cumulative values depend on ordering.
- Compare rank conventions for tied observations.
- Design a deterministic top selection and specify its output order.

**Example: Two orderings in one report**

- Rows (team, turn, points) are $(x,3,5),(y,1,4),(x,1,5),(x,2,2),(y,2,4)$. Report each team's cumulative points through each turn in input order. Select one winner per team by points, breaking ties by earliest turn.

### 10.3 Exercises

**Problem 10.3.1: A group baseline**

- Scores by group are $A:[3,5,7]$, $B:[8]$, and $C:[2,\varnothing,4]$, with $\varnothing$ missing. Attach to every row the mean of all other known scores in its group and its difference from that mean. Preserve the rows in their input order and state the undefined cases.

**Problem 10.3.2: At the selection boundary**

- In input order, contestants $a,b,c,d,e,f,g$ belong to teams $[X,X,X,X,Y,Y,Y]$ with scores $[7,9,7,7,8,8,\varnothing]$ and elapsed seconds $[5,9,3,3,4,2,1]$. Unknown scores cannot qualify. Produce both the top two places including boundary ties and a roster of at most two per team, favoring shorter times and then alphabetical IDs. Return each result in original order.

**Problem 10.3.3: Credit limits**

- Events (account, time, change) are $(a,3,-4),(b,2,5),(a,1,6),(b,1,-2),(a,2,7),(a,4,8)$. Both balances start at zero. For each account identify the first time the balance exceeds $10$, its largest balance, and the number of events strictly before its first crossing. Define the latter count as the full history length for a noncrossing account. Return the event table with the running balance attached.

**Problem 10.3.4: An unstable index**

- A table with index $[2,2,1,1,2]$, team $[B,A,B,A,A]$, and points $[4,5,6,5,8]$ must gain within-team descending dense ranks and cumulative shares of team points in input order. An implementation sorts by team, computes per-group results, then assigns by index label. Construct a failure, implement a reliable alternative, and specify checks that detect row swaps even when the index labels agree.
