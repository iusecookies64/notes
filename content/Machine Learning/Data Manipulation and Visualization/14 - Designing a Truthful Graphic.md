# 14.1 From analytical question to visual task

A team asks for a chart of support tickets. Do they need to staff next week's shifts, find customers experiencing repeated failures, or compare two product releases?

Each example runs independently with Python $3.11.15$, Matplotlib $3.11.2$, and NumPy $2.4.6$. The code renders without opening a window. To explore interactively, insert `plt.show()` before `plt.close(fig)`.

## Specify the comparison

The source table may have one row per message. Staffing decisions may require messages per shift. A reliability review may need the fraction of customers who opened a ticket at all. Those customers include people absent from the messages table. Plotting an existing column first makes it easy to overlook the denominator.

> [!abstract] Definition: Quantity of interest
> The quantity of interest specifies what you intend to measure about a defined population, including the unit, time interval, and summary rule.

Try writing a sentence before opening Matplotlib. Identify **who will read the chart**, **what they will compare**, and **what the result could change**. Then state what one mark represents. If a point represents one customer, repeated messages must be combined at that grain. If the point represents one message, highly active customers receive more weight. Both choices have coherent interpretations.

Treat the reference population as a data requirement. A rate of events per active device needs a roster of active devices for the same interval. A count of events needs an observation window and a record of coverage. Comparisons also need a benchmark, such as another period, another group, a contractual limit, or a baseline distribution.

## Choose a form from variable roles

An integer can encode a category, an ordered grade, a count, or elapsed time. Arithmetic on the storage type does not determine which comparisons are meaningful. Nominal categories support identity. Ordinal categories also support order but need not have equal intervals. Quantitative variables support meaningful differences, and a meaningful zero may allow ratios. Time has an ordering and often a meaningful distance between observations.

| Reader's task | Useful starting point | Preparation decision |
| --- | --- | --- |
| Rank categories | Sorted dots or bars | Define the per-category statistic and the ordering rule. |
| Examine a distribution | Histogram, empirical cumulative curve, or raw dots | Specify what contributes one observation and how weights enter. |
| Assess a relationship | Scatter plot or binned counts | Pair both variables on the same observational unit. |
| Compare composition | Stacked bars or aligned component plots | Establish whether parts are exclusive and exhaustive. |
| Track change | Line or step plot | Decide whether values vary continuously, persist, or are unknown between samples. |

A single dataset can support several of these tasks. Compare two outcomes by placing two views beside one another when their questions differ. A line between unrelated category labels invites an interpretation of progression, even if the labels happen to be numeric.

> [!example] Example: Workload and incident prevalence
> Over one week, products $A,B,C$ have $[1200,300,600]$ active accounts, $[90,45,60]$ distinct affected accounts, and $[180,75,90]$ support tickets. Design a graphic for a staffing lead comparing ticket workload and a reliability lead comparing prevalence among active accounts.

**Solution:** Give the panels separate units and retain a common product order. The ticket count includes repeat contacts. Each affected account contributes only once to the prevalence numerator.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    names = ["A", "B", "C"]
    active = np.array([1200, 300, 600])
    affected = np.array([90, 45, 60])
    tickets = [180, 75, 90]
    pct = 100 * affected / active

    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3), sharey=True,
                                      layout="constrained")
    left.barh(names, tickets, height=0.48, color="#38BDF8")
    left.set(title="Weekly workload", xlabel="Tickets", xlim=(0, 210))
    right.scatter(pct, names, s=85, color="#FACC15")
    right.set(title="Incident prevalence", xlabel="Affected accounts (%)",
              xlim=(0, 18))
    for ax in (left, right):
        ax.grid(axis="x")
    left.invert_yaxis()
    print(pct.tolist())
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Support workload and incident prevalence
> ![[dmv-14-1.webp]]
> Read across the same product in both panels. Repeat contacts add to ticket volume, while an affected account contributes only once to the prevalence calculation.

