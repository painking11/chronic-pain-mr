#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract three core-gene cis regions (EUR samples only) from the 1000G phase3
hg19 VCF via remote tabix, writing small local VCFs for PLINK conversion.
"""
import pysam, os

BASE = "http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502"
OUTDIR = "/home/user/pain_mr/01_data_raw/ld_ref/regions"
os.makedirs(OUTDIR, exist_ok=True)

eur = set(open("/home/user/pain_mr/01_data_raw/ld_ref/eur_ids.txt").read().split())

# gene -> (chrom number, hg19 start/end with +/-1 Mb flank)
regions = {
    "ILRUN": (6,  33555065, 35664636),
    "NLRX1": (11, 118037277, 120054725),
    "TRAF3": (14, 102243813, 104377837),
}

for gene, (chrom, start, end) in regions.items():
    url = ("%s/ALL.chr%d.phase3_shapeit2_mvncall_integrated_v5b.20130502."
           "genotypes.vcf.gz" % (BASE, chrom))
    vcf = pysam.VariantFile(url)

    # Keep all samples in the small region VCF; PLINK will filter to EUR.
    hdr = vcf.header

    out_path = os.path.join(OUTDIR, "%s_region.vcf.gz" % gene)
    with pysam.VariantFile(out_path, "w", header=hdr) as out:
        nrec = 0
        for rec in vcf.fetch(str(chrom), start, end):
            # drop multi-allelic/non-biallelic and non-SNP for clean PLINK handling
            if len(rec.alleles) != 2 or any(len(a) != 1 for a in rec.alleles):
                continue
            out.write(rec)
            nrec += 1
    print("%-6s chr%d:%d-%d  biallelic SNPs=%d  -> %s"
          % (gene, chrom, start, end, nrec, out_path))
print("done")
