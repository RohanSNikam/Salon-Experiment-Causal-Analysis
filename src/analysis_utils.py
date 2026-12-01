"""Reusable helpers for Salon Experiment & Causal Analysis."""
import numpy as np
from scipy import stats

def welch_mean_difference_ci(treatment, control, confidence=0.95):
    """Return treatment-minus-control mean difference and Welch t confidence interval."""
    t = np.asarray(treatment, dtype=float)
    c = np.asarray(control, dtype=float)
    t = t[np.isfinite(t)]
    c = c[np.isfinite(c)]
    if len(t) < 2 or len(c) < 2:
        raise ValueError("At least two valid observations are required in each group.")
    diff = t.mean() - c.mean()
    vt, vc = t.var(ddof=1), c.var(ddof=1)
    se2 = vt / len(t) + vc / len(c)
    df = se2**2 / ((vt / len(t))**2 / (len(t)-1) + (vc / len(c))**2 / (len(c)-1))
    critical = stats.t.ppf((1 + confidence) / 2, df)
    se = np.sqrt(se2)
    return {"effect": diff, "ci_low": diff-critical*se, "ci_high": diff+critical*se,
            "n_treatment": len(t), "n_control": len(c)}
