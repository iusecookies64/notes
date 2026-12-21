# Data Manipulation and Visualization

**Proposed curriculum · 32 chapters · 96 sections · 8 libraries**

This book is for a developer who can already build applications, work with relational databases, and follow undergraduate mathematics. We start with the first principles of working with data in Python. We assume familiarity with functions, objects, iterators, SQL joins, vectors, matrices, and elementary probability. We revisit the mathematics where a definition changes how you compute or interpret a result.

By the end, you should be able to take unfamiliar data from storage to a defensible analysis, explain what each transformation does to the observations, and produce figures and feature tables that someone else can reproduce.

## Reading map

| Part | Chapters | Main tools | What you should be able to do |
| --- | --- | --- | --- |
| I. Numerical arrays | 1–5 | NumPy | Reason about shape, memory, numerical accuracy, and vectorized computation. |
| II. Tabular data | 6–13 | pandas | Build a trustworthy table from messy, related, time-dependent records. |
| III. Visual reasoning | 14–18 | Matplotlib | Choose a visual representation and control every part of the resulting figure. |
| IV. Statistical graphics | 19–21 | Seaborn | Explain how a plot estimates, summarizes, and compares quantities. |
| V. Interactive graphics | 22–23 | Plotly | Design exploration that works in a browser and survives sharing. |
| VI. Columnar storage | 24–25 | PyArrow | Design schemas and files that support efficient, reliable reads. |
| VII. Expression-based data processing | 26–28 | Polars | Write composable transformations and reason about their execution plans. |
| VIII. Analytical SQL | 29–31 | DuckDB | Analyze files and in-memory tables with SQL under real resource constraints. |
| IX. Integrated analysis | 32 | All eight as appropriate | Deliver an auditable analysis and a feature dataset suitable for ML. |

The first two parts establish a vocabulary for computation and observation. The next three teach how to see and communicate what the data says. Storage comes before Polars and DuckDB so that you can connect a query plan to the bytes it actually reads. The final chapter brings the material together without requiring every tool in one workflow.

## How the chapters will be written

- **Each numbered section is a teaching unit.** It opens with a question, develops the mental model, explains relevant operations and their limitations, and closes with its own exercise set. Smaller subheadings organize the exposition within a section.
- **Worked examples appear where they teach a decision.** Chapter authors will design original examples, supply all data or reproducible generation steps, and explain the code, expected result, and reasoning. Figures belong beside their interpretation.
- **Every section ends in unsolved problems.** Authors will design enough distinct problems to cover the section's skills and meaningful failure cases. The target is four to six per section, with more when the material warrants it. Each set progresses from nontrivial application to a challenge that combines ideas. Vary construction, diagnosis, interpretation, justification, and trade-off analysis across the book. Omit hints, solutions, answer keys, and repetitive syntax drills.
- **The material is cumulative.** Problems may use earlier sections. State all inputs, constraints, and deliverables. Keep challenge problems solvable from the book up to that point. Later chapters should reuse established concepts and concentrate on how the new library changes the reasoning.
- **Each chapter is a self-contained Obsidian note.** Use numbered top-level sections, worked-example callouts with explained solutions, and a final Skeleton Index in reading order. Repeat complete example and exercise statements in the index without revealing answers. The curriculum itself is a planning document.
- **Technical claims and code must be reproducible.** Record the library versions used, cite the relevant official documentation near version-sensitive behavior, and run the examples. Use fixed seeds where randomness matters. Make data size, ordering, units, and missing-value conventions explicit.

---

# Part I. Numerical arrays with NumPy

## Chapter 1. Thinking in arrays

Learn to describe a numerical dataset precisely enough to predict the shape, type, and size of the result before running code.

- **1.1 From Python collections to arrays.** Homogeneous storage, scalar values, vectors, matrices, higher-dimensional arrays, and the meaning of an axis. Read `ndim`, `shape`, `size`, `itemsize`, and `nbytes`. Establish consistent conventions for observations, features, and batches.
- **1.2 Constructing arrays.** Use `array`, `asarray`, `zeros`, `ones`, `full`, `empty`, and their shape-preserving variants. Compare `arange` and `linspace`, endpoint conventions, grid construction, and the risks of uninitialized storage.
- **1.3 Dtypes and numerical representation.** Signed and unsigned integers, floating-point precision, Booleans, strings, and object arrays. Understand inference, promotion, explicit casting, overflow, rounding, and the distinction between payload size and total memory use.

