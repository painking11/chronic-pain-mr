import pysam, pandas as pd, os, warnings
warnings.filterwarnings("ignore")
URL="https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000025/QTD000434/QTD000434.all.tsv.gz"
COLS=["molecular_trait_id","chromosome","position","ref","alt","variant","ma_samples",
      "maf","pvalue","beta","se","type","ac","an","r2","obj","gene_id","tpm","rsid"]
genes={"ILRUN":("6",34587281,34696884,"ENSG00000196821"),
       "TRAF3":("14",102777326,102911500,"ENSG00000131323"),
       "NLRX1":("11",119166481,119184017,"ENSG00000160703"),
       "ITPR3":("6",33620331,33696575,"ENSG00000096433")}
PAD=200000
tb=pysam.TabixFile(URL)
outdir="/home/user/pain_mr/01_data_raw/brain_coloc"
os.makedirs(outdir,exist_ok=True)
for g,(chrom,s,e,ensg) in genes.items():
    rows=[]
    for r in tb.fetch(chrom,max(0,s-PAD),e+PAD):
        f=r.split("\t")
        if f[0]==ensg and f[18].startswith("rs") and f[11]=="SNP":
            rows.append(f)
    df=pd.DataFrame(rows,columns=COLS)
    df=df.drop_duplicates("rsid")
    df.to_csv(f"{outdir}/{g}_brain_eqtl.tsv",sep="\t",index=False)
    print(g,"脑eQTL区域SNP:",len(df))
