import pysam, pandas as pd, os, warnings
warnings.filterwarnings("ignore")
URL="https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000008/QTD000075/QTD000075.all.tsv.gz"
COLS=["molecular_trait_id","chromosome","position","ref","alt","variant","ma_samples",
      "maf","pvalue","beta","se","type","ac","an","r2","obj","gene_id","tpm","rsid"]
genes={"ILRUN":("6",34587281,34696884,"ENSG00000196821"),
       "TRAF3":("14",102777326,102911500,"ENSG00000131323")}
PAD=100000
tb=pysam.TabixFile(URL)
outdir="/home/user/pain_mr/01_data_raw/brain_coloc"
for g,(chrom,s,e,ensg) in genes.items():
    rows=[r.split("\t") for r in tb.fetch(chrom,max(0,s-PAD),e+PAD)]
    rows=[f for f in rows if f[0]==ensg and f[18].startswith("rs") and f[11]=="SNP"]
    df=pd.DataFrame(rows,columns=COLS).drop_duplicates("rsid")
    df.to_csv(f"{outdir}/{g}_commonmind_eqtl.tsv",sep="\t",index=False)
    print("CommonMind",g,"SNP:",len(df))
