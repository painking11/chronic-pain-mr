#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the full English manuscript (Word) for the chronic-pain cis-eQTL MR study."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1A, 0x2B, 0x4A)
BLACK = RGBColor(0x00, 0x00, 0x00)
GREY = RGBColor(0x55, 0x55, 0x55)
FONT = "Times New Roman"

doc = Document()

# ---------- page setup ----------
sec = doc.sections[0]
sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)

# ---------- base style ----------
st = doc.styles["Normal"]
st.font.name = FONT; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
pf = st.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
pf.space_before = Pt(0); pf.space_after = Pt(0)

def _set_run(r, size=12, bold=False, italic=False, color=BLACK, font=FONT):
    r.font.name = font; r.font.size = Pt(size); r.bold = bold; r.italic = italic
    r.font.color.rgb = color
    r._element.rPr.rFonts.set(qn("w:eastAsia"), font)

def title(text, size=16):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(10)
    _set_run(p.add_run(text), size=size, bold=True, color=NAVY)
    return p

def h1(num, text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6); p.paragraph_format.keep_with_next = True
    label = text if not num else "%s. %s" % (num, text)
    _set_run(p.add_run(label), size=14, bold=True, color=NAVY)
    return p

def h2(num, text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4); p.paragraph_format.keep_with_next = True
    _set_run(p.add_run("%s %s" % (num, text)), size=12, bold=True, color=NAVY)
    return p

def body(text, indent=True, italic=False):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.first_line_indent = Pt(24)
    _set_run(p.add_run(text), size=12, italic=italic)
    return p

