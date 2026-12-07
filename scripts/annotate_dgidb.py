import json, urllib.request, csv, time
import pandas as pd
scan=pd.read_csv("/home/user/pain_mr/03_results/mcp_genome_wide_scan.csv")
sig=scan[scan.p_BH<0.05].drop_duplicates("GeneSymbol")
genes=sig.GeneSymbol.tolist()
print("显著基因:",len(genes))
URL="https://dgidb.org/api/graphql"
def query(gs):
    q="{ genes(names:["+",".join('"%s"'%g for g in gs)+"]) { nodes { name geneCategories { name } interactions { drug { name } } } } }"
    data=json.dumps({"query":q}).encode()
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL,data,{"Content-Type":"application/json"}),timeout=60) as f:
                return json.load(f)
        except Exception as e:
            time.sleep(2)
    raise RuntimeError("query failed")
rows={}
for i in range(0,len(genes),80):
    d=query(genes[i:i+80])
    for n in d["data"]["genes"]["nodes"]:
        cats=sorted(set(c["name"] for c in n["geneCategories"]))
        drugs=sorted(set(x["drug"]["name"] for x in n["interactions"]))
        rows[n["name"]]=(cats,drugs)
out=[]
for g in genes:
    cats,drugs=rows.get(g,([],[]))
    out.append({"gene":g,"in_dgidb":g in rows,
                "categories":";".join(cats),"n_drugs":len(drugs),
                "drugs":";".join(drugs[:30])})
ann=pd.DataFrame(out)
merged=sig[["GeneSymbol","rsid","QTLRank","OR","b_wald","p_wald","p_BH"]].merge(ann,left_on="GeneSymbol",right_on="gene")
merged.to_csv("/home/user/pain_mr/03_results/mcp_sig_dgidb_annotation.csv",index=False)
print("DGIdb可成药(有分类)基因数:",sum(merged.categories!=""),
      "| 有已知药物:",sum(merged.n_drugs>0))
print("\n=== 有明确可成药分类且有药物的核心靶点 ===")
core=merged[(merged.categories!="")&(merged.n_drugs>0)].sort_values("p_wald")
for _,r in core.head(25).iterrows():
    print(f"{r.GeneSymbol:10s} OR={r.OR:.3f} FDR={r.p_BH:.2e} [{r.categories}] 药物数={r.n_drugs}")
