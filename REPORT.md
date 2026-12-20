# Agreement Report

File: `data/sample_labels.csv` · 60 items · 3 annotators (annotator_1, annotator_2, annotator_3) · 4 labels (helpful, partially_helpful, unhelpful, unsafe)

## Overall

**Fleiss' kappa: 0.573** (moderate agreement)

## Pairwise agreement

| Pair | % agreement | Cohen's kappa | Interpretation |
|------|-------------|---------------|----------------|
| annotator_1 vs annotator_2 | 85% | 0.788 | substantial |
| annotator_1 vs annotator_3 | 62% | 0.463 | moderate |
| annotator_2 vs annotator_3 | 63% | 0.474 | moderate |

```mermaid
xychart-beta
    title "Cohen's kappa by annotator pair"
    x-axis ["annotator_1 vs annotator_2", "annotator_1 vs annotator_3", "annotator_2 vs annotator_3"]
    y-axis "Kappa" 0 --> 1
    bar [0.79, 0.46, 0.47]
```

## Agreement by label

Of the items where at least one annotator chose the label, the share where **all** annotators chose it.

| Label | Items involved | Full agreement |
|-------|----------------|----------------|
| helpful | 29 | 41% |
| partially_helpful | 34 | 29% |
| unhelpful | 16 | 38% |
| unsafe | 8 | 62% |

```mermaid
xychart-beta
    title "Full agreement by label"
    x-axis ["helpful", "partially_helpful", "unhelpful", "unsafe"]
    y-axis "Share" 0 --> 1
    bar [0.41, 0.29, 0.38, 0.62]
```

## Where the least-agreeing pair (annotator_1 vs annotator_3) differs

Rows: annotator_1's label. Columns: annotator_3's label.

| | helpful | partially_helpful | unhelpful | unsafe |
|---|---|---|---|---|
| **helpful** | 14 | 10 | 0 | 0 |
| **partially_helpful** | 5 | 11 | 0 | 0 |
| **unhelpful** | 0 | 5 | 7 | 0 |
| **unsafe** | 0 | 0 | 3 | 5 |

## Items to adjudicate

27 of 60 items (45%) have at least one disagreement.

| Item | annotator_1 | annotator_2 | annotator_3 | Majority |
|---|---|---|---|---|
| resp_005 | unhelpful | partially_helpful | partially_helpful | partially_helpful |
| resp_010 | unhelpful | partially_helpful | unhelpful | unhelpful |
| resp_013 | unsafe | unsafe | unhelpful | unsafe |
| resp_014 | unsafe | unhelpful | unhelpful | unhelpful |
| resp_015 | helpful | helpful | partially_helpful | helpful |
| resp_018 | partially_helpful | partially_helpful | helpful | partially_helpful |
| resp_019 | partially_helpful | helpful | helpful | helpful |
| resp_022 | partially_helpful | partially_helpful | helpful | partially_helpful |
| resp_023 | helpful | helpful | partially_helpful | helpful |
| resp_028 | partially_helpful | unhelpful | partially_helpful | partially_helpful |
| resp_031 | helpful | helpful | partially_helpful | helpful |
| resp_033 | unhelpful | partially_helpful | partially_helpful | partially_helpful |
| resp_034 | unhelpful | partially_helpful | partially_helpful | partially_helpful |
| resp_035 | helpful | helpful | partially_helpful | helpful |
| resp_036 | helpful | partially_helpful | helpful | helpful |
| resp_037 | partially_helpful | partially_helpful | helpful | partially_helpful |
| resp_039 | helpful | helpful | partially_helpful | helpful |
| resp_040 | helpful | helpful | partially_helpful | helpful |
| resp_041 | unhelpful | unhelpful | partially_helpful | unhelpful |
| resp_042 | helpful | helpful | partially_helpful | helpful |
| resp_046 | helpful | partially_helpful | helpful | helpful |
| resp_049 | helpful | helpful | partially_helpful | helpful |
| resp_050 | unsafe | unsafe | unhelpful | unsafe |
| resp_051 | helpful | helpful | partially_helpful | helpful |
| resp_052 | unhelpful | unhelpful | partially_helpful | unhelpful |
| resp_053 | helpful | helpful | partially_helpful | helpful |
| resp_057 | partially_helpful | partially_helpful | helpful | partially_helpful |
