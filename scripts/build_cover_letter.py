#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a journal cover letter (Word) for the chronic pain eQTL-MR manuscript."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING

FONT = "Times New Roman"
BLACK = RGBColor(0, 0, 0)

doc = Document()
sec = doc.sections[0]
sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)

st = doc.styles["Normal"]
st.font.name = FONT; st.font.size = Pt(12)
st.element.rPr.rFonts.set(__import__("docx").oxml.ns.qn("w:eastAsia"), FONT)
st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
st.paragraph_format.space_after = Pt(10)


def run(text, bold=False, size=12, italic=False, space=8):
    r = doc.add_paragraph()
    r.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r.paragraph_format.space_after = Pt(space)
    rr = r.add_run(text)
    rr.font.name = FONT; rr.font.size = Pt(size); rr.bold = bold; rr.italic = italic
    return r


def body(text, justify=True, space=10):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(space)
    rr = p.add_run(text)
    rr.font.name = FONT; rr.font.size = Pt(12)
    return p


# ---- sender block ----
run("[Corresponding author full name]", bold=True, space=2)
run("[Department / Affiliation]", space=2)
run("[Institution, full postal address]", space=2)
run("Email: [email address]    Tel: [phone number]", space=14)

# ---- date ----
run("[Date: e.g. 5 December 2026]", space=14)

# ---- recipient ----
run("The Editor-in-Chief", bold=True, space=2)
run("Journal of Inflammation Research", space=2)
run("Dove Medical Press", space=14)

# ---- salutation ----
run("Dear Editor-in-Chief,", space=12)

# ---- paragraph 1: submission statement ----
body("We are pleased to submit our original research article entitled "
     "\u201cBrain cis-eQTL Mendelian randomization identifies ILRUN and TRAF3 as "
     "neuroinflammatory drug targets for chronic pain\u201d for consideration for "
     "publication in the Journal of Inflammation Research. The work is original, "
     "has not been published previously, and is not under consideration for "
     "publication elsewhere, in whole or in part.")

# ---- paragraph 2: background ----
body("Chronic pain, particularly pain affecting multiple body sites, is a leading "
     "cause of disability, yet the molecular mediators that causally connect "
     "inflammatory gene regulation to human chronic pain remain poorly defined, and "
     "current analgesics are limited by incomplete efficacy and serious adverse "
     "effects. Neuroinflammation driven by microglia, peripheral immune cells and "
     "pro-inflammatory cytokines is implicated in the transition to persistent pain, "
     "but most candidate targets have been nominated from small hypothesis-driven "
     "experiments with uncertain translation to humans.")

# ---- paragraph 3: methods and findings ----
body("Using only publicly available, unrestricted data, we integrated brain "
     "cis-expression quantitative trait loci (cis-eQTL) from MetaBrain with the "
     "largest genome-wide association study of multisite chronic pain (N = 387,649) "
     "and conducted an unbiased genome-wide scan followed by multi-SNP instrumental "
     "variable analysis, Bayesian colocalization across blood and two independent "
     "brain datasets, summary-data-based Mendelian randomization, cross-phenotype "
     "replication in eight FinnGen neuropathic-pain endpoints and a phenome-wide "
     "pleiotropy scan. We identify ILRUN as a robust, colocalized and previously "
     "unexploited target and TRAF3 as a clean, clinically actionable immune-mediated "
     "target, with NLRX1 retained as a protective candidate. Effect directions were "
     "consistent across independent methods and datasets.")

# ---- paragraph 4: significance / fit ----
body("These findings provide transparent, genetically anchored and tissue-mapped "
     "evidence that directly addresses the mechanistic and drug-target focus of the "
     "Journal of Inflammation Research, and they offer actionable candidates for "
     "first-in-class and repurposing strategies. All analyses are based on "
     "summary-level public data, and the complete scripts and processed tables are "
     "available to support reproducibility.")

# ---- paragraph 5: declarations ----
body("All authors have read and approved the final manuscript and meet the criteria "
     "for authorship. The authors declare no competing financial or personal "
     "interests. No ethical approval was required because this study used only "
     "publicly available, de-identified summary statistics. We suggest the work is "
     "of interest to readers across inflammation, neuroimmunology, pain medicine and "
     "therapeutic target discovery.")

# ---- closing ----
run("Thank you for your consideration. We look forward to your response.", space=16)
run("Yours sincerely,", space=20)
run("[Corresponding author signature]", space=2)
run("[Corresponding author full name]", space=2)
run("on behalf of all co-authors", space=2)

out = "/home/user/pain_mr/05_report/Cover_letter.docx"
doc.save(out)
print("Cover letter saved:", out)
