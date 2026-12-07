#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the complete 316-gene supplementary table (Reviewer #5)."""
import pandas as pd

R = "/home/user/pain_mr/03_results"
base = pd.read_csv(f"{R}/mcp_sig_dgidb_annotation.csv")  # 316 genes

# blood (eQTLGen) colocalization PP.H4
blood = pd.read_csv(f"{R}/core_coloc_results.csv")[["gene", "PP.H4"]]
blood = blood.rename(columns={"PP.H4": "blood_PP_H4"})

# brain (ROSMAP, CMC) colocalization
ros = pd.read_csv(f"{R}/brain_coloc_results.csv")[["gene", "PP.H4"]] \
    .rename(columns={"PP.H4": "ROSMAP_PP_H4"})
cmc = pd.read_csv(f"{R}/commonmind_coloc_results.csv")[["gene", "PP.H4"]] \
    .rename(columns={"PP.H4": "CMC_PP_H4"})

# SMR (heidi now available)
smr = pd.read_csv(f"{R}/heidi_summary.csv")[["gene", "p_SMR", "p_HEIDI"]]

# multi-SNP MR beta
beta = pd.read_csv(f"{R}/multi_snp_mr_beta.csv")

t = base.drop(columns=["gene"]).rename(columns={"GeneSymbol": "gene", "b_wald": "wald_beta",
                         "p_wald": "wald_p", "p_BH": "wald_BH"})
keep = ["gene", "rsid", "QTLRank", "wald_beta", "OR", "wald_p", "wald_BH",
        "in_dgidb", "categories", "n_drugs", "drugs"]
t = t[keep]
for d in (blood, ros, cmc, smr):
    t = t.merge(d, on="gene", how="left")

# multi-SNP IVW beta
ivw = beta[["gene", "beta_IVW"]].rename(columns={"beta_IVW": "multiSNP_IVW_beta"})
t = t.merge(ivw, on="gene", how="left")

t = t.sort_values("wald_BH").reset_index(drop=True)
t["core_priority"] = t.gene.isin(["ILRUN", "TRAF3", "NLRX1"])
out = f"{R}/supp_table_316_genes.csv"
t.to_csv(out, index=False)
print("saved", out, "行数:", len(t))
print("有血液共定位:", t.blood_PP_H4.notna().sum(),
      " 有SMR:", t.p_SMR.notna().sum(),
      " 核心:", t.core_priority.sum())
print(t[t.core_priority][["gene", "wald_BH", "blood_PP_H4",
                          "ROSMAP_PP_H4", "p_HEIDI", "categories"]].to_string(index=False))
