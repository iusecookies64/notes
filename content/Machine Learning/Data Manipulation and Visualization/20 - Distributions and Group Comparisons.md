# 20.1 Comparing distributions

One group generates ten times as many requests as another. If its histogram is taller everywhere, have we learned anything about the probability of a slow request within that group?

*Code environment for this chapter — Matplotlib 3.11.2, Seaborn 0.13.2, pandas 3.1.0, NumPy 2.4.6. Each worked example runs independently.*

## Counts, mass, and density

Choose a common sequence of bin edges before comparing populations. In bin $j$ of width $h_j$, let $c_{gj}$ count observations from group $g$ and let $n_g$ be the number of observations in the group. Assume every observation falls within the chosen range.

| `histplot` statistic | Within-group height | Interpretation |
| --- | --- | --- |
| `count` | $c_{gj}$ | Number of observations |
| `frequency` | $c_{gj}/h_j$ | Observations per horizontal unit |
| `probability` | $c_{gj}/n_g$ | Fraction in this bin |
| `density` | $c_{gj}/(n_gh_j)$ | Probability per horizontal unit |

The area of a density bar equals its probability mass because its width cancels the denominator's $h_j$. With unequal widths, a taller bar may contain fewer observations. A density can exceed $1$ because it measures concentration per unit.

