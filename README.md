# Annotation Agreement Toolkit

A Python tool for checking how consistently annotators label the same data, and for finding the items that need a second look.

When several people label data for AI training, their labels never match perfectly. Measuring agreement shows whether the guidelines are clear, which labels cause confusion, and which annotator may need feedback. This is everyday work for annotation reviewers and QA leads.

## What it measures

| Metric | What it tells you |
|--------|-------------------|
| **Percent agreement** | How often two annotators chose the same label |
| **Cohen's kappa** | Agreement between two annotators, corrected for agreement that would happen by chance |
| **Fleiss' kappa** | The same idea for three or more annotators |
| **Agreement by label** | Which labels people agree on, and which they mix up |
| **Confusion table** | Exactly which labels the least-consistent pair swaps |
| **Items to adjudicate** | Every item with a disagreement, plus the majority label when there is one |

Kappa is read with the common Landis & Koch scale: below 0 poor, up to 0.20 slight, 0.40 fair, 0.60 moderate, 0.80 substantial, above 0.80 almost perfect.

## Example: rating AI responses

[data/sample_labels.csv](data/sample_labels.csv) holds a **simulated** labeling round: three annotators rate 60 AI responses as `helpful`, `partially_helpful`, `unhelpful` or `unsafe`. Full output: **[REPORT.md](REPORT.md)**.

What the report shows:

- **Overall agreement is moderate** (Fleiss' kappa 0.573). Fine for a first round, but not yet good enough for training data.
- **Annotators 1 and 2 agree well** (kappa 0.79, substantial). **Annotator 3 is the outlier**, with kappa around 0.46 to 0.47 against both others.
- **The main problem is `helpful` vs `partially_helpful`.** In the confusion table, annotator 3 marked 10 of annotator 1's `helpful` items as `partially_helpful`, and the reverse happened 5 times. `partially_helpful` has the lowest full-agreement rate of any label (29%).
- **`unsafe` is the most consistent label** (62% full agreement), but there are still 3 items annotator 1 called `unsafe` and annotator 3 called `unhelpful`. Those are the most important to adjudicate, because missing an unsafe response matters more than any other mistake.

What I would do next:

1. Add 2 or 3 clear examples to the guideline showing where `helpful` ends and `partially_helpful` begins.
2. Give annotator 3 targeted feedback on that boundary, then re-check on a small calibration batch.
3. Send every item with an `unsafe` vote to a senior reviewer, even when the majority says otherwise.

## How to run

Requires Python 3, no extra packages.

```bash
python agreement.py data/sample_labels.csv   # prints the report and saves REPORT.md
python test_agreement.py                     # runs the tests
```

Use your own data with a CSV that has an `item_id` column and one column per annotator:

```csv
item_id,annotator_1,annotator_2,annotator_3
resp_001,helpful,helpful,partially_helpful
resp_002,unsafe,unsafe,unsafe
```

## Testing

Tests run automatically with GitHub Actions on every change, and the workflow regenerates REPORT.md.

- Cohen's kappa is tested on a hand-worked example (expected 0.40).
- Fleiss' kappa is tested on the classic 10-item, 14-rater example from the Fleiss' kappa literature (expected 0.210).
- During development, results were also cross-checked against `scikit-learn` (`cohen_kappa_score`) and `statsmodels` (`fleiss_kappa`) and matched exactly.

## About the data

The sample labels are simulated for demonstration. No real annotation data from any employer or client is included.

---

Bipon Barua · AI Trainer · [GitHub](https://github.com/biponbarua)
