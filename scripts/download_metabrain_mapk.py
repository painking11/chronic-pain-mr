import json, urllib.request, csv, os
BASE="https://eqtlgen.molgeniscloud.org/api/v2/metabrain_cis_eqtl_v2"
genes=["MAPK1","MAPK3","MAPK4","MAPK6","MAPK7","MAPK8","MAPK9","MAPK10","MAPK11","MAPK12","MAPK13","MAPK14","MAPK15",
"MAP2K1","MAP2K2","MAP2K3","MAP2K4","MAP2K5","MAP2K6","MAP2K7",
"MAP3K1","MAP3K2","MAP3K3","MAP3K4","MAP3K5","MAP3K7","MAP3K8","MAP3K11","MAP3K12","MAP3K13","MAP3K14",
"RAF1","BRAF","ARAF","DUSP1","DUSP2","DUSP4","DUSP5","DUSP6","DUSP8","DUSP10","DUSP16"]
gin=",".join(genes)
url=f"{BASE}?pageSize=10000&q=NrDatasets==16;GeneSymbol=in=({gin})"
with urllib.request.urlopen(url,timeout=60) as f:
    d=json.load(f)
items=d["items"]
print("下载记录:",len(items),"涉及基因:",len(set(i['GeneSymbol'] for i in items)))
os.makedirs("/home/user/pain_mr/01_data_raw/metabrain",exist_ok=True)
cols=["GeneSymbol","SNP","SNPChr","SNPPos","SNPAlleles","SNPEffectAllele","MetaP","MetaBeta","MetaSE","qval","QTLRank","Brainregion"]
with open("/home/user/pain_mr/01_data_raw/metabrain/mapk_cis_eqtl.csv","w",newline="") as fp:
    w=csv.writer(fp); w.writerow(cols)
    for i in items:
        w.writerow([i[c] for c in cols])
print("已保存 mapk_cis_eqtl.csv")