For a normalized histogram with `hue`, `common_norm=False` uses each group's denominator. With `common_norm=True` and unweighted observations spanning the full range, each group's contribution reflects its prevalence in the combined sample. `common_bins` controls bin alignment separately. To compare figures generated in different calls, supply the same explicit edges. Shifting edges can change apparent modes even if width stays fixed. For discrete values consider `discrete=True` or an explicit probability table. See [Seaborn histograms](https://seaborn.pydata.org/generated/seaborn.histplot.html).

## Cumulative curves and smoothing

> [!abstract] Definition: Empirical cumulative distribution function
> For $n$ observations $x_i$, the value at $t$ is
> $$
> \widehat F(t)=\frac1n\sum_{i=1}^{n}\mathbf1\{x_i\le t\}.
> $$

A jump counts every observation tied at that location. Read a threshold from `sns.ecdfplot` without choosing bins. The complementary curve gives the fraction strictly above the threshold. Use this distinction when a service target explicitly includes equality.

A kernel density estimate replaces each observation by a smooth distribution centered there. With bandwidth $h>0$ and a kernel $K$ of unit integral,

$$
\widehat f_h(t)=\frac1{nh}\sum_i K\left(\frac{t-x_i}{h}\right).
$$

Small bandwidths can follow sampling noise. Large bandwidths can merge distinct subgroups. In `sns.kdeplot`, `bw_adjust` scales a selected bandwidth. Applying the same multiplier to two groups does not ensure equal absolute bandwidths. A Gaussian kernel assigns mass outside bounded domains. `cut=0` and `clip=` restrict drawing, without correcting boundary bias. For small discrete counts or values concentrated at a bound, inspect observed frequencies or the ECDF. The [Seaborn distribution guide](https://seaborn.pydata.org/tutorial/distributions.html) discusses these choices.

> [!example] Example: When the largest bar answers the wrong question
> Route A reports delays $[1,1,2,2,2,2,3,3,3,3,4,8]$ ms. Route B reports $[1,6,7,9]$ ms. Compare counts in bins with edges $0,5,10$ ms against the fraction of requests completing within $5$ ms on each route.

**Solution:** Use counts to ask where work accumulates, then divide by each route's sample size to measure its own threshold performance. No observation equals the threshold here.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

d = pd.DataFrame({"route": ["A"]*12 + ["B"]*4,
                  "ms": [1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 8, 1, 6, 7, 9]})
colors = {"A": "#38BDF8", "B": "#FACC15"}
fig, axes = plt.subplots(1, 2, figsize=(9, 3.7), layout="constrained")
sns.histplot(data=d, x="ms", hue="route", bins=[0, 5, 10],
             palette=colors, multiple="dodge", alpha=.85, ax=axes[0])
sns.ecdfplot(data=d, x="ms", hue="route", palette=colors, lw=2.4,
             legend=False, ax=axes[1])
axes[0].set(title="Observed counts", ylabel="Requests", xticks=[0, 5, 10])
axes[1].set(title="Within each route", ylabel="Fraction completed")
for ax in axes:
    ax.set(xlim=(0, 10), xlabel="Delay (ms)")
    ax.axvline(5, ls=":", color="#F87171", lw=1.8)
print(d.assign(hit=d.ms <= 5).groupby("route").hit.mean().to_dict())
plt.close(fig)
```

> [!figure] Visualization: Request volume and completion fractions
> ![[dmv-20-1.webp]]
> At the dotted threshold, read each step height as the fraction of that route’s requests completed by then. The bars count requests, so a busier route can dominate the left panel.

A contributes $11$ fast requests and B contributes $1$. The cumulative fractions at $5$ ms are $11/12$ and $1/4$. The left panel shows volumes, while the right panel compares fractions at every observed delay. B's four observations give a coarse estimate of its future performance. $\blacksquare$

## 20.1 Exercises

### Problem 20.1.1: Bin-width reversal

> [!abstract] Problem Statement
> The intervals $[0,1)$, $[1,5)$, and $[5,15]$ contain $12,20,30$ observations respectively. Compute all four histogram statistics, identify the largest bar under each, and derive the total area under the frequency and density displays. Explain the appropriate choice for comparing concentration.

### Problem 20.1.2: Prevalence and shape

> [!abstract] Problem Statement
> Groups A and B have respective bin counts $[30,60,10]$ and $[4,4,12]$ over equal-width bins covering all observations. Derive the probability bars under shared and separate normalization. Identify which group contributes more observations to the last bin and which has higher within-group probability. Design a figure that communicates both claims.

### Problem 20.1.3: Threshold ties

> [!abstract] Problem Statement
> Two routes report $[2,3,3,3,7]$ and $[1,3,4,4,5]$ seconds. Construct both cumulative curves and calculate the proportions below, at, and above $3$ seconds. Determine how a target of strictly less than $3$ seconds compares with an inclusive target. Explain how to communicate the distinction on the graphic.

### Problem 20.1.4: Bounded observations

> [!abstract] Problem Statement
> A sample contains $40$ zeros, $20$ ones, and $40$ equally spaced values from $0.1$ to $0.9$. Compare a histogram, ECDF, and kernel estimates under three bandwidth settings. Identify which apparent features are consequences of smoothing or support restrictions. Design a presentation that preserves the exact probability at each endpoint.

---

# 20.2 Categorical comparisons

What does the width of a violin tell you about the number of measurements? You need to know how the graphic was normalized before reading sample size from its shape.

## Preserving observations

A strip plot assigns each group a categorical position. Its jitter offsets marks along that category axis to expose collisions. The offset has no measurement meaning. Keep the quantitative coordinate unaltered and avoid interpreting the width of random jitter as evidence of local density.

A swarm plot chooses positions to avoid marker overlaps. It is effective for small samples with ties. Space is finite. Large markers or dense samples can force points into the gutters, and the layout depends on rendering dimensions. Use smaller points, a different summary, or explicit frequency labels for large groups.

Choose an explicit `order` and, for nested groups, a `hue_order`. `dodge=True` separates subgroups. If two layers use different orders or dodge widths, observations may appear to belong to the wrong summary. Numeric category labels are normally positioned in equally spaced slots. With `native_scale=True`, recent Seaborn categorical functions can retain numerical or temporal spacing. See [Seaborn categorical plotting](https://seaborn.pydata.org/tutorial/categorical.html).

## A box summarizes order

> [!abstract] Definition: Box and whiskers
> A conventional box spans the first and third quartiles with a median line. At `whis=1.5`, candidate fences are $Q_1-1.5\,\mathrm{IQR}$ and $Q_3+1.5\,\mathrm{IQR}$. Whiskers normally end at the most extreme observed values inside these fences. More distant values are drawn as individual fliers.

A fence is a numerical cutoff. A whisker usually ends on an observation. Neither establishes that a flier is erroneous. Multiple tied quartiles can collapse a box into a line and a very small sample can make quartile interpolation influential. Including raw data beside the summary makes both issues visible.

A boxen plot adds nested intervals reaching progressively deeper into both tails. The choice of `k_depth` determines how many levels are estimated. Additional empirical quantiles are useful when there are enough observations near the extremes. A deep tail drawn from very few observations is unstable even when the graphic looks detailed.

## Reading a violin

A violin mirrors a kernel estimate around a category center. At a given measurement, width represents a scaled estimate of local density. The same bandwidth and boundary issues discussed in Section 20.1 apply. The [Seaborn violin interface](https://seaborn.pydata.org/generated/seaborn.violinplot.html) separates several controls.

| `density_norm` | Intended comparison |
| --- | --- |
| `"area"` | Comparable total area across violins within the normalization set |
| `"width"` | Equal maximum width for each violin |
| `"count"` | Width scaled by group observation count |

`common_norm` governs whether the normalizing comparison spans all violins or separate subsets. State the convention and give group counts explicitly. Inner quartiles, a compact box, or individual points provide empirical context for a smoothed shape. In tiny groups a raw display may be more informative than any kernel estimate.

> [!example] Example: A collapsed box and one slow request
> Queue P has observed waits $[2,2,2,2,10]$ seconds. Queue Q has $[1,2,3,4,5,6,7]$. Compare quartiles and show every request over its group's box without drawing any flier twice.

**Solution:** Keep the summary and observation layers on a common category order. Suppress the separate flier symbols because the raw layer already includes every observation.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

d = pd.DataFrame({"queue": ["P"]*5 + ["Q"]*7,
                  "wait": [2, 2, 2, 2, 10, 1, 2, 3, 4, 5, 6, 7]})
fig, ax = plt.subplots(figsize=(5, 4))
args = dict(data=d, x="queue", y="wait", order=["P", "Q"], ax=ax)
sns.boxplot(**args, showfliers=False, width=.5, color="#94A3B8")
sns.swarmplot(**args, color="#F87171", size=6)
ax.set(xlabel="Queue", ylabel="Wait (s)")
print(d.groupby("queue").wait.quantile([.25, .5, .75]).unstack())
plt.close(fig)
```

P has quartiles $2,2,2$ seconds. Q has $2.5,4,5.5$ seconds. P's collapsed box hides both the repeated observations at $2$ and the severity of the $10$-second wait when viewed without the raw layer. $\blacksquare$

## 20.2 Exercises

### Problem 20.2.1: Fence audit

> [!abstract] Problem Statement
> Two groups contain $[1,2,3,4,5,6,7,16]$ and $[2,2,2,2,2,2,3,4]$. Use linear quartile interpolation to compute boxes, fences, observed whisker endpoints, and fliers under the conventional rule. Explain how each display changes if the largest observation is duplicated.

### Problem 20.2.2: Unequal evidence

> [!abstract] Problem Statement
> One clinic has $9$ measurements and another has $900$. Their empirical distributions are similar. Compare area-, width-, and count-normalized violin designs. Specify which aspects can be fairly compared and propose a display that communicates the smaller sample's actual observations without overwhelming it with the larger sample.

### Problem 20.2.3: Nested groups

> [!abstract] Problem Statement
> A dataset contains machines M1, M2, M3 under two firmware versions. M2 lacks observations for the newer version. Create a reproducible synthetic dataset and overlay summaries and observations. Preserve all subgroup positions, label the absence, and devise a check that no observation appears over the wrong subgroup.

### Problem 20.2.4: Temporal spacing

> [!abstract] Problem Statement
> Measurements are available on study days $1,2,10,100$ with many tied values at each day. Compare equally spaced categorical slots with a numeric scale and a log-time position scale. Design a plot for comparing within-day distributions and another for judging how quickly they change. Discuss ties and available space.

---

# 20.3 Estimates and intervals

An error bar can describe the variation among people or the precision of a mean. Which one should shrink as you observe more independent people from the same population?

## The quantity being estimated

> [!abstract] Definition: Estimand and estimator
> The estimand is the population quantity a study seeks to describe. The estimator is the rule applied to observed data to estimate that quantity.

`sns.countplot` counts rows in categories. A row represents a person only when the data have one row per person. `sns.barplot`, `sns.pointplot`, and `sns.lineplot` can aggregate numerical responses using a supplied `estimator`. A mean of binary indicators estimates a fraction among the included records. A median describes the middle response. Neither accounts for unequal numbers of observations per person unless you address that in preparation.

A bar encodes distance from a baseline, usually zero. A point can focus attention on differences near a reference. A line emphasizes order and change. For unrelated categories use `linestyle="none"` on a point plot when connections could suggest a trend.

## Decoding error bars

For independent observations of common variance $\sigma^2$, the variance of the sample mean follows from variance addition.

$$
\begin{aligned}
\operatorname{Var}(\bar X)&=\frac1{n^2}\sum_{i=1}^n\operatorname{Var}(X_i)=\frac{\sigma^2}{n},\\
\widehat{\operatorname{SE}}(\bar X)&=\frac{s}{\sqrt n}.
\end{aligned}
$$

The observed sample standard deviation $s$ measures spread among observations. Its ratio to $\sqrt n$ estimates the sampling variability of the mean under these assumptions. Correlated repeated observations introduce covariance terms and change the calculation.

| Seaborn setting | Reading of the interval |
| --- | --- |
| `errorbar="sd"` | Estimate plus and minus one sample standard deviation |
| `errorbar="se"` | Estimate plus and minus one standard error of the mean |
| `errorbar=("pi", 90)` | Central $90\%$ of observed values by sample percentiles |
| `errorbar=("ci", 90)` | Central $90\%$ of bootstrap estimates |
| `errorbar=None` | No interval drawn |

For `sd` and `se` a tuple's numeric argument is a multiplier. For `pi` and `ci` it is an interval width in percent. Adding a standard error of the mean to a median generally lacks the intended interpretation. Symmetric intervals can extend beyond natural bounds. Consult the [Seaborn uncertainty guide](https://seaborn.pydata.org/tutorial/error_bars.html).

## The resampling unit

A nonparametric bootstrap repeatedly samples observed units with replacement, preserving the original sample size, and recomputes the estimator. A percentile confidence interval takes the chosen quantiles of these estimates. A confidence level describes the intended long-run coverage of the procedure under its assumptions. It does not describe the fraction of future observations inside the interval.

Use `seed` and `n_boot` to control a Seaborn bootstrap. Increasing the number of replicates reduces simulation noise. It cannot rescue a sample with too few independent units. For clustered observations, categorical estimators such as [`pointplot`](https://seaborn.pydata.org/generated/seaborn.pointplot.html) accept `units` for a multilevel bootstrap. The correct design depends on how the sample was collected.

When the estimand is a paired change, compute each person's change first and resample people. Resampling two conditions independently loses their pairing. Overlapping marginal intervals cannot, by themselves, decide the uncertainty of the difference.

> [!example] Example: The uncertainty of a paired change
> Five participants have before times $[10,20,30,40,50]$ and after times $[8,17,29,36,50]$ seconds. Estimate the mean reduction in time and display a $95\%$ percentile bootstrap interval with $5000$ resamples and seed $42$.

**Solution:** The independent records are participants. Subtract within each pair so different baseline speeds do not dominate the distribution of changes.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

d = pd.DataFrame({"before": [10, 20, 30, 40, 50],
                  "after": [8, 17, 29, 36, 50]})
d["reduction"] = d.before - d.after
d["group"] = "Paired change"
fig, ax = plt.subplots()
sns.pointplot(data=d, x="group", y="reduction", estimator="mean",
              errorbar=("ci", 95), n_boot=5000, seed=42,
              capsize=.15, linestyle="none", ax=ax)
ax.set(xlabel="", ylabel="Time saved (s)")
print(d.reduction.tolist(), d.reduction.mean())
print(ax.lines[1].get_ydata()[[0, -1]])
plt.close(fig)
```

The changes are $[2,3,1,4,0]$ seconds with mean $2$ seconds. The seeded interval $[0.8,3.2]$ seconds describes uncertainty in that mean under participant resampling. With five people, show the observed changes alongside the estimate and avoid broad claims about other populations. $\blacksquare$

## 20.3 Exercises

### Problem 20.3.1: Weighting choices

> [!abstract] Problem Statement
> Three users submit $1,2,7$ requests respectively with corresponding failure counts $1,0,1$. Compute the failure fraction for a uniformly selected request and the expected personal failure fraction for a uniformly selected user. Design a point plot for each and justify the resampling unit under a study that randomly sampled users.

### Problem 20.3.2: Interval diagnosis

> [!abstract] Problem Statement
> A report gives mean duration $12$ seconds, sample standard deviation $6$ seconds, and $36$ independent observations. Derive the endpoints for one standard deviation and two standard errors around the mean. State which additional data would be needed to compute empirical percentile and bootstrap intervals. Explain why the two reported intervals answer different questions.

### Problem 20.3.3: Paired evaluation

> [!abstract] Problem Statement
> Six devices have baseline readings $[3,8,11,20,24,40]$ and follow-up readings $[4,6,10,19,19,39]$. Estimate the median within-device reduction and construct a reproducible $90\%$ percentile bootstrap interval. Compare it with the difference of sample medians and explain how the estimands and data requirements differ.

### Problem 20.3.4: Dependent observations

> [!abstract] Problem Statement
> Twenty patients each contribute ten readings in a treatment week and ten in a control week. The target is the mean patient-level change in weekly average. Design a graphic and a resampling plan. Then revise both under informative missingness in which patients stop reporting after severe symptoms. Explain what the available data can no longer establish.

---

# Skeleton Index

## 20.1 Comparing distributions

### Counts, mass, and density

- Derive count, frequency, probability, and density heights. Explain how unequal widths affect comparison.
- Distinguish common bin edges from common normalization and analyze group prevalence and edge sensitivity.

### Cumulative curves and smoothing

- Define the ECDF and interpret threshold equality, complements, and ties.
- Derive the kernel estimate, explain bandwidth effects, and assess boundary and discreteness problems.

**Example: When the largest bar answers the wrong question**

- Route A reports delays $[1,1,2,2,2,2,3,3,3,3,4,8]$ ms. Route B reports $[1,6,7,9]$ ms. Compare counts in bins with edges $0,5,10$ ms against the fraction of requests completing within $5$ ms on each route.

- Explain how unequal traffic volumes affect comparisons in the two panels.

### 20.1 Exercises

**Problem 20.1.1: Bin-width reversal**

- The intervals $[0,1)$, $[1,5)$, and $[5,15]$ contain $12,20,30$ observations respectively. Compute all four histogram statistics, identify the largest bar under each, and derive the total area under the frequency and density displays. Explain the appropriate choice for comparing concentration.

**Problem 20.1.2: Prevalence and shape**

- Groups A and B have respective bin counts $[30,60,10]$ and $[4,4,12]$ over equal-width bins covering all observations. Derive the probability bars under shared and separate normalization. Identify which group contributes more observations to the last bin and which has higher within-group probability. Design a figure that communicates both claims.

**Problem 20.1.3: Threshold ties**

- Two routes report $[2,3,3,3,7]$ and $[1,3,4,4,5]$ seconds. Construct both cumulative curves and calculate the proportions below, at, and above $3$ seconds. Determine how a target of strictly less than $3$ seconds compares with an inclusive target. Explain how to communicate the distinction on the graphic.

**Problem 20.1.4: Bounded observations**

- A sample contains $40$ zeros, $20$ ones, and $40$ equally spaced values from $0.1$ to $0.9$. Compare a histogram, ECDF, and kernel estimates under three bandwidth settings. Identify which apparent features are consequences of smoothing or support restrictions. Design a presentation that preserves the exact probability at each endpoint.

## 20.2 Categorical comparisons

### Preserving observations

- Compare strip and swarm placement, interpretation of jitter, and collision limits.
- Explain categorical positions, native scales, nested groups, and alignment of overlays.

### A box summarizes order

- Define the box, fences, whiskers, and fliers and explain what ties or small samples can conceal.
- Compare box and boxen plots in terms of tail detail and data requirements.

### Reading a violin

- Explain violin width, common normalization, bandwidth, support, and inner marks. Specify how to communicate unequal counts.

**Example: A collapsed box and one slow request**

- Queue P has observed waits $[2,2,2,2,10]$ seconds. Queue Q has $[1,2,3,4,5,6,7]$. Compare quartiles and show every request over its group's box without drawing any flier twice.

### 20.2 Exercises

**Problem 20.2.1: Fence audit**

- Two groups contain $[1,2,3,4,5,6,7,16]$ and $[2,2,2,2,2,2,3,4]$. Use linear quartile interpolation to compute boxes, fences, observed whisker endpoints, and fliers under the conventional rule. Explain how each display changes if the largest observation is duplicated.

**Problem 20.2.2: Unequal evidence**

- One clinic has $9$ measurements and another has $900$. Their empirical distributions are similar. Compare area-, width-, and count-normalized violin designs. Specify which aspects can be fairly compared and propose a display that communicates the smaller sample's actual observations without overwhelming it with the larger sample.

**Problem 20.2.3: Nested groups**

- A dataset contains machines M1, M2, M3 under two firmware versions. M2 lacks observations for the newer version. Create a reproducible synthetic dataset and overlay summaries and observations. Preserve all subgroup positions, label the absence, and devise a check that no observation appears over the wrong subgroup.

**Problem 20.2.4: Temporal spacing**

- Measurements are available on study days $1,2,10,100$ with many tied values at each day. Compare equally spaced categorical slots with a numeric scale and a log-time position scale. Design a plot for comparing within-day distributions and another for judging how quickly they change. Discuss ties and available space.

## 20.3 Estimates and intervals

### The quantity being estimated

- Distinguish an estimand from an estimator and choose a statistic for counts, fractions, and central tendencies.
- Compare bars, points, and lines in terms of baseline, order, and the implied comparison.

### Decoding error bars

- Derive the standard error of the mean under explicit assumptions and explain the impact of dependence.
- Interpret Seaborn's interval families and their parameters. Explain the limitations of symmetric intervals and estimator mismatch.

### The resampling unit

- Explain the percentile bootstrap, its coverage interpretation, reproducibility controls, and limits.
- Choose resampling units for repeated and paired data and critique differences inferred from separate intervals.

**Example: The uncertainty of a paired change**

- Five participants have before times $[10,20,30,40,50]$ and after times $[8,17,29,36,50]$ seconds. Estimate the mean reduction in time and display a $95\%$ percentile bootstrap interval with $5000$ resamples and seed $42$.

### 20.3 Exercises

**Problem 20.3.1: Weighting choices**

- Three users submit $1,2,7$ requests respectively with corresponding failure counts $1,0,1$. Compute the failure fraction for a uniformly selected request and the expected personal failure fraction for a uniformly selected user. Design a point plot for each and justify the resampling unit under a study that randomly sampled users.

**Problem 20.3.2: Interval diagnosis**

- A report gives mean duration $12$ seconds, sample standard deviation $6$ seconds, and $36$ independent observations. Derive the endpoints for one standard deviation and two standard errors around the mean. State which additional data would be needed to compute empirical percentile and bootstrap intervals. Explain why the two reported intervals answer different questions.

**Problem 20.3.3: Paired evaluation**

- Six devices have baseline readings $[3,8,11,20,24,40]$ and follow-up readings $[4,6,10,19,19,39]$. Estimate the median within-device reduction and construct a reproducible $90\%$ percentile bootstrap interval. Compare it with the difference of sample medians and explain how the estimands and data requirements differ.

**Problem 20.3.4: Dependent observations**

- Twenty patients each contribute ten readings in a treatment week and ten in a control week. The target is the mean patient-level change in weekly average. Design a graphic and a resampling plan. Then revise both under informative missingness in which patients stop reporting after severe symptoms. Explain what the available data can no longer establish.
