# 16.1 Comparisons and change

A meter reports values at irregular times. What should the graph say about the interval between two consecutive reports?

Each example runs independently with Python $3.11.15$, Matplotlib $3.11.2$, and NumPy $2.4.6$. The code renders without opening a window. To explore interactively, insert `plt.show()` before `plt.close(fig)`.

## Continuous, persistent, and missing values

`ax.plot(t, y)` joins observations in the order supplied. Sort by the actual time variable first and decide how to treat duplicate timestamps. If samples occur at minutes $[0,1,10]$, plotting against $[0,1,2]$ compresses the last gap by a factor of nine relative to the first. A straight segment also visually suggests a gradual transition even when you measured only its ends.

A device state often persists until the next update. In `ax.step(t, y, where="post")`, value $y_i$ holds over $[t_i,t_{i+1})$. With `"pre"`, the value at the right endpoint describes the preceding interval. With `"mid"`, the transition lies halfway between adjacent sample times. For known interval boundaries and one value per interval, `ax.stairs(values, edges)` expresses the relationship directly.

A long reporting gap is a data-quality question. If the device could have changed state while offline, a step across that gap asserts unsupported persistence. Break the path with a missing value or draw each covered interval separately. Shade or label outages when their absence matters.

An area plot fills the distance to a baseline using `fill_between`. If the vertical variable is a rate per hour and the horizontal coordinate is hours, accumulated quantity has units of rate times time. Under post-step persistence, the total over covered intervals is
$$
Q=\sum_i y_i(t_{i+1}-t_i).
$$
For linearly varying rates, use each interval's endpoint average instead. If the heights are already interval totals, the shaded area multiplies those totals by duration again.

> [!example] Example: A metered transfer
> A device transmits at $2,5,1$ MB/s on intervals $[0,2),[2,3),[3,7)$ seconds. Compare the persistent-rate trace with a line through the same update points including a terminal point $(7,1)$. Compute the volume implied by each interpretation.

**Solution:** The measured rates describe intervals. Use explicit edges so that the final duration is represented, then integrate the alternative interpolation separately. Leave a little space beyond the first and last ticks so both endpoint markers are fully visible. The integration still uses the recorded edges.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    edges = np.array([0, 2, 3, 7])
    rates = np.array([2, 5, 1])
    knots = np.r_[rates, rates[-1]]

    fig, ax = plt.subplots(figsize=(8.4, 3.5), layout="constrained")
    ax.stairs(rates, edges, baseline=0, fill=True, alpha=0.22, color="#38BDF8")
    ax.stairs(rates, edges, baseline=None, lw=2.5, color="#38BDF8",
              label="Held until update")
    ax.plot(edges, knots, "o--", color="#FACC15", label="Linear interpolation")
    ax.set(xlabel="Elapsed time (s)", ylabel="Rate (MB/s)", xticks=edges,
           xlim=(-0.12, 7.12), ylim=(0, 6))
    ax.legend(loc="upper right", frameon=False)
    ax.grid(axis="y")
    print(rates @ np.diff(edges), np.trapezoid(knots, edges))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Transfer volume between rate updates
> ![[dmv-16-1.webp]]
> Trace the two paths between consecutive updates. The area under each path gives the volume implied by its assumption about the rate between samples.

The step trace implies $2(2)+5(1)+1(4)=13$ MB. Linear interpolation gives $7+3+4=14$ MB. Agreement at the recorded updates does not determine the total transferred between them. $\blacksquare$

## Category levels and composition

A simple bar takes its magnitude from a baseline. Use `ax.bar` or `barh` for counts and other quantities naturally anchored at zero. A dot uses position alone. `ax.scatter(values, category_positions)` is particularly readable for small differences over a narrow range or for many long labels. Repeated text labels can map to the same categorical position. Aggregate deliberate repeats first, or supply distinct numeric coordinates and set tick labels explicitly.

For $m$ groups within each category, choose a total occupied width $w<1$ on a grid spaced one unit apart. Each bar has width $h=w/m$. Center group $j$ at $x+(j-(m-1)/2)h$, for $j$ starting at zero. The offsets sum to zero, so the tick at $x$ labels the entire cluster. Use a consistent group ordering and leave a visible space between clusters.

