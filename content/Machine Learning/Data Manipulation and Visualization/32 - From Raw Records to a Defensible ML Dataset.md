# 32.1 Specifying the analysis

A bike-share operator wants to decide which docks to check before the morning rush. A developer can connect the telemetry feed, a scheduling service and a reporting database in an afternoon. The harder question is whether a row computed today describes what the dispatcher actually knew on a particular morning.

We will follow one synthetic study from raw messages to a data release. The immediate deliverable is a table that a future model could consume, plus evidence about its limits. The data are deliberately small enough to audit by hand. All Python blocks run independently in the [book environment](<Start Here.md>). The [complete study script](../../../tempp/Visualization/data_book_capstone/dispatch_study.py) connects the stages and reproduces both figures.

## The decision determines the population

At 08:00 UTC a dispatcher reviews each scheduled dock. A dock with no telemetry still needs a decision. A dock yet to open does not. Begin with the roster and record one row for each **dock and scheduled cutoff**, even if both downstream feeds are absent. Changing the starting table changes the population we can describe.

> [!abstract] Definition: Prediction point and outcome horizon
> The prediction point $t$ is the instant at which inputs must be available. The outcome horizon is the interval over which the eventual target is defined. Here $Y=1$ means a scheduled dock was empty at least once in $[t,t+2\text{ h})$. A certificate of uninterrupted availability gives $Y=0$. Without a certificate, $Y$ is unknown.

This target describes what happened under the dispatch policy in use. If a dispatcher replenished a dock, the observed outcome already reflects that decision. A fitted risk score would not by itself tell us which intervention would have prevented an outage. The study measures risk under recorded conditions.

Our synthetic roster covers July 1–12, 2025. A, B and C operate throughout. D opens on July 3. There are $3\cdot12+10=46$ scheduled opportunities. The integer key $j$ is a stable identifier that can have gaps. None of the generator's arithmetic is available as a predictive feature.

## Three clocks and a source contract

A reading describes the state at its event time $e$. It reaches the dispatcher at $s$. A separate audit finishes after the horizon at $f$. Sorting one of these timestamps cannot substitute for specifying all three.

| Source | Key and fields | Conditions on use |
| --- | --- | --- |
| Roster | Unique integer `j`, dock, UTC cutoff, day of study | Published before dispatch. The dock and cutoff also form a unique key. |
| Telemetry | Reading ID, dock, UTC event and arrival, integer bike count | Keep one copy of exact replays. Reject contradictions and impossible clocks. Quarantine counts outside $[0,5]$. |
| Certification | Unique roster ID, UTC finalization, binary outcome | An absent row leaves the target unknown. A present row must refer to a scheduled opportunity and certify the whole horizon. |

When joining data, write a clock rule beside the key rule. A reading can contribute only when

$$
t-60\text{ min}\le e<t,\qquad e\le s<t.
$$

Choose the greatest eligible $e$ per decision. The arrival constraint excludes late information even if the observation itself is old. The selection by event time prevents an older delayed reading from displacing a newer one. Require unique event times per dock after replay removal or define a revision policy first.

> [!warning] Two meanings of missing information
> A missing **feature** is a condition an online system may face. A missing **target** prevents a supervised comparison. In neither case is a zero a safe substitute. Zero bikes is a valid observed state and a negative certificate is evidence about an entire future interval.

> [!example] Example: The last observation before dispatch
> Three scheduled dock-mornings have cutoff 08:00 UTC. The tuples are (reading time, arrival time, bikes) on their respective dates. Dock A on July 1 has (07:10, 08:03, $2$) and (07:50, 08:03, $-1$). Dock B on July 1 has (07:10, 07:12, $3$) and two identical copies of (07:50, 07:52, $3$) with the same ID. Dock B on July 2 has (07:10, 07:12, $1$) and (07:50, 08:03, $5$). Use the latest event within the prior hour, including 07:00, known strictly before dispatch, with an integer count from $0$ to $5$. Only the B mornings have certified outcomes, both negative. Recover the count, age in minutes, missing-reading flag and outcome for each row. How many supervised rows are available?

**Solution:** For A both messages arrive too late, and one also fails the range check. For B on July 1 the duplicate carries no new information. On July 2 the arrival cutoff excludes the freshest measurement, so we have to go back to 07:10.

| Dock and date | Bikes | Age in minutes | No reading | Outcome |
| --- | ---: | ---: | --- | ---: |
| A, July 1 | Unknown | Unknown | True | Unknown |
| B, July 1 | $3$ | $10$ | False | $0$ |
| B, July 2 | $1$ | $50$ | False | $0$ |

There are three decisions and two supervised rows. The count of $1$ on July 2 tells us what was available at dispatch. It supplies no evidence of a future outage by itself. $\blacksquare$

## Decide how a result will be judged

Suppose the system will score familiar docks on later days. Splitting by date respects this deployment pattern. Repeated docks across dates are intentional. A claim about new docks would require a different holdout. Training uses July 1–7, validation uses July 8–9, and the test period is July 10–12. Freeze transformations before validation and policy choices before the first test prediction. In either case, a certificate still pending at the freeze time cannot guide the decision.

Prespecify the counters you will report. For each period, retain the number scheduled, the number with usable telemetry, the number certified and the number positive among certified. Also count the intersection of usable telemetry and certification. Those two conditions need not be independent. Reserve final-period outcomes for the retrospective audit after the rules are frozen.

## 32.1 Exercises

### Problem 32.1.1: The cutover instant

> [!abstract] Problem Statement
> A dispatch at 09:00 UTC uses the latest event in the preceding $20$ minutes, including the left endpoint, available strictly before dispatch. Events given as (event, availability, count) are (08:40, 08:42, $4$), (08:55, 09:00, $0$), (08:59, 09:01, $1$) and (09:00, 09:00, $3$). A verified outage begins at 09:00 and another at 09:30. Define the feature and a binary target for outages beginning from dispatch up to but excluding 09:30. Recompute both for a dispatch delayed by one minute with the same window lengths. State what a historical replay must retain.

### Problem 32.1.2: The denominator under expansion

