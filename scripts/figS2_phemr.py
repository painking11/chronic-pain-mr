#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure S2: pheWAS pleiotropy scan of the ILRUN and TRAF3 lead instruments."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np, re
from matplotlib.patches import Patch

NAVY="#1A2B4A"; AMBER="#C8861A"; STEEL="#3E5C82"; GREY="#9AA3B0"; RED="#B23A3A"
plt.rcParams["font.family"]="DejaVu Sans"; plt.rcParams["svg.fonttype"]="none"

p=pd.read_csv("/home/user/pain_mr/03_results/phewas_corrected.csv")

def cat(t):
    t=str(t).lower()
    if re.search("pain|neuralg|arthrit|rheumat|musculoskel|back|joint",t): return ("Pain / musculoskeletal",AMBER)
    if re.search("height|weight|mass|circumference|body|fat|bmi|metabolic rate|grip|bone|lean|stature",t): return ("Anthropometric",STEEL)
    if re.search("inflamm|cytokine|interleukin|immune|leukocyte|white blood|c-reactive|lymph|platelet",t): return ("Immune / inflammatory",RED)
    if re.search("diabet|glucose|insulin|lipid|cholesterol|blood pressure|cardio|coronary|heart|vascular|protein",t): return ("Cardiometabolic",GREY)
    return ("Other",GREY)

def short(t):
    t=re.sub(r"\(UKB data field [0-9]+\)","",t)
    t=re.sub(r"\((Firth|SPA) correction\)","",t)
    return t.strip()

def select(rsid):
    d=p[p.rsid==rsid].drop_duplicates(subset=["trait"]).copy()
    d=d[~d.trait.str.startswith("ENSG")]
    _res=d.trait.map(cat)
    d["cat"]=[x[0] for x in _res]; d["col"]=[x[1] for x in _res]
    parts=[]
    quota={"Pain / musculoskeletal":4,"Anthropometric":4,
           "Immune / inflammatory":4,"Cardiometabolic":4,"Other":2}
    for c,n in quota.items():
        parts.append(d[d.cat==c].sort_values("p").head(n))
    s=pd.concat(parts).drop_duplicates(subset=["trait"])
    s["lab"]=s.trait.map(short)
    return s.sort_values("beta").reset_index(drop=True)

panels=[("ILRUN lead variant (rs3800461)",select("rs3800461")),
        ("TRAF3 lead variant (rs3803286)",select("rs3803286"))]

fig,axes=plt.subplots(2,1,figsize=(12,0.46*(len(panels[0][1])+len(panels[1][1]))+3.2),dpi=300)
for ax,(title,s) in zip(axes,panels):
    y=np.arange(len(s))
    ax.barh(y,s.beta,color=s.col,edgecolor="white",height=.7,zorder=3)
    ax.axvline(0,color=NAVY,lw=1.2)
    ax.set_yticks(y); ax.set_yticklabels(s.lab,fontsize=9.5,color="#1F2937")
    xmax=max(abs(s.beta.min()),abs(s.beta.max()))*1.18
    ax.set_xlim(-xmax,xmax)
    for yi,b in enumerate(s.beta):
        ax.text(b+(xmax*0.02 if b>=0 else -xmax*0.02),yi,"%.3f"%b,va="center",
                ha="left" if b>=0 else "right",fontsize=8.6,color="#374151")
    ax.set_title(title,fontsize=12,color=NAVY,fontweight="bold",loc="left",pad=8)
    ax.spines[["top","right"]].set_visible(False)
axes[-1].set_xlabel("Per-allele association (beta) across the OpenGWAS phenome",fontsize=11,color=NAVY)

handles=[Patch(color=c,label=l) for l,c in
         [("Pain / musculoskeletal",AMBER),("Anthropometric",STEEL),
          ("Immune / inflammatory",RED),("Cardiometabolic / other",GREY)]]
fig.legend(handles=handles,frameon=False,fontsize=9.5,loc="upper center",ncol=4,
           bbox_to_anchor=(0.5,0.945))
fig.suptitle("pheWAS pleiotropy scan of the core-gene lead instruments",
             fontsize=14,fontweight="bold",color=NAVY,y=0.995)
plt.tight_layout(rect=[0,0.02,1,0.93])
for ext in ("png","svg"):
    fig.savefig("/home/user/pain_mr/04_figures/FigureS2_phemr.%s"%ext,
                bbox_inches="tight",facecolor="white")
print("saved Figure S2 (pheWAS, two panels)")