For a nonnegative stack, draw component $j$ with `bottom` equal to the sum of earlier components. The top edge gives the total. Interior components lack a common baseline. Divide each component by the category total for a proportional stack only when the components form an exhaustive, exclusive partition. A zero total produces undefined composition. Distinguish an unobserved category from a known zero before filling the table. For evolving composition, `stackplot` connects component boundaries across an ordered axis, with the same interpolation assumptions as other filled curves.

## 16.1 Exercises

### Problem 16.1.1: An offline sensor

> [!abstract] Problem Statement
> A tank sensor reports levels $[7,8,6,3,5]$ at hours $[0,1,2,9,10]$. The sensor was offline strictly between hours $2$ and $9$. Construct a graphic that distinguishes observed changes from missing coverage. Contrast it with a line on equally spaced positions and identify every implied rate of change that lacks support.

### Problem 16.1.2: Grouped and stacked

> [!abstract] Problem Statement
> In regions $A,B,C$, counts of successful, failed, and cancelled jobs are respectively $(80,15,5),(16,3,1),(12,8,0)$. Produce grouped, absolute stacked, and proportional stacked bars. Verify the totals displayed by each design. Determine which graphic best supports comparison of failures in absolute terms and which supports comparison of composition.

### Problem 16.1.3: An empty denominator

> [!abstract] Problem Statement
> In weeks $1$ through $5$, completed task counts are $[5,0,8,0,2]$ and all assigned task counts are $[10,0,8,4,5]$. A sixth week is unreported. Design a graphic preserving all six week positions and distinguishing missing coverage, no opportunities, and zero completion. Compare weekly percentages with the proportion pooled across observed assignments.

### Problem 16.1.4: Bounds between observations

> [!abstract] Problem Statement
> A pump reports rates of $3,9,6$ litres per minute at minutes $0,3,8$. Compare accumulated volume under left-endpoint persistence, right-endpoint persistence, and linear interpolation. Now assume only that the rate stays between its two endpoint values on each interval. Derive sharp volume bounds and design a plot that communicates what is known without asserting a specific interpolation.

---

# 16.2 Distributions

Two histogram bars have the same height. Does that mean the same number of observations fell into each interval?

## Counts, probability mass, and density

A histogram replaces individual values by membership in intervals. Supply explicit edges $b_0<b_1<\cdots<b_m$ when comparing groups or working with meaningful thresholds. Matplotlib follows NumPy's convention of left-closed, right-open bins, except that the last bin includes its upper edge. Record how many observations lie outside the displayed range.

Let $w_i$ be a nonnegative observation weight, $I_j$ a bin, and $W>0$ the total included weight. Then
$$
\begin{aligned}
c_j &= \sum_{i:x_i\in I_j}w_i,\\
p_j &= c_j/W,\\
h_j &= p_j/(b_{j+1}-b_j).
\end{aligned}
$$
Unit weights give ordinary counts. Mass $p_j$ is the fraction of total weight in the bin. Density $h_j$ is that fraction per unit of the measured variable. If the measurement is in seconds, density has units of inverse seconds. A density may exceed one. Its **area** determines the mass.

> [!note] Equal-width bins hide a distinction
> Mass heights sum to one. Density heights multiplied by the corresponding bin widths sum to one. Equal widths make the two shapes proportional. With unequal widths, even the ordering of heights can change.

`ax.hist(values, bins=edges, weights=w, density=True)` computes density on the included range. For probability masses, divide the weighted bin counts by the included total, then plot with a clear label. If you exclude a long tail and let the function renormalize, the figure describes a conditional distribution. Document that restriction. See the [histogram reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.hist.html).

> [!example] Example: Unequal wait intervals
> Observed waits of $0.5,1,2,3,5$ minutes have respective frequencies $[2,1,3,2,2]$. Use edges $[0,1,3,6]$. Compare bin probability mass and density and verify normalization.

