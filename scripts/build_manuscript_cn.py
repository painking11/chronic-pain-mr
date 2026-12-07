#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建慢性疼痛 cis-eQTL 孟德尔随机化研究中文手稿（Word，第二轮修订版），格式对照 JIR 范文。
引用使用文献 key，编号按正文首次出现顺序自动生成。"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1A, 0x2B, 0x4A)
BLACK = RGBColor(0, 0, 0)
SONG = "宋体"; HEI = "黑体"; TNR = "Times New Roman"

doc = Document()
sec = doc.sections[0]
sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)

normal = doc.styles["Normal"]
normal.font.name = TNR; normal.font.size = Pt(12)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), SONG)
normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
normal.paragraph_format.space_before = Pt(0); normal.paragraph_format.space_after = Pt(0)

# ===================== 参考文献（key -> 完整条目） =====================
REFS = {
 "Johnston2019": "Johnston KJA, Adams MJ, Nicholl BI, et al. Genome-wide association study of multisite chronic pain in UK Biobank. PLoS Genet. 2019;15(6):e1008164.",
 "deKlein2023": "de Klein N, Tsai EA, Vochteloo M, et al. Brain expression quantitative trait locus and network analyses reveal downstream effects and putative drivers for brain-related diseases. Nat Genet. 2023;55(3):377-388.",
 "Kerimov2021": "Kerimov N, Hayhurst JD, Peikova K, et al. A compendium of uniformly processed human gene expression and splicing quantitative trait loci. Nat Genet. 2021;53(9):1290-1299.",
 "Vosa2021": "Võsa U, Claringbould A, Westra HJ, et al. Large-scale cis- and trans-eQTL analyses identify thousands of genetic loci and polygenic scores that regulate blood gene expression. Nat Genet. 2021;53(9):1300-1314.",
 "Kurki2023": "Kurki MI, Karjalainen J, Palta P, et al. FinnGen provides genetic insights from a well-phenotyped isolated population. Nature. 2023;613(7942):508-518.",
 "Cannon2024": "Cannon M, Stevenson J, Stahl K, et al. DGIdb 5.0: a major update to the drug-gene interaction database. Nucleic Acids Res. 2024;52(D1):D1227-D1237.",
 "DaveySmith2014": "Davey Smith G, Hemani G. Mendelian randomization: genetic anchors for causal inference in epidemiological studies. Hum Mol Genet. 2014;23(R1):R89-R98.",
 "Hemani2018": "Hemani G, Zheng J, Elsworth B, et al. The MR-Base platform supports systematic causal inference across the human phenome. eLife. 2018;7:e34408.",
 "Bowden2015": "Bowden J, Davey Smith G, Burgess S. Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression. Int J Epidemiol. 2015;44(2):512-525.",
 "Bowden2016": "Bowden J, Davey Smith G, Haycock PC, Burgess S. Consistent estimation in Mendelian randomization with some invalid instruments using a weighted median estimator. Genet Epidemiol. 2016;40(4):304-314.",
 "Verbanck2018": "Verbanck M, Chen CY, Neale B, Do R. Detection of widespread horizontal pleiotropy in causal relationships inferred from Mendelian randomization between complex traits and diseases. Nat Genet. 2018;50(5):693-698.",
 "Hemani2017": "Hemani G, Tilling K, Davey Smith G. Orienting the causal relationship between imprecisely measured traits using GWAS summary data. PLoS Genet. 2017;13(11):e1007081.",
 "Giambartolomei2014": "Giambartolomei C, Vukcevic D, Schadt EE, et al. Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. PLoS Genet. 2014;10(5):e1004383.",
 "Zhu2016": "Zhu Z, Zhang F, Hu H, et al. Integration of summary data from GWAS and eQTL studies predicts complex gene targets. Nat Genet. 2016;48(5):481-487.",
 "Schmidt2020": "Schmidt AF, Finan C, Gordillo-Marañón M, et al. Genetic drug target validation using Mendelian randomisation. Nat Commun. 2020;11(1):3255.",
 "Sanderson2021": "Sanderson E, Spiller W, Bowden J. Testing and correcting for weak and pleiotropic instruments in two-sample multivariable Mendelian randomization. Stat Med. 2021;40(25):5434-5452.",
 "GBD2023": "GBD 2021 Low Back Pain Collaborators. Global, regional, and national burden of low back pain, 1990-2020, its attributable risk factors, and projections to 2050. Lancet Rheumatol. 2023;5(6):e316-e329.",
 "Nielsen2012": "Nielsen CS, Knud GP, Steingrímsdóttir ÓA. Twin studies of pain. Clin Genet. 2012;82(4):331-340.",
 "Basbaum2009": "Basbaum AI, Bautista DM, Scherrer G, Julius D. Cellular and molecular mechanisms of pain. Cell. 2009;139(2):267-284.",
 "Latremoliere2009": "Latremoliere A, Woolf CJ. Central sensitization: a generator of pain hypersensitivity by central neural plasticity. J Pain. 2009;10(9):895-926.",
 "Grace2014": "Grace PM, Hutchinson MR, Maier SF, Watkins LR. Pathological pain and the neuroimmune interface. Nat Rev Immunol. 2014;14(4):217-231.",
 "Inoue2018": "Inoue K, Tsuda M. Microglia in neuropathic pain: cellular and molecular mechanisms and therapeutic potential. Nat Rev Neurosci. 2018;19(3):138-152.",
 "Ji2019": "Ji RR, Donnelly CR, Nedergaard M. Astrocytes in chronic pain and itch. Nat Rev Neurosci. 2019;20(11):667-685.",
 "Fiore2023": "Fiore NT, Debs SR, Hayes JP, Duffy SS, Moalem-Taylor G. Pain-resolving immune mechanisms in neuropathic pain. Nat Rev Neurol. 2023;19(4):199-220.",
 "Barragan2020": "Barragán-Iglesias P, Lou TF, Bhat VD, et al. Type I interferons act directly on nociceptors to produce pain sensitization. J Neurosci. 2020;40(18):3517-3532.",
 "Skrivankova2021": "Skrivankova VW, Richmond RC, Woolf BAR, et al. The STROBE-MR statement. JAMA. 2021;326(16):1614-1621.",
 "Huerta2023": "Huerta MÁ, Garcia MM, García-Parra B, et al. Investigational drugs for the treatment of postherpetic neuralgia: systematic review of randomized controlled trials. Int J Mol Sci. 2023;24(16):12987.",
 "Wang2023": "Wang Y, Li J, Du C, et al. Mechanism and effects of STING-IFN-I pathway on nociception: a narrative review. Front Mol Neurosci. 2023;15:1081288.",
 "Ambrose2018": "Ambrose RL, Liu YC, Adams TE, Bean AGD, Stewart CR. C6orf106 is a novel inhibitor of the IRF3-dependent innate antiviral response. J Biol Chem. 2018;293(27):10561-10573.",
 "Ambrose2020": "Ambrose RL, Brice AM, Caputo AT, et al. Molecular characterisation of the ILRUN protein. Heliyon. 2020;6(6):e04115.",
 "Bi2020": "Bi X, Kuwano T, Lee PC, et al. ILRUN regulates lipoprotein metabolism in mice. Circ Res. 2020;127(11):1347-1361.",
 "Xiao2013": "Xiao Y, Jin J, Chang M, et al. Peli1 promotes microglia-mediated CNS inflammation by regulating Traf3 degradation. Nat Med. 2013;19(5):595-602.",
 "Pickering2021": "Pickering RJ, Booty LM. NLR in eXile: emerging roles of NLRX1 in health and disease. Immunology. 2021;162(3):268-280.",
 "Chen2023": "Chen O, Luo X, Ji RR. Macrophages and microglia in inflammation and neuroinflammation and their therapeutic implications. Med Rev. 2023;3(5):381-407.",
 "Birney2022": "Birney E. Mendelian randomization. Cold Spring Harb Perspect Med. 2022;12(4):a041302.",
 "Young2021": "Young AMH, et al. A map of transcriptional heterogeneity and regulatory variation in human microglia. Nat Genet. 2021;53(6):861-868.",
 "Kuleshov2016": "Kuleshov MV, Jones MR, Rouillard AD, et al. Enrichr: a comprehensive gene set enrichment analysis web server 2016 update. Nucleic Acids Res. 2016;44(W1):W90-W97.",
 "Ochoa2023": "Ochoa D, Hercules A, Carmona M, et al. The next-generation Open Targets Platform: reimagined, redesigned, rebuilt. Nucleic Acids Res. 2023;51(D1):D1353-D1359.",
 "Gaulton2017": "Gaulton A, Hersey A, Nowotka M, et al. The ChEMBL database in 2017. Nucleic Acids Res. 2017;45(D1):D945-D954.",
 "Purcell2007": "Purcell S, Neale B, Todd-Brown K, et al. PLINK: a tool set for whole-genome association and population-based linkage analyses. Am J Hum Genet. 2007;81(3):559-575.",
 "Bonfield2021": "Bonfield JK, Marshall J, Danecek P, et al. HTSlib: C library for reading/writing high-throughput sequencing data. Gigascience. 2021;10(2):giab007.",
 "Cui2025": "Cui Z, Qiu J, Lin J, Fu Y, Lin L. Discovering genetically-supported drug targets for multisite chronic pain through multi-omics Mendelian randomization and single-cell RNA-sequencing. Neuroscience. 2025;572:254-268.",
}
_order = []

