#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Functional enrichment of 316 FDR genes (Reviewer #12) via Enrichr API."""
import requests, time, json
import pandas as pd

BASE = "https://maayanlab.cloud/Enrichr"
sig = pd.read_csv("/home/user/pain_mr/03_results/mcp_sig_dgidb_annotation.csv")
genes = sorted(sig.GeneSymbol.unique().tolist())
print("提交基因数:", len(genes))

LIBS = ["GO_Biological_Process_2023", "Reactome_2022", "KEGG_2021_Human",
        "MSigDB_Hallmark_2020", "CellMarker_Augmented_2021",
        "PanglaoDB_Augmented_2021", "Human_Gene_Atlas"]

# 1) submit list
r = requests.post(f"{BASE}/addList", files={
    "list": (None, "\n".join(genes)),
    "description": (None, "316 MCP FDR genes")}, timeout=90)
uid = r.json()["userListId"]
print("userListId:", uid)

# 2) query each library
all_rows = []
for lib in LIBS:
    for a in range(5):
        e = requests.get(f"{BASE}/enrich",
                         params={"userListId": uid, "backgroundType": lib}, timeout=90)
        if e.status_code == 200 and lib in e.json():
            break
        time.sleep(3)
    for rec in e.json().get(lib, []):
        rank, term, p, z, comb, overlap_genes, adjp = rec[0], rec[1], rec[2], rec[3], rec[4], rec[5], rec[6]
        all_rows.append({"library": lib, "rank": rank, "term": term,
                         "pvalue": p, "adj_pvalue": adjp, "combined_score": comb,
                         "overlap_genes": ";".join(overlap_genes),
                         "n_overlap": len(overlap_genes)})

res = pd.DataFrame(all_rows)
res.to_csv("/home/user/pain_mr/03_results/functional_enrichment.csv", index=False)
print("\n=== 各库 FDR<0.05 富集条目数 ===")
for lib in LIBS:
    s = res[(res.library == lib) & (res.adj_pvalue < 0.05)]
    print(f"{lib}: {len(s)} 显著")