**Solution:** Compute counts with weights to avoid expanding repeated records. Give each discrete mass equal visual width while preserving actual interval widths in the density plot.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    wait = np.array([0.5, 1, 2, 3, 5])
    freq = np.array([2, 1, 3, 2, 2])
    edges = np.array([0, 1, 3, 6])
    counts, _ = np.histogram(wait, bins=edges, weights=freq)
    mass = counts / counts.sum()

    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.5), layout="constrained")
    a.bar(["[0,1)", "[1,3)", "[3,6]"], mass, color="#38BDF8", width=0.65)
    a.set(xlabel="Wait interval (min)", ylabel="Probability mass", ylim=(0, 0.5))
    h, _, _ = b.hist(wait, bins=edges, weights=freq, density=True,
                     color="#2DD4BF", edgecolor="#121212", linewidth=2)
    b.set(xlabel="Wait (min)", ylabel="Density (per min)", xticks=edges,
          xlim=(0, 6), ylim=(0, 0.25))
    assert np.isclose(mass.sum(), 1)
    assert np.isclose(h @ np.diff(edges), 1)
    print(counts, mass, h.round(3))
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Probability mass and density for unequal bins
> ![[dmv-16-2.webp]]
> Read probability from bar height in the mass panel and from bar area in the density panel. Compare the two widest intervals to see why their heights alone can mislead.

Counts are $[2,4,4]$ and masses $[0.2,0.4,0.4]$. Density heights are approximately $[0.2,0.2,0.133]$ per minute. The first two densities are equal despite different counts. The final two masses are equal despite different heights in the density plot. $\blacksquare$

## Cumulative and compact representations

> [!abstract] Definition: Empirical cumulative distribution
> For observed values $x_i$ with nonnegative weights and positive total weight, the weighted fraction at or below $t$ is
> $$
> F(t)=\frac{\sum_i w_i\mathbf{1}\{x_i\le t\}}{\sum_i w_i}.
> $$

Sort the distinct values, accumulate their weights, divide by the total, and draw a right-continuous step. Ties create one combined jump. The [ECDF method](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.ecdf.html) supports `ax.ecdf(x, weights=w, compress=True)`. Clean missing values and their matching weights together. For a threshold question, the ordinate at $t$ reads off the fraction satisfying the bound without the binning decisions of a histogram.

A [box plot](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.boxplot.html) condenses the sample into a median and a box from the first to third quartile. Write $\mathrm{IQR}=Q_3-Q_1$. With the usual `whis=1.5`, whiskers reach the most extreme observations within $Q_1-1.5\,\mathrm{IQR}$ and $Q_3+1.5\,\mathrm{IQR}$. Their endpoints need not equal those fences. Points beyond the whiskers are fliers under this convention. They may be genuine observations.

A [violin plot](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.violinplot.html) mirrors a smoothed density around a centerline. In `ax.violinplot(groups, showmedians=True, bw_method=...)`, the bandwidth controls smoothing. A narrow bandwidth can create many small peaks, while a broad one can hide distinct clusters. The width need not encode sample size. With small groups, overlay individual values and report counts. Compare multiple displays before explaining an apparent mode or tail.

## 16.2 Exercises

### Problem 16.2.1: A boundary audit

> [!abstract] Problem Statement
> Measurements $[-1,0,1,1,2,3,4,5,6]$ have unit weights. For edges $[0,1,2,5]$, derive counts, mass relative to all observations, mass relative to included observations, and density relative to included observations. Implement both denominators and explain the treatment of every observation on an edge.

### Problem 16.2.2: Exposure weights

> [!abstract] Problem Statement
> Temperatures $[15,20,25,30]$ degrees Celsius persist for $[1,6,2,1]$ hours. Build weighted and unweighted empirical cumulative distributions. Evaluate both at $20$ and $24$ degrees and determine the smallest threshold covering at least $80\%$ under each rule. Explain which population each display describes.

### Problem 16.2.3: Fliers and smoothing

> [!abstract] Problem Statement
> Groups $A=[1,2,2,3,3,4,16]$ and $B=[1,1,1,8,8,8,9]$ use the same units. Draw raw points, box plots, and violins at two bandwidths. Compute quartiles with linear interpolation and predict whiskers and fliers under the standard rule. Identify claims about modality or anomalous records that these data alone cannot support.

### Problem 16.2.4: Indistinguishable summaries

> [!abstract] Problem Statement
> Construct two different samples of $12$ nonnegative integers with identical histogram counts under edges $[0,5,10,15]$ and equal means, yet different proportions at or below $7$. Prove your construction meets every requirement. Find the largest possible difference in these proportions under the stated conditions and justify the bound.

---

# 16.3 Relationships and matrices

A cloud of points has become an opaque rectangle. How can you retain evidence about concentration without losing the meaning of either axis?

## From points to two-dimensional counts

A scatter point is a pair of measurements from one observation. If the two arrays were filtered or sorted independently, the resulting pattern may be entirely artificial. Pair by record identity and remove missing coordinates jointly. Decide whether repeated pairs represent repeated evidence or duplicated records.

