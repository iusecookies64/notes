# 17.1 Figure composition

A figure contains a trend, a coverage count, and a benchmark. How can the reader tell which dates correspond across those views without repeatedly consulting separate axes?

Each example runs independently with Python $3.11.15$, Matplotlib $3.11.2$, and NumPy $2.4.6$. The code renders without opening a window. To explore interactively, insert `plt.show()` before `plt.close(fig)`.

## Layout as a comparison device

Start with a reading order. Put the primary comparison where the reader should begin, and place qualifying evidence next to the quantity it qualifies. A trend and the number of observations behind it often belong above and below one another. Shared horizontal position lets the reader check whether an unusual estimate coincides with weak coverage.

A grid from `plt.subplots` can share all horizontal scales, only those in the same column, or none using `sharex=True`, `sharex="col"`, or `sharex=False`. The vertical options work similarly. Shared axes link view limits, scale, locator, and formatter. Matplotlib normally hides redundant interior tick labels. Restore a panel's labels with `ax.tick_params(labelbottom=True)` if its position makes them useful. Replacing the common formatter to hide text on one panel may remove the labels everywhere.

Use `fig.supxlabel` and `fig.supylabel` for common quantities. A common legend is valid only when the same symbols carry the same meaning throughout. Gather representative handles and pass them once to `fig.legend` or reserve a panel for the key. Place units near each distinct variable. A shared horizontal axis does not imply a shared vertical unit.

## Unequal grids and details

For a regular stack, `height_ratios=[3, 1]` gives the main panel three times the relative height of the supporting panel before layout adjustments. Use `gs = fig.add_gridspec(2, 3)` for direct placement with slices such as `fig.add_subplot(gs[0, :])`. An Axes can span several cells. Avoid overlapping slices unless the overlap is intentional.

`plt.subplot_mosaic` gives names to panels. A repeated name spanning a rectangle creates one Axes, and a dot can reserve a blank cell. Refer to the result by purpose, such as `panels["coverage"]`, so a layout change need not alter the plotting logic. A mosaic shares the same basic grid machinery as a GridSpec.

