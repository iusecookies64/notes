# 21.1 Joint and conditional relationships

You plot two measurements and see a strong upward trend. A colleague colors the points by site and sees a downward trend at every site. Which question does each plot answer?

*Code environment for this chapter — Matplotlib 3.11.2, Seaborn 0.13.2, pandas 3.1.0, NumPy 2.4.6. Each worked example runs independently.*

## Looking at more than one distribution

> [!abstract] Definition: Joint, marginal, and conditional distributions
> A joint distribution describes values of variables together. A marginal distribution describes selected variables after averaging over the others. A conditional distribution describes values within a specified condition.

A scatter plot preserves observed pairs. Its horizontal and vertical margins tell you which values occur frequently on each axis. The margins alone cannot reconstruct the pairing. Permute one column and the individual distributions stay the same, yet an association can disappear or change sign.

`sns.jointplot` combines a central bivariate display with marginal summaries. Use `JointGrid` when you need separate control of the joint and marginal layers. A scatter view makes sparse data legible. Hexagonal counts can be clearer for dense clouds, while contours depend on smoothing choices. Align limits and use a consistent population for margins and the center.

`sns.pairplot` shows several pairwise relationships and diagonal distributions. For $p$ variables the full grid contains $p^2$ panels. Restrict variables to meaningful quantities, omit duplicate triangles with `corner=True`, and avoid treating numeric identifiers as continuous measurements. `PairGrid` allows separate functions through `map_diag`, `map_lower`, and `map_upper`. The [Seaborn grid guide](https://seaborn.pydata.org/tutorial/axis_grids.html) shows how the grid maps subsets to panels.

## Fitted trends and residuals

For observations $(x_i,y_i)$, a straight-line fit chooses intercept $a$ and slope $b$ to minimize the sum of squared residuals. For nonconstant $x$, setting the two derivatives of the squared-error objective to zero gives

$$
\begin{aligned}
0 &= \sum_i(y_i-a-bx_i),\\
0 &= \sum_i x_i(y_i-a-bx_i),\\
a &= \bar y-b\bar x,\\
b &= \frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}.
\end{aligned}
$$

The denominator is positive, giving a unique least-squares line. Each residual $e_i=y_i-(a+bx_i)$ is a signed vertical deviation. A curved residual pattern suggests that a straight line missed structure. A widening fan suggests that the variation around the trend changes across the predictor range. Neither pattern identifies its own cause.

A point far from the predictor mean has leverage because its centered predictor value enters both sums for the slope. A high-leverage point can have a small residual and still strongly affect the fit. Compare fits with and without an influential point, investigate its origin, and report the sensitivity.