Use `ax.scatter(x, y, s=area, alpha=0.4, linewidths=0)` for small marks without a visually dominant outline. Marker size is in squared points. Opacity exposes some overlap, but cannot reliably distinguish many observations at one exact location. Jitter can separate discrete ties visually. Keep displacements small relative to category spacing, use a fixed random seed, and disclose that displayed positions have been perturbed.

A two-dimensional histogram counts rows jointly satisfying horizontal and vertical bin rules. The [hexbin method](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.hexbin.html) uses hexagonal cells instead. `ax.hexbin(x, y, gridsize=30, mincnt=1)` displays occupied cells. Passing a third variable as `C` changes what color can represent. For instance, `reduce_C_function=np.mean` summarizes that variable inside each cell. A mean underpinned by one observation may look just as prominent as a mean based on thousands. Supply counts or exclude and mark cells with insufficient support.

## Matrix orientation and color

In a matrix $M_{ij}$, the first index is the row and the second is the column. `imshow(M, origin="upper")` places the first row at the top, a useful convention for a table. `origin="lower"` places it at the bottom for increasing vertical coordinates. Set `extent` to describe the outer boundaries for regularly spaced cells, and use `interpolation="nearest"` when each cell should retain its exact displayed value.

For irregular cells, [pcolormesh](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.pcolormesh.html) accepts explicit edges. With flat shading and a matrix of shape $(m,n)$, supply $n+1$ horizontal and $m+1$ vertical edges. A frequent source of transposed plots is `np.histogram2d(x, y)`, whose first index denotes the horizontal bin. Transpose its count matrix for the usual horizontal $x$ display.

If cell $(i,j)$ holds $c_{ij}$ observations out of $N$ included observations, its density per unit area is $c_{ij}/(N\Delta x_i\Delta y_j)$. Use counts for total traffic inside each region and density for concentration per unit area. Explicitly label the choice.

A normalization maps a numeric value into a color coordinate. A colormap maps that coordinate to the displayed color. Use shared `Normalize` limits for equal numeric meaning, `LogNorm` only on positive quantities, or `TwoSlopeNorm` for an explicit midpoint. Mask absent observations separately from observed zeros. Mark values outside fixed limits when saturation would conceal their magnitude. Pass the returned image or mesh to `fig.colorbar(mesh, ax=ax)` so the key follows the same mapping. See [colormap normalization](https://matplotlib.org/stable/users/explain/colors/colormapnorms.html).

> [!example] Example: Reconstructing cell counts
> Six locations in kilometres are $(0.2,0.5),(0.3,0.4),(0.9,1.5),(1.5,0.5),(3,2),(3.5,2.5)$. Use horizontal edges $[0,1,2,4]$ and vertical edges $[0,1,3]$. Show the observations beside a count heatmap and verify the displayed orientation.

**Solution:** Use shared physical coordinates so a location in the point panel can be checked against the corresponding cell in the mesh.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    x = np.array([0.2, 0.3, 0.9, 1.5, 3, 3.5])
    y = np.array([0.5, 0.4, 1.5, 0.5, 2, 2.5])
    H, xe, ye = np.histogram2d(x, y, bins=([0, 1, 2, 4], [0, 1, 3]))
    assert H.sum() == len(x)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7), sharex=True, sharey=True,
                               layout="constrained")
    a.scatter(x, y, s=50, color="#FACC15")
    a.set(title="Observed locations", ylabel="North (km)")
    a.grid()
    mesh = b.pcolormesh(xe, ye, H.T, shading="flat", cmap="viridis",
                        vmin=0, vmax=2, edgecolors="white", linewidth=0.7)
    b.set_title("Observations per cell")
    for ax in (a, b):
        ax.set(xlim=(0, 4), ylim=(0, 3), xticks=xe, yticks=ye, xlabel="East (km)")
        ax.set_aspect("equal", adjustable="box")
    fig.colorbar(mesh, ax=b, ticks=[0, 1, 2], label="Count")
    print(H.T)
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Locations and cell counts
> ![[dmv-16-3.webp]]
> Locate the same points in both panels. The two corner cells with matching counts occupy different areas, so matching colors need not indicate equal spatial densities.

The bottom row is $[2,1,0]$ and the top row is $[1,0,2]$. The upper-right and lower-left cells have the same count but areas of $4$ and $1$ square kilometres respectively. Their colors agree because the chosen comparison is count. $\blacksquare$

