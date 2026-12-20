"""Inter-annotator agreement toolkit.

Measures how consistently annotators label the same items, and lists the
items they disagree on so a reviewer can adjudicate them.

Usage:
    python agreement.py data/sample_labels.csv

The CSV needs an `item_id` column and one column per annotator.
Only the Python standard library is used.
"""

import csv
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path


# ---------------------------------------------------------------------------
# Core metrics
# ---------------------------------------------------------------------------

def percent_agreement(a, b):
    """Share of items where two annotators gave the same label."""
    if len(a) != len(b) or not a:
        raise ValueError("Label lists must be non-empty and the same length")
    return sum(x == y for x, y in zip(a, b)) / len(a)


def cohens_kappa(a, b):
    """Cohen's kappa for two annotators: agreement corrected for chance.

    kappa = (p_o - p_e) / (1 - p_e)
    p_o = observed agreement
    p_e = agreement expected if both labelled at random with their own label frequencies
    """
    n = len(a)
    p_o = percent_agreement(a, b)
    count_a, count_b = Counter(a), Counter(b)
    labels = set(count_a) | set(count_b)
    p_e = sum((count_a[l] / n) * (count_b[l] / n) for l in labels)
    if p_e == 1:
        return 1.0  # both annotators used one identical label for everything
    return (p_o - p_e) / (1 - p_e)


def fleiss_kappa(table):
    """Fleiss' kappa for any number of annotators.

    `table` is a list of rows, one per item; each row holds how many annotators
    chose each category. Every item must have the same number of annotators.
    """
    n_items = len(table)
    n_raters = sum(table[0])
    if any(sum(row) != n_raters for row in table):
        raise ValueError("Every item must be rated by the same number of annotators")
    total = n_items * n_raters

    p_j = [sum(row[j] for row in table) / total for j in range(len(table[0]))]
    p_i = [(sum(c * c for c in row) - n_raters) / (n_raters * (n_raters - 1)) for row in table]

    p_bar = sum(p_i) / n_items
    p_e = sum(p * p for p in p_j)
    if p_e == 1:
        return 1.0
    return (p_bar - p_e) / (1 - p_e)


def interpret(kappa):
    """Landis & Koch (1977) labels, a common rule of thumb."""
    if kappa < 0:
        return "poor"
    for limit, label in [(0.20, "slight"), (0.40, "fair"), (0.60, "moderate"), (0.80, "substantial")]:
        if kappa <= limit:
            return label
    return "almost perfect"


def confusion_matrix(a, b, labels):
    """Counts of (label from a, label from b)."""
    matrix = {x: {y: 0 for y in labels} for x in labels}
    for x, y in zip(a, b):
        matrix[x][y] += 1
    return matrix


# ---------------------------------------------------------------------------
# Working with a labels file
# ---------------------------------------------------------------------------

def load_labels(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        annotators = [c for c in reader.fieldnames if c != "item_id"]
        rows = list(reader)
    items = [r["item_id"] for r in rows]
    labels = {ann: [r[ann].strip() for r in rows] for ann in annotators}
    return items, annotators, labels


def category_table(labels, annotators, categories):
    n = len(labels[annotators[0]])
    return [[sum(labels[ann][i] == cat for ann in annotators) for cat in categories] for i in range(n)]


def per_label_agreement(labels, annotators, categories):
    """For each label: of all items where at least one annotator used it, how often did everyone agree?"""
    result = {}
    n = len(labels[annotators[0]])
    for cat in categories:
        touched = [i for i in range(n) if any(labels[a][i] == cat for a in annotators)]
        full = [i for i in touched if all(labels[a][i] == cat for a in annotators)]
        result[cat] = (len(full) / len(touched) if touched else 0.0, len(touched))
    return result


def disagreements(items, labels, annotators):
    out = []
    for i, item in enumerate(items):
        votes = [labels[a][i] for a in annotators]
        if len(set(votes)) > 1:
            majority, count = Counter(votes).most_common(1)[0]
            suggestion = majority if count > len(votes) / 2 else "needs review"
            out.append((item, votes, suggestion))
    return out


def mermaid_bar(title, labels, values, y_max, y_label):
    return "\n".join([
        "```mermaid",
        "xychart-beta",
        f'    title "{title}"',
        "    x-axis [" + ", ".join(f'"{l}"' for l in labels) + "]",
        f'    y-axis "{y_label}" 0 --> {y_max}',
        "    bar [" + ", ".join(f"{v:.2f}" for v in values) + "]",
        "```",
    ])


def build_report(path):
    items, annotators, labels = load_labels(path)
    categories = sorted({l for ann in annotators for l in labels[ann]})
    n = len(items)

    lines = [f"# Agreement Report", "",
             f"File: `{path}` · {n} items · {len(annotators)} annotators ({', '.join(annotators)}) · "
             f"{len(categories)} labels ({', '.join(categories)})", ""]

    if len(annotators) > 2:
        fk = fleiss_kappa(category_table(labels, annotators, categories))
        lines += ["## Overall", "", f"**Fleiss' kappa: {fk:.3f}** ({interpret(fk)} agreement)", ""]

    lines += ["## Pairwise agreement", "",
              "| Pair | % agreement | Cohen's kappa | Interpretation |",
              "|------|-------------|---------------|----------------|"]
    pair_kappas = {}
    for x, y in combinations(annotators, 2):
        k = cohens_kappa(labels[x], labels[y])
        pair_kappas[(x, y)] = k
        lines.append(f"| {x} vs {y} | {percent_agreement(labels[x], labels[y]):.0%} | {k:.3f} | {interpret(k)} |")
    lines.append("")
    lines.append(mermaid_bar("Cohen's kappa by annotator pair", [f"{x} vs {y}" for x, y in pair_kappas],
                             list(pair_kappas.values()), 1, "Kappa"))
    lines.append("")

    pla = per_label_agreement(labels, annotators, categories)
    lines += ["## Agreement by label", "",
              "Of the items where at least one annotator chose the label, the share where **all** annotators chose it.", "",
              "| Label | Items involved | Full agreement |", "|-------|----------------|----------------|"]
    for cat in categories:
        share, touched = pla[cat]
        lines.append(f"| {cat} | {touched} | {share:.0%} |")
    lines.append("")
    lines.append(mermaid_bar("Full agreement by label", categories, [pla[c][0] for c in categories], 1, "Share"))
    lines.append("")

    # Confusion for the least-agreeing pair
    x, y = min(pair_kappas, key=pair_kappas.get)
    cm = confusion_matrix(labels[x], labels[y], categories)
    lines += [f"## Where the least-agreeing pair ({x} vs {y}) differs", "",
              f"Rows: {x}'s label. Columns: {y}'s label.", "",
              "| | " + " | ".join(categories) + " |", "|---" * (len(categories) + 1) + "|"]
    for row_label in categories:
        lines.append(f"| **{row_label}** | " + " | ".join(str(cm[row_label][c]) for c in categories) + " |")
    lines.append("")

    dis = disagreements(items, labels, annotators)
    lines += ["## Items to adjudicate", "",
              f"{len(dis)} of {n} items ({len(dis) / n:.0%}) have at least one disagreement.", "",
              "| Item | " + " | ".join(annotators) + " | Majority |", "|---" * (len(annotators) + 2) + "|"]
    for item, votes, suggestion in dis:
        lines.append(f"| {item} | " + " | ".join(votes) + f" | {suggestion} |")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print("Usage: python agreement.py <labels.csv>")
        sys.exit(2)
    report = build_report(sys.argv[1])
    Path("REPORT.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