Product $A$ generated the largest workload. The percentages are $7.5\%,15\%,10\%$, so $B$ has the highest prevalence. Neither view establishes why incidents occurred. The first view also cannot predict staffing hours unless effort per ticket is known. $\blacksquare$

## 14.1 Exercises

### Problem 14.1.1: Population mismatch

> [!abstract] Problem Statement
> A release reaches $800$ mobile users and $200$ desktop users. Mobile produces $240$ error events from $60$ affected users. Desktop produces $100$ errors from $50$ affected users. Specify and draw separate graphics for an engineer prioritizing event volume and a manager comparing user risk. Explain precisely what each mark measures and what neither graphic establishes.

### Problem 14.1.2: The wrong unit

> [!abstract] Problem Statement
> A log contains (customer, wait in minutes) $(a,2),(a,3),(a,4),(a,7),(b,12),(c,18)$. Compare the distribution of waits across calls with the distribution of each customer's mean wait across customers. Choose and draw a form appropriate for these sample sizes, label the populations, and explain both estimands.

### Problem 14.1.3: Composition without exclusivity

> [!abstract] Problem Statement
> Among $100$ respondents, $65$ use an editor, $55$ use a notebook, and $30$ use both. Design one graphic comparing application reach and another partitioning the entire population into exclusive usage groups. Verify each total and explain which conclusions would become impossible if the overlap were unknown.

### Problem 14.1.4: What the log cannot answer

> [!abstract] Problem Statement
> A delivery service records dispatch time, completion time, route code, and vehicle ID only for completed jobs. Management wants to compare weekly punctuality across routes, investigate whether long routes cause delay, and estimate cancelled demand. For each request, define the population, propose the necessary data contract, identify any missing variables, and specify a graphic suited to the resulting analysis.

---

# 14.2 Visual encoding and perception

Why can a reader detect a small difference between two dots yet struggle to compare two neighboring slices of a pie?

## Marks, channels, and the comparison axis

> [!abstract] Definition: Visual encoding
> A mark is a visible object such as a point, line, or region. A channel is an attribute of that object that can vary with the data. An encoding assigns variables to channels.

A position along a shared axis lets the eye compare two marks against the same ticks. A bar's length supports a similar judgment when its baseline is fixed. In a stack, interior segments begin at different positions. Comparing them requires estimating lengths after mentally subtracting their starting points. If a particular component is the focus, give it a common baseline or a separate panel.

Angles and areas can convey approximate proportions when differences are large. Close comparisons benefit from aligned positions and direct labels. Hue and marker shape are useful for telling groups apart. Varying lightness can convey order. Opacity can reduce the visual dominance of individual marks in a crowd, though overlapping layers eventually saturate. With opacity $a$ and $n$ identical overlaid marks, the uncovered fraction is $(1-a)^n$. Darkness is therefore a nonlinear guide to the number of overlapping points.

If circles encode count $c$ by area, then $\pi r^2=kc$ for a constant $k$. The radius must grow like $\sqrt{c}$. Matplotlib's `scatter` uses a marker-size parameter `s` in squared points. For a fixed marker shape, pass a quantity proportional to $c$. Setting the diameter proportional to $c$ instead exaggerates large counts quadratically. Outlines also increase the visible footprint of a small marker.

## Order and small multiples

Sorting nominal categories by a measured quantity makes a rank easy to read. Keep an existing sequence when its meaning matters, as with weekdays, severity levels, or stages of a process. For successive periods, establish an order once. Re-sorting each panel can turn every comparison into a search for the same label.

Small multiples repeat one plotting design over subsets. They reduce overlap when many series would otherwise obscure one another. Keep category positions, units, marker meanings, and limits compatible with the intended comparison. A panel that rescales itself to fill the available space makes local structure visible but weakens direct comparisons of magnitude.

Use redundant cues for essential categories. A circle and a square remain distinguishable when color is lost. Multiple unrelated variables encoded simultaneously by hue, area, shape, and opacity make decoding every point costly. Consider splitting the task across panels instead.

