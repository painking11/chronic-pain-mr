#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract NLRX1 & TRAF3 Young 2019 microglia cis-eQTL (append, keep ILRUN)."""
import pysam, pandas as pd, time

URL = ("https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000031/"
       "QTD000559/QTD000559.all.tsv.gz")
genes = {
    "NLRX1":  ("11", 119166481, 119184017, "ENSG00000160703"),
    "TRAF3":  ("14", 102777326, 102911500, "ENSG00000131323"),
}
cols = ["molecular_trait_id","chromosome","position","ref","alt","variant",
        "ma_samples","maf","pvalue","beta","se","type","ac","an","r2",
        "molecular_trait_object_id","gene_id","median_tpm","rsid"]
out = "/home/user/pain_mr/01_data_raw/external_brain/microglia_eQTL_core.tsv"

def open_tb(retries=30):
    for k in range(retries):
        try:
            return pysam.TabixFile(URL)
        except OSError:
            print("open wait 60 (%d)" % (k+1)); time.sleep(60)
    raise RuntimeError("open failed")

tb = open_tb()
for name, (chrom, gs, ge, ensg) in genes.items():
    lo, hi = max(gs-1_000_000, 1), ge+1_000_000
    rows = []
    for k in range(30):
        try:
            for rec in tb.fetch(chrom, lo, hi):
                f = rec.split("\t")
                if f[16] == ensg:
                    rows.append(f)
            break
        except Exception:
            print("fetch wait %s (%d)" % (name, k+1)); time.sleep(60)
            tb = open_tb()
    df = pd.DataFrame(rows, columns=cols)
    for c in ["position","ma_samples","maf","pvalue","beta","se","ac","an","r2","median_tpm"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    print("%s: %d rows, %d variants, min p=%.2e"
          % (name, len(df), df.variant.nunique(),
             df.pvalue.min() if len(df) else 1))
    df.to_csv(out, sep="\t", mode="a", header=False, index=False)
print("appended")
