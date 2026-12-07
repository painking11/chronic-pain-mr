#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Round-2 MR diagnostics:
1) MR-Egger for ILRUN, full 5 SNPs and after removing outlier rs9469813 (4 SNPs)
2) Multivariable MR: point estimates, Sanderson-Windmeijer conditional F,
   and over-identification Q test; identification status.
All two-sample weighted regressions use outcome SE weights 1/se_y^2.
"""
import numpy as np
import pandas as pd
from scipy import stats

R = "/home/user/pain_mr"
detail = pd.read_csv(f"{R}/03_results/multi_snp_snp_detail.csv")


def wls(x, y, se_y, fit_intercept):
    """Weighted least squares with weights 1/se_y^2. Returns dict of params/p."""
    w = 1.0 / se_y**2
    if fit_intercept:
        X = np.column_stack([np.ones(len(x)), x])
        names = ["intercept", "slope"]
    else:
        X = x.reshape(-1, 1)
        names = ["slope"]
    sw = np.sqrt(w)
    Xw = X * sw[:, None]
    yw = y * sw
    XtX = Xw.T @ Xw
    beta = np.linalg.solve(XtX, Xw.T @ yw)
    resid = y - X @ beta
    rss = np.sum(w * resid**2)
    dof = len(y) - X.shape[1]
    sigma2 = rss / dof if dof > 0 else np.nan
    cov = sigma2 * np.linalg.inv(XtX)
    se = np.sqrt(np.diag(cov))
    out = {}
    for nm, b, s in zip(names, beta, se):
        tval = b / s
        pval = 2 * stats.t.sf(abs(tval), dof) if dof > 0 else np.nan
        out[nm] = (b, s, tval, pval)
    return out


print("=" * 70)
print("1) MR-Egger / IVW for ILRUN")
print("=" * 70)
egger_rows = []
for label, drop in [("Full 5 SNPs", False), ("Excl rs9469813 (4 SNPs)", True)]:
    d = detail[detail.gene == "ILRUN"].copy()
    if drop:
        d = d[d.rsid != "rs9469813"]
    x = d.beta_exp.values
    y = d.beta_mcp.values
    sey = d.se_mcp.values
    eg = wls(x, y, sey, fit_intercept=True)
    iv = wls(x, y, sey, fit_intercept=False)
    print(f"\n--- {label} ---")
    print("MR-Egger intercept: b=%.5f se=%.5f t=%.3f p=%.4f" % eg["intercept"])
    print("MR-Egger slope    : b=%.5f se=%.5f t=%.3f p=%.4f" % eg["slope"])
    print("IVW slope         : b=%.5f se=%.5f t=%.3f p=%.4g" % iv["slope"])
    egger_rows.append({
        "analysis": label,
        "n_snp": len(d),
        "egger_intercept_b": eg["intercept"][0],
        "egger_intercept_se": eg["intercept"][1],
        "egger_intercept_p": eg["intercept"][3],
        "egger_slope_b": eg["slope"][0],
        "egger_slope_se": eg["slope"][1],
        "egger_slope_p": eg["slope"][3],
        "ivw_b": iv["slope"][0],
        "ivw_se": iv["slope"][1],
        "ivw_p": iv["slope"][3],
    })
pd.DataFrame(egger_rows).to_csv(f"{R}/03_results/round2_egger_ilrun.csv", index=False)

print("\n" + "=" * 70)
print("2) Multivariable MR diagnostics")
print("=" * 70)


def mvmr_diagnose(gene, exposure_cols, model_label):
    """exposure_cols: list of (beta column, se column, display name)."""
    df = pd.read_csv(f"{R}/01_data_raw/mvmr/{gene}_mvmr_input.csv")
    n = len(df)
    K = len(exposure_cols)
    names = [c[2] for c in exposure_cols]
    X = df[[c[0] for c in exposure_cols]].values.astype(float)
    y = df.beta_mcp.values.astype(float)
    sey = df.se_mcp.values.astype(float)
    w = 1.0 / sey**2
    W = np.diag(w)
    print(f"\n### {gene} | {model_label}")
    print(f"n SNP = {n}, K exposures = {K} -> ", end="")
    if n < K:
        print("UNDER-IDENTIFIED: full model NOT estimable")
        return None
    print("JUST-IDENTIFIED" if n == K else "OVER-IDENTIFIED")
    # weighted IVW point estimates
    sw = np.sqrt(w)
    Xw = X * sw[:, None]
    yw = y * sw
    theta = np.linalg.solve(Xw.T @ Xw, Xw.T @ yw)
    resid = y - X @ theta
    # over-identification Q
    Q = np.sum(w * resid**2)
    qdf = n - K
    qp = 1 - stats.chi2.cdf(Q, qdf) if qdf > 0 else np.nan
    print("MVMR point estimates:")
    for nm, b in zip(names, theta):
        print(f"  {nm:12s}: {b: .5f}")
    if qdf > 0:
        print(f"MVMR-Q = {Q:.4f}, df = {qdf}, p = {qp:.4f}")
    else:
        print(f"MVMR-Q not defined (df = {qdf}); no over-identification test possible")
    # Sanderson-Windmeijer conditional F for each exposure
    print("Sanderson-Windmeijer conditional F:")
    cf_rows = []
    for j in range(K):
        xj = X[:, j]
        others = np.delete(X, j, axis=1)
        if others.shape[1] == 0:
            rj = xj
            denom = 1
        else:
            ow = others * sw[:, None]
            pi = np.linalg.solve(ow.T @ ow, ow.T @ (xj * sw))
            rj = xj - others @ pi
            denom = K - 1
        F = (rj.T @ W @ rj) / denom
        print(f"  {names[j]:12s}: cond F = {F:8.3f}")
        cf_rows.append({"gene": gene, "model": model_label, "exposure": names[j],
                        "conditional_F": F, "estimate": theta[j]})
    out = pd.DataFrame(cf_rows)
    out["mvmr_Q"] = Q if qdf > 0 else np.nan
    out["mvmr_Q_df"] = qdf
    out["mvmr_Q_p"] = qp
    out["n_snp"] = n
    out["K_exposures"] = K
    out["identification"] = "just-identified" if n == K else "over-identified"
    return out


# ILRUN full model: expression + BMI + Height + Smoking + Education (5 exposures, 5 SNPs)
il = mvmr_diagnose(
    "ILRUN",
    [("beta_exp", "se_exp", "Expression"),
     ("beta_BMI", "se_BMI", "BMI"),
     ("beta_Height", "se_Height", "Height"),
     ("beta_Smoking", "se_Smoking", "Smoking"),
     ("beta_Education", "se_Education", "Education")],
    "Full: BMI+Height+Smoking+Edu",
)
# TRAF3 full 5-exposure model (3 SNPs -> under-identified, demonstrate)
tr_full = mvmr_diagnose(
    "TRAF3",
    [("beta_exp", "se_exp", "Expression"),
     ("beta_BMI", "se_BMI", "BMI"),
     ("beta_Height", "se_Height", "Height"),
     ("beta_Smoking", "se_Smoking", "Smoking"),
     ("beta_Education", "se_Education", "Education")],
    "Full 5-exposure (not estimable)",
)
# TRAF3 estimable reduced models: 3 exposures, 3 SNPs (just-identified)
tr_parts = []
for label, cols in [
    ("BMI+Height", [("beta_exp", "se_exp", "Expression"),
                    ("beta_BMI", "se_BMI", "BMI"),
                    ("beta_Height", "se_Height", "Height")]),
    ("Smoking+Edu", [("beta_exp", "se_exp", "Expression"),
                     ("beta_Smoking", "se_Smoking", "Smoking"),
                     ("beta_Education", "se_Education", "Education")]),
    ("BMI+Lymphocyte", [("beta_exp", "se_exp", "Expression"),
                        ("beta_BMI", "se_BMI", "BMI"),
                        ("beta_Lymphocyte", "se_Lymphocyte", "Lymphocyte")]),
    ("Height+Lymphocyte", [("beta_exp", "se_exp", "Expression"),
                           ("beta_Height", "se_Height", "Height"),
                           ("beta_Lymphocyte", "se_Lymphocyte", "Lymphocyte")]),
]:
    r = mvmr_diagnose("TRAF3", cols, label)
    if r is not None:
        tr_parts.append(r)

allm = [il] + tr_parts
allm = [d for d in allm if d is not None]
pd.concat(allm, ignore_index=True).to_csv(f"{R}/03_results/round2_mvmr_diagnostics.csv", index=False)
print("\nSaved round2_egger_ilrun.csv and round2_mvmr_diagnostics.csv")