def _cite_nums(keys):
    nums = []
    for k in keys:
        if k not in _order:
            _order.append(k)
        nums.append(_order.index(k) + 1)
    return nums


def _r(run, size=12, bold=False, italic=False, color=BLACK, cn=SONG, en=TNR):
    run.font.name = en; run.font.size = Pt(size); run.bold = bold
    run.italic = italic; run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), cn)


def zh_title(text):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(12)
    _r(p.add_run(text), size=18, bold=True, cn=HEI, color=NAVY)
    return p


def h1(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6); p.paragraph_format.keep_with_next = True
    _r(p.add_run(text), size=14, bold=True, cn=HEI, color=NAVY)
    return p


def h2(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3); p.paragraph_format.keep_with_next = True
    _r(p.add_run(text), size=12, bold=True, cn=HEI, color=NAVY)
    return p


def body(text, indent=True, italic=False):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.first_line_indent = Pt(24)
    _r(p.add_run(text), size=12, italic=italic)
    return p


def body_cite(text, keys, indent=True):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.first_line_indent = Pt(24)
    _r(p.add_run(text), size=12)
    nums = _cite_nums(keys)
    rr = p.add_run("[%s]" % ",".join(str(n) for n in nums))
    rr.font.name = TNR; rr.font.size = Pt(9); rr.font.superscript = True
    rr.font.color.rgb = BLACK
    rr._element.rPr.rFonts.set(qn("w:eastAsia"), SONG)
    return p


