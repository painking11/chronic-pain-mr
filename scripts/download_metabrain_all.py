import json, urllib.request, csv, os, time
BASE="https://eqtlgen.molgeniscloud.org/api/v2/metabrain_cis_eqtl_v2"
all_items=[]; start=0; total=None
while True:
    url=f"{BASE}?pageSize=100&start={start}"
    d=None
    for attempt in range(8):
        try:
            with urllib.request.urlopen(url,timeout=60) as f:
                d=json.load(f); break
        except Exception:
            time.sleep(2)
    if d is None: raise RuntimeError(f"start {start} 持续失败")
    if total is None: total=d["total"]
    all_items.extend(d["items"])
    if start%2000==0: print(f"start {start}: 累计 {len(all_items)}/{total}")
    start+=100
    if len(all_items)>=total: break
print("总记录:",len(all_items),"独立基因:",len(set(i['GeneSymbol'] for i in all_items)),
      "独立SNP:",len(set(i['SNP'] for i in all_items)))
cols=["GeneSymbol","Gene","SNP","SNPChr","SNPPos","SNPAlleles","SNPEffectAllele","MetaP","MetaBeta","MetaSE","qval","QTLRank","NrDatasets","Brainregion"]
with open("/home/user/pain_mr/01_data_raw/metabrain/metabrain_full_cis.csv","w",newline="") as fp:
    w=csv.writer(fp); w.writerow(cols)
    for i in all_items: w.writerow([i.get(c) for c in cols])
print("已保存 metabrain_full_cis.csv")
# 同时统计 NrDatasets==16 子集
s16=[i for i in all_items if i["NrDatasets"]==16]
print("NrDatasets==16 记录:",len(s16),"独立基因:",len(set(i['GeneSymbol'] for i in s16)))
