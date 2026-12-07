#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract Young 2019 primary human microglia cis-eQTL (independent of MetaBrain)
for the three core genes via remote tabix (GRCh38), +/-1 Mb window.
"""
import pysam, pandas as pd, time

URL = ("https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000031/"
       "QTD000559/QTD000559.all.tsv.gz")
genes = {
    "ILRUN":  ("6",  34587281, 34696884, "ENSG00000196821"),
    "NLRX1":  ("11", 119166481, 119184017, "ENSG00000160703"),
    "TRAF3":  ("14", 102777326, 102911500, "ENSG00000131323"),
}
cols = ["molecular_trait_id","chromosome","position","ref","alt","variant",
        "ma_samples","maf","pvalue","beta","se","type","ac","an","r2",
        "molecular_trait_object_id","gene_id","median_tpm","rsid"]

def open_tabix(retries=40):
    for k in range(retries):
        try:
            return pysam.TabixFile(URL)
        except OSError:
            print("open throttled, wait %d (%d/%d)" % (70, k+1, retries))
            time.sleep(70)
    raise RuntimeError("could not open after retries")

tb = open_tabix()
out = "/home/user/pain_mr/01_data_raw/external_brain/microglia_eQTL_core.tsv"
first = True
for name, (chrom, gs, ge, ensg) in genes.items():
    lo, hi = max(gs-1_000_000, 1), ge+1_000_000
    rows = []
    for k in range(40):
        try:
            it = tb.fetch(chrom, lo, hi)
            for rec in it:
                f = rec.split("\t")
                if f[16] == ensg:   # keep rows for the target gene only
                    rows.append(f)
            break
        except Exception as e:
            print("fetch throttled (%s), wait 70 (%d)" % (name, k+1))
            time.sleep(70)
            tb = open_tabix()
    df = pd.DataFrame(rows, columns=cols)
    for c in ["position","ma_samples","maf","pvalue","beta","se","ac","an","r2","median_tpm"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    print("%s: %d SNP-gene rows, %d unique variants, min p=%.2e"
          % (name, len(df), df.variant.nunique(),
             df.pvalue.min() if len(df) else 1))
    df.to_csv(out, sep="\t", mode="w" if first else "a",
              header=first, index=False)
    first = False
print("saved", out)
