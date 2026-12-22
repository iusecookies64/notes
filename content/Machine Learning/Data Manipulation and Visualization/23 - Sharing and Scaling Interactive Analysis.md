A browser receives a figure specification, renders a view and responds to events. Treat those as three distinct responsibilities. That distinction determines what a standalone file can do, how much data it must carry and what the recipient can recover.

Each example runs independently. The examples were tested with Python 3.11.15, pandas 3.1.0 and NumPy 2.4.6. Plotly 7.1.0 was used to build the figures. In a notebook, evaluate `fig` in the final line to display a figure.

# 23.1 Controls and state

When the viewer changes two controls, which parts of the figure should remember the first choice?

## Specify what each control owns

> [!abstract] Definition: View state
> A view state is the set of choices needed to reproduce the current representation, such as selected metric, visible groups, axis range and selected records.

A Plotly button names a browser operation in `method` and supplies its arguments in `args`. Think of the arguments as a compact change to an existing figure.

| Method | Intended change | Representative arguments |
| --- | --- | --- |
| `restyle` | Trace properties | A visibility vector or marker update, optionally targeted to trace indices |
| `relayout` | Layout properties | Axis range, title, or shapes |
| `update` | Both trace and layout properties | A data dictionary followed by a layout dictionary |
| `animate` | A transition to named frames | Frame selection and transition options |

Use `updatemenus` for buttons and dropdowns. A slider is a sequence of labeled steps with the same method-and-arguments idea. Its `active` index declares the selected position. Initialize the actual traces and layout consistently. A highlighted control alone does not initialize the chart's data.

A visibility vector has one entry per trace, in trace order. `True` draws a trace, `False` hides it from the plot and legend, and `"legendonly"` lets the viewer reveal it from the legend. If two controls write complete visibility vectors, the later operation can undo the earlier choice. When possible, let each control own different properties. Test both orders of operation.

> [!example] Example: Median or tail latency under load
> At loads of $100,200,300,400,500,600$ requests/s, median latency in milliseconds is $[42,45,51,62,82,108]$ and the $95$th percentile is $[75,82,102,158,290,460]$. Create a metric dropdown and a separate slider for the upper load bound. Keep a common vertical scale and make the controls commute.

**Solution:** The dropdown owns trace visibility and the vertical label. Slider steps set only the horizontal range. Initialize the median over the full domain.

```python
import pandas as pd

import plotly.graph_objects as go

x = [100, 200, 300, 400, 500, 600]
metrics = [("Median", [42, 45, 51, 62, 82, 108], "#38BDF8"),
           ("95th percentile", [75, 82, 102, 158, 290, 460], "#FACC15")]
fig = go.Figure()
buttons = []
for i, (label, values, color) in enumerate(metrics):
    mask = [j == i for j in range(len(metrics))]
    fig.add_trace(go.Scatter(x=x, y=values, visible=(i == 0), name=label,
                  mode="lines+markers", marker_size=10, line=dict(color=color, width=3),
                  hovertemplate="%{x} req/s · %{y} ms<extra></extra>"))
    buttons.append(dict(label=label, method="update",
                        args=[{"visible": mask}, {"yaxis.title.text": label + " (ms)"}]))
steps = [dict(label=str(v), method="relayout", args=[{"xaxis.range": [85, v + 5]}])
         for v in x[1:]]
fig.update_layout(
    template="plotly_dark", paper_bgcolor="#121212", plot_bgcolor="#121212",
    title="Latency under load", font_size=15, showlegend=False,
    xaxis=dict(title="Requests per second", range=[85, 605], dtick=100),
    yaxis=dict(title="Median (ms)", range=[0, 500]), margin=dict(t=130, b=125),
    updatemenus=[dict(type="dropdown", buttons=buttons, active=0,
                      x=0, xanchor="left", y=1, yanchor="bottom", pad=dict(b=14),
                      bgcolor="#23364C", font_color="#FFFFFF", showactive=False)],
    sliders=[dict(active=4, steps=steps, y=-0.2,
                  currentvalue={"prefix": "Upper load (req/s) · "})])
print([t.visible for t in fig.data], steps[1]["args"])
```

The initial mask is $[\mathrm{true},\mathrm{false}]$. The second slider step ends the view just beyond $300$ requests/s. Changing the metric afterwards leaves the chosen range intact. To see why a fixed vertical scale matters, compare the two views on a single set of axes.

