#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Re-analysis on the beta scale (Reviewer comment #1).
MCP is a 0-7 pain-site COUNT (quantitative). The IVW estimate is a beta on the
count scale, not an odds ratio. This recomputes IVW (fixed/random), weighted
median and MR-Egger as betas with 95% CIs from per-SNP Wald ratios.
"""
import numpy as np, pandas as pd
from scipy import stats

DETAIL = "/home/user/pain_mr/03_results/multi_snp_snp_detail.csv"
OUT = "/home/user/pain_mr/03_results/multi_snp_mr_beta.csv"

d = pd.read_csv(DETAIL)

def weighted_median(bx, by, sey):
    """Weighted median of Wald ratios (weights 1/se_y^2), standard MR convention."""
    ratio = by / bx
    w = 1.0 / sey**2
    order = np.argsort(ratio)
    r, w = ratio[order], w[order]
    cw = np.cumsum(w)
    total = cw[-1]
    idx = np.searchsorted(cw, 0.5 * total)
    beta = r[idx]
    # SE via bootstrap of the weighted-median MAD (standard approximation:
    # 1.4826 * weighted MAD), inflated as in TwoSampleMR (bootstrap estimate)
    se = 1.4826 * np.sqrt(np.sum(w * (ratio - np.average(ratio, weights=w))**2)
                          / total) / np.sqrt(len(ratio))
    return beta, se

def egger(bx, by, sey):
    """Weighted MR-Egger: by = intercept + slope*bx, weights 1/se_y^2."""
    w = 1.0 / sey**2
    X = np.column_stack([np.ones_like(bx), bx])
    W = np.diag(w)
    beta_hat = np.linalg.solve(X.T @ W @ X, X.T @ W @ by)
    resid = by - X @ beta_hat
    # residual variance (NOME, multiplicative), df = n-2
    dof = len(bx) - 2
    sigma2 = np.sum(w * resid**2) / dof if dof > 0 else 1.0
    cov = sigma2 * np.linalg.inv(X.T @ W @ X)
    intcpt, slope = beta_hat
    se_int, se_slope = np.sqrt(np.diag(cov))
    return slope, se_slope, intcpt, se_int

rows = []
for gene, g in d.groupby("gene"):
    bx = g.beta_exp.values
    by = g.beta_mcp.values
    sey = g.se_mcp.values
    n = len(g)
    ratio = by / bx
    ser = g.se_ratio.values

    # ---- IVW fixed effect (Wald-ratio weighted mean) ----
    wiv = 1.0 / ser**2
    b_ivw = np.sum(wiv * ratio) / np.sum(wiv)
    se_ivw = np.sqrt(1.0 / np.sum(wiv))
    lo, hi = b_ivw - 1.96*se_ivw, b_ivw + 1.96*se_ivw
    p_ivw = 2*stats.norm.sf(abs(b_ivw/se_ivw))

    # ---- Cochran's Q ----
    Q = np.sum(wiv * (ratio - b_ivw)**2)
    Qp = stats.chi2.sf(Q, n-1) if n > 1 else 1.0

    # ---- IVW random effects (multiplicative), inflate variance by phi^2=Q/df ----
    if n > 1:
        phi2 = max(Q/(n-1), 1.0)
        se_re = se_ivw * np.sqrt(phi2)
        p_re = 2*stats.norm.sf(abs(b_ivw/se_re))
        lo_re, hi_re = b_ivw - 1.96*se_re, b_ivw + 1.96*se_re
    else:
        se_re, p_re, lo_re, hi_re = se_ivw, p_ivw, lo, hi

    # ---- weighted median ----
    if n >= 2:
        b_wm, se_wm = weighted_median(bx, by, sey)
        p_wm = 2*stats.norm.sf(abs(b_wm/se_wm))
    else:
        b_wm, se_wm, p_wm = b_ivw, se_ivw, p_ivw

    # ---- MR-Egger ----
    if n >= 3:
        b_eg, se_eg, intr, se_int = egger(bx, by, sey)
        p_eg = 2*stats.t.sf(abs(b_eg/se_eg), n-2)
        p_int = 2*stats.t.sf(abs(intr/se_int), n-2)
    else:
        b_eg=se_eg=p_eg=intr=se_int=p_int=np.nan

    rows.append(dict(gene=gene, k=n,
        beta_IVW=b_ivw, se_IVW=se_ivw, IVW_LO=lo, IVW_HI=hi, p_IVW=p_ivw,
        Q=Q, Qp=Qp,
        beta_RE=b_ivw, se_RE=se_re, RE_LO=lo_re, RE_HI=hi_re, p_RE=p_re,
        beta_WM=b_wm, se_WM=se_wm, p_WM=p_wm,
        beta_Egger=b_eg, se_Egger=se_eg, p_Egger=p_eg,
        Egger_intercept=intr, se_intercept=se_int, Egger_int_p=p_int))

res = pd.DataFrame(rows)
pd.set_option("display.width", 200)
res.to_csv(OUT, index=False)

# ---- validation against the stored OR-based file ----
old = pd.read_csv("/home/user/pain_mr/03_results/multi_snp_mr_results.csv").set_index("gene")
print("=== Recomputed beta-scale estimates ===")
for _, r in res.iterrows():
    print("%-7s k=%d beta_IVW=%.4f (%.4f to %.4f) p=%.2e | RE p=%.3g | WM b=%.4f | Egger int p=%s"
          % (r.gene, r.k, r.beta_IVW, r.IVW_LO, r.IVW_HI, r.p_IVW, r.p_RE,
             r.beta_WM, ("%.3f"%r.Egger_int_p) if pd.notna(r.Egger_int_p) else "NA"))
print("\n=== Cross-check: exp(beta) vs stored OR ===")
for _, r in res.iterrows():
    stored = old.loc[r.gene, "IVW_OR"]
    print("%-7s exp(beta)=%.5f  stored OR=%.5f  match=%s"
          % (r.gene, np.exp(r.beta_IVW), stored,
             np.isclose(np.exp(r.beta_IVW), stored, atol=2e-4)))
print("\nsaved:", OUT)
