#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure S1: FinnGen cross-phenotype validation heatmap."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np

NAVY="#1A2B4A"; AMBER="#C8861A"; STEEL="#3E5C82"
plt.rcParams["font.family"]="DejaVu Sans"; plt.rcParams["svg.fonttype"]="none"

f=pd.read_csv("/home/user/pain_mr/03_results/core_finngen_validation.csv")
d=f[f.QTLRank==1].copy()
# English phenotype labels
name_map={"PHN":"Postherpetic neuralgia","三叉神经痛":"Trigeminal neuralgia",
          "坐骨神经痛":"Sciatica","颈神经根病":"Cervical radiculopathy",
          "腰骶神经根病":"Lumbosacral radiculopathy","糖尿病神经病变":"Diabetic neuropathy",
          "药物性多发神经病变":"Drug-induced polyneuropathy","灼痛CRPS":"Causalgia (CRPS)"}
d["phen_en"]=d.phenotype.map(name_map)
genes=["ILRUN","TRAF3","NLRX1","ITPR3"]
piv=d.pivot_table(index="phen_en",columns="GeneSymbol",values="OR",aggfunc="first")[genes]
pp=d.pivot_table(index="phen_en",columns="GeneSymbol",values="p_wald",aggfunc="first")[genes]

fig,ax=plt.subplots(figsize=(9.5,6.6),dpi=300)
# diverging color around OR=1
logor=np.log(piv.values)
vmax=np.nanmax(np.abs(logor))
im=ax.imshow(logor,cmap="RdBu_r",vmin=-vmax,vmax=vmax,aspect="auto")

for i in range(piv.shape[0]):
    for j in range(piv.shape[1]):
        o=piv.values[i,j]; p=pp.values[i,j]
        star="*" if p<0.05 else ""
        ax.text(j,i,"%.2f%s"%(o,star),ha="center",va="center",fontsize=10.5,
                color="white" if abs(np.log(o))>vmax*0.55 else NAVY,fontweight="bold")

ax.set_xticks(range(len(genes))); ax.set_xticklabels(genes,fontsize=12,fontweight="bold",color=NAVY)
ax.set_yticks(range(piv.shape[0])); ax.set_yticklabels(piv.index,fontsize=10.5,color="#1F2937")
ax.set_xlabel("Target gene",fontsize=11.5,color=NAVY)
ax.set_title("FinnGen R13 validation: odds ratio per 1-SD higher expression (* nominal, uncorrected P<0.05; no association survives BH correction)",
             fontsize=11,color=NAVY,fontweight="bold",pad=10)
ax.set_xticks(np.arange(-.5,len(genes),1),minor=True)
ax.set_yticks(np.arange(-.5,piv.shape[0],1),minor=True)
ax.grid(which="minor",color="white",lw=2); ax.tick_params(which="minor",length=0)
ax.tick_params(which="major",length=0)
cb=fig.colorbar(im,ax=ax,fraction=0.04,pad=0.03)
cb.set_label("ln(OR)",fontsize=10.5,color=NAVY)
plt.tight_layout()
for ext in ("png","svg"):
    fig.savefig("/home/user/pain_mr/04_figures/FigureS1_finngen.%s"%ext,
                bbox_inches="tight",facecolor="white")
print("saved Figure S1")
