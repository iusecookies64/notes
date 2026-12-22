An interactive chart has two readers. The first sees the initial picture. The second explores what changes under a closer inspection. Design for both, beginning with the question they should be able to answer before they touch a control.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6. Plotly 7.1.0 was used to build the figures. In a notebook, evaluate `fig` in the final line to display a figure.

# 22.1 Plotly Express

How does a table with twelve rows turn into four traces rather than twelve?

## From rows to marks

> [!abstract] Definition: Trace
> A trace is a typed collection of plotted data and drawing instructions attached to a figure. A scatter trace can hold many points or connect a sequence of observations into a line.

Start with an observation table. Decide what a point means, what a panel means and which observations are allowed to connect. In `px.scatter`, rows often become points. In `px.line`, rows in the same line group become consecutive vertices **in input order**. A timestamp on the horizontal axis does not sort them. Sort within each trajectory, define how equal times are resolved, and represent absent intervals explicitly if a continuous line would mislead.

Each discrete color, symbol, line group or facet can split a collection. With ordinary scatter traces and no extra statistics, count the **observed combinations** of grouping variables. Empty combinations do not require ordinary data traces. Two categories repeated across three facets may yield six traces but only two legend entries because Plotly can coordinate traces under the same legend group. A trend line can add a trace of its own.

A wide input with multiple measurement columns can be convenient when those columns share units and meaning. A long table usually makes the role of the measurement name clearer. Use `labels` to translate source names into reader-facing quantities with units. This affects presentation. The underlying measurements stay unchanged.

> [!example] Example: Trace count versus legend count
> Two routes `read` and `write` each have three hourly latency readings on both `stable` and `trial` releases. In route-major, release-major order the sequences in milliseconds are $[30,40,35]$, $[24,32,28]$, $[70,90,75]$ and $[72,82,70]$. Build separate route panels, put stable first, and inspect the traces and legend.

**Solution:** Keep route in the table. It is the panel key, while release controls line appearance.

```python
import pandas as pd

import plotly.express as px

values = [[30, 40, 35], [24, 32, 28], [70, 90, 75], [72, 82, 70]]
groups = [(r, v) for r in ["read", "write"] for v in ["stable", "trial"]]
data = pd.DataFrame([(r, v, h, y) for (r, v), ys in zip(groups, values)
                     for h, y in enumerate(ys, 1)],
                    columns=["route", "release", "hour", "ms"])
fig = px.line(data, x="hour", y="ms", color="release", line_dash="release",
              facet_col="route", markers=True, template="plotly_dark",
              category_orders={"release": ["stable", "trial"], "route": ["read", "write"]},
              labels={"ms": "Latency (ms)", "hour": "Hour"})
fig.update_layout(paper_bgcolor="#121212", plot_bgcolor="#121212")
print([(t.name, t.xaxis, len(t.x), t.showlegend) for t in fig.data])
```

There are four traces with three points each. The second panel uses the second horizontal axis. Only one entry per release appears in the legend. Mapping both dash and color to release reinforces the same distinction without creating new observed groups. $\blacksquare$

## Numerical values and visual scales

Numeric color generally gives a continuous scale. A numeric region code should usually be converted to a category or string first. Use `category_orders` for a stable ordering and `color_discrete_map` when named categories need fixed colors across figures. Symbol maps add a second, non-color cue for a small number of groups.

For a continuous measurement, set `color_continuous_scale` and a defensible `range_color`. Reusing the same range makes a hue comparable between separate charts. Values outside the range saturate at its ends. A diverging palette suits signed changes with a meaningful neutral point. Explicit symmetric endpoints make the neutral midpoint unambiguous.

`size` can map a nonnegative magnitude to marker area. `size_max` limits marker size in pixels. Overlapping large bubbles can obscure smaller groups and zero-size points can disappear. If exact magnitude matters, pair area with a labeled value in `hover_data` or a separate comparison plot. `hover_name` gives the detail a human-readable heading. Use a stable record ID wherever the displayed name is ambiguous.

> [!example] Example: A category that looks numerical
> Regions $1,2,1,2$ have loads $[2,3,5,7]$, waits $[4,9,11,12]$ ms and counts $[40,70,20,50]$. Compare encoding region as numeric color with encoding it as categorical color. Keep count available both as marker area and on hover.