## 16.3 Exercises

### Problem 16.3.1: Collapsed points

> [!abstract] Problem Statement
> Coordinates $(0,0),(0,1),(1,0),(1,1)$ occur $1,10,100,1000$ times respectively. Compare an ordinary scatter, a transparent scatter, and a frequency-encoded plot. Explain which multiplicities can be recovered from each view and design an exact reading aid.

### Problem 16.3.2: A conditional statistic

> [!abstract] Problem Statement
> Locations $(0,0),(0,0),(0,0),(1,1),(2,2),(2,2)$ have delays $[1,4,10,5,20,30]$ seconds respectively. Choose cells separating distinct locations. Build count and average-delay maps, state the number supporting each average, and redesign the result under a minimum of two observations per displayed mean.

### Problem 16.3.3: Unequal areas

> [!abstract] Problem Statement
> A rectangular partition has horizontal edges $[0,2,5]$ metres and vertical edges $[0,1,4,8]$ metres. Counts from bottom to top are $[4,6],[12,9],[16,12]$. Derive and plot joint probability density and raw counts. Verify normalization, compare the locations of the maxima, and explain how a uniform-cell image could misrepresent the geometry.

### Problem 16.3.4: Missing versus zero

> [!abstract] Problem Statement
> A matrix indexed by actual class in rows and predicted class in columns has rows $[40,0,5]$, $[3,12,0]$, and $[0,0,0]$ for classes $a,b,c$. Construct count and row-normalized heatmaps in the stated order. Explain all zero and undefined entries. Ensure that an unobserved actual class cannot be mistaken for evidence of perfect or uniformly poor classification.

---

# Skeleton Index

## 16.1 Comparisons and change

### Continuous, persistent, and missing values

- Explain what a line segment implies about unmeasured values.
- Compare step conventions and how they affect duration calculations.
- Explain how sampling gaps and irregular times should enter a time plot.
- Explain how to preserve the visibility of observations at a plot boundary.
- State when the area under a curve has a physical interpretation.

**Example: A metered transfer**

- A device transmits at $2,5,1$ MB/s on intervals $[0,2),[2,3),[3,7)$ seconds. Compare the persistent-rate trace with a line through the same update points including a terminal point $(7,1)$. Compute the volume implied by each interpretation.

- Explain what additional information would justify choosing one path over the other.

### Category levels and composition

- Compare bars, dots, grouped bars, stacked bars, and stacked areas by comparison task.
- Derive positions for grouped bars and baselines for stacked bars.
- Specify how to prepare proportions and handle a missing category or empty total.

### 16.1 Exercises

**Problem 16.1.1: An offline sensor**

- A tank sensor reports levels $[7,8,6,3,5]$ at hours $[0,1,2,9,10]$. The sensor was offline strictly between hours $2$ and $9$. Construct a graphic that distinguishes observed changes from missing coverage. Contrast it with a line on equally spaced positions and identify every implied rate of change that lacks support.

**Problem 16.1.2: Grouped and stacked**

- In regions $A,B,C$, counts of successful, failed, and cancelled jobs are respectively $(80,15,5),(16,3,1),(12,8,0)$. Produce grouped, absolute stacked, and proportional stacked bars. Verify the totals displayed by each design. Determine which graphic best supports comparison of failures in absolute terms and which supports comparison of composition.

**Problem 16.1.3: An empty denominator**

- In weeks $1$ through $5$, completed task counts are $[5,0,8,0,2]$ and all assigned task counts are $[10,0,8,4,5]$. A sixth week is unreported. Design a graphic preserving all six week positions and distinguishing missing coverage, no opportunities, and zero completion. Compare weekly percentages with the proportion pooled across observed assignments.

**Problem 16.1.4: Bounds between observations**

- A pump reports rates of $3,9,6$ litres per minute at minutes $0,3,8$. Compare accumulated volume under left-endpoint persistence, right-endpoint persistence, and linear interpolation. Now assume only that the rate stays between its two endpoint values on each interval. Derive sharp volume bounds and design a plot that communicates what is known without asserting a specific interpolation.

## 16.2 Distributions

### Counts, probability mass, and density

- Define a weighted histogram including endpoint conventions.
- Derive bin masses and densities and their normalization checks.
- Explain how unequal bins, truncated ranges, and weights change interpretation.

