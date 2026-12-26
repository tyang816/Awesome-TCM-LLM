# 中医 AI 的论文附件与术语研究 · TCM AI supplements and terminology

2026-12-27

## 先区分论文、附件和原数据 · What is available?

| 目录编号 / Entry | 研究 / Study | 附件 / Supplement | 集合 / Collection | 文件字节 / Bytes |
| --- | --- | --- | --- | --- |
| `tcm-llm-bias` | [LLM 中医语言文化偏差研究](https://doi.org/10.1186/s12967-024-05128-4) | [PDF v1](https://doi.org/10.6084/m9.figshare.26699600.v1) | [Figshare](https://doi.org/10.6084/m9.figshare.c.7156874.v1) | 381,687 |
| `tcm-ds` | [TCM-DS](https://doi.org/10.1186/s13020-025-01249-0) | [DOCX v1](https://doi.org/10.6084/m9.figshare.30633005.v1) | [Figshare](https://doi.org/10.6084/m9.figshare.c.8150720.v1) | 25,211 |
| `surv-han2026` | [Han et al. 2026: LLM 在中医中的调优与临床应用（Scoping Review）](https://doi.org/10.1186/s13020-026-01346-8) | [DOCX v1](https://doi.org/10.6084/m9.figshare.31374983.v1) | [Figshare](https://doi.org/10.6084/m9.figshare.c.8318891.v1) | 99,729 |
| `dfglm-tcm` | [DFGLM-TCM](https://doi.org/10.1186/s13020-026-01512-y) | [PDF v1](https://doi.org/10.6084/m9.figshare.33384091.v1) | [Figshare](https://doi.org/10.6084/m9.figshare.c.8681263.v1) | 129,088 |
| `surv-li2026-llm-tcm-knowledge-practice` | [Li等：Large language models linking traditional Chinese medicine kno](https://doi.org/10.1186/s13020-026-01489-8) | [XLSX v1](https://doi.org/10.6084/m9.figshare.34285717.v1) | [Figshare](https://doi.org/10.6084/m9.figshare.c.8762719.v1) | 13,551 |

- 五组题录逐一比对 Europe PMC、Crossref、Figshare 及 DataCite。附件与所属集合各有总 DOI 和第 1 版 DOI。以集合成员和 Figshare 标注的原文 DOI 为依据，合并到原论文。引用文献列表中的 DOI 不作归属证据。
- TCM-DS 的方法部分与摘要对底座模型的写法不同。原文分别列出 DeepSeek-LLM-7B 和 DeepSeek R1，仍需确认权重版本。[论文正文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621383/)说明可申请数据。[DFGLM-TCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC13523272/)也另列代码及数据申请条件。
- 只核对清单，未下载或转载附件。DataCite 标注 CC BY 4.0，Figshare 显示 CC BY + CC0，复用前需核对各项署名与例外条款。

Five one-file collections were matched by membership, host article DOI and bibliographic metadata. The versioned DOI, collection and article are separate identifiers for different citation needs. The Word and PDF files do not establish that training records or weights are publicly downloadable. Check the two papers for data requests and verify the TCM-DS checkpoint before replication.

## 英译评测究竟在测什么？ · Which question does each dataset answer?

| 想比较什么 / Question | 材料 / Source | 观察单位 / Unit |
| --- | --- | --- |
| 换一个提问语言会怎样 / Prompt language | [18 个术语](https://doi.org/10.5281/zenodo.22208550) | 6 个模型 × 3 种语言 × 3 次 × 18 个词，共 972 个回答。 Chinese, English and Malay. |
| 同一轮对话里是否改选 / Choice in context | [80 个词的选择表](https://doi.org/10.5281/zenodo.21783713) · [论文](https://doi.org/10.1075/term.00097.yu) | 选词、解释、切换到标准编写情境。 Three sequential questions. |
| 从头翻译能否复现 / Repeated translation | [80 个词的独立翻译](https://doi.org/10.5281/zenodo.22209064) | 6 段中文、6 个模型、3 次独立运行。 Distinct from the choice experiment. |
| 评价模型会受选项位置影响吗 / Order sensitivity | [376 组对照](https://doi.org/10.5281/zenodo.21852354) | 4 种配置、2 种候选顺序、每种顺序 3 次请求。 Check response-level decisions. |
| 标准的译名有什么变化 / Cross-edition changes | [49 个脉诊术语](https://doi.org/10.5281/zenodo.21858469) · [论文](https://doi.org/10.1186/s13010-026-00236-z) | 17 项保留，8 项扩充，24 项替换。 Descriptive comparison. |

来源包括 WHO 西太区和总部、世界中联、马来亚大学、上海师范大学、香港浸会大学、Zenodo、ScienceDB 及两所大学的学位论文目录。分别检索中文、英文、日文和韩文关键词。韩医复合检索本轮没有直接命中，韩国门户的证书或页面内容未能核实，保留待查。日文汉方结果含概念 DOI 和版本 DOI，待按内容判别。中英标准与 ICD-11 分类用途分别记录。

[马来亚大学履历](https://umexpert.um.edu.my/amirdabbaghian.html)的博士指导栏目列出 Xiaoxia Yu 的研究课题，仅据此记录课题与列示年份。若不同登记的作者拼写不一致，保留各自署名。没有从合著关系推测毕业、就业或招生。三份早期译本评论的摘要高度相似，署名和版本关系未明，暂不分列。

TCM-BO 的 [GitHub 1.9.17](https://github.com/Pinellia7ternata/TCM-BO/tree/v1.9.17) 和 [Zenodo 文件页](https://zenodo.org/records/22743644)标示不同，不将代码说明中的规模归给早期压缩包。TCM-SO 的早期记录与较新版本分列在同一条目。

We checked registry metadata, publication notices and university research profiles. Matching term counts alone do not establish that two experiments share files. Study plans, degree records, institutional notices and released files are labelled separately. Korean and Japanese coverage and the reuse rights of underlying terminology sources remain open.

### 新增记录 / New entries

- `wfcms-cn-en-terms` [世界中联《中医基本名词术语中英对照国际标准》](https://www.wfcms.org/show/21/1419.html)
- `paper-tcm-terms-sciencedb-2021` [A dataset of Chinese-English terminology of Traditional Chinese Medicine](https://doi.org/10.11922/csdata.2021.0009.zh)
- `paper-pmid-19124553` [A Milestone in Codifying the Wisdom of Traditional Oriental Medicine: TCM, Kampo, TKM, TVM-WHO International Standard Terminologies on Traditional Medicine in the Western Pacific Region](https://doi.org/10.1093/ecam/nen083)
- `paper-pmid-31933225` [ICD-11: Impact on Traditional Chinese Medicine and World Healthcare Systems](https://doi.org/10.1007/s40290-019-00295-y)
- `paper-pmid-35773641` [Incorporation of complementary and traditional medicine in ICD-11](https://doi.org/10.1186/s12911-022-01913-7)
- `paper-pmid-21227043` [Development of international standardization of traditional Chinese medical terminologies: a review of WHO's second conference on International Classification of Traditional Medicine held in Tokyo](https://doi.org/10.3736/jcim20110119)
- `person-li-zhaoguo-shnu` [李照国](https://www.shnu.edu.cn/f5/a0/c16a718240/page.htm)
- `person-amin-amirdabbaghian-um` [Amin Amirdabbaghian](https://umexpert.um.edu.my/amirdabbaghian)
- `person-yap-teng-teng-um` [Yap Teng Teng](https://umexpert.um.edu.my/yaptengteng)
- `tool-tcm-bo` [TCM-BO · bilingual body structure ontology](https://doi.org/10.5281/zenodo.22743644)
- `protocol-acupuncture-ai-ervqs` [AI in acupuncture research · scoping review protocol](https://doi.org/10.17605/osf.io/ervqs)
- `paper-tcm-writing-feedback` [LLM feedback in English writing for TCM students](https://doi.org/10.5281/zenodo.15769363)
- `lecture-gu-multimodal-discourse` [Segmenting and annotating multimodal corpora · Yueguo Gu](https://doi.org/10.48448/nn1m-bj12)
- `thesis-yin-suwen-philosophy` [Translating Su Wen through Chinese philosophy](https://doi.org/10.17034/32632038.v1)
- `thesis-yue-neijing-register` [Clinical expertise and register in translating the Huangdi Neijing](https://doi.org/10.25949/24180660.v1)


## WHO 西太区与世界中联的术语对照系列 · Comparative studies

[按主题和分篇查阅 / Browse by topic](../../wiki/Terminology.md) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%22Comparative+study+on+WHO+Western+Pacific+Region%22) · [世界中联修订说明](https://www.wfcms.org/show/21/1419.html)

以 Europe PMC 的题名、署名、卷期和 PMID 检索，另用 Crossref 按系列题名和第一作者核对。定位到 2008 至 2015 年的 58 篇，涵盖基础理论、病因病机、诊断、辨证和分科病名。每篇保留独立题录。按主题给出中文短题，完整题名保存在 paper_title。区别于 2022 年 WHO 新版资料。系列题名只能证明比较对象，不能逐篇确认所用世界中联版次。

- [脏腑篇](https://pubmed.ncbi.nlm.nih.gov/18990351/)的 PMID 所列 DOI 含 2009，题名和页码匹配 [2008 年登记](https://api.crossref.org/works/10.3736/jcim20081119)。
- [肺病辨证](https://pubmed.ncbi.nlm.nih.gov/21419088/)未列 DOI，按题名、卷期和 333–336 页与 [Crossref](https://api.crossref.org/works/10.3736/jcim20110316) 对齐。
- [诊断第 3 篇](https://pubmed.ncbi.nlm.nih.gov/19912744/)的 DOI 未能在 Crossref 匹配，保留原值供核，主链接采用 PubMed。[肝胆辨证](https://pubmed.ncbi.nlm.nih.gov/21669175/)末页有一页差异，待核纸本。

The 58 PMID records represent separate articles, including 57 matched Crossref titles. Use the displayed issue and PMID to distinguish similar titles. For one unresolved DOI we link only the bibliographic record. Edition details and one page range remain open.

- 基础理论 · Basic concepts — `paper-pmid-18601863`, `paper-pmid-18664362`, `paper-pmid-18782549`, `paper-pmid-18847551`, `paper-pmid-18990351`, `paper-pmid-19063852`, `paper-pmid-19134463`, `paper-pmid-19216866`
- 病因病机 · Causes and mechanisms — `paper-pmid-19284962`, `paper-pmid-19361371`, `paper-pmid-19435566`, `paper-pmid-19583944`, `paper-pmid-19615326`, `paper-pmid-19671421`
- 诊断 · Diagnostics — `paper-pmid-19747447`, `paper-pmid-19828113`, `paper-pmid-19912744`, `paper-pmid-20015445`, `paper-pmid-20082767`, `paper-pmid-20141744`, `paper-pmid-20226154`
- 辨证 · Pattern identification — `paper-pmid-20388483`, `paper-pmid-20456851`, `paper-pmid-20550884`, `paper-pmid-20619147`, `paper-pmid-20727337`, `paper-pmid-20836982`, `paper-pmid-21288460`, `paper-pmid-21419088`, `paper-pmid-21486560`, `paper-pmid-21565147`, `paper-pmid-21669175`, `paper-pmid-21749834`, `paper-pmid-21849155`, `paper-pmid-21906530`, `paper-pmid-22015199`, `paper-pmid-22088595`, `paper-pmid-22152780`, `paper-pmid-22313891`, `paper-pmid-22409927`
- 分科病名 · Disease names by specialty — `paper-pmid-22500722`, `paper-pmid-22704423`, `paper-pmid-22805091`, `paper-pmid-22883413`, `paper-pmid-22979939`, `paper-pmid-23073203`, `paper-pmid-23158951`, `paper-pmid-23257147`, `paper-pmid-23464649`, `paper-pmid-23506696`, `paper-pmid-23867248`, `paper-pmid-24063784`, `paper-pmid-24666679`, `paper-pmid-25074891`, `paper-pmid-25292346`, `paper-pmid-25609373`, `paper-pmid-25797644`, `paper-pmid-26006033`
