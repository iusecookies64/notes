# 18.1 Plotting functions as interfaces

A reliable plotting function behaves much like a reusable UI component. What data can it accept, which part of the page does it own, and what can the caller change afterward?

*Code environment for this chapter — Matplotlib 3.11.2, Seaborn 0.13.2, pandas 3.1.0, NumPy 2.4.6. Each worked example runs independently.*

## Separate the numerical decision from the drawing decision

Suppose a service reports throughput by queue. Dropping a queue with missing measurements during data preparation can move every subsequent mark to a new position. Replacing its missing rate by zero instead asserts the service handled no work. Neither decision belongs in an artist's styling code.

Write down the row grain, units, required fields, category order, and meaning of missing values before rendering. Preparation should produce aligned labels and values, flags for missing entries, and any supporting counts. It should reject incompatible inputs before adding the first artist. The prepared values can then be tested without a display.

> [!abstract] Definition: Plotting interface
> A plotting interface specifies the accepted data, the target Axes, ownership of layout and state, changes made to the target, and handles returned for later editing.

A function of the form `draw(ax, values, *, color, label)` can add artists to a supplied Axes. The caller owns the Figure, chooses a layout, coordinates shared limits and legends, and decides when to save or close. Return a `Line2D`, a collection, a collection of handles, or a documented mapping. This is how the caller can attach an annotation without depending on an artist's position inside `ax.lines`.

> [!note] Repeated calls
> Adding artists to an Axes changes its state. Document whether a second call overlays data, replaces specified handles, or requires a fresh Axes. Calling `ax.clear()` inside a helper can erase another layer and reset tick formatting.

## Design for absent and extreme data

An empty subset calls for a deliberate message within the panel, placed in Axes coordinates so the data limits cannot move it. A missing category can retain its tick and receive a distinct label. For a missing time point, insert a NaN at its expected coordinate to break a line. Removing that row altogether can draw a misleading segment across the gap.

Use the same category-to-color mapping on each call. A local `plt.rc_context` around Figure creation can apply coordinated settings while restoring defaults afterward. Keep changes to shared limits with the caller. For extreme ranges, inspect whether a logarithmic scale is meaningful, whether zero is possible, and whether a second panel would communicate both the full range and local variation. Never discard valid extremes simply to give the middle more space.

> [!example] Example: A reusable throughput panel
> Two queues receive measurements at minutes $0$ through $5$. Queue A handles $[2,4,6,7,7,8]$ jobs per second. Queue B handles $[3,5,\mathrm{missing},6,8,9]$. Draw comparable panels, show a target of $7$ jobs per second, and preserve the missing interval. Return a handle for modifying the measured series.

**Solution:** Prepare one vector per queue using a NaN for the missed reading. Let the caller own the common scale and the shared legend. The helper checks the inputs and uses the given Axes only.

```python
import numpy as np
import matplotlib.pyplot as plt

def throughput(ax, time, rate, label):
    t, y = np.asarray(time), np.asarray(rate, dtype=float)
    if t.ndim != 1 or t.shape != y.shape or not np.all(t[1:] > t[:-1]):
        raise ValueError("Expected aligned vectors in strictly increasing time")
    if np.isinf(y).any() or (y < 0).any():
        raise ValueError("Expected nonnegative rates or missing observations")
    ax.set_title(label, loc="left")
    ax.axhline(7, color="#FACC15", ls="--", label="Target")
    if not np.isfinite(y).any():
        ax.text(.5, .5, "No readings", transform=ax.transAxes, ha="center")
        return None
    line, = ax.plot(t, y, color="#38BDF8", marker="o", label="Observed")
    return line

fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8, 3.6), layout="constrained")
t = np.arange(6)
a = throughput(axes[0], t, [2, 4, 6, 7, 7, 8], "Queue A")
b = throughput(axes[1], t, [3, 5, np.nan, 6, 8, 9], "Queue B")
b.set_marker("s")
axes[0].set(ylim=(0, 10), ylabel="Jobs per second")
for ax in axes:
    ax.set(xticks=t, xlabel="Minute")
fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=2)
assert np.isnan(b.get_ydata()[2])
plt.close(fig)
```

> [!figure] Visualization: Throughput with a missing measurement
> ![[dmv-18-1.webp]]
> Follow the measured lines against the dashed target. The break in queue $B$ marks a missing observation, leaving its throughput at that minute unknown.

