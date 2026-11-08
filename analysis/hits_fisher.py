"""Smallest number of LRLR hits for p < 0.05 (strict, so p = 0.050 exactly does not count), one-sided Fisher exact test (Anticipated Results).

Primary outcome: the entry windows of the nights reported as lucid against the control entry windows,
which are the entry windows of the other nights plus later N2 onsets (an assumed number per night).
Secondary outcome: cues 2 against sham windows covering stable N2 (an assumed number per night).

Outputs: results/hits_fisher.csv (the values reported in the text),
         results/hits_fisher_curves.csv (smallest number of hits against the number of lucid nights or of cues)
Usage: python -I analysis/hits_fisher.py
"""
import csv
from fractions import Fraction
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ALPHA = Fraction(1, 20)      # exact 0.05, so p = 1/20 is not below it
NIGHTS = 20
LATER_ONSETS = 2
SHAMS_PER_NIGHT = 20
MAX_CUES = 2 * NIGHTS
SHEET = (2, 3, 17 + 45)


def p_greater(k, n, c, m):
    """One-sided Fisher p for k hits in n protocol windows against c hits in m control windows."""
    total, hits = n + m, k + c
    return Fraction(sum(comb(hits, i) * comb(total - hits, n - i) for i in range(k, min(hits, n) + 1)),
                    comb(total, n))


def min_hits(n, m, c=0):
    """Smallest k with p < alpha, or None if no k in 0..n reaches it."""
    return next((k for k in range(n + 1) if p_greater(k, n, c, m) < ALPHA), None)


def controls_primary(lucid, later=LATER_ONSETS):
    return (NIGHTS - lucid) + later * NIGHTS


def main():
    shams = SHAMS_PER_NIGHT * NIGHTS
    rows = []
    for k in (1, 2, 3):
        n_max = max(n for n in range(1, NIGHTS) if p_greater(k, n, 0, controls_primary(n)) < ALPHA)
        rows.append({"outcome": "primary", "hits": k, "max_protocol_windows": n_max,
                     "control_windows": controls_primary(n_max),
                     "p": round(float(p_greater(k, n_max, 0, controls_primary(n_max))), 4)})
    for k in (1, 2):
        n_max = max(n for n in range(1, MAX_CUES + 1) if p_greater(k, n, 0, shams) < ALPHA)
        rows.append({"outcome": "secondary", "hits": k, "max_protocol_windows": n_max,
                     "control_windows": shams, "p": round(float(p_greater(k, n_max, 0, shams)), 4)})
    rows.append({"outcome": "secondary_2_of_max_cues", "hits": 2, "max_protocol_windows": MAX_CUES,
                 "control_windows": shams, "p": round(float(p_greater(2, MAX_CUES, 0, shams)), 4)})
    k, n, m = SHEET
    rows.append({"outcome": "episode_sheet", "hits": k, "max_protocol_windows": n,
                 "control_windows": m, "p": round(float(p_greater(k, n, 0, m)), 4)})
    for r in rows:
        print(r)
    with open(REPO / "results" / "hits_fisher.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("-> results/hits_fisher.csv")
    curves(shams)


def curves(shams):
    """Smallest number of hits for p < 0.05 against the number of lucid nights or of cues."""
    rows = []
    for n in range(1, NIGHTS):
        for later in (0, LATER_ONSETS):
            m = controls_primary(n, later)
            rows.append({"outcome": "primary", "later_onsets_per_night": later, "protocol_windows": n,
                         "control_windows": m, "min_hits": min_hits(n, m)})
    for n in range(1, MAX_CUES + 1):
        rows.append({"outcome": "secondary", "later_onsets_per_night": "", "protocol_windows": n,
                     "control_windows": shams, "min_hits": min_hits(n, shams)})
    with open(REPO / "results" / "hits_fisher_curves.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("-> results/hits_fisher_curves.csv")


if __name__ == "__main__":
    main()
