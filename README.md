# 脑表达数量性状位点孟德尔随机化鉴定慢性疼痛的遗传学支持候选基因

本仓库提供论文的全部分析脚本、结果表与图表，用于复现一项基于公开 GWAS/eQTL 汇总数据的两样本孟德尔随机化（MR）研究。研究以脑 cis-eQTL 为工具、多部位慢性疼痛（MCP）为主要结局，通过全基因组无偏扫描、多 SNP MR、贝叶斯共定位、带 HEIDI 的 SMR、独立小胶质细胞 eQTL、FinnGen 验证、多变量 MR（MVMR）、pheWAS 与功能富集，识别并优先排序 ILRUN、TRAF3、NLRX1 等候选基因。

## 目录结构

- `scripts/`：数据下载、harmonisation、MR、共定位、SMR/HEIDI、MVMR、富集、绘图及文稿构建的全部 Python 与 shell 脚本。
- `results/`：全部结果表（CSV），包括单变量与多 SNP MR（β 尺度）、共定位 PP.H4、HEIDI、MR-PRESSO、MVMR 条件 F、FinnGen、pheWAS、富集及 316 个 FDR 基因补充表。
- `figures/`：正文六张图的 PNG 与 SVG 版本。

## 数据来源（公开、无需审批）

原始个体级与大体量汇总数据不在本仓库内，请通过以下官方链接获取：

- 多部位慢性疼痛 GWAS（MCP，N=387,649，疼痛部位计数 0–7）：https://researchdata.gla.ac.uk/822/1/chronic_pain-bgen.stats.gz
- MetaBrain 脑 cis-eQTL（MOLGENIS 接口）：https://eqtlgen.molgeniscloud.org/api/v2/metabrain_cis_eqtl_v2
- eQTLGen 血液 eQTL：https://www.eqtlgen.org/
- FinnGen R13：https://r13.finngen.fi/ ；汇总统计 https://storage.googleapis.com/finngen-public-data-r13/summary_stats/
- 1000 Genomes phase 3（LD 参考）：http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/
- 原代小胶质细胞 eQTL（Young 等，Nat Genet 2021）：eQTL Catalogue，https://www.ebi.ac.uk/eqtl/
- Enrichr 基因集库：https://maayanlab.cloud/Enrichr
- Open Targets Platform：https://platform.opentargets.org/
- ChEMBL：https://www.ebi.ac.uk/chembl/
- DGIdb：https://www.dgidb.org/

## 复现流程

1. 按 `scripts/download_*` 与 `scripts/extract_*` 下载并提取所需汇总数据。
2. 以 `scripts/reanalysis_beta.py`、`scripts/multi_snp_*` 完成 β 尺度 harmonisation 与单/多 SNP MR。
3. 以 `scripts/commonmind_coloc.py`、`scripts/brain_coloc*` 完成共定位，以 SMR 软件与 `scripts/` 中 HEIDI 流程完成 SMR/HEIDI。
4. 以 `scripts/round2_mr_diagnostics.py` 完成 Egger 离群复核与 MVMR 条件 F、识别状态；以 `scripts/round2_enrichment.py` 完成分方向脑背景富集。
5. 以 `scripts/fig*.py` 重绘图表，以 `scripts/build_manuscript_cn.py` 构建中文文稿。

## 软件环境

- Python 3（pandas、numpy、scipy、statsmodels、matplotlib、python-docx、pysam）
- PLINK 1.9、SMR 1.4.3、HTSlib/pysam

## 说明

本研究仅使用公开汇总数据，不涉及可识别个体信息。候选基因应理解为遗传学支持的候选，而非确证的因果药物靶点。
