import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
NAVY="#1A2B4A"; AMBER="#C8861A"; GRAY="#8D9AAB"; RED="#B84C3A"
plt.rcParams.update({"font.size":11,"axes.edgecolor":"#252525","axes.linewidth":0.9})
c=pd.read_csv("/home/user/pain_mr/03_results/core_coloc_results.csv").sort_values("PP.H4")
h4=c["PP.H4"]
fig,ax=plt.subplots(figsize=(9.2,6.4),dpi=240)
colors=[AMBER if v>=0.7 else (RED if v>=0.5 else GRAY) for v in h4]
bars=ax.barh(c.gene,h4,color=colors,edgecolor="none",height=0.72)
ax.axvline(0.7,color="#252525",linestyle="--",linewidth=1.0)
ax.text(0.705,0.3,"PP.H4 = 0.70",rotation=90,va="bottom",fontsize=9.5)
for b,v in zip(bars,h4):
    ax.text(v+0.012,b.get_y()+b.get_height()/2,f"{v:.3f}",va="center",fontsize=9)
ax.set_xlim(0,1.12);ax.set_xlabel("Posterior probability of shared causal variant (PP.H4)")
ax.set_title("Bayesian colocalization of cis-eQTL with multisite chronic pain",fontsize=12,color=NAVY,weight="bold")
ax.grid(axis="x",color="#D8D8D8",linewidth=0.7);ax.set_axisbelow(True)
for s in ["top","right"]:ax.spines[s].set_visible(False)
plt.tight_layout()
plt.savefig("/home/user/pain_mr/04_figures/fig3_coloc_new.png",bbox_inches="tight")
print("fig3 saved")