> [!abstract] Problem Statement
> A city has docks A and B scheduled daily for June 1–4. C opens on June 3. B is removed from the June 4 schedule before that day's cutoff. A telemetry file has records for all dock-date pairs except A on June 2 and C on June 4, including records for docks outside their scheduled days. Certificates cover A on June 1–3, B on June 1–4 and C on June 4. Construct the eligible key set, distinguish the two kinds of missingness, identify out-of-scope certificates and reconcile the populations available for training under two explicit missing-feature policies.

### Problem 32.1.3: Conflicting histories

> [!abstract] Problem Statement
> Reports for one station arrive as (ID, event, received, value, revision) given by (a, 07:20, 07:21, $2$, $1$), (a, 07:20, 08:05, $4$, $2$), (b, 07:30, 07:45, $1$, $1$) and (b, 07:30, 07:45, $3$, $1$). Times are UTC on one day. Predictions run at 08:00 and 08:10 with a preceding-hour window. Design a deterministic policy for revisions and simultaneous contradictions. Compute both snapshots and specify the audit evidence needed to distinguish a replay from a correction.

### Problem 32.1.4: A label with a deadline

> [!abstract] Problem Statement
> Six decisions at noon on April 1–6 forecast incidents in the next $30$ hours, including noon and excluding the far endpoint. Final certificates arrive at 19:00 UTC on April 2, 4, 4, 5, 7 and 7 respectively. The model is fitted at noon April 5 and first used then. A second fit occurs at noon April 7. All times are UTC. Identify eligible training IDs at each fit. Specify an evaluation design for future decisions and explain which decisions could contaminate an earlier fit if certificates were joined by outcome date alone.

---

# 32.2 Building and auditing the pipeline

If next week's export contains the same messages in a different order, should a single feature move? This is a stronger test than reproducing the same result twice from one sorted file.

## From messages to a decision ledger

The small inputs fit in memory. pandas gives us named keys and explicit join checks. For a production archive, keep immutable, versioned raw extracts partitioned by receipt date and record an ingestion watermark. A receipt-day partition can contain earlier events. Push projections and date predicates into a scan only when you can explain why no eligible row falls outside the scan. A single small Parquet snapshot is adequate for our release.

The roster defines the left side of the final joins. The intermediate join from many readings to one scheduled morning lets us attach a decision ID before reducing the readings. Here every dock has at most one cutoff each UTC day and its lookback lies inside that day. A date join would be insufficient for overlapping dispatch windows.

> [!example] Example: Rebuilding the dispatch ledger
> Generate a synthetic July 1–12, 2025 study. Each day $d$ at 08:00 UTC schedule docks A through D indexed by $k=0,1,2,3$, omitting D on days $1,2$. Set $j=4(d-1)+k$. At ages $50,10$ minutes the readings respectively contain $(j+2)\bmod 6$ and $(2d+k)\bmod 6$ bikes, except the younger count is $-1$ when $7$ divides $j$. The older reading is late when $9$ divides $j$, the younger when $5$ divides $j$. Late readings arrive three minutes after cutoff, all others two minutes after the event. Replay the younger row once when $11$ divides $j$. IDs combine $j$ and age. A certificate is absent when $j\bmod8=3$ or $13$ divides $j$. Otherwise, at age $135$ minutes after cutoff it certifies an empty event in the next two hours after dispatch if $(2d+k)\bmod6\le1$ or $11$ divides $j$, and no event otherwise. Select the most recent valid count in $[0,5]$ from the previous hour, known strictly before cutoff. Keep every scheduled row. Use days $1$–$7$, $8$–$9$, and $10$–$12$ for training, validation, and testing respectively. Reconcile every stage, verify split timing and test invariance to source order.

**Solution:** Construct the three feeds separately. The generator knows which rows were delayed. The transformation only sees timestamps, values and source keys. This separation helps catch code that accidentally uses knowledge available only to the simulation.

```python
import pandas as pd

def sources():
    roster, readings, audits = [], [], []
    for day in range(1, 13):
        cutoff = pd.Timestamp("2025-07-01 08:00", tz="UTC") + pd.Timedelta(days=day-1)
        for k, dock in enumerate("ABCD"):
            if dock == "D" and day < 3:
                continue
            j = 4 * (day - 1) + k
            roster.append((j, dock, cutoff, day))
            for age, late, count in [
                (50, j % 9 == 0, (j + 2) % 6),
                (10, j % 5 == 0, -1 if j % 7 == 0 else (2*day + k) % 6)
            ]:
                event = cutoff - pd.Timedelta(minutes=age)
                seen = cutoff + pd.Timedelta(minutes=3) if late else event + pd.Timedelta(minutes=2)
                row = (f"{j}-{age}", dock, event, seen, count)
                readings.append(row)
                if age == 10 and j % 11 == 0:
                    readings.append(row)
            if j % 8 != 3 and j % 13 != 0:
                label = int((2*day + k) % 6 <= 1 or j % 11 == 0)
                audits.append((j, cutoff + pd.Timedelta(minutes=135), label))
    return (pd.DataFrame(roster, columns=["j", "dock", "cutoff", "day"]),
            pd.DataFrame(readings, columns=["rid", "dock", "event", "seen", "bikes"]),
            pd.DataFrame(audits, columns=["j", "finalized", "empty"]))

def build(roster, readings, audits):
    key = ["dock", "cutoff"]
    assert roster[key].notna().all().all() and not roster.duplicated(key).any()
    assert roster["j"].is_unique and roster["j"].notna().all()
    unique = readings.drop_duplicates()
    assert unique["rid"].is_unique and unique["rid"].notna().all()
    assert unique["seen"].ge(unique["event"]).all()
    assert not unique.duplicated(["dock", "event"]).any()
    assert pd.api.types.is_integer_dtype(unique["bikes"])
    valid = unique.loc[unique["bikes"].between(0, 5)].copy()
    valid["cutoff"] = valid["event"].dt.normalize() + pd.Timedelta(hours=8)
    matches = valid.merge(roster[key + ["j"]], on=key, validate="many_to_one", how="left")
    assert matches["j"].notna().all()
    age = (matches["cutoff"] - matches["event"]).dt.total_seconds() / 60
    eligible = age.gt(0) & age.le(60) & matches["seen"].lt(matches["cutoff"])
    latest = (matches.loc[eligible].sort_values("event").drop_duplicates("j", keep="last")
              [["j", "event", "seen", "bikes"]])
    panel = roster.merge(latest, on="j", how="left", validate="one_to_one")
    panel["age_min"] = (panel["cutoff"] - panel["event"]).dt.total_seconds() / 60
    panel["no_reading"] = panel["event"].isna()
    assert audits["j"].isin(roster["j"]).all() and audits["empty"].isin([0, 1]).all()
    panel = panel.merge(audits, on="j", how="left", validate="one_to_one")
    panel["empty"] = panel["empty"].astype("Int8")
    assert len(panel) == len(roster)
    assert (panel["empty"].isna() | panel["finalized"].ge(
        panel["cutoff"] + pd.Timedelta(hours=2))).all()
    panel["split"] = pd.cut(panel["day"], [0, 7, 9, 12], labels=["train", "valid", "test"])
    counts = [len(readings), len(unique), len(valid), int(eligible.sum()), len(latest)]
    return panel.sort_values("j").reset_index(drop=True), counts

inputs = sources()
panel, counts = build(*inputs)
shuffled = [f.sample(frac=1, random_state=31) for f in inputs]
again, _ = build(*shuffled)
pd.testing.assert_frame_equal(panel, again)
assert panel["age_min"].dropna().between(0, 60, inclusive="right").all()
assert panel["seen"].dropna().lt(panel.loc[panel["seen"].notna(), "cutoff"]).all()
for earlier, later in [("train", "valid"), ("valid", "test")]:
    assert (panel.loc[panel["split"] == earlier, "finalized"].max()
            < panel.loc[panel["split"] == later, "cutoff"].min())
print(counts, len(panel), int(panel["no_reading"].sum()))
print(panel.groupby("split", observed=True)["empty"].agg(["size", "count", "sum"]))
```

