#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure 2: Volcano plot of genome-wide cis-eQTL MR."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np

NAVY="#1A2B4A"; AMBER="#C8861A"; STEEL="#3E5C82"; GREY="#C2C8D2"; TXT="#374151"
plt.rcParams["font.family"]="DejaVu Sans"; plt.rcParams["svg.fonttype"]="none"

x=pd.read_csv("/home/user/pain_mr/03_results/mcp_genome_wide_scan.csv")
lead=x.sort_values("p_BH").groupby("GeneSymbol").head(1).copy()
lead=lead[np.isfinite(lead.b_wald) & np.isfinite(lead.p_BH)]
lead["neglog"]=-np.log10(lead.p_BH.clip(lower=1e-300))
sig=lead.p_BH<0.05
risk=sig & (lead.b_wald>0); prot=sig & (lead.b_wald<0)
print("sig risk:",risk.sum(),"sig protective:",prot.sum())

fig,ax=plt.subplots(figsize=(10.5,8),dpi=300)
ax.scatter(lead.b_wald[~sig],lead.neglog[~sig],s=16,c=GREY,alpha=.7,
           edgecolors="none",label="Not significant (n=%d)"%( (~sig).sum()))
ax.scatter(lead.b_wald[prot],lead.neglog[prot],s=30,c=STEEL,alpha=.85,
           edgecolors="white",linewidths=.4,label="FDR-significant, protective (n=%d)"%prot.sum())
ax.scatter(lead.b_wald[risk],lead.neglog[risk],s=30,c=AMBER,alpha=.9,
           edgecolors="white",linewidths=.4,label="FDR-significant, risk (n=%d)"%risk.sum())

# threshold lines
ax.axhline(-np.log10(0.05),ls="--",lw=1.3,c=TXT)
ax.axvline(0,lw=1.2,c=NAVY)
ax.text(ax.get_xlim()[1]*0.96,-np.log10(0.05)+0.12,"FDR = 0.05",ha="right",
        va="bottom",fontsize=10,color=TXT)

# label core targets
labels={"ILRUN":(12,10),"TRAF3":(14,-6),"NLRX1":(-70,12),"ITPR3":(14,-18)}
for g,(dx,dy) in labels.items():
    r=lead[lead.GeneSymbol==g]
    if len(r)==0: continue
    r=r.iloc[0]
    col=AMBER if r.b_wald>0 else STEEL
    ax.annotate(g,(r.b_wald,r.neglog),xytext=(dx,dy),textcoords="offset points",
                fontsize=12.5,fontweight="bold",color=col,
                arrowprops=dict(arrowstyle="-",lw=.9,color=col))

ax.set_xlabel("MR causal effect on chronic pain count (per 1-SD higher brain gene expression)",
              fontsize=12,color=NAVY)
ax.set_ylabel(r"$-\log_{10}$ (BH-adjusted P value)",fontsize=12,color=NAVY)
ax.set_title("Genome-wide cis-eQTL Mendelian randomization: 8,009 genes screened",
             fontsize=13.5,color=NAVY,fontweight="bold",pad=10)
ax.spines[["top","right"]].set_visible(False)
ax.legend(frameon=False,fontsize=10,loc="upper left",handletextpad=.4)
ax.set_xlim(-0.13,0.13)
plt.tight_layout()
for ext in ("png","svg"):
    plt.savefig("/home/user/pain_mr/04_figures/Figure2_volcano.%s"%ext,
                bbox_inches="tight",facecolor="white")
print("saved Figure 2")
