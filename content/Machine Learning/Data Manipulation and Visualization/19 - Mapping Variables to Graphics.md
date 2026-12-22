# 19.1 Input and interface conventions

Seaborn lets us describe a chart by naming the variables we wish to compare. What must a table say before these names can produce the right marks?

*Code environment for this chapter — Matplotlib 3.11.2, Seaborn 0.13.2, pandas 3.1.0, NumPy 2.4.6. Each worked example runs independently.*

## Long and wide tables

> [!abstract] Definition: Long-form plotting data
> A long-form table stores variables in columns and observations in rows. A visual role such as position or color can be assigned by naming a variable.

A table with columns `device`, `time`, and `power` can use time for horizontal position, power for vertical position, and device for color. A row represents one device's measurement at a particular time. The figure depends on whether that key uniquely identifies the row. Multiple readings may represent repeated trials or accidental duplicates.

A wide table might instead have times as its index and one power column per device. In a wide-form line plot Seaborn can use index values for horizontal positions and column names to distinguish series. The same layout in a distribution plot can generate a separate distribution for each column without using the index as a measurement. Wide-form roles depend on the plotting function. See [Seaborn data structures](https://seaborn.pydata.org/tutorial/data_structure.html).

Use `reset_index` to bring an index into the columns before melting. Preserve every identifier that distinguishes repeated observations. When converting back to wide form, a duplicate key makes a simple pivot ambiguous. An aggregation resolves the ambiguity only if it answers the question of interest.

A named index may be available to Seaborn, but explicitly named columns make repeated transformations easier to audit. Numeric group codes may be interpreted as quantities. Use a categorical dtype or explicit mappings when they denote identities. Missing fields used for positioning or grouping can exclude observations. Compute eligibility from the fields the chart actually requires and retain the count of excluded rows.

## Choosing who owns the Figure

An axes-level call such as `sns.scatterplot(data=df, x="time", y="power", ax=ax)` draws on the given Matplotlib Axes and returns an Axes. Use it for mixed layouts and custom overlays. A figure-level call such as `sns.relplot` constructs a grid and manages its own Figure. It accepts faceting instructions and returns a grid object whose `figure` and `axes` expose Matplotlib objects.

| Question | Axes-level functions | Figure-level family |
| --- | --- | --- |
| Relationship between variables | `scatterplot`, `lineplot` | `relplot` |
| Distribution of measurements | `histplot`, `kdeplot`, `ecdfplot` | `displot` |
| Comparisons across categories | `boxplot`, `stripplot`, `pointplot` | `catplot` |

For grid-based calls, `height` controls each facet's height in inches and `aspect` gives its width divided by its height. Outside legends and margins affect the total canvas. If a figure already exists, use the axes-level function instead of trying to insert a figure-level object into one subplot. See [Seaborn's function overview](https://seaborn.pydata.org/tutorial/function_overview.html).

> [!example] Example: Counting visible readings
> A power table has seconds $[0,1,2]$ as its index and devices A and B as columns. A reports $[5,7,8]$ W and B reports $[3,\mathrm{missing},6]$ W. Create a long table, audit coverage by device, and draw observed points on an existing Axes.

**Solution:** Keep the index when reshaping. The grid of expected device-time pairs contains six records even though only five supply a usable vertical coordinate.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

wide = pd.DataFrame({"A": [5, 7, 8], "B": [3, None, 6]},
                    index=pd.Index([0, 1, 2], name="second"))
long = wide.reset_index().melt(id_vars="second", var_name="device",
                               value_name="watts")
print(long.groupby("device")["watts"].agg(["size", "count"]))
observed = long.dropna(subset=["second", "watts", "device"])
fig, ax = plt.subplots()
returned = sns.scatterplot(data=observed, x="second", y="watts",
                           hue="device", style="device", ax=ax)
ax.set(xlabel="Time (s)", ylabel="Power (W)")
assert returned is ax and len(observed) == 5
plt.close(fig)
```

Both groups have size $3$. Their nonmissing counts are $3$ and $2$. Points show what was measured. A connected line through B's two observations might suggest that the missing reading was available. $\blacksquare$

## 19.1 Exercises

### Problem 19.1.1: Ambiguous rows

> [!abstract] Problem Statement
> A table has columns `site`, `visit`, `trial`, `before`, and `after`. Each site has two visits and each visit three trials. Design a long representation for paired plotting, specify a uniqueness check, and explain exactly what would be lost by dropping trial identifiers before reshaping.

### Problem 19.1.2: Index recovery

> [!abstract] Problem Statement
> A wide table has an unnamed index of elapsed times $[0,3,11]$ seconds and two columns of temperatures $[5,7,9]$ and $[6,8,12]$ °C. Give a wide plot and a corresponding long-form plot with correct horizontal spacing. Demonstrate the effect of discarding the index and describe an automated check for the error.

### Problem 19.1.3: Eligibility audit

> [!abstract] Problem Statement
> Five records have coordinates $(1,2),(2,3),(3,\mathrm{NaN}),(4,5),(5,6)$ and group codes $[10,20,10,\mathrm{missing},30]$. Define eligible rows for an ungrouped and a grouped scatter plot. Design a third version that preserves observed coordinates with unknown groups. Explain how to keep numeric codes categorical.

### Problem 19.1.4: Ownership decision

> [!abstract] Problem Statement
> A report needs one custom Figure with a scatter plot above a narrow time series and a separate grid of six distribution panels. Select interfaces for both outputs, state the returned objects, and outline how to add shared references and labels without depending on whichever Axes is currently active.

---

# 19.2 Semantic mappings

When a blue circle appears twice, what exactly should be the same about those observations? A semantic mapping is a promise that an appearance has a stable data meaning.

## Categorical and numerical roles

> [!abstract] Definition: Semantic mapping
> A semantic mapping assigns values of a variable to visual properties such as color, marker, dash pattern, or area.

Use `hue` for color, `style` for marker or dash differences, and `size` for marker area or line width. In relational plots, style treats levels as categories, including numeric levels. A qualitative palette distinguishes unrelated labels. A continuous palette can communicate ordered magnitudes. A diverging scheme needs a meaningful center.

A name-to-color dictionary keeps identities stable when a group disappears. Set `hue_order` and `style_order` when the order matters. For continuous hue, `hue_norm=(low, high)` fixes which values map to the ends of the color scale. For continuous size, `size_norm` sets the data domain and `sizes=(s_min, s_max)` the display range. Marker area is measured in squared typographic points. Doubling area multiplies radius by $\sqrt{2}$ for similar circular marks.

A brief legend can show selected reference values for a continuous range. It does not imply the data took only those values. A full legend can help with a few discrete levels. Mapping the same category to color and marker provides redundant information for readers who cannot distinguish the hues. Encoding several unrelated variables at once can make the legend harder to decode than the data itself.

## What a line represents

`sns.lineplot` ordinarily estimates a mean for observations sharing the same horizontal coordinate within a semantic group and can add a confidence interval. This is a strong assumption about the object being drawn. If a row belongs to a repeated trajectory, connect observations within an identifier using `units=` and disable aggregation with `estimator=None`. A unit is distinct from a visible group and need not get its own legend entry.

Sort by the actual ordering variable. Default sorting is appropriate for many chronological curves. When horizontal position backtracks along a path, pre-order records by acquisition sequence and set `sort=False`. Multiple observations at the same time require a tie policy. For a gap that must interrupt a line, use separate segment IDs because dropping missing points can connect the remaining observations. See [Seaborn relational plots](https://seaborn.pydata.org/tutorial/relational.html).

> [!example] Example: An average can hide opposite trajectories
> Two units in one group are measured on days $0,1,2$. A produces $[1,4,7]$ and B produces $[7,4,1]$ in the same units. Compare a group mean line with a plot of individual trajectories. Identify the question answered by each.

**Solution:** Each day contains two observations. The group estimate uses both. The individual plot must retain identity across days.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

d = pd.DataFrame({"day": [0, 1, 2] * 2, "unit": list("AAABBB"),
                  "reading": [1, 4, 7, 7, 4, 1]})
fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8, 3.5), layout="constrained")
sns.lineplot(data=d, x="day", y="reading", estimator="mean",
             errorbar=None, marker="o", color="#FACC15", ax=axes[0])
sns.lineplot(data=d, x="day", y="reading", units="unit", estimator=None,
             hue="unit", style="unit", markers=True,
             palette={"A": "#38BDF8", "B": "#F87171"}, ax=axes[1])
for ax, title in zip(axes, ["Daily mean", "Individual units"]):
    ax.set(title=title, xlabel="Day", xticks=[0, 1, 2], ylim=(0, 8))
axes[0].set_ylabel("Reading")
print(d.groupby("day")["reading"].mean().tolist())
plt.close(fig)
```

> [!figure] Visualization: Daily averages and individual trajectories
> ![[dmv-19-2.webp]]
> Compare the middle day with the two endpoints. The units meet in the middle, yet their average stays level even when their readings are far apart.

The mean is `[4.0, 4.0, 4.0]`. It correctly reports a stable average. Neither unit was stable. The second panel reveals equal changes in opposite directions and the day on which the readings coincide. $\blacksquare$

## 19.2 Exercises

### Problem 19.2.1: Fixed semantics

> [!abstract] Problem Statement
> An overview has groups A, B, C, D, loads from $0$ to $100$, and packet sizes from $1$ to $64$ KiB. A filtered view contains only B and D with loads $20$ to $30$. Design two charts that preserve category identity and numerical scale across views. Specify all mappings, normalization domains, and legends.

### Problem 19.2.2: Area reconstruction

> [!abstract] Problem Statement
> A scatter plot maps values from $10$ through $50$ linearly to marker areas of $20$ through $180$ square points. Compute the displayed area for $30$ and the ratio of the largest to smallest circular marker radii. Explain what can and cannot be inferred about ratios of original values and propose an alternative if proportional area is required.

### Problem 19.2.3: Backtracking path

> [!abstract] Problem Statement
> A robot visits $(0,0),(3,1),(1,2),(2,3)$ in that order, then loses tracking before appearing at $(6,1),(5,4)$. Implement an accurate relational graphic that preserves visit sequence and the observation gap. Explain which default behaviors could misrepresent the motion.

### Problem 19.2.4: Changing membership

> [!abstract] Problem Statement
> On days $0,1,2$, unit U reports $[10,11,12]$, V reports $[100,101,\mathrm{missing}]$, and W reports $[\mathrm{missing},1,2]$. Compare available-unit means, complete-unit means, and observed trajectories. Specify the population represented by each and design a legend that does not imply a stable cohort.

---

# 19.3 Faceting

Suppose a scatter plot distinguishes six regions, two device types, and four operating modes. How many symbols should the reader have to remember? Faceting moves one or more of those grouping decisions into the layout.

## A panel is a conditional view

> [!abstract] Definition: Facet
> A facet is one panel in a coordinated display, drawn from the subset of observations satisfying specified grouping conditions.

With `col="region"` and `row="mode"`, a panel is a particular region-mode combination. Give those dimensions a deliberate order through `col_order` and `row_order`. An ordered variable such as severity should not be shuffled by the first occurrence of each label. For a single faceting variable, `col_wrap` creates a compact multirow display. It cannot simultaneously define a separate row variable.

By default shared scales encourage absolute comparison. Independent scales expose within-panel shape when groups have very different ranges. If scales vary, make that decision conspicuous. Coordinate category order, color mappings, size domains, bin edges, and reference lines. Per-panel color normalization can make equal measurements look different even on shared axes.

A blank panel is ambiguous without a coverage audit. Distinguish an impossible combination, an eligible population with no recorded rows, and a population whose values were all missing. Reindex counts against the full design before drawing. Decide whether absent levels should be shown or explicitly excluded.

## Using a grid explicitly

Prefer `relplot`, `catplot`, or `displot` when a standard plot family fits. For custom panel behavior, construct a `FacetGrid` and use `map_dataframe` with a function that accepts subset data and the relevant keyword arguments. The function is called on subsets, so do not infer a different mapping from each subset. Supply a fixed dictionary or global domain where needed.

Use `g.set_axis_labels` and `g.set_titles` for common labels and `g.axes_dict` for keyed access to individual panels. A `g.refline` can add shared references. Add one legend when all panels share the mapping. [Seaborn's structured grid guide](https://seaborn.pydata.org/tutorial/axis_grids.html) describes the mapping conventions.

> [!example] Example: Keeping an absent station on the page
> Stations North, Central, and South are scheduled for two visits. North reports $[2,5]$ and South reports $[3,4]$ at visits $1,2$. No Central records arrived. Show all three scheduled stations in order with a common reference at $4$ and a clear missing-panel message.

**Solution:** Define the layout from the expected stations. The received records alone cannot establish that Central was scheduled.

```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

d = pd.DataFrame({"station": ["North"]*2 + ["South"]*2,
                  "visit": [1, 2, 1, 2], "value": [2, 5, 3, 4]})
order = ["North", "Central", "South"]
count = d.groupby("station").size().reindex(order, fill_value=0)
g = sns.FacetGrid(d, col="station", col_order=order, height=2.6, aspect=1)
g.map_dataframe(sns.scatterplot, x="visit", y="value")
g.set(xlim=(.5, 2.5), ylim=(0, 6), xticks=[1, 2])
g.set_titles("{col_name}")
g.refline(y=4, color="gray")
for key, ax in g.axes_dict.items():
    if count[key] == 0:
        ax.text(.5, .45, "No records", ha="center", transform=ax.transAxes)
print(count.tolist())
plt.close(g.figure)
```

The counts `[2, 0, 2]` match the panel order. The middle panel remains empty of measurements. Its reference line is a comparison standard, independent of the records received. $\blacksquare$

## 19.3 Exercises

### Problem 19.3.1: Panel budget

> [!abstract] Problem Statement
> A study compares eight devices under three operating modes and two firmware versions. A report page can hold at most eight readable panels. Propose a page layout preserving all comparisons, explain which variable gets each role, and define consistency requirements across pages.

### Problem 19.3.2: Unobserved cells

> [!abstract] Problem Statement
> A design includes clinics A and B and shifts day, evening, and night. A never operates at night. B evening has three records with missing readings. B night has no records despite being scheduled. All other combinations have valid measurements. Create a coverage table and design panel treatments that distinguish all three absences without introducing false zeros.

### Problem 19.3.3: Scale audit

> [!abstract] Problem Statement
> Three regional distributions occupy ranges $[1,2]$, $[5,10]$, and $[100,200]$. The audience needs both absolute level and internal shape. Design coordinated panels for each task. Defend the decisions on scales, labels, numerical color domains, and shared reference values.

### Problem 19.3.4: Subset mappings

> [!abstract] Problem Statement
> A custom panel function sees groups in orders $[C,A]$, $[B,C]$, and $[A,B]$ across three facets. Implement a deterministic category-to-color and category-to-marker policy, with a single complete legend. Describe how to test that filtering away any one group cannot change the others' appearances.

---

# Skeleton Index

## 19.1 Input and interface conventions

### Long and wide tables

- Define long-form data and compare the roles of index and columns across wide-form plots.
- Explain how grain, repeated observations, categorical codes, and missing fields affect graphical interpretation.

### Choosing who owns the Figure

- Compare axes-level and figure-level functions, return values, supported roles, and size control.

**Example: Counting visible readings**

- A power table has seconds $[0,1,2]$ as its index and devices A and B as columns. A reports $[5,7,8]$ W and B reports $[3,\mathrm{missing},6]$ W. Create a long table, audit coverage by device, and draw observed points on an existing Axes.

### 19.1 Exercises

**Problem 19.1.1: Ambiguous rows**

- A table has columns `site`, `visit`, `trial`, `before`, and `after`. Each site has two visits and each visit three trials. Design a long representation for paired plotting, specify a uniqueness check, and explain exactly what would be lost by dropping trial identifiers before reshaping.

**Problem 19.1.2: Index recovery**

- A wide table has an unnamed index of elapsed times $[0,3,11]$ seconds and two columns of temperatures $[5,7,9]$ and $[6,8,12]$ °C. Give a wide plot and a corresponding long-form plot with correct horizontal spacing. Demonstrate the effect of discarding the index and describe an automated check for the error.

**Problem 19.1.3: Eligibility audit**

- Five records have coordinates $(1,2),(2,3),(3,\mathrm{NaN}),(4,5),(5,6)$ and group codes $[10,20,10,\mathrm{missing},30]$. Define eligible rows for an ungrouped and a grouped scatter plot. Design a third version that preserves observed coordinates with unknown groups. Explain how to keep numeric codes categorical.

**Problem 19.1.4: Ownership decision**

- A report needs one custom Figure with a scatter plot above a narrow time series and a separate grid of six distribution panels. Select interfaces for both outputs, state the returned objects, and outline how to add shared references and labels without depending on whichever Axes is currently active.

## 19.2 Semantic mappings

### Categorical and numerical roles

- Define a semantic mapping and explain type inference for color, style, and size.
- Distinguish data normalization from display ranges and interpret area, legend sampling, and redundant encodings.

### What a line represents

- Explain repeated-coordinate aggregation and distinguish groups, independent trajectories, and deliberately disconnected segments.
- Identify when ordering by position changes the meaning of a path.

**Example: An average can hide opposite trajectories**

- Two units in one group are measured on days $0,1,2$. A produces $[1,4,7]$ and B produces $[7,4,1]$ in the same units. Compare a group mean line with a plot of individual trajectories. Identify the question answered by each.

- Determine what information about individual units can be reconstructed from the mean curve alone.

### 19.2 Exercises

**Problem 19.2.1: Fixed semantics**

- An overview has groups A, B, C, D, loads from $0$ to $100$, and packet sizes from $1$ to $64$ KiB. A filtered view contains only B and D with loads $20$ to $30$. Design two charts that preserve category identity and numerical scale across views. Specify all mappings, normalization domains, and legends.

**Problem 19.2.2: Area reconstruction**

- A scatter plot maps values from $10$ through $50$ linearly to marker areas of $20$ through $180$ square points. Compute the displayed area for $30$ and the ratio of the largest to smallest circular marker radii. Explain what can and cannot be inferred about ratios of original values and propose an alternative if proportional area is required.

**Problem 19.2.3: Backtracking path**

- A robot visits $(0,0),(3,1),(1,2),(2,3)$ in that order, then loses tracking before appearing at $(6,1),(5,4)$. Implement an accurate relational graphic that preserves visit sequence and the observation gap. Explain which default behaviors could misrepresent the motion.

**Problem 19.2.4: Changing membership**

- On days $0,1,2$, unit U reports $[10,11,12]$, V reports $[100,101,\mathrm{missing}]$, and W reports $[\mathrm{missing},1,2]$. Compare available-unit means, complete-unit means, and observed trajectories. Specify the population represented by each and design a legend that does not imply a stable cohort.

## 19.3 Faceting

### A panel is a conditional view

- Define a facet, explain conditioning, and choose row, column, and wrapping arrangements.
- Specify scale and mapping controls and distinguish different causes of absent marks.

### Using a grid explicitly

- Compare figure-level defaults and custom grid mapping. Explain how to locate and edit a particular panel.

**Example: Keeping an absent station on the page**

- Stations North, Central, and South are scheduled for two visits. North reports $[2,5]$ and South reports $[3,4]$ at visits $1,2$. No Central records arrived. Show all three scheduled stations in order with a common reference at $4$ and a clear missing-panel message.

### 19.3 Exercises

**Problem 19.3.1: Panel budget**

- A study compares eight devices under three operating modes and two firmware versions. A report page can hold at most eight readable panels. Propose a page layout preserving all comparisons, explain which variable gets each role, and define consistency requirements across pages.

**Problem 19.3.2: Unobserved cells**

- A design includes clinics A and B and shifts day, evening, and night. A never operates at night. B evening has three records with missing readings. B night has no records despite being scheduled. All other combinations have valid measurements. Create a coverage table and design panel treatments that distinguish all three absences without introducing false zeros.

**Problem 19.3.3: Scale audit**

- Three regional distributions occupy ranges $[1,2]$, $[5,10]$, and $[100,200]$. The audience needs both absolute level and internal shape. Design coordinated panels for each task. Defend the decisions on scales, labels, numerical color domains, and shared reference values.

**Problem 19.3.4: Subset mappings**

- A custom panel function sees groups in orders $[C,A]$, $[B,C]$, and $[A,B]$ across three facets. Implement a deterministic category-to-color and category-to-marker policy, with a single complete legend. Describe how to test that filtering away any one group cannot change the others' appearances.