> [!example] Example: A stable rank across measurements
> Service endpoints $p,q,r,s$ have median latency $[42,75,39,62]$ ms before a release and $[58,60,41,49]$ ms afterward. Make the direction and size of each change easy to compare in the order of decreasing baseline latency.

**Solution:** Sort once by the earlier value, then reuse that permutation throughout. A short horizontal segment links each pair and two marker shapes identify the releases.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    names = np.array(["p", "q", "r", "s"])
    before = np.array([42, 75, 39, 62])
    after = np.array([58, 60, 41, 49])
    order = np.argsort(-before, kind="stable")
    y = np.arange(len(names))

    fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
    ax.hlines(y, before[order], after[order], color="#94A3B8", linewidth=2)
    ax.scatter(before[order], y, marker="o", s=82, color="#38BDF8",
               label="Before", zorder=3)
    ax.scatter(after[order], y, marker="s", s=62, color="#FACC15",
               label="After", zorder=3)
    ax.set_yticks(y, names[order])
    ax.invert_yaxis()
    ax.set(xlabel="Median latency (ms)", xlim=(32, 80))
    ax.grid(axis="x")
    ax.legend(loc="lower right", ncols=2, frameon=False)
    print((after - before)[order].tolist())
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Latency before and after a release
> ![[dmv-14-2.webp]]
> Follow each pair of markers from the earlier release to the later one. The segment length gives the magnitude of the change, and the marker order gives its direction.

In the displayed order $q,s,p,r$, the changes are $[-15,-13,16,2]$ ms. The baseline ranking does not determine the direction of change. The endpoints encode the actual latency values, while each segment shows their separation. A zero baseline is unnecessary for these positions. $\blacksquare$

## 14.2 Exercises

### Problem 14.2.1: Marker geometry

> [!abstract] Problem Statement
> Three regions have populations $[100,400,900]$. A proposed map draws circles with radii $[1,4,9]$ mm. Quantify the area distortion relative to the smallest region. Redesign the marks so that area reflects population and the largest radius is $6$ mm. Prepare a comparable legend and explain the effect of a thick border.

### Problem 14.2.2: A crowded comparison

> [!abstract] Problem Statement
> At ordered grades $[I,II,III,IV]$, rates for three departments are $[6,7,7,9]$, $[5,8,7,10]$, and $[9,7,7,4]$ percent. Design one shared-panel figure and one small-multiple figure. Ensure all exact ties are discoverable and every series remains identifiable in grayscale. Explain which supports a comparison at grade $III$ more reliably.

### Problem 14.2.3: Opacity as evidence

> [!abstract] Problem Statement
> A renderer overlays identical points at opacity $0.2$ on a uniform background. Derive the effective opacity after $1,3,10,$ and $30$ marks. Find the smallest multiplicity at which effective opacity reaches $0.99$. Explain why two dense clusters can look nearly identical and propose a quantitative comparison.

### Problem 14.2.4: A ranking reversal

> [!abstract] Problem Statement
> Four teams $A,B,C,D$ report quarterly values $[10,15,18,25]$, $[21,17,16,19]$, and $[24,20,14,10]$. Design a view prioritizing ranks within each quarter and another prioritizing trajectories across quarters. Specify how ties would be shown, justify each ordering, and identify which differences would be difficult to judge in each view.

---

# 14.3 Visual integrity

Can two plots built from identical values suggest radically different changes without falsifying a single number?

## Baselines, scales, and aspect ratio

A bar starting at a baseline $b$ has displayed length proportional to $x-b$. If the bar is supposed to represent the magnitude $x$, truncating the baseline changes the ratios of visible lengths. Values $98$ and $99$ drawn from $97$ have visible lengths in the ratio $1:2$. A dot plot with a clearly labeled range can show their small difference directly. A bar may also encode a signed difference from a stated reference, in which case zero means no change.

