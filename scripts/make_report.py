# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY=RGBColor(0x1A,0x2B,0x4A); BLACK=RGBColor(0,0,0); GREY="D9D9D9"
doc=Document()
sec=doc.sections[0]
sec.top_margin=sec.bottom_margin=Cm(2.5); sec.left_margin=sec.right_margin=Cm(2.5)

def set_font(run, cn="宋体", en="Times New Roman", size=12, bold=False, color=BLACK):
    run.font.name=en; run.font.size=Pt(size); run.font.bold=bold; run.font.color.rgb=color
    run._element.rPr.rFonts.set(qn("w:eastAsia"),cn)

def title(text):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(text); set_font(r,"黑体",size=18,bold=True,color=NAVY)
    p.paragraph_format.space_after=Pt(16); return p

def h1(text):
    p=doc.add_paragraph(); r=p.add_run(text); set_font(r,"黑体",size=15,bold=True,color=NAVY)
    p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(6); return p

def h2(text):
    p=doc.add_paragraph(); r=p.add_run(text); set_font(r,"黑体",size=13,bold=True,color=BLACK)
    p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(4); return p

def body(text, indent=True):
    p=doc.add_paragraph(); r=p.add_run(text); set_font(r,size=12)
    pf=p.paragraph_format; pf.line_spacing=1.5
    if indent: pf.first_line_indent=Pt(24)
    pf.space_after=Pt(0); return p

def caption(text):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(text); set_font(r,size=10.5); p.paragraph_format.space_after=Pt(8); return p

def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement("w:shd")
    sh.set(qn("w:fill"),color); tcPr.append(sh)

