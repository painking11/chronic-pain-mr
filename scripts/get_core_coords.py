import json, urllib.request, csv, time
core=["TYRO3","TRAF3","STAT6","NLRX1","ILRUN","LATS1","MST1","DPP4","SORT1",
"MAPK8IP1","BSN","ITPR3","GNA12","ECM1","BAK1","MST1R","PACSIN3","CSPG5"]
rows=[]
for g in core:
    url=f"https://grch37.rest.ensembl.org/lookup/symbol/homo_sapiens/{g}?content-type=application/json"
    for a in range(5):
        try:
            with urllib.request.urlopen(url,timeout=30) as f: d=json.load(f);break
        except Exception: time.sleep(2)
    rows.append({"gene":g,"ensg":d["id"],"chr":int(d["seq_region_name"]),
                 "start":d["start"],"end":d["end"]})
    print(g,d["id"],"chr"+d["seq_region_name"],d["start"],d["end"])
with open("/home/user/pain_mr/01_data_raw/metabrain/core_gene_coords.csv","w",newline="") as fp:
    w=csv.DictWriter(fp,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
print("已保存 core_gene_coords.csv")
