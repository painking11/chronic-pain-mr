#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Map position-based PLINK variant IDs to rsIDs using the BrainMeta .esi table
(position + allele-set), then write a rsID-keyed .bim and an extraction list.
"""
import pandas as pd, os

SMR = "/home/user/pain_mr/01_data_raw/smr_data/BrainMeta_cis_eqtl_summary"
BF = "/home/user/pain_mr/01_data_raw/ld_ref/bfiles"

# gene -> chromosome
jobs = {"ILRUN": 6, "NLRX1": 11, "TRAF3": 14}

for gene, chrom in jobs.items():
    esi = pd.read_csv("%s/BrainMeta_cis_eQTL_chr%d.esi" % (SMR, chrom),
                      sep="\t", header=None,
                      names=["chr", "rsid", "cm", "pos", "A1", "A2", "freq"])
    # position + unordered allele set -> rsID
    key = {(r.pos, frozenset([r.A1, r.A2])): r.rsid for r in esi.itertuples()}

    bim_path = "%s/%s_tmp.bim" % (BF, gene)
    if not os.path.exists(bim_path):
        print("%-6s 临时bim不存在，跳过" % gene)
        continue
    bim = pd.read_csv(bim_path, sep="\t", header=None,
                      names=["chr", "varid", "cm", "pos", "A1", "A2"])
    bim["rsid"] = [key.get((r.pos, frozenset([r.A1, r.A2])))
                   for r in bim.itertuples()]
    mapped = bim[bim.rsid.notna()].copy()
    # drop any duplicated rsID after mapping (keep first)
    mapped = mapped.drop_duplicates(subset="rsid")

    # write extraction list (rsIDs), position-id extraction list, and a new
    # rsID-keyed bim (same row order as the position-id extract)
    extract = "%s/%s_extract.txt" % (BF, gene)
    mapped.rsid.to_csv(extract, index=False, header=False)
    mapped.varid.to_csv("%s/%s_extract_varid.txt" % (BF, gene),
                        index=False, header=False)
    newbim = mapped[["chr", "rsid", "cm", "pos", "A1", "A2"]]
    newbim.to_csv("%s/%s_rsid.bim" % (BF, gene), sep="\t",
                  index=False, header=False)
    print("%-6s 临时SNP=%d  映射成功=%d (%.1f%%)  未映射=%d"
          % (gene, len(bim), len(mapped), 100*len(mapped)/len(bim),
             bim.rsid.isna().sum()))
print("done")
