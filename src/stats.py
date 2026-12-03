"""Leíró statisztika és Mann–Whitney-próba a futások végeredményeire."""
import numpy as np
from scipy.stats import mannwhitneyu


def summary(values):
    """Medián, IQR (Q1, Q3), átlag, szórás, min, max."""
    v = np.asarray(values, dtype=float)
    q1, med, q3 = np.percentile(v, [25, 50, 75])
    return {"median": med, "q1": q1, "q3": q3, "iqr": q3 - q1,
            "mean": v.mean(), "std": v.std(ddof=1), "min": v.min(), "max": v.max()}


def mann_whitney(a, b):
    """Kétoldali Mann–Whitney U-próba; (U, p) párt ad vissza."""
    r = mannwhitneyu(a, b, alternative="two-sided")
    return float(r.statistic), float(r.pvalue)
