import json, urllib.request, csv, os
BASE="https://eqtlgen.molgeniscloud.org/api/v2/metabrain_cis_eqtl_v2"
genes=["NLRP3","NLRP1","NLRC4","AIM2","NLRP6","NLRP12","MEFV","PYCARD",
"CASP1","CASP4","CASP5","CASP8","GSDMD","GSDME","GSDMA","GSDMB","GSDMC",
"IL1B","IL1A","IL18","IL18R1","IL1R1","IL1RN","IL1RAP",
"P2RX7","P2RX4","PANX1","TLR4","TLR2","MYD88","TXNIP",
"NFKB1","NFKB2","RELA","REL","RELB","TNF","TNFRSF1A","TNFRSF1B"]
gin=",".join(genes)
url=f"{BASE}?pageSize=10000&q=NrDatasets==16;GeneSymbol=in=({gin})"
with urllib.request.urlopen(url,timeout=60) as f:
    d=json.load(f)
items=d["items"]
print("下载记录:",len(items),"涉及基因:",len(set(i['GeneSymbol'] for i in items)))
os.makedirs("/home/user/pain_mr/01_data_raw/metabrain",exist_ok=True)
cols=["GeneSymbol","SNP","SNPChr","SNPPos","SNPAlleles","SNPEffectAllele","MetaP","MetaBeta","MetaSE","qval","QTLRank","Brainregion"]
with open("/home/user/pain_mr/01_data_raw/metabrain/inflammasome_cis_eqtl.csv","w",newline="") as fp:
    w=csv.writer(fp); w.writerow(cols)
    for i in items: w.writerow([i[c] for c in cols])
print("已保存 inflammasome_cis_eqtl.csv")
