#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Correct the pheWAS analysis (Reviewer #7): rename, deduplicate, BH-FDR."""
import pandas as pd
from scipy.stats import false_discovery_control

R = "/home/user/pain_mr/03_results"
d = pd.read_csv(f"{R}/core_phemar_full.csv")
print("原始关联数:", len(d))

# 1) remove the blood eQTL entries themselves (they define the exposure, not
#    independent pleiotropy outcomes) and keep real GWAS phenotypes
out = d[~d.id.astype(str).str.startswith("eqtl-")].copy()
print("去除暴露自身eQTL后:", len(out))

# 2) deduplicate: same (target, rsid, trait) from multiple GWAS sources ->
#    keep the record with the largest sample size
out = out.sort_values("n", ascending=False).drop_duplicates(
    subset=["target", "rsid", "trait"], keep="first")
print("按(靶点,SNP,表型)去重后:", len(out))

# 3) BH-FDR across all retained associations
out["p_BH"] = false_discovery_control(out.p.values, method="bh")
out = out.sort_values(["target", "p_BH"]).reset_index(drop=True)

out.to_csv(f"{R}/phewas_corrected.csv", index=False)

print("\n=== 校正后结果 ===")
for g in out.target.unique():
    s = out[out.target == g]
    print(f"{g}: 去重后 {len(s)} 关联, 名义p<.05 {sum(s.p<0.05)}, "
          f"BH-FDR显著 {sum(s.p_BH<0.05)}, 最小BH={s.p_BH.min():.2e}")
print("\nFDR显著的表型(若有):")
sig = out[out.p_BH < 0.05]
print(sig[["target", "rsid", "trait", "beta", "p", "p_BH"]].head(20).to_string(index=False)
      if len(sig) else "无")