Suppose the axes rectangle has width $W$, height $H$, and data ranges $R_x,R_y$. On linear axes the displayed slope of a segment is
$$
\frac{\Delta y_{\mathrm{display}}}{\Delta x_{\mathrm{display}}}
=\frac{H}{W}\frac{R_x}{R_y}\frac{\Delta y}{\Delta x}.
$$
A steeper displayed line can arise solely from resizing. Two independent vertical axes go further by allowing separate offsets and scales. Their apparent crossings have no general quantitative meaning. Use aligned panels, or index comparable positive series to a shared reference if relative change is the question.

Linear axes give equal distances to equal differences. A logarithmic distance is $\log_b y-\log_b x=\log_b(y/x)$, so equal ratios receive equal distances. Standard logarithms require positive data. Count and disclose zeros rather than silently dropping them or adding an unexplained constant. Signed values may warrant a linear scale or a clearly explained symmetric-log scale with a linear region around zero. See [Matplotlib axis scales](https://matplotlib.org/stable/users/explain/axes/axes_scales.html).

> [!example] Example: Absolute and proportional growth
> Across four successive quarters, active installations in thousands are $[2,4,8,16]$. Compare absolute additions and multiplicative growth without changing the observations.

**Solution:** Keep the horizontal coordinates and marks the same. Label both vertical scales in the original units and make the scale choice visible.

```python
import matplotlib.pyplot as plt
import numpy as np

with plt.style.context(["dark_background", {
    "figure.facecolor": "#121212", "axes.facecolor": "#121212",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.axisbelow": True, "grid.alpha": 0.2, "font.size": 11,
}]):
    q = np.arange(1, 5)
    active = np.array([2, 4, 8, 16])
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), layout="constrained")
    for ax in axes:
        ax.plot(q, active, "o-", lw=2, color="#2DD4BF")
        ax.set(xticks=q, xlabel="Quarter")
        ax.grid()
    axes[0].set(title="Linear scale", ylim=(0, 18), yticks=[0, 4, 8, 12, 16])
    axes[1].set_yscale("log", base=2)
    axes[1].set_yticks([2, 4, 8, 16], labels=["2", "4", "8", "16"])
    axes[1].set(title="Log scale (base 2)", ylim=(1.7, 19))
    fig.supylabel("Active installations (thousands)")
    print(np.diff(active), active[1:] / active[:-1])
    fig.canvas.draw()
    plt.close(fig)
```

> [!figure] Visualization: Growth on linear and logarithmic scales
> ![[dmv-14-3.webp]]
> Compare the vertical distance between successive quarters. Equal distances on the linear axis represent equal additions, while equal distances on the logarithmic axis represent equal ratios.

The additions are $2,4,8$ thousand, and every adjacent ratio is $2$. The left panel makes the growing additions visible. The right panel's equal vertical steps encode the repeated doubling. Neither rendering licenses a forecast beyond the data. $\blacksquare$

## Aggregation, color, and access

A rate can change because the population mix changed. Revisit the pooled and subgroup comparisons in Chapter $10$ before plotting a single trend. Report the numerator and denominator or provide them in a companion table. A rate of $50\%$ computed from two observations has a different evidentiary basis from the same rate computed from two thousand.

A **qualitative** palette separates unordered groups. A **sequential** palette uses an ordered progression, ideally with a clear lightness change, for a quantity such as concentration. A **diverging** palette separates deviations around a meaningful center such as a target or zero. Specify the center in the data mapping. Choosing a two-sided palette alone does not put a particular value at its midpoint. The [Matplotlib colormap guide](https://matplotlib.org/stable/users/explain/colors/colormaps.html) discusses these choices.

Reserve a distinctive treatment for missing or suppressed values. Test that text, markers, and thin lines remain legible against their actual background. If color is essential, supply a labeled scale. For small categorical sets, use direct labels, shapes, or line patterns in addition to color. A caption should identify the population, units, period, and key qualification needed to read the figure without guessing.

## 14.3 Exercises

### Problem 14.3.1: A tempting crop

> [!abstract] Problem Statement
> Completion rates for two versions are $97.8\%$ and $98.4\%$ from $10{,}000$ trials each. A graphic uses bars beginning at $97.5\%$. Compute the ratio of visible lengths, the ratio of completion rates, and the change in failures. Redesign the figure to communicate each decision-relevant difference accurately.

### Problem 14.3.2: Same line, different impression

> [!abstract] Problem Statement
> A quantity rises from $20$ to $28$ as time moves from $0$ to $4$. The horizontal limits are $[0,4]$ and vertical limits $[10,30]$. Compare displayed slopes for panel widths and heights of $(8,2)$ and $(4,6)$ inches. Develop a common display convention for comparing several such series and explain what must remain invariant.

### Problem 14.3.3: Independent axes

> [!abstract] Problem Statement
> Two series observed on days $1,2,3$ have values $[10,15,20]$ kilograms and $[100,110,120]$ dollars. Construct two choices of linear vertical limits on independent axes, one making the lines coincide and another separating them everywhere. Show whether a visual crossing would imply a meaningful equality. Propose an alternative for comparing relative changes.

### Problem 14.3.4: Signals around a target

> [!abstract] Problem Statement
> Five sites have target deviations $[-15,-2,0,4,30]$ and measured sample counts $[2,50,10,100,8]$. A sixth site has no measurement. Design a graphic that distinguishes direction, magnitude, coverage, and absence on both dark and grayscale media. Justify the scale limits, quantitative center, and how a reader can distinguish a missing site from a site at target.

---

# Skeleton Index

## 14.1 From analytical question to visual task

### Specify the comparison

- Define the observational unit, reference population, and quantity of interest.
- Explain how multiple records per observational unit can change an estimate.
- Specify how audience and intended action constrain the graphic.

### Choose a form from variable roles

- Classify variables by measurement type and explain why storage dtype is insufficient.
- Match analytical tasks to plot families and justify the trade-offs.
- Distinguish a category's contribution to total volume from its within-category rate.

**Example: Workload and incident prevalence**

- Over one week, products $A,B,C$ have $[1200,300,600]$ active accounts, $[90,45,60]$ distinct affected accounts, and $[180,75,90]$ support tickets. Design a graphic for a staffing lead comparing ticket workload and a reliability lead comparing prevalence among active accounts.

- Explain which comparison would change if every affected account opened a second ticket.

### 14.1 Exercises

**Problem 14.1.1: Population mismatch**

- A release reaches $800$ mobile users and $200$ desktop users. Mobile produces $240$ error events from $60$ affected users. Desktop produces $100$ errors from $50$ affected users. Specify and draw separate graphics for an engineer prioritizing event volume and a manager comparing user risk. Explain precisely what each mark measures and what neither graphic establishes.

**Problem 14.1.2: The wrong unit**

- A log contains (customer, wait in minutes) $(a,2),(a,3),(a,4),(a,7),(b,12),(c,18)$. Compare the distribution of waits across calls with the distribution of each customer's mean wait across customers. Choose and draw a form appropriate for these sample sizes, label the populations, and explain both estimands.

**Problem 14.1.3: Composition without exclusivity**

- Among $100$ respondents, $65$ use an editor, $55$ use a notebook, and $30$ use both. Design one graphic comparing application reach and another partitioning the entire population into exclusive usage groups. Verify each total and explain which conclusions would become impossible if the overlap were unknown.

**Problem 14.1.4: What the log cannot answer**

- A delivery service records dispatch time, completion time, route code, and vehicle ID only for completed jobs. Management wants to compare weekly punctuality across routes, investigate whether long routes cause delay, and estimate cancelled demand. For each request, define the population, propose the necessary data contract, identify any missing variables, and specify a graphic suited to the resulting analysis.

## 14.2 Visual encoding and perception

### Marks, channels, and the comparison axis

- Define marks and visual channels.
- Compare position, length, angle, area, shape, hue, and opacity for quantitative and categorical tasks.
- Derive the marker size rule for area encoding.

### Order and small multiples

- Explain how to select an ordering for nominal, ordinal, and temporal categories.
- Define small multiples and identify what must stay stable across panels.
- Explain when redundant channels help and when channels compete.

**Example: A stable rank across measurements**

- Service endpoints $p,q,r,s$ have median latency $[42,75,39,62]$ ms before a release and $[58,60,41,49]$ ms afterward. Make the direction and size of each change easy to compare in the order of decreasing baseline latency.

- Explain how to recover the sign and magnitude of a change from the paired marks.

### 14.2 Exercises

**Problem 14.2.1: Marker geometry**

- Three regions have populations $[100,400,900]$. A proposed map draws circles with radii $[1,4,9]$ mm. Quantify the area distortion relative to the smallest region. Redesign the marks so that area reflects population and the largest radius is $6$ mm. Prepare a comparable legend and explain the effect of a thick border.

**Problem 14.2.2: A crowded comparison**

- At ordered grades $[I,II,III,IV]$, rates for three departments are $[6,7,7,9]$, $[5,8,7,10]$, and $[9,7,7,4]$ percent. Design one shared-panel figure and one small-multiple figure. Ensure all exact ties are discoverable and every series remains identifiable in grayscale. Explain which supports a comparison at grade $III$ more reliably.

**Problem 14.2.3: Opacity as evidence**

- A renderer overlays identical points at opacity $0.2$ on a uniform background. Derive the effective opacity after $1,3,10,$ and $30$ marks. Find the smallest multiplicity at which effective opacity reaches $0.99$. Explain why two dense clusters can look nearly identical and propose a quantitative comparison.

**Problem 14.2.4: A ranking reversal**

- Four teams $A,B,C,D$ report quarterly values $[10,15,18,25]$, $[21,17,16,19]$, and $[24,20,14,10]$. Design a view prioritizing ranks within each quarter and another prioritizing trajectories across quarters. Specify how ties would be shown, justify each ordering, and identify which differences would be difficult to judge in each view.

## 14.3 Visual integrity

### Baselines, scales, and aspect ratio

- Explain when a zero baseline is required and how to display a small difference honestly.
- Derive the relationship between data slope and displayed slope.
- Compare linear, logarithmic, and signed scale choices.
- Explain why independent vertical axes complicate comparisons.

**Example: Absolute and proportional growth**

- Across four successive quarters, active installations in thousands are $[2,4,8,16]$. Compare absolute additions and multiplicative growth without changing the observations.

- Describe what equal vertical separations mean on each scale.

### Aggregation, color, and access

- Explain how composition changes and hidden denominators affect interpretation.
- Choose a palette family from variable semantics and justify its center and limits.
- Design checks for contrast, missing values, and access without color.

### 14.3 Exercises

**Problem 14.3.1: A tempting crop**

- Completion rates for two versions are $97.8\%$ and $98.4\%$ from $10{,}000$ trials each. A graphic uses bars beginning at $97.5\%$. Compute the ratio of visible lengths, the ratio of completion rates, and the change in failures. Redesign the figure to communicate each decision-relevant difference accurately.

**Problem 14.3.2: Same line, different impression**

- A quantity rises from $20$ to $28$ as time moves from $0$ to $4$. The horizontal limits are $[0,4]$ and vertical limits $[10,30]$. Compare displayed slopes for panel widths and heights of $(8,2)$ and $(4,6)$ inches. Develop a common display convention for comparing several such series and explain what must remain invariant.

**Problem 14.3.3: Independent axes**

- Two series observed on days $1,2,3$ have values $[10,15,20]$ kilograms and $[100,110,120]$ dollars. Construct two choices of linear vertical limits on independent axes, one making the lines coincide and another separating them everywhere. Show whether a visual crossing would imply a meaningful equality. Propose an alternative for comparing relative changes.

**Problem 14.3.4: Signals around a target**

- Five sites have target deviations $[-15,-2,0,4,30]$ and measured sample counts $[2,50,10,100,8]$. A sixth site has no measurement. Design a graphic that distinguishes direction, magnitude, coverage, and absence on both dark and grayscale media. Justify the scale limits, quantitative center, and how a reader can distinguish a missing site from a site at target.
