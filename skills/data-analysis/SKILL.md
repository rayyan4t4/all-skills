---
name: data-analysis
description: Use when analysing data: cleaning a dataset, finding patterns, making charts, or answering a question with numbers.
---

# Data Analysis

## When to use
- A question needs answering from data (sales, survey, grades, traffic).
- A messy CSV or spreadsheet needs cleaning and summarising.

## Workflow
1. State the question in one sentence before touching the data; analysis without a question wanders.
2. Inspect the data first: rows, columns, missing values, duplicates, wrong types, outliers.
3. Clean it: fix types, handle missing values explicitly (drop / fill / flag — and say which), remove true duplicates.
4. Analyse in order: describe (counts, averages, distributions) → compare (groups, time) → explain (what drives the difference).
5. Visualise the answer, not the data: one chart per point, labelled axes, honest scales (no truncated y-axis tricks).
6. Report the finding with the number, the comparison, and the caveat (sample size, missing data, what it does not prove).

## Deliverable
- A short report: the question, the finding with numbers, one chart per point, and caveats.
- Cleaned data file and the code/steps used, so it can be reproduced.

## Pitfalls
- Averaging without looking at the distribution — one outlier can lie for the whole set.
- Charts with truncated axes or cherry-picked time ranges.
- Claiming causation from a correlation.

## Tools
- Python (pandas), spreadsheets, SQL.