Queue B has no measured value at minute $2$. The gap prevents a viewer from reading a precise crossing time from an interpolated segment. Both panels use the same vertical scale. The caller changed the second marker through the returned handle. In these examples, display or export the figure before `plt.close` when running interactively. $\blacksquare$

## 18.1 Exercises

### Problem 18.1.1: Contract design

> [!abstract] Problem Statement
> A weekly service chart accepts labels, median durations, and sample sizes. Categories must appear in a fixed order, including weeks where one category is absent. Define and implement separate preparation and rendering functions. Specify how each treats duplicate labels, unknown categories, zero observations, and durations equal to zero. Supply four tests that require no visual inspection.

### Problem 18.1.2: Repeated overlays

> [!abstract] Problem Statement
> An Axes already contains an annotation and a reference band. Add two chronological series with one helper, then replace only the second series with revised data of a different length. Preserve existing objects and correct limits. Document what the helper returns and which actions belong to the caller.

### Problem 18.1.3: Calendar gaps

> [!abstract] Problem Statement
> Readings at minutes $[0,1,4,5,7]$ are $[2,3,4,3,2]$. A reading was expected every minute from $0$ through $7$. Prepare a display that preserves observed points and every break in coverage. Demonstrate that the same interface handles a day with no readings and an isolated single reading.

### Problem 18.1.4: Extreme regimes

> [!abstract] Problem Statement
> Four panels contain positive measurements ranging from $0.01$ to $10^5$, one valid zero, and occasional missing values. The audience needs both absolute and proportional comparisons. Design a reusable rendering interface and justify its scale choices, treatment of zero, communication of missingness, and comparison guarantees.

---

# 18.2 Typography and export

Why does a crisp notebook figure turn into unreadable text when dropped into a paper? The relevant size is the one at which a reader encounters the image.

## From page width to pixels

Matplotlib's `figsize` specifies width and height in inches. The raster export resolution determines how many pixels cover each inch. Typographic points specify text sizes, with $72$ points per inch. For a width $W$ inches, resolution $D$ pixels per inch, and text size $s$ points, the nominal dimensions are

$$
\begin{aligned}
W_{\mathrm{px}}&=WD,\\
s_{\mathrm{px}}&=sD/72.
\end{aligned}
$$

The second expression describes a nominal font size. Individual glyphs occupy different fractions of the available space. Increasing resolution while leaving the final physical size fixed improves sampling without increasing the printed font size. Reducing the displayed width by half scales the text down too.

Choose an intended reading order. A concise panel title should establish the comparison. Axis titles carry units, tick labels give scale, and annotations name a few important observations. Use a limited set of sizes and weights. Long category labels often benefit more from horizontal room than rotation.

