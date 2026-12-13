---
name: ml-basics
description: Use when building or explaining a machine learning model: classification, regression, prediction, or evaluation.
---

# Machine Learning Basics

## When to use
- Training a model on a dataset, or choosing which model to use.
- Explaining or evaluating an ML result.

## Workflow
1. Define the task: what is predicted, from what inputs, and how success is measured — before touching a model.
2. Split data into train/validation/test (e.g. 70/15/15) and never tune on the test set.
3. Start with a simple baseline (logistic regression / decision tree / majority class) — beat it before going complex.
4. Evaluate with the right metric: accuracy lies on imbalanced data; use precision/recall/F1 or AUC where it matters.
5. Check errors by hand: look at what the model gets wrong, it usually reveals a data problem, not a model problem.
6. Report honestly: metric, dataset, split, and limits. Never invent results — only numbers from real runs.

## Deliverable
- A trained baseline model with evaluation numbers, plus a note on data, split, and errors.
- A recommendation for the next step (more data, better features, different model).

## Pitfalls
- Training on the test set, or leaking the answer into the features.
- Judging a model by accuracy alone on imbalanced data.
- A complex model with no baseline to compare against.

## Tools
- scikit-learn, pandas, Google Colab for training.
