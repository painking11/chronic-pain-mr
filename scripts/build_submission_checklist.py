#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a Chinese submission checklist (Word) for JIR."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

NAVY = RGBColor(0x1A, 0x2B, 0x4A)
BLACK = RGBColor(0, 0, 0)
HEI = "黑体"; SONG = "宋体"

doc = Document()
sec = doc.sections[0]
sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)

normal = doc.styles["Normal"]
normal.font.name = SONG; normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), SONG)


def title(text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(text); r.font.name = HEI; r.font.size = Pt(18); r.bold = True
    r.font.color.rgb = NAVY
    r._element.rPr.rFonts.set(qn("w:eastAsia"), HEI)


def h(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.font.name = HEI; r.font.size = Pt(13); r.bold = True
    r.font.color.rgb = NAVY
    r._element.rPr.rFonts.set(qn("w:eastAsia"), HEI)


def item(text, bold_head=None):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Pt(14); p.paragraph_format.first_line_indent = Pt(-14)
    if bold_head:
        r0 = p.add_run(bold_head); r0.font.name = HEI; r0.font.size = Pt(11); r0.bold = True
        r0._element.rPr.rFonts.set(qn("w:eastAsia"), HEI)
    r = p.add_run(text); r.font.name = SONG; r.font.size = Pt(11)
    r._element.rPr.rFonts.set(qn("w:eastAsia"), SONG)


def note(text):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.font.name = SONG; r.font.size = Pt(10.5); r.italic = True
    r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    r._element.rPr.rFonts.set(qn("w:eastAsia"), SONG)


title("Journal of Inflammation Research 投稿检查清单")
note("说明：本清单对照英文手稿与投稿信使用；方括号 [ ] 内为需要你补充或确认的内容，请勿凭空保留占位。")

h("一、投稿前需要你提供的信息（手稿与投稿信中的占位）")
item("全部作者的英文姓名（拼音，姓前名后）及署名先后顺序。", "1. 作者名单：")
item("每位作者所在单位的英文标准全称、科室、城市、邮编、国家。", "2. 作者单位：")
item("通信作者姓名、有效邮箱、联系电话；通信作者用于接收全部邮件与校样。", "3. 通信作者：")
item("基金项目的英文正式名称与批准编号（如无基金可删除该段或写无）。", "4. 基金项目：")
item("按 CRediT 分工写明各人贡献（如设计、数据分析、写作、定稿），需全员同意。", "5. 作者贡献：")
item("建议每位作者注册并提供 ORCID（投稿系统可填）。", "6. ORCID：")

h("二、投稿系统需要上传 / 填写的内容")
item("Chronic_pain_eQTL_MR_manuscript.docx（已含摘要、正文、参考文献、图、表）。", "1. 主稿：")
item("Cover_letter.docx（已写好，补全通信作者信息与日期后导出）。", "2. 投稿信：")
item("如单独整理补充图/表，可作为 Supplementary Material 一并上传。", "3. 补充材料：")
item("在系统中填写标题、摘要、关键词、作者信息与单位，并与稿件保持一致。", "4. 系统字段：")

h("三、投稿前逐项检查")
item("确认全文无残留 [to be completed] / [ ] 占位，作者与单位信息一致。", "□ ")
item("确认 20 条参考文献真实、编号与正文上标一一对应，无编造文献。", "□ ")
item("确认 6 张图清晰、图注完整，3 张表数据与正文数值一致。", "□ ")
item("确认数据可用性、伦理（仅用公开汇总数据，免伦理审批）、利益冲突声明完整。", "□ ")
item("确认英文拼写、术语缩写首次出现有全称，图表编号连续。", "□ ")
item("确认未一稿多投、未重复发表，全体作者已阅读并同意投稿。", "□ ")

h("四、JIR 期刊关键信息")
item("金色开放获取（Gold OA），SCIE 收录，单盲同行评审（single anonymous）。", "• 出版模式：")
item("官方当前版面费约 US$4,385（世界其他地区；英国/欧元区另有标准），录用后才收取，投稿不收费。", "• 版面费：")
item("对中低收入国家及无力支付者提供减免/折扣，可在录用前后按官网政策申请。", "• 费用减免：")
item("平均投稿到发表约 16 周；首次决定通常较快（约 1–2 个月，以实际为准）。", "• 审稿周期：")
item("版权采用 CC BY 或 CC BY-NC；文章会进入 CLOCKSS / PMC 存档。", "• 版权存档：")
note("注：版面费与周期可能调整，投稿前以 Dovepress 官网期刊页面实时信息为准。")

h("五、投稿后流程")
item("系统分配稿件编号，进入编辑初筛与同行评审；留意邮箱（含垃圾邮件）。", "1. 等待处理：")
item("按审稿意见逐条回复，提交带修订痕迹版与点对点回复信（point-by-point response）。", "2. 修回：")
item("录用后处理版面费/减免、签署版权、核对终校样（proof），随后在线发表并分配 DOI。", "3. 录用后：")

out = "/home/user/pain_mr/05_report/JIR_submission_checklist.docx"
doc.save(out)
print("Checklist saved:", out)