## Chapter 2. Indexing, shape, and memory

Understand when a selection shares storage and how a change of shape affects the meaning of the data.

- **2.1 Basic indexing and slicing.** Select along multiple axes, use negative steps, ellipses, and inserted axes, and distinguish scalar extraction from dimension-preserving selection. Trace how mutations propagate through aliases and slices.
- **2.2 Advanced indexing.** Build Boolean masks and integer index arrays. Distinguish paired coordinates from Cartesian selections, predict output shape, and handle assignment through masks, chained selections, and repeated indices.
- **2.3 Reshaping and layout.** Connect strides and memory order to `reshape`, `ravel`, `flatten`, transpose, axis movement, stacking, concatenation, and splitting. Diagnose accidental copies using the [NumPy guide to copies and views](https://numpy.org/doc/stable/user/basics.copies.html).

## Chapter 3. Vectorized computation

Translate a mathematical operation into array operations while keeping intermediate memory use visible.

- **3.1 Universal functions.** Elementwise arithmetic, comparisons, logical operators, operator precedence, conditional selection, clipping, and masked computation. Explain the roles of `out` and `where` and distinguish compiled operations from Python callbacks.
- **3.2 Broadcasting.** Derive compatibility rules from aligned dimensions. Place singleton axes deliberately, predict result shapes, and distinguish broadcasting from physical repetition. Estimate the size of intermediate results.
- **3.3 Reducing and accumulating.** Reduce over one or several axes, preserve dimensions with `keepdims`, and distinguish reductions from cumulative operations and differences. Reason about empty selections, accumulator precision, and the meaning of a reduced axis.

## Chapter 4. Describing and locating data

Connect each statistical summary to the observations it represents and the numerical choices behind it.

- **4.1 Descriptive statistics.** Means, weighted means, medians, quantiles, variance, standard deviation, and robust measures of spread. Compare sample and population conventions, quantile methods, and the effect of extreme observations.
- **4.2 Invalid values and numerical reliability.** Distinguish missing, infinite, and invalid results. Use finite masks, NaN-aware reductions, and floating-point error handling. Choose meaningful absolute and relative tolerances, especially near zero.
- **4.3 Ordering, searching, and counting.** Sorting and stability, indirect sorting, extrema and their locations, partial selection, tie policies, binary search, bin boundaries, unique values, frequencies, and inverse mappings.

## Chapter 5. Numerical workflows for machine learning

Learn to carry an array computation from a mathematical description to a reproducible and measured implementation.

- **5.1 Linear algebra in array notation.** Elementwise products, inner and outer products, matrix multiplication, batched multiplication, norms, and tensor contractions with `einsum`. Connect centering, scaling, covariance, and correlation to axis conventions.
- **5.2 Randomness and sampling.** Generators, seeds, distributions, sampling with and without replacement, probabilities, permutations, independent streams, and synchronized shuffling of related arrays. Describe the limits of reproducibility.
- **5.3 Measuring and scaling array code.** Benchmark representative workloads, separate allocation from computation, estimate peak memory, and compare vectorization with chunking. Cover binary array storage, memory mapping, and numerical equivalence checks.

---

# Part II. Tabular data with pandas

## Chapter 6. What a row represents

Establish the unit of observation and learn what labels add to the positional model of NumPy.

- **6.1 Series, DataFrames, and indexes.** Construct labeled data from records, mappings, and arrays. Define the row grain, candidate keys, column roles, units, and expected uniqueness. Inspect shape, types, samples, memory use, and summary statistics.
- **6.2 Selecting and assigning.** Contrast labels and positions with `loc`, `iloc`, `at`, and `iat`. Explain slice boundaries, duplicate labels, mask alignment, safe assignment, and the implications of [pandas Copy-on-Write](https://pandas.pydata.org/docs/user_guide/migration.html).
- **6.3 Alignment and index design.** Trace label alignment through arithmetic and assignment. Work with `reindex`, `align`, sorting, resetting and setting an index, hierarchical indexes, and deliberate conversion to positional NumPy arrays.

## Chapter 7. Ingestion and schema design

Make parsing decisions explicit before an inferred type changes the meaning of a field.

- **7.1 Reading delimited data.** Delimiters, quoting, encodings, headers, comments, decimal conventions, column selection, malformed records, missing markers, explicit dtypes, and chunked input. Distinguish a successful parse from a valid import.
- **7.2 Structured and relational sources.** Read records, line-delimited JSON, nested objects, spreadsheets, and SQL query results. Normalize nested fields while retaining parent identity and source provenance. Introduce routine Parquet reads and writes.
- **7.3 Schema checks and round trips.** Choose nullable integers, Booleans, strings, categoricals, and temporal types. Verify required columns, key uniqueness, ranges, allowed values, and preservation of types and indexes after export and reload.

## Chapter 8. Cleaning imperfect observations

Treat every correction as a decision that changes what can be inferred from the data.

- **8.1 Missingness.** Compare `None`, `NaN`, `NaT`, and `pd.NA`. Explore null detection, three-valued logic, propagation, and reduction defaults. Profile missingness across groups and distinguish absent measurements from structural absence.
- **8.2 Repairing values.** Normalize text, whitespace, Unicode, and case. Extract patterns with string methods and regular expressions. Parse numeric fields and units, audit coercion failures, standardize categories, and retain evidence of rejected values.
- **8.3 Duplicates, anomalies, and imputation.** Separate duplicate records from repeated observations. Define deterministic conflict resolution, examine outliers, and compare removal, filling, interpolation, and flagging. Quantify the impact on coverage and distributions.

## Chapter 9. Transformations and feature construction

Write transformations whose inputs, outputs, and assumptions are easy to inspect.

- **9.1 Column expressions.** Arithmetic, comparisons, compound filtering, conditional replacement, mapping, renaming, and creating dependent columns with `assign`. Handle missing conditions, zero denominators, and unit conversions explicitly.
- **9.2 Encoding and scaling.** Ordered and unordered categories, indicator columns, equal-width and quantile bins, normalization, standardization, and robust scaling. Preserve learned parameters and define behavior for unseen categories, ties, and constant columns.
- **9.3 Composable pipelines.** Organize transformations with functions, method chains, and `pipe`. Compare vectorized methods, `map`, `apply`, and iteration. Isolate side effects, test intermediate invariants, and locate expensive Python-level operations.

## Chapter 10. Grouping and aggregation

Learn to state exactly which observations contribute to each reported number.

- **10.1 Forming groups.** Split–apply–combine, multiple keys, missing keys, unobserved categories, ordering, and index placement. Distinguish row counts, nonmissing counts, and distinct counts.
- **10.2 Summarizing groups.** Named aggregation, multiple metrics, conditional counts, shares, weighted summaries, and rates. Reason about denominators, unequal group sizes, pooled estimates, and reversals between aggregate and subgroup trends.
- **10.3 Retaining row detail.** Contrast `agg`, `transform`, `filter`, and `apply`. Compute within-group ranks, cumulative quantities, relative values, and top selections. Resolve ties and verify whether row count and order should change.

## Chapter 11. Joining and reshaping tables

Predict the shape of a combined table and verify that the combination preserves the intended observations.

- **11.1 Combining records.** Concatenate rows or columns, reconcile schemas and indexes, retain source identifiers, and distinguish appending observations from joining attributes. Explain the cost of repeated concatenation.
- **11.2 Join correctness.** Inner, outer, left, right, and cross joins. Predict multiplicities under one-to-one, one-to-many, and many-to-many relationships. Audit unmatched keys, null-key behavior, collisions, and accidental duplication with `validate` and `indicator`.
- **11.3 Changing table shape.** Tidy data, long and wide forms, `melt`, `pivot`, `pivot_table`, `stack`, `unstack`, cross-tabulation, and `explode`. Determine when reshaping is reversible and when aggregation loses information.

## Chapter 12. Time, order, and windows

Distinguish the time an event occurs from the time its information becomes available.

- **12.1 Representing time.** Parse timestamps, durations, and periods. Handle ambiguous formats, time zones, localization, conversion, daylight-saving transitions, calendar offsets, and chronological ordering.
- **12.2 Sampling and aligning timelines.** Contrast frequency conversion and resampling. Specify interval boundaries, labels, origins, and missing periods. Use time-aware joins with explicit direction, tolerance, grouping, and exact-match policies.
- **12.3 Historical features.** Lags, differences, percentage changes, rolling, expanding, and exponentially weighted windows. Compare row-count and time-based windows. Reason about minimum observations, equal timestamps, group boundaries, and future information.

## Chapter 13. Preparing reliable data for ML

Turn exploratory transformations into a repeatable process with a clear boundary between training data and future observations.

- **13.1 Defining the learning table.** Identify the prediction unit, row key, target, prediction time, observation window, and outcome horizon. Separate event time from availability time and trace how selection and joins affect eligibility.
- **13.2 Splitting and fitting transformations.** Choose random, group-aware, or chronological splits. Prevent overlap and leakage. Fit imputation, scaling, binning, and category mappings on training data and apply them consistently to later partitions.
- **13.3 Validating the output.** Check row identity, feature order, dtypes, finite values, label alignment, partition independence, and reproducibility. Use pandas testing utilities and track row counts, discarded records, and memory consumption at each stage.

---

# Part III. Visual reasoning with Matplotlib

## Chapter 14. Designing a truthful graphic

Decide what the reader should be able to compare before choosing a plotting function.

- **14.1 From analytical question to visual task.** Identify the audience, comparison, unit of observation, variable types, reference population, and quantity of interest. Match distribution, ranking, relationship, composition, and change over time to appropriate graphic forms.
- **14.2 Visual encoding and perception.** Marks and channels, position, length, angle, area, color, shape, and opacity. Explain which comparisons require a shared scale, how ordering changes readability, and when small multiples help.
- **14.3 Visual integrity.** Baselines, truncated axes, aspect ratios, linear and logarithmic scales, dual axes, aggregation, and hidden denominators. Choose sequential, diverging, and qualitative palettes with accessible contrast and redundant cues.

## Chapter 15. The Matplotlib object model

Learn where each visual element lives so that a figure can be modified predictably after it has been drawn.

- **15.1 Figures and axes.** Create figures and subplot grids, distinguish an Axes from an Axis, and relate the pyplot interface to explicit object methods. Understand the [Artist hierarchy](https://matplotlib.org/stable/users/explain/artists/index.html), returned handles, rendering, and figure lifetime.
- **15.2 Coordinates and scales.** Work in data, axes, figure, and display coordinates. Control limits, margins, aspect ratios, inverted axes, scale transforms, tick locators and formatters, dates, and physical units.
- **15.3 Styling and annotation.** Customize lines, markers, patches, text, legends, spines, grids, and drawing order. Use annotation coordinates and arrows, reference lines, local style contexts, and shared plotting defaults without leaking state.

## Chapter 16. Building the main families of plots

Understand the data preparation behind each mark and what a reader can safely infer from it.

- **16.1 Comparisons and change.** Line, step, bar, grouped bar, stacked bar, dot, and area plots. Handle ordering, irregular time intervals, gaps, categorical baselines, absolute quantities, and proportions.
- **16.2 Distributions.** Construct histograms with explicit edges, widths, weights, and normalization. Compare counts, probability mass, and density. Build empirical cumulative distributions, box plots, and violin plots and interpret their components.
- **16.3 Relationships and matrices.** Scatter plots, marker area, transparency, overplotting, hexagonal binning, two-dimensional histograms, and heatmaps. Control matrix orientation, cell boundaries, color normalization, and colorbars.

## Chapter 17. Comparing panels and showing uncertainty

Design a multi-panel figure whose panels support the comparisons suggested by their layout.

- **17.1 Figure composition.** Use subplot grids, shared axes, `GridSpec`, subplot mosaics, insets, and constrained layout. Plan panel order, relative sizes, shared labels, and legends according to the comparison.
- **17.2 Comparable scales.** Coordinate category orders, axis limits, bins, reference values, color scales, and missing groups across panels. Explain the trade-off between exposing local detail and preserving cross-panel comparisons.
- **17.3 Uncertainty graphics.** Draw symmetric and asymmetric error bars, interval bands, ranges, and individual observations. Distinguish variation in the data from uncertainty in a summary. Communicate the interval definition, sample size, and gaps in coverage.

## Chapter 18. Reusable, publication-quality figures

Build figures that remain legible and reproducible outside the notebook where they were created.

- **18.1 Plotting functions as interfaces.** Accept an Axes, isolate preparation from rendering, return useful handles, and handle empty subsets, missing categories, and extreme ranges. Keep appearance consistent across repeated calls.
- **18.2 Typography and export.** Plan physical size, text hierarchy, mathematical labels, resolution, raster and vector output, transparency, bounding boxes, and font compatibility. Choose export settings for notes, reports, and screens.
- **18.3 Editing and critique.** Audit the main comparison, chart title, units, annotations, caption, accessible description, and data provenance. Diagnose clutter, clipping, misleading emphasis, and ambiguity. Decide what detail belongs in a companion table.

---

# Part IV. Statistical graphics with Seaborn

## Chapter 19. Mapping variables to graphics

Move from controlling individual artists to declaring how the variables in a table should determine the figure.

- **19.1 Input and interface conventions.** Interpret long-form and wide-form inputs, variable roles, index handling, inferred types, and missing observations. Compare axes-level and figure-level functions and their interaction with Matplotlib.
- **19.2 Semantic mappings.** Encode groups and quantities with hue, style, and size. Control category order, palettes, normalization, legends, and redundant encodings. Distinguish individual trajectories from summaries of repeated measurements.
- **19.3 Faceting.** Split data into comparable panels using rows, columns, and wrapping. Work with `FacetGrid` and figure-level interfaces. Maintain consistent mappings across subsets and make absent combinations visible.

## Chapter 20. Distributions and group comparisons

Learn how the choices behind a statistical graphic can change the apparent shape or strength of a pattern.

- **20.1 Comparing distributions.** Histograms, empirical cumulative curves, and kernel density estimates. Study bin alignment, bandwidth, boundary bias, common normalization, group prevalence, and discrete or bounded variables.
- **20.2 Categorical comparisons.** Compare strip, swarm, box, boxen, and violin plots. Interpret quartiles, whiskers, tails, density normalization, ties, and unequal sample sizes. Decide when raw observations should accompany a summary.
- **20.3 Estimates and intervals.** Specify estimators for bar, point, and line plots. Distinguish counts, proportions, means, and medians. Interpret standard deviation, standard error, percentile intervals, and bootstrap confidence intervals using the [Seaborn uncertainty guide](https://seaborn.pydata.org/tutorial/error_bars.html). Identify the appropriate resampling unit.

## Chapter 21. Multivariate exploratory analysis

Build an exploratory argument that survives checks for alternative explanations.

- **21.1 Joint and conditional relationships.** Scatter plots, fitted trends, residual plots, joint distributions, marginal distributions, and pair grids. Compare pooled and conditional patterns and discuss nonlinear structure, leverage, and changing variance.
- **21.2 Dependence and missingness.** Compare Pearson and rank correlation, inspect pairwise sample sizes, and construct annotated heatmaps. Consider missing-data patterns, collinearity, matrix ordering, and the limitations of interpreting correlation as causation.
- **21.3 A disciplined EDA workflow.** Move from schema and coverage to univariate, conditional, and multivariate analysis. Check sensitivity to filtering, transformations, grouping, and sampling. Separate exploratory findings from claims requiring independent validation and keep the test partition protected.

---

# Part V. Interactive graphics with Plotly

## Chapter 22. Building interactive figures

Decide which comparisons should be visible immediately and which details the reader can discover on demand.

- **22.1 Plotly Express.** Map tidy tables into traces, facets, colors, symbols, and sizes. Specify category orders, labels, hover fields, and continuous scales. Inspect how grouping determines the number and order of traces.
- **22.2 Graph Objects.** Read the [Plotly figure structure](https://plotly.com/python/figure-structure/). Construct and update traces, layout, axes, annotations, shapes, templates, and subplots. Decide when to extend an Express figure and when to build one directly.
- **22.3 Interaction design.** Design hover templates, custom data, unified hover, legend toggles, zoom, selection, and range controls. Preserve identity and units through filtering. Make the default view intelligible without interaction.

## Chapter 23. Sharing and scaling interactive analysis

Use your web development background to reason about browser state, payload size, rendering cost, and what a shared file reveals.

- **23.1 Controls and state.** Construct dropdowns, buttons, sliders, and trace visibility rules. Distinguish updates to data and layout, coordinate multiple controls, and identify interactions that require a callback or external application.
- **23.2 Large datasets in the browser.** Measure serialized size and trace count. Compare SVG and WebGL rendering, sampling, aggregation, binning, and downsampling. Assess what happens to rare observations, extremes, and selection accuracy.
- **23.3 Delivery and disclosure.** Export standalone and externally dependent HTML, embed figures in a web page, and provide static fallbacks. Audit embedded data, hover fields, and hidden traces before sharing. Plan responsive sizing, keyboard access, and a text or table alternative.

---

# Part VI. Columnar storage with PyArrow

## Chapter 24. The Arrow memory model

Understand what is shared or copied when numerical and tabular data moves between libraries.

- **24.1 Physical representation.** Compare row-oriented and column-oriented access. Examine typed buffers, validity bitmaps, variable-length offsets, dictionary encoding, and the distinction between nulls and floating-point NaNs.
- **24.2 Logical structure.** Construct arrays, chunked arrays, record batches, tables, and schemas. Specify field nullability, metadata, timestamps, decimals, lists, and structs. Separate a logical schema from the physical chunks holding its values.
- **24.3 Interchange and computation.** Convert between NumPy, pandas, and Arrow. Explain when zero-copy conversion is possible and when conversion allocates. Use compute kernels for selection, filtering, and casting. Check preservation of nulls, indexes, and temporal precision.

## Chapter 25. Parquet and dataset design

Connect file layout decisions to the cost and correctness of future reads.

- **25.1 Inside a Parquet file.** Distinguish Arrow memory, Arrow IPC, and Parquet storage. Study row groups, column chunks, pages, encodings, compression, statistics, and metadata. Relate sort order and row-group size to selective reads.
- **25.2 Reading a dataset selectively.** Use the [PyArrow Dataset interface](https://arrow.apache.org/docs/python/dataset.html) to discover files, project columns, apply predicates, prune partitions, and scan batches. Distinguish filtering after decoding from skipping work during a scan.
- **25.3 Writing maintainable datasets.** Choose partition keys, file sizes, compression, and write policies. Diagnose excessive small files, skew, and incompatible schemas. Plan incremental writes, schema evolution, and read-back checks for row counts, keys, and types.

---

# Part VII. Expression-based data processing with Polars

## Chapter 26. Thinking in expressions

Revisit familiar tabular operations in a system where an expression describes a computation and its context determines the result.

- **26.1 Tables and schemas.** Construct Series and DataFrames, inspect and enforce schemas, and work with strict casts, nulls, NaNs, and explicit row identifiers. Compare positional and key-based assumptions with pandas label alignment.
- **26.2 Expressions and contexts.** Build expressions with column references, literals, aliases, selectors, and operators. Trace the same expression through `select`, `with_columns`, `filter`, and `group_by`. Predict column names, types, and output height.
- **26.3 Composing transformations.** Use conditional expressions, horizontal operations, string and temporal namespaces, and reusable Python functions that return expressions. Understand branch validity, dependencies between derived columns, and the cost of Python callbacks.

## Chapter 27. Groups, windows, and nested data

Keep track of row identity when expressions aggregate, expand, or map results back to rows.

- **27.1 Group and window semantics.** Contrast grouped aggregation with `over`. Control partition keys, ordering, ranks, cumulative operations, and mapping strategies. Determine when a result is scalar, list-valued, or aligned with input rows.
- **27.2 Combining and restructuring.** Perform equi, semi, anti, and as-of joins. Specify null matching, cardinality, sortedness, and order requirements. Work with list and struct expressions, explode and unnest data, and reshape tables while retaining parent keys.
- **27.3 Temporal aggregation.** Distinguish rolling windows from dynamic time groups. Specify interval spacing, length, offsets, labels, and boundary inclusion. Analyze overlapping windows, absent intervals, multiple entities, and calendar-aware durations.

## Chapter 28. Lazy execution and optimization

Use evidence from a query plan and measurements to decide where a pipeline spends time and memory.

- **28.1 Building a lazy query.** Compare eager reads with lazy scans. Compose a LazyFrame, inspect its schema, and distinguish plan construction from execution. Choose between collecting results, processing batches, and writing through a sink.
- **28.2 Reading the optimizer's decisions.** Compare logical and optimized plans with `explain`. Study [Polars query optimizations](https://docs.pola.rs/user-guide/lazy/optimizations/) including projection, predicate and slice pushdown, expression simplification, and reuse of common work. Identify operations that limit optimization.
- **28.3 Resource-aware execution.** Investigate streaming eligibility, sorting, high-cardinality grouping, large joins, and Python callbacks. Profile stages, measure peak memory and run time, and compare equivalent results under explicit ordering and null conventions.

---

# Part VIII. Analytical SQL with DuckDB

## Chapter 29. Querying files and Python objects

Build on relational database experience to understand an embedded engine designed for analytical scans.

- **29.1 Execution and lifetime.** Distinguish an embedded analytical database from an application database server. Work with Python connections, in-memory and persistent catalogs, transactions, tables, views, temporary objects, relations, and parameterized values.
- **29.2 Files as tables.** Query CSV, JSON, and Parquet directly. Specify types, combine file patterns, reconcile schemas by name, read partition columns, and preserve file provenance. Understand when schema inference can change the interpretation of a query.
- **29.3 Python interoperability.** Query pandas, Polars, and Arrow objects. Understand registration, name resolution, object lifetime, and the difference between a relation and a materialized result. Transfer outputs as DataFrames, batches, or files according to the consumer.

## Chapter 30. Analytical SQL beyond CRUD

Use SQL to state the grain, ordering, and population of a computation precisely.

- **30.1 Advanced aggregation.** Conditional aggregation, aggregate filters, distinct counts, quantiles, ordered aggregates, grouping sets, rollups, and subtotals. Control null semantics, numerical precision, and the interpretation of totals at different grains.
- **30.2 Window queries.** Define partitions, order, deterministic tie-breakers, and frames. Compare row-based and value-based frames, ranking functions, offsets, first and last values, and running statistics. Explain when to filter with `WHERE`, `HAVING`, or `QUALIFY`.
- **30.3 Analytical joins and reshaping.** Express existence tests, exclusions, nearest prior observations, and range matches. Use common table expressions to expose intermediate grain. Work with lists, structs, unnesting, pivots, and unpivots, and compare SQL and DataFrame results.

## Chapter 31. Profiling and larger-than-memory analysis

Learn to distinguish a slow scan, a large intermediate result, and an expensive transfer back to Python.

- **31.1 Reading execution plans.** Use `EXPLAIN` and `EXPLAIN ANALYZE` to interpret scans, filters, projections, joins, aggregates, sorts, estimated and observed cardinalities, and operator timings. Account for parallelism when reading profiles.
- **31.2 Managing memory and disk.** Examine blocking operations, thread count, memory limits, temporary storage, and spilling. Relate data layout and join multiplicity to peak memory. Identify limits of [larger-than-memory execution](https://duckdb.org/docs/stable/guides/performance/how_to_tune_workloads.html).
- **31.3 Choosing an execution engine.** Compare pandas, Polars, and DuckDB on equivalent work. Control input format, cache state, conversion costs, output size, and correctness. Decide where to materialize, whether to persist an intermediate table, and when to export directly to Parquet.

---

# Part IX. Integrated analysis

## Chapter 32. From raw records to a defensible ML dataset

Bring the book together around a single analytical objective. The chapter author will design the dataset, worked material, and cumulative problems.

- **32.1 Specifying the analysis.** Translate a question into a population, unit of observation, prediction point, target definition, and measurable quantities. Document sources, expected schemas, exclusions, availability constraints, and quality checks before choosing tools.
- **32.2 Building and auditing the pipeline.** Choose an execution engine and storage layout. Establish boundaries between ingestion, cleaning, joins, feature computation, splitting, and export. Reconcile counts and distributions, verify time and partition constraints, and check reproducibility from raw input.
- **32.3 Communicating and defending the result.** Choose complementary static and interactive figures. Explain uncertainty, missing coverage, and sensitivity to decisions. Assemble a data dictionary, feature definitions, figure captions, validation evidence, and a reproducible handoff. The final unsolved set includes an independent, cumulative capstone.
