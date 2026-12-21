# 12.1 Representing time

A shift begins at local noon and ends at local noon tomorrow. Has a full day of elapsed time passed? To answer, you need to know what kind of day the question means.

Run the examples in order in a fresh Python session. Tested with Python $3.11.15$, pandas $3.1.0$, and NumPy $2.4.6$.

## Instants, spans, and durations

A timestamp denotes a point on a timeline. With a time zone it identifies an instant. A naive timestamp records calendar and clock fields without identifying the zone. A period such as a billing month describes an entire span at a specified frequency. A duration measures elapsed time. These meanings determine which arithmetic is appropriate.

| Representation | Construction | Interpretation |
| --- | --- | --- |
| Timestamp | `pd.Timestamp("2025-03-01", tz="UTC")` | Midnight UTC on the given date |
| Duration | `pd.Timedelta(hours=24)` | An elapsed interval |
| Period | `pd.Period("2025-03", freq="M")` | A particular calendar month |
| Calendar offset | `pd.DateOffset(months=1)` | Advance the calendar by one month |

For a Series of dates, `pd.to_datetime(raw, format="%d/%m/%Y", errors="raise")` enforces a day-first convention. The string `03/04/2025` alone cannot tell you which ordering the producer meant. If two sources disagree, parse each under its own documented contract before combining. Numeric times need both a unit and an origin, as in `pd.to_datetime(values, unit="ms", origin="unix", utc=True)`. A plausible but incorrect result can survive a dtype check. Audit the range too.

Use `errors="coerce"` for an auditable quarantine. Preserve the raw column and select `raw.notna() & parsed.isna()` to distinguish new parse failures from already absent values. A missing timestamp is `NaT`. Put undated events aside until a rule establishes where they belong. Sort parsed instants rather than display strings, and retain a stable event ID to distinguish ties.

To label monthly data, convert local timestamps to periods after choosing the reporting zone. `.dt.to_period("M")` discards zone information. Keep the original instant alongside the period because a reporting label cannot recover it.

> [!example] Example: A month boundary
> The records `31/01/2025 18:40`, `01/02/2025 00:10`, and `31/02/2025 12:00` use day-first UTC time. Quarantine invalid entries, determine the elapsed time between valid entries, and assign the valid instants to local months in Asia/Kolkata.

**Solution:** Validate the text first. Convert valid instants into the reporting zone before extracting wall-clock fields.

```python
import pandas as pd

raw = pd.Series(["31/01/2025 18:40", "01/02/2025 00:10", "31/02/2025 12:00"])
parsed = pd.to_datetime(raw, format="%d/%m/%Y %H:%M", utc=True, errors="coerce")
bad = raw[raw.notna() & parsed.isna()]
valid = parsed.dropna().sort_values()
local = valid.dt.tz_convert("Asia/Kolkata")
months = local.dt.tz_localize(None).dt.to_period("M")
print(bad.index.tolist(), valid.iloc[1] - valid.iloc[0], months.astype(str).tolist())
```

Input position $2$ is invalid. The elapsed interval is $5$ hours and $30$ minutes. The first valid event is already at local time $00{:}10$ on February $1$, so both events belong to February. $\blacksquare$

## Local clocks and elapsed time

Localization attaches a zone to naive clock fields and determines which instant they represent. Conversion changes the displayed clock fields of a known instant for another zone. In pandas use `tz_localize` for the first and `tz_convert` for the second. Use the `.dt` accessor for a Series. Passing `utc=True` to a parser interprets naive times as UTC. This is appropriate only if their source actually uses UTC.

During a backward clock change two instants may have identical local fields. For a repeated hour, resolve `ambiguous` with trustworthy offset or sequence evidence, or quarantine the ambiguity. During a forward change some local fields never occur. The `nonexistent` argument can reject, mark missing, or shift such records. Shifting can collapse separate records onto one instant. Record that policy.