> [!figure] Visualization: Median and tail latency under load
> ![[dmv-23-load-controls.webp]]
> The gap between the curves widens as load rises. The interactive version displays one metric at a time, so the shared scale lets you compare heights across selections.
>
> [Explore the interactive figure](load_controls.html). Change the metric and the load range in both orders. The vertical axis title names the displayed metric.

At $600$ requests/s the tail is $460$ ms while the median is $108$ ms. Common axes preserve that visual comparison. $\blacksquare$

## When predefined updates run out

Precomputed buttons work when all possible states fit in the file. For an arbitrary lasso selection, a linked summary may need the selected IDs and an aggregation over their rows. A client-side handler can subscribe to events such as `plotly_selected`, recover the selected keys and update another chart with Plotly.js. This requires JavaScript and permissible data in the browser.

Move computation behind an application endpoint when a selection requires fresh records, access checks or a query too large for the client. Validate the request and authorize the result at the server. If several requests race, render only the response corresponding to the current state. Decide whether new data preserves or resets zoom. Plotly's `uirevision` can preserve user changes across compatible updates with a stable revision key.

For a small finite product of choices, one composite selector can enumerate valid states. If there are $m$ metrics, $g$ groups and $t$ intervals, a full enumeration may require $mgt$ choices. The browser's ability to switch quickly says nothing about how many bytes were required to prepare those choices.