Use Mathtext for short expressions such as `r"$\sigma$ (ms)"`. Raw strings preserve backslashes. Verify that chosen fonts cover symbols and language-specific characters. A PDF can embed fonts, while SVG may preserve text or convert glyphs to paths. Text permits selection and editing but depends on compatible fonts. Paths preserve outlines at the expense of searchability. See [Matplotlib fonts](https://matplotlib.org/stable/users/explain/text/fonts.html).

## Choosing a representation

A raster stores a grid of pixels. PNG is lossless, while WebP can trade some fidelity for smaller files. Vector PDF or SVG can describe curves, text, and paths independently of a fixed raster grid. Dense point collections can generate huge vector files. Applying `rasterized=True` to a dense layer in a vector export can preserve vector text while limiting the cost of the points.

`fig.savefig` accepts a path or a binary stream. Use explicit `format=` when the filename cannot identify the format. `bbox_inches="tight"` recomputes output bounds around contributing artists and `pad_inches` controls the surrounding margin. This is useful for a standalone note, but the resulting pixel dimensions can differ from the nominal canvas. When exact dimensions matter, use a fixed canvas and arrange artists within it. Constrained layout helps reserve space for titles and labels.

Transparency makes the host page part of the color scheme. A transparent chart with white ticks may disappear on a white page. Specify an opaque background when contrast depends on it. The [Figure.savefig reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.savefig.html) documents format-dependent parameters.

> [!example] Example: An exact-size report image
> A report needs a $900$ by $450$ pixel PNG representing a $6$ by $3$ inch panel. The times $[1,2,3]$ seconds have measured amplitudes $[2,5,4]$ mV. Derive the required pixel density and export to an in-memory stream with the specified geometry.

**Solution:** The required resolution is $900/6=150$ pixels per inch. Fix both the export bounds and the physical canvas so no external style can request automatic cropping.

```python
from io import BytesIO
import matplotlib.pyplot as plt

with plt.rc_context({"savefig.bbox": None, "font.size": 11}):
    fig, ax = plt.subplots(figsize=(6, 3), layout="constrained")
    ax.plot([1, 2, 3], [2, 5, 4], "o-")
    ax.set(xlabel="Time (s)", ylabel="Amplitude (mV)")
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=150, transparent=False)
    print(len(buffer.getvalue()) > 0)
    plt.close(fig)
```

The stream contains an encoded PNG. The fixed export geometry gives $6(150)=900$ and $3(150)=450$ pixels. The nonempty-stream test establishes that data was written. It cannot establish legibility or detect a clipped label. $\blacksquare$

## 18.2 Exercises

### Problem 18.2.1: Two destinations

> [!abstract] Problem Statement
> A plot designed at $8$ by $5$ inches with $12$-point ticks is exported at $180$ pixels per inch, then placed at a width of $3.2$ inches. Compute the raster dimensions and effective printed tick size. Redesign the original so the final ticks occupy at least $9$ points and the final image supplies at least $300$ pixels per inch.

### Problem 18.2.2: Mixed layers

> [!abstract] Problem Statement
> A figure contains $500000$ low-opacity points, two fitted curves, and mathematical labels. Propose independent export policies for a PDF paper, a compressed web preview, and a slide deck with an unknown background. Justify the rendering strategy for each layer and the treatment of text.

### Problem 18.2.3: Cropped coordinates

> [!abstract] Problem Statement
> Two panels must have identical $1200$ by $800$ pixel dimensions, but their labels differ substantially in length. Explain why independent tight exports may violate the requirement. Implement a fixed-geometry export for both, and specify checks for label accommodation and comparable plotting regions.

### Problem 18.2.4: Typography audit

> [!abstract] Problem Statement
> A multilingual figure uses a custom font, Greek symbols, a minus sign, rotated dates, and a title twice as tall as the plotting region. Design an editable SVG workflow and a portable print workflow. Explain how to preserve negative signs and mathematical meaning, prevent substitution errors, and prioritize readability under a fixed page width.

---

# 18.3 Editing and critique

If the chart vanished, what claim would the title and caption leave behind? Use that claim as the starting point for an audit. It must be supported by the quantity actually drawn.

## Audit the comparison

Identify the observational unit, eligible population, time window, groups, filtering decisions, and denominator. Recalculate a prominent point from the underlying values. Check that its label and visual position refer to the same unit. For summaries, ask what uncertainty or spread is suppressed. A line can imply continuity, and a smooth curve can imply a mechanism. Decide whether those implications match the evidence.

An absolute difference in rates is measured in percentage points when the rates are expressed as percentages. A relative change divides that difference by the baseline rate. The latter becomes undefined at a zero baseline. Choose the comparison that answers the question and label it explicitly.

Then inspect visual emphasis. A dramatic color, thick line, unusually large mark, or isolated annotation directs attention. Use it to identify the intended contrast. Preserve context around the selected observation. Remove redundant digits, decorations, and legends when direct labels convey the same information. Check for clipped extremes, overlapping labels, inconsistent category order, and uncertainty intervals cut off by axis limits.

## Caption, alternative description, and table

A caption gives the figure's scope and interpretive conditions. Include the data source or version, period, eligibility rules, metric definition, and any interval convention needed for interpretation. Put longer transformation details in a linked methods note.

An accessible description communicates the chart's purpose and the important relationships in reading order. Give representative values, notable exceptions, and missing coverage. A reader should be able to understand the main comparison without color or spatial references. A table serves a different purpose. Use it for exact lookup, subgroup denominators, detailed uncertainty bounds, or a complete machine-readable alternative. Preserve a shared category order and units across figure and table.

> [!example] Example: Editing a claim about reliability
> A chart titled “The patch halved failures” compares $40$ failures in $1000$ attempts before deployment with $20$ in $400$ attempts afterward. The periods are two consecutive weeks and the logs contain all attempts. Audit the title, specify a replacement, and write a caption and accessible description.

**Solution:** The title counts failures while readers may interpret it as a statement about failure probability. Compute both quantities and keep the time ordering separate from any causal claim.

```python
import numpy as np

failures = np.array([40, 20])
attempts = np.array([1000, 400])
pct = 100 * failures / attempts
print(pct.tolist(), pct[1] - pct[0])
```

The rates are $4\%$ and $5\%$, a rise of one percentage point. A defensible title is **Weekly failure rate rose from $4\%$ to $5\%$**.

**Caption.** Deployment logs for the weeks immediately before and after release. Rates divide failed attempts by all recorded attempts in each week. Workload composition was uncontrolled.

**Accessible description.** The first week recorded $40$ failures among $1000$ attempts. The following week recorded $20$ among $400$. Failure counts fell while the fraction of attempts failing rose. The comparison cannot isolate the patch's effect. $\blacksquare$

## 18.3 Exercises

### Problem 18.3.1: Hidden denominator

> [!abstract] Problem Statement
> A poster claims a region became twice as dangerous because recorded incidents rose from $30$ to $60$. Recorded exposure rose from $20000$ to $75000$ person-hours. Calculate count and exposure-based comparisons, write a defensible title, and specify what the figure and table must each show.

### Problem 18.3.2: Clipped interval

> [!abstract] Problem Statement
> A chart shows estimated differences $[-2,1,4]$ with respective intervals $[-6,2]$, $[-1,3]$, and $[2,9]$. Its vertical limits are $[-3,5]$, and only the last estimate is highlighted. Audit the implications. Redesign the graphic and write an accessible description that conveys interval uncertainty without claiming a significance test.

### Problem 18.3.3: Conflicting coverage

> [!abstract] Problem Statement
> A monthly panel for two clinics has all twelve months for A but only January, March, June, and December for B. A seasonal trend is plausible. Define one defensible comparison, critique a chart that connects all available dates, and write the required caption, fallback table structure, and missing-data policy.

### Problem 18.3.4: Editorial handoff

> [!abstract] Problem Statement
> A report compares model response times using per-request logs, a median curve, and a shaded band that the author has not defined. Some requests time out after $30$ seconds and were omitted. Draft an audit request specifying the information needed before publication, then design a figure and companion table under an explicit assumption about timeout handling. Distinguish supported claims from conclusions that require further evidence.

---

# Skeleton Index

## 18.1 Plotting functions as interfaces

### Separate the numerical decision from the drawing decision

- Define a plotting interface and assign responsibility for preparation, rendering, layout, and export.
- Explain the consequences of repeated calls, returned handles, and clearing an Axes.

### Design for absent and extreme data

- Specify behavior for empty subsets, missing categories, time gaps, and extreme values.
- Compare explicit visual mappings with mutable plotting state and explain the ownership of shared limits.

**Example: A reusable throughput panel**

- Two queues receive measurements at minutes $0$ through $5$. Queue A handles $[2,4,6,7,7,8]$ jobs per second. Queue B handles $[3,5,\mathrm{missing},6,8,9]$. Draw comparable panels, show a target of $7$ jobs per second, and preserve the missing interval. Return a handle for modifying the measured series.

- Explain how a missing measurement should affect the trace and the target reference.

### 18.1 Exercises

**Problem 18.1.1: Contract design**

- A weekly service chart accepts labels, median durations, and sample sizes. Categories must appear in a fixed order, including weeks where one category is absent. Define and implement separate preparation and rendering functions. Specify how each treats duplicate labels, unknown categories, zero observations, and durations equal to zero. Supply four tests that require no visual inspection.

**Problem 18.1.2: Repeated overlays**

- An Axes already contains an annotation and a reference band. Add two chronological series with one helper, then replace only the second series with revised data of a different length. Preserve existing objects and correct limits. Document what the helper returns and which actions belong to the caller.

**Problem 18.1.3: Calendar gaps**

- Readings at minutes $[0,1,4,5,7]$ are $[2,3,4,3,2]$. A reading was expected every minute from $0$ through $7$. Prepare a display that preserves observed points and every break in coverage. Demonstrate that the same interface handles a day with no readings and an isolated single reading.

**Problem 18.1.4: Extreme regimes**

- Four panels contain positive measurements ranging from $0.01$ to $10^5$, one valid zero, and occasional missing values. The audience needs both absolute and proportional comparisons. Design a reusable rendering interface and justify its scale choices, treatment of zero, communication of missingness, and comparison guarantees.

## 18.2 Typography and export

### From page width to pixels

- Derive raster dimensions and nominal font size from physical units. Analyze resizing after export.
- Design a type hierarchy and explain Mathtext, missing glyphs, font embedding, and SVG text policies.

### Choosing a representation

- Compare raster, vector, and hybrid outputs for text, lines, and dense data.
- Explain how cropping, padding, layout, background, and transparency affect file dimensions and readability.

**Example: An exact-size report image**

- A report needs a $900$ by $450$ pixel PNG representing a $6$ by $3$ inch panel. The times $[1,2,3]$ seconds have measured amplitudes $[2,5,4]$ mV. Derive the required pixel density and export to an in-memory stream with the specified geometry.

### 18.2 Exercises

**Problem 18.2.1: Two destinations**

- A plot designed at $8$ by $5$ inches with $12$-point ticks is exported at $180$ pixels per inch, then placed at a width of $3.2$ inches. Compute the raster dimensions and effective printed tick size. Redesign the original so the final ticks occupy at least $9$ points and the final image supplies at least $300$ pixels per inch.

**Problem 18.2.2: Mixed layers**

- A figure contains $500000$ low-opacity points, two fitted curves, and mathematical labels. Propose independent export policies for a PDF paper, a compressed web preview, and a slide deck with an unknown background. Justify the rendering strategy for each layer and the treatment of text.

**Problem 18.2.3: Cropped coordinates**

- Two panels must have identical $1200$ by $800$ pixel dimensions, but their labels differ substantially in length. Explain why independent tight exports may violate the requirement. Implement a fixed-geometry export for both, and specify checks for label accommodation and comparable plotting regions.

**Problem 18.2.4: Typography audit**

- A multilingual figure uses a custom font, Greek symbols, a minus sign, rotated dates, and a title twice as tall as the plotting region. Design an editable SVG workflow and a portable print workflow. Explain how to preserve negative signs and mathematical meaning, prevent substitution errors, and prioritize readability under a fixed page width.

## 18.3 Editing and critique

### Audit the comparison

- Audit population, units, aggregation, denominators, and implicit assumptions in the marks.
- Distinguish absolute and relative rate changes and explain zero-baseline behavior.
- Evaluate visual emphasis, reference context, clipping, and clutter.

### Caption, alternative description, and table

- Distinguish the responsibilities of a title, caption, accessible description, methods note, and companion table.

**Example: Editing a claim about reliability**

- A chart titled “The patch halved failures” compares $40$ failures in $1000$ attempts before deployment with $20$ in $400$ attempts afterward. The periods are two consecutive weeks and the logs contain all attempts. Audit the title, specify a replacement, and write a caption and accessible description.

### 18.3 Exercises

**Problem 18.3.1: Hidden denominator**

- A poster claims a region became twice as dangerous because recorded incidents rose from $30$ to $60$. Recorded exposure rose from $20000$ to $75000$ person-hours. Calculate count and exposure-based comparisons, write a defensible title, and specify what the figure and table must each show.

**Problem 18.3.2: Clipped interval**

- A chart shows estimated differences $[-2,1,4]$ with respective intervals $[-6,2]$, $[-1,3]$, and $[2,9]$. Its vertical limits are $[-3,5]$, and only the last estimate is highlighted. Audit the implications. Redesign the graphic and write an accessible description that conveys interval uncertainty without claiming a significance test.

**Problem 18.3.3: Conflicting coverage**

- A monthly panel for two clinics has all twelve months for A but only January, March, June, and December for B. A seasonal trend is plausible. Define one defensible comparison, critique a chart that connects all available dates, and write the required caption, fallback table structure, and missing-data policy.

**Problem 18.3.4: Editorial handoff**

- A report compares model response times using per-request logs, a median curve, and a shaded band that the author has not defined. Some requests time out after $30$ seconds and were omitted. Draft an audit request specifying the information needed before publication, then design a figure and companion table under an explicit assumption about timeout handling. Distinguish supported claims from conclusions that require further evidence.