Activate `layout="constrained"` at construction. The layout engine reserves space for decorations such as labels, titles, and colorbars when drawing. Manual position changes or a subsequent `tight_layout()` can interfere. Use the [constrained layout guide](https://matplotlib.org/stable/users/explain/axes/constrainedlayout_guide.html) for supported arrangements. Outside artists and inset content can still compete for attention.

An inset created by `ax.inset_axes([left, bottom, width, height])` uses parent Axes fractions by default. It can show a short segment at higher detail without discarding the full view. Identify the magnified range and label the new scale. A separate aligned panel is preferable if the inset would obscure important evidence or if readers need to compare many local ranges.

> [!example] Example: A trend with its evidence
> Daily defect percentages across seven days are $[4,5,4,15,5,4,5]$. The numbers inspected are $[500,400,500,20,400,500,400]$. Draw the rates against a $6\%$ benchmark and show the sample size for each day. Reconstruct the defect counts.

**Solution:** Give the trend most of the space. Align the supporting bars to the same seven positions. Keep a separate vertical scale for each quantity.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    day = np.arange(1, 8)
    rate = np.array([4, 5, 4, 15, 5, 4, 5])
    n = np.array([500, 400, 500, 20, 400, 500, 400])
    fig, panels = plt.subplot_mosaic([["trend"], ["coverage"]], sharex=True,
                                     height_ratios=[2.3, 1], figsize=(8.5, 5),
                                     layout="constrained")
    top, bottom = panels["trend"], panels["coverage"]
    top.plot(day, rate, "o-", color="#38BDF8", lw=2, label="Observed")
    top.axhline(6, color="#FACC15", ls="--", label="Benchmark")
    top.set(ylabel="Defects (%)", ylim=(0, 18))
    top.legend(loc="upper left", frameon=False)
    top.grid(axis="y")
    bottom.bar(day, n, color="#2DD4BF", width=0.62)
    bottom.set(xticks=day, xlabel="Day", ylabel="Inspected", ylim=(0, 560))
    bottom.set_yticks([0, 250, 500])
    bottom.grid(axis="y")
    print((rate * n / 100).astype(int))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Daily defect rates and inspection volume
> ![[dmv-17-1.webp]]
> Read straight down from the highest point to the matching inspection bar. A rate based on fewer inspections can move substantially when a single inspection changes outcome.

Day $4$ has the highest percentage but only $3$ defects among $20$ inspections. Every other day has $20$ defects. The lower panel provides context for the spike. A visual comparison with the benchmark alone does not quantify uncertainty or explain the change in inspection volume. $\blacksquare$

## 17.1 Exercises

### Problem 17.1.1: A shared timeline

> [!abstract] Problem Statement
> Over hours $1$ through $6$, requests number $[120,300,450,80,500,400]$, errors number $[4,6,15,8,20,12]$, and median latency is $[40,42,60,95,61,50]$ ms. Design a layout for investigating whether the highest error rate coincides with the highest latency and whether request volume offers useful context. Justify the placement, units, and sharing choices.

### Problem 17.1.2: Two layouts, one analysis

> [!abstract] Problem Statement
> Series $A=[2,4,8,4]$ and $B=[3,5,7,6]$ are observed at hours $1$ through $4$. Create a main panel spanning both columns, with two smaller panels below showing each series' successive differences. Implement the arrangement using GridSpec and then a mosaic. Verify that both versions assign each series to the intended panel and use comparable limits for differences.

### Problem 17.1.3: A narrow anomaly

> [!abstract] Problem Statement
> A signal sampled at integer times from $0$ through $100$ equals $10$ everywhere except at times $48,49,50,51,52$, when values are $[10.1,10.2,9.9,10.3,10.1]$. A separate spike of $50$ occurs at time $80$. Build a full-range view with an inset showing the smaller variations and an alternative with two aligned panels. Justify the range annotations and choice of layout.

### Problem 17.1.4: A shared legend contract

> [!abstract] Problem Statement
> Three panels cover periods $P,Q,R$. Category values are $P:\{a:2,b:4\}$, $Q:\{b:5,c:1\}$, and $R:\{a:4,c:3\}$. Construct a graphic with one entry per category in a shared legend and no fabricated observations. Demonstrate that reversing panel order preserves category semantics and that each panel can be identified without relying on color.

---

# 17.2 Comparable scales

Two heatmaps show the same bright cell. Do the two cells represent the same measurement, or just the maximum in each panel?

## What must remain invariant?

> [!abstract] Definition: Comparable encoding
> A channel supports direct cross-panel comparison when the same underlying value has the same visual meaning in each panel.

Axis sharing handles some of the work. A pair of equally sized panels with common linear vertical limits assigns equal pixel distances to equal data differences. If the panels have different heights, they may still share values and ticks, but the same vertical difference consumes different physical distances. For slope comparisons, match both axis ranges and the plotting rectangles.

Establish a master category order, then reindex each group onto it. Distinguish unreported cases from recorded zero values. A missing point may need an explicit symbol or note. A zero is a valid point on the scale. A benchmark line must also represent the same concept across panels. If each region has its own target, label the regional targets or plot deviations from them.

Reusing the same colormap does not guarantee comparable colors. A plotting function often infers its normalization limits separately for each input. Build one normalization object, pass it to all panels, and attach one labeled colorbar to the collection of Axes. Use a common policy for missing, under-range, and over-range values. The [Matplotlib colorbar placement guide](https://matplotlib.org/stable/users/explain/axes/colorbar_placement.html) shows how to allocate shared space.

> [!example] Example: Two scales of activity
> Two rooms contain counters at the same four locations. Room $A$ has top row $[1,3]$ and bottom row $[2,4]$. Room $B$ has top row $[10,30]$ and bottom row $[20,40]$. Show how independent color scales change the apparent comparison, then provide a common scale for reading absolute counts.

**Solution:** Place independently normalized panels above the shared-scale pair. Give each local scale its own key so the reader can see which number a color denotes.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    from matplotlib.colors import Normalize

    rooms = [np.array([[1, 3], [2, 4]]), np.array([[10, 30], [20, 40]])]
    fig, axes = plt.subplots(2, 2, figsize=(8, 5.6), layout="constrained")
    common = Normalize(vmin=0, vmax=40)
    for col, data in enumerate(rooms):
        title = ["Room A", "Room B"][col]
        for row in range(2):
            ax = axes[row, col]
            norm = Normalize(0, data.max()) if row == 0 else common
            im = ax.imshow(data, norm=norm, cmap="viridis", interpolation="nearest")
            ax.set(xticks=[], yticks=[], title=title + (" · local" if row == 0 else " · shared"))
            for (i, j), val in np.ndenumerate(data):
                color = "#121212" if norm(val) >= 0.65 else "white"
                ax.text(j, i, str(val), ha="center", va="center", color=color)
            if row == 0:
                fig.colorbar(im, ax=ax, ticks=[0, data.max() / 2, data.max()])
    fig.colorbar(im, ax=axes[1, :], label="Count", ticks=[0, 10, 20, 30, 40])
    print(common([4, 40]))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Room activity under local and shared color scales
> ![[dmv-17-2.webp]]
> Match a cell across rooms and check its color key. The upper panels show where each room is busiest. The lower pair lets you compare counts across rooms directly.

The upper panels have identical color patterns because every count in room $B$ is ten times its counterpart in $A$, and each maximum maps to the same end of the palette. Under the shared scale the maxima map to $0.1$ and $1$. The local view emphasizes spatial pattern. Only the shared view supports direct comparison of absolute color intensity. $\blacksquare$

## Common bins and independent detail

A pair of histograms with the same number of bins can have entirely different edges. If one spans $[0,10]$ and another $[0,100]$, a ten-bin setting gives widths of $1$ and $10$. Define one set of edges from the scientific question or a common reference population. Reuse the actual edge array and choose count, probability mass, or density deliberately.

Normalizing within each panel highlights distribution shape but removes information about relative population size. Report sample sizes. A shared denominator instead shows each subgroup's contribution to the combined population. Include the same reference lines and make any truncation apparent.

When one group varies on a much smaller scale, a shared axis can compress its variation into a thin strip. Give both a common-scale overview and a clearly labeled detail view if both questions matter. Indexing each positive series to its own starting value can make growth rates comparable, but the starting levels then need separate disclosure. A starting value of zero makes that particular indexing convention undefined.

## 17.2 Exercises

### Problem 17.2.1: Missing groups

> [!abstract] Problem Statement
> Regional rates for categories $a,b,c,d$ are $N:[0,12,\varnothing,20]$ and $S:[8,\varnothing,0,5]$ percent. A missing value means the category was never measured. Design side-by-side panels preserving category locations, distinguishing absence from zero, and displaying a common target of $10\%$. Explain how independently dropping missing entries would change the reading task.

### Problem 17.2.2: Different populations

> [!abstract] Problem Statement
> Cohort $A$ has values $[0,1,1,2,4,5]$ and cohort $B$ has $[0,0,0,1,1,1,2,2,2,3,5,5]$. Use edges $[0,1,3,6]$. Produce one pair of histograms comparing raw counts and another comparing density. Verify normalizations and explain which differences reflect bin width, population size, or distribution shape.

### Problem 17.2.3: A suppressed variation

> [!abstract] Problem Statement
> Two sensors record $[100,102,101,103]$ and $[1.00,1.08,1.04,1.12]$ in the same units. Compare common-scale levels, local-scale views, and percentage changes from the first value. Identify which sensor changes most by each meaningful criterion. Explain how you would redesign the comparison if the second series began at zero.

### Problem 17.2.4: A common color key

> [!abstract] Problem Statement
> Three matrices have rows $A:[[0,3],[6,9]]$, $B:[[0,9],[18,27]]$, and $C:[[0,3],[6,1000]]$. Build a common-scale view preserving absolute values and a second view that makes small values easier to compare. Quantify the color coordinates assigned to $0,3,9$ under both rules. Disclose any nonlinear transformation or saturation and keep the exceptional cell identifiable.

---

# 17.3 Uncertainty graphics

A dot and a vertical line are shown for every group. Is the line describing individual observations, uncertainty in the mean, or something else?

## What does the interval describe?

A minimum-to-maximum interval describes observed extremes. A central percentile interval describes a chosen fraction of a distribution. A mean with one sample standard deviation on either side describes spread relative to the mean. None of these specifies how precisely a population mean was estimated.

> [!abstract] Definition: Standard error
> The standard error of an estimator is its standard deviation across repeated samples obtained under the sampling design.

If $X_1,\ldots,X_n$ are independent measurements with common finite variance $\sigma^2$, the sample mean satisfies
$$
\begin{aligned}
\operatorname{Var}(\bar X)
&=\operatorname{Var}\left(\frac{1}{n}\sum_{i=1}^n X_i\right)\\
&=\frac{1}{n^2}\sum_{i=1}^n\operatorname{Var}(X_i)\\
&=\frac{\sigma^2}{n}.
\end{aligned}
$$
Independence removes the covariance terms. Taking the square root and estimating $\sigma$ by the sample standard deviation $s$ gives the estimated standard error $s/\sqrt{n}$. With a single measurement, the usual sample standard deviation is undefined. Repeated readings from one device may be correlated. Counting them as independent devices can make the estimated error implausibly small.

A confidence interval also needs a construction, assumptions, and a coverage level. Its coverage refers to how frequently the procedure captures the population parameter under repeated sampling. A bar of one standard error is not automatically a $95\%$ confidence interval. The overlap of two displayed intervals alone cannot generally determine the uncertainty in their difference. Paired observations, for instance, require information about how the two estimates vary together.

## Error bars, bands, and observations

The [errorbar API](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.errorbar.html) interprets `yerr` as nonnegative distances from a central value. For symmetric intervals use a scalar or a vector of lengths. For asymmetric bounds $L_i\le m_i\le U_i$, supply an array of shape $(2,n)$ whose first row is $m_i-L_i$ and second row is $U_i-m_i$. Use `xerr` for horizontal intervals. If the central statistic lies outside the interval, draw endpoints independently with `vlines` and mark the statistic separately.

For ordered values, `ax.fill_between(t, lower, upper)` shades the region between two curves. Sort the arrays together. A continuous band visually interpolates boundaries between observations. If coverage is missing, keep a gap in the coordinate sequence with missing limits or draw separate contiguous sections. With a Boolean `where` mask, a segment is filled only when both endpoints qualify. See the [fill_between reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.fill_between.html).

A pointwise interval procedure targets coverage at each location individually. A simultaneous band targets coverage of an entire curve over the stated domain. Connecting pointwise intervals does not establish simultaneous coverage. State the construction, sample sizes, and which units were sampled. For small groups, show actual observations alongside the summary so readers can assess skew, repeated values, and unusual cases.

> [!example] Example: Same spread, different precision
> Independent observations in seconds are $A=[8,10,12,14]$ and $B=[8,10,12,14,8,10,12,14,8,10,12,14]$. Treat the listed repeats as distinct independently sampled observations. Show the raw data with observed ranges, and compare the means with one estimated standard error on either side.

**Solution:** Use a common vertical scale. Compute both kinds of interval from the same observations and label each panel by its construction. Place one dot per observation to the left of its range marker. For ties, lay out a short horizontal row so every dot remains visible at its measured height.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    groups = [np.array([8, 10, 12, 14]), np.tile([8, 10, 12, 14], 3)]
    x = np.arange(len(groups))
    n = np.array([len(g) for g in groups])
    means = np.array([g.mean() for g in groups])
    lo = np.array([g.min() for g in groups])
    hi = np.array([g.max() for g in groups])
    se = np.array([g.std(ddof=1) for g in groups]) / np.sqrt(n)

    fig, (a, b) = plt.subplots(1, 2, figsize=(8.5, 3.9), sharey=True,
                               layout="constrained")
    for i, g in enumerate(groups):
        levels, counts = np.unique(g, return_counts=True)
        for value, count in zip(levels, counts):
            offsets = 0.12 + 0.09 * np.arange(count)
            a.scatter(i - offsets, np.full(count, value), color="#38BDF8", s=34)
    a.errorbar(x, means, yerr=np.vstack([means - lo, hi - means]), fmt="D",
               color="#FACC15", capsize=6, lw=2)
    b.errorbar(x, means, yerr=se, fmt="D", color="#FACC15", capsize=6, lw=2)
    for ax in (a, b):
        ax.set_xticks(x, [f"A (n={n[0]})", f"B (n={n[1]})"])
        ax.set(xlim=(-0.5, 1.5), ylim=(7, 15))
        ax.grid(axis="y")
    a.set(title="Observations, mean and range", ylabel="Time (s)")
    b.set_title("Mean ± one estimated SE")
    print(means, se.round(3))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Observed ranges and uncertainty in the mean
> ![[dmv-17-3.webp]]
> Each dot represents an observation, including repeated values. Compare the span of the dots with the interval around each mean to distinguish variation in readings from uncertainty in the estimate.

Both means are $11$ seconds and both ranges are $[8,14]$. The estimated standard errors are approximately $1.291$ and $0.674$ seconds. The empirical distributions give equal mass to the same four values, while the sample variance correction depends on sample size. If the larger sample were created by copying the first four records, the claimed additional independent evidence would disappear. $\blacksquare$

## 17.3 Exercises

### Problem 17.3.1: What does a whisker mean?

> [!abstract] Problem Statement
> Measured times in minutes are $[2,3,3,4,5,7,18]$. Draw four comparisons centered at the mean using minimum and maximum, one sample standard deviation, one estimated standard error under independence, and the central $80\%$ empirical interval with linear quantile interpolation. Report exact endpoints or their numerical approximations and write a caption specifying what each display describes.

### Problem 17.3.2: Asymmetric endpoints

> [!abstract] Problem Statement
> Three estimates are $[0.12,0.50,0.93]$ with lower endpoints $[0.02,0.39,0.71]$ and upper endpoints $[0.30,0.67,0.99]$. Draw the intervals without changing their endpoints and verify them from the plotting inputs. Design a validation policy for a new estimate $0.8$ paired with interval $[0.2,0.7]$. Explain what statistical statements remain impossible without metadata.

### Problem 17.3.3: A broken band

> [!abstract] Problem Statement
> At times $0$ through $6$, means are $[2,3,4,\varnothing,8,7,6]$, lower bounds are $[1,2,2,\varnothing,6,6,4]$, upper bounds are $[3,4,6,\varnothing,10,9,8]$, and sample sizes are $[20,20,8,0,4,9,15]$. The intervals are pointwise $90\%$ confidence intervals. Draw a time-series band and a supporting coverage panel, preserving the unobserved period. State exactly what coverage claim the combined picture supports.

### Problem 17.3.4: The experimental unit

> [!abstract] Problem Statement
> Four independent devices each report three correlated readings. Device rows are $[9,10,11]$, $[19,20,21]$, $[14,15,16]$, and $[24,25,26]$. Compare the estimated standard error from treating every reading as independent with that obtained for the mean of device averages. Draw both calculations and the raw grouped evidence. State the assumptions under which each would be defensible and explain what changes when devices contribute unequal numbers of readings.

---

# Skeleton Index

## 17.1 Figure composition

### Layout as a comparison device

- Choose the order and relative sizes of panels from an analytical question.
- Explain how shared axes affect limits, tick labels, and interpretation.
- Specify when shared labels and a shared legend are appropriate.

### Unequal grids and details

- Compare subplots, GridSpec, and subplot_mosaic for irregular layouts.
- Describe how constrained layout interacts with annotations, legends, and colorbars.
- Specify when an inset is useful and how to establish its connection to the primary view.

**Example: A trend with its evidence**

- Daily defect percentages across seven days are $[4,5,4,15,5,4,5]$. The numbers inspected are $[500,400,500,20,400,500,400]$. Draw the rates against a $6\%$ benchmark and show the sample size for each day. Reconstruct the defect counts.

- Determine how sensitive each daily rate is to a single reclassified inspection.

### 17.1 Exercises

**Problem 17.1.1: A shared timeline**

- Over hours $1$ through $6$, requests number $[120,300,450,80,500,400]$, errors number $[4,6,15,8,20,12]$, and median latency is $[40,42,60,95,61,50]$ ms. Design a layout for investigating whether the highest error rate coincides with the highest latency and whether request volume offers useful context. Justify the placement, units, and sharing choices.

**Problem 17.1.2: Two layouts, one analysis**

- Series $A=[2,4,8,4]$ and $B=[3,5,7,6]$ are observed at hours $1$ through $4$. Create a main panel spanning both columns, with two smaller panels below showing each series' successive differences. Implement the arrangement using GridSpec and then a mosaic. Verify that both versions assign each series to the intended panel and use comparable limits for differences.

**Problem 17.1.3: A narrow anomaly**

- A signal sampled at integer times from $0$ through $100$ equals $10$ everywhere except at times $48,49,50,51,52$, when values are $[10.1,10.2,9.9,10.3,10.1]$. A separate spike of $50$ occurs at time $80$. Build a full-range view with an inset showing the smaller variations and an alternative with two aligned panels. Justify the range annotations and choice of layout.

**Problem 17.1.4: A shared legend contract**

- Three panels cover periods $P,Q,R$. Category values are $P:\{a:2,b:4\}$, $Q:\{b:5,c:1\}$, and $R:\{a:4,c:3\}$. Construct a graphic with one entry per category in a shared legend and no fabricated observations. Demonstrate that reversing panel order preserves category semantics and that each panel can be identified without relying on color.

## 17.2 Comparable scales

### What must remain invariant?

- Specify the invariants required for visual comparisons across panels.
- Explain how to preserve the distinction between an absent group and a known zero.
- Compare the requirements for sharing positional and color encodings.

**Example: Two scales of activity**

- Two rooms contain counters at the same four locations. Room $A$ has top row $[1,3]$ and bottom row $[2,4]$. Room $B$ has top row $[10,30]$ and bottom row $[20,40]$. Show how independent color scales change the apparent comparison, then provide a common scale for reading absolute counts.

- Specify which comparisons are justified by each pair of color keys.

### Common bins and independent detail

- Explain how to coordinate histogram bins, denominators, and limits.
- Describe the trade-off between shared magnitude scales and local detail.
- Specify when a relative transformation is appropriate and how it should be labeled.

### 17.2 Exercises

**Problem 17.2.1: Missing groups**

- Regional rates for categories $a,b,c,d$ are $N:[0,12,\varnothing,20]$ and $S:[8,\varnothing,0,5]$ percent. A missing value means the category was never measured. Design side-by-side panels preserving category locations, distinguishing absence from zero, and displaying a common target of $10\%$. Explain how independently dropping missing entries would change the reading task.

**Problem 17.2.2: Different populations**

- Cohort $A$ has values $[0,1,1,2,4,5]$ and cohort $B$ has $[0,0,0,1,1,1,2,2,2,3,5,5]$. Use edges $[0,1,3,6]$. Produce one pair of histograms comparing raw counts and another comparing density. Verify normalizations and explain which differences reflect bin width, population size, or distribution shape.

**Problem 17.2.3: A suppressed variation**

- Two sensors record $[100,102,101,103]$ and $[1.00,1.08,1.04,1.12]$ in the same units. Compare common-scale levels, local-scale views, and percentage changes from the first value. Identify which sensor changes most by each meaningful criterion. Explain how you would redesign the comparison if the second series began at zero.

**Problem 17.2.4: A common color key**

- Three matrices have rows $A:[[0,3],[6,9]]$, $B:[[0,9],[18,27]]$, and $C:[[0,3],[6,1000]]$. Build a common-scale view preserving absolute values and a second view that makes small values easier to compare. Quantify the color coordinates assigned to $0,3,9$ under both rules. Disclose any nonlinear transformation or saturation and keep the exceptional cell identifiable.

## 17.3 Uncertainty graphics

### What does the interval describe?

- Distinguish a sample range, a standard deviation, a standard error, and a confidence interval.
- Derive the standard error of a sample mean under the stated assumptions.
- Explain how repeated observations and dependence affect the relevant sample size.
- State what a reader needs to interpret interval overlap.

### Error bars, bands, and observations

- Convert lower and upper endpoints into the error magnitudes expected by Matplotlib.
- Explain how to draw symmetric and asymmetric intervals and preserve sample evidence.
- Describe how to keep repeated observations legible alongside a range marker.
- Distinguish pointwise and simultaneous bands.
- Specify a policy for missing coverage and interpolation between interval estimates.

**Example: Same spread, different precision**

- Independent observations in seconds are $A=[8,10,12,14]$ and $B=[8,10,12,14,8,10,12,14,8,10,12,14]$. Treat the listed repeats as distinct independently sampled observations. Show the raw data with observed ranges, and compare the means with one estimated standard error on either side.

- Assess how the interpretation of each interval depends on the independence of the observations.

### 17.3 Exercises

**Problem 17.3.1: What does a whisker mean?**

- Measured times in minutes are $[2,3,3,4,5,7,18]$. Draw four comparisons centered at the mean using minimum and maximum, one sample standard deviation, one estimated standard error under independence, and the central $80\%$ empirical interval with linear quantile interpolation. Report exact endpoints or their numerical approximations and write a caption specifying what each display describes.

**Problem 17.3.2: Asymmetric endpoints**

- Three estimates are $[0.12,0.50,0.93]$ with lower endpoints $[0.02,0.39,0.71]$ and upper endpoints $[0.30,0.67,0.99]$. Draw the intervals without changing their endpoints and verify them from the plotting inputs. Design a validation policy for a new estimate $0.8$ paired with interval $[0.2,0.7]$. Explain what statistical statements remain impossible without metadata.

**Problem 17.3.3: A broken band**

- At times $0$ through $6$, means are $[2,3,4,\varnothing,8,7,6]$, lower bounds are $[1,2,2,\varnothing,6,6,4]$, upper bounds are $[3,4,6,\varnothing,10,9,8]$, and sample sizes are $[20,20,8,0,4,9,15]$. The intervals are pointwise $90\%$ confidence intervals. Draw a time-series band and a supporting coverage panel, preserving the unobserved period. State exactly what coverage claim the combined picture supports.

**Problem 17.3.4: The experimental unit**

- Four independent devices each report three correlated readings. Device rows are $[9,10,11]$, $[19,20,21]$, $[14,15,16]$, and $[24,25,26]$. Compare the estimated standard error from treating every reading as independent with that obtained for the mean of device averages. Draw both calculations and the raw grouped evidence. State the assumptions under which each would be defensible and explain what changes when devices contribute unequal numbers of readings.