**Solution:** Change only the semantic type of the grouping field. Inspect the resulting traces rather than guessing from the displayed palette.

```python
import pandas as pd

import plotly.express as px

df = pd.DataFrame({"region": [1, 2, 1, 2], "load": [2, 3, 5, 7],
                   "wait": [4, 9, 11, 12], "count": [40, 70, 20, 50]})
opts = dict(x="load", y="wait", color="region", size="count", size_max=28,
            hover_data=["count"], labels={"wait": "Wait (ms)"}, template="plotly_dark")
continuous = px.scatter(df, **opts)
fig = px.scatter(df.assign(region=df["region"].astype(str)), **opts)
for chart in [continuous, fig]:
    chart.update_layout(plot_bgcolor="#121212", paper_bgcolor="#121212")
print(len(continuous.data), [t.name for t in fig.data])
```

Numerical color produces one trace with color values attached to its points. The categorical alternative produces traces named `1` and `2`. The legend now offers meaningful per-region toggles. An intermediate region code would have no quantitative interpretation. $\blacksquare$

**Further reading** · [Plotly Express](https://plotly.com/python/plotly-express/) · [Categorical axes](https://plotly.com/python/categorical-axes/)

## 22.1 Exercises

### Problem 22.1.1: Sparse panels

> [!abstract] Problem Statement
> A table contains visits at hours $1,2,3$ for group–site pairs `(a,N)`, `(b,N)`, `(a,S)`, `(b,W)` and `(c,W)`. Visit counts are the hour multiplied by the one-based pair number in that list. Build facets ordered `W,N,S` and encode group by symbol and color. Predict and verify the traces, points and legend entries. Explain how the figure distinguishes an absent combination from a reported zero.

### Problem 22.1.2: A misleading trajectory

> [!abstract] Problem Statement
> Devices `A` and `B` report triples `(device,hour,value)` in order `(A,3,5)`, `(B,1,2)`, `(A,1,6)`, `(B,2,7)`, `(B,2,8)`, `(B,4,6)`. Readings are hourly, a second report for an hour supersedes the first, and missing hours must be visible. Construct a line figure respecting all rules and explain what the raw unsorted version would imply.

### Problem 22.1.3: The same color tomorrow

> [!abstract] Problem Statement
> Yesterday's signed latency changes were $[-5,0,5,20]$ ms and today's are $[-20,-5,0,5]$ ms at sites `A,B,C,D` respectively. Build two comparable figures where equal values have equal colors and zero is neutral. Specify what happens to a future $35$ ms observation and design an audit that catches clipped extremes.

### Problem 22.1.4: An invisible observation

> [!abstract] Problem Statement
> Five stores have sales in thousands $[3,3,4,9,10]$, customer ratings $[4,4,2,5,3]$ and complaint counts $[0,30,4,2,100]$. Design a scatter view communicating all three variables while retaining evidence of all five stores in the default view. Evaluate the trade-off between marker area, overlap and exact comparison. Specify how a reader would distinguish a zero from an absent count.

---

# 22.2 Graph Objects

What can you change after Plotly Express has built the figure, and how do you target only the intended panel?

## The figure as a specification

The Python objects describe a figure to Plotly.js, which performs rendering in a browser. `fig.data` holds traces. `fig.layout` holds shared presentation and coordinate systems. Optional `fig.frames` describe named states for animation. Renderer configuration, such as whether to display the modebar, is supplied separately at display or export time.

A trace usually specifies its own coordinates, name, marker and line. A layout axis describes how coordinates become positions. An axis title belongs to that coordinate system. A chart title, legend and margins belong to the figure. A template supplies defaults that explicit settings can override. Inspect `fig.to_plotly_json()` for the supplied specification. Defaults calculated while drawing in the browser need not appear in it.

| Change | Typical method | Scope |
| --- | --- | --- |
| Append another series | `add_trace` | A trace assigned to chosen axes |
| Change marker outline | `update_traces` | All matching traces |
| Set a range or tick format | `update_xaxes`, `update_yaxes` | Matching axes |
| Set a title or margins | `update_layout` | Layout properties |
| Add a threshold or label | `add_hline`, `add_annotation` | A shape or annotation in layout |

Plotly Express returns a Graph Objects figure. Keep it when its grouping logic is right and you need to refine appearance. Start directly with Graph Objects when trace types, axes, or panel geometries differ. Inspect trace names and types before issuing a broad update. Some trace types do not accept the same properties.

> [!example] Example: One emphasized series
> Two series, `observed` and `target`, have values $[4,7,6]$ and $[5,5,5]$ at days $1,2,3$. Build the lines with Express, change only the target to a dashed line, and determine which parts of the specification changed.

**Solution:** Select by a known trace name. A positional selection would depend on which category the input happened to list first.

```python
import pandas as pd

import plotly.express as px

df = pd.DataFrame({"day": [1, 2, 3], "observed": [4, 7, 6], "target": [5, 5, 5]})
fig = px.line(df, x="day", y=["observed", "target"], template="plotly_dark")
fig.update_traces(selector={"name": "target"}, line_dash="dash")
fig.update_layout(title="Daily output against target", paper_bgcolor="#121212",
                  plot_bgcolor="#121212", legend_title_text="")
print([(t.name, t.line.dash) for t in fig.data])
print(fig.layout.title.text)
```

The target has the explicit dash setting while the observed line keeps its previous appearance. The chart title and legend title are layout changes. The underlying day and output coordinates remain the same. $\blacksquare$

## Subplots and coordinate references

`make_subplots` reserves domains within the available plotting area. Specify the destination with `row` and `col` when adding traces. These subplot coordinates start at one. The first horizontal axis appears as `xaxis` in layout and as `x` in a trace reference. The next normally uses `xaxis2` and `x2`. Shared axes can retain separate identifiers while their ranges are matched.

A shape in data coordinates should track a threshold through zooming. An annotation anchored to paper coordinates uses fractions of the plotting area from $0$ to $1$. It stays in place when the viewer zooms. Axis-domain coordinates refer to a particular panel's rectangle. For a threshold spanning just one panel, set the panel explicitly. For an observation label, anchor the arrow tip in data coordinates and use a pixel offset for the text.

> [!note] Reference lines and data series
> A horizontal shape expresses a fixed decision boundary across the panel. A target that changes by date usually deserves its own trace with dated values. Choose the representation according to the claim the viewer should be able to check.

> [!example] Example: One event, two units
> In three consecutive minutes the queue had $[4,9,5]$ requests and median waits of $[120,310,170]$ ms. Construct stacked panels with a shared time axis, draw a $250$ ms limit only on waits, and annotate the peak. Verify which axes own the limit.

**Solution:** Assign the queues and waits to separate rows. Add the threshold after attaching the traces so the selected subplot already contains data.

```python
import pandas as pd

import plotly.graph_objects as go
from plotly.subplots import make_subplots

fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.12)
fig.add_trace(go.Bar(x=[1, 2, 3], y=[4, 9, 5], name="Queue",
                     marker_color="#38BDF8"), row=1, col=1)
fig.add_trace(go.Scatter(x=[1, 2, 3], y=[120, 310, 170], name="Wait",
                         line_color="#FACC15", mode="lines+markers"), row=2, col=1)
fig.add_hline(y=250, line_dash="dot", line_color="#F87171", row=2, col=1)
fig.add_annotation(x=2, y=310, text="310 ms", ax=45, ay=-20, row=2, col=1)
fig.update_yaxes(title_text="Requests", row=1, col=1)
fig.update_yaxes(title_text="Wait (ms)", row=2, col=1)
fig.update_xaxes(title_text="Minute", dtick=1, row=2, col=1)
fig.update_layout(template="plotly_dark", paper_bgcolor="#121212",
                  plot_bgcolor="#121212", showlegend=False)
print(fig.layout.shapes[0].xref, fig.layout.shapes[0].yref)
```

The references are `x2 domain` and `y2`. The line spans the second panel's width at a specific wait value. Minute $2$ crosses the threshold by $60$ ms. The simultaneous high queue does not establish which event caused the other. $\blacksquare$

**Further reading** · [Figure structure](https://plotly.com/python/figure-structure/) · [Creating and updating figures](https://plotly.com/python/creating-and-updating-figures/)

## 22.2 Exercises

### Problem 22.2.1: A fragile selector

> [!abstract] Problem Statement
> Build a figure containing two line traces called `forecast` on different panels and one bar trace called `actual`. Use points $(1,2),(2,4)$ for each forecast and bars of heights $3,5$ at the same positions. Change only the second forecast to dots and verify the effect on every trace. Rebuild in a different insertion order and explain whether the update still works.

### Problem 22.2.2: Reference geometry

> [!abstract] Problem Statement
> Daily measurements are $[6,9,10,3]$ with acceptable range $[4,8]$. Add a shaded acceptable band, annotations for both kinds of violations, and a fixed note stating the unit is kilograms. Specify how each element should behave under horizontal and vertical zoom. Verify the coordinate references in the figure specification.

### Problem 22.2.3: Mixed panels

> [!abstract] Problem Statement
> For hours $1$ through $4$, arrivals are $[5,9,3,10]$, completions are $[4,5,6,8]$, and the initial backlog is $2$. Construct aligned panels for flows and end-of-hour stock. Derive the stock series and design the layout to prevent comparison of unlike quantities as though they shared an axis. Test the trace assignments and aligned ranges.

### Problem 22.2.4: A reusable theme

> [!abstract] Problem Statement
> Build a template for a line and a scatter figure, each using points $(0,1),(1,4),(2,2)$. Require a common background and font, a different explicit marker color in the scatter figure, and no mutation of an independently created figure. Demonstrate how to distinguish a supplied setting from an inherited one in the specification and explain why a browser may display properties absent from the serialized trace.

---

# 22.3 Interaction design

What must a reader understand before moving a pointer, and what is worth revealing on demand?

## Detail without losing identity

The default figure should carry the main comparison, units, time range and decision threshold. Hover can disclose the exact value, sample size or source key. A display requiring a pointer to discover the direction of an effect is difficult to interpret on a touch device, in a screenshot or with assistive technology.

`customdata` travels with individual points. A two-dimensional array supplies an ordered set of fields per point. The expression `%{customdata[0]}` retrieves its first field. `%{y:.1f}` formats a number to one decimal place. `<extra></extra>` suppresses the secondary hover box, so include the series identity elsewhere when it matters. Avoid converting a mixed string and numeric NumPy matrix into strings if you still need numerical formatting.

A selection reports positions within traces. After sorting, filtering or splitting rows into traces, position $i$ may name a different record. Keep an immutable source key in the same filtered table that supplies the coordinates. In browser event handling recover the key from the event's point data. `ids` can support object constancy across updates, while `customdata` provides values for the displayed or selected record. Both travel to the client.

> [!example] Example: A selection after filtering
> Runs `u,v,w` take $[42,11,30]$ ms and process $[8,9,3]$ records. Display only runs taking at least $20$ ms in increasing duration order. Put record count on the horizontal axis and attach the correct ID to every point. What ID does the first displayed point represent?

**Solution:** Construct all point-aligned fields from the same filtered and sorted frame.

```python
import pandas as pd

import plotly.express as px

runs = pd.DataFrame({"id": list("uvw"), "ms": [42, 11, 30], "n": [8, 9, 3]})
shown = runs.loc[runs["ms"].ge(20)].sort_values("ms")
fig = px.scatter(shown, x="n", y="ms", custom_data=["id"],
                 labels={"n": "Records", "ms": "Duration (ms)"}, template="plotly_dark")
fig.update_traces(hovertemplate="Run %{customdata[0]} · %{x} rows · %{y:.1f} ms<extra></extra>")
fig.update_layout(plot_bgcolor="#121212", paper_bgcolor="#121212", dragmode="select")
print(fig.data[0].customdata[0][0], fig.data[0].y[0])
```

The first displayed point is `w` at $30$ ms. Asking for row zero of the original source would return `u`. Setting selection mode gives the viewer a selection gesture. Updating another table with those selected keys requires an event handler. $\blacksquare$

## Comparing trajectories in a browser

With `hovermode="x unified"`, a shared hover box groups information at a horizontal location. For a comparison at exact times, align reporting intervals first. A shared hover does not estimate a missing measurement. A time window may have observations for only one series.

Legend clicks can hide a series and double-clicks can isolate one under the usual defaults. Setting `legendgroup` coordinates related traces across panels. Hiding a trace changes the visual evidence and can permit autoranging. Fix the axis when a stable baseline matters. A range slider narrows the visible horizontal interval. A date range selector can provide convenient preset periods. Both leave the underlying observations in the figure.

Select a primary gesture such as zoom, box selection or lasso according to the reader's task. Give reset instructions and a textual summary of the initial comparison. When a reader can isolate a period, label whether any displayed statistic is fixed for the full period or recomputed for the current selection.

> [!example] Example: Was the trial always faster?
> At hours $9$ through $14$, stable release median waits are $[145,192,264,237,180,155]$ ms and trial waits are $[128,166,212,249,170,132]$ ms. The limit is $220$ ms. Compare exact hourly values, retain a fixed vertical scale, allow time-window exploration, and identify every hour at which the trial was slower.

**Solution:** Expose the paired trajectories and threshold in the default view. Use redundant dashes and marker shapes so the comparison survives loss of color.

```python
import pandas as pd

import plotly.graph_objects as go

hours = list(range(9, 15))
stable = [145, 192, 264, 237, 180, 155]
trial = [128, 166, 212, 249, 170, 132]
fig = go.Figure()
for name, y, color, symbol, dash in [
    ("Stable", stable, "#38BDF8", "circle", "solid"),
    ("Trial", trial, "#FACC15", "diamond", "dash")
]:
    fig.add_trace(go.Scatter(
        x=hours, y=y, name=name, mode="lines+markers",
        line=dict(color=color, width=3, dash=dash), marker=dict(size=10, symbol=symbol),
        hovertemplate=name + " · %{y:.0f} ms<extra></extra>"))
fig.add_hline(y=220, line_color="#F87171", line_dash="dot",
              annotation_text="220 ms limit", annotation_position="bottom right")
fig.update_xaxes(title="Hour (UTC)", dtick=1, rangeslider=dict(visible=True, thickness=.12))
fig.update_yaxes(title="Median wait (ms)", range=[100, 290], fixedrange=True)
fig.update_layout(title="Hourly waits by release", template="plotly_dark",
                  paper_bgcolor="#121212", plot_bgcolor="#121212", font_size=15,
                  hovermode="x unified", legend=dict(orientation="h", y=1.05),
                  margin=dict(l=75, r=35, t=115, b=75))
print([h for h, a, b in zip(hours, stable, trial) if b > a])
```

Compare the two markers at each hour, then check each marker against the limit.

> [!figure] Visualization: Hourly waits by release
> ![[dmv-22-hourly-waits.webp]]
> The highlighted hour is the only one where the trial marker sits above the stable marker. The dotted line answers a separate question about compliance with the latency limit.
>
> [Explore the interactive figure](hourly_waits.html). Narrow the slider to hours $11$ and $12$, compare both releases on hover, then double-click the plotting area to reset the view.

At noon the trial was $12$ ms slower. Both releases exceeded the limit then. At hour $11$ only the stable release crossed it. These six medians do not tell us the number of slow requests. $\blacksquare$

**Further reading** · [Hover text and formatting](https://plotly.com/python/hover-text-and-formatting/) · [Legend behavior](https://plotly.com/python/legend/)

## 22.3 Exercises

### Problem 22.3.1: Selection under reordering

> [!abstract] Problem Statement
> Observations `(id,group,x,y)` are `(k,A,2,8)`, `(m,B,4,2)`, `(r,A,6,4)`, `(p,B,1,5)`. Sort by decreasing vertical value and color by group. Supply a mapping from every trace and point position to source ID. Rebuild after filtering to $x>1$, verify identity and explain why a previously saved pair of positions may now fail.

### Problem 22.3.2: Asynchronous clocks

> [!abstract] Problem Statement
> Series A reports $[5,9,6]$ at minutes $[0,5,10]$ and series B reports $[3,10,7]$ at $[0,6,10]$. Design a comparison that makes no unstated interpolation. Define valid paired differences, choose the hover behavior, and specify how the viewer can discover unmatched observations.

### Problem 22.3.3: An honest zoom

> [!abstract] Problem Statement
> A line has daily values $[5,7,8,40,6,5,9]$. Provide a control that narrows the view to the final three days while retaining a meaningful full-period reference. Decide which quantities should remain fixed. Test the interpretation of a screenshot of the narrowed view with the legend hidden.

### Problem 22.3.4: Accessible comparison

> [!abstract] Problem Statement
> Three routes have median latencies $[75,65,82]$ ms, tail latencies $[100,190,120]$ ms and sample sizes $[1000,12,700]$. Design a figure allowing route isolation and exact comparisons, with sample-size caveats available without hover. Supply an equivalent text description, a pointer-free method of inspecting the data, and a test plan for legend and reset behavior.

---

# Skeleton Index

## 22.1 Plotly Express

### From rows to marks

- Define a trace and explain the relationship between rows, marks, traces, facets, and legend entries.
- Explain how line grouping, sort order, gaps, and tied timestamps affect interpretation.

**Example: Trace count versus legend count**

- Two routes `read` and `write` each have three hourly latency readings on both `stable` and `trial` releases. In route-major, release-major order the sequences in milliseconds are $[30,40,35]$, $[24,32,28]$, $[70,90,75]$ and $[72,82,70]$. Build separate route panels, put stable first, and inspect the traces and legend.

### Numerical values and visual scales

- Choose discrete and continuous mappings, category order, symbol rules, and a comparable color domain.
- Explain area encoding, zero measurements, overlap, hover naming, and the limitations of hover-only evidence.

**Example: A category that looks numerical**

- Regions $1,2,1,2$ have loads $[2,3,5,7]$, waits $[4,9,11,12]$ ms and counts $[40,70,20,50]$. Compare encoding region as numeric color with encoding it as categorical color. Keep count available both as marker area and on hover.

### 22.1 Exercises

**Problem 22.1.1: Sparse panels**

- A table contains visits at hours $1,2,3$ for group–site pairs `(a,N)`, `(b,N)`, `(a,S)`, `(b,W)` and `(c,W)`. Visit counts are the hour multiplied by the one-based pair number in that list. Build facets ordered `W,N,S` and encode group by symbol and color. Predict and verify the traces, points and legend entries. Explain how the figure distinguishes an absent combination from a reported zero.

**Problem 22.1.2: A misleading trajectory**

- Devices `A` and `B` report triples `(device,hour,value)` in order `(A,3,5)`, `(B,1,2)`, `(A,1,6)`, `(B,2,7)`, `(B,2,8)`, `(B,4,6)`. Readings are hourly, a second report for an hour supersedes the first, and missing hours must be visible. Construct a line figure respecting all rules and explain what the raw unsorted version would imply.

**Problem 22.1.3: The same color tomorrow**

- Yesterday's signed latency changes were $[-5,0,5,20]$ ms and today's are $[-20,-5,0,5]$ ms at sites `A,B,C,D` respectively. Build two comparable figures where equal values have equal colors and zero is neutral. Specify what happens to a future $35$ ms observation and design an audit that catches clipped extremes.

**Problem 22.1.4: An invisible observation**

- Five stores have sales in thousands $[3,3,4,9,10]$, customer ratings $[4,4,2,5,3]$ and complaint counts $[0,30,4,2,100]$. Design a scatter view communicating all three variables while retaining evidence of all five stores in the default view. Evaluate the trade-off between marker area, overlap and exact comparison. Specify how a reader would distinguish a zero from an absent count.

## 22.2 Graph Objects

### The figure as a specification

- Describe the figure specification, renderer configuration and sources of defaults.
- Choose between extending Express and constructing traces directly. Explain how to scope updates.

**Example: One emphasized series**

- Two series, `observed` and `target`, have values $[4,7,6]$ and $[5,5,5]$ at days $1,2,3$. Build the lines with Express, change only the target to a dashed line, and determine which parts of the specification changed.

### Subplots and coordinate references

- Explain subplot domains and trace-to-axis references.
- Compare data, paper, domain and pixel coordinates. Decide how thresholds and observation labels should respond to zoom.

**Example: One event, two units**

- In three consecutive minutes the queue had $[4,9,5]$ requests and median waits of $[120,310,170]$ ms. Construct stacked panels with a shared time axis, draw a $250$ ms limit only on waits, and annotate the peak. Verify which axes own the limit.

### 22.2 Exercises

**Problem 22.2.1: A fragile selector**

- Build a figure containing two line traces called `forecast` on different panels and one bar trace called `actual`. Use points $(1,2),(2,4)$ for each forecast and bars of heights $3,5$ at the same positions. Change only the second forecast to dots and verify the effect on every trace. Rebuild in a different insertion order and explain whether the update still works.

**Problem 22.2.2: Reference geometry**

- Daily measurements are $[6,9,10,3]$ with acceptable range $[4,8]$. Add a shaded acceptable band, annotations for both kinds of violations, and a fixed note stating the unit is kilograms. Specify how each element should behave under horizontal and vertical zoom. Verify the coordinate references in the figure specification.

**Problem 22.2.3: Mixed panels**

- For hours $1$ through $4$, arrivals are $[5,9,3,10]$, completions are $[4,5,6,8]$, and the initial backlog is $2$. Construct aligned panels for flows and end-of-hour stock. Derive the stock series and design the layout to prevent comparison of unlike quantities as though they shared an axis. Test the trace assignments and aligned ranges.

**Problem 22.2.4: A reusable theme**

- Build a template for a line and a scatter figure, each using points $(0,1),(1,4),(2,2)$. Require a common background and font, a different explicit marker color in the scatter figure, and no mutation of an independently created figure. Demonstrate how to distinguish a supplied setting from an inherited one in the specification and explain why a browser may display properties absent from the serialized trace.

## 22.3 Interaction design

### Detail without losing identity

- Specify the information needed by default and the information suited to hover.
- Explain point-local identity, custom data indexing, formatting and the risks of positional selection.

**Example: A selection after filtering**

- Runs `u,v,w` take $[42,11,30]$ ms and process $[8,9,3]$ records. Display only runs taking at least $20$ ms in increasing duration order. Put record count on the horizontal axis and attach the correct ID to every point. What ID does the first displayed point represent?

### Comparing trajectories in a browser

- Explain when unified hover can support aligned comparisons.
- Compare legend controls, zoom, range controls and selection. Distinguish visible changes from recomputation.

**Example: Was the trial always faster?**

- At hours $9$ through $14$, stable release median waits are $[145,192,264,237,180,155]$ ms and trial waits are $[128,166,212,249,170,132]$ ms. The limit is $220$ ms. Compare exact hourly values, retain a fixed vertical scale, allow time-window exploration, and identify every hour at which the trial was slower.

- Explain how to distinguish a comparison between releases from a comparison against a service limit.

### 22.3 Exercises

**Problem 22.3.1: Selection under reordering**

- Observations `(id,group,x,y)` are `(k,A,2,8)`, `(m,B,4,2)`, `(r,A,6,4)`, `(p,B,1,5)`. Sort by decreasing vertical value and color by group. Supply a mapping from every trace and point position to source ID. Rebuild after filtering to $x>1$, verify identity and explain why a previously saved pair of positions may now fail.

**Problem 22.3.2: Asynchronous clocks**

- Series A reports $[5,9,6]$ at minutes $[0,5,10]$ and series B reports $[3,10,7]$ at $[0,6,10]$. Design a comparison that makes no unstated interpolation. Define valid paired differences, choose the hover behavior, and specify how the viewer can discover unmatched observations.

**Problem 22.3.3: An honest zoom**

- A line has daily values $[5,7,8,40,6,5,9]$. Provide a control that narrows the view to the final three days while retaining a meaningful full-period reference. Decide which quantities should remain fixed. Test the interpretation of a screenshot of the narrowed view with the legend hidden.

**Problem 22.3.4: Accessible comparison**

- Three routes have median latencies $[75,65,82]$ ms, tail latencies $[100,190,120]$ ms and sample sizes $[1000,12,700]$. Design a figure allowing route isolation and exact comparisons, with sample-size caveats available without hover. Supply an equivalent text description, a pointer-free method of inspecting the data, and a test plan for legend and reset behavior.
