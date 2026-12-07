import requests, pandas as pd, os, time
from concurrent.futures import ThreadPoolExecutor, as_completed
tok=open("/home/user/.doubao/agent_mode/workspace/opengwas_token.txt").read().strip()
H={"Authorization":"Bearer "+tok,"Content-Type":"application/json"}
URL="https://api.opengwas.io/api/associations"
coords=pd.read_csv("/home/user/pain_mr/01_data_raw/metabrain/core_gene_coords.csv")
rdir="/home/user/pain_mr/01_data_raw/coloc_regions"
BATCH=25
def fetch(row):
    gene=row.gene; ensg=row.ensg
    d=pd.read_csv(os.path.join(rdir,f"{gene}_mcp.csv"))
    snps=d.rsid.tolist(); out=[]
    for b in range(0,len(snps),BATCH):
        payload={"variant":snps[b:b+BATCH],"id":f"eqtl-a-{ensg}"}
        for a in range(10):
            try:
                r=requests.post(URL,headers=H,json=payload,timeout=15)
                if r.status_code==200: out.extend(r.json());break
                if r.status_code==429: time.sleep(20);continue
            except Exception: pass
            time.sleep(1)
    if not out: return gene,None
    eq=pd.DataFrame(out)[["rsid","beta","se","p","eaf"]].rename(
        columns={"beta":"beta_eq","se":"se_eq","p":"p_eq","eaf":"maf_eq"})
    m=d.merge(eq,on="rsid").dropna(subset=["beta_eq","maf_eq"])
    m=m[m.maf_eq>0.01]
    m.to_csv(os.path.join(rdir,f"{gene}_merged.csv"),index=False)
    return gene,len(m)
with ThreadPoolExecutor(max_workers=4) as ex:
    futs={ex.submit(fetch,row):row.gene for _,row in coords.iterrows()}
    for f in as_completed(futs):
        gene,n=f.result(); print(gene,"共有SNP:",n,flush=True)