Read the counters in order. There are $97$ messages, $92$ distinct readings, $86$ valid counts and $72$ timely valid readings. The last reduction produces $44$ decisions with at least one usable reading. We changed the counting unit at that step. The difference $72-44$ represents valid older observations displaced by later eligible ones. Restoring the full roster leaves two mornings without readings.

| Split | Scheduled | Certified | Positive | Unknown target |
| --- | ---: | ---: | ---: | ---: |
| Train | $26$ | $20$ | $7$ | $6$ |
| Validation | $8$ | $7$ | $4$ | $1$ |
| Test | $12$ | $10$ | $3$ | $2$ |
| Total | $46$ | $37$ | $14$ | $9$ |

All earlier certified outcomes are available by the next period. A missing certificate remains missing. The test above would fail if a late certificate were accidentally used in an earlier frozen dataset. The shuffled inputs yield the same canonical rows and values. $\blacksquare$

The [pandas merge contract](https://pandas.pydata.org/docs/reference/api/pandas.merge.html) explains the distinction between enforcing cardinality and tracking membership. Even a valid many-to-one join can leave a reading unmatched. Our fixture treats such rows as errors. In an operational pipeline, route them to an exception table with source ID, rejection reason and run version.

## Fit once and carry the evidence through export

A usable delivery usually has two layers. Retain the decision ledger with raw observed values, event times, receipt times and certification dates for auditing. Build a serving projection with explicitly approved inputs. Keep the target available for supervised work while excluding it from the feature list.

Why store the missingness flag before filling a value? If the median happens to be a real observation, a downstream reader cannot distinguish a measured value from its replacement by inspecting the number. A flag preserves the distinction, but it does not establish that a model can use the flag reliably.

> [!example] Example: A portable feature table
> For July days $d=1,\ldots,12$ and docks indexed $k=0,\ldots,3$, omit $k=3$ on days $1,2$ and use $j=4(d-1)+k$. The accepted table contains count and age $((2d+k)\bmod6,10)$ when neither $5$ nor $7$ divides $j$. Otherwise it contains $((j+2)\bmod6,50)$ if $9$ does not divide $j$, and a missing pair in all remaining cases. The binary target is absent if $j\bmod8=3$ or $13$ divides $j$. Otherwise it equals $1$ exactly when $(2d+k)\bmod6\le1$ or $11$ divides $j$. Train on days $1$–$7$, validate on $8$–$9$, and test on $10$–$12$. Fit median replacement on certified training rows only. Retain a missingness flag, preserve unknown outcomes and verify a lossless in-memory Parquet round trip.

**Solution:** The following block rebuilds the small accepted snapshot independently so you can run it on its own. These arithmetic conditions describe a test fixture. A production transformation would read the accepted table from the preceding stage. The full study script checks this independent result against the actual ledger.

```python
from io import BytesIO
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

rows = []
for day in range(1, 13):
    for k, dock in enumerate("ABCD"):
        if dock == "D" and day < 3:
            continue
        j = 4 * (day - 1) + k
        if j % 5 and j % 7:
            bikes, age = (2*day + k) % 6, 10
        elif j % 9:
            bikes, age = (j + 2) % 6, 50
        else:
            bikes, age = None, None
        known = j % 8 != 3 and j % 13 != 0
        label = int((2*day + k) % 6 <= 1 or j % 11 == 0) if known else None
        rows.append((j, day, dock, bikes, age, label))

data = pd.DataFrame(rows, columns=["j", "day", "dock", "bikes", "age_min", "empty"])
data["empty"] = data["empty"].astype("Int8")
data["split"] = pd.cut(data["day"], [0, 7, 9, 12], labels=["train", "valid", "test"])
training = data["split"].eq("train") & data["empty"].notna()
medians = data.loc[training, ["bikes", "age_min"]].median()
assert medians.notna().all()
data["no_reading"] = data["bikes"].isna()
data[["bikes", "age_min"]] = data[["bikes", "age_min"]].fillna(medians)
features = ["bikes", "age_min", "no_reading"]
assert data[features].notna().all().all()
assert data["j"].is_unique and data["split"].notna().all()
audit = data.groupby("split", observed=True).agg(
    opportunities=("j", "size"), labeled=("empty", "count"),
    missing_readings=("no_reading", "sum"))
data["split"] = data["split"].astype("string")
table = pa.Table.from_pandas(data, preserve_index=False)
buf = BytesIO()
pq.write_table(table, buf, compression="zstd")
restored = pq.read_table(pa.BufferReader(buf.getvalue()))
assert table.schema.equals(restored.schema, check_metadata=True)
pd.testing.assert_frame_equal(data, restored.to_pandas(), check_exact=True)
print(medians.to_dict(), data.loc[data["no_reading"], "j"].tolist())
print(audit)
```

The fitted replacements are $3$ bikes and $10$ minutes. The two affected IDs are $0$ and $45$. ID $0$ has no certificate, so every supervised training row has a reading. ID $45$ does have a test certificate. This means our flag varies in the delivered table but has no variation in the supervised training subset. A model cannot learn the missing-reading effect from these training rows. Specify a fallback for that operating condition and evaluate it separately.

The [Arrow Parquet guide](https://arrow.apache.org/docs/python/parquet.html) describes how to write and read a table. Here the round trip checks the logical values and metadata. A file can pass that check while containing leaked features. Only the source-time and fitting checks address that separate risk. $\blacksquare$

## 32.2 Exercises

### Problem 32.2.1: A join you can reconcile

> [!abstract] Problem Statement
> A schedule lists keys $a,b,c,d$. Readings contribute $2,0,3,1$ eligible records by key, and certificates contribute $1,1,2,0$ records respectively. Two certificates for $c$ disagree. Compute row counts and key multiplicities for successive left joins of the raw tables. Design a pipeline that yields a unique serving row for every key and withholds disputed outcomes. State how tie-breaking and conflict handling can be tested independently.

### Problem 32.2.2: A transformation with no training support

> [!abstract] Problem Statement
> The training records (count, age, certified) are $(2,12,0)$, $(4,20,0)$ and two copies of $(?, ?,1)$ belonging to separate keys. Validation has $(3,18,1)$ and test has $(1,7,1)$. Policy requires any learned replacement to use certified training rows only. Design a valid release decision, describe the resulting feature schema, and specify tests that distinguish an unsupported transformation from a numerical error. Reconsider your decision if a certified training row $(0,5,1)$ becomes available before fitting.

### Problem 32.2.3: Audit across file boundaries

> [!abstract] Problem Statement
> Three files contain decision IDs $[1,2,3]$, $[3,4]$ and $[5,6]$. The records for $3$ match in all fields except the stored age, $15$ in a minutes file and $900$ in a seconds file. A later file contains $[2,7]$ with a changed outcome for $2$ and no revision identifier. Design a canonical schema, ingestion and rejection policy, reproducible partition layout, and an audit that distinguishes identical replays from corrections. Give the resulting counts under your policy and specify what happens on a repeated run.

### Problem 32.2.4: Two engines, one definition

> [!abstract] Problem Statement
> A station emits (time, seen, bikes) at (07:10, 07:11, $2$), (07:45, 08:04, $4$), (07:48, 07:49, $0$) and (08:00, 08:00, $3$). An inactive second station has no readings but remains on the schedule. Both have decisions at 08:00 and 08:05 UTC. Choose the latest event in the preceding hour that arrived strictly before each decision, excluding events at decision time. Implement equivalent pandas and DuckDB pipelines. Demonstrate agreement on keys, nulls, ages and counts under arbitrary row order. Propose a fair timing protocol as the number of stations grows.

---

# 32.3 Communicating and defending the result

A reviewer notices that dock D looks unusually reliable. What would you need to know before changing the replenishment schedule? A useful report makes the limits of the comparison as easy to see as the point estimate.

## When a denominator goes missing

Consider the retrospective report after all decisions and test rules have been frozen. Let $n$ denote scheduled mornings, $k$ the number certified and $p$ the number of certified positives. The rate $p/k$ describes the certified subset when $k>0$. It can differ substantially from the unknown event share over the full schedule.

> [!theorem] Sharp bounds for a partly observed binary outcome
> For $n>0$ scheduled outcomes with $0\le p\le k\le n$, the full-schedule share $R$ satisfies
> $$
> \frac{p}{n}\le R\le\frac{p+n-k}{n}.
> $$
> Both endpoints can occur when no further restrictions are imposed on the missing outcomes.

**Proof:** Call the number of positives among missing outcomes $u$. Then

$$
\begin{aligned}
0&\le u\le n-k,\\
R&=\frac{p+u}{n}.
\end{aligned}
$$

Assigning every unknown outcome a negative value attains the lower endpoint. Assigning every one a positive value attains the upper endpoint. Each assignment agrees with the certified records. $\blacksquare$

For a finite schedule, the feasible shares come in steps of $1/n$. A horizontal bar conveniently displays their extent. Its width is $(n-k)/n$, the proportion still unresolved. When $k=0$, omit the point and show the entire feasible range. When $k=n$, the range collapses. Neither case tells us how stable the rate will be next month.

> [!example] Example: The limits of the dock ranking
> For July 1–12, 2025 the triples (scheduled mornings, certified mornings, mornings certified empty at least once during 08:00–10:00 UTC) are A $(12,11,4)$, B $(12,11,4)$, C $(12,11,5)$ and D $(10,4,1)$. Plot the certified rates and the range of all-scheduled rates compatible with unknown binary outcomes. Can D be ranked safest? Compute the citywide range if every scheduled morning has equal weight.

**Solution:** Put both quantities on one horizontal scale. We can draw the ranges using [Matplotlib horizontal segments](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.hlines.html). A separate column preserves the denominators that determine their widths.

```python
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

counts = pd.DataFrame(
    [(12, 11, 4), (12, 11, 4), (12, 11, 5), (10, 4, 1)],
    columns=["scheduled", "known", "positive"], index=list("ABCD"))
n, k, p = counts["scheduled"], counts["known"], counts["positive"]
assert ((0 <= p) & (p <= k) & (k <= n) & (k > 0)).all()
low, high, observed = p / n, (p + n - k) / n, p / k
fig = Figure(figsize=(10.4, 4.8), facecolor="#121212")
ax = fig.add_axes([.11, .17, .69, .60], facecolor="#121212")
white, muted, cyan, gold = "#FFFFFF", "#CBD5E1", "#38BDF8", "#FACC15"
y = list(range(len(counts)))
ax.set(xlim=(-.025, .75), ylim=(3.55, -.55), yticks=y, yticklabels=counts.index)
ax.set_xticks([i / 10 for i in range(8)])
ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
ax.grid(axis="x", color="#475569", alpha=.5)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis="both", colors=muted, length=0, labelsize=12, pad=9)
ax.hlines(y, low, high, color=cyan, linewidth=5, label="Possible share over all mornings")
ax.scatter(observed, y, s=120, facecolor=gold, edgecolor="#121212",
           linewidth=1.7, zorder=3, label="Share among certified mornings")
for i, (known, total) in enumerate(zip(k, n)):
    ax.text(1.11, i, f"{known} / {total}", transform=ax.get_yaxis_transform(),
            color=white, va="center", ha="center", fontsize=12)
ax.text(1.11, 1.035, "Certified", transform=ax.transAxes, color=muted,
        fontsize=11, ha="center")
fig.text(.07, .915, "How often was a dock empty between 08:00 and 10:00 UTC?",
         fontsize=17, weight="bold", color=white)
fig.legend(loc="upper left", bbox_to_anchor=(.06, .89), ncol=2,
           frameon=False, labelcolor=muted, fontsize=11)
fig.text(.07, .035, "July 1–12, 2025   ·   Synthetic data   ·   Bars span all assignments of missing outcomes.",
         color=muted, fontsize=10)
print(pd.DataFrame({"low": low, "known_rate": observed, "high": high}).round(3))
```

Before ranking the docks, compare the width of each bar with the coverage in the last column.

> [!figure] Visualization: Figure 32.1 — Empty-event rates and missing certificates
> ![[dmv-32-coverage.webp]]
> Each dot gives the share of certified mornings with at least one empty event. Each bar spans the possible rates across all scheduled mornings. Dock $D$ has the widest range because only $4$ of its $10$ mornings have certificates.

D has a certified rate of $1/4$, but its six outstanding outcomes place its full-schedule share anywhere from $1/10$ to $7/10$ in increments of $1/10$. It could have the lowest or highest share. Across the city we know of $14$ positives and $9$ unresolved mornings out of $46$. The full-schedule range is $[14/46,23/46]$, roughly $30.4\%$ to $50\%$. The certified rate $14/37$ answers a different question.

These are logical bounds on an observed period. They do not provide sampling confidence or a forecast. The same docks recur across dates and demand can be shared across sites. Any inference to future mornings would require assumptions about those dependencies and future demand. $\blacksquare$

## Sensitivity to an operational rule

The fixed figure answers a question about outcome coverage. An interactive view can show how a change in a feature rule changes the population entering a descriptive statistic. Here we deliberately return to training data only. The analysis would be run before validation if it informed a real policy decision.

> [!example] Example: The cost of a fresher reading
> For $26$ training dock-mornings, allowing readings up to $60$ minutes old gives $25$ with readings, of which $20$ have certificates and $7$ show an empty event. A $30$-minute limit gives $18$, $13$ and $5$ respectively. The stricter group is nested inside the other. Build a control that switches between eligibility rules and displays both coverage and the conditional event rate. Interpret the change and quantify the evidence in the removed certified group.

**Solution:** Use one trace per rule. Fix the axis and update its visible bars and the title together. The [Plotly button interface](https://plotly.com/python/custom-buttons/) supports changing traces and layout in one action.

```python
import pandas as pd
import plotly.graph_objects as go

review = pd.DataFrame({
    "window": ["60 min", "30 min"],
    "available": [25, 18], "certified": [20, 13], "events": [7, 5]
})
review["rate"] = review["events"] / review["certified"]
fig = go.Figure()
for i, row in review.iterrows():
    values = [26, row.available, row.certified, row.events]
    fig.add_trace(go.Bar(
        x=["Scheduled", "With reading", "Also certified", "Empty event"],
        y=values, visible=(i == 0), text=values, textposition="outside",
        marker_color=["#94A3B8", "#38BDF8", "#2DD4BF", "#FACC15"],
        hovertemplate="%{x} · %{y} mornings<extra></extra>"))
buttons = [dict(label=row.window, method="update", args=[
    {"visible": [j == i for j in review.index]},
    {"title.text": f"Readings up to {row.window} old · {row.rate:.1%} observed rate"}
]) for i, row in review.iterrows()]
fig.update_layout(
    template="plotly_dark", paper_bgcolor="#121212", plot_bgcolor="#121212",
    title="Readings up to 60 min old · 35.0% observed rate", font_size=15,
    showlegend=False, yaxis=dict(range=[0, 30], title="Training dock-mornings"),
    margin=dict(t=150, b=85), bargap=.36,
    updatemenus=[dict(type="buttons", direction="right", x=0, xanchor="left",
                      y=1, yanchor="bottom", pad=dict(b=14),
                      buttons=buttons, bgcolor="#24344B",
                      showactive=False, font_color="#FFFFFF")])
print(review["rate"].round(4).tolist())
```

Compare the two rules at each stage of selection before looking at the final rates.

> [!figure] Visualization: Figure 32.2 — Training coverage by maximum reading age
> ![[dmv-32-age-rules.webp]]
> Follow each color from scheduled mornings down to empty events. The denominator for each rate is the number of mornings with both a qualifying reading and a certificate. That number changes when the age limit changes.
>
> [Explore Figure 32.2 offline](age_rules.html). Switch the age limit to see the counts and the observed rate in the title update together.

The observed rate moves from $7/20=35\%$ to $5/13\approx38.5\%$. The stricter filter removes seven certified mornings, two positive and five negative. Their rate $2/7$ was below that of the retained group. No individual outcome had to change for the proportion to rise. Losing seven usable observations is a cost. A higher proportion alone supplies no evidence of improved predictive performance. $\blacksquare$

## The release packet

A colleague should be able to rebuild the table without guessing which columns were known at dispatch. Deliver the following dictionary with the serving projection.

| Field | Meaning and type | Permitted use |
| --- | --- | --- |
| `j` | Integer decision key | Join back to the ledger. Never expose the synthetic ID arithmetic as a predictor. |
| `day`, `dock` | July day and scheduled dock code | Reconstruct the cutoff under this study's UTC contract and audit coverage. |
| `bikes` | Floating-point count of available bikes after replacement | First model input. Use training median $3$ when missing. |
| `age_min` | Floating-point minutes since the selected observation, after replacement | Second input. Use training median $10$ when missing. |
| `no_reading` | Boolean captured before replacement | Third input and fallback indicator. |
| `empty` | Nullable binary integer | Retrospective outcome only. Exclude unknown targets from supervised scoring. |
| `split` | Training, validation or test period tag | Control which rows may be used at each stage. |

Keep timestamps and source versions in the audit ledger. Supply the raw inputs or generator, versioned build code, dependency versions, fit cutoff, fitted constants, feature order, split boundaries, rejection counts, equality checks and figure captions. In a live system, archive each run's source snapshot and release identifier together. A later corrected extract should produce a newly identifiable report.

To reproduce this study, use the environment in [Start Here](<Start Here.md>). Run the following from the repository root with the required packages installed in `visuals`.

```bash
cd tempp/Visualization/data_book_capstone
conda run -n visuals env MPLBACKEND=Agg MPLCONFIGDIR=./mpl python dispatch_study.py
```

The script generates the inputs, validates the two constructions of the accepted snapshot, tests Parquet in memory and exports the two views. A release job would additionally persist the validated buffer and its manifest. The study deliberately leaves no separate database to maintain.

> [!summary] Decision memo
> Release this synthetic dataset for pipeline testing. Retain all scheduled mornings and report certificate coverage beside every outcome rate. Investigate the six unresolved mornings at D before making a reliability ranking. Establish a fallback for missing telemetry before deployment. No model has been evaluated, and the data do not establish which intervention would prevent an outage.

## 32.3 Exercises

### Problem 32.3.1: Two ways to weight a city

> [!abstract] Problem Statement
> Dock X has $80$ scheduled mornings, $60$ certified and $12$ positive. Dock Y has $20$ scheduled, $10$ certified and $6$ positive. Compare the pooled certified rate with a uniform mean of dock-specific certified rates. For the entire schedule, derive sharp bounds under equal morning weights and equal dock weights. Design a caption that prevents a reader from mistaking one target population for the other.

### Problem 32.3.2: A claim about ranking

> [!abstract] Problem Statement
> Station P has $30$ scheduled days, $26$ known outcomes and $7$ events. Station Q has $30$ scheduled days, $18$ known outcomes and $2$ events. Unknown outcomes are binary. Determine which strict rankings and ties remain possible. A reviewer can recover exactly five outstanding outcomes from one station. Decide which station can supply them and characterize the rankings still possible for every feasible recovery result. State what the review cannot establish about future days.

### Problem 32.3.3: An offline report for two audiences

> [!abstract] Problem Statement
> A private table has $600$ dispatches, exact addresses, event times, driver IDs, station groups and binary outcomes. A public report may disclose only group-week aggregates from cells of at least $20$ dispatches. Users request group, week, and outcome controls, grand totals and a public offline HTML file. Explain how a suppressed cell might be inferred. Design static and interactive deliverables, specify which requests can be supported under a defensible disclosure policy and provide tests for release, including the serialized payload.

### Problem 32.3.4: Independent capstone — delayed parcel handoffs

> [!abstract] Problem Statement
> Predict whether a scheduled parcel handoff misses its promise. Generate a closed synthetic study in UTC for February 1–20, 2025. For day $d=1,\ldots,20$ and depot $k=0,\ldots,4$ schedule one handoff at 16:00, omitting depot $4$ before day $6$. Use $i=5(d-1)+k$. Predict at 14:00. For each scheduled handoff create three queue readings at ages $90,40,5$ minutes, indexed $r=0,1,2$, with values $(3i+7r)\bmod31$. Replace the value by $-1$ if $(i+2r)\bmod17=0$. Arrival lag is $50$ minutes when $(i+r)\bmod6=0$, otherwise $3$ minutes. Replay the $r=1$ record once whenever $8$ divides $i$ using the same ID $(i,r)$. Valid counts are integers from $0$ through $30$. The operational policy allows observations within the preceding $90$ minutes, including the left endpoint, available strictly before prediction. The actual handoff occurs $(7i+3k)\bmod51$ minutes after 15:40. A miss means strictly after 16:00. The only outcome source is a certificate containing the actual time. It is absent when $9$ divides $i$ and otherwise arrives at 09:00 the next day, except when $7$ divides $i$ it arrives at 17:00 two days later. The study closes February 23 at noon. Use days $1$–$12$ for fitting, $13$–$16$ for validation and $17$–$20$ for a final holdout. Fit immediately before the first validation prediction and freeze all choices before the first holdout prediction. Deliver a source contract, reproducible raw generator, point-in-time feature table with at least two justified summaries and a missingness policy, split-aware certificate audit, quality tests, Parquet round trip, and a second implementation of one critical transformation. Compare the operational age limit with $45$ minutes using development data. Provide a static figure and a shareable interactive view, bounds for incomplete outcomes, a defensible decision memo, a dictionary, and rerun instructions. Establish which claims your evidence supports. Do not train a model.

---

# Skeleton Index

## 32.1 Specifying the analysis

### The decision determines the population

- Define the decision, population, observation unit, natural key, prediction point and outcome horizon.
- Explain how the starting relation changes the interpretation of a report.
- Distinguish prediction under the recorded policy from claims about an intervention.

### Three clocks and a source contract

- State the contracts and quality checks for each input.
- Derive the eligibility and selection rules for historical readings.
- Explain how to handle exact replays, revisions, contradictory histories and absent evidence.

**Example: The last observation before dispatch**

- Three scheduled dock-mornings have cutoff 08:00 UTC. The tuples are (reading time, arrival time, bikes) on their respective dates. Dock A on July 1 has (07:10, 08:03, $2$) and (07:50, 08:03, $-1$). Dock B on July 1 has (07:10, 07:12, $3$) and two identical copies of (07:50, 07:52, $3$) with the same ID. Dock B on July 2 has (07:10, 07:12, $1$) and (07:50, 08:03, $5$). Use the latest event within the prior hour, including 07:00, known strictly before dispatch, with an integer count from $0$ to $5$. Only the B mornings have certified outcomes, both negative. Recover the count, age in minutes, missing-reading flag and outcome for each row. How many supervised rows are available?

### Decide how a result will be judged

- Choose a split strategy for a given deployment population and justify each freeze point.
- Specify counters that reveal the coverage of the training and evaluation populations.

### 32.1 Exercises

**Problem 32.1.1: The cutover instant**

- A dispatch at 09:00 UTC uses the latest event in the preceding $20$ minutes, including the left endpoint, available strictly before dispatch. Events given as (event, availability, count) are (08:40, 08:42, $4$), (08:55, 09:00, $0$), (08:59, 09:01, $1$) and (09:00, 09:00, $3$). A verified outage begins at 09:00 and another at 09:30. Define the feature and a binary target for outages beginning from dispatch up to but excluding 09:30. Recompute both for a dispatch delayed by one minute with the same window lengths. State what a historical replay must retain.

**Problem 32.1.2: The denominator under expansion**

- A city has docks A and B scheduled daily for June 1–4. C opens on June 3. B is removed from the June 4 schedule before that day's cutoff. A telemetry file has records for all dock-date pairs except A on June 2 and C on June 4, including records for docks outside their scheduled days. Certificates cover A on June 1–3, B on June 1–4 and C on June 4. Construct the eligible key set, distinguish the two kinds of missingness, identify out-of-scope certificates and reconcile the populations available for training under two explicit missing-feature policies.

**Problem 32.1.3: Conflicting histories**

- Reports for one station arrive as (ID, event, received, value, revision) given by (a, 07:20, 07:21, $2$, $1$), (a, 07:20, 08:05, $4$, $2$), (b, 07:30, 07:45, $1$, $1$) and (b, 07:30, 07:45, $3$, $1$). Times are UTC on one day. Predictions run at 08:00 and 08:10 with a preceding-hour window. Design a deterministic policy for revisions and simultaneous contradictions. Compute both snapshots and specify the audit evidence needed to distinguish a replay from a correction.

**Problem 32.1.4: A label with a deadline**

- Six decisions at noon on April 1–6 forecast incidents in the next $30$ hours, including noon and excluding the far endpoint. Final certificates arrive at 19:00 UTC on April 2, 4, 4, 5, 7 and 7 respectively. The model is fitted at noon April 5 and first used then. A second fit occurs at noon April 7. All times are UTC. Identify eligible training IDs at each fit. Specify an evaluation design for future decisions and explain which decisions could contaminate an earlier fit if certificates were joined by outcome date alone.

## 32.2 Building and auditing the pipeline

### From messages to a decision ledger

- Justify a choice of execution engine, storage layout and scan boundaries.
- Specify the identity and unit of a row at every transformation.
- Explain the tests required to establish temporal validity, join correctness and reproducibility.

**Example: Rebuilding the dispatch ledger**

- Generate a synthetic July 1–12, 2025 study. Each day $d$ at 08:00 UTC schedule docks A through D indexed by $k=0,1,2,3$, omitting D on days $1,2$. Set $j=4(d-1)+k$. At ages $50,10$ minutes the readings respectively contain $(j+2)\bmod 6$ and $(2d+k)\bmod 6$ bikes, except the younger count is $-1$ when $7$ divides $j$. The older reading is late when $9$ divides $j$, the younger when $5$ divides $j$. Late readings arrive three minutes after cutoff, all others two minutes after the event. Replay the younger row once when $11$ divides $j$. IDs combine $j$ and age. A certificate is absent when $j\bmod8=3$ or $13$ divides $j$. Otherwise, at age $135$ minutes after cutoff it certifies an empty event in the next two hours after dispatch if $(2d+k)\bmod6\le1$ or $11$ divides $j$, and no event otherwise. Select the most recent valid count in $[0,5]$ from the previous hour, known strictly before cutoff. Keep every scheduled row. Use days $1$–$7$, $8$–$9$, and $10$–$12$ for training, validation, and testing respectively. Reconcile every stage, verify split timing and test invariance to source order.

- Distinguish cardinality guarantees from membership checks and define an exception-handling policy.

### Fit once and carry the evidence through export

- Define the roles of the audit ledger and serving projection.
- Specify how to fit, preserve and apply a replacement policy and evaluate its support.

**Example: A portable feature table**

- For July days $d=1,\ldots,12$ and docks indexed $k=0,\ldots,3$, omit $k=3$ on days $1,2$ and use $j=4(d-1)+k$. The accepted table contains count and age $((2d+k)\bmod6,10)$ when neither $5$ nor $7$ divides $j$. Otherwise it contains $((j+2)\bmod6,50)$ if $9$ does not divide $j$, and a missing pair in all remaining cases. The binary target is absent if $j\bmod8=3$ or $13$ divides $j$. Otherwise it equals $1$ exactly when $(2d+k)\bmod6\le1$ or $11$ divides $j$. Train on days $1$–$7$, validate on $8$–$9$, and test on $10$–$12$. Fit median replacement on certified training rows only. Retain a missingness flag, preserve unknown outcomes and verify a lossless in-memory Parquet round trip.

- Explain what a successful round trip establishes and which guarantees require independent evidence.

### 32.2 Exercises

**Problem 32.2.1: A join you can reconcile**

- A schedule lists keys $a,b,c,d$. Readings contribute $2,0,3,1$ eligible records by key, and certificates contribute $1,1,2,0$ records respectively. Two certificates for $c$ disagree. Compute row counts and key multiplicities for successive left joins of the raw tables. Design a pipeline that yields a unique serving row for every key and withholds disputed outcomes. State how tie-breaking and conflict handling can be tested independently.

**Problem 32.2.2: A transformation with no training support**

- The training records (count, age, certified) are $(2,12,0)$, $(4,20,0)$ and two copies of $(?, ?,1)$ belonging to separate keys. Validation has $(3,18,1)$ and test has $(1,7,1)$. Policy requires any learned replacement to use certified training rows only. Design a valid release decision, describe the resulting feature schema, and specify tests that distinguish an unsupported transformation from a numerical error. Reconsider your decision if a certified training row $(0,5,1)$ becomes available before fitting.

**Problem 32.2.3: Audit across file boundaries**

- Three files contain decision IDs $[1,2,3]$, $[3,4]$ and $[5,6]$. The records for $3$ match in all fields except the stored age, $15$ in a minutes file and $900$ in a seconds file. A later file contains $[2,7]$ with a changed outcome for $2$ and no revision identifier. Design a canonical schema, ingestion and rejection policy, reproducible partition layout, and an audit that distinguishes identical replays from corrections. Give the resulting counts under your policy and specify what happens on a repeated run.

**Problem 32.2.4: Two engines, one definition**

- A station emits (time, seen, bikes) at (07:10, 07:11, $2$), (07:45, 08:04, $4$), (07:48, 07:49, $0$) and (08:00, 08:00, $3$). An inactive second station has no readings but remains on the schedule. Both have decisions at 08:00 and 08:05 UTC. Choose the latest event in the preceding hour that arrived strictly before each decision, excluding events at decision time. Implement equivalent pandas and DuckDB pipelines. Demonstrate agreement on keys, nulls, ages and counts under arbitrary row order. Propose a fair timing protocol as the number of stations grows.

## 32.3 Communicating and defending the result

### When a denominator goes missing

- Define the populations underlying the reported proportions.
- State and prove sharp bounds for a partly observed binary outcome.
- Describe the feasible shares and their graphical representation at the limits of coverage.

**Example: The limits of the dock ranking**

- For July 1–12, 2025 the triples (scheduled mornings, certified mornings, mornings certified empty at least once during 08:00–10:00 UTC) are A $(12,11,4)$, B $(12,11,4)$, C $(12,11,5)$ and D $(10,4,1)$. Plot the certified rates and the range of all-scheduled rates compatible with unknown binary outcomes. Can D be ranked safest? Compute the citywide range if every scheduled morning has equal weight.

- Explain how the certification counts constrain the range of possible rates at each dock.
- Explain which assumptions are needed to extend the study's findings to future observations.

### Sensitivity to an operational rule

- Design a sensitivity comparison under a frozen evaluation protocol.

**Example: The cost of a fresher reading**

- For $26$ training dock-mornings, allowing readings up to $60$ minutes old gives $25$ with readings, of which $20$ have certificates and $7$ show an empty event. A $30$-minute limit gives $18$, $13$ and $5$ respectively. The stricter group is nested inside the other. Build a control that switches between eligibility rules and displays both coverage and the conditional event rate. Interpret the change and quantify the evidence in the removed certified group.

- Identify the population represented at each stage of the coverage chart and justify the denominator of the reported rate.

### The release packet

- Reconstruct the field dictionary and specify permissible uses at serving and evaluation time.
- Specify the evidence, artifacts, operating instructions and version records required for independent reproduction.
- Write and defend a decision memo for the study.

### 32.3 Exercises

**Problem 32.3.1: Two ways to weight a city**

- Dock X has $80$ scheduled mornings, $60$ certified and $12$ positive. Dock Y has $20$ scheduled, $10$ certified and $6$ positive. Compare the pooled certified rate with a uniform mean of dock-specific certified rates. For the entire schedule, derive sharp bounds under equal morning weights and equal dock weights. Design a caption that prevents a reader from mistaking one target population for the other.

**Problem 32.3.2: A claim about ranking**

- Station P has $30$ scheduled days, $26$ known outcomes and $7$ events. Station Q has $30$ scheduled days, $18$ known outcomes and $2$ events. Unknown outcomes are binary. Determine which strict rankings and ties remain possible. A reviewer can recover exactly five outstanding outcomes from one station. Decide which station can supply them and characterize the rankings still possible for every feasible recovery result. State what the review cannot establish about future days.

**Problem 32.3.3: An offline report for two audiences**

- A private table has $600$ dispatches, exact addresses, event times, driver IDs, station groups and binary outcomes. A public report may disclose only group-week aggregates from cells of at least $20$ dispatches. Users request group, week, and outcome controls, grand totals and a public offline HTML file. Explain how a suppressed cell might be inferred. Design static and interactive deliverables, specify which requests can be supported under a defensible disclosure policy and provide tests for release, including the serialized payload.

**Problem 32.3.4: Independent capstone — delayed parcel handoffs**

- Predict whether a scheduled parcel handoff misses its promise. Generate a closed synthetic study in UTC for February 1–20, 2025. For day $d=1,\ldots,20$ and depot $k=0,\ldots,4$ schedule one handoff at 16:00, omitting depot $4$ before day $6$. Use $i=5(d-1)+k$. Predict at 14:00. For each scheduled handoff create three queue readings at ages $90,40,5$ minutes, indexed $r=0,1,2$, with values $(3i+7r)\bmod31$. Replace the value by $-1$ if $(i+2r)\bmod17=0$. Arrival lag is $50$ minutes when $(i+r)\bmod6=0$, otherwise $3$ minutes. Replay the $r=1$ record once whenever $8$ divides $i$ using the same ID $(i,r)$. Valid counts are integers from $0$ through $30$. The operational policy allows observations within the preceding $90$ minutes, including the left endpoint, available strictly before prediction. The actual handoff occurs $(7i+3k)\bmod51$ minutes after 15:40. A miss means strictly after 16:00. The only outcome source is a certificate containing the actual time. It is absent when $9$ divides $i$ and otherwise arrives at 09:00 the next day, except when $7$ divides $i$ it arrives at 17:00 two days later. The study closes February 23 at noon. Use days $1$–$12$ for fitting, $13$–$16$ for validation and $17$–$20$ for a final holdout. Fit immediately before the first validation prediction and freeze all choices before the first holdout prediction. Deliver a source contract, reproducible raw generator, point-in-time feature table with at least two justified summaries and a missingness policy, split-aware certificate audit, quality tests, Parquet round trip, and a second implementation of one critical transformation. Compare the operational age limit with $45$ minutes using development data. Provide a static figure and a shareable interactive view, bounds for incomplete outcomes, a defensible decision memo, a dictionary, and rerun instructions. Establish which claims your evidence supports. Do not train a model.