def lab(label, text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(4)
    _r(p.add_run(label), size=12, bold=True, cn=HEI)
    _r(p.add_run(text), size=12)
    return p


def caption(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    _r(p.add_run(text), size=11, bold=True, cn=HEI, color=NAVY)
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
        pp.paragraph_format.line_spacing = WD_LINE_SPACING.SINGLE


def make_table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    hc = t.rows[0].cells
    for i, htext in enumerate(headers):
        hc[i].text = ""; p = hc[i].paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _r(p.add_run(htext), size=10.5, bold=True, cn=HEI, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(hc[i], "1A2B4A"); no_indent(hc[i])
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""; p = cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else WD_ALIGN_PARAGRAPH.LEFT
            _r(p.add_run(str(val)), size=10.5)
            no_indent(cells[i])
            if ri % 2 == 1:
                shade(cells[i], "F2F2F2")
    if widths:
        for i, w in enumerate(widths):
            for r in t.rows:
                r.cells[i].width = Cm(w)
    return t


# ============================== 标题与作者 ==============================
zh_title("脑表达数量性状位点孟德尔随机化鉴定慢性疼痛的遗传学支持候选基因")
body("王学昌¹，郭旭东²，薛万宝²，张雪莹²，马迎存³*", indent=False)
body("¹深圳市中医院；²河南中医药大学骨伤学院；³河南省中医院", indent=False)
body("*通信作者：马迎存；单位：河南省中医院；邮箱：861923631@qq.com", indent=False)

# ============================== 结构式摘要 ==============================
h1("摘要")
lab("目的：", "观察性研究提示神经炎症参与慢性疼痛的发生与维持，但炎症基因调控与人类慢性疼痛之间因果联系的具体分子介质仍不明确。本研究旨在基于公开的全基因组关联研究（GWAS）与表达数量性状位点（eQTL）汇总数据，通过多阶段孟德尔随机化（MR）框架识别并优先排序慢性疼痛的候选调控基因。")
lab("方法：", "以脑 cis-eQTL 为工具变量、多部位慢性疼痛（MCP，定量疼痛部位计数，N=387,649）为主要结局，开展无偏的全基因组 cis-eQTL MR 扫描；以多单核苷酸多态性（SNP）逆方差加权（IVW）估计基因表达每升高一个标准差（SD）对应的疼痛部位计数变化，并辅以加权中位数、MR-Egger、MR-PRESSO 离群校正、贝叶斯共定位以及带异质性工具相关检测（HEIDI）的汇总数据 MR（SMR）。以独立的原代小胶质细胞 eQTL、FinnGen 八种神经痛表型及多变量 MR（MVMR）评估独立性与直接效应，并通过全表型组关联分析（pheWAS）、功能富集及 Open Targets、ChEMBL 与药物基因交互数据库（DGIdb）核对注释。报告遵循 STROBE-MR 规范。")
lab("结果：", "全基因组扫描共纳入 8,009 个基因，其中 316 个经错误发现率（FDR）校正后显著（155 个风险方向、161 个保护方向）。ILRUN 由同一分析内 5 个独立工具代表（其中一个为方向相反的离群工具），IVW 效应 β=0.0225（95% 置信区间 0.0178–0.0272，P=6.24×10⁻²¹），即表达每升高 1 SD 疼痛部位计数平均增加约 0.023 个部位；SMR 关联经 HEIDI 检验未拒绝单一共享因果变异（P_HEIDI=0.493，20 个 SNP）。MR-PRESSO 识别并剔除该离群工具后效应方向不变（β=0.0252）。TRAF3 的 IVW 效应为 0.0259（0.0170–0.0348，P=1.18×10⁻⁸），HEIDI P=0.613。NLRX1 呈保护方向（β=−0.0431，P=4.14×10⁻⁴）。在独立小胶质细胞 eQTL 中，工具 SNP 均被覆盖但效应不显著且精度低；FinnGen 40 项检验经 FDR 校正后无显著关联（最小校正 P=0.096）。MVMR 调整 BMI、身高、吸烟与教育后，ILRUN 直接效应的置信区间仍包含总效应，结果无定论（β=0.0056，P=0.654）。以脑表达基因为背景、按方向分开的富集分析显示，MHC I 类抗原呈递在保护方向基因中显著富集。")
lab("结论：", "本研究为 ILRUN、TRAF3 与 NLRX1 与慢性疼痛之间的遗传关联提供了多方法证据，但独立小胶质细胞、FinnGen 及 MVMR 结果提示这些关联的组织独立性与直接效应尚不确定，效应量亦较小。因此，三者应被表述为遗传学支持的候选基因，而非确证的因果药物靶点，其机制与成药价值有待功能实验与独立队列验证。")
lab("关键词：", "慢性疼痛；孟德尔随机化；表达数量性状位点；共定位；候选基因；ILRUN；TRAF3；NLRX1")

# ============================== 引言 ==============================
h1("引言")
body_cite("慢性疼痛通常指持续三个月以上、超过正常组织愈合时间的疼痛，是常见且致残率高的病症之一。人群调查显示，约三分之一的成年人经历某种形式的慢性疼痛，其中相当一部分患者在多个身体部位同时报告疼痛，这一模式往往伴随更重的病情、更差的健康状况与更高的医疗资源消耗。随着人口老龄化与肥胖问题加剧，慢性疼痛的疾病负担持续上升，而现有镇痛药物受限于疗效不充分及不良反应，阿片类药物依赖与过量使用的风险尤为突出，临床上亟需新的、基于机制的治疗靶点。", ["GBD2023","Basbaum2009"])
body_cite("越来越多的证据表明，神经炎症参与急性疼痛向慢性疼痛的转变。驻留小胶质细胞与星形胶质细胞的活化、外周免疫细胞的募集，以及促炎细胞因子、Ⅰ型干扰素和肿瘤坏死因子（TNF）的释放，可使伤害感受性神经元致敏，并重塑脊髓与脑内的疼痛环路。免疫系统与神经系统在血脑界面之间存在广泛交流，炎症信号既可起源于中枢神经系统内部，也可来自外周免疫细胞。然而，能够将炎症基因调控与人类慢性疼痛因果联系起来的具体分子介质仍未完全明确，许多候选分子来自规模较小、假设驱动的实验，向人类转化的证据并不确定。", ["Grace2014","Inoue2018","Ji2019","Barragan2020","Wang2023"])
body_cite("孟德尔随机化以遗传变异作为工具变量，利用等位基因在受孕时的随机分配来推断可改变暴露对结局的因果影响，从而减少混杂与反向因果。当以 eQTL 作为工具时，cis-eQTL MR 可检验特定基因遗传预测表达的因果效应，为药物靶点验证提供线索。任何单一工具变量分析的局限在于，关联可能源于 eQTL 与另一因果变异之间的连锁不平衡，或源于水平多效性；这些问题可通过在独立工具、贝叶斯共定位、HEIDI 及 SMR 等互补方法之间交叉验证来加以应对。", ["DaveySmith2014","Schmidt2020","Birney2022"])
body_cite("随着大型、公开可获取的 GWAS 与 eQTL 资源日益丰富，已能够突破预先选择的通路，开展无偏的全基因组因果基因搜索。需要指出的是，已有研究使用同一 MCP GWAS 通过多组学 MR 与单细胞测序识别候选基因，但其提名的基因与本研究不同。本研究将 MetaBrain 脑 cis-eQTL 与 MCP GWAS 相结合，应用整合全基因组扫描、多 SNP 估计、共定位、带 HEIDI 的 SMR、独立小胶质细胞 eQTL、FinnGen 验证、MVMR、pheWAS、功能富集及系统注释的多阶段框架，旨在识别并优先排序候选基因，并如实呈现证据的强度与局限。", ["Cui2025"])

# ============================== 材料与方法 ==============================
h1("材料与方法")
h2("研究设计与数据来源")
body_cite("本研究采用两样本 MR 框架，全部使用公开可获取、无需审批的 GWAS 与 eQTL 汇总统计数据。双生子研究估计慢性广泛疼痛、偏头痛等表型的遗传力约为 35%–50%，为从遗传调控层面探究慢性疼痛提供了合理性。研究预先设定为多阶段设计：先以 MCP GWAS 进行全基因组发现扫描，再通过多 SNP 估计、跨组织共定位、带 HEIDI 的 SMR、独立小胶质细胞 eQTL、FinnGen 神经痛表型、MVMR 及 pheWAS 进行评估；多个证据层之间的一致性，而非任一单一 P 值，构成候选基因优先排序的基础。整体研究设计见图 1。由于本研究为公开汇总数据的回顾性分析，研究时期由底层 GWAS 数据集的发布日期决定，而非前瞻性随访间隔。", ["Nielsen2012"])

h2("脑 cis-eQTL 数据")
body_cite("脑 cis-eQTL 来自 MetaBrain 资源（第 2 版），该资源整合了 14 个脑表达数据集及网络分析，是对多种脑相关疾病 eQTL 的大规模荟萃分析。全部 cis-eQTL 记录通过其公开数据接口获取并在本地完成过滤，效应量以标准化表达 SD 为单位；eQTL 数据的统一处理流程参考 eQTL Catalogue 的标准化规范。位于所调控基因内部或邻近区域的 cis 作用工具，机制解释相对清晰。", ["deKlein2023","Kerimov2021"])

h2("多部位慢性疼痛 GWAS 与效应尺度")
body_cite("主要结局为 MCP 全基因组关联研究。该表型为基于英国生物样本库构建的定量性状，记录个体在七个身体部位（头、颈、背、腹、髋、膝、全身）报告疼痛的部位计数，取值范围 0–7，样本量 N=387,649。汇总统计中的效应为定量尺度的回归系数 β 及其标准误，而非比值比；为便于与既往文献对照，同时报告指数化效应 exp(β)。本研究所有 MR 效应的单位均为基因表达每升高 1 SD 所对应的疼痛部位计数变化。", ["Johnston2019"])

h2("工具变量选择")
body("对每个基因，独立工具变量按以下标准选择：（1）工具与暴露在全基因组水平显著相关（P<5×10⁻⁸）；（2）以 1000 基因组欧洲人群参考面板进行连锁不平衡（LD）剪枝，保留相互独立的变异（r²<0.001、窗口 10 Mb）；（3）每个工具的 F 统计量均大于 10，以降低弱工具偏倚；（4）排除回文及链模糊变异。对工具数较少的基因，在 cis 区域内采用位点水平较宽松阈值（P<5×10⁻⁶）补充次级工具，并在结果中明确区分主工具与次级工具、报告工具数量及 F 统计量。")

h2("全基因组 cis-eQTL MR 扫描与优先级规则")
body("在发现阶段，对每个基因以其 lead cis-eQTL 作为单工具，采用 Wald 比值法估计遗传预测基因表达对 MCP 的效应，并以 Benjamini–Hochberg（BH）方法在全基因组范围内控制 FDR，q<0.05 定义为 FDR 显著。由 316 个 FDR 基因到核心候选的优先级规则依次为：（1）血液 eQTL 共定位后验 PP.H4 的高低；（2）可成药注释；（3）是否具备多个独立工具且方向一致；（4）SMR/HEIDI 与脑共定位的支持程度。全部 316 个基因的 MR、共定位、SMR 与注释见随稿补充表，表 3 仅展示核心候选而非完整注释。")

h2("多 SNP 两样本 MR 分析")
body_cite("对通过发现阶段的基因，将全部独立 cis 工具整合，以乘法随机效应 IVW 作为主要估计，该方法在工具有效时统计效能较高，效应以 β 及 95% 置信区间报告，双侧 P<0.05 视为名义显著。互补方法包括：（1）MR-Egger 回归，允许截距项以检验方向多效性，并报告截距及其 P 值；（2）加权中位数估计，当至多 50% 的工具无效时仍可给出一致估计。对存在异质性的基因，加用随机效应 IVW，通过放大标准误容纳变异间差异。", ["Bowden2015","Bowden2016"])

h2("敏感性、离群与 MR-PRESSO")
body_cite("采用 Cochran Q 检验评估工具间异质性，P<0.05 提示显著异质性；采用留一法逐一剔除单个 SNP 确认总体估计不依赖任一单变异；以 MR-Egger 截距检验方向多效性。对工具数不少于 4 个的 ILRUN，加用 MR-PRESSO 进行全局离群检验、识别具体离群变异并报告离群校正后的效应；对工具数不足 4 个的 TRAF3 与 NLRX1，MR-PRESSO 不适用，以 Egger 截距、Q 检验与留一法作为替代，并明确说明其检验能力有限、不能等同于 MR-PRESSO。以 Steiger 方向检验确认工具对暴露的解释强于对结局的解释。", ["Verbanck2018","Hemani2017"])

h2("贝叶斯共定位分析")
body_cite("为区分共享因果变异与连锁导致的偶然重叠，对 eQTL 与 MCP 关联运行近似贝叶斯因子共定位（coloc.abf），报告五个后验概率 PP.H0 至 PP.H4，其中 PP.H4 表示单一共享因果变异，PP.H4>0.70 视为支持共定位。所有 coloc.abf 分析采用默认先验，即 p1=p2=1×10⁻⁴、p12=1×10⁻⁵；血液与 CommonMind 分析的 cis 窗口为基因两侧各 100 kb。另以基因中心 ±50、±100、±200 kb 的窗口在 ROSMAP 数据上重复作为敏感性检验。血液 eQTL 来自 eQTLGen。需特别说明，脑共定位所用的 ROSMAP 与 CommonMind（CMC）均为 MetaBrain 14 个组成数据集之一，二者与 MetaBrain 存在样本重叠，因此它们之间的一致性属于同一资源内部的复核，而非独立验证。", ["Giambartolomei2014","Vosa2021"])

h2("SMR 与 HEIDI")
body_cite("作为独立因果检验，采用 SMR（1.4.3 版），以 BESD 格式的脑 cis-eQTL 与 COJO 格式的 MCP 汇总统计进行分析。本研究以 1000 基因组第三阶段欧洲个体的 LD 参考面板运行 HEIDI，报告每个基因的 HEIDI P 值与纳入 SNP 数；HEIDI P>0.05 表示不拒绝关联由单一共享因果变异驱动、而非连锁导致。", ["Zhu2016"])

h2("独立小胶质细胞 eQTL")
body_cite("为获得 MetaBrain 之外的脑内细胞类型证据，使用 Young 等发表的原代小胶质细胞 cis-eQTL（eQTL 映射约 93–104 个欧洲个体，不在 MetaBrain 14 个数据集内）。该资源通过远程索引按核心基因区域提取，记录工具 SNP 在小胶质细胞中的效应、标准误与 P 值；受样本量限制，该数据在全基因组显著阈值下功效不足，故不用于推断脑表达效应的有无，也不进行正式共定位。", ["Young2021"])

h2("FinnGen 跨表型验证")
body_cite("为检验候选基因能否推广至 MCP 表型之外，在 FinnGen R13 的八种神经痛终点重复 lead 工具 MR，包括带状疱疹后神经痛、三叉神经痛、坐骨神经痛、颈神经根病、腰骶神经根病、糖尿病神经病变、药物性多神经病变及灼性神经痛。对全部 40 项基因×表型检验同时报告名义 P 值与 BH 校正 P 值。需注意，这些神经痛诊断与 MCP 的疼痛部位计数在构念上不同，且终点更罕见、统计效能较低。", ["Kurki2023"])

h2("pheWAS、MVMR 与功能富集")
body_cite("为刻画工具的多效性，查询 lead SNP 在 OpenGWAS 各表型中的 per-allele 关联（即 pheWAS，而非 MR），对同一表型的多个来源去重并做 BH 校正。MVMR 将基因表达与 BMI、身高、吸烟启动、教育年限同时纳入，估计表达对 MCP 的直接效应；对 TRAF3 另加入淋巴细胞计数。对每个可估模型报告 Sanderson–Windmeijer 条件 F 统计量及模型识别状态。功能富集以实际筛选的 8,009 个脑表达基因为背景，按风险与保护方向分别采用超几何检验并做 BH 校正，基因集库通过 Enrichr 平台获取。", ["Hemani2018","Sanderson2021","Kuleshov2016"])

h2("注释核对与统计软件")
body_cite("将 FDR 显著基因对照 DGIdb 注释，并以 Open Targets Platform 与 ChEMBL 独立核对靶类别、直接药物及作用类型，报告资源版本与查询日期。数据处理与统计分析在 Python 环境完成，结合 PLINK1.9、SMR 及基于 HTSlib 的 pysam；全部脚本、中间表与参数均保留以支持可重复性。本研究的设计、分析与报告遵循 STROBE-MR 声明。", ["Cannon2024","Ochoa2023","Gaulton2017","Purcell2007","Bonfield2021","Skrivankova2021"])

# ============================== 结果 ==============================
h1("结果")
h2("全基因组 cis-eQTL MR 扫描")
body("以 lead cis-eQTL 为单工具，对 8,009 个基因在 MCP 上开展无偏 Wald 比值扫描（图 2）。经 BH 校正后，共 316 个基因达到 FDR<0.05，其中 155 个为风险方向（表达升高伴随疼痛部位增多）、161 个为保护方向；另有部分基因仅达名义显著而未通过 FDR，作为探索性候选保留。该结果表明脑基因表达的遗传调控与 MCP 之间存在广泛而双向的关联，而非局限于少数预先假设的通路。")

h2("多 SNP 两样本 MR：β 尺度效应")
body("对核心基因整合全部独立 cis 工具后，多 SNP 估计（图 3、表 1）以表达每 1 SD 对应的疼痛部位计数变化表示。")
body("ILRUN 由 5 个独立工具代表，IVW 效应 β=0.0225（95% CI 0.0178–0.0272，P=6.24×10⁻²¹），加权中位数方向一致（β=0.0252）。Cochran Q 检验显示存在异质性（Q=27.2，P=1.84×10⁻⁵）；随机效应 IVW 下效应仍显著（P=3.16×10⁻⁴）。MR-Egger 斜率为 0.0092，其截距为 0.0128、截距 P=1.17×10⁻³，提示存在方向多效性，故需进一步离群分析。")
body("TRAF3 由 3 个独立工具代表，IVW 效应 β=0.0259（0.0170–0.0348，P=1.18×10⁻⁸），加权中位数 β=0.0268；Q 检验未发现异质性（P=0.743），MR-Egger 截距不显著（P=0.706）。NLRX1 仅一个独立工具，呈保护方向（β=−0.0431，−0.0670 至 −0.0192，P=4.14×10⁻⁴）。ITPR3 虽单 SNP 层面名义显著（β=0.0105，P=0.0186），但随机效应不显著（P=0.609），故降级为次要候选。")

h2("ILRUN 离群分析、MR-PRESSO 与 Egger 复核")
body("在 ILRUN 的 5 个工具中，rs9469813 是唯一个体方向相反的工具，但其 F 统计量为 79.85、并非弱工具；F 最低的工具为 rs3800406（F=19.08，仍大于 10）。MR-PRESSO 全局检验 P=0.0001，提示确有离群；逐点检验显示 rs9469813 为唯一离群变异，其余 4 个工具均非离群。剔除该变异后，4 个方向一致工具的 IVW 效应为 β=0.0252（0.0204–0.0301，P=1.42×10⁻²⁴），异质性消失（Q 检验 P=0.186）；MR-PRESSO 离群校正后的效应同为 0.0252，方向不变且仍高度显著，说明 ILRUN 的总体方向不依赖该反向工具。")
body("应审稿人要求，在剔除 rs9469813 后对剩余 4 个 SNP 重跑 MR-Egger：截距为 0.0155（P=0.0399），依然显著，斜率为 0.0056（P=0.310）。这表明方向多效性并不完全由该离群变异驱动；但需注意，仅 4 个 SNP 时 Egger 回归自由度很低、估计本身不稳定，截距检验的可靠性有限，故因果解读仍应保持谨慎。")

h2("工具强度、方向检验与留一法")
body("全部 11 个独立工具的 F 统计量均大于 10。ILRUN 五个工具的 F 为 19.1–769.2（均值 183.1），TRAF3 三个为 22.5–187.6（均值 82.0），NLRX1 为 54.0，ITPR3 两个为 27.7–81.1。")
body("Steiger 方向检验确认因果方向为基因表达指向疼痛，不支持反向因果。留一法显示 ILRUN 剔除任一工具后 exp(β) 为 1.021–1.026、全部显著，TRAF3 为 1.025–1.027、全部显著，说明总体估计不依赖任何单一变异；作为对照，ITPR3 剔除 rs658087 后不再显著（P=0.318），印证其不稳健与降级处理。")

h2("贝叶斯共定位与独立性说明")
body("ILRUN 在血液 eQTL 中 PP.H4=0.994，在 ROSMAP 与 CommonMind 中分别为 0.739 与 0.984，两个脑数据集均达到 0.70 阈值、支持共定位。TRAF3 血液 PP.H4=0.877，但 ROSMAP 与 CommonMind 分别为 0.189 与 0.063，均不支持脑内共定位。NLRX1 血液 PP.H4=0.471，未达阈值（图 4、表 2）。窗口敏感性方面，在 ROSMAP 以基因中心 ±50、±100、±200 kb 重复时，ILRUN 的 PP.H4 为 0.945、0.906、0.761，始终高于阈值，TRAF3 为 0.214、0.192、0.191，始终低于阈值，结论不随窗口改变。由于 ROSMAP 与 CommonMind 均为 MetaBrain 组成数据集，上述脑内结果应理解为同一资源内部的一致性复核，而非独立验证。")

h2("SMR 与 HEIDI")
body("带 HEIDI 的 SMR 对三个核心基因给出与多 SNP MR 方向一致的结果（表 2）。ILRUN 的 SMR 效应为 0.0172（P=3.40×10⁻⁸），HEIDI P=0.4928（20 个 SNP）；TRAF3 为 0.0244（P=3.90×10⁻⁴），HEIDI P=0.6130（20 个 SNP）；NLRX1 为 −0.0383（P=1.81×10⁻³），HEIDI P=0.3826（19 个 SNP）。三者 HEIDI P 均大于 0.05，不拒绝关联由单一共享因果变异驱动，SMR 由此成为有 HEIDI 支持的独立因果方法。")

h2("独立小胶质细胞 eQTL")
body("在 Young 等原代小胶质细胞 eQTL 中，核心基因的工具 SNP 均被覆盖且 imputation 质量较高（r²=0.98–0.999），但效应均不显著且标准误较大：ILRUN 的 rs3800461 β=0.067（SE=0.175，P=0.701）、rs9469813 β=0.031（SE=0.212，P=0.885）、rs3800406 β=−0.032（SE=0.199，P=0.871），TRAF3 的 rs3803286 β=0.043（SE=0.131，P=0.746），NLRX1 的 rs4938637 β=0.336（SE=0.240，P=0.165）。由于该样本仅约百人，在全基因组显著阈值下缺乏功效，这些不显著结果属于预期且无信息量，既不能作为反对脑表达效应的证据，也不与富集结果作相互印证；其价值仅在于如实呈现工具 SNP 在小胶质细胞中的不确定效应。")

h2("FinnGen 跨表型验证")
body("在 FinnGen 八种神经痛终点的 40 项检验中，3 项达名义 P<0.05，但经 BH 校正后无任何关联显著（最小校正 P=0.096）。部分名义信号的方向还与主分析相反。结合神经痛诊断与 MCP 构念不同、终点事件数较少，这一结果应客观描述为未能在独立神经痛表型中重复，而非部分支持。这里的 40 项检验来自 ILRUN 两个独立工具各跑 8 个表型（16 项），以及 TRAF3、NLRX1、ITPR3 各 8 项（各 8 项），合计 40。")

h2("pheWAS 与 MVMR")
body("pheWAS 去除暴露自身 eQTL 并按基因、SNP、表型去重后保留 468 个关联，BH 校正后仍普遍显著，集中于人体测量（身高、体重、去脂体重）与代谢、生化性状，表明工具 SNP 确有广泛的水平多效关联，不能据此声称无多效性。")
body("MVMR 方面，ILRUN 全模型纳入基因表达、BMI、身高、吸烟与教育共 5 个暴露、使用 5 个工具，属于恰好识别（just-identified），无法进行过度识别检验（自由度为 0）。其表达直接效应为 β=0.0056（95% CI −0.0189 至 0.0301，P=0.654）。关键在于，该置信区间仍包含总效应 0.0225，因此数据对“效应无衰减”与“效应大幅衰减”同样兼容，不能据此判定效应被介导或已消失，只能表述为无定论。Sanderson–Windmeijer 条件 F 显示，基因表达本身条件 F 很高（约 1,606），但 BMI、身高、吸烟、教育在控制其他暴露后条件 F 仅 0.48、0.53、0.05、0.04，均为弱工具，意味着该直接效应估计可能不稳定，而非真实的零效应。")
body("TRAF3 仅有 3 个工具，对 5 个暴露的全模型属于识别不足（under-identified），无法同时估计，而非“弱识别”。可估计的是每次纳入 2 个协变量、共 3 个参数的简化模型（均为恰好识别）：调整吸烟、教育或淋巴细胞时表达效应保持约 0.026、仍显著，但调整 BMI 与身高时估计不精确、方向改变且不显著，各协变量条件 F 普遍很低，结果并不稳定。NLRX1 与 ITPR3 工具数不足，无法进行有意义的 MVMR。若要正式检验中介，需要进一步的两步 MR（基因表达→中介因素、中介因素→疼痛），本研究现有数据不足以支持该结论。")

h2("功能富集与注释核对")
body("以 8,009 个脑表达基因为背景、按方向分开的富集分析显示，保护方向 161 个基因在 GO 生物过程的 MHC I 类内源抗原加工与呈递（经内质网途径、TAP 非依赖等条目）显著富集（最小 BH q=2.0×10⁻⁴，重叠基因为 RAET1E、RAET1G、ULBP2、ULBP1 等 NKG2D 配体），并伴随 NK 细胞介导免疫与 T 细胞毒性相关条目；风险方向 155 个基因未见校正后显著条目。在脑表达背景下，既往全基因组背景报告的神经营养因子信号不再显著。Reactome、KEGG、Hallmark 均无校正后显著通路。")
body("CellMarker 与 PanglaoDB 库检验的是细胞标志基因重叠（marker overlap）而非通路富集，其小胶质相关条目不显著，并不能排除小胶质细胞的贡献，仅说明该基因集与已收录的小胶质标志重叠不明显。Open Targets 显示三个核心基因均无直接的已批准或临床候选药物，支持其新颖性；ChEMBL 确认 temsirolimus 的作用靶点为 FKBP12（复合物进而抑制 mTOR），与 NLRX1 无关。")

# ============================== 讨论 ==============================
h1("讨论")
body("本研究在无偏全基因组扫描基础上，整合多 SNP MR、MR-PRESSO、共定位、带 HEIDI 的 SMR、独立小胶质细胞 eQTL、FinnGen、MVMR、pheWAS、功能富集及多库注释，对 ILRUN、TRAF3 与 NLRX1 与慢性疼痛的关联进行了重新评估。结合第二轮复核，证据强度需作更谨慎的判断。")

h2("ILRUN：关联稳健但直接效应无定论的候选基因")
body_cite("ILRUN（炎症与脂质调节因子，又称 C6orf106）被报道为 IRF3 依赖性先天抗病毒反应的抑制因子，并参与脂蛋白代谢。本研究中其单 SNP、多 SNP 与 SMR 方向一致，血液共定位 PP.H4=0.994，且 HEIDI 不拒绝共享因果变异；MR-PRESSO 剔除唯一反向离群工具后方向不变，窗口敏感性分析结论稳定。这些证据支持 ILRUN 位点与 MCP 之间存在稳健的关联。", ["Ambrose2018","Ambrose2020","Bi2020"])
body_cite("然而，若干结果削弱了将其作为确证脑内神经炎症靶点的推断。第一，脑内共定位来自 MetaBrain 内部数据集，缺乏 MetaBrain 之外的脑内验证，独立小胶质细胞数据中工具 SNP 效应不显著且精度低。第二，MVMR 全模型恰好识别、协变量条件 F 极低，直接效应的置信区间仍包含总效应，只能判定为无定论，不能证明效应被介导。第三，效应量仅约 0.023 个部位、约占七部位范围的 0.32%，临床意义有限。因此 ILRUN 宜表述为值得进一步研究的遗传学支持候选，而非可直接成药的确证靶点。", ["Sanderson2021","Young2021"])

h2("TRAF3：工具数有限、证据混合")
body_cite("TRAF3 是连接受体信号与干扰素及 NF-κB 通路的 TNF 受体相关因子，本质为含 RING 结构域的接头蛋白与 E3 泛素连接酶，而非激酶。其多 SNP 结果方向一致、无异质性，血液共定位良好（PP.H4=0.877），HEIDI 通过。但 TRAF3 仅 3 个工具，MR-PRESSO 无法运行，Egger、Q 检验与留一法虽未发现异常，却不能替代 MR-PRESSO 对离群的识别能力。", ["Xiao2013"])
body_cite("MVMR 全模型对 5 个暴露识别不足，简化模型中效应对吸烟、教育与淋巴细胞调整看似稳健、对 BMI 与身高调整则不精确且方向改变，结合脑共定位不被支持、独立小胶质细胞无显著效应，TRAF3 的疼痛关联更可能偏外周，其独立性与直接效应尚不确定。应表述为“在有限工具下内部一致性较好，但检验能力与识别条件受限”。", ["Sanderson2021"])

h2("NLRX1、机制方向与整体框架")
body_cite("NLRX1 是定位于线粒体的 NOD 样受体（NLR 家族），并非激酶；其单一工具呈保护方向、HEIDI 通过，但共定位未达阈值、MVMR 无法进行，证据为提示性。需要正视，简化的文献机制方向与 MR 净效应并不一致：ILRUN 抑制 IRF3–干扰素轴，按单一通路推断高表达应偏向保护，MR 却为风险方向；TRAF3 亦有类似问题。这是因为 MR 估计的是基因在所有功能上的终生净效应，ILRUN 还具脂质与自噬相关结构域、TRAF3 作用高度依赖细胞类型与受体情境，不能用单一通路方向推断。故本研究不设具体的方向性机制断言，将机制方向留待功能实验。", ["Pickering2021","Chen2023"])
body("功能富集方面，以脑表达基因为背景、按方向分开后，保护方向基因在 MHC I 类抗原呈递及 NK/T 细胞毒性相关过程显著富集，这是一个值得正面讨论的神经免疫机制：MHC I 与 NKG2D 配体参与中枢神经系统的免疫监视与神经元—胶质交互，可能调节伤害感受信号。但该结果与小胶质细胞数据来源不同、检验问题不同，不应作相互印证；独立小胶质细胞的不显著结果受样本量限制、无信息量，细胞类型库的阴性标志重叠也不能排除小胶质细胞贡献。因此“神经炎症”框架只得到部分、间接支持，本研究将其定位为免疫相关候选基因的遗传学筛查，而非小胶质细胞神经炎症的特异证据。")

h2("与既往研究的区分")
body_cite("Cui 等使用同一 MCP GWAS，通过多组学 MR 与单细胞测序识别并验证 KLC1 与 LANCL1 两个血浆靶点。本研究与其核心基因无重叠，特色在于基于 MetaBrain 的全基因组无偏扫描、带 HEIDI 的 SMR、MR-PRESSO、独立小胶质细胞 eQTL 及 MVMR，所提名的 ILRUN、TRAF3、NLRX1 是不同的候选集合，二者互为补充而非重复。", ["Cui2025"])

h2("研究优势")
body("本研究采用无偏全基因组扫描，避免候选基因研究的选择性偏倚；通过多方法、多组织及独立数据交叉核对，并以 HEIDI、MR-PRESSO、独立小胶质细胞、MVMR、条件 F 与分方向富集系统处理连锁、多效与识别问题；全部数据公开、无需审批，脚本与参数完整保留，具有良好的可重复性与可审计性。")

h2("研究局限")
body_cite("需承认若干局限。第一，数据来自欧洲人群，向其他人群外推需谨慎，且不能完全排除群体分层与弱工具影响。第二，脑内共定位所用数据集与 MetaBrain 重叠，独立小胶质细胞样本量小、工具 SNP 效应不显著，脑内独立验证仍不充分。第三，核心基因工具数少，ILRUN 的 MVMR 恰好识别、TRAF3 全模型识别不足，直接效应精度有限且无法做过度识别检验。第四，MCP 为自我报告的疼痛部位计数，未区分疼痛强度、病因与神经病理亚型，MR 反映终生遗传倾向而非特定时点干预效应。第五，仍无法完全排除未测量的水平多效通路。因此本研究结论应视为候选基因优先级排序的遗传学证据，而非独立因果证明，最终需功能实验与临床试验确认。", ["Latremoliere2009","Fiore2023","Skrivankova2021","Huerta2023"])

# ============================== 结论 ==============================
h1("结论")
body("基于多方法复核，ILRUN、TRAF3 与 NLRX1 与多部位慢性疼痛之间存在遗传学关联，其中 ILRUN 关联较稳健、TRAF3 内部一致性较好、NLRX1 呈保护方向，但独立小胶质细胞、FinnGen 与 MVMR 结果提示其组织独立性与直接效应尚不确定，且效应量较小。三者应被表述为遗传学支持的候选基因，而非确证的神经炎症药物靶点；本研究为后续功能验证与独立队列研究提供了透明、可重复的线索。")

# ============================== 文末声明 ==============================
h1("缩略词")
body("MR：孟德尔随机化；GWAS：全基因组关联研究；eQTL：表达数量性状位点；cis-eQTL：顺式表达数量性状位点；MCP：多部位慢性疼痛；IVW：逆方差加权；WM：加权中位数；FDR：错误发现率；SMR：汇总数据孟德尔随机化；HEIDI：异质性工具相关检测；coloc：贝叶斯共定位；PP.H4：共享因果变异后验概率；LD：连锁不平衡；SNP：单核苷酸多态性；CI：置信区间；F：工具强度 F 统计量；pheWAS：全表型组关联分析；MVMR：多变量孟德尔随机化；DGIdb：药物基因交互数据库；TNF：肿瘤坏死因子；IRF：干扰素调节因子；IFN：干扰素；STROBE-MR：加强流行病学观察性研究报告的孟德尔随机化声明。", indent=False)

h1("数据共享声明")
body("本研究使用的全部数据集均来自公开可获取的资源，可通过相应资源的官方网站或数据门户获取。分析脚本、harmonized SNP 表与共定位输出已整理至公开代码仓库（仓库地址见投稿系统补充信息），不再仅以“向通信作者索取”方式提供。", indent=False)

h1("伦理批准与知情同意")
body("本研究仅使用已发表的、公开可获取的汇总统计数据，不涉及任何可识别的个体水平数据，故无需额外的伦理审查或知情同意；各原始 GWAS 与 eQTL 研究的伦理批准详见其原始文献。", indent=False)

h1("致谢")
body("感谢 UK Biobank、MetaBrain、eQTLGen、eQTL Catalogue、FinnGen、Enrichr、Open Targets、ChEMBL 及 DGIdb 等公开资源的建设者与数据贡献者。", indent=False)

h1("作者贡献")
body("王学昌：研究构思与稿件修订；郭旭东：数据获取与分析、初稿撰写；薛万宝、张雪莹：分析方法设计、结果核对与稿件修订；马迎存：研究统筹、关键修改与最终定稿、结果核对（通信作者）。所有作者均阅读并同意最终稿件。", indent=False)

h1("基金")
body("本研究未获得专项资助。", indent=False)

h1("利益冲突")
body("作者声明本研究不存在任何利益冲突。", indent=False)

# ============================== 参考文献（按首引自动编号） ==============================
h1("参考文献")
assert len(_order) == len(REFS), "存在未被引用的文献: %s" % (set(REFS) - set(_order))
for i, key in enumerate(_order, 1):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Pt(18); pf.first_line_indent = Pt(-18)
    pf.space_after = Pt(2); pf.line_spacing = WD_LINE_SPACING.SINGLE
    rn = p.add_run("%d. " % i); rn.font.name = TNR; rn.font.size = Pt(10.5); rn.bold = True
    rn._element.rPr.rFonts.set(qn("w:eastAsia"), SONG)
    rt = p.add_run(REFS[key]); rt.font.name = TNR; rt.font.size = Pt(10.5)
    rt._element.rPr.rFonts.set(qn("w:eastAsia"), SONG)

# ============================== 表格 ==============================
doc.add_page_break()
caption("表1 核心候选基因多 SNP 两样本 MR（β 尺度）及敏感性分析")
make_table(
    ["基因", "工具数", "IVW β（95% CI）", "IVW P", "离群剔除 β", "WM β", "Q 检验 P", "Egger 截距 P", "随机效应 P"],
    [
        ["ILRUN", "5", "0.0225（0.0178–0.0272）", "6.24×10⁻²¹", "0.0252", "0.0252", "1.84×10⁻⁵", "1.17×10⁻³", "3.16×10⁻⁴"],
        ["TRAF3", "3", "0.0259（0.0170–0.0348）", "1.18×10⁻⁸", "—", "0.0268", "0.743", "0.706", "1.18×10⁻⁸"],
        ["NLRX1", "1", "−0.0431（−0.0670–−0.0192）", "4.14×10⁻⁴", "—", "−0.0431", "—", "—", "—"],
        ["ITPR3", "2", "0.0105（0.0017–0.0192）", "0.0186", "—", "0.0046", "4.11×10⁻⁶", "—", "0.609"],
    ],
)
body("注：β 单位为基因表达每升高 1 SD 对应的疼痛部位计数变化；WM，加权中位数；“—”表示该方法不适用。IVW 为主分析，离群剔除 β 为 MR-PRESSO 剔除 rs9469813 后 4 个工具的 IVW 估计。", indent=False)

caption("表2 核心候选基因共定位、SMR 与 HEIDI 结果")
make_table(
    ["基因", "血液 PP.H4", "ROSMAP PP.H4", "CMC PP.H4", "SMR b", "SMR P", "HEIDI P（SNP 数）"],
    [
        ["ILRUN", "0.994", "0.739", "0.984", "0.0172", "3.40×10⁻⁸", "0.493（20）"],
        ["TRAF3", "0.877", "0.189", "0.063", "0.0244", "3.90×10⁻⁴", "0.613（20）"],
        ["NLRX1", "0.471", "—", "—", "−0.0383", "1.81×10⁻³", "0.383（19）"],
    ],
)
body("注：coloc.abf 采用默认先验 p1=p2=1×10⁻⁴、p12=1×10⁻⁵；血液与 CMC cis 窗口为基因两侧各 100 kb。ROSMAP 与 CMC 均为 MetaBrain 组成数据集、存在样本重叠，非独立验证；HEIDI P>0.05 不拒绝单一共享因果变异。", indent=False)

caption("表3 核心候选基因的靶类别与药物注释（经 Open Targets、ChEMBL 核对）")
make_table(
    ["基因", "核对后靶类别", "直接药物", "DGIdb 原标签处理"],
    [
        ["ILRUN", "炎症与脂质调节因子（UBA/NBR1 样结构域）", "无", "原无类别，维持新颖候选"],
        ["TRAF3", "TNF 受体相关因子；RING 型 E3 连接酶/接头（非激酶）", "无", "移除错误的激酶标签"],
        ["NLRX1", "NLR 家族受体（NOD 样受体，非激酶）", "无", "移除激酶标签及 temsirolimus（其为 FKBP12/mTOR 抑制剂）"],
    ],
    widths=[2.0, 6.2, 1.6, 5.2],
)

# ============================== 图 ==============================
doc.add_page_break()
caption("图1 研究设计与多阶段分析流程")
add_figure("/home/user/pain_mr/04_figures/Figure1_study_design.png")
body("图注：以 MetaBrain 脑 cis-eQTL 为工具、MCP 为主要结局，依次进行全基因组扫描、多 SNP MR、共定位、带 HEIDI 的 SMR、独立小胶质细胞 eQTL、FinnGen 验证、MVMR 与 pheWAS，最终经 Open Targets、ChEMBL 与 DGIdb 注释输出候选基因。图中明确标注 HEIDI 已运行。", indent=False)

caption("图2 全基因组 cis-eQTL MR 扫描火山图")
add_figure("/home/user/pain_mr/04_figures/Figure2_volcano.png")
body("图注：纵轴为 BH 校正后 P 值的负对数（−log₁₀ q，即 FDR 校正 P），横轴为单工具 Wald 效应；虚线为 BH q=0.05 阈值。共 316 个基因 FDR 显著（155 风险、161 保护）。需注意，图中纵轴位置（如 ILRUN 约 4.6，对应 q≈2.6×10⁻⁵）与表1报告的原始 IVW P（6.24×10⁻²¹）为不同量纲，二者不矛盾。", indent=False)

caption("图3 核心候选基因多 SNP 效应森林图（β 尺度）")
add_figure("/home/user/pain_mr/04_figures/Figure3_forest.png")
body("图注：报告各基因 IVW 固定效应、随机效应及离群剔除后的 β（表达每 1 SD 对应的疼痛部位计数变化），点为点估计、横线为 95% CI，已不再使用比值比标度。", indent=False)

caption("图4 跨组织共定位结果")
add_figure("/home/user/pain_mr/04_figures/Figure4_coloc.png")
body("图注：Panel A 为血液、Panel B 为 ROSMAP DLPFC 与 CommonMind 的 PP.H4，PP.H4>0.70 支持共定位。ILRUN 血液 0.994、ROSMAP 0.739、CMC 0.984；TRAF3 仅血液支持（0.877），ROSMAP 0.189、CMC 0.063。ROSMAP 窗口敏感性（±50/100/200 kb）结论稳定。", indent=False)

caption("图S1 FinnGen 八种神经痛表型验证热图")
add_figure("/home/user/pain_mr/04_figures/FigureS1_finngen.png")
body("图注：颜色表示名义（未校正）P 值，图中仅展示名义关联，不代表 BH 校正后显著；40 项检验经 BH 校正后无显著关联（最小校正 P=0.096）。", indent=False)

caption("图S2 核心工具 SNP 全表型组关联（pheWAS）")
add_figure("/home/user/pain_mr/04_figures/FigureS2_phemr.png")
body("图注：双面板展示 lead SNP 在 OpenGWAS 各表型的 per-allele 关联（非 MR），按表型去重并经 BH 校正，反映工具 SNP 广泛的水平多效关联。", indent=False)

out = "/home/user/pain_mr/05_report/慢性疼痛神经炎症靶点MR中文手稿.docx"
doc.save(out)
print("saved:", out)
print("参考文献数:", len(_order))