def make_table(headers, rows):
    t=doc.add_table(rows=1,cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.style="Table Grid"
    hc=t.rows[0].cells
    for i,h in enumerate(headers):
        hc[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
        r=hc[i].paragraphs[0].add_run(h); set_font(r,size=10.5,bold=True); shade(hc[i],GREY)
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
            r=cells[i].paragraphs[0].add_run(str(v)); set_font(r,size=10.5)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t

# ================= 封面标题 =================
title("可干预危险因素、炎症蛋白中介与药物靶点对慢性疼痛的多尺度孟德尔随机化研究")
sub=doc.add_paragraph(); sub.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=sub.add_run("——基于公开全基因组关联数据的因果推断分析报告"); set_font(r,"楷体",size=13)
sub.paragraph_format.space_after=Pt(14)

# ================= 执行摘要 =================
h1("一、执行摘要")
body("本研究采用两样本与多变量孟德尔随机化（MR）框架，基于公开全基因组关联研究（GWAS）数据，系统评估八类可干预因素对多部位慢性疼痛的因果效应，并结合炎症蛋白中介、贝叶斯共定位与药物靶点 MR 构建完整证据链。主结局为 Johnston 等 2019 年发布的多部位慢性疼痛 GWAS（约 38 万名欧洲人群），并以 FinnGen R13 的八类神经痛表型进行跨表型验证。")
body("核心结论是：高体重指数（BMI）、吸烟启动、失眠与重性抑郁障碍四类因素对慢性疼痛具有稳健的正向因果效应，且均通过最严格的 Bonferroni 校正；其中 BMI 的因果证据最强，并在独立 FinnGen 队列中对糖尿病周围神经病变得到 FDR 显著的验证。反向 MR 显示慢性疼痛与上述因素之间存在双向反馈。经典系统性炎症蛋白（C 反应蛋白、白细胞介素-6 受体）未表现出显著中介作用；吸烟相关位点与疼痛信号存在共定位，提示共享因果变异。药物靶点层面，基于大样本脑 eQTL 的进一步验证锁定两个通过 FDR 的 MAPK 通路靶点——MAPK3（ERK1）对灼痛/CRPS、MAP2K5（MEK5）对三叉神经痛均为保护性效应，且该效应在泛疼痛结局中不成立，提示神经痛亚型特异性。")

# ================= 研究背景与目的 =================
h1("二、研究背景与目的")
body("慢性疼痛，尤其是神经病理性疼痛，病因复杂且与生活方式、心理状态及神经炎症密切相关。传统观察性研究受混杂因素与反向因果制约，难以确立可干预因素与疼痛之间的因果关系。MR 利用配子形成时等位基因的随机分配，以遗传变异作为暴露的工具变量，可在满足相关性、独立性与排他性假设的前提下提供近似随机的因果推断。")
body("本研究的逻辑链为：可干预危险因素（生活方式与心理因素）→ 炎症蛋白中介 → 药物靶点，旨在回答三个问题：第一，哪些可干预因素因果性地增加慢性疼痛风险；第二，炎症蛋白是否介导上述效应；第三，JAK-STAT、MAPK 与离子通道等可成药靶点是否具有因果干预价值。")

# ================= 数据与方法 =================
h1("三、数据来源与分析方法")
h2("（一）数据来源")
make_table(["数据类别","数据集/来源","样本量","用途"],
[["主结局","Johnston 2019 多部位慢性疼痛","约380,000","主因果推断"],
 ["验证结局","FinnGen R13 八类神经痛表型","各表型不等","跨表型验证"],
 ["生活方式/心理暴露","OpenGWAS 八个 GWAS","9.1万–68万","危险因素"],
 ["炎症蛋白","Sun 2018 蛋白组及大样本炎症因子","3,301–575,531","中介分析"],
 ["eQTL","GTEx v8 脑区与神经组织","各组织不等","药物靶点MR"]])
h2("（二）工具变量与统计方法")
body("工具变量选取全基因组显著（P<5×10⁻⁸）且经连锁不平衡聚类（r²=0.001、窗口 10,000 kb）的独立 SNP。主分析采用逆方差加权法（IVW），并以 MR-Egger、加权中位数、MR-PRESSO、MRMix 与 RadialMR 进行稳健性验证；以 Cochran Q 检验异质性、MR-Egger 截距检验水平多效性、留一法评估单 SNP 驱动。进一步采用双向 MR、多变量 MR、两步蒙特卡洛中介（400 万次模拟）、贝叶斯共定位（coloc.abf）与基于 GTEx 的 eQTL-MR。多重检验采用 Benjamini-Hochberg FDR 与 Bonferroni 双重校正。")

# ================= 结果 =================
h1("四、分析结果")
h2("（一）主 MR：四类因素显著增加慢性疼痛风险")
body("IVW 主分析显示，BMI、吸烟启动、失眠与抑郁均显著增加慢性疼痛风险，且通过 Bonferroni 校正；睡眠时长、2 型糖尿病、体力活动与饮酒无显著效应。各暴露工具变量 F 统计量均远大于 10，不存在弱工具偏倚。")
make_table(["暴露","OR","95% CI","P 值","结论"],
[["BMI","1.187","1.159–1.217","9.3×10⁻⁴⁴","Bonferroni显著"],
 ["吸烟启动","1.172","1.128–1.217","3.9×10⁻¹⁶","Bonferroni显著"],
 ["失眠","1.612","1.374–1.891","4.6×10⁻⁹","Bonferroni显著"],
 ["抑郁","1.139","1.081–1.200","1.2×10⁻⁶","Bonferroni显著"],
 ["睡眠时长","0.899","0.791–1.023","0.106","不显著"],
 ["2型糖尿病","1.006","0.996–1.017","0.247","不显著"],
 ["体力活动","0.990","0.970–1.011","0.338","不显著"],
 ["饮酒","0.973","0.878–1.078","0.604","不显著"]])
doc.add_picture("/home/user/pain_mr/04_figures/fig1_forest.png",width=Cm(15))
last=doc.paragraphs[-1]; last.alignment=WD_ALIGN_PARAGRAPH.CENTER
caption("图1  可干预因素对多部位慢性疼痛的 IVW 因果效应森林图")

h2("（二）FinnGen 跨表型验证：BMI 对糖尿病神经病变效应获独立验证")
body("在八类 FinnGen 神经痛表型中，BMI 对糖尿病周围神经病变的效应通过 FDR 校正（OR=1.24，FDR=0.044），与主结果方向一致。BMI 对坐骨神经痛、药物性多发神经病变，以及失眠对三叉神经痛、灼痛等存在名义显著（P<0.05）但未通过 FDR，可能受罕见表型样本量与统计功效限制。")
make_table(["暴露","FinnGen 表型","OR","P 值","FDR"],
[["BMI","糖尿病周围神经病变","1.24","0.0055","0.044"],
 ["BMI","坐骨神经痛","1.33","0.0085","0.068"],
 ["饮酒","颈神经根病","18.33","0.0103","0.083"],
 ["BMI","药物性多发神经病变","1.66","0.0474","0.380"],
 ["失眠","三叉神经痛","2.59","0.0414","0.331"],
 ["失眠","灼痛/CRPS","6.47","0.0477","0.279"]])

h2("（三）双向 MR：慢性疼痛与危险因素存在双向反馈")
body("以慢性疼痛的独立遗传工具反向评估发现，疼痛对失眠、BMI、2 型糖尿病、吸烟与睡眠时长均存在 FDR 显著的反向效应，提示二者构成反馈循环而非单向作用。这一结果符合临床实际——慢性疼痛可诱发睡眠障碍、体重改变与吸烟增加，并在解读正向因果时需考虑反馈的存在。")

h2("（四）多变量 MR：BMI 独立效应稳健")
body("在同时纳入八类暴露、相互校正后，BMI 仍保持正向且 FDR 显著的独立效应（FDR=0.022），进一步确认其作为独立危险因素的地位。失眠与 2 型糖尿病在多变量模型中方向发生反转，提示暴露间存在较强共线性、且可用共同 SNP 有限，该结果不稳健，不宜过度解读。")

h2("（五）两步中介：经典炎症蛋白未构成显著中介")
body("第一段分析显示 BMI 显著升高 C 反应蛋白（P=2.4×10⁻⁴¹）与白细胞介素-6（P=1.3×10⁻⁷），吸烟显著升高 C 反应蛋白；但第二段中这些蛋白对慢性疼痛均无显著效应。基于 400 万次模拟的两步中介检验显示，所有间接效应的 95% 置信区间均跨越零，不支持 C 反应蛋白或白细胞介素-6 受体作为显著中介，提示 BMI 与吸烟对疼痛的作用可能通过其他通路而非这些系统性炎症标志物实现。")

h2("（六）贝叶斯共定位：吸烟与疼痛共享因果变异")
body("对六个核心位点的共定位分析中，吸烟相关位点 rs7938812 的后验概率 PP.H4=0.889（阈值 0.7），表明显性关联并非源于连锁不平衡假象，而是吸烟与疼痛共享同一因果变异，为吸烟的因果效应提供了强有力的机制支持。其余位点 PP.H4 均低于阈值。")
doc.add_picture("/home/user/pain_mr/04_figures/fig2_coloc.png",width=Cm(15))
doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
caption("图2  暴露与慢性疼痛位点的贝叶斯共定位 PP.H4 后验概率")

h2("（七）药物靶点 MR：GTEx 初步线索")
body("基于 GTEx 脊髓、神经与前扣带组织的 cis-eQTL 分析显示，MAPK1（ERK2）、JAK1 与钾通道 KCNQ2 对慢性疼痛存在名义显著效应（P<0.05），方向与神经炎症及兴奋性调控机制相符；但受脑组织样本量小、单 SNP 工具及多重校正限制，均未通过 FDR。")

h2("（八）大样本脑 eQTL 验证：两个 MAPK 通路靶点通过 FDR")
body("为克服 GTEx 小样本局限，进一步采用 MetaBrain 基底神经节大样本 cis-eQTL（16 个数据集 meta 分析）作为工具，在 FinnGen 八类神经病理性疼痛表型中重新检验。同一套工具在泛疼痛 MCP 上 FDR 全阴性，而在真神经痛表型上有两个靶点通过 FDR，提示 MAPK 通路作用具有神经痛亚型特异性。")
make_table(["靶点（基因/蛋白）","神经痛表型","OR","P 值","FDR","工具强度"],
[["MAPK3（ERK1）","灼痛/CRPS","0.719","0.00092","0.0275","cis eQTL P=4.2×10⁻¹¹²"],
 ["MAP2K5（MEK5）","三叉神经痛","0.819","0.0017","0.0499","cis eQTL P=5.8×10⁻¹⁰⁵"]])
body("两个靶点均为保护性效应（脑组织表达升高降低神经痛风险），且变异位于对应基因编码区附近，属规范 cis 工具。其中 MAPK3 区域多个 SNP 方向一致、FDR 余量较足，可信度较高；MAP2K5 的 FDR 接近临界值且为单 SNP，建议作为次要结果。")

# ================= 讨论与结论 =================
h1("五、讨论与结论")
body("本研究通过多尺度 MR 提供了等级清晰的因果证据。BMI 是跨主结局与独立验证队列最稳健、可干预的危险因素，且其独立效应在多变量校正后依然成立；吸烟的因果效应获得共定位支持，提示直接作用于疼痛相关变异；失眠与抑郁同样构成显著风险。临床上，体重管理、戒烟、睡眠与心理健康干预有望作为慢性疼痛一级预防与综合管理的重要抓手。")
body("炎症蛋白中介的阴性结果与药物靶点的阳性发现共同提示，疼痛的神经免疫机制更多依赖中枢局部组织与特定信号通路，而非循环中可测的经典炎症标志物。大样本脑 eQTL 验证锁定的 MAPK3（ERK1）与 MAP2K5（MEK5）两个保护性靶点，为 MAPK 通路在神经痛中的成药价值提供了人类遗传学证据；其在泛疼痛中不显著、在特定神经痛亚型中显著的特征，也提示未来研究应区分疼痛亚型、聚焦中枢 MAPK 信号。")

h1("六、研究局限性")
body("第一，MR 依赖工具变量的三项假设，水平多效性虽经多种方法检验仍难以完全排除；第二，主结局与部分暴露基于欧洲人群，结论向其他族裔的外推需谨慎；第三，蛋白组与 GTEx 脑组织样本量有限，制约了中介与靶点分析的统计功效，相关阴性或名义显著结果应理解为证据不足而非确定的无效应；第四，双向 MR 提示反馈循环，横断面遗传估计难以完全刻画动态因果过程。后续应结合更大样本、跨族裔 GWAS 及功能实验加以验证。")

# ================= 参考文献 =================
h1("主要参考数据与文献")
refs=[
"Johnston KJA, et al. Genome-wide association study of multisite chronic pain in UK Biobank. PLoS Genet. 2019.",
"FinnGen R13 summary statistics. https://r13.finngen.fi/",
"Elsworth B, et al. The MRC-IEU OpenGWAS data infrastructure. 2020.",
"Sun BB, et al. Genomic atlas of the human plasma proteome. Nature. 2018.",
"GTEx Consortium. The GTEx V8 analysis of QTLs across human tissues. 2020.",
"Liu M, et al. Association studies of up to 1.2 million individuals yield new insights into the genetic etiology of tobacco and alcohol use (GSCAN). Nat Genet. 2019.",
"Wray NR, et al. Genome-wide association analyses identify 44 risk variants for major depression (PGC). Nat Genet. 2018.",
"Giambartolomei C, et al. Bayesian test for colocalisation between pairs of genetic association studies. PLoS Genet. 2014."]
for i,x in enumerate(refs,1):
    p=doc.add_paragraph(); r=p.add_run(f"[{i}] {x}"); set_font(r,size=10.5)
    p.paragraph_format.line_spacing=1.3; p.paragraph_format.space_after=Pt(2)

out="/home/user/pain_mr/05_report/慢性疼痛多尺度MR分析报告.docx"
import os; os.makedirs(os.path.dirname(out),exist_ok=True)
doc.save(out); print("saved:",out)