Use `sns.regplot` on a supplied Axes, `sns.lmplot` for grouped fits or facets, and `sns.residplot` for residuals against a predictor. The default regression band describes uncertainty in a fitted trend under its resampling assumptions. Individual future measurements need a different interval. See [Seaborn regression fits](https://seaborn.pydata.org/tutorial/regression.html).

> [!example] Example: Opposite trends across and within sites
> Site A has observations $(1,4),(2,3),(3,2)$ and site B has $(5,10),(6,9),(7,8)$. Compare the slope fitted to all records with each within-site slope. Explain how the three results can coexist.

**Solution:** The sites occupy different predictor ranges and have different response levels. Keep the same axes in both panels so the change of grouping is the only analytical difference.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

d = pd.DataFrame({"site": list("AAABBB"), "x": [1, 2, 3, 5, 6, 7],
                  "y": [4, 3, 2, 10, 9, 8]})
fig, axes = plt.subplots(1, 2, sharex=True, sharey=True,
                         figsize=(8.4, 3.8), layout="constrained")
sns.regplot(data=d, x="x", y="y", ci=None, color="#FACC15", ax=axes[0])
for site, color, marker in [("A", "#38BDF8", "o"), ("B", "#F87171", "s")]:
    part = d[d.site == site]
    sns.regplot(data=part, x="x", y="y", ci=None, color=color, marker=marker,
                label=site, ax=axes[1])
    print(site, part.x.cov(part.y) / part.x.var())
print("Pooled", d.x.cov(d.y) / d.x.var())
axes[1].legend(title="Site", loc="upper left")
for ax, title in zip(axes, ["Pooled fit", "Separate fits"]):
    ax.set(title=title, xlabel="Predictor", xlim=(.5, 7.5), ylim=(0, 12))
axes[0].set_ylabel("Response")
axes[1].set_ylabel("")
plt.close(fig)
```

> [!figure] Visualization: Pooled and site-specific trends
> ![[dmv-21-1.webp]]
> Follow the points within each site before comparing the two clusters. The fitted line through all observations combines the within-site trend with differences between sites.

Each site's slope is $-1$. The pooled numerator is $32$ and denominator $28$, so the pooled slope is $8/7$. B has higher average values on both axes. That between-site contrast outweighs the downward movement inside each site. Neither slope establishes what would happen if we intervened on the predictor. $\blacksquare$

## 21.1 Exercises

### Problem 21.1.1: Identical margins

> [!abstract] Problem Statement
> Build two tables using each integer from $1$ to $8$ exactly once in each column. Require identical marginal distributions but opposite fitted slopes. Compare the joint plots and prove why a report containing only marginal histograms could not detect the difference.

### Problem 21.1.2: Residual signatures

> [!abstract] Problem Statement
> For $x=-4,-3,\ldots,4$, consider responses $x^2$ and a second dataset with paired responses $2x+|x|$ and $2x-|x|$ at every predictor. Fit a straight line to each dataset. Derive and draw the residual patterns, then describe what each reveals about the mean or spread.

### Problem 21.1.3: Leverage audit

> [!abstract] Problem Statement
> The initial observations are $(0,0),(1,2),(2,4),(3,6)$. An additional point arrives at $(30,30)$. Quantify the change in fitted slope, intercept, and residual magnitudes. Explain why ranking observations by final absolute residual alone can obscure influence. Propose a transparent reporting policy.

### Problem 21.1.4: Conflicting populations

> [!abstract] Problem Statement
> Two groups occupy separate predictor ranges and both have positive within-group slopes. Construct a dataset with a negative pooled slope. Design a figure that discloses the lack of overlap and discuss which comparisons would require extrapolation. Explain why a causal interpretation is unsupported.

---

# 21.2 Dependence and missingness

A correlation heatmap can look authoritative even when its cells were calculated on different people. Which observations support each square?

## Linear and rank association

> [!abstract] Definition: Pearson and Spearman correlations
> Pearson correlation is the centered cross-product divided by the product of the centered Euclidean lengths. Spearman correlation applies Pearson correlation to ranks, ordinarily using average ranks for ties.

For paired observations with positive variation in each coordinate,

$$
r=\frac{\sum_i (x_i-\bar x)(y_i-\bar y)}
{\sqrt{\sum_i(x_i-\bar x)^2}\sqrt{\sum_i(y_i-\bar y)^2}}.
$$

This is the cosine of the angle between centered observation vectors, so its magnitude cannot exceed $1$. An exact increasing affine relationship gives $r=1$ and a decreasing one gives $r=-1$. If either vector is constant, the denominator vanishes and the correlation is undefined.

Spearman correlation preserves the ordering information in the data. A strictly increasing transformation preserves all ranks. A curved monotone relationship may therefore have perfect rank correlation without perfect Pearson correlation. Extreme numerical values can strongly influence Pearson correlation even when their ranks barely change. Conversely, symmetric curved dependence can yield correlations near zero under both methods. Always retain a way to inspect the original pairs.

Near-linear dependence among columns is called collinearity. A pairwise matrix can reveal closely related columns but can miss a feature that is a combination of several others. A large correlation may reflect shared units, a repeated derivation, time, group composition, or a common cause. An intervention requires evidence beyond a coefficient.

## A second matrix for the evidence

Let $M_{ij}$ be $1$ when record $i$ has a usable value for variable $j$ and $0$ otherwise. Then

$$
N_{jk}=\sum_i M_{ij}M_{ik},\qquad N=M^\top M.
$$

Each row contributes one exactly when it can support the pair. The diagonal gives marginal counts. Convert Boolean flags to an adequately wide integer type before matrix multiplication, or the result can retain Boolean semantics.

Pairwise deletion uses all complete rows for each pair separately. Complete-case deletion uses a common subset for every coefficient, which can shrink the sample substantially. Either policy can select a different population from the intended one when missingness depends on values or groups. Pairwise correlations need not form a positive semidefinite matrix because no single centered data matrix may produce all the entries.

Set a minimum count for display, inspect missingness by time and group, and distinguish undefined cells from correlations near zero. Use a diverging palette with fixed limits $[-1,1]$ centered at zero. Order rows and columns identically by domain or declared grouping. A heatmap's annotation array is matched positionally, so align any supporting counts first. See [Seaborn's heatmap reference](https://seaborn.pydata.org/generated/seaborn.heatmap.html).

> [!example] Example: A strong coefficient with little support
> Variables A, B, and C are observed on six rows. A is $[1,2,3,4,5,6]$, B is $[2,4,6,8,10,\mathrm{missing}]$, and C is $[6,5,\mathrm{missing},\mathrm{missing},\mathrm{missing},1]$. Compute pairwise counts and correlations. Display only coefficients supported by at least three observations.

**Solution:** The two variables with missing values overlap on fewer rows than either one does with A. Compute counts on the same cleaned table used for the coefficients.

```python
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

d = pd.DataFrame({"A": [1, 2, 3, 4, 5, 6],
                  "B": [2, 4, 6, 8, 10, np.nan],
                  "C": [6, 5, np.nan, np.nan, np.nan, 1]})
valid = d.notna().astype("int64")
n = valid.T @ valid
r = d.corr(method="pearson", min_periods=3)
fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
sns.heatmap(r, annot=True, vmin=-1, vmax=1, center=0, cmap="vlag",
            mask=r.isna(), ax=axes[0])
sns.heatmap(n, annot=True, fmt="d", vmin=0, cmap="Blues", ax=axes[1])
axes[0].set_title("Pearson correlation")
axes[1].set_title("Paired records")
print(n.to_numpy().tolist(), r.loc["B", "C"])
plt.close(fig)
```

The count rows are $[6,5,3]$, $[5,5,2]$, and $[3,2,3]$. A and B have correlation $1$, and A and C have correlation $-1$. The B–C cell is undefined under the minimum-count policy. A straight line through two distinct points would offer little evidence about the relationship on unseen rows. $\blacksquare$

## 21.2 Exercises

### Problem 21.2.1: Nonlinear associations

> [!abstract] Problem Statement
> Use $x=[1,2,3,4,5,6]$ with $y=x^3$ and separately use $x=[-3,-2,-1,0,1,2,3]$ with $y=x^2$. Compute Pearson and Spearman coefficients, draw both joint distributions, and explain what the coefficients omit. State how ties are handled.

### Problem 21.2.2: Inconsistent pairs

> [!abstract] Problem Statement
> Construct a six-row table of three variables with exactly two complete observations per variable pair and no complete triple. Require two pairwise correlations equal to $1$ and the third equal to $-1$. Show mathematically why the resulting matrix cannot be a correlation matrix from one common set of observations.

### Problem 21.2.3: Hidden collinearity

> [!abstract] Problem Statement
> Create two centered, mutually orthogonal nonconstant feature vectors with equal norm, then add a third feature equal to their sum. Derive the correlation matrix and determine its rank. Evaluate a feature-screening rule that removes a feature only when an absolute pairwise correlation exceeds $0.9$.

### Problem 21.2.4: Coverage shift

> [!abstract] Problem Statement
> A dataset has $200$ younger and $200$ older participants. A laboratory test is recorded for $180$ younger and $40$ older people. A second test is recorded for $150$ younger and $120$ older people. Establish bounds on pairwise sample sizes overall and by age group. Propose a coverage display and explain why the observed pairwise correlation may fail to represent all participants.

---

# 21.3 A disciplined EDA workflow

If you try many filters, summaries, and views, some apparent patterns will look unusually strong. How can you use those discoveries without overstating the evidence behind them?

## From coverage to explanation

Start with the population, observation key, time window, and prediction point. Validate uniqueness, units, missing codes, denominators, and join multiplicities. Compare record counts with the expected population and list every exclusion. If the data are intended for ML, establish the split strategy before using outcomes to guide exploratory choices. Keep test outcomes isolated from this process.

Inspect marginal distributions before comparing pairs. Quantify missingness, rare categories, repeated values, and extreme observations. Then inspect relationships with time, source, and group identifiers that may explain those distributions. Ask which rows survive each comparison.

> [!note] Exploratory finding
> A pattern discovered while searching the data is a candidate explanation. Its apparent strength on the search data reflects both the data and the choices made during exploration.

Use conditional views to compare like populations where possible. Investigate discrepancies between pooled and subgroup results before summarizing. Derived variables require special care. Two rates with a shared denominator can move together mechanically even when their numerators describe unrelated processes.

## Sensitivity and independent validation

Define a primary analysis and plausible alternatives. Record each alternative's rationale before inspecting its result. Compare complete cases with available cases, raw with transformed scales, means with medians, and individual observations with group summaries. These choices can change the quantity being estimated. Describe the change in meaning as carefully as the change in magnitude.

For large samples, use deterministic sampling for dense graphics and report the sampling method and group counts. A balanced display can reveal small groups while concealing their population prevalence. Recheck key numerical summaries on the complete eligible training population.

Record a finding with its scope, evidence, plausible alternative explanations, sensitivity results, and the independent evidence needed to evaluate it. Freeze analytical choices before a confirmatory comparison. Repeatedly checking the test set and revising decisions makes it part of development. Use a separate validation process for iteration and preserve the final evaluation for the frozen workflow.

> [!example] Example: An improvement that depends on traffic composition
> In training logs, week A has eight easy requests of $10$ ms each and two hard requests of $50$ ms each. Week B has two easy requests of $8$ ms each and eight hard requests of $45$ ms each. Compare observed weekly means and means under an equal mix of request types. State a defensible finding and a validation plan.

**Solution:** The actual average matters for experienced latency. A fixed mix asks a different question about performance at the same workload composition. Calculate both before explaining the discrepancy.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

d = pd.DataFrame({"week": ["A"]*10 + ["B"]*10,
                  "kind": ["easy"]*8 + ["hard"]*2 + ["easy"]*2 + ["hard"]*8,
                  "ms": [10]*8 + [50]*2 + [8]*2 + [45]*8})
means = d.groupby(["week", "kind"]).ms.mean().unstack()
report = pd.DataFrame({"observed": d.groupby("week").ms.mean(),
                       "equal mix": means.mean(axis=1, skipna=False)})
print(report)
plot = report.reset_index().melt(id_vars="week", var_name="population",
                                 value_name="ms")
fig, ax = plt.subplots()
sns.scatterplot(data=plot, x="week", y="ms", hue="population",
                style="population", s=90, ax=ax)
ax.set(xlabel="Week", ylabel="Mean latency (ms)")
plt.close(fig)
```

Observed means rise from $18$ to $37.6$ ms. Equal-mix means fall from $30$ to $26.5$ ms. Both request types became faster in the observed logs, yet the shift toward hard requests raised experienced latency. The equal mix is a declared comparison population. To evaluate stability, freeze the type definitions and weights, then repeat the analysis on later development weeks. Reserve a separate final period for a locked evaluation. $\blacksquare$

## 21.3 Exercises

### Problem 21.3.1: Trace a denominator

> [!abstract] Problem Statement
> A team reports that revenue per visit and purchases per visit are strongly correlated across sites. Specify a sequence of plots and numerical checks that distinguishes dependence between numerators from effects of shared exposure, low-traffic sites, and repeated observations. State the unresolved causal questions.

### Problem 21.3.2: Sampling sensitivity

> [!abstract] Problem Statement
> Training data contain $99000$ routine events and $1000$ rare events. A dashboard displays $2000$ sampled points. Compare uniform sampling, equal allocation by group, and a deliberately unequal design of your choice. State the expected visible group counts, what each display can establish, and which statistics must be verified outside the sample.

### Problem 21.3.3: Decision log

> [!abstract] Problem Statement
> An analyst tried twelve outcome transformations, six geographic groupings, and four outlier policies, retaining only the strongest trend. Write a recovery plan for a credible exploratory report and a later independent assessment. Specify how you would document the search, define the validation unit, and isolate the final test partition.

### Problem 21.3.4: Cumulative investigation

> [!abstract] Problem Statement
> Create a reproducible synthetic training table with two sources, at least three time periods, unequal source prevalence, one partially missing measurement, and a changing relationship between two numerical fields. Deliver a schema and coverage audit, marginal views, a conditional analysis, a sensitivity table, and a concise finding with competing explanations. Specify an independent validation design without using its outcomes.

---

# Skeleton Index

## 21.1 Joint and conditional relationships

### Looking at more than one distribution

- Define joint, marginal, and conditional distributions and determine what information each retains.
- Choose between a joint display, a pair plot, and a custom grid. Explain panel count, density, and population alignment.

### Fitted trends and residuals

- Derive the least-squares line and explain its uniqueness condition.
- Define residuals and leverage. Analyze curvature, changing variance, influential observations, and regression-band interpretation.

**Example: Opposite trends across and within sites**

- Site A has observations $(1,4),(2,3),(3,2)$ and site B has $(5,10),(6,9),(7,8)$. Compare the slope fitted to all records with each within-site slope. Explain how the three results can coexist.

- Distinguish the questions answered by the pooled fit and the two site-specific fits.

### 21.1 Exercises

**Problem 21.1.1: Identical margins**

- Build two tables using each integer from $1$ to $8$ exactly once in each column. Require identical marginal distributions but opposite fitted slopes. Compare the joint plots and prove why a report containing only marginal histograms could not detect the difference.

**Problem 21.1.2: Residual signatures**

- For $x=-4,-3,\ldots,4$, consider responses $x^2$ and a second dataset with paired responses $2x+|x|$ and $2x-|x|$ at every predictor. Fit a straight line to each dataset. Derive and draw the residual patterns, then describe what each reveals about the mean or spread.

**Problem 21.1.3: Leverage audit**

- The initial observations are $(0,0),(1,2),(2,4),(3,6)$. An additional point arrives at $(30,30)$. Quantify the change in fitted slope, intercept, and residual magnitudes. Explain why ranking observations by final absolute residual alone can obscure influence. Propose a transparent reporting policy.

**Problem 21.1.4: Conflicting populations**

- Two groups occupy separate predictor ranges and both have positive within-group slopes. Construct a dataset with a negative pooled slope. Design a figure that discloses the lack of overlap and discuss which comparisons would require extrapolation. Explain why a causal interpretation is unsupported.

## 21.2 Dependence and missingness

### Linear and rank association

- Define Pearson and Spearman correlations, derive the range restriction, and discuss ties, constants, transformations, and extreme values.
- Explain how dependence can escape a correlation matrix and distinguish association, collinearity, and causal claims.

### A second matrix for the evidence

- Derive a pairwise usable-count matrix and explain the required dtype.
- Compare pairwise and complete-case deletion, possible selection effects, and matrix consistency.
- Design correlation displays with explicit missingness, count thresholds, ordering, and scale.

**Example: A strong coefficient with little support**

- Variables A, B, and C are observed on six rows. A is $[1,2,3,4,5,6]$, B is $[2,4,6,8,10,\mathrm{missing}]$, and C is $[6,5,\mathrm{missing},\mathrm{missing},\mathrm{missing},1]$. Compute pairwise counts and correlations. Display only coefficients supported by at least three observations.

### 21.2 Exercises

**Problem 21.2.1: Nonlinear associations**

- Use $x=[1,2,3,4,5,6]$ with $y=x^3$ and separately use $x=[-3,-2,-1,0,1,2,3]$ with $y=x^2$. Compute Pearson and Spearman coefficients, draw both joint distributions, and explain what the coefficients omit. State how ties are handled.

**Problem 21.2.2: Inconsistent pairs**

- Construct a six-row table of three variables with exactly two complete observations per variable pair and no complete triple. Require two pairwise correlations equal to $1$ and the third equal to $-1$. Show mathematically why the resulting matrix cannot be a correlation matrix from one common set of observations.

**Problem 21.2.3: Hidden collinearity**

- Create two centered, mutually orthogonal nonconstant feature vectors with equal norm, then add a third feature equal to their sum. Derive the correlation matrix and determine its rank. Evaluate a feature-screening rule that removes a feature only when an absolute pairwise correlation exceeds $0.9$.

**Problem 21.2.4: Coverage shift**

- A dataset has $200$ younger and $200$ older participants. A laboratory test is recorded for $180$ younger and $40$ older people. A second test is recorded for $150$ younger and $120$ older people. Establish bounds on pairwise sample sizes overall and by age group. Propose a coverage display and explain why the observed pairwise correlation may fail to represent all participants.

## 21.3 A disciplined EDA workflow

### From coverage to explanation

- Plan an EDA sequence from identity and coverage through marginal, conditional, and multivariate exploration.
- Explain how shared denominators, join multiplicity, and population changes can generate apparent relationships.

### Sensitivity and independent validation

- Develop a sensitivity plan covering filters, transformations, grouping, and sampling. Distinguish changes in estimand from numerical instability.
- Specify a finding record and distinguish discovery, validation, and final evaluation.

**Example: An improvement that depends on traffic composition**

- In training logs, week A has eight easy requests of $10$ ms each and two hard requests of $50$ ms each. Week B has two easy requests of $8$ ms each and eight hard requests of $45$ ms each. Compare observed weekly means and means under an equal mix of request types. State a defensible finding and a validation plan.

### 21.3 Exercises

**Problem 21.3.1: Trace a denominator**

- A team reports that revenue per visit and purchases per visit are strongly correlated across sites. Specify a sequence of plots and numerical checks that distinguishes dependence between numerators from effects of shared exposure, low-traffic sites, and repeated observations. State the unresolved causal questions.

**Problem 21.3.2: Sampling sensitivity**

- Training data contain $99000$ routine events and $1000$ rare events. A dashboard displays $2000$ sampled points. Compare uniform sampling, equal allocation by group, and a deliberately unequal design of your choice. State the expected visible group counts, what each display can establish, and which statistics must be verified outside the sample.

**Problem 21.3.3: Decision log**

- An analyst tried twelve outcome transformations, six geographic groupings, and four outlier policies, retaining only the strongest trend. Write a recovery plan for a credible exploratory report and a later independent assessment. Specify how you would document the search, define the validation unit, and isolate the final test partition.

**Problem 21.3.4: Cumulative investigation**

- Create a reproducible synthetic training table with two sources, at least three time periods, unequal source prevalence, one partially missing measurement, and a changing relationship between two numerical fields. Deliver a schema and coverage audit, marginal views, a conditional analysis, a sensitivity table, and a concise finding with competing explanations. Specify an independent validation design without using its outcomes.
