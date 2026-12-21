# Data Manipulation and Visualization

Start with [Thinking in Arrays](<01 - Thinking in Arrays.md>) or open the [detailed curriculum](<00 - Curriculum.md>) to find a particular technique. Each numbered chapter is a separate note. The book assumes you can already write Python and SQL.

## How to study a section

Read the question at the start, then pause before each worked solution. Predict the result, including its shape, units, row count, and ordering where relevant. Run the code and explain any discrepancy. For figures, state the comparison you think the plot supports and which observations contributed to it.

The exercises at the end of each section are deliberately unsolved. Keep your attempts in a separate note or notebook. When revisiting a chapter, start at its **Skeleton Index**. It repeats the questions and inputs so you can work without scrolling past the solutions.

## Figures and interactive pages

The static figures appear beside the worked examples. Open the three interactive pages in a browser. All three run offline.

- [Hourly waits](../../../tempp/Visualization/data_book_plotly/hourly_waits.html) accompanies Chapter 22. Explore the time range and compare the releases on hover.
- [Load controls](../../../tempp/Visualization/data_book_plotly/load_controls.html) accompanies Chapter 23. Change the metric and the displayed range in either order.
- [Training coverage by reading age](../../../tempp/Visualization/data_book_capstone/age_rules.html) accompanies Chapter 32. Switch between the two time limits and track how many observations contribute to each rate.

The media and generation scripts live under `tempp/Visualization/` in the repository. If you move the notes, preserve the relative paths to `data_book_matplotlib`, `data_book_seaborn`, `data_book_plotly`, and `data_book_capstone` inside that folder.

## Contents

### I. Numerical arrays with NumPy

1. [Thinking in Arrays](<01 - Thinking in Arrays.md>)
2. [Indexing, Shape, and Memory](<02 - Indexing, Shape, and Memory.md>)
3. [Vectorized Computation](<03 - Vectorized Computation.md>)
4. [Describing and Locating Data](<04 - Describing and Locating Data.md>)
5. [Numerical Workflows for Machine Learning](<05 - Numerical Workflows for Machine Learning.md>)

### II. Tabular data with pandas

6. [What a Row Represents](<06 - What a Row Represents.md>)
7. [Ingestion and Schema Design](<07 - Ingestion and Schema Design.md>)
8. [Cleaning Imperfect Observations](<08 - Cleaning Imperfect Observations.md>)
9. [Transformations and Feature Construction](<09 - Transformations and Feature Construction.md>)
10. [Grouping and Aggregation](<10 - Grouping and Aggregation.md>)
11. [Joining and Reshaping Tables](<11 - Joining and Reshaping Tables.md>)
12. [Time, Order, and Windows](<12 - Time, Order, and Windows.md>)
13. [Preparing Reliable Data for ML](<13 - Preparing Reliable Data for ML.md>)

### III. Visual reasoning with Matplotlib

14. [Designing a Truthful Graphic](<14 - Designing a Truthful Graphic.md>)
15. [The Matplotlib Object Model](<15 - The Matplotlib Object Model.md>)
16. [Building the Main Families of Plots](<16 - Building the Main Families of Plots.md>)
17. [Comparing Panels and Showing Uncertainty](<17 - Comparing Panels and Showing Uncertainty.md>)
18. [Reusable, Publication-Quality Figures](<18 - Reusable, Publication-Quality Figures.md>)

### IV. Statistical graphics with Seaborn

19. [Mapping Variables to Graphics](<19 - Mapping Variables to Graphics.md>)
20. [Distributions and Group Comparisons](<20 - Distributions and Group Comparisons.md>)
21. [Multivariate Exploratory Analysis](<21 - Multivariate Exploratory Analysis.md>)

### V. Interactive graphics with Plotly

22. [Building Interactive Figures](<22 - Building Interactive Figures.md>)
23. [Sharing and Scaling Interactive Analysis](<23 - Sharing and Scaling Interactive Analysis.md>)

### VI. Columnar storage with PyArrow

24. [The Arrow Memory Model](<24 - The Arrow Memory Model.md>)
25. [Parquet and Dataset Design](<25 - Parquet and Dataset Design.md>)

### VII. Expression-based data processing with Polars

26. [Thinking in Expressions](<26 - Thinking in Expressions.md>)
27. [Groups, Windows, and Nested Data](<27 - Groups, Windows, and Nested Data.md>)
28. [Lazy Execution and Optimization](<28 - Lazy Execution and Optimization.md>)

### VIII. Analytical SQL with DuckDB

29. [Querying Files and Python Objects](<29 - Querying Files and Python Objects.md>)
30. [Analytical SQL Beyond CRUD](<30 - Analytical SQL Beyond CRUD.md>)
31. [Profiling and Larger-than-Memory Analysis](<31 - Profiling and Larger-than-Memory Analysis.md>)

### IX. Integrated analysis

32. [From Raw Records to a Defensible ML Dataset](<32 - From Raw Records to a Defensible ML Dataset.md>)

## Running the code

The reference environment uses Python 3.11.15. The [requirements file](<requirements.txt>) records the direct dependencies, including the spreadsheet engine for Chapter 7 and the scientific and image libraries used with the plotting tools. In a separate study environment running Python 3.11, open a terminal in this directory and run

```bash
python -m pip install -r requirements.txt
```

For a lighter start, Part I needs only NumPy. Add pandas for Part II and install the spreadsheet and Parquet engines when you reach Chapter 7. In the visualization chapters, use a notebook or an interactive plotting backend to explore the figures. Open interactive HTML in a browser. Keep any exported files in your own working directory.

Library versions matter most when a chapter discusses copies, type inference, missing values, and query execution. Exact timings and physical query plans depend on the machine and input files. Use the reported environment when investigating a difference.

> [!note] Seaborn and Matplotlib compatibility
> With Seaborn 0.13.2 and Matplotlib 3.11.2, the box plot in Chapter 20 and the heatmap in Chapter 21 can emit warnings about `vert` and `set_bad`. Both examples run successfully. The warnings come from calls inside Seaborn. If you upgrade Matplotlib, check that the installed Seaborn release supports it.
