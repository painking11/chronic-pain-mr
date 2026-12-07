#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify target biology & drugs via Open Targets (Reviewer #11)."""
import requests, datetime
import pandas as pd

URL = "https://api.platform.opentargets.org/api/v4/graphql"
GENES = {"ILRUN": "ENSG00000196821", "TRAF3": "ENSG00000131323",
         "NLRX1": "ENSG00000160703"}

QUERY = """
query t($id: String!) {
  target(ensemblId: $id) {
    approvedSymbol
    approvedName
    targetClass { label }
    drugAndClinicalCandidates {
      count
      rows {
        maxClinicalStage
        drug { name drugType
          mechanismsOfAction { rows { actionType mechanismOfAction } } }
      }
    }
  }
}
"""

rows = []
for sym, ensg in GENES.items():
    r = requests.post(URL, json={"query": QUY if False else QUERY,
                                 "variables": {"id": ensg}}, timeout=90)
    t = r.json()["data"]["target"]
    classes = sorted({c["label"] for c in t.get("targetClass", [])})
    cand = t["drugAndClinicalCandidates"]
    print(f"\n=== {sym} ===")
    print("名称:", t["approvedName"])
    print("Open Targets 靶类别:", classes or "（未标注）")
    print("直接药物/临床候选数:", cand["count"])
    seen = {}
    for row in cand["rows"]:
        d = row["drug"]
        for m in d["mechanismsOfAction"]["rows"]:
            seen[d["name"]] = (m["actionType"], m["mechanismOfAction"],
                               row["maxClinicalStage"], d["drugType"])
    for name, (at, moa, stage, dt) in list(seen.items())[:10]:
        print(f"  {name} [{stage}, {dt}] action={at} | {moa}")
    rows.append({"gene": sym, "approved_name": t["approvedName"],
                 "target_classes": ";".join(classes),
                 "n_direct_drugs": cand["count"],
                 "drugs": ";".join(sorted(seen.keys()))})

out = pd.DataFrame(rows)
out["query_date"] = datetime.date.today().isoformat()
out["resource"] = "Open Targets Platform GraphQL API"
out.to_csv("/home/user/pain_mr/03_results/opentargets_verification.csv", index=False)
print("\nsaved opentargets_verification.csv")