**Further reading** · [Dropdowns](https://plotly.com/python/dropdowns/) · [Sliders](https://plotly.com/python/sliders/)

## 23.1 Exercises

### Problem 23.1.1: A stale axis title

> [!abstract] Problem Statement
> A figure contains traces of counts $[2,4,8]$, percentages $[10,20,40]$ and costs $[40,60,90]$ cents over three days. Build a selector that shows one series at a time with its correct units, title and suitable range. Define every initial property and verify the full transition table including repeated selections.

### Problem 23.1.2: Competing selectors

> [!abstract] Problem Statement
> Four traces are ordered `A-read, A-write, B-read, B-write`. Two dropdowns independently choose a site and an operation. Construct a failing pair of controls that each appear correct from the initial state, then implement a design that preserves both choices for every sequence. Explain whether the design can remain entirely declarative.

### Problem 23.1.3: A slider with irregular dates

> [!abstract] Problem Statement
> A report covers January 1, 2, 9 and 20, 2025 with counts $[3,7,2,12]$. Compare a slider selecting cumulative date ranges with one selecting the last two observed dates. Provide initialization, boundary behavior, labels and verification for each. Discuss how a reader could confuse elapsed time with observation count.

### Problem 23.1.4: A linked selection

> [!abstract] Problem Statement
> A browser displays $20{,}000$ points with stable IDs. A lasso must update a category summary immediately and retrieve authorized details from a server. Two overlapping requests may return out of order. Specify the minimum client payload, event sequence, stale-response policy and behavior when the selection becomes empty. Identify which requirements a finite set of buttons cannot satisfy on its own.

---

# 23.2 Large datasets in the browser

Why can a chart that draws quickly still take several seconds to open?

## Measure the whole path

A figure travels through Python construction, serialization, transfer, browser parsing, drawing and subsequent interaction. Optimizing drawing alone can leave all previous costs untouched. Count traces and coordinates, then measure `len(fig.to_json().encode("utf-8"))`. That is the uncompressed figure specification in bytes. A full HTML document also includes the wrapper and sometimes the entire plotting library. Compressed network transfer and live browser memory are separate measurements.

For ordinary two-dimensional scatter plots, SVG supports crisp vector marks and rich styling. Large numbers of distinct SVG elements can place pressure on the browser. WebGL traces such as `Scattergl` submit work to the graphics system and can draw dense clouds efficiently. They still require data transfer and graphics resources. Support for particular symbols, styling, selection behavior and export can vary. A vector document containing a WebGL layer may still contain raster imagery.

Plotly can encode supported numerical arrays in a typed binary representation carried as base64. An array of $n$ values occupying $w$ bytes each has raw storage $nw$ bytes. Encoding that buffer alone takes $4\lceil nw/3\rceil$ base64 characters. Add metadata and every other field before treating that as a transfer estimate. Converting to narrower types is justified only if the range and precision are adequate.

Repeated text, thousands of traces, point-level hover details and duplicated arrays across controls can dominate. Profile representative interactions on the intended devices. A count measured on the Python side cannot establish frame rate or graphics memory consumption.

> [!example] Example: One cloud or a hundred traces?
> Construct $10{,}000$ points with integer coordinates $x=i$ and $y=i\bmod 97$ for $0\leq i<10000$. Store coordinates as $32$-bit integers. Compare the uncompressed figure sizes for one WebGL trace, one hundred WebGL traces of equal size and one SVG scatter trace.

**Solution:** Remove the template from the size experiment to reduce shared boilerplate. Keep the point arrays and marker mode equivalent.

```python
import pandas as pd

import numpy as np
import plotly.graph_objects as go

x = np.arange(10_000, dtype=np.int32)
y = x % 97
for trace, count in [(go.Scattergl, 1), (go.Scattergl, 100), (go.Scatter, 1)]:
    fig = go.Figure([trace(x=a, y=b, mode="markers")
                     for a, b in zip(np.split(x, count), np.split(y, count))])
    fig.update_layout(template=None, paper_bgcolor="#121212", plot_bgcolor="#121212",
                      font_color="#FFFFFF", showlegend=False)
    assert sum(len(t.x) for t in fig.data) == len(x)
    print(fig.data[0].type, len(fig.data), len(fig.to_json().encode("utf-8")))
```

All three variants carry the same $80{,}000$ raw coordinate bytes. Splitting the cloud repeats trace structure, while moving between a single SVG and WebGL trace changes little about its payload. In the tested environment the three specifications respectively used $107592$, $117797$ and $107590$ bytes. This experiment does not time a browser. $\blacksquare$

## Reduction changes the evidence

Sampling preserves individual records but can miss a rare class. If a simple random sample of $n$ records is drawn without replacement from $N$ records containing $K$ rare events, there are $\binom{N}{n}$ equally likely subsets and $\binom{N-K}{n}$ subsets with none of the rare events. Their ratio is the probability of missing the class, taking the numerator as zero when $n>N-K$.

A two-dimensional count grid answers a density question. It sacrifices individual coordinates and IDs. Keep bin edges, boundary conventions and total counts available for verification. If selecting a bin should retrieve its source rows, reproduce those same interval rules when querying the originals.

A time series needs different care. Every $k$th sample can erase periodic spikes. Minima and maxima per window preserve an envelope but lose timing unless their original coordinates are retained. Averaging windows estimates a trend. A viewer who clicks an average has selected a window, not a particular measurement. Define the unit of interaction again after reduction.

> [!example] Example: Spikes between samples
> Over $1000$ seconds indexed from zero, the load is $5$ except at seconds $49,149,\ldots,949$ where it is $100$. Compare every-tenth sampling starting at zero with means and maxima over successive $100$-second windows. Which summaries support a claim about peak load?

**Solution:** Retain original times while grouping. Use the maximum's original index to verify exactly which observation each maximum represents.

```python
import pandas as pd

import numpy as np

load = pd.Series(5, index=np.arange(1000))
load.iloc[49::100] = 100
windows = load.groupby(load.index // 100)
print(load.iloc[::10].max(), windows.mean().unique().tolist())
print(windows.max().unique().tolist(), windows.idxmax().tolist())
```

The regular sample peaks at $5$. Every window has mean $5.95$ and maximum $100$. The ten maximizing indices recover the ten reported spike times. A chart of means alone cannot reveal their height or distinguish a single spike from a broad, moderate increase. $\blacksquare$

**Further reading** · [High-performance visualization](https://plotly.com/python/performance/)

## 23.2 Exercises

### Problem 23.2.1: An invisible minority

> [!abstract] Problem Statement
> A population of $50{,}000$ records contains exactly $15$ failures. A uniform sample without replacement retains $1000$ rows. Derive and evaluate the probability that the figure contains no failures. Design an alternative retaining all failures and explain what visual or numerical adjustment is required before estimating prevalence.

### Problem 23.2.2: Coordinate precision

> [!abstract] Problem Statement
> A scatter plot carries $100{,}000$ horizontal coordinates defined by $10^9+i/100$ for integer $0\le i<100000$. Compare $32$- and $64$-bit floating-point storage in raw and serialized form. Count distinct positions preserved, specify a required resolution of $0.01$ and propose a representation that meets it. Check whether hover labels still show correct absolute values.

### Problem 23.2.3: Selection after binning

> [!abstract] Problem Statement
> Points are $(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)$. Both axes have edges $[0,1,2]$. Define a complete, disjoint binning convention, produce counts, and specify the query returning source IDs for every selectable cell. Test that selecting the union of all cells retrieves each point once.

### Problem 23.2.4: A browser budget

> [!abstract] Problem Statement
> A chart has $250{,}000$ points, two $64$-bit floating coordinates per point, one unique $36$-character ASCII key per point and $50$ groups. The uncompressed specification must fit in $3$ MiB. Estimate whether the full representation is feasible. Design separate alternatives for a density overview and exact record lookup. Specify independent tests for size, interaction latency, rare groups and identity preservation.

---

# 23.3 Delivery and disclosure

If the recipient can inspect the HTML file, which records have you actually shared?

## Choose the delivery contract

`fig.to_html` returns a string. `fig.write_html` writes a file. With `full_html=True` the result is a document. Use `full_html=False` to obtain an embeddable fragment with its initialization code. Pass a unique `div_id` for each figure. Repeated IDs can send an update to the wrong element.

| Choice for `include_plotlyjs` | Responsibility |
| --- | --- |
| `True` | The document embeds the library. Ordinary Cartesian charts can work offline. |
| `"cdn"` | A script is fetched from an external host. Availability and page policy matter. |
| `"directory"` | A companion bundle must travel with the document. |
| `False` | The surrounding page must already load a compatible Plotly.js bundle. |

A standalone library does not make remote assets local. Check for external images, map tiles and mathematical rendering dependencies. For a web application, passing a figure specification to an already loaded renderer can be simpler than inserting a fragment with inline scripts. Treat HTML as active content and use trusted inputs.

Give the containing element a usable height and allow responsive width. Pass `config={"responsive": True}` and avoid an unnecessarily rigid layout width. Test narrow screens and enlarged text. For keyboard users, provide ordinary labeled controls when native chart gestures are inadequate. Supply a visible summary and an accessible data table. A static export can preserve the main comparison in environments that block scripts. Plotly's static image path uses Kaleido with compatible browser support. A static alternative still needs descriptive text.

> [!example] Example: Two forms of the same result
> Daily intake is $[3,7,4]$ over days $1$ to $3$. Generate an offline HTML document and a fragment for a page that already loads Plotly.js. Use distinct IDs and compare their UTF-8 sizes without writing files. Supply a text equivalent.

**Solution:** Use the same figure data and responsive settings so the size difference largely reflects the bundled library.

```python
import pandas as pd

import plotly.graph_objects as go

fig = go.Figure(go.Bar(x=[1, 2, 3], y=[3, 7, 4], marker_color="#38BDF8"))
fig.update_layout(template="plotly_dark", paper_bgcolor="#121212", plot_bgcolor="#121212",
                  xaxis_title="Day", yaxis_title="Intake (records)")
opts = {"config": {"responsive": True}, "default_height": "420px"}
offline = fig.to_html(full_html=True, include_plotlyjs=True, div_id="intake-file", **opts)
fragment = fig.to_html(full_html=False, include_plotlyjs=False, div_id="intake-web", **opts)
print(len(offline.encode("utf-8")), len(fragment.encode("utf-8")))
print("Daily intake was 3, 7 and 4 records. Day 2 had the highest intake.")
```

The complete file includes the library. In the tested environment the document occupied $4823592$ bytes and the fragment $7533$ bytes. The fragment depends on the host page to render. The text preserves both the maximum and each underlying value without requiring hover. $\blacksquare$

## Audit the payload before sharing

> [!warning] Visibility is a display property
> A hidden trace, an unused hover field, a control's alternative data and an off-screen point can all be part of the exported specification. A person receiving the file can inspect its contents.

Start the public figure from an allowlist of permitted columns at the permitted grain. Review coordinates, text, names, annotations, custom data, IDs, metadata, frames and update arguments. Check whether aggregates expose small groups or permit reconstruction by differencing. Encoded numerical arrays can defeat a simple text search. A canary string is a useful regression test for a particular failure, never proof that the export contains only permitted data.

If disclosure rules differ between users, generate the allowed subset before rendering or serve authorized data on demand. Hiding a control or requiring a user to avoid the browser's source view offers no protection.

> [!example] Example: A hidden identifier
> A public summary may contain only the total count for region `N`. Two private records carry keys `private-A` and `private-B` and counts $2$ and $5$. Demonstrate in memory why hiding a detailed trace fails to enforce the release rule. Construct a permitted summary from scratch.

**Solution:** Inspect the specification before packaging. A separate public object helps ensure that no old controls or traces are inherited.

```python
import pandas as pd

import plotly.graph_objects as go

source = pd.DataFrame({"region": ["N", "N"], "key": ["private-A", "private-B"],
                       "count": [2, 5]})
private = go.Figure(go.Bar(x=source["key"], y=source["count"], visible=False))
summary = source.groupby("region", as_index=False)["count"].sum()
fig = go.Figure(go.Bar(x=summary["region"], y=summary["count"]))
for chart in (private, fig):
    chart.update_layout(template="plotly_dark", paper_bgcolor="#121212", plot_bgcolor="#121212")
print("private-A" in private.to_json(), "private-A" in fig.to_json(), list(fig.data[0].y))
```

The private key is present in the hidden chart and absent from the new one. The public trace contains the regional count $7$. The justification for sharing comes from constructing the allowed aggregate and checking the full specification. The string test confirms only this particular key's absence. $\blacksquare$

**Further reading** · [Interactive HTML export](https://plotly.com/python/interactive-html-export/) · [Static image export](https://plotly.com/python/static-image-export/)

## 23.3 Exercises

### Problem 23.3.1: An offline handoff

> [!abstract] Problem Statement
> A reader will open a report from a disconnected laptop. It contains four ordinary Cartesian figures and one externally hosted logo. Design two deployment packages, one requiring exactly one HTML file and another allowing companion files. Account for library duplication, the logo, initialization order, and what happens when a companion is missing. Provide a test plan for offline use.

### Problem 23.3.2: A restricted release

> [!abstract] Problem Statement
> A chart has visible regional totals, hidden store traces, store IDs in custom data, an annotation containing a manager's email and a slider with store-level arrays. Only regional totals and region names may be shared. Define a reconstruction procedure and a test that detects each forbidden element even when displayed hover text contains no identifiers.

### Problem 23.3.3: An accessible fallback

> [!abstract] Problem Statement
> Four categories `A,B,C,D` have counts $[21,22,8,0]$ and the final category had a reporting outage for half the period. Design a responsive figure, keyboard-accessible alternative and concise textual summary. State which conclusions are defensible and specify what remains available if scripts, color and hover all disappear.

### Problem 23.3.4: Differencing across controls

> [!abstract] Problem Statement
> A report allows totals for all sites and for all sites except site `Z`. The totals are $124$ and $118$ respectively. Site-level counts are confidential even when no ID appears in a trace. Analyze the disclosure, design a revised release policy that retains a useful comparison, and identify what must be reviewed across separate published files.

---

# Skeleton Index

## 23.1 Controls and state

### Specify what each control owns

- Define view state and specify the effects of each update method.
- Explain visibility vectors, control initialization and interference between independent-looking controls.

**Example: Median or tail latency under load**

- At loads of $100,200,300,400,500,600$ requests/s, median latency in milliseconds is $[42,45,51,62,82,108]$ and the $95$th percentile is $[75,82,102,158,290,460]$. Create a metric dropdown and a separate slider for the upper load bound. Keep a common vertical scale and make the controls commute.

- Explain how the choice of vertical limits affects comparisons between successive metric selections.

### When predefined updates run out

- Decide between predefined updates, browser handlers and server computations.
- Analyze the growth of a control state space, stale responses and zoom persistence.

### 23.1 Exercises

**Problem 23.1.1: A stale axis title**

- A figure contains traces of counts $[2,4,8]$, percentages $[10,20,40]$ and costs $[40,60,90]$ cents over three days. Build a selector that shows one series at a time with its correct units, title and suitable range. Define every initial property and verify the full transition table including repeated selections.

**Problem 23.1.2: Competing selectors**

- Four traces are ordered `A-read, A-write, B-read, B-write`. Two dropdowns independently choose a site and an operation. Construct a failing pair of controls that each appear correct from the initial state, then implement a design that preserves both choices for every sequence. Explain whether the design can remain entirely declarative.

**Problem 23.1.3: A slider with irregular dates**

- A report covers January 1, 2, 9 and 20, 2025 with counts $[3,7,2,12]$. Compare a slider selecting cumulative date ranges with one selecting the last two observed dates. Provide initialization, boundary behavior, labels and verification for each. Discuss how a reader could confuse elapsed time with observation count.

**Problem 23.1.4: A linked selection**

- A browser displays $20{,}000$ points with stable IDs. A lasso must update a category summary immediately and retrieve authorized details from a server. Two overlapping requests may return out of order. Specify the minimum client payload, event sequence, stale-response policy and behavior when the selection becomes empty. Identify which requirements a finite set of buttons cannot satisfy on its own.

## 23.2 Large datasets in the browser

### Measure the whole path

- Separate the costs of serialization, transfer, drawing and interaction. Derive a typed-buffer payload estimate.
- Compare SVG and WebGL and specify how to evaluate trace count, precision, interactivity and export quality.

**Example: One cloud or a hundred traces?**

- Construct $10{,}000$ points with integer coordinates $x=i$ and $y=i\bmod 97$ for $0\leq i<10000$. Store coordinates as $32$-bit integers. Compare the uncompressed figure sizes for one WebGL trace, one hundred WebGL traces of equal size and one SVG scatter trace.

### Reduction changes the evidence

- Derive the probability of losing a rare group in a fixed-size sample.
- Compare thinning, sampling, envelopes, time aggregation and spatial binning. Explain how each changes selection identity.

**Example: Spikes between samples**

- Over $1000$ seconds indexed from zero, the load is $5$ except at seconds $49,149,\ldots,949$ where it is $100$. Compare every-tenth sampling starting at zero with means and maxima over successive $100$-second windows. Which summaries support a claim about peak load?

### 23.2 Exercises

**Problem 23.2.1: An invisible minority**

- A population of $50{,}000$ records contains exactly $15$ failures. A uniform sample without replacement retains $1000$ rows. Derive and evaluate the probability that the figure contains no failures. Design an alternative retaining all failures and explain what visual or numerical adjustment is required before estimating prevalence.

**Problem 23.2.2: Coordinate precision**

- A scatter plot carries $100{,}000$ horizontal coordinates defined by $10^9+i/100$ for integer $0\le i<100000$. Compare $32$- and $64$-bit floating-point storage in raw and serialized form. Count distinct positions preserved, specify a required resolution of $0.01$ and propose a representation that meets it. Check whether hover labels still show correct absolute values.

**Problem 23.2.3: Selection after binning**

- Points are $(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)$. Both axes have edges $[0,1,2]$. Define a complete, disjoint binning convention, produce counts, and specify the query returning source IDs for every selectable cell. Test that selecting the union of all cells retrieves each point once.

**Problem 23.2.4: A browser budget**

- A chart has $250{,}000$ points, two $64$-bit floating coordinates per point, one unique $36$-character ASCII key per point and $50$ groups. The uncompressed specification must fit in $3$ MiB. Estimate whether the full representation is feasible. Design separate alternatives for a density overview and exact record lookup. Specify independent tests for size, interaction latency, rare groups and identity preservation.

## 23.3 Delivery and disclosure

### Choose the delivery contract

- Compare standalone, externally hosted, companion-file and embedded rendering.
- Specify dependencies, container sizing, identifiers, keyboard operation and noninteractive fallbacks.

**Example: Two forms of the same result**

- Daily intake is $[3,7,4]$ over days $1$ to $3$. Generate an offline HTML document and a fragment for a page that already loads Plotly.js. Use distinct IDs and compare their UTF-8 sizes without writing files. Supply a text equivalent.

### Audit the payload before sharing

- Explain how to audit a figure for embedded data and indirect disclosure.
- Compare presentation controls with access control. State the limitations of searching a serialized output.

**Example: A hidden identifier**

- A public summary may contain only the total count for region `N`. Two private records carry keys `private-A` and `private-B` and counts $2$ and $5$. Demonstrate in memory why hiding a detailed trace fails to enforce the release rule. Construct a permitted summary from scratch.

### 23.3 Exercises

**Problem 23.3.1: An offline handoff**

- A reader will open a report from a disconnected laptop. It contains four ordinary Cartesian figures and one externally hosted logo. Design two deployment packages, one requiring exactly one HTML file and another allowing companion files. Account for library duplication, the logo, initialization order, and what happens when a companion is missing. Provide a test plan for offline use.

**Problem 23.3.2: A restricted release**

- A chart has visible regional totals, hidden store traces, store IDs in custom data, an annotation containing a manager's email and a slider with store-level arrays. Only regional totals and region names may be shared. Define a reconstruction procedure and a test that detects each forbidden element even when displayed hover text contains no identifiers.

**Problem 23.3.3: An accessible fallback**

- Four categories `A,B,C,D` have counts $[21,22,8,0]$ and the final category had a reporting outage for half the period. Design a responsive figure, keyboard-accessible alternative and concise textual summary. State which conclusions are defensible and specify what remains available if scripts, color and hover all disappear.

**Problem 23.3.4: Differencing across controls**

- A report allows totals for all sites and for all sites except site `Z`. The totals are $124$ and $118$ respectively. Site-level counts are confidential even when no ID appears in a trace. Analyze the disclosure, design a revised release policy that retains a useful comparison, and identify what must be reviewed across separate published files.
