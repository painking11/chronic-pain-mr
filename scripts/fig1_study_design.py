#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figure 1: Study design workflow (horizontal, box-and-arrow)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Palette
NAVY   = "#1A2B4A"
AMBER  = "#C8861A"
STEEL  = "#3E5C82"
LIGHT  = "#E8ECF2"
GREY   = "#6B7280"
WHITE  = "#FFFFFF"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["svg.fonttype"] = "none"

fig, ax = plt.subplots(figsize=(15, 8.4), dpi=300)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

def box(x, y, w, h, title, sub="", fc=WHITE, ec=NAVY, tc=NAVY, ts=11.5, ss=9.2,
        lw=1.6, sub_c=GREY):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2",
                       fc=fc, ec=ec, lw=lw, zorder=2)
    ax.add_patch(p)
    if sub:
        ax.text(x + w/2, y + h*0.62, title, ha="center", va="center",
                fontsize=ts, color=tc, fontweight="bold", zorder=3)
        ax.text(x + w/2, y + h*0.26, sub, ha="center", va="center",
                fontsize=ss, color=sub_c, zorder=3, wrap=True)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center",
                fontsize=ts, color=tc, fontweight="bold", zorder=3)

def stage_band(x, label):
    p = FancyBboxPatch((x, 88), 20, 6.5, boxstyle="round,pad=0.2,rounding_size=1.0",
                       fc=NAVY, ec=NAVY, zorder=2)
    ax.add_patch(p)
    ax.text(x + 10, 91.25, label, ha="center", va="center", color=WHITE,
            fontsize=12.5, fontweight="bold", zorder=3)

def arrow(x1, y1, x2, y2, color=STEEL, lw=2.0, style="-|>"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=18,
                        color=color, lw=lw, zorder=1,
                        connectionstyle="arc3,rad=0")
    ax.add_patch(a)

# ---- Stage bands ----
stage_band(2,  "1. Data sources")
stage_band(27, "2. Discovery")
stage_band(52, "3. Triangulation & validation")
stage_band(77, "4. Target prioritization")

# ---- Column 1: data ----
box(2, 64, 20, 15, "Brain cis-eQTL",
    "MetaBrain (N=2,865)\n56,894 eQTL / 16,758 genes\nEuropean, hg19")
box(2, 40, 20, 15, "Chronic pain GWAS",
    "Johnston 2019 (N=387,649)\n7-site pain count (0-7)\nUKB, quantitative, hg19")
box(2, 16, 20, 15, "External resources",
    "eQTLGen blood  |  Young microglia\nROSMAP / CommonMind DLPFC\nFinnGen R13  |  DGIdb")

# ---- Column 2: discovery ----
box(27, 52, 20, 15, "Genome-wide cis-eQTL MR",
    "Wald ratio per lead eQTL\nLD clumping (r2=0.001)\nBH-FDR correction")
box(27, 28, 20, 13, "316 FDR-significant genes",
    "189 druggable / 87 with drugs\n(DGIdb annotation)",
    fc=LIGHT, ec=AMBER, tc=AMBER)

# ---- Column 3: validation ----
box(52, 66, 20, 12.5, "Multi-SNP formal MR",
    "IVW / weighted median / Egger\nrandom effects + Cochran Q")
box(52, 50, 20, 12.5, "Bayesian colocalization",
    "Blood + two brain DLPFC cohorts\nPP.H0-H4 (coloc.abf)")
box(52, 34, 20, 12.5, "SMR with HEIDI",
    "BrainMeta BESD, HEIDI on\nshared causal variant test")
box(52, 18, 20, 12.5, "Cross-phenotype & pleiotropy",
    "FinnGen 8 neuropathies\npheWAS / phenome-wide scan")

# ---- Column 4: targets ----
box(77, 58, 21, 14, "High-confidence targets",
    "Triangulated, tissue-mapped\ncausal + colocalized",
    fc=NAVY, ec=NAVY, tc=WHITE, sub_c="#D5DCE8")
box(77, 38, 21, 11, "ILRUN  (risk)",
    "blood + brain colocalized", fc=WHITE, ec=AMBER, tc=AMBER, ts=12)
box(77, 24, 21, 11, "TRAF3  (risk)",
    "blood colocalized only", fc=WHITE, ec=AMBER, tc=AMBER, ts=12)
box(77, 10, 21, 11, "NLRX1  (protective)",
    "secondary candidate", fc=WHITE, ec=STEEL, tc=STEEL, ts=12)

# ---- Arrows: col1 -> col2 ----
arrow(22, 71.5, 27, 60)
arrow(22, 47.5, 27, 59)
arrow(22, 23.5, 27, 55, color=GREY)
# col2 internal
arrow(37, 52, 37, 41, color=AMBER)
# col2 -> col3
for yy in (72, 56, 40, 24):
    arrow(47, 34.5, 52, yy, color=GREY, lw=1.6)
# col3 internal converge (all meet at the left edge midpoint of the target box)
arrow(72, 72.2, 77, 65, color=STEEL)
arrow(72, 56.2, 77, 65, color=STEEL)
arrow(72, 40.2, 77, 65, color=STEEL)
arrow(72, 24.2, 77, 65, color=STEEL)
# col4 internal
arrow(87.5, 58, 87.5, 49, color=AMBER)
arrow(87.5, 38, 87.5, 35, color=AMBER)
arrow(87.5, 24, 87.5, 21, color=STEEL)

# Title
ax.text(50, 98.2, "Integrative cis-eQTL Mendelian randomization framework for chronic pain candidate-gene discovery",
        ha="center", va="center", fontsize=14, color=NAVY, fontweight="bold")

plt.tight_layout()
plt.savefig("/home/user/pain_mr/04_figures/Figure1_study_design.png",
            bbox_inches="tight", facecolor=WHITE)
plt.savefig("/home/user/pain_mr/04_figures/Figure1_study_design.svg",
            bbox_inches="tight", facecolor=WHITE)
print("saved Figure 1")
