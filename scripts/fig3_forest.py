#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure 3: Multi-SNP MR forest plot on the beta scale (chronic pain count)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np
from matplotlib.lines import Line2D

NAVY="#1A2B4A"; AMBER="#C8861A"; STEEL="#3E5C82"; RED="#B23A3A"; GREY="#6B7280"
plt.rcParams["font.family"]="DejaVu Sans"; plt.rcParams["svg.fonttype"]="none"

det=pd.read_csv("/home/user/pain_mr/03_results/multi_snp_snp_detail.csv")
beta=pd.read_csv("/home/user/pain_mr/03_results/multi_snp_mr_beta.csv")
presso=pd.read_csv("/home/user/pain_mr/03_results/ilrun_presso_summary.csv")
pv=dict(zip(presso.item, presso.value))

# rows top-to-bottom: (kind, label, b, lo, hi, color)
plan=[("ILRUN",AMBER),("TRAF3",AMBER),("NLRX1",STEEL)]
rows=[]
for g,col in plan:
    rows.append(("header",g,None,None,None,col))
    d=det[det.gene==g].copy()
    d["slo"]=d.ratio-1.96*d.se_ratio; d["shi"]=d.ratio+1.96*d.se_ratio
    w=1.0/(d.se_ratio**2)
    w=12+34*(w-w.min())/(w.max()-w.min() if w.max()>w.min() else 1)
    for (_,r),ms in zip(d.iterrows(),w):
        c=RED if r.ratio<0 and g=="ILRUN" else NAVY
        rows.append(("snp",r.rsid,r.ratio,r.slo,r.shi,c,ms))
    b=beta[beta.gene==g].iloc[0]
    rows.append(("ivw","IVW (fixed effect)",b.beta_IVW,b.IVW_LO,b.IVW_HI,col))
    if g=="ILRUN":
        rows.append(("re","IVW (random effects)",b.beta_RE,b.RE_LO,b.RE_HI,col))
        rows.append(("excl","IVW (excl rs9469813)",pv["corrected_beta"],
                     pv["corrected_LO"],pv["corrected_HI"],col))

n=len(rows)
alllo=min(r[3] for r in rows if r[3] is not None)
allhi=max(r[4] for r in rows if r[4] is not None)
pad=(allhi-alllo)*0.06
xlo,xhi=alllo-pad,allhi+pad

fig=plt.figure(figsize=(12.5,0.60*n+2.2),dpi=300)
ax=fig.add_axes([0.30,0.06,0.43,0.88])
ax.set_xlim(xlo,xhi)
ax.axvline(0,ls="--",lw=1.2,c=GREY,zorder=0)

def diamond(y,b,lo,hi,c):
    dx=(xhi-xlo)*0.012
    ax.fill([b,b+dx,b,b-dx],[y,y+0.32,y+0.64,y+0.32],c=c,ec="white",lw=.5,zorder=3)
    ax.plot([lo,hi],[y+0.32,y+0.32],lw=1.3,c=c,zorder=2)

for i,r in enumerate(rows):
    y=n-1-i
    kind,label,b,lo,hi,c=r[:6]
    if kind=="header":
        ax.text(xlo,y,label,fontsize=13,fontweight="bold",color=c,va="center",ha="left")
        continue
    if kind=="snp":
        ms=r[6]
        ax.plot([lo,hi],[y,y],lw=1.5,c=c,zorder=2)
        ax.plot([lo,lo],[y-0.12,y+0.12],lw=1.2,c=c)
        ax.plot([hi,hi],[y-0.12,y+0.12],lw=1.2,c=c)
        ax.scatter([b],[y],s=ms,marker="s",c=c,edgecolors="white",linewidths=.5,zorder=3)
    else:
        diamond(y,b,lo,hi,c)
    ax.text(xhi*1.02,y,"%.4f (%.4f to %.4f)"%(b,lo,hi),fontsize=9.4,
            va="center",ha="left",color="#1F2937")

ax.set_yticks([]); ax.set_ylim(-0.8,n+0.4)
for i,r in enumerate(rows):
    y=n-1-i
    if r[0] in ("snp","ivw","re","excl"):
        ax.text(xlo*1.02,y,r[1],fontsize=10,va="center",ha="right",color="#1F2937")
ax.set_xlabel("Beta: change in chronic pain count (0-7) per 1-SD higher brain gene expression (95% CI)",
              fontsize=11,color=NAVY)
ax.spines[["top","right","left"]].set_visible(False)
ax.tick_params(axis="x",labelsize=10,colors=NAVY)

ax.text(xlo*1.02,n+0.15,"Instrument / estimate",fontsize=10.5,fontweight="bold",ha="right",color=NAVY)
ax.text(xhi*1.02,n+0.15,"Beta (95% CI)",fontsize=10.5,fontweight="bold",ha="left",color=NAVY)

fig.text(0.515,0.965,"Multi-SNP cis-eQTL Mendelian randomization of core targets",
         ha="center",fontsize=14,fontweight="bold",color=NAVY)

legend=[Line2D([0],[0],marker="s",color="w",markerfacecolor=NAVY,markersize=10,label="SNP-specific Wald ratio"),
        Line2D([0],[0],marker="D",color="w",markerfacecolor=AMBER,markersize=10,label="Pooled IVW estimate"),
        Line2D([0],[0],marker="s",color="w",markerfacecolor=RED,markersize=10,label="SNP with opposite direction")]
ax.legend(handles=legend,frameon=False,fontsize=9.5,loc="lower right")

for ext in ("png","svg"):
    fig.savefig("/home/user/pain_mr/04_figures/Figure3_forest.%s"%ext,
                bbox_inches="tight",facecolor="white")
print("saved Figure 3 (beta scale)")
