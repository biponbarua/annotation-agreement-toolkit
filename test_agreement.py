"""Tests against hand-checkable and published examples.

Run:  python test_agreement.py
"""

from agreement import cohens_kappa, fleiss_kappa, interpret, percent_agreement


def close(x, y, tol=0.001):
    return abs(x - y) < tol


def test_perfect_agreement():
    a = ["yes", "no", "yes", "no"]
    assert percent_agreement(a, a) == 1.0
    assert cohens_kappa(a, a) == 1.0


def test_cohens_kappa_hand_example():
    # 50 items. Both "yes": 20, both "no": 15, A yes/B no: 5, A no/B yes: 10
    # p_o = 35/50 = 0.70; p_e = 0.5*0.6 + 0.5*0.4 = 0.50; kappa = 0.40
    a = ["yes"] * 20 + ["no"] * 15 + ["yes"] * 5 + ["no"] * 10
    b = ["yes"] * 20 + ["no"] * 15 + ["no"] * 5 + ["yes"] * 10
    assert close(percent_agreement(a, b), 0.70)
    assert close(cohens_kappa(a, b), 0.40)


def test_fleiss_kappa_published_example():
    # Classic example used in Fleiss' kappa references: 10 items, 14 raters, 5 categories.
    # Expected kappa = 0.210
    table = [
        [0, 0, 0, 0, 14],
        [0, 2, 6, 4, 2],
        [0, 0, 3, 5, 6],
        [0, 3, 9, 2, 0],
        [2, 2, 8, 1, 1],
        [7, 7, 0, 0, 0],
        [3, 2, 6, 3, 0],
        [2, 5, 3, 2, 2],
        [6, 5, 2, 1, 0],
        [0, 2, 2, 3, 7],
    ]
    assert close(fleiss_kappa(table), 0.210)


def test_interpret():
    assert interpret(-0.1) == "poor"
    assert interpret(0.45) == "moderate"
    assert interpret(0.9) == "almost perfect"


if __name__ == "__main__":
    test_perfect_agreement()
    test_cohens_kappa_hand_example()
    test_fleiss_kappa_published_example()
    test_interpret()
    print("All tests passed.")
