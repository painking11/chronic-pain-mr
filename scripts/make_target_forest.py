import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY="#1A2B4A"; AMBER="#C8861A"; GRAY="#8D9AAB"
s=pd.read_csv("/home/user/pain_mr/03_results/mcp_genome_wide_scan.csv")
# 每基因取最强SNP，选top12
top=s.sort_values("p_wald").drop_duplicates("GeneSymbol").head(12).iloc[::-1]
orv=top.OR; lo=np.exp(top.b_wald-1.96*top.se_wald); hi=np.exp(top.b_wald+1.96*top.se_wald)
fig,ax=plt.subplots(figsize=(9.4,6.6),dpi=240)
y=np.arange(len(top))
cols=[AMBER if g in ("ILRUN","TRAF3") else NAVY for g in top.GeneSymbol]
ax.errorbar(orv,y,xerr=[orv-lo,hi-orv],fmt="D",ecolor=GRAY,color=NAVY,ms=7,
            elinewidth=1.3,capsize=3.5)
for i,(g,c) in enumerate(zip(top.GeneSymbol,cols)):
    ax.plot(orv.iloc[i],i,marker="D",color=c,ms=7,zorder=5)
ax.axvline(1.0,color="#252525",linestyle="--",linewidth=1.0)
ax.set_yticks(y);ax.set_yticklabels(top.GeneSymbol)
for i,(o,l,h) in enumerate(zip(orv,lo,hi)):
    ax.text(h+0.004,i,f"{o:.3f} ({l:.3f}-{h:.3f})",va="center",fontsize=8.8)
ax.set_xlim(0.90,1.24)
ax.set_xlabel("Odds ratio per 1-SD increase in brain gene expression (95% CI)")
ax.set_title("Cis-eQTL Mendelian randomization: top druggable targets for chronic pain",
             fontsize=11.5,color=NAVY,weight="bold")
ax.grid(axis="x",color="#D8D8D8",linewidth=0.7);ax.set_axisbelow(True)
for sp in ["top","right"]:ax.spines[sp].set_visible(False)
plt.tight_layout()
plt.savefig("/home/user/pain_mr/04_figures/fig4_target_forest.png",bbox_inches="tight")
print("fig4 saved")
