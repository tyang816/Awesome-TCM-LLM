# 预印本核查与中医 AI 资料 · Preprints and TCM AI

2026-12-27 · [arXiv](https://arxiv.org/) · [Crossref](https://search.crossref.org/)

## 引用哪个版本？ · Which version to cite?

| 研究 · Study | 首选来源 · Preferred record | 版本说明 · Version note |
| --- | --- | --- |
| 《黄帝内经》英译 · Huangdi Neijing translation | [2511.23059v2](https://arxiv.org/abs/2511.23059v2) | [重复稿](https://arxiv.org/abs/2512.01198)由作者撤回。评分者为模拟读者。The author withdrew a duplicate. The evaluation used simulated readers. |
| Hengqin-RA-v1 | [撤回说明 · Notice](https://arxiv.org/abs/2501.02471) | arXiv 无法核实署名和单位，移出模型推荐。arXiv could not verify authorship and affiliation. Retained as a historical notice. |
| 《伤寒论》与八纲 · Eight principles | [2025 期刊版](https://doi.org/10.1016/j.compbiomed.2025.111081) | [2024 预印本](https://arxiv.org/abs/2409.19531) · Computers in Biology and Medicine 197, 111081 |
| TCM-HEDPR | [2025 会议论文](https://doi.org/10.1145/3746252.3761428) | [预印本](https://arxiv.org/abs/2509.23560) · CIKM 2025, 4066–4075 |
| TCM-ES | [2026 期刊版](https://doi.org/10.1002/imt2.70185) | [2025 预印本](https://arxiv.org/abs/2507.11176)题名有变。The preprint links to the retitled iMeta letter. One listing, two identifiers. |

## 核查范围 · Scope

从目录 links 字段提取 113 个不同的 arXiv 摘要或 PDF 编号，另查 1 个替代编号。使用 arXiv 批量题录接口核查版本、备注及 DOI 字段。7 个编号填有正式 DOI，3 组本次补齐。对 2 条有撤回或重复提示的记录另查摘要页。未写 DOI 的预印本仍需按作者、题名另查正式版。

The arXiv metadata query covered 113 distinct identifiers from catalogue abstract and PDF links plus one replacement. Seven records supplied a publication DOI. Three links were added. Both withdrawal and duplication flags were checked against the abstract pages. Missing DOI fields still require author and title searches.

| arXiv | 版本 · Version | 出版物 · Publication |
| --- | --- | --- |
| [1402.6649](https://arxiv.org/abs/1402.6649) | 2 | [10.1016/j.ctim.2006.06.004](https://doi.org/10.1016/j.ctim.2006.06.004) |
| [2309.04175](https://arxiv.org/abs/2309.04175) | 1 | [10.1145/3686807](https://doi.org/10.1145/3686807) |
| [2409.19531](https://arxiv.org/abs/2409.19531) | 1 | [10.1016/j.compbiomed.2025.111081](https://doi.org/10.1016/j.compbiomed.2025.111081) |
| [2411.11027](https://arxiv.org/abs/2411.11027) | 2 | [10.1109/JBHI.2025.3612415](https://doi.org/10.1109/JBHI.2025.3612415) |
| [2507.11176](https://arxiv.org/abs/2507.11176) | 1 | [10.1002/imt2.70185](https://doi.org/10.1002/imt2.70185) |
| [2509.23560](https://arxiv.org/abs/2509.23560) | 1 | [10.1145/3746252.3761428](https://doi.org/10.1145/3746252.3761428) |
| [2606.28104](https://arxiv.org/abs/2606.28104) | 1 | [10.1109/TNSRE.2026.3705649](https://doi.org/10.1109/TNSRE.2026.3705649) |

## 从药材图像找到数据和评测论文 · Images, data and evaluations

| 任务 / Task | 资料及评测 / Evidence | 阅读提示 / Interpretation |
| --- | --- | --- |
| 药用植物 / Plants | [TCMP-300](https://doi.org/10.6084/m9.figshare.29432726.v2) · [数据论文](https://pubmed.ncbi.nlm.nih.gov/40634310/) · [后续研究](https://pubmed.ncbi.nlm.nih.gov/41281319/) | 300 类、52,089 张。两篇分别报告 89.64% 和 90.32%。先核对划分和预处理。 Different protocols may affect the two scores. |
| 果实 / Fruit | [NB-TCM-CHM v2](https://data.mendeley.com/datasets/2kjmzjyrmd/2) · [数据论文](https://pubmed.ncbi.nlm.nih.gov/38698802/) · [ShuffleCANet](https://pubmed.ncbi.nlm.nih.gov/39799240/) | 20 类，3,384 张网络图、400 张实拍。98.8% 能否代表实拍表现取决于测试集构成。 Check whether pharmacy images were held out. |
| 花卉 / Blossoms | [数据论文](https://pubmed.ncbi.nlm.nih.gov/34926737/) | 第 2 版记载 1,716 张原图。增强图需分开统计。 Keep originals and augmentation counts separate. |
| 细分类 / Fine-grained images | [CHM-315](https://doi.org/10.6084/m9.figshare.32745123.v1) · [另一个 39 类实验](https://doi.org/10.5281/zenodo.22153695) | 315 类每类 400 张。39 类实验从另一图像库筛选。 Different source datasets. |

用 Europe PMC 按题名、摘要和 PMID 查中药图像、古籍和针灸知识组织，用 Crossref、DataCite、Mendeley、Figshare 逐条对照。保留早期方法和中文论文，排除只涉及一般食用菌分类的结果。Mendeley 的 NB-TCM-CHM 页面列出五位贡献者，DataCite 的创建者字段只列第一位。论文编年和数据版本分开记录。

TCM-Vision 的两个目录有 4 个路径与 Git 对象标识一致，时珍预训练语料有 61 个。每对计一项。TCMP-300 的两个下载站仅核到两个同名同长度文件。未下载训练文件或运行模型。预印本与期刊版合并依据包括标题、作者和注册关系。后续核查不同相机、划分、授权和跨集重复。

Queries targeted herbal image classification, historical texts and acupuncture knowledge in Europe PMC, with identifier checks at the registries and hosts. This is a targeted sample. Mirror matches use listed Git objects, not downloaded weights. Separate dataset editions from article dates and resolve split and image rights before evaluation.

### 古籍与针灸知识

- `paper-pmid-43162197` [From experience to data: integration and innovation of AI in acupoint optimization and quantification of acupuncture](https://doi.org/10.13703/j.0255-2930.20250825-k0003)
- `paper-pmid-36484197` [Visualization and application method of acupuncture-moxibustion knowledge of senile dementia in ancient books based on partial order structure](https://doi.org/10.13703/j.0255-2930.20210907-0001)
- `paper-pmid-40518792` [Study on knowledge organization and representation of medical records of stroke treated with acupuncture and moxibustion in ancient time](https://doi.org/10.13703/j.0255-2930.20240529-k0004)
- `paper-pmid-41059207` [Mineral medicines of the East: an analysis of records in historical Chinese and Japanese medical texts](https://doi.org/10.3389/fphar.2025.1584500)

### 图像分类与检索

- `paper-pmid-40634310` [TCMP-300: A Comprehensive Traditional Chinese Medicinal Plant Dataset for Plant Recognition](https://doi.org/10.1038/s41597-025-05522-7)
- `paper-pmid-39799240` [Chinese herbal medicine recognition network based on knowledge distillation and cross-attention](https://doi.org/10.1038/s41598-025-85697-6)
- `paper-pmid-34926737` [Image dataset on the Chinese medicinal blossoms for classification through convolutional neural network](https://doi.org/10.1016/j.dib.2021.107655)
- `paper-pmid-41281319` [AI-powered recognition of Chinese medicinal herbs with semantic structure modeling and gradient-guided enhancement](https://doi.org/10.3389/fpls.2025.1672394)
- `paper-pmid-39678011` [A segmentation-combination data augmentation strategy and dual attention mechanism for accurate Chinese herbal medicine microscopic identification](https://doi.org/10.3389/fpls.2024.1442968)
- `paper-pmid-27258404` [Chinese Herbal Medicine Image Recognition and Retrieval by Convolutional Neural Network](https://doi.org/10.1371/journal.pone.0156327)

### 多模态与质量鉴别

- `paper-pmid-39109414` [Identification of Euphorbiae pekinensis Radix and its counterfeit and adulterated products based on DNA barcode, UPLC-Q-TOF-MS, UPLC fingerprint, and chemometrics](https://doi.org/10.1002/bmc.5978)
- `paper-pmid-37653027` [Identification of growth years for Puerariae Thomsonii Radix based on hyperspectral imaging technology and deep learning algorithm](https://doi.org/10.1038/s41598-023-40863-6)
- `paper-pmid-37757527` [A global profiling strategy for identification of the total constituents in Chinese herbal medicine based on online comprehensive two-dimensional liquid chromatography-quadrupole time-of-flight mass spectrometry combined with intelligentized chemical classification guidance](https://doi.org/10.1016/j.chroma.2023.464387)
- `paper-pmid-38482055` [Feasibility study on the introduction of Micro-CT technology for the identification of Radix Bupleuri and its adulterants](https://doi.org/10.3389/fphar.2024.1347316)
- `paper-pmid-38737973` [Application of PLS-NN model based on mid-infrared spectroscopy in the origin identification of Cornus officinalis ](https://doi.org/10.1039/d4ra00953c)
- `paper-pmid-34243140` [Identification of different bran-fried Atractylodis Rhizoma and prediction of atractylodin content based on multivariate data mining combined with intelligent color recognition and near-infrared spectroscopy](https://doi.org/10.1016/j.saa.2021.120119)
- `paper-pmid-33513692` [FPGA Implementation for Odor Identification with Depthwise Separable Convolutional Neural Network](https://doi.org/10.3390/s21030832)
- `paper-pmid-35996250` [Identification of the Origin, Authenticity and Quality of Panax Japonicus Based on a Multistrategy Platform](https://doi.org/10.2174/1386207325666220822102014)
- `paper-pmid-15762473` [Identification of official rhubarb samples based on NIR spectra and neural networks](https://pubmed.ncbi.nlm.nih.gov/15762473/)

### 相关数据、工具与早期方法 / Datasets, software and earlier work

- `ds-nb-tcm-chm` [NB-TCM-CHM](https://doi.org/10.17632/2kjmzjyrmd.2)
- `ds-chm-figshare-31136233` [Image dataset of toxic Chinese herbal medicines](https://doi.org/10.6084/m9.figshare.31136233.v2)
- `tool-chm39-attention` [CHM-39 · lightweight attention benchmark](https://doi.org/10.5281/zenodo.22153695)
- `paper-herb-attention-2018` [Chinese Herbal Recognition based on Competitive Attentional Fusion of Multi-hierarchies Pyramid Features](https://arxiv.org/abs/1812.09648)
- `paper-herb-apn-2021` [Multiple Attentional Pyramid Networks for Chinese Herbal Recognition](https://doi.org/10.1016/j.patcog.2020.107558)

## 复现实验要准备什么 · ABL-TCM, evaluation and access

| 想核对什么 / Question | 数据来源 / Source | 还要核对什么 / Check |
| --- | --- | --- |
| 主实验表 3 至 5 / Tables 3–5 | [作者数据统计](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/results/data_stats.md) · [权重说明](https://huggingface.co/henry1211/ABL-TCM/blob/dbc371f1c834d6381716b88c6c7d1fa33b97c57d/README.md) | 训练 9,675 句，测试 2,475 句。测试读 dev 文件，需向作者申请。 Test data are in the dev file, available by request. |
| 表 6 复算 / Rescoring | [天池 532222](https://tianchi.aliyun.com/competition/entrance/532222) · [复现步骤](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/README.md) | 配合已发布的权重。训练文件末尾 18 条作为测试，按字符量划分。 Reuse the documented split and checkpoints. |
| 表 6 从头训练 / Retraining | [五种比例的记录索引](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/main/new_data/split_indices.json) · [更正说明](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/README.md#9-evidence-for-the-published-correction) | 辅助分类器见过整个文件中的实体词串。须检查额外文件和训练重叠。 Review auxiliary training overlap and missing files. |

这些数据和天池 86819 的中药说明书语料分开记录。代码、参数和数据各有使用条件。作者列出了更正依据，期刊更正条目仍待查。

从 DataCite 的 Zenodo、OSF、ScienceDB、Figshare 和 Kaggle 记录检索中医大模型、评测、语料和中药资源。按 DOI、项目与注册版本关系去重。四份 OSF 注册和一份 Figshare 方案单独标记。在 [ChiMed 2.0 论文](https://arxiv.org/html/2507.15275v1)、[CPM 项目](https://gitee.com/tcmdoc/cpm)、天池和 OpenKG 复查访问条件。

Registrations and protocols are plans. No completed review was inferred. The Kaggle entry has a version identifier but lacks confirmed terms or sample counts. The ChiMed project returned 404 and OpenKG certificate validation failed. CPM lists a database example and a separate request route for academic use. Recheck these and the original sources for changes.

### 评测方法 / Methods

- `tool-tcm-sd-group-eval` [TCM-SD · group-controlled evaluation](https://doi.org/10.5281/zenodo.25367336)
- `paper-holoauditor-zenodo` [HoloAuditor at Scale](https://doi.org/10.5281/zenodo.24914140)

### 研究计划 / Protocols

- `protocol-osf-3azxy` [Review protocol · TCM LLM development and governance](https://doi.org/10.17605/osf.io/3azxy)
- `protocol-osf-yhsg3` [Review protocol · TCM decision support](https://doi.org/10.17605/osf.io/yhsg3)
- `protocol-osf-ztbd5` [Review protocol · Evidence-based TCM and language models](https://doi.org/10.17605/osf.io/ztbd5)
- `protocol-osf-tya6x` [Review protocol · TCM records and acupuncture](https://doi.org/10.17605/osf.io/tya6x)
- `protocol-deepseek-trust` [DeepSeek and human judgement · study protocol](https://doi.org/10.6084/m9.figshare.34911372.v2)

### 数据目录 / Data

- `ds-tcm-reasoning-stuart` [TCM LLM Clinical Reasoning Evaluation Dataset](https://doi.org/10.34740/kaggle/dsv/15776168)
- `ds-heilongjiang-medicinal-crop-production` [Heilongjiang medicinal crop production · 1982](https://doi.org/10.57760/sciencedb.iga.00565)
- `ds-sciencedb-tcm-crystals` [Crystal structures of TCM constituents](https://doi.org/10.57760/sciencedb.01090)
- `ds-abl-tcm-symptoms` [ABL-TCM · symptom annotations](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/results/data_stats.md)
- `ds-tianchi-532222-abl` [Tianchi 532222 · ABL-TCM Table 6](https://tianchi.aliyun.com/competition/entrance/532222)
