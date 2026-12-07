#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch covariate GWAS associations for MVMR (Reviewer #8)."""
import requests, pandas as pd, time, os

tok = open("/home/user/.doubao/agent_mode/workspace/opengwas_token.txt").read().strip()
H = {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}
URL = "https://api.opengwas.io/api/associations"

COV = {"BMI": "ukb-b-19953", "Height": "ukb-b-10787",
       "Smoking": "ukb-b-20175", "Education": "ieu-a-1239",
       "Lymphocyte": "ebi-a-GCST004629"}

snp = pd.read_csv("/home/user/pain_mr/03_results/multi_snp_snp_detail.csv")
outdir = "/home/user/pain_mr/01_data_raw/mvmr"
os.makedirs(outdir, exist_ok=True)

def get(variants, gid):
    for a in range(8):
        try:
            r = requests.post(URL, headers=H, json={"variant": variants, "id": gid}, timeout=60)
            if r.status_code == 200:
                return pd.DataFrame(r.json())
            if r.status_code == 429:
                time.sleep(20); continue
        except Exception:
            pass
        time.sleep(3)
    return pd.DataFrame()

for gene in ["ILRUN", "TRAF3", "NLRX1", "ITPR3"]:
    g = snp[snp.gene == gene]
    variants = g.rsid.tolist()
    frames = []
    for cname, cid in COV.items():
        if gene != "TRAF3" and cname == "Lymphocyte":
            continue
        d = get(variants, cid)
        if len(d):
            d = d[["rsid", "beta", "se"]].rename(
                columns={"beta": f"beta_{cname}", "se": f"se_{cname}"})
            frames.append(d)
        print(f"{gene} {cname}: {len(d)} SNP", flush=True)
    m = g[["rsid", "beta_exp", "se_exp", "beta_mcp", "se_mcp"]]
    for d in frames:
        m = m.merge(d, on="rsid", how="inner")
    m.to_csv(f"{outdir}/{gene}_mvmr_input.csv", index=False)
    print(f"== {gene}: 完整重叠 {len(m)} SNP, 暴露数(含表达) "
          f"{sum('beta_' in c for c in m.columns if c not in ['beta_exp','beta_mcp'])+1}\n",
          flush=True)