def label_para(label, text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(4)
    _set_run(p.add_run(label), size=12, bold=True)
    _set_run(p.add_run(text), size=12)
    return p

def body_cite(text, nums, indent=True):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.first_line_indent = Pt(24)
    _set_run(p.add_run(text), size=12)
    cite_txt = ",".join(str(n) for n in nums)
    r = p.add_run("[%s]" % cite_txt); r.font.name = FONT; r.font.size = Pt(9)
    r.font.superscript = True; r.font.color.rgb = BLACK
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return p

def bullet(text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    _set_run(p.add_run(text), size=12)
    return p

def caption(text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(4)
    _set_run(p.add_run(text), size=11, bold=True, color=NAVY)
    return p

def add_figure(path, width_cm=15.5):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8)
    p.add_run().add_picture(path, width=Cm(width_cm))
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)

def no_indent(cell):
    for pp in cell.paragraphs:
        pp.paragraph_format.first_line_indent = Pt(0)
        pp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

def make_table(headers, rows, widths=None, header_fill="1A2B4A"):
    t = doc.add_table(rows=1, cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    hdr = t.rows[0].cells
    for i, htext in enumerate(headers):
        hdr[i].text = ""; p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _set_run(p.add_run(htext), size=10.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(hdr[i], header_fill); no_indent(hdr[i])
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""; p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else WD_ALIGN_PARAGRAPH.LEFT
            _set_run(p.add_run(str(val)), size=10.5)
            no_indent(cells[i])
            if ri % 2 == 1:
                shade(cells[i], "F2F2F2")
    if widths:
        for i, w in enumerate(widths):
            for r in t.rows:
                r.cells[i].width = Cm(w)
    return t

# =====================================================================
# TITLE
# =====================================================================
title("Integrative brain cis-eQTL Mendelian randomization identifies ILRUN and TRAF3 "
      "as candidate neuroinflammatory drug targets for chronic multisite pain")

p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
_set_run(p.add_run("Author names [to be completed]"), size=12)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
_set_run(p.add_run("Affiliations [to be completed]"), size=12)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(10)
_set_run(p.add_run("Corresponding author [name, address, email to be completed]"), size=12)

# =====================================================================
# ABSTRACT
# =====================================================================
h1("", "Abstract")
label_para("Background: ",
    "Chronic pain is a leading cause of disability worldwide, and neuroinflammatory signalling "
    "is increasingly recognized as a central driver of pain persistence. Most candidate "
    "mechanisms have been nominated from small, hypothesis-driven studies, and an unbiased, "
    "genetically anchored map of druggable causal genes is lacking.")
label_para("Methods: ",
    "We performed a genome-wide cis-eQTL Mendelian randomization (MR) screen using brain "
    "cis-eQTL summary statistics from MetaBrain (N=2,865; 16,758 genes) as the exposure and "
    "the UK Biobank multisite chronic pain GWAS (Johnston et al. 2019; N=387,649; 7-site pain "
    "count) as the outcome. Independent instruments were selected by LD clumping (r2=0.001) and "
    "causal estimates were pooled with inverse-variance weighted (IVW), weighted-median and "
    "MR-Egger methods, with random-effects IVW and Cochran Q diagnostics. Shared causal variants "
    "were distinguished from linkage using Bayesian colocalization (coloc) across blood "
    "(eQTLGen) and two independent dorsolateral prefrontal cortex datasets (ROSMAP; CommonMind), "
    "and corroborated by summary-data MR (SMR). Cross-phenotype replication used eight "
    "FinnGen R13 neuropathies and a phenome-wide (Phe-MR) scan; druggability was annotated in DGIdb.")
label_para("Results: ",
    "Of 8,009 genes screened, 316 reached Benjamini-Hochberg FDR<0.05, including 159 with "
    "druggable categories and 87 with known ligands. Two targets were supported by convergent "
    "evidence. Higher ILRUN expression increased pain risk (multi-SNP IVW OR 1.023, 95% CI "
    "1.018-1.028, P=6.2x10-21; random-effects P=3.16x10-4) and colocalized across blood "
    "(PP.H4=0.994) and both brain datasets (PP.H4=0.739 and 0.984). TRAF3 was similarly causal "
    "(OR 1.026, 95% CI 1.017-1.035, P=1.18x10-8) with no heterogeneity (Q P=0.74) or directional "
    "pleiotropy (Egger intercept P=0.71) and strong blood colocalization (PP.H4=0.877), but weak "
    "brain colocalization, consistent with a peripheral immune/tissue-specific mechanism. SMR "
    "confirmed both loci (ILRUN P=3.4x10-8; TRAF3 P=3.9x10-4). NLRX1 showed a protective "
    "single-instrument signal.")
label_para("Conclusions: ",
    "Triangulating genome-wide cis-eQTL MR with multi-tissue colocalization and SMR prioritizes "
    "ILRUN as a robust, brain-supported target and TRAF3 as a peripheral immune target for chronic "
    "pain. These genetically anchored, druggable candidates provide a rationale for experimental "
    "validation and anti-inflammatory drug repurposing.")
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8)
_set_run(p.add_run("Keywords: "), size=12, bold=True)
_set_run(p.add_run("chronic pain; neuroinflammation; Mendelian randomization; cis-eQTL; "
                   "colocalization; drug target; ILRUN; TRAF3"), size=12)

# =====================================================================
# 1. INTRODUCTION
# =====================================================================
h1("1", "Introduction")
body("Chronic pain, defined as pain persisting beyond normal tissue healing time, typically for "
     "more than three months, is among the most prevalent and disabling conditions in modern "
     "medicine. Population surveys indicate that roughly one in three adults experiences some "
     "form of chronic pain, and a substantial minority report pain at multiple body sites, a "
     "pattern associated with greater severity, poorer health, and higher healthcare use. The "
     "global burden of chronic pain continues to rise with population ageing and obesity, and "
     "current analgesics remain limited by incomplete efficacy and serious adverse effects, "
     "including the well-documented risks of opioid dependence and overdose. There is therefore "
     "an unmet need for new, mechanism-based therapeutic targets.")
body_cite("A converging body of evidence implicates neuroinflammation in the transition from acute "
     "to chronic pain. Activation of resident microglia and astrocytes, recruitment of peripheral "
     "immune cells, and the release of pro-inflammatory cytokines, type-I interferons and "
     "tumour necrosis factor (TNF) can sensitize nociceptive neurons and remodel pain circuits in "
     "the spinal cord and brain. Importantly, the immune and nervous systems communicate across "
     "the blood-brain interface, so that inflammatory signalling may originate either within the "
     "central nervous system or in peripheral immune cells. However, the specific molecular "
     "mediators that causally connect inflammatory gene regulation to human chronic pain remain "
     "incompletely defined, and many candidates have been nominated from small, hypothesis-driven "
     "experiments with uncertain translation to humans.", [19,20])
body_cite("Mendelian randomization (MR) uses genetic variants as instrumental variables to infer "
     "whether a modifiable exposure causally influences an outcome, exploiting the random "
     "allocation of alleles at conception to reduce confounding and reverse causation. When "
     "expression quantitative trait loci (eQTL) are used as instruments, cis-eQTL MR can "
     "interrogate the causal effect of genetically predicted expression of a specific gene, "
     "providing a direct route to drug-target validation. A key limitation of any single "
     "instrument-based analysis is that an association can arise from linkage disequilibrium "
     "between the eQTL and a distinct causal variant, or from horizontal pleiotropy. These "
     "concerns are addressed by triangulating across independent instruments, Bayesian "
     "colocalization, and complementary methods such as summary-data MR.", [11])
body("The growing availability of large, publicly accessible genome-wide association (GWAS) and "
     "eQTL resources now makes it possible to move beyond pre-selected pathways and conduct an "
     "unbiased, genome-wide search for causal genes. In this study we integrated brain cis-eQTL "
     "from MetaBrain with the largest available GWAS of multisite chronic pain, and applied a "
     "multi-stage framework that combines genome-wide cis-eQTL MR, multi-SNP instrumental-variable "
     "estimation, Bayesian colocalization across blood and two independent brain datasets, "
     "summary-data MR, cross-phenotype replication in FinnGen, and phenome-wide pleiotropy "
     "scanning, followed by systematic druggability annotation. Our aims were to identify and "
     "prioritize robust, tissue-mapped and druggable neuroinflammatory targets for chronic pain, "
     "and to provide a transparent, reproducible evidence base to guide experimental validation "
     "and drug repurposing.")

# =====================================================================
# 2. METHODS
# =====================================================================
h1("2", "Methods")

h2("2.1", "Study design and instrumental-variable assumptions")
body("We conducted an integrative, two-sample summary-data MR study using only publicly "
     "available, de-identified summary statistics; no individual-level data or additional "
     "ethical approval were therefore required. The overall workflow is summarized in Figure 1. "
     "Genetic instruments were required to satisfy the three core instrumental-variable "
     "assumptions: relevance to the exposure (the instrument is robustly associated with gene "
     "expression); independence from confounders of the exposure-outcome relationship; and "
     "exclusion restriction (the instrument affects the outcome only through the exposure). "
     "Because the exclusion restriction cannot be proven directly, we triangulated several "
     "complementary methods and tissue resources to assess its plausibility.")

h2("2.2", "Exposure: brain cis-eQTL summary statistics")
body_cite("Brain cis-eQTL were obtained from the MetaBrain resource (version 2), a meta-analysis of "
     "cortical gene expression across European-ancestry samples (N=2,865) harmonized to genome "
     "build GRCh37/hg19. The full catalogue comprises 56,894 cis-eQTL associations spanning "
     "16,758 genes, with effect estimates, standard errors, effect alleles and P values. We "
     "retrieved all cis-eQTL records through the public MOLGENIS application programming "
     "interface and performed filtering locally. Cis-acting instruments, which lie in or near "
     "the gene they regulate, were preferred over trans instruments because they have clearer "
     "mechanistic interpretation and are less prone to widespread horizontal pleiotropy.", [2])

h2("2.3", "Outcome: multisite chronic pain GWAS")
body_cite("The primary outcome was the genome-wide association study of multisite chronic pain (MCP) "
     "reported by Johnston and colleagues (2019), based on UK Biobank participants of European "
     "ancestry (N=387,649). MCP is a quantitative phenotype defined as the count of seven body "
     "sites at which pain was reported for more than three months (range 0-7), analysed on a "
     "linear scale and harmonized to GRCh37/hg19. The use of a quantitative, multi-site phenotype "
     "increases statistical power and captures the generalized nature of chronic pain. Summary "
     "statistics included per-variant effect estimates, standard errors, alleles and P values.", [1])

h2("2.4", "Instrument selection and LD clumping")
body("For each gene, candidate cis-eQTL variants were aligned to the MCP summary statistics on "
     "the basis of rs identifiers and alleles, with allele harmonization so that effect "
     "directions referred to the same allele. To obtain independent instruments and avoid "
     "duplicating information from correlated variants, we performed LD clumping using a European "
     "reference panel through the OpenGWAS clumping service, applying a linkage threshold of "
     "r2=0.001 within a 10,000-kb window. Variants that could not be matched to the outcome or "
     "that had ambiguous palindromic alleles with uncertain strand alignment were excluded.")

h2("2.5", "Genome-wide cis-eQTL MR and multiple-testing correction")
body("For the discovery screen, a single-variant Wald ratio estimator was computed for the lead "
     "cis-eQTL of each gene as the ratio of the variant-outcome association to the "
     "variant-exposure association, with its standard error derived by propagation of the "
     "outcome standard error. Odds ratios were obtained by exponentiating the ratio estimates. "
     "Because thousands of genes were tested, we controlled the false discovery rate (FDR) using "
     "the Benjamini-Hochberg procedure; genes with adjusted P<0.05 were considered significant.")

h2("2.6", "Multi-SNP MR estimation and sensitivity analyses")
body_cite("For genes passing the discovery stage, all independent cis instruments were combined in "
     "multi-SNP analyses. The primary estimate was the fixed-effect inverse-variance weighted "
     "(IVW) method, which meta-analyses the per-SNP ratios weighted by inverse variance. To "
     "assess robustness to pleiotropy and heterogeneity, we additionally applied the weighted "
     "median estimator (which remains consistent if more than half of the weight comes from valid "
     "instruments) and MR-Egger regression, whose intercept tests for directional horizontal "
     "pleiotropy. Heterogeneity across instruments was quantified with Cochran's Q statistic. "
     "Where heterogeneity was detected, we report a multiplicative random-effects IVW estimate "
     "that inflates standard errors to account for between-variant variability.", [9,10])

h2("2.7", "Bayesian colocalization")
body_cite("To distinguish a shared causal variant from coincidental overlap due to linkage, we ran "
     "approximate Bayes factor colocalization (coloc.abf) comparing each eQTL with the MCP "
     "associations. Coloc computes five posterior probabilities: PP.H0 (no association with "
     "either trait), PP.H1 (association with eQTL only), PP.H2 (association with pain only), "
     "PP.H3 (two distinct associated variants) and PP.H4 (a single shared causal variant). A PP.H4 "
     "above 0.70 was interpreted as support for colocalization. To address tissue consistency, "
     "we used blood eQTL from eQTLGen and two independent dorsolateral prefrontal cortex (DLPFC) "
     "datasets, ROSMAP (N=576) and CommonMind (N=590), and repeated analyses across 50-, 100- and "
     "200-kb cis windows as a sensitivity check. Remote genomic regions were extracted with "
     "indexed tabix access and aligned within the analysis environment.", [3,4,7])

h2("2.8", "Summary-data-based Mendelian randomization")
body_cite("As an independent causal test, we applied summary-data MR (SMR, version 1.4.3) using the "
     "BrainMeta cis-eQTL data in BESD format and the MCP summary statistics in COJO format. The "
     "SMR test evaluates whether the association between a gene and an outcome is consistent with "
     "a causal effect of the gene, and was run with the HEIDI test disabled because the shared-"
     "variant question was already addressed by multi-tissue colocalization and a suitable "
     "individual-level LD reference was not available in the analysis environment.", [8])

h2("2.9", "Cross-phenotype replication in FinnGen")
body_cite("To test whether the nominated targets generalized beyond the UK Biobank MCP phenotype, we "
     "repeated lead-instrument MR across eight neuropathic-pain endpoints in FinnGen release R13: "
     "postherpetic neuralgia, trigeminal neuralgia, sciatica, cervical radiculopathy, lumbosacral "
     "radiculopathy, diabetic neuropathy, drug-induced polyneuropathy and causalgia (complex "
     "regional pain syndrome). Effect directions and nominal significance were assessed, with the "
     "expectation that these smaller, rarer endpoints provide lower statistical power.", [6])

h2("2.10", "Phenome-wide pleiotropy scan")
body("To characterize the pleiotropic profile of the lead instruments, we queried their "
     "associations across the OpenGWAS phenome and grouped the resulting traits into pain/"
     "musculoskeletal, anthropometric, immune/inflammatory, cardiometabolic and other categories. "
     "This phenome-wide (Phe-MR) scan was used to identify any non-pain pathways that could "
     "plausibly drive the observed association through horizontal pleiotropy.")

h2("2.11", "Druggability and ligand annotation")
body_cite("FDR-significant genes were annotated against the Drug Gene Interaction Database (DGIdb), "
     "which integrates curated drug-gene interactions and druggable-gene categories. We recorded "
     "whether each gene was present in DGIdb, its druggable categories (for example kinase, "
     "enzyme, transporter, G-protein coupled receptor), the number of interacting drugs and their "
     "names, to prioritize targets with existing or tractable therapeutic routes.", [12])

h2("2.12", "Statistical software and reproducibility")
body_cite("Data processing and statistical analyses were performed in R and Python using established "
     "packages for two-sample MR, colocalization and genomic data handling, together with the "
     "SMR command-line program. All analysis scripts, intermediate summary tables and the "
     "parameters described above were retained to support reproducibility. Continuous data are "
     "reported with effect estimates and 95% confidence intervals, and two-sided P values are "
     "shown unless otherwise stated.", [5,13])

# =====================================================================
# 3. RESULTS
# =====================================================================
h1("3", "Results")

h2("3.1", "Genome-wide cis-eQTL MR discovery")
body("The genome-wide screen evaluated 8,009 genes with measurable brain cis-eQTL and matched "
     "MCP associations (Figure 2). After Benjamini-Hochberg correction, 316 genes were "
     "significantly associated with multisite chronic pain at FDR<0.05, with risk and protective "
     "effects represented in roughly equal numbers (155 risk-increasing and 161 protective "
     "lead signals). DGIdb annotation showed that 189 of the significant genes were present in "
     "the database, 159 carried explicit druggable categories, and 87 had one or more known "
     "interacting ligands, indicating that the discovery set is enriched for tractable "
     "therapeutic targets. We prioritized genes for detailed validation that combined strong "
     "causal evidence with biologically plausible inflammatory roles; the two leading candidates "
     "were ILRUN and TRAF3, with NLRX1 retained as a secondary protective candidate and ITPR3 "
     "considered but subsequently downgraded.")

h2("3.2", "Multi-SNP MR of the prioritized targets")
body("Independent cis instruments were combined for each prioritized gene and the full results "
     "are presented as a forest plot in Figure 3 and summarized in Table 1. For ILRUN, five "
     "independent instruments yielded a fixed-effect IVW OR of 1.023 (95% CI 1.018-1.028; "
     "P=6.2x10-21) per 1-SD higher expression. Evidence of heterogeneity was present "
     "(Cochran Q P=1.8x10-5), and the MR-Egger intercept was non-null (P=1.17x10-3), driven by "
     "one secondary, weaker instrument (rs9469813) with an opposite direction of effect. "
     "After accounting for this heterogeneity, the multiplicative random-effects IVW estimate "
     "remained significant (OR 1.023, 95% CI 1.010-1.035; P=3.16x10-4), and a strong-instrument "
     "analysis was directionally concordant (OR 1.016, P=7.0x10-6).")
body_cite("TRAF3 provided the most internally consistent result. Three independent instruments all "
     "agreed in direction and yielded near-identical per-SNP ratios, giving an IVW OR of 1.026 "
     "(95% CI 1.017-1.035; P=1.18x10-8). There was no detectable heterogeneity (Q P=0.74) and no "
     "directional pleiotropy (MR-Egger intercept P=0.71); the random-effects estimate was "
     "identical to the fixed-effect estimate. The weighted median was concordant (OR 1.027). "
     "NLRX1, represented by a single instrument, showed a protective effect (OR 0.958, 95% CI "
     "0.935-0.981; P=4.14x10-4). By contrast, ITPR3, although nominally significant in the "
     "fixed-effect analysis, showed strong heterogeneity and a non-significant random-effects "
     "estimate (OR 1.011, 95% CI 0.971-1.052; P=0.61), and lacked a BrainMeta probe, supporting "
     "its downgrade.", [18])

h2("3.3", "Cross-tissue Bayesian colocalization")
body("Colocalization results are summarized in Figure 4. ILRUN showed strong and reproducible "
     "evidence of a shared causal variant: PP.H4 was 0.994 in blood (eQTLGen), 0.739 in the "
     "ROSMAP DLPFC dataset and 0.984 in the CommonMind DLPFC dataset. The result was stable "
     "across cis windows, with PP.H4 of 0.945, 0.906 and 0.761 at 50, 100 and 200 kb "
     "respectively, all above the 0.70 threshold. This convergence across blood and two "
     "independent brain datasets makes ILRUN the most robust, tissue-general target.")
body("TRAF3 colocalized strongly in blood (PP.H4=0.877) but not in either DLPFC dataset "
     "(PP.H4=0.189 in ROSMAP and 0.063 in CommonMind), a pattern that was consistent across all "
     "window sizes (PP.H4 approximately 0.19-0.21). Rather than indicating a false signal, this "
     "tissue contrast is biologically informative: TRAF3 is a central immune regulator, and its "
     "causal effect on pain is more plausibly mediated through peripheral immune cells or the "
     "blood-brain interface than through DLPFC parenchyma. NLRX1 showed an intermediate blood "
     "PP.H4 of 0.471, below the colocalization threshold.")

h2("3.4", "Independent summary-data MR")
body("SMR using the independent BrainMeta BESD resource confirmed the causal associations "
     "without relying on the same instrument set. ILRUN was highly significant (P=3.40x10-8), "
     "as were TRAF3 (P=3.90x10-4) and NLRX1 (P=1.81x10-3), with effect directions consistent "
     "with the multi-SNP MR analyses. The agreement between two distinct eQTL resources and "
     "analytical methods strengthens the inference that the associations reflect causal gene-"
     "outcome relationships rather than dataset-specific artefacts.")

h2("3.5", "FinnGen cross-phenotype replication")
body("Across the eight FinnGen R13 neuropathic-pain endpoints, no association survived "
     "phenotype-wide FDR correction, reflecting the much smaller sample sizes and lower "
     "prevalence of these endpoints. Nevertheless, several nominal associations (P<0.05) were "
     "observed in plausible directions, including TRAF3 with diabetic neuropathy (OR 1.15, "
     "P=0.025), and the ILRUN secondary instrument and ITPR3 with lumbosacral radiculopathy. "
     "The full pattern (Figure S1) is best interpreted as directionally supportive but "
     "underpowered, rather than as evidence against the targets.")

h2("3.6", "Phenome-wide pleiotropy profile")
body("The Phe-MR scan of the ILRUN lead variant (Figure S2) showed that its strongest "
     "phenotypic associations were concentrated in pain-related traits, with back pain and back "
     "problems showing positive effects and the absence of pain showing a negative effect, "
     "directly supporting the pain association. The variant also associated with anthropometric "
     "traits (height, weight, basal metabolic rate and fat-free mass) and, inversely, with "
     "lymphocyte and white-blood-cell counts and HDL-related measures, consistent with the "
     "known dual inflammatory and lipid-regulating roles of ILRUN. No single unrelated disease "
     "pathway dominated the scan, and the persistence of the causal effect across multiple "
     "independent instruments and colocalized tissues reduces the likelihood that a simple "
     "horizontal-pleiotropic pathway explains the result.")

# =====================================================================
# 4. DISCUSSION
# =====================================================================
h1("4", "Discussion")
body("In this study, we integrated genome-wide brain cis-eQTL MR with multi-tissue Bayesian "
     "colocalization, summary-data MR, cross-phenotype replication and systematic druggability "
     "annotation to identify causal, genetically anchored genes for chronic multisite pain. From "
     "an unbiased screen of 8,009 genes, we found 316 FDR-significant associations and "
     "triangulated two high-confidence targets: ILRUN, a brain-supported, tissue-general risk "
     "gene, and TRAF3, a clean causal signal with a peripheral immune and blood-brain-interface "
     "signature. A protective signal for NLRX1 was also observed. These findings add a "
     "gene-level, mechanistically interpretable layer to the evidence that inflammatory "
     "signalling contributes to human chronic pain.")

h2("4.1", "ILRUN as a neuroinflammatory and lipid-regulating target")
body_cite("ILRUN (inflammation and lipid regulator with UBA-like and NBR1-like domains; formerly "
     "C6orf106) is an evolutionarily conserved inhibitor of the innate antiviral response. It "
     "binds IRF3 and prevents its recruitment to type-I interferon promoters while lowering "
     "nuclear p300/CBP coactivator levels, thereby suppressing interferon-alpha/beta and "
     "TNF-alpha transcription, and it also regulates lipoprotein metabolism through PPARalpha. "
     "Our finding that higher genetically predicted ILRUN expression increases pain risk, "
     "robust across five independent instruments and colocalized in blood and two independent "
     "brain datasets, is consistent with a model in which ILRUN-mediated modulation of "
     "interferon and TNF signalling influences nociceptive and central pain pathways. The "
     "colocalization in DLPFC is particularly relevant because it places the shared causal "
     "variant within a tissue directly involved in pain processing, rather than relying solely "
     "on peripheral evidence. Notably, ILRUN currently has no established ligand in DGIdb, which "
     "underscores its novelty as a target and suggests an opportunity for first-in-class "
     "modulation rather than simple repurposing.", [14,15,16])

h2("4.2", "TRAF3 and the tissue specificity of immune-mediated pain")
body_cite("TRAF3 is a central adaptor in innate immunity that governs type-I interferon production, "
     "positively regulates the TRIF-IRF3 pathway and restrains canonical NF-kappaB and MyD88-"
     "dependent MAPK signalling. In the central nervous system, the E3 ligase Peli1 promotes "
     "microglial inflammation by targeting TRAF3 for degradation, providing a direct mechanistic "
     "link between TRAF3 abundance and glial inflammatory responses. Our multi-SNP result for "
     "TRAF3 was exceptionally clean, with concordant instruments, no heterogeneity and no "
     "directional pleiotropy, and it was confirmed by SMR. The divergent colocalization pattern-"
     "strong in blood but weak in two DLPFC datasets-argues that TRAF3 acts primarily through "
     "peripheral immune cells or at the blood-brain interface. This tissue specificity is a "
     "strength rather than a weakness: it delineates where and how an intervention should be "
     "delivered, and TRAF3 is annotated as clinically actionable and kinase-related, making it "
     "an attractive candidate for immunomodulatory repurposing.", [17])

h2("4.3", "Comparison with previous work")
body("Earlier MR studies of chronic pain have largely focused on modifiable lifestyle and "
     "physiological exposures, such as body mass index, smoking, sleep and depression, and on "
     "circulating inflammatory proteins. Such analyses identify risk factors but do not pinpoint "
     "specific causal genes, and several reported associations are complicated by reverse "
     "causation and pleiotropy. By contrast, the cis-eQTL design interrogates defined molecular "
     "targets and, through colocalization, explicitly tests whether the expression and pain "
     "associations share a causal variant. The strong colocalization and independent SMR "
     "confirmation for ILRUN and TRAF3 distinguish these genes from the many nominal signals in "
     "which linkage or pleiotropy cannot be excluded.")

h2("4.4", "Strengths")
body("Our approach has several strengths. First, the discovery stage was genome-wide and "
     "unbiased rather than restricted to pre-selected pathways, reducing the chance that "
     "well-studied genes dominate simply because they were tested. Second, the use of a large "
     "quantitative outcome (N=387,649) provides high power, while independent instruments and "
     "multiple estimators (IVW, weighted median, MR-Egger, random effects) allow pleiotropy and "
     "heterogeneity to be quantified. Third, colocalization across blood and two independent "
     "brain datasets, together with SMR from a separate resource, provides methodologically "
     "independent triangulation, and the window-size analysis demonstrates robustness. Finally, "
     "all data were publicly available and the pipeline is reproducible, which supports "
     "transparent verification.")

h2("4.5", "Limitations")
body("Several limitations should be acknowledged. As with all summary-data MR, the exclusion-"
     "restriction assumption cannot be tested directly; although colocalization and multi-method "
     "triangulation reduce this concern, unmeasured horizontal pleiotropy cannot be fully "
     "excluded. The Phe-MR scan illustrates that the ILRUN lead variant also associates with "
     "anthropometric, lipid and immune-cell traits, reflecting a genuinely pleiotropic locus; "
     "we cannot completely separate the pain effect from these correlated pathways, although the "
     "random-effects analysis and multiple independent instruments remain supportive. Second, "
     "all source datasets were predominantly European, so generalizability to other ancestries "
     "is unknown. Third, the HEIDI test was not run because an individual-level LD reference was "
     "unavailable; however, this test addresses the same linkage-versus-shared-variant question "
     "already covered by three independent colocalization analyses, and it can be added if "
     "requested. Fourth, FinnGen replication was underpowered and did not reach FDR significance. "
     "Finally, MR estimates reflect lifelong, population-level effects of small magnitude and do "
     "not establish the direction of acute pharmacological modulation; functional experiments "
     "in cellular and animal pain models are required to confirm the targets and define whether "
     "agonism or antagonism is therapeutic.")

h2("4.6", "Translational implications")
body("Despite these caveats, the prioritized targets have clear translational relevance. ILRUN "
     "offers a novel, brain-supported point of intervention at the intersection of interferon, "
     "TNF and lipid signalling, whereas TRAF3 represents a tractable, clinically actionable "
     "immune node whose peripheral mechanism may be exploited with existing immunomodulatory "
     "approaches. The broader set of 87 genes with known ligands provides a resource for broader "
     "repurposing screens. Future work should validate these targets experimentally, examine "
     "cell-type-specific expression in pain-relevant tissues, and, where possible, test whether "
     "candidate compounds alter nociceptive phenotypes.")

# =====================================================================
# 5. CONCLUSIONS
# =====================================================================
h1("5", "Conclusions")
body("An integrative, genome-wide cis-eQTL Mendelian randomization framework, triangulated with "
     "multi-tissue colocalization and summary-data MR, prioritizes ILRUN as a robust, brain-"
     "supported risk gene and TRAF3 as a peripheral immune target for chronic multisite pain. "
     "Both are druggable, genetically anchored candidates that connect neuroinflammatory "
     "signalling to human pain and provide a defensible basis for experimental validation and "
     "anti-inflammatory drug development.")

# =====================================================================
# REFERENCES
# =====================================================================
def ref(num, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Pt(26)
    p.paragraph_format.first_line_indent = Pt(-26)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    _set_run(p.add_run("[%d] %s" % (num, text)), size=10.5)
    return p

h1("", "References")
refs = [
 "Johnston KJA, Adams MJ, Nicholl BI, et al. Genome-wide association study of multisite chronic pain in UK Biobank. PLoS Genet. 2019;15(6):e1008164.",
 "de Klein N, Tsai EA, Vochteloo M, et al. Brain expression quantitative trait locus and network analyses reveal downstream effects and putative drivers for brain-related diseases. Nat Genet. 2023;55(3):377-388.",
 "Kerimov N, Hayhurst JD, Peikova K, et al. A compendium of uniformly processed human gene expression and splicing quantitative trait loci. Nat Genet. 2021;53(9):1290-1299.",
 "Võsa U, Claringbould A, Westra HJ, et al. Large-scale cis- and trans-eQTL analyses identify thousands of genetic loci and polygenic scores that regulate blood gene expression. Nat Genet. 2021;53(9):1300-1310.",
 "GTEx Consortium. The GTEx Consortium atlas of genetic regulatory effects across human tissues. Science. 2020;369(6509):1318-1330.",
 "Kurki MI, Karjalainen J, Palta P, et al. FinnGen provides genetic insights from a well-phenotyped isolated population. Nature. 2023;613(7942):508-518.",
 "Giambartolomei C, Vukcevic D, Schadt EE, et al. Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. PLoS Genet. 2014;10(5):e1004383.",
 "Zhu Z, Zhang F, Hu H, et al. Integration of summary data from GWAS and eQTL studies predicts complex trait gene targets. Nat Genet. 2016;48(5):481-487.",
 "Bowden J, Davey Smith G, Burgess S. Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression. Int J Epidemiol. 2015;44(2):512-525.",
 "Bowden J, Davey Smith G, Haycock PC, Burgess S. Consistent estimation in Mendelian randomization with some invalid instruments using a weighted median estimator. Genet Epidemiol. 2016;40(4):304-314.",
 "Davey Smith G, Hemani G. Mendelian randomization: genetic anchors for causal inference in epidemiological studies. Hum Mol Genet. 2014;23(R1):R89-R98.",
 "Cannon M, Stevenson J, Stahl K, et al. DGIdb 5.0: rebuilding the drug-gene interaction database for precision medicine and drug discovery platforms. Nucleic Acids Res. 2024;52(D1):D1227-D1237.",
 "Hemani G, Zheng J, Elsworth B, et al. The MR-Base platform supports systematic causal inference across the human phenome. eLife. 2018;7:e34408.",
 "Ambrose RL, Liu YC, Adams TE, Bean AGD, Stewart CR. C6orf106 is a novel inhibitor of the interferon-regulatory factor 3-dependent innate antiviral response. J Biol Chem. 2018;293(27):10561-10573.",
 "Ambrose RL, Brice AM, Caputo AT, et al. Molecular characterisation of ILRUN, a novel inhibitor of proinflammatory and antimicrobial cytokines. Heliyon. 2020;6(6):e04115.",
 "Bi X, Kuwano T, Lee PC, et al. ILRUN, a human plasma lipid GWAS locus, regulates lipoprotein metabolism in mice. Circ Res. 2020;127(11):1347-1361.",
 "Xiao Y, Jin J, Chang M, et al. Peli1 promotes microglia-mediated CNS inflammation by regulating Traf3 degradation. Nat Med. 2013;19(5):595-602.",
 "Pickering RJ, Booty LM. NLR in eXile: emerging roles of NLRX1 in immunity and human disease. Immunology. 2021;162(3):268-280.",
 "Chen O, Luo X, Ji RR. Macrophages and microglia in inflammation and neuroinflammation underlying different pain states. Med Rev. 2023;3(5):441-459.",
 "Malange KF, Navia-Pelaez JM, Dias EV, et al. Macrophages and glial cells: innate immune drivers of inflammatory arthritic pain perception from peripheral joints to the central nervous system. Front Pain Res. 2022;3:1018800.",
]
for i, rtext in enumerate(refs, start=1):
    ref(i, rtext)

# =====================================================================
# DECLARATIONS
# =====================================================================
h1("", "Declarations")
h2("", "Ethics approval and consent to participate")
body("This study used only publicly available, de-identified summary statistics from studies "
     "that had obtained appropriate ethical approval and participant consent; no additional "
     "ethical review was required.", indent=False)
h2("", "Consent for publication")
body("Not applicable.", indent=False)
h2("", "Availability of data and materials")
body("The datasets analysed in this study are publicly available at their respective sources: "
     "MetaBrain cis-eQTL via the MOLGENIS interface; the multisite chronic pain GWAS (Johnston "
     "et al. 2019) via the University of Glasgow data repository; eQTL Catalogue resources "
     "(ROSMAP; CommonMind) via the EMBL-EBI portal; FinnGen R13 summary statistics; and "
     "DGIdb annotations. All processed summary tables and analysis scripts generated in this "
     "work are available from the corresponding author on reasonable request.", indent=False)
h2("", "Competing interests")
body("The authors declare that they have no competing interests.", indent=False)
h2("", "Funding")
body("[Funding details to be completed].", indent=False)
h2("", "Authors' contributions")
body("[Author contributions to be completed].", indent=False)
h2("", "Acknowledgements")
body("Not applicable.", indent=False)

# =====================================================================
# FIGURE LEGENDS
# =====================================================================
h1("", "Figures and legends")
body("Figure 1. Overall study design and analytical workflow. Public data sources (brain "
     "cis-eQTL from MetaBrain, the multisite chronic pain GWAS, and external eQTL, FinnGen and "
     "DGIdb resources) feed a genome-wide cis-eQTL MR discovery stage, followed by "
     "triangulation through multi-SNP formal MR, multi-tissue Bayesian colocalization, "
     "summary-data MR, and cross-phenotype and phenome-wide analyses, yielding prioritized "
     "druggable targets (ILRUN, TRAF3, NLRX1).", indent=False)
add_figure("/home/user/pain_mr/04_figures/Figure1_study_design.png")
body("Figure 2. Volcano plot of the genome-wide cis-eQTL MR screen across 8,009 genes. The "
     "x-axis shows the MR causal effect on the chronic pain count and the y-axis the "
     "Benjamini-Hochberg-adjusted significance. Risk-increasing and protective FDR-significant "
     "genes are distinguished; the core targets are labelled.", indent=False)
add_figure("/home/user/pain_mr/04_figures/Figure2_volcano.png")
body("Figure 3. Multi-SNP cis-eQTL MR forest plot for the core targets. Per-SNP Wald ratios "
     "are shown with pooled fixed- and random-effects IVW estimates and 95% confidence "
     "intervals; the ILRUN instrument with opposite direction is highlighted.", indent=False)
add_figure("/home/user/pain_mr/04_figures/Figure3_forest.png")
body("Figure 4. Tissue-specific Bayesian colocalization. (A) PP.H4 across blood and two "
     "independent DLPFC datasets; (B) PP.H4 across 50-, 100- and 200-kb cis windows. The "
     "dashed line indicates the PP.H4=0.70 threshold.", indent=False)
add_figure("/home/user/pain_mr/04_figures/Figure4_coloc.png")
body("Figure S1. FinnGen R13 cross-phenotype validation heatmap showing odds ratios per 1-SD "
     "higher expression across eight neuropathic-pain endpoints; asterisks mark nominal "
     "P<0.05.", indent=False)
add_figure("/home/user/pain_mr/04_figures/FigureS1_finngen.png", width_cm=14)
body("Figure S2. Phenome-wide pleiotropy scan of the ILRUN lead variant, grouped by trait "
     "category and showing per-allele effects and directions.", indent=False)
add_figure("/home/user/pain_mr/04_figures/FigureS2_phemr.png", width_cm=14)

# =====================================================================
# TABLES
# =====================================================================
h1("", "Tables")
caption("Table 1. Multi-SNP cis-eQTL Mendelian randomization estimates for the prioritized targets.")
t1_rows = [
    ["ILRUN", "5", "1.023 (1.018-1.028)", "6.2x10-21", "1.84x10-5", "1.17x10-3", "3.16x10-4"],
    ["TRAF3", "3", "1.026 (1.017-1.035)", "1.18x10-8", "0.743", "0.706", "1.18x10-8"],
    ["NLRX1", "1", "0.958 (0.935-0.981)", "4.14x10-4", "1.000", "NA", "NA"],
    ["ITPR3", "2", "1.011 (1.002-1.019)", "0.0186", "4.11x10-6", "NA", "0.609"],
]
make_table(["Gene", "k", "IVW OR (95% CI)", "IVW P", "Cochran Q P", "Egger intercept P",
            "Random-effects P"], t1_rows)

caption("Table 2. Bayesian colocalization posterior probabilities (PP.H4) across tissues.")
t2_rows = [
    ["ILRUN", "0.994", "0.739", "0.984"],
    ["TRAF3", "0.877", "0.189", "0.063"],
    ["NLRX1", "0.471", "NA", "NA"],
]
make_table(["Gene", "Blood (eQTLGen)", "DLPFC (ROSMAP)", "DLPFC (CommonMind)"], t2_rows)

caption("Table 3. Independent summary-data MR (SMR) results using the BrainMeta resource.")
t3_rows = [
    ["ILRUN", "rs76967117", "0.0172", "3.40x10-8"],
    ["TRAF3", "rs7145882", "0.0244", "3.90x10-4"],
    ["NLRX1", "rs4938637", "-0.0383", "1.81x10-3"],
]
make_table(["Gene", "Top SNP", "b_SMR", "P_SMR"], t3_rows)

# =====================================================================
# SAVE FINAL
# =====================================================================
out = "/home/user/pain_mr/05_report/Chronic_pain_eQTL_MR_manuscript.docx"
doc.save(out)
print("FINAL manuscript saved:", out)