**Example: Unequal wait intervals**

- Observed waits of $0.5,1,2,3,5$ minutes have respective frequencies $[2,1,3,2,2]$. Use edges $[0,1,3,6]$. Compare bin probability mass and density and verify normalization.

- Explain how to recover the probability of an interval from each panel.

### Cumulative and compact representations

- Define and construct an empirical cumulative distribution, including ties and weights.
- Interpret quartiles, whiskers, and fliers in a standard box plot.
- Explain the assumptions behind a violin plot and how to display the raw evidence.

### 16.2 Exercises

**Problem 16.2.1: A boundary audit**

- Measurements $[-1,0,1,1,2,3,4,5,6]$ have unit weights. For edges $[0,1,2,5]$, derive counts, mass relative to all observations, mass relative to included observations, and density relative to included observations. Implement both denominators and explain the treatment of every observation on an edge.

**Problem 16.2.2: Exposure weights**

- Temperatures $[15,20,25,30]$ degrees Celsius persist for $[1,6,2,1]$ hours. Build weighted and unweighted empirical cumulative distributions. Evaluate both at $20$ and $24$ degrees and determine the smallest threshold covering at least $80\%$ under each rule. Explain which population each display describes.

**Problem 16.2.3: Fliers and smoothing**

- Groups $A=[1,2,2,3,3,4,16]$ and $B=[1,1,1,8,8,8,9]$ use the same units. Draw raw points, box plots, and violins at two bandwidths. Compute quartiles with linear interpolation and predict whiskers and fliers under the standard rule. Identify claims about modality or anomalous records that these data alone cannot support.

**Problem 16.2.4: Indistinguishable summaries**

- Construct two different samples of $12$ nonnegative integers with identical histogram counts under edges $[0,5,10,15]$ and equal means, yet different proportions at or below $7$. Prove your construction meets every requirement. Find the largest possible difference in these proportions under the stated conditions and justify the bound.

## 16.3 Relationships and matrices

### From points to two-dimensional counts

- Define the observational unit in a scatter plot.
- Explain marker size, transparency, and hidden multiplicity.
- Compare hexagonal and rectangular grouping and distinguish counts from conditional summaries.

### Matrix orientation and color

- Explain how two-dimensional histogram axes map to matrix rows and columns.
- Choose between image and mesh rendering for regular and irregular cells.
- Explain normalization, clipping, masking, and colorbar ownership.
- Derive a joint density for unequal cell areas.

**Example: Reconstructing cell counts**

- Six locations in kilometres are $(0.2,0.5),(0.3,0.4),(0.9,1.5),(1.5,0.5),(3,2),(3.5,2.5)$. Use horizontal edges $[0,1,2,4]$ and vertical edges $[0,1,3]$. Show the observations beside a count heatmap and verify the displayed orientation.

- Explain how the meaning of the color scale would change if the map showed density.

### 16.3 Exercises

**Problem 16.3.1: Collapsed points**

- Coordinates $(0,0),(0,1),(1,0),(1,1)$ occur $1,10,100,1000$ times respectively. Compare an ordinary scatter, a transparent scatter, and a frequency-encoded plot. Explain which multiplicities can be recovered from each view and design an exact reading aid.

**Problem 16.3.2: A conditional statistic**

- Locations $(0,0),(0,0),(0,0),(1,1),(2,2),(2,2)$ have delays $[1,4,10,5,20,30]$ seconds respectively. Choose cells separating distinct locations. Build count and average-delay maps, state the number supporting each average, and redesign the result under a minimum of two observations per displayed mean.

**Problem 16.3.3: Unequal areas**

- A rectangular partition has horizontal edges $[0,2,5]$ metres and vertical edges $[0,1,4,8]$ metres. Counts from bottom to top are $[4,6],[12,9],[16,12]$. Derive and plot joint probability density and raw counts. Verify normalization, compare the locations of the maxima, and explain how a uniform-cell image could misrepresent the geometry.

**Problem 16.3.4: Missing versus zero**

- A matrix indexed by actual class in rows and predicted class in columns has rows $[40,0,5]$, $[3,12,0]$, and $[0,0,0]$ for classes $a,b,c$. Construct count and row-normalized heatmaps in the stated order. Explain all zero and undefined entries. Ensure that an unobserved actual class cannot be mistaken for evidence of perfect or uniformly poor classification.
