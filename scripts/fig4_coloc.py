#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure 4: Cross-tissue Bayesian colocalization."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd

NAVY="#1A2B4A"; AMBER="#C8861A"; STEEL="#3E5C82"; GREY="#6B7280"; LIGHT="#E8ECF2"
plt.rcParams["font.family"]="DejaVu Sans"; plt.rcParams["svg.fonttype"]="none"

blood=pd.read_csv("/home/user/pain_mr/03_results/core_coloc_results.csv").set_index("gene")
ros=pd.read_csv("/home/user/pain_mr/03_results/brain_coloc_results.csv").set_index("gene")
cmc=pd.read_csv("/home/user/pain_mr/03_results/commonmind_coloc_results.csv").set_index("gene")
win=pd.read_csv("/home/user/pain_mr/03_results/brain_coloc_window.csv")

genes=["ILRUN","TRAF3"]
datasets=[("Blood (eQTLGen)",blood,NAVY),
          ("DLPFC (ROSMAP)",ros,AMBER),
          ("DLPFC (CommonMind)",cmc,STEEL)]

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(14,6.6),dpi=300,
                           gridspec_kw={"width_ratios":[1.15,1]})

# ---- Panel A: grouped bars ----
x=np.arange(len(genes)); w=0.25
for j,(lab,df,c) in enumerate(datasets):
    vals=[df.loc[g,"PP.H4"] for g in genes]
    off=(j-1)*w
    bars=ax1.bar(x+off,vals,w,label=lab,color=c,edgecolor="white",linewidth=.8,zorder=3)
    for b,v in zip(bars,vals):
        ax1.text(b.get_x()+b.get_width()/2,v+0.02,"%.3f"%v,ha="center",
                 va="bottom",fontsize=10,color=c,fontweight="bold")
ax1.axhline(0.70,ls="--",lw=1.4,c=GREY,zorder=2)
ax1.text(1.42,0.715,"PP.H4 = 0.70",ha="right",fontsize=9.5,color=GREY)
ax1.set_xticks(x); ax1.set_xticklabels(genes,fontsize=12.5,fontweight="bold",color=NAVY)
ax1.set_ylabel("Posterior probability of shared causal variant (PP.H4)",fontsize=11,color=NAVY)
ax1.set_ylim(0,1.12); ax1.set_title("A. Colocalization across tissues",fontsize=12.5,
                                    color=NAVY,fontweight="bold",loc="left")
ax1.legend(frameon=False,fontsize=10,loc="upper right",
           bbox_to_anchor=(0.99,0.58),borderaxespad=0)
ax1.spines[["top","right"]].set_visible(False)

# ---- Panel B: window sensitivity ----
widths=[50,100,200]
xb=np.arange(len(widths)); ww=0.32
for j,(g,c) in enumerate(zip(genes,[AMBER,STEEL])):
    sub=win[win.gene==g].set_index("window_kb")
    vals=[sub.loc[k,"PP.H4"] for k in widths]
    off=(j-0.5)*ww
    bars=ax2.bar(xb+off,vals,ww,label=g,color=c,edgecolor="white",linewidth=.8,zorder=3)
    for b,v in zip(bars,vals):
        ax2.text(b.get_x()+b.get_width()/2,v+0.02,"%.3f"%v,ha="center",
                 va="bottom",fontsize=9.5,color=c,fontweight="bold")
ax2.axhline(0.70,ls="--",lw=1.4,c=GREY,zorder=2)
ax2.set_xticks(xb); ax2.set_xticklabels(["%d kb"%k for k in widths],fontsize=11,color=NAVY)
ax2.set_ylabel("PP.H4",fontsize=11,color=NAVY)
ax2.set_ylim(0,1.12); ax2.set_title("B. Window-size sensitivity (ROSMAP DLPFC)",fontsize=12.5,
                                    color=NAVY,fontweight="bold",loc="left")
ax2.legend(frameon=False,fontsize=10,loc="upper right")
ax2.spines[["top","right"]].set_visible(False)

fig.suptitle("Tissue-specific colocalization of ILRUN and TRAF3 cis-eQTL with chronic pain",
             fontsize=14,fontweight="bold",color=NAVY,y=0.99)
plt.tight_layout(rect=[0,0,1,0.96])
for ext in ("png","svg"):
    fig.savefig("/home/user/pain_mr/04_figures/Figure4_coloc.%s"%ext,
                bbox_inches="tight",facecolor="white")
print("saved Figure 4")
