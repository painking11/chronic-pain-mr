#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Round-2 enrichment (Reviewer #12):
- Split 316 FDR genes into risk (155) and protective (161) directions.
- Use a brain-expressed background (the 8,009 screened brain cis-eQTL genes),
  not the whole-genome Enrichr default.
- Hypergeometric test per term, BH correction within each set x library.
"""
import os
import numpy as np
import pandas as pd
from scipy.stats import hypergeom
from statsmodels.stats.multitest import multipletests

R = "/home/user/pain_mr"
LIB_DIR = f"{R}/01_data_raw/enrichr_libs"
LIBS = ["GO_Biological_Process_2023", "Reactome_2022", "KEGG_2021_Human",
        "MSigDB_Hallmark_2020", "CellMarker_Augmented_2021",
        "PanglaoDB_Augmented_2021", "Human_Gene_Atlas"]

# background and gene sets
scan = pd.read_csv(f"{R}/03_results/mcp_genome_wide_scan.csv")
background = set(scan.GeneSymbol.unique())
sig = pd.read_csv(f"{R}/03_results/mcp_sig_dgidb_annotation.csv")
lead = sig.sort_values("p_BH").groupby("GeneSymbol").head(1)
all316 = set(lead.GeneSymbol)
risk = set(lead[lead.b_wald > 0].GeneSymbol)
prot = set(lead[lead.b_wald < 0].GeneSymbol)
print("background:", len(background), "| all:", len(all316),
      "| risk:", len(risk), "| protective:", len(prot))

sets = {"All_316": all316, "Risk_155": risk, "Protective_161": prot}


def parse_lib(path):
    terms = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2:
                continue
            term = parts[0].strip()
            genes = {g.strip().upper() for g in parts[1:] if g.strip()}
            if term:
                terms[term] = genes
    return terms


N = len(background)
rows = []
for lib in LIBS:
    lib_terms = parse_lib(f"{LIB_DIR}/{lib}.txt")
    for set_name, gene_set in sets.items():
        n = len(gene_set)
        local = []
        for term, tgenes in lib_terms.items():
            K = len(tgenes & background)
            k = len(tgenes & gene_set)
            if k == 0 or K == 0:
                continue
            p = hypergeom.sf(k - 1, N, K, n)
            local.append([lib, set_name, term, k, K, n, N, p,
                          ";".join(sorted(tgenes & gene_set))])
        if not local:
            continue
        pvals = [r[7] for r in local]
        qvals = multipletests(pvals, method="fdr_bh")[1]
        for r, q in zip(local, qvals):
            rows.append(r + [q])

out = pd.DataFrame(rows, columns=[
    "library", "gene_set", "term", "k_overlap", "K_term_in_background",
    "n_input", "N_background", "p_value", "overlap_genes", "BH_q"])
out = out.sort_values(["gene_set", "library", "p_value"])
out.to_csv(f"{R}/03_results/round2_enrichment.csv", index=False)

print("\n=== BH q<0.05 term counts by set x library ===")
piv = out[out.BH_q < 0.05].groupby(["gene_set", "library"]).size
print(piv)

print("\n=== MHC class I / antigen presentation terms (all sets) ===")
mhc = out[out.term.str.contains("MHC|Antigen", case=False, regex=True)]
print(mhc[["gene_set", "library", "term", "k_overlap", "K_term_in_background",
           "p_value", "BH_q"]].to_string(index=False))

print("\n=== Microglia-related marker-overlap terms ===")
mic = out[out.term.str.contains("microglia", case=False)]
print(mic[["gene_set", "library", "term", "k_overlap", "K_term_in_background",
           "p_value", "BH_q"]].to_string(index=False))
