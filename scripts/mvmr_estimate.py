#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MVMR direct-effect estimation (Reviewer #8), pure Python weighted IVW."""
import numpy as np, pandas as pd
from scipy import stats

D = "/home/user/pain_mr/01_data_raw/mvmr"
R = "/home/user/pain_mr/03_results"


def mvmr_ivw(df, exposure_cols):
    """Weighted MVMR-IVW. Fixed-effect covariance + robust sandwich."""
    X = df[exposure_cols].to_numpy(float)
    y = df["beta_mcp"].to_numpy(float)
    w = 1.0 / df["se_mcp"].to_numpy(float) ** 2
    W = np.diag(w)
    XtWX = X.T @ W @ X
    XtWy = X.T @ W @ y
    theta = np.linalg.solve(XtWX, XtWy)
    inv = np.linalg.inv(XtWX)
    # fixed-effect covariance (standard IVW); just-identified models have zero
    # residual degrees of freedom, so sandwich/dispersion estimators collapse
    cov_fe = inv
    se = np.sqrt(np.diag(cov_fe))
    p = 2 * stats.norm.sf(np.abs(theta / se))
    return theta, se, p, cov_fe


def run(gene, exposure_cols, label):
    df = pd.read_csv(f"{D}/{gene}_mvmr_input.csv")
    cols = ["beta_exp"] + exposure_cols
    theta, se, p, phi = mvmr_ivw(df, cols)
    names = ["Expression"] + [c.replace("beta_", "") for c in exposure_cols]
    rows = [{"gene": gene, "model": label, "exposure": n,
             "beta": t, "se": s, "p": pp, "n_snp": len(df)}
            for n, t, s, pp in zip(names, theta, se, p)]
    return rows


all_rows = []

# ILRUN: full 5-exposure model (5 SNPs, just identified)
all_rows += run("ILRUN", ["beta_BMI", "beta_Height", "beta_Smoking", "beta_Education"],
                "Full: BMI+Height+Smoking+Edu")

# TRAF3: only 3 SNPs -> parsimonious 3-exposure (just-identified) combinations
traf_combos = [
    (["beta_BMI", "beta_Height"], "BMI+Height"),
    (["beta_Smoking", "beta_Education"], "Smoking+Edu"),
    (["beta_BMI", "beta_Lymphocyte"], "BMI+Lymphocyte"),
    (["beta_Height", "beta_Lymphocyte"], "Height+Lymphocyte"),
]
for cols, lab in traf_combos:
    all_rows += run("TRAF3", cols, lab)

res = pd.DataFrame(all_rows)
res.to_csv(f"{R}/mvmr_direct_effects.csv", index=False)

# focused display of the expression direct effect
exp = res[res.exposure == "Expression"]
print("=== 基因表达对MCP的直接效应（调整协变量后）===")
for _, r in exp.iterrows():
    lo, hi = r.beta - 1.96 * r.se, r.beta + 1.96 * r.se
    print(f"{r.gene:6s} [{r.model:32s}] k={r.n_snp} beta={r.beta:+.4f} "
          f"({lo:+.4f},{hi:+.4f}) p={r.p:.2e}")