A fixed `Timedelta` advances elapsed time. A calendar `DateOffset` can preserve the intended local hour across a clock change. A month offset may also clip the day to the end of a shorter month. Successive month increments can therefore drift from the original day. Define whether a schedule follows a day number, the end of each month, or a fixed duration. The [pandas time series guide](https://pandas.pydata.org/docs/user_guide/timeseries.html) documents offsets and zone handling.

> [!example] Example: A short local day
> In America/New_York the UTC offset changes from $-05{:}00$ to $-04{:}00$ on March $9$, $2025$. Starting at noon on March $8$ local time, compare the next calendar noon with the instant reached after $24$ elapsed hours.

**Solution:** Use the same starting instant for both operations and subtract timestamps to measure elapsed time.

```python
import pandas as pd

start = pd.Timestamp("2025-03-08 12:00", tz="America/New_York")
noon = start + pd.DateOffset(days=1)
elapsed = start + pd.Timedelta(hours=24)
print(noon, elapsed, (noon - start) / pd.Timedelta(hours=1))
```

The next calendar noon is $12{:}00$ while the fixed-duration result is $13{:}00$ on March $9$. The shift between noons lasts $23$ hours because its start corresponds to $17{:}00$ UTC and its end to $16{:}00$ UTC the following day. $\blacksquare$

## 12.1 Exercises

### Problem 12.1.1: Reconciling formats

> [!abstract] Problem Statement
> Feed $A$ uses day/month/year and contains `03/04/2025`, `31/04/2025`, and a missing field. Feed $B$ uses month/day/year and contains `04/03/2025` and `03/04/2025`. All dates denote midnight UTC. Produce a chronological table retaining source and local row number. Distinguish malformed and absent fields, and identify equivalent instants across feeds.

### Problem 12.1.2: The repeated hour

> [!abstract] Problem Statement
> On November $2$, $2025$ in America/New_York the clock moves back from $02{:}00$ daylight time to $01{:}00$ standard time. A device logs local times $01{:}45$ at offset $-04{:}00$, $01{:}10$ at offset $-05{:}00$, and $01{:}45$ at offset $-05{:}00$. Compute the UTC order and elapsed gaps. Determine which conclusions would remain possible if the offsets were lost and arrival order were unreliable.

### Problem 12.1.3: A missing appointment

> [!abstract] Problem Statement
> On March $9$, $2025$ in America/New_York the local clock jumps from $01{:}59{:}59$ to $03{:}00{:}00$. A calendar contains appointments at $01{:}50$, $02{:}15$, $02{:}45$, and $03{:}00$. Compare rejecting, marking unknown, and shifting each nonexistent appointment to the first valid time. Audit losses of identity and design a defensible policy for a room that permits only one appointment at a time.

### Problem 12.1.4: A recurring invoice

> [!abstract] Problem Statement
> An invoice falls due at $09{:}00$ local time in Europe/London on January $31$, $2024$ and at the same hour on the last day of each subsequent month through June. Construct the schedule, assign each due date to a billing month, and compute elapsed hours between deadlines. Compare the schedule with repeatedly advancing by one calendar month and by $30$ elapsed days. Quantify the drift of each alternative.

---

# 12.2 Sampling and aligning timelines

A dashboard reports a value at ten past the hour. Was it measured at that instant, computed from an interval, or carried forward from the last available update?

## Grid points and bins

Start with a unique DatetimeIndex. `asfreq("5min")` selects the values at points on a regular grid anchored by the data's range for this fixed tick frequency. An off-grid record need not appear. `reindex(grid)` gives exact control over the requested timestamps, including empty periods before or after the observed range. Resolve duplicate times before either operation if a single value is required per point.

A resampler groups records by intervals. With a fixed width $\Delta$, an anchor $a$, and left closure, interval $k$ contains
$$
[a+k\Delta,\ a+(k+1)\Delta).
$$
Set `origin` to choose a reference such as `"start_day"` or `"epoch"` and use `offset` to displace the grid. For fixed ticks, `origin="start"` makes the first record the anchor, which can change the bins when rerunning on a subset. Calendar frequencies use calendar rules.

`closed` determines which endpoint belongs to an interval. `label` determines which endpoint identifies the output row. A label at the beginning can describe values that arrive much later in the interval. If a feature becomes available at interval end, keep that time explicitly.

Counts of rows and valid measurements distinguish an empty interval from one containing only missing readings. Use `sum(min_count=1)` to avoid asserting a zero where no valid reading exists. A genuinely event-free period warrants zero events only when coverage is known. Forward filling a state assumes persistence. Interpolating between two observations uses the later endpoint, which may be unavailable at prediction time.

> [!example] Example: A value on the boundary
> At minutes $0,3,5,16$ after midnight UTC on January $1$, $2025$, a meter reports increments $[2,3,7,1]$ Wh. Compare values at five-minute grid points with totals over left-closed five-minute bins labeled by their ends. Preserve empty bins as unknown.

**Solution:** Choose midnight as the reference and inspect the bin totals separately from the readings at exact grid points.

```python
import pandas as pd

midnight = pd.Timestamp("2025-01-01", tz="UTC")
time = midnight + pd.to_timedelta([0, 3, 5, 16], unit="min")
energy = pd.Series([2, 3, 7, 1], index=time)
bins = energy.resample("5min", origin="start_day", closed="left", label="right")
print(energy.asfreq("5min").tolist())
print(bins.sum(min_count=1).tolist(), bins.size().tolist())
```

The grid at minutes $0,5,10,15$ yields $[2,7,\text{missing},\text{missing}]$. The intervals ending at minutes $5,10,15,20$ yield $[5,7,\text{missing},1]$ from $[2,1,0,1]$ records. The event at minute $5$ belongs to the second interval despite the first interval carrying that label. $\blacksquare$

## Joining on availability

> [!abstract] Definition: Backward as-of match
> For decision time $t$ and entity $g$, select the latest eligible update for $g$ with availability time $u\le t$. If exact matches are forbidden, require $u<t$. A tolerance $\tau$ additionally requires $t-u\le\tau$.

A forward match searches for the earliest following update. A nearest match minimizes absolute distance. Both can choose a future observation. A backward match on **event time** can also leak a future publication if the data arrives late. Match on the time the record could have been used.

The [pandas merge_asof reference](https://pandas.pydata.org/docs/reference/api/pandas.merge_asof.html) requires sorted numerical or temporal match keys. Sort both tables globally by their time keys, even when using `by` to constrain the entity. Sorting primarily by entity can make time jump backwards between groups. Reject missing time keys or separate them before matching. Resolve ties among updates by an explicit revision order since a backward lookup takes the last eligible row.

Use different time-column names on the two sides so that you can audit the age of a match. A missing result can mean that no earlier update exists or that every earlier update is stale. A second lookup without the tolerance can distinguish these cases.

> [!example] Example: A strict publication deadline
> Decisions for devices $(A,6),(B,7),(A,10),(B,14)$ use minutes after a shared origin. Updates (device, publication minute, value) are $(A,2,20),(B,4,30),(A,6,40),(B,8,60)$. Require publication strictly before each decision, with maximum age $5$ minutes. Attach values and report ages.

**Solution:** The keys are integer minutes and already sorted. Keep the published time for the age check.

```python
import pandas as pd

d = pd.DataFrame({"device": list("ABAB"), "decision": [6, 7, 10, 14]})
u = pd.DataFrame({"device": list("ABAB"), "published": [2, 4, 6, 8],
                  "value": [20, 30, 40, 60]})
joined = pd.merge_asof(d, u, left_on="decision", right_on="published",
                       by="device", direction="backward",
                       tolerance=5, allow_exact_matches=False)
joined["age"] = joined.decision - joined.published
print(joined[["value", "age"]])
```

The first three pairs of value and age are $(20,4),(30,3),(40,4)$. Device $A$ cannot use the update published exactly at minute $6$ for that decision. Device $B$ at minute $14$ has an update available, but it is already $6$ minutes old. $\blacksquare$

## 12.2 Exercises

### Problem 12.2.1: Who owns midnight?

> [!abstract] Problem Statement
> Relative to midnight UTC, events occur at minutes $-6,-5,-1,0,5,9$ with values $[1,2,3,4,5,6]$. Produce five-minute sums anchored at midnight for all four choices of left or right closure and labeling. State exactly which source records contribute to each result. Determine which reports can be used at label time if events arrive immediately and inclusion at the decision instant is allowed.

### Problem 12.2.2: Coverage audit

> [!abstract] Problem Statement
> A sensor is scheduled to operate continuously from $09{:}00$ inclusive to $09{:}30$ exclusive. Records (minute after start, reading) are $(6,0),(11,\varnothing),(12,\varnothing),(20,4),(24,-4)$. Produce a complete five-minute report distinguishing no records, unknown values, observed zero, and cancellation. Explain what evidence would justify replacing any missing sum with zero.

### Problem 12.2.3: Late publications

> [!abstract] Problem Statement
> Observations (event minute, publication minute, value) are $(1,4,10),(3,12,20),(7,8,30),(9,10,40)$. At minutes $3,8,10,12,16$, report both the most recently published value and the value with latest event time among available observations. Exact publication times are usable. For each rule impose a separate maximum event age of $6$ minutes and state how you handle stale results.

### Problem 12.2.4: Partition consistency

> [!abstract] Problem Statement
> Updates (device, publication minute, revision, value) are $(a,2,1,8),(b,5,1,4),(a,8,2,9),(a,8,1,7),(b,14,1,5)$. Each device needs a decision every integer minute from $0$ through $18$. Use the highest revision at each instant, include exact matches, and permit ages through $5$ minutes. Implement a single run and a two-part run split immediately before minute $10$. State what information must cross the split and verify equivalent outputs.

---

# 12.3 Historical features

Which past observations could a particular row have used, and how much influence should each one retain?

## Lags and changes

Order the rows for each entity before doing arithmetic. Given an ordered sequence $x_i$, `shift(k)` places $x_{i-k}$ beside row $i$. A positive lag introduces missing entries at the beginning. `shift(freq="1D")` instead advances the **index labels** while retaining the values. Align the shifted series with the original grid to compare exact calendar dates. An irregular series may have a previous record without a record exactly one day earlier.

For a nonzero baseline, absolute and fractional change are
$$
\begin{aligned}
d_i &= x_i-x_{i-k},\\
r_i &= \frac{x_i-x_{i-k}}{x_{i-k}}.
\end{aligned}
$$
Use `diff(k)` for the first and `pct_change(periods=k, fill_method=None)` for the second. Multiply the latter by $100$ for percentage units. Mask zero baselines explicitly. Relative changes of a signed quantity near zero may also be hard to interpret. If the current value is itself a target, even a correctly lagged difference that includes it is unavailable for prediction.

> [!example] Example: Counters in two streams
> Two devices have readings (device, minute, value) $(a,5,15),(b,2,0),(a,1,10),(b,7,4),(a,9,12)$. In original order, attach each preceding device value, absolute change, and percentage change, marking a zero baseline as undefined.

**Solution:** Sort within device, calculate the baseline once, and restore the original unique index order.

```python
import pandas as pd

d = pd.DataFrame({"device": list("ababa"), "minute": [5, 2, 1, 7, 9],
                  "value": [15, 0, 10, 4, 12]})
d = d.sort_values(["device", "minute"])
d["previous"] = d.groupby("device").value.shift()
d["change"] = d.value - d.previous
d["percent"] = 100 * d.change / d.previous.where(d.previous.ne(0))
print(d.sort_index())
```

Device $a$ changes by $5$ and then by $-3$, giving $50\%$ and $-20\%$. Device $b$ changes by $4$ from a zero baseline, so the percentage is undefined. Both initial records have missing predecessors. $\blacksquare$

## Window membership and weighting

A rolling window may contain the last $k$ records or records within a duration $\Delta$. Under irregular sampling these can be quite different. For prediction immediately before time $t$, a common duration window is $[t-\Delta,t)$. Use a sorted timestamp index with `rolling("10min", closed="left")` for such a history. The default right-closed duration window includes the current value. For a fixed number of prior records, `s.shift(1).rolling(k)` is convenient. Applying that positional shift before a duration window would attach observations to different times.

`min_periods` sets a minimum number of nonmissing observations for the statistic. For an integer window its default is the window length. For an offset window it defaults to one. An expanding estimate uses the entire prefix. `s.shift(1).expanding(min_periods=2).mean()` requires two preceding valid records. Compute the shift and the window within each entity. For example, `df.groupby("id")["x"].transform(lambda s: s.shift().rolling(3).mean())` prevents the final rows of one entity from entering another entity's first window.

An exponentially weighted mean gives progressively less influence to older measurements. With complete observations, `adjust=False`, and $0<\alpha\le1$, initialization and recursion are
$$
\begin{aligned}
m_0 &= x_0,\\
m_i &= (1-\alpha)m_{i-1}+\alpha x_i\\
    &= (1-\alpha)^i x_0 + \alpha\sum_{j=1}^{i}(1-\alpha)^{i-j}x_j.
\end{aligned}
$$
Successively substituting the earlier means gives the last line. The initial value has a special weight. With `adjust=True`, pandas instead normalizes the finite geometric weights of the available prefix. The ordinary recursion decays per observation. Consider a time-aware mean with `times` and `halflife` if long gaps should matter. Missing observations also require a choice about whether they consume a decay step. See the [pandas window guide](https://pandas.pydata.org/docs/user_guide/window.html).

> [!warning] Equal timestamps
> A positional lag can include an earlier row stamped at the very same time. If simultaneous rows share a decision instant, exclude the whole current timestamp. If the source has publication delays, build the history using availability times. Test a historical feature by changing genuinely later data and checking that earlier values stay fixed.

> [!example] Example: Sparse readings
> A stream records values $[2,6,10,14]$ at minutes $[0,2,12,13]$. Before each reading, compute the mean of the previous two records, the mean in the previous ten minutes including the lower boundary, the expanding historical mean, and a recursive exponentially weighted historical mean with $\alpha=1/2$. Require one previous observation.

**Solution:** Use a positional lag for the record-based summaries and a time boundary on the unshifted stream for the duration summary.

```python
import pandas as pd

s = pd.Series([2, 6, 10, 14], index=pd.to_timedelta([0, 2, 12, 13], unit="min"))
prior = s.shift()
features = pd.DataFrame({
    "records": prior.rolling(2, min_periods=1).mean(),
    "duration": s.rolling("10min", closed="left", min_periods=1).mean(),
    "expanding": prior.expanding(min_periods=1).mean(),
    "ewm": prior.ewm(alpha=0.5, adjust=False).mean(),
})
print(features)
```

The first row is entirely missing and the second contains $2$ throughout. At minute $12$, the record window averages $2$ and $6$, while the duration window includes only $6$. At minute $13$, the four estimates are $8,10,6,7$ respectively. Each uses the same stream but answers a different question about its history. $\blacksquare$

## 12.3 Exercises

### Problem 12.3.1: Lag by day or by record

> [!abstract] Problem Statement
> A store reports units $[0,12,18,9]$ on January $1,2,4,5$ respectively. The store has no report on January $3$. Compare changes relative to the previous report and to exactly one calendar day ago. Include absolute and percentage changes and document undefined values. Explain the assumptions needed to treat an absent report as zero sales.

### Problem 12.3.2: Simultaneous events

> [!abstract] Problem Statement
> Events (entity, minute, value) are $(a,0,2),(b,0,7),(a,4,8),(a,4,12),(b,5,4),(a,6,9),(a,9,1)$. At each event, compute the count and mean of observations for that entity in the preceding $5$ minutes including the lower endpoint and excluding simultaneous events. Require two values for a mean. Preserve input order and demonstrate invariance to permuting simultaneous rows.

### Problem 12.3.3: Memory of the past

> [!abstract] Problem Statement
> A completed stream has values $[16,0,0,8,0]$. For $\alpha=1/4$, derive and implement the adjusted and recursive exponentially weighted means after every value. Compare with a three-record rolling mean requiring one observation. Determine the influence of the first observation on the final estimate under all three rules.

### Problem 12.3.4: A prospective audit

> [!abstract] Problem Statement
> Sensors $a,b$ publish (sensor, event minute, availability minute, value) records $(a,1,4,6),(a,4,4,9),(a,3,8,12),(b,1,1,30),(b,5,9,10)$. At decision minutes $4,6,8,10$ compute each sensor's mean over the previous $5$ event minutes using only records published strictly before the decision. Include the lower boundary and exclude the decision time. Give the selected record identities for each result and design a test that detects both future leakage and cross-sensor contamination.

---

# Skeleton Index

## 12.1 Representing time

### Instants, spans, and durations

- Distinguish timestamps, periods, durations, and calendar offsets.
- Describe a parsing contract for text and numeric times.
- Explain how to audit malformed timestamps and choose a chronological order.

**Example: A month boundary**

- The records `31/01/2025 18:40`, `01/02/2025 00:10`, and `31/02/2025 12:00` use day-first UTC time. Quarantine invalid entries, determine the elapsed time between valid entries, and assign the valid instants to local months in Asia/Kolkata.

### Local clocks and elapsed time

- Compare localization with conversion.
- Classify repeated and skipped wall times and justify possible policies.
- Explain how calendar arithmetic interacts with daylight-saving transitions and month boundaries.

**Example: A short local day**

- In America/New_York the UTC offset changes from $-05{:}00$ to $-04{:}00$ on March $9$, $2025$. Starting at noon on March $8$ local time, compare the next calendar noon with the instant reached after $24$ elapsed hours.

### 12.1 Exercises

**Problem 12.1.1: Reconciling formats**

- Feed $A$ uses day/month/year and contains `03/04/2025`, `31/04/2025`, and a missing field. Feed $B$ uses month/day/year and contains `04/03/2025` and `03/04/2025`. All dates denote midnight UTC. Produce a chronological table retaining source and local row number. Distinguish malformed and absent fields, and identify equivalent instants across feeds.

**Problem 12.1.2: The repeated hour**

- On November $2$, $2025$ in America/New_York the clock moves back from $02{:}00$ daylight time to $01{:}00$ standard time. A device logs local times $01{:}45$ at offset $-04{:}00$, $01{:}10$ at offset $-05{:}00$, and $01{:}45$ at offset $-05{:}00$. Compute the UTC order and elapsed gaps. Determine which conclusions would remain possible if the offsets were lost and arrival order were unreliable.

**Problem 12.1.3: A missing appointment**

- On March $9$, $2025$ in America/New_York the local clock jumps from $01{:}59{:}59$ to $03{:}00{:}00$. A calendar contains appointments at $01{:}50$, $02{:}15$, $02{:}45$, and $03{:}00$. Compare rejecting, marking unknown, and shifting each nonexistent appointment to the first valid time. Audit losses of identity and design a defensible policy for a room that permits only one appointment at a time.

**Problem 12.1.4: A recurring invoice**

- An invoice falls due at $09{:}00$ local time in Europe/London on January $31$, $2024$ and at the same hour on the last day of each subsequent month through June. Construct the schedule, assign each due date to a billing month, and compute elapsed hours between deadlines. Compare the schedule with repeatedly advancing by one calendar month and by $30$ elapsed days. Quantify the drift of each alternative.

## 12.2 Sampling and aligning timelines

### Grid points and bins

- Compare reindexing, frequency conversion, and resampling.
- Define interval membership independently of labels and explain the role of origin and offset.
- Distinguish empty periods from incomplete observations and justify how to encode them.

**Example: A value on the boundary**

- At minutes $0,3,5,16$ after midnight UTC on January $1$, $2025$, a meter reports increments $[2,3,7,1]$ Wh. Compare values at five-minute grid points with totals over left-closed five-minute bins labeled by their ends. Preserve empty bins as unknown.

### Joining on availability

- Define backward, forward, and nearest temporal matching.
- Explain sorting, grouping, exact-match, tolerance, and duplicate-key policies.
- Distinguish stale information from unavailable information and justify a causal lookup.

**Example: A strict publication deadline**

- Decisions for devices $(A,6),(B,7),(A,10),(B,14)$ use minutes after a shared origin. Updates (device, publication minute, value) are $(A,2,20),(B,4,30),(A,6,40),(B,8,60)$. Require publication strictly before each decision, with maximum age $5$ minutes. Attach values and report ages.

### 12.2 Exercises

**Problem 12.2.1: Who owns midnight?**

- Relative to midnight UTC, events occur at minutes $-6,-5,-1,0,5,9$ with values $[1,2,3,4,5,6]$. Produce five-minute sums anchored at midnight for all four choices of left or right closure and labeling. State exactly which source records contribute to each result. Determine which reports can be used at label time if events arrive immediately and inclusion at the decision instant is allowed.

**Problem 12.2.2: Coverage audit**

- A sensor is scheduled to operate continuously from $09{:}00$ inclusive to $09{:}30$ exclusive. Records (minute after start, reading) are $(6,0),(11,\varnothing),(12,\varnothing),(20,4),(24,-4)$. Produce a complete five-minute report distinguishing no records, unknown values, observed zero, and cancellation. Explain what evidence would justify replacing any missing sum with zero.

**Problem 12.2.3: Late publications**

- Observations (event minute, publication minute, value) are $(1,4,10),(3,12,20),(7,8,30),(9,10,40)$. At minutes $3,8,10,12,16$, report both the most recently published value and the value with latest event time among available observations. Exact publication times are usable. For each rule impose a separate maximum event age of $6$ minutes and state how you handle stale results.

**Problem 12.2.4: Partition consistency**

- Updates (device, publication minute, revision, value) are $(a,2,1,8),(b,5,1,4),(a,8,2,9),(a,8,1,7),(b,14,1,5)$. Each device needs a decision every integer minute from $0$ through $18$. Use the highest revision at each instant, include exact matches, and permit ages through $5$ minutes. Implement a single run and a two-part run split immediately before minute $10$. State what information must cross the split and verify equivalent outputs.

## 12.3 Historical features

### Lags and changes

- Distinguish positional and calendar shifts.
- Derive absolute, fractional, and percentage changes and explain their undefined cases.
- Explain how sorting and group boundaries affect a lag.

**Example: Counters in two streams**

- Two devices have readings (device, minute, value) $(a,5,15),(b,2,0),(a,1,10),(b,7,4),(a,9,12)$. In original order, attach each preceding device value, absolute change, and percentage change, marking a zero baseline as undefined.

### Window membership and weighting

- Compare rolling, expanding, and exponentially weighted estimates.
- Derive the recursive smoothing weights and explain initialization.
- Explain how to prevent future access at window boundaries, ties, and group transitions.
- Describe a test for historical invariance.

**Example: Sparse readings**

- A stream records values $[2,6,10,14]$ at minutes $[0,2,12,13]$. Before each reading, compute the mean of the previous two records, the mean in the previous ten minutes including the lower boundary, the expanding historical mean, and a recursive exponentially weighted historical mean with $\alpha=1/2$. Require one previous observation.

### 12.3 Exercises

**Problem 12.3.1: Lag by day or by record**

- A store reports units $[0,12,18,9]$ on January $1,2,4,5$ respectively. The store has no report on January $3$. Compare changes relative to the previous report and to exactly one calendar day ago. Include absolute and percentage changes and document undefined values. Explain the assumptions needed to treat an absent report as zero sales.

**Problem 12.3.2: Simultaneous events**

- Events (entity, minute, value) are $(a,0,2),(b,0,7),(a,4,8),(a,4,12),(b,5,4),(a,6,9),(a,9,1)$. At each event, compute the count and mean of observations for that entity in the preceding $5$ minutes including the lower endpoint and excluding simultaneous events. Require two values for a mean. Preserve input order and demonstrate invariance to permuting simultaneous rows.

**Problem 12.3.3: Memory of the past**

- A completed stream has values $[16,0,0,8,0]$. For $\alpha=1/4$, derive and implement the adjusted and recursive exponentially weighted means after every value. Compare with a three-record rolling mean requiring one observation. Determine the influence of the first observation on the final estimate under all three rules.

**Problem 12.3.4: A prospective audit**

- Sensors $a,b$ publish (sensor, event minute, availability minute, value) records $(a,1,4,6),(a,4,4,9),(a,3,8,12),(b,1,1,30),(b,5,9,10)$. At decision minutes $4,6,8,10$ compute each sensor's mean over the previous $5$ event minutes using only records published strictly before the decision. Include the lower boundary and exclude the decision time. Give the selected record identities for each result and design a test that detects both future leakage and cross-sensor contamination.
