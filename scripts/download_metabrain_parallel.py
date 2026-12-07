import json, urllib.request, csv, os, time
from concurrent.futures import ThreadPoolExecutor, as_completed
BASE="https://eqtlgen.molgeniscloud.org/api/v2/metabrain_cis_eqtl_v2"
TOTAL=56894; PS=100
starts=list(range(0,TOTAL,PS))
def fetch(start):
    url=f"{BASE}?pageSize=100&start={start}"
    for attempt in range(10):
        try:
            with urllib.request.urlopen(url,timeout=45) as f:
                return json.load(f)["items"]
        except Exception:
            time.sleep(1.5)
    raise RuntimeError(f"start {start} failed")
all_items=[]; done=0
t0=time.time()
with ThreadPoolExecutor(max_workers=16) as ex:
    futs={ex.submit(fetch,s):s for s in starts}
    for fut in as_completed(futs):
        all_items.extend(fut.result()); done+=1
        if done%50==0: print(f"{done}/{len(starts)} 页, {time.time()-t0:.0f}s")
print("总记录:",len(all_items),"独立基因:",len(set(i['GeneSymbol'] for i in all_items)),
      "独立SNP:",len(set(i['SNP'] for i in all_items)),"耗时:%.0fs"%(time.time()-t0))
cols=["GeneSymbol","Gene","SNP","SNPChr","SNPPos","SNPAlleles","SNPEffectAllele","MetaP","MetaBeta","MetaSE","qval","QTLRank","NrDatasets","Brainregion"]
with open("/home/user/pain_mr/01_data_raw/metabrain/metabrain_full_cis.csv","w",newline="") as fp:
    w=csv.writer(fp); w.writerow(cols)
    for i in all_items: w.writerow([i.get(c) for c in cols])
s16=[i for i in all_items if i["NrDatasets"]==16]
print("NrDatasets==16:",len(s16),"记录,",len(set(i['GeneSymbol'] for i in s16)),"基因")
print("已保存 metabrain_full_cis.csv")
