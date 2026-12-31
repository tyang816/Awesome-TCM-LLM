# 跨语言检索时怎样核对原文

2026 年 12 月 31 日 · [研究论文](../../wiki/Papers.md) · [综述](../../wiki/Surveys.md) · [数据集](../../wiki/Datasets.md) · [专利](../../wiki/Patents.md) · [English](#tracing-records-across-languages)

## 从原刊到公开题录

中文和英文索引优先使用已经核实的原文题名，简介分别用中文、英文撰写。原刊与索引的题名不同，可按 DOI、卷期、页码和署名再核对。旧记录只查到二次索引的，仍需补查原刊。

| 按任务查 | 来源 | 阅读提示 |
| --- | --- | --- |
| 越南传统医学中的证候建模 | [成对模糊知识图谱](https://ictmag.ictvietnam.vn/cntt-tt/article/view/1003) · [症状筛选](https://tapchiyhcd.vn/index.php/yhcd/article/view/4651) | 前者研究信息不完整时怎样推理，后者用三家医院 326 名患者的横断面记录筛选特征。 |
| 查古籍和证据地图 | [《中华医典》检索方法](https://thaibinhjmp.vn/index.php/ojstbump/article/view/621) · [越南针灸期刊第 3 期](https://www.vjol.info.vn/tapchichamcuuVN/vi/issue/view/13637/) | 前者记录检索、去重和筛选过程，后者可按原文题名和页码定位智能诊断、古文复原和教学研究。 |
| 核对中日原题和署名 | [针刺手法分类](https://www.zhenciyanjiu.cn/zh/article/doi/10.13702/j.1000-0607.20210154/) · [中药智能制造](https://www.tcmjc.com/zgzy/issue/49/14) · [日本汉方教育](https://www.jstage.jst.go.jp/article/yakushi/136/3/136_15-00232-3/_article/-char/ja/) | 中文期目可按 DOI 或起始页检索。日文题名按 J-STAGE 的日文页面著录。引用时可用 [RIS](../citations/four-examinations.ris) 和 [BibTeX](../citations/evaluation-units.bib) 核对部分原题。 |
| 对照藏医药论文与数据 | [研究论文](https://doi.org/10.11922/11-6035.csd.2025.0226.zh) · [数据登记](https://doi.org/10.57760/sciencedb.36239) | TMIP_ED 论文第 15 页分别列出论文和数据标识。数据集包含 34,601 条术语，引用时按所用对象选择 DOI。 |
| 复核中医实体识别语料 | [MC-TCMNER 论文章节](https://doi.org/10.1007/978-3-031-53311-2_25) · [语料仓库](https://github.com/cshan-github/TCM_NER_datasets) | 论文注释与仓库地址一致。仓库使用 BIO 标注，复现实验前应按实际标签确认类别数。 |
| 核对评测单位 | [灵兰](https://github.com/TCMAI-BJTU/LingLan) · [TCM-SED](https://github.com/LongHL0729/TCM-SED) | 灵兰的同一联合推理病例可跨三行。完整集 29,620 行对应 25,620 个评测项。TCM-SED 按选择、简答、论述三类分别发布结果。 |

## 两个容易误算的例子

1. 日本公报 [JP4735539B2](https://patents.google.com/patent/JP4735539B2/ja) 与欧洲公报 [EP1760464B1](https://patents.google.com/patent/EP1760464B1/en) 的族号分别为 44461791 和 35503200。两者沿 PCT/JP2005/010349 和优先权 PCT/JP2004/008256 核对，计为一项，分别列出两种来源编号。后续状态应向各地登记簿核查。
2. 越南[颈肩臂综合征研究](https://tapchiyhcd.vn/index.php/yhcd/vi/article/view/6964)的署名表中，同一姓名连续出现两次。保留原始排列，暂不据此判断作者身份或给人数加一。

## 检索范围

本批补查越南语期刊、中文和日文原刊、藏医药古籍项目、韩国术语研究、欧洲专利公报、模型和训练数据。核对 14 篇越南语文献、11 个新欧洲主件、74 条既有模型记录。模型条目区分权重、代码、版本标识和许可。需要同意条件的仓库仅核对公开文件清单。仍需补查早年卷期、原文和二次索引不一致的题名、未确认的授权范围与专利族。

## Tracing records across languages

The links above lead to Vietnamese research on knowledge graphs, feature selection and classical texts, to Chinese and Japanese journal records, and to separate DOIs for the TMIP_ED article and dataset. The indexes show source titles where confirmed and provide short guides in each language. Some historical records still require the original issue.

Different patent databases can assign different family IDs to publications from the same application chain. Both identifiers and the supporting records appear under one entry. A repeated name in a byline is preserved without assigning separate identities. Model files are listed by revision where available. The presence of a file or a public abstract does not establish reuse rights.
