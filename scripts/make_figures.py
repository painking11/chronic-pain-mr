import pandas as pd, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
plt.rcParams["font.sans-serif"]=["DejaVu Sans"]; plt.rcParams["axes.unicode_minus"]=False
FIG="/home/user/pain_mr/04_figures"; os.makedirs(FIG,exist_ok=True)
NAVY="#1A2B4A"; AMBER="#C8861A"; GREY="#8D9AAB"; RED="#B84C3A"

# ---------- 图1：主MR森林图（英文标签，避免中文字体问题）----------
df=pd.read_csv("/tmp/primary.csv")
label_map={"BMI":"BMI","smoking":"Smoking initiation","insomnia":"Insomnia",
 "depression":"Depression","sleep_duration":"Sleep duration","T2DM":"Type 2 diabetes",
 "physical_activity":"Physical activity","alcohol":"Alcohol (drinks/week)"}
df["lab"]=df["exposure"].map(label_map)
df=df.sort_values("OR",ascending=False).reset_index(drop=True)
fig,ax=plt.subplots(figsize=(9,5.2),dpi=200)
y=range(len(df))
for yi,(_,r) in zip(y,df.iterrows()):
    sig=r["p_Bonf"]<0.05
    c=AMBER if sig else GREY
    ax.plot([r.OR_lower,r.OR_upper],[yi,yi],color=c,lw=2,zorder=1)
    ax.scatter(r.OR,yi,color=c,s=70,zorder=3,edgecolor="white",linewidth=0.6)
ax.axvline(1,color="#444",ls="--",lw=1)
ax.set_yticks(list(y)); ax.set_yticklabels(df.lab,fontsize=10)
ax.invert_yaxis()
ax.set_xlabel("Odds ratio (95% CI) per 1-SD increase",fontsize=10)
ax.set_title("Causal effects of modifiable factors on multisite chronic pain (IVW)",fontsize=11,color=NAVY)
ax.grid(axis="x",color="#D8D8D8",lw=.6); ax.set_axisbelow(True)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig(f"{FIG}/fig1_forest.png",bbox_inches="tight"); plt.close()

# ---------- 图2：共定位 PP.H4 ----------
c=pd.read_csv("/tmp/coloc.csv")
c=c.sort_values("PP.H4").reset_index(drop=True)
fig,ax=plt.subplots(figsize=(9,4.6),dpi=200)
cols=[AMBER if h else NAVY for h in c["colocalized"]]
ax.barh(range(len(c)),c["PP.H4"],color=cols,edgecolor="white")
ax.axvline(0.7,color=RED,ls="--",lw=1.2); ax.text(0.71,len(c)-0.4,"PP.H4 = 0.7",color=RED,fontsize=9)
ax.set_yticks(range(len(c))); ax.set_yticklabels(c.exposure+" ("+c.lead+")",fontsize=9)
ax.set_xlabel("Posterior probability PP.H4 (shared causal variant)",fontsize=10)
ax.set_title("Bayesian colocalization between exposures and chronic pain loci",fontsize=11,color=NAVY)
ax.set_xlim(0,1); ax.grid(axis="x",color="#D8D8D8",lw=.6); ax.set_axisbelow(True)
for s in ["top","right"]: ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig(f"{FIG}/fig2_coloc.png",bbox_inches="tight"); plt.close()
print("figures done:",os.listdir(FIG))
