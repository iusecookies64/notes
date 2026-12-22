# 15.1 Figures and axes

You created a second plot and now a title appears above the wrong one. Which Python object actually owns that title?

Each example runs independently with Python $3.11.15$, Matplotlib $3.11.2$, and NumPy $2.4.6$. The code renders without opening a window. To explore interactively, insert `plt.show()` before `plt.close(fig)`.

## Figure, Axes, Axis, and Artist

A rendered figure is the result of drawing a collection of objects. A useful analogy from interface development is a component tree. A container owns children and can apply defaults, while individual children retain editable properties. Matplotlib calls the objects that participate in drawing **Artists**. The [Artist guide](https://matplotlib.org/stable/users/explain/artists/index.html) describes the hierarchy.

| Object | Responsibility | Useful entry points |
| --- | --- | --- |
| Figure | Owns the complete composition, including panels and shared text | `fig.axes`, `fig.suptitle`, `fig.savefig` |
| Axes | Contains a plotting region with data, limits, scales, and annotations | `ax.plot`, `ax.set_xlim`, `ax.set_title` |
| Axis | Controls one coordinate direction, including tick locations and labels | `ax.xaxis`, `ax.yaxis` |
| Individual Artist | Draws a line, patch, label, collection, or other element | `line.set_color`, `text.set_text` |

The plural-looking name `Axes` refers to **one** plotting region. A standard two-dimensional Axes owns an x-axis and a y-axis. A Figure can contain several Axes, including extra ones created for colorbars.

The pyplot interface tracks a current figure and a current Axes. Calling `plt.plot` sends the request to the current Axes, creating objects if needed. An explicit `ax.plot` sends the request to that specific instance. Prefer passing an Axes into reusable plotting code so the function can draw safely inside a larger composition.

`fig, ax = plt.subplots()` returns a Figure and a single Axes. By default `plt.subplots(1, 3)` returns a one-dimensional array of three Axes alongside the Figure. A grid with multiple rows and columns produces a two-dimensional array. For code that supports arbitrary grid sizes, specify `squeeze=False` and consistently index panels by row and column. See the [subplots reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html).

## Handles and the render cycle

A call to `plot` returns a list of Line2D objects because a single call can create several lines. The comma in `line, = ax.plot(x, y)` unpacks a one-element list. A scatter call returns a collection whose offsets can be edited together. A bar call returns a container holding individual rectangle patches. A title call returns a Text object. Retaining these handles lets you change a precise part of a figure without guessing its position among other children.

An edit changes Artist state. A canvas draw asks the renderer to turn that state into visible output. `fig.canvas.draw()` performs a synchronous draw, which is useful before measuring text or layout. `draw_idle()` requests a redraw when an interactive event loop is ready. A changed line may lie outside its old limits. For ordinary lines with automatic limits enabled, `ax.relim()` and `ax.autoscale_view()` recalculate data and view limits. Collections require separate care. Set known limits explicitly when a comparison has a fixed range.

`fig.savefig(...)` renders that Figure to a file. `plt.show()` displays open figures using the current backend. `plt.close(fig)` releases pyplot's registration of the figure. Other Python references can still keep it alive. In a loop, create, render, and close each figure to avoid accumulating registered figures.

> [!example] Example: Correct one panel without replacing it
> Two instruments report $[2,3,4,5]$ and $[2,3,4,5]$ at successive sample numbers $1$ through $4$. After building both panels, correct the final value of the second instrument to $9$. Preserve the original trace as a reference in that panel and keep identical scales.

**Solution:** Store the returned handles. Add a dashed reference before changing the second line and its title. Choose a shared vertical range that already covers the corrected value.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    x = np.arange(1, 5)
    original = np.array([2, 3, 4, 5])
    fig, grid = plt.subplots(1, 2, figsize=(8, 3.2), squeeze=False,
                             sharey=True, layout="constrained")
    lines, titles = [], []
    for i, ax in enumerate(grid[0]):
        line, = ax.plot(x, original, "o-", lw=2, color="#38BDF8")
        lines.append(line)
        titles.append(ax.set_title(f"Instrument {i + 1}"))
        ax.set(xticks=x, ylim=(0, 10), xlabel="Sample")
        ax.grid()
    grid[0, 0].set_ylabel("Reading")
    right = grid[0, 1]
    right.plot(x, original, "--", color="#FACC15", label="Original", zorder=1)
    lines[1].set_ydata([2, 3, 4, 9])
    titles[1].set_text("Instrument 2, corrected")
    right.legend(loc="upper left", frameon=False)
    assert lines[1].axes is right
    assert lines[0].get_ydata()[-1] == 5
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Correcting one instrument’s trace
> ![[dmv-15-1.webp]]
> Look at the last sample in the second panel. The dashed trace preserves the earlier reading, so you can identify the correction without losing the reference.

The second instrument's solid line reaches $9$ and the dashed reference ends at $5$. The traces coincide at the first three samples. Giving the reference a lower drawing order keeps it from masking the solid trace there. The two line handles belong to distinct Axes even though they share vertical limits. $\blacksquare$

## 15.1 Exercises

### Problem 15.1.1: A variable grid

> [!abstract] Problem Statement
> A report accepts any positive number of panels. Each panel $i$, numbered from $1$, shows $y=ix$ for integer $x$ from $0$ to $4$. Draw reports for $1,2,$ and $5$ panels using at most two columns. Verify that every requested panel has a unique Axes, the correct line, and a title, and that unused space contains no stray ticks.

### Problem 15.1.2: Unexpected ownership

> [!abstract] Problem Statement
> A helper takes an Axes argument, calls `plt.title("Baseline")`, and then invokes `ax.plot([0, 1], [2, 4])`. Construct a two-panel figure in which the title and line appear in different panels. Explain the ownership of each object, repair the helper, and write a check independent of panel order.

### Problem 15.1.3: An amended reading

> [!abstract] Problem Statement
> Plot samples $[0,1,2,3]$ with values $[5,7,6,8]$. Replace the final value by $40$ after the initial draw. Demonstrate the effect under automatically chosen limits and under fixed limits $[0,10]$. Design a correction policy that preserves a comparison with another panel while making the amended reading discoverable.

### Problem 15.1.4: A batch renderer

> [!abstract] Problem Statement
> Create $30$ independent figures, each containing a line and a label identifying its sequence number. The rendering function must preserve any unrelated pyplot figures already registered, release all figures it creates, and remain safe when a caller deliberately raises an exception after drawing figure $17$. Demonstrate the normal and failure paths without writing files.

---

# 15.2 Coordinates and scales

A chart needs a label in the upper left and an arrow pointing to a peak. Which of those locations should move when the data range changes?

## Coordinate systems and transforms

> [!abstract] Definition: Coordinate transform
> A coordinate transform maps the numerical coordinates supplied by the author into another space, ultimately the display coordinates used by the renderer.

The pair $(0.1,0.9)$ has no visual meaning until you choose its coordinate system. The lower left of the Axes rectangle is $(0,0)$ in Axes fractions. Its upper right is $(1,1)$. The corresponding corners of the whole Figure have the same coordinates in Figure fractions. Data coordinates instead follow limits and scales. A value outside the limits may fall outside the Axes even when both numbers lie between zero and one.

| Expression | Input coordinates | Useful for |
| --- | --- | --- |
| `ax.transData` | Measured values | A highlighted observation |
| `ax.transAxes` | Axes fractions | A fixed panel label |
| `fig.transFigure` | Figure fractions | A shared figure note |
| `fig.dpi_scale_trans` | Inches from the figure origin | A fixed physical offset |

For a linear horizontal axis with limits $a,b$, the fraction occupied by $x$ is $(x-a)/(b-a)$. If the Axes begins at display position $L$ and spans $W$ pixels, its display coordinate is $L+W(x-a)/(b-a)$. This assumes a raster renderer with pixel display units. On vector backends display units may differ. An inch has $72$ typographic points. A shift of $p$ points at $d$ pixels per inch becomes $pd/72$ pixels.

After a draw, `ax.transData.transform((x, y))` returns display coordinates. Its `inverted()` transform maps a display point back into data units. Recalculate after layout changes. See the [Matplotlib transformations tutorial](https://matplotlib.org/stable/users/explain/artists/transforms_tutorial.html).

## Limits, geometry, and tick text

The data limits describe the extent of plotted values. The view limits specify what the reader actually sees. Automatic scaling usually adds margins, adjustable with `ax.margins(x=0.05)`. Setting explicit limits fixes the view in that direction. Inverting an axis reverses its visual progression. For depth measured downward, `ax.invert_yaxis()` can make increasing depth run downward without negating recorded values.

`ax.set_aspect("equal", adjustable="box")` makes a unit on each linear axis have the same physical length by adjusting the plotting rectangle. This is essential for geometric distances in common units. It differs from `set_box_aspect(1)`, which makes the plotting rectangle square regardless of the data ranges. For a logarithmic scale the transformation is applied before mapping the coordinate to a fraction of the available axis length.

A **locator** chooses tick positions and a **formatter** converts those positions into strings. A percentage formatter should know whether the data uses fractions or percentages. A date axis can use `matplotlib.dates.AutoDateLocator` with `ConciseDateFormatter` to adapt the label precision as the date span changes. Select the tick time zone explicitly if local dates matter. Attach separate locator instances to independent axes because each locator retains a reference to its Axis. See the [ticker API](https://matplotlib.org/stable/api/ticker_api.html).

Figure dimensions given in `figsize` are inches. A figure of width $8$ inches rendered at $150$ dpi has a nominal raster width of $1200$ pixels before any bounding-box crop. Fonts and marker sizes are generally specified in points, so increasing export resolution changes their pixel footprint along with the figure.

> [!example] Example: A moving point and a fixed label
> Plot an observation at $(4,0.6)$ on two linear panels. Use horizontal limits $[0,10]$ and $[2,6]$ and vertical limits $[0,1]$. Put the same label at Axes fractions $(0.05,0.93)$ in each panel. Display the vertical axis as percentages and verify each point's Axes fractions.

**Solution:** Draw the same observation in data coordinates and the caption in Axes coordinates. Compose the transformations through display space to measure the final position.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    from matplotlib.ticker import PercentFormatter, MultipleLocator

    fig, axes = plt.subplots(1, 2, figsize=(8, 3.2), layout="constrained")
    for ax, limits in zip(axes, [(0, 10), (2, 6)]):
        ax.set(xlim=limits, ylim=(0, 1), xlabel="Time (s)")
        ax.scatter([4], [0.6], s=105, color="#FACC15")
        ax.text(0.05, 0.93, "Sensor A", va="top", transform=ax.transAxes)
        ax.yaxis.set_major_locator(MultipleLocator(0.25))
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
        ax.grid()
    fig.canvas.draw()
    for ax in axes:
        display = ax.transData.transform((4, 0.6))
        print(ax.transAxes.inverted().transform(display).round(3))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: A data point and an Axes label
> ![[dmv-15-2.webp]]
> Compare the horizontal position of the point with the label in the corner. Changing the limits moves the point within the panel while the label keeps its position relative to the frame.

The point moves from horizontal fraction $0.4$ to $0.5$, while the vertical fraction stays $0.6$. Both panels retain the label at the same relative location. The formatter changes how readers see the vertical values while the stored coordinate remains $0.6$. $\blacksquare$

## 15.2 Exercises

### Problem 15.2.1: An inverse mapping

> [!abstract] Problem Statement
> An Axes spans horizontal display positions $120$ to $720$ pixels and vertical positions $80$ to $380$ pixels measured from the lower left. Linear limits are $[10,40]$ horizontally and $[50,-10]$ vertically. Determine the data position at pixel $(320,155)$ and the pixel position of data point $(25,20)$. Explain the consequences of changing only the vertical limits to $[-10,50]$.

### Problem 15.2.2: A geometric calibration

> [!abstract] Problem Statement
> Plot a circle centered at $(4,2)$ with radius $1$ and limits $[0,8]$ by $[0,4]$. Compare a square plotting box, equal data scaling, and automatic scaling in a tall figure. Quantify the displayed diameter ratio in each case from the rendered coordinate transforms.

### Problem 15.2.3: Date labels across scales

> [!abstract] Problem Statement
> Generate observations every $6$ hours from January $1$ through January $31$, $2025$ in UTC. Plot the whole month and a $36$-hour subset with the same time-series function. Choose date locators and formatters that retain sufficient calendar context. Explain how labels would change for a reader in Asia/Kolkata and identify a UTC date whose observations span two local dates or establish that none does.

### Problem 15.2.4: Physical spacing

> [!abstract] Problem Statement
> A figure is $6$ inches wide and $4$ inches high. A marker at data position $(3,7)$ needs a caption offset by $12$ points horizontally and $9$ points vertically. Compute the pixel offsets at $100$ and $300$ dpi. Implement the placement so that the physical offset persists under zooming and resizing, and describe how a fixed pixel displacement would differ.

---

# 15.3 Styling and annotation

How do you make the most important observation easy to find without burying the surrounding evidence?

## Drawing order and visual emphasis

Start by deciding which layer carries the primary evidence. A region showing a target range can sit behind a trend line, and an emphasized marker can sit above it. Within an Axes, a larger `zorder` usually puts an Artist in front. The grid draws with the Axis objects, so use `ax.set_axisbelow(True)` when it should stay behind data. The draw order of separate Axes can override the apparent priority of marks in different panels.

A line's `linewidth` and `linestyle` affect how the eye follows it. Marker shape and `markersize` help distinguish observations from the connecting stroke. Patches such as rectangles have separate face and edge colors. Reserve a heavy border for a meaningful boundary. Spines form the edges of the plotting area. Hiding the top and right spines can leave more room for marks, provided the remaining frame and ticks still communicate the scale.

A legend associates an Artist handle with text. Supply `label=...` as each series is drawn and call `ax.legend()` to gather eligible labeled handles. An explicit `ax.legend(handles=[...])` controls order and avoids repeated labels when several Artists represent one category. A legend explains the encoding. An annotation identifies a particular observation.

## Annotations and local defaults

`ax.annotate` takes a target `xy` with its own coordinate specification `xycoords`, and a text position `xytext` with `textcoords`. A label tied to a point often works well with its target in data units and the text offset in points. This keeps the arrow attached to the observation when limits change. Place longer text in a stable Axes-fraction location when data ranges vary widely.

`ax.axhline(y, xmin, xmax)` interprets the height as data and the horizontal endpoints as fractions of the Axes width. `ax.hlines(y, xmin, xmax)` takes both endpoints in data units. This distinction separates an all-panel reference from a limit applying to a particular interval. Vertical lines and spans follow analogous conventions.

Matplotlib's `rcParams` contain shared plotting defaults. A style file can express a project's conventions. Within a library function, apply styles using `plt.style.context` or `plt.rc_context` so the caller's defaults return after the block. Most defaults affect Artists as they are created. Enter the context before creating the figure and retain explicit settings for features with a specific analytical meaning. See [Matplotlib's annotation guide](https://matplotlib.org/stable/users/explain/text/annotations.html).

> [!example] Example: A target and a breach
> A service reports minute-by-minute latency $[82,86,98,127,94,89]$ ms over minutes $1$ through $6$. The target is at most $100$ ms. Mark failures, identify the peak and its excess, and leave the trace and reference distinguishable without color.

**Solution:** Use a dashed reference, a solid trace with circular markers, and a diamond for breaches. Derive the annotation from the measurements so that an updated series cannot leave a stale value in the text.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    minutes = np.arange(1, 7)
    latency = np.array([82, 86, 98, 127, 94, 89])
    limit = 100
    bad = latency > limit
    peak = int(latency.argmax())
    fig, ax = plt.subplots(figsize=(8.2, 3.7), layout="constrained")
    ax.axhspan(100, 150, facecolor="#F87171", alpha=0.09, zorder=0)
    target = ax.axhline(limit, ls="--", color="#FACC15", label="Limit")
    trace, = ax.plot(minutes, latency, "o-", lw=2, color="#38BDF8", label="Observed")
    ax.scatter(minutes[bad], latency[bad], marker="D", s=85, color="#F87171",
               edgecolors="white", zorder=4)
    ax.annotate(f"{latency[peak]} ms (+{latency[peak] - limit} ms)",
                xy=(minutes[peak], latency[peak]), xycoords="data",
                xytext=(32, 18), textcoords="offset points",
                arrowprops={"arrowstyle": "->", "color": "white", "shrinkB": 7})
    ax.set(xlabel="Minute", ylabel="Latency (ms)", xticks=minutes, ylim=(72, 150))
    ax.grid(axis="y")
    ax.legend(handles=[trace, target], loc="upper left", frameon=False)
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: A latency breach at a sampled instant
> ![[dmv-15-3.webp]]
> The diamond identifies a measured breach. The shaded region marks values above the target, so it cannot tell us how long the service exceeded the target between readings.

Minute $4$ is the only breach. Its peak of $127$ ms exceeds the target by $27$ ms. The red region marks the range of values above the target. It does not establish how long the breach lasted between discrete samples. $\blacksquare$

## 15.3 Exercises

### Problem 15.3.1: A temporary reference

> [!abstract] Problem Statement
> Measurements at minutes $0$ through $6$ are $[14,16,21,23,19,15,14]$. A limit of $20$ applies only from minute $2$ through minute $4$, inclusive. Draw the limit over precisely its valid interval, mark breaches, and demonstrate that its data endpoints remain fixed under two different horizontal limits.

### Problem 15.3.2: Legend ownership

> [!abstract] Problem Statement
> Two devices each produce three separate runs of four observations. Device $A$ has runs $[1,2,3,4],[2,3,3,5],[1,1,2,4]$ and $B$ has $[4,3,2,1],[5,4,2,1],[4,4,3,1]$. Draw all six traces with one legend entry per device. Ensure the devices remain distinguishable without color and explain how the drawing order affects intersections.

### Problem 15.3.3: Local styling

> [!abstract] Problem Statement
> Implement two plotting functions for the same values $[2,7,3,9]$. The first uses a dark background and prominent markers. The second uses the caller's defaults without changing them. Demonstrate that invocation order does not alter either intended style or the caller's defaults, including when the first function exits with an exception.

### Problem 15.3.4: A changing annotation

> [!abstract] Problem Statement
> A reporting function accepts finite nonempty arrays of nonnegative daily error counts and an integer alert boundary. Values strictly above the boundary trigger alerts. Design an automatic annotation policy and test $[0,0,0]$, $[9,1,9,2]$, and $[2,4,12]$ at boundary $5$. Address ties, absence of alerts, edge placement, clipping, and how the reader can recover the observation count.

---

# Skeleton Index

## 15.1 Figures and axes

### Figure, Axes, Axis, and Artist

- Distinguish Figure, Axes, Axis, and Artist.
- Describe how pyplot selects a target and how explicit methods change the programming model.
- Predict the structure returned by subplots for different grid shapes.

### Handles and the render cycle

- Explain what line, scatter, bar, and text methods return.
- Describe how to update a plotted object and when limits must be recalculated.
- Trace the roles of canvas, renderer, display, export, and closure.

**Example: Correct one panel without replacing it**

- Two instruments report $[2,3,4,5]$ and $[2,3,4,5]$ at successive sample numbers $1$ through $4$. After building both panels, correct the final value of the second instrument to $9$. Preserve the original trace as a reference in that panel and keep identical scales.

- Explain how to distinguish a corrected value from a change in axis limits.

### 15.1 Exercises

**Problem 15.1.1: A variable grid**

- A report accepts any positive number of panels. Each panel $i$, numbered from $1$, shows $y=ix$ for integer $x$ from $0$ to $4$. Draw reports for $1,2,$ and $5$ panels using at most two columns. Verify that every requested panel has a unique Axes, the correct line, and a title, and that unused space contains no stray ticks.

**Problem 15.1.2: Unexpected ownership**

- A helper takes an Axes argument, calls `plt.title("Baseline")`, and then invokes `ax.plot([0, 1], [2, 4])`. Construct a two-panel figure in which the title and line appear in different panels. Explain the ownership of each object, repair the helper, and write a check independent of panel order.

**Problem 15.1.3: An amended reading**

- Plot samples $[0,1,2,3]$ with values $[5,7,6,8]$. Replace the final value by $40$ after the initial draw. Demonstrate the effect under automatically chosen limits and under fixed limits $[0,10]$. Design a correction policy that preserves a comparison with another panel while making the amended reading discoverable.

**Problem 15.1.4: A batch renderer**

- Create $30$ independent figures, each containing a line and a label identifying its sequence number. The rendering function must preserve any unrelated pyplot figures already registered, release all figures it creates, and remain safe when a caller deliberately raises an exception after drawing figure $17$. Demonstrate the normal and failure paths without writing files.

## 15.2 Coordinates and scales

### Coordinate systems and transforms

- Compare data, Axes, Figure, display, and physical coordinates.
- Describe how to transform a data point to display space and invert the mapping.
- Explain the effects of resizing and changing limits on each coordinate system.

### Limits, geometry, and tick text

- Distinguish view limits, data limits, margins, and aspect ratio.
- Explain the interaction between inversion and scale transforms.
- Compare locators and formatters and describe a date-axis strategy.
- Explain how figure dimensions relate to physical display units.

**Example: A moving point and a fixed label**

- Plot an observation at $(4,0.6)$ on two linear panels. Use horizontal limits $[0,10]$ and $[2,6]$ and vertical limits $[0,1]$. Put the same label at Axes fractions $(0.05,0.93)$ in each panel. Display the vertical axis as percentages and verify each point's Axes fractions.

- Predict which marks would move if the horizontal limits changed again, and justify your prediction.

### 15.2 Exercises

**Problem 15.2.1: An inverse mapping**

- An Axes spans horizontal display positions $120$ to $720$ pixels and vertical positions $80$ to $380$ pixels measured from the lower left. Linear limits are $[10,40]$ horizontally and $[50,-10]$ vertically. Determine the data position at pixel $(320,155)$ and the pixel position of data point $(25,20)$. Explain the consequences of changing only the vertical limits to $[-10,50]$.

**Problem 15.2.2: A geometric calibration**

- Plot a circle centered at $(4,2)$ with radius $1$ and limits $[0,8]$ by $[0,4]$. Compare a square plotting box, equal data scaling, and automatic scaling in a tall figure. Quantify the displayed diameter ratio in each case from the rendered coordinate transforms.

**Problem 15.2.3: Date labels across scales**

- Generate observations every $6$ hours from January $1$ through January $31$, $2025$ in UTC. Plot the whole month and a $36$-hour subset with the same time-series function. Choose date locators and formatters that retain sufficient calendar context. Explain how labels would change for a reader in Asia/Kolkata and identify a UTC date whose observations span two local dates or establish that none does.

**Problem 15.2.4: Physical spacing**

- A figure is $6$ inches wide and $4$ inches high. A marker at data position $(3,7)$ needs a caption offset by $12$ points horizontally and $9$ points vertically. Compute the pixel offsets at $100$ and $300$ dpi. Implement the placement so that the physical offset persists under zooming and resizing, and describe how a fixed pixel displacement would differ.

## 15.3 Styling and annotation

### Drawing order and visual emphasis

- Describe how line, marker, patch, text, and spine properties affect legibility.
- Explain drawing order and the role of grid placement.
- Design a legend that identifies the relevant Artists without duplicating entries.

### Annotations and local defaults

- Explain how annotation target and text positions can use different coordinates.
- Compare reference lines and finite data segments.
- Describe how to apply shared defaults without leaking state between figures.

**Example: A target and a breach**

- A service reports minute-by-minute latency $[82,86,98,127,94,89]$ ms over minutes $1$ through $6$. The target is at most $100$ ms. Mark failures, identify the peak and its excess, and leave the trace and reference distinguishable without color.

- Determine which claims about the duration of a breach the chart supports.

### 15.3 Exercises

**Problem 15.3.1: A temporary reference**

- Measurements at minutes $0$ through $6$ are $[14,16,21,23,19,15,14]$. A limit of $20$ applies only from minute $2$ through minute $4$, inclusive. Draw the limit over precisely its valid interval, mark breaches, and demonstrate that its data endpoints remain fixed under two different horizontal limits.

**Problem 15.3.2: Legend ownership**

- Two devices each produce three separate runs of four observations. Device $A$ has runs $[1,2,3,4],[2,3,3,5],[1,1,2,4]$ and $B$ has $[4,3,2,1],[5,4,2,1],[4,4,3,1]$. Draw all six traces with one legend entry per device. Ensure the devices remain distinguishable without color and explain how the drawing order affects intersections.

**Problem 15.3.3: Local styling**

- Implement two plotting functions for the same values $[2,7,3,9]$. The first uses a dark background and prominent markers. The second uses the caller's defaults without changing them. Demonstrate that invocation order does not alter either intended style or the caller's defaults, including when the first function exits with an exception.

**Problem 15.3.4: A changing annotation**

- A reporting function accepts finite nonempty arrays of nonnegative daily error counts and an integer alert boundary. Values strictly above the boundary trigger alerts. Design an automatic annotation policy and test $[0,0,0]$, $[9,1,9,2]$, and $[2,4,12]$ at boundary $5$. Address ties, absence of alerts, edge placement, clipping, and how the reader can recover the observation count.
