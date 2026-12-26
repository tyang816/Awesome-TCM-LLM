# 数据集 · Datasets

[分类总览](Home.md) · [研究方向](Topics.md) · [资料速查](QuickFind.md) · [分类说明](Taxonomy.md) · [检索方法](Discovery.md)

中文 · [English](Datasets_EN.md)

数据集按用途分栏，与 README [数据集](../README.md#数据集) 同源。不同任务可查[评测基准](Benchmarks.md)。页面会标出无法访问的官网或服务异常的入口。

文件数按发布页计，含说明、代码和压缩包。公开题录不保证可以下载。许可标签可能分别适用于标注、代码或其他文件，使用前请核对原页。

[公开资料整理](#catalog-topic-1) · [中药组方 / 提取物](#catalog-topic-2) · [临床结构化 / 处方](#catalog-topic-3) · [通用中文医疗](#catalog-topic-4) · [东亚传统医学](#catalog-topic-5) · [原始书籍 / 预训练语料](#catalog-topic-6) · [评测基准](#catalog-topic-7) · [考试数据集](#catalog-topic-8) · [指令/对话数据集](#catalog-topic-9) · [知识图谱](#catalog-topic-10) · [其他](#catalog-topic-11) · [语料/指令](#catalog-topic-12) · [古医籍 AI 辅助转录](#catalog-topic-13)

<a name="catalog-topic-1"></a>

## 公开资料整理

- **TCM Index · 虚实夹杂证与肝相关证候** · `文件可见` — 专题报告标注 N=1,465。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **TCM Index · 经络病证与药物配对** · `文件可见` — 专题报告标注 N=1,474。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **TCM Index · 归大肠经的寒性药物** · `文件可见` — 专题报告标注 N=1,476。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **TCM Index · 外感热病与肺相关证候** · `文件可见` — 专题报告标注 N=1,487。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **TCM Index · 产后病与脾相关证候** · `文件可见` — 专题报告标注 N=1,499。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **TCM Index 中医药专题资料导航** · `文件可见` — 截至核查日，共查到 6 个专题入口。每个专题提供汇总表及由仓库说明整理的多语文本。三个平台的 DOI 指向总目录，引用专题请同时注明专题名和版本。 [[数据集](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)] [[HF DOI](https://doi.org/10.57967/hf/12804)] [[Kaggle DOI](https://doi.org/10.34740/kaggle/dsv/25032714)] [[Zenodo DOI](https://doi.org/10.5281/zenodo.25631330)]
- **TCM Index · 中药与 CYP2D6、非甾体抗炎药的相关文献** · `文件可见` — 专题报告标注 N=1,500。可查看频次表和由发布说明编成的多语文本，适合比较术语和做文献检索。样本单位要回查原报告，不能把 N 当作患者数。 [[数据集](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e)] [[总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub)]
- **FTongue-4 巴基斯坦手机舌照** · `访问受限` — 作者报告 815 张舌照，分四组。部分参与者有多张照片，健康组与患者组招募来源也不同。文件受限，需留意分组和采集条件对模型结果的影响。 [[DOI](https://doi.org/10.5281/zenodo.25425230)] [[配套项目](https://github.com/shahzad447/H-LCDTNet-RF)]
- **TCMLens 中医古籍版本目录** · `文件可见` — 六条版本记录提供中日文检索词及馆藏入口，适合引用前核对底本。元数据许可不覆盖链接指向的影印件。 [[数据集](https://huggingface.co/datasets/TCMLens/chinese-medical-classics-editions)]
- **Meridian Bridge 双语表 · 322 条中药资料** · `公开记录` · `列出 2 个文件` — 按中英名称查分类、性味和文献说明。项目没有提供剂量、适应证或处方。 [[DOI](https://doi.org/10.5281/zenodo.24546812)] [[项目说明](https://lieke-ai.com/mb/data/herbs.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)]
- **Meridian Bridge 双语表 · 213 条方剂资料** · `公开记录` · `列出 2 个文件` — 提供中英文献条目，列有方名、组成和出处。仅供核对文献，不列剂量。 [[DOI](https://doi.org/10.5281/zenodo.24546818)] [[项目说明](https://lieke-ai.com/mb/data/formulas.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)]
- **Meridian Bridge 双语表 · 204 个中医术语** · `公开记录` · `列出 2 个文件` — 用汉字、拼音和英文检索同一术语，可用于阅读英文材料或检查译名是否一致。 [[DOI](https://doi.org/10.5281/zenodo.24546833)] [[项目说明](https://lieke-ai.com/mb/data/glossary.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)]
- **Meridian Bridge 双语表 · 20 条经络资料** · `公开记录` · `列出 2 个文件` — 收录十二经脉与奇经八脉，提供中英名称、循行描述和脏腑关联。适合与腧穴表交叉查词。 [[DOI](https://doi.org/10.5281/zenodo.24546823)] [[项目说明](https://lieke-ai.com/mb/data/meridians.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)]
- **Meridian Bridge 双语表 · 127 条基础理论资料** · `公开记录` · `列出 2 个文件` — 每条附中英说明和古籍出处，适合先查概念，再回到原书核对上下文。 [[DOI](https://doi.org/10.5281/zenodo.24546827)] [[项目说明](https://lieke-ai.com/mb/data/theory.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)]
- **Meridian Bridge 双语表 · 408 条腧穴资料** · `公开记录` · `列出 2 个文件` — 提供穴位名称、拼音、代码和归经。408 是整理项目的条数，WHO 西太区原书列出 361 个穴位，核对标准时请查原书。 [[DOI](https://doi.org/10.5281/zenodo.24518852)] [[项目说明](https://lieke-ai.com/mb/data/acupoints.html)] [[配套工具](https://doi.org/10.5281/zenodo.24554027)] [[WHO 原书](https://iris.who.int/handle/10665/353407)]
- **中药多语名称与属性对照样本（50 条）** · `仅样本或子集` — 公开 JSON 样本含中、英、拉丁名称以及性味、归经等字段，适合测试术语对齐。只统计可见的 50 条，许可限制商业使用。 [[数据集](https://huggingface.co/datasets/AdamGoldman/TCM-Herbal-Dataset-Structured-Sample)]
- **针灸临床实践指南数据集** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — Acu-CPGs 将针灸指南中的推荐条目整理为中、英文表格，适合对照术语和追溯引用。论文引用 V1.0.0，存档当前为 v1.0.1。具体建议需回到相应版本的指南核实。 [[论文](https://doi.org/10.1038/s41597-026-08112-3)] [[版本 DOI](https://doi.org/10.5281/zenodo.21755739)] [[早期版本 DOI](https://doi.org/10.5281/zenodo.20233288)] [[代码](https://github.com/datahub-org-cn/Acu-CPGs/tree/v1.0.1)]
- **针刺手法视频标注与教学评估表** · `文件可见` · `CC BY 4.0` · `列出 4 个文件` — 四份表分列内部建模、外部验证和两类手法教学结果。可以核对训练与验证的区别，发布清单未确认提供原始视频。 [[DOI](https://doi.org/10.6084/m9.figshare.31878754.v1)] [[发布页](https://figshare.com/articles/dataset/_b_Video-based_acupuncture_manipulation_dataset_with_multi-dimensional_expert_annotations_and_RCT_outcome_data_for_AI-assisted_psychomotor_skill_training_b_/31878754/1)]
- **英国针灸师培训需求调查** · `核对发布页` — 南安普敦大学登记的德尔菲调查，聚焦针灸师在支持健康行为改变方面的培训需求。附研究论文，调查材料的使用条件待核。 [[DOI](https://doi.org/10.5258/soton/d3948)] [[发布页](https://eprints.soton.ac.uk/511722/)] [[论文](https://doi.org/10.1016/j.eujim.2026.102670)]
- **中医药行业数据分类分级研究资料** · `公开记录` · `CC BY-NC 4.0` — 从产业链各环节术语不一致的问题出发，介绍行业数据分类、分级和管理方法。登记说明以学位研究为主，训练集和代码的具体范围待核。 [[DOI](https://doi.org/10.57760/sciencedb.dmh.01052)] [[发布页](https://www.scidb.cn/detail?dataSetId=OA_33356ce11d2242bf9edecbb23cbb5081)]
- **中医药与抑郁研究的文献计量资料** · `公开记录` · `CC BY 4.0` — 汇集 2012 至 2026 年 WoS 核心合集中的英文论文与综述，检索截至 2026 年 9 月 27 日。附检索式和中英说明，适合追查筛选范围和研究主题变化。 [[DOI](https://doi.org/10.57760/sciencedb.014wh)] [[发布页](https://www.scidb.cn/detail?dataSetId=55a1199b58574567be39e3925c80e045)]
- **两版 WHO 标准中的 49 个脉诊术语中英对照** · `公开记录` — 研究者整理 2007 年与 2022 年标准中共有的 49 个术语，并把英译变化分为保留、扩展、替换三类。适合核对旧译和新译，引用规范条文时仍需查原标准。 [[DOI](https://doi.org/10.5281/zenodo.21858469)] [[配套论文](https://doi.org/10.1186/s13010-026-00236-z)]
- **Tongue-FLD 舌照与超声分组研究资料** · `核对发布页` — 项目列出 5,717 个样本，三组各 3,690、1,512 和 515 个。MFF-TDF 论文另列代码与数据入口。三个项目的队列描述有重合，未逐文件对比，样本数不能相加。图像复用条件另核。 [[HSM-TDF](https://github.com/MLDMXM2017/HSM-TDF)] [[HM-TDF](https://github.com/MLDMXM2017/HM-TDF)] [[MFF-TDF](https://github.com/MLDMXM2017/MFF-TDF)] [[关联论文](https://doi.org/10.1016/j.jare.2025.10.003)] [[开放论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13316548/)]
- **TCMNER2026 中医医案实体识别** · `项目目录` · `CC BY 4.0` — 作者报告从 6,819 份医案中标出 221,318 个实体，分为 11 类。适合研究中医术语抽取和专家标注分歧。已核对项目页和 DOI，完整文件的访问条件待核。 [[DOI](https://doi.org/10.21227/s6sh-nc79)] [[数据集](https://ieee-dataport.org/documents/tcmner2026)]
- **全球传统、补充与整合医学临床试验图谱** · `项目目录` · `CC0 1.0` — 研究者把 18 个注册平台的 58,821 条登记关联为 56,146 项研究，标出传统诊断如何用于试验设计。46,414 项归入核心或可能相关的传统、补充与整合医学研究。中医仅占其中一部分。 [[DOI](https://doi.org/10.7910/dvn/vs1lqn)] [[数据集](https://dataverse.harvard.edu/citation?persistentId=doi:10.7910/DVN/VS1LQN)]
- **中国省级中医药卫生资源面板数据** · `文件受限` · `CC BY 4.0` — 以 31 个省级地区和年份为观察单位，覆盖 2015 至 2024 年，整理卫生资源与地区差异指标。Zenodo 文件受限，能查研究范围和来源说明。 [[版本 DOI](https://doi.org/10.5281/zenodo.23266115)]
- **中药产品中文评论与情感分类** · `公开记录` — 数据卡列出 259 种产品的 234,879 条评论，按九比一分为训练和验证集。可用于研究类别失衡和消费评价，评论情感不能用来判断疗效。 [[数据集](https://huggingface.co/datasets/OpenModels/Chinese-Herbal-Medicine-Sentiment)] [[oo124 镜像](https://huggingface.co/datasets/oo124/Chinese-Herbal-Medicine-Sentiment)]
- **xihao1/Traditional-Chinese-Medicine-Knowledge** · `文件可见` — 整理自中医药基础理论与临床知识的结构化中医知识数据集，发布于 Hugging Face（2025年7月）。 [[数据集](https://huggingface.co/datasets/xihao1/Traditional-Chinese-Medicine-Knowledge)]
- **足部穴位标记数据** · `访问受限` — ScienceDB 登记了足部穴位标记资料。文件获取受限，公开说明未列样本数、标记点清单和标注格式。 [[DOI](https://doi.org/10.57760/sciencedb.23717)] [[发布页](https://www.scidb.cn/detail?dataSetId=7734c81d4c814d738d97b319d6294e7c)]
- **中医妇科专科症状同义词表** · `公开记录` · `CC BY-NC-SA 4.0` — 将崩漏、闭经、不孕和痛经四类文献中的症状表达对应到首选词。可做术语归一化评测，范围不含通用舌象、脉象描述。 [[DOI](https://doi.org/10.57760/sciencedb.25613)] [[发布页](https://www.scidb.cn/detail?dataSetId=ae0eabd45b64455bb55c2828fa158021)]
- **TCM-FD 人脸图像多任务标注** · `项目目录` · `CC BY 4.0` — 作者为 20,182 张来自 FFHQ 的人脸图像标注 11 个面诊指标，用于比较图像分类任务。标签不等同于临床诊断。原图授权和文件下载条件须单独核对。 [[DOI](https://doi.org/10.21227/t0e9-ws87)] [[数据集](https://ieee-dataport.org/documents/tcm-facial-diagnosis-tcm-fd-dataset)]
- **舌像分割和分类研究资料** · `公开记录` — 发布页将研究任务列为舌像分割与分类，提供一个文件。页面未说明图像数量、标注格式或训练集划分，暂不能据此复现评测。 [[DOI](https://doi.org/10.5281/zenodo.15240589)]
- **针刺提插与捻转的三维动作追踪数据** · `核对发布页` — 研究者在大鼠实验中记录提插、捻转的三维轨迹，并整理行为测量和机器学习结果。这是动物实验。DataCite 列出 CC BY 4.0，Figshare 的许可栏为空，复用前需确认。 [[DOI](https://doi.org/10.6084/m9.figshare.28720118.v1)]
- **中成药公开数据集（RAG-CPMF）** — RAG-CPMF配套的持续更新大规模中成药公开数据 [[数据](https://gitee.com/tcmdoc/cpm)] [[论文](https://doi.org/10.1016/j.phrs.2025.107883)]
- **手机舌照与 2 型糖尿病分组数据** · `公开记录` — 按是否患 2 型糖尿病分组，每位参与者拍摄五次。训练与测试宜按人分开。第 2 版的相机说明与初版有差异，未核对图像是否更换。 [[DOI](https://doi.org/10.17632/hyb44jf936.2)] [[发布页](https://data.mendeley.com/datasets/hyb44jf936/2)] [[初版](https://doi.org/10.17632/hyb44jf936.1)] [[版本比较](https://data.mendeley.com/datasets/compare/hyb44jf936)]
- **awesome_Chinese_medical_NLP** · `可查目录` — 中文医学自然语言处理资料目录，可按术语、语料、词向量、知识图谱、问答和评测查找。下载条件及授权要看每个原项目。 [[资料](https://github.com/GanjinZero/awesome_Chinese_medical_NLP)]
- **中医专业词汇自定义词典** · `公开记录` — 发布者将中医术语整理成自定义词典，用来提高模型处理专业词汇时的权重。可对照自己的分词和检索词表检查漏词。登记许可为 ODC-BY。 [[DOI](https://doi.org/10.57760/sciencedb.14758)]
- **PSUI 研究的选穴与组合分析资料** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 发布者将选穴与组合分析的相关材料打包为一份压缩档。可核对研究如何整理选穴资料，不能由选择频次推断临床效果。 [[版本 DOI](https://doi.org/10.6084/m9.figshare.25403227.v1)]
- **TongueImage 复杂背景舌体分割资料** · `核对发布页` — 发布者仅说明用于复杂环境下的舌体分割，没有在介绍里列出原图和标注数量。请先核对文件构成，许可限非商业使用。 [[数据集](https://data.mendeley.com/datasets/ch5j8c8vg3/1)] [[DOI](https://doi.org/10.17632/ch5j8c8vg3.1)]
- **丹参根系扫描图像与统计分析材料** · `公开记录` — 提供丹参根系扫描图及统计分析材料。可追踪从扫描图像到根系表型指标的关系，使用时应区分原始扫描和分析结果。 [[数据集](https://zenodo.org/records/8151629)] [[DOI](https://doi.org/10.5281/zenodo.8151629)]
- **内蒙古自治区民族药目录** — 内蒙古自治区医疗保障局公开的民族药目录，以蒙医成方为主。公开稿日期为2023年12月25日。正文标题是内蒙古自治区民族药目录，备注写明目录内民族药按乙类管理。这是医保收载目录，不是蒙药成分研究库。 [[目录](https://ylbzj.nmg.gov.cn/zwgk/zfxxgk/fdzdgknr/bmwj/202312/P020231225623619008689.pdf)]
- **黑龙江主要中药材品种与别名表（1979–1984）** · `公开记录` — 表中把植物名、药名、别名、学名和科属放在一起，另列分布、多度和主要成分。适合比对地方药名与学名，引用前需核对现行分类。 [[DOI](https://doi.org/10.57760/sciencedb.iga.00566)]
- **黑龙江中药材种植面积历史数据（1957–1983）** · `公开记录` — 这张历史统计表记录黑龙江省中药材种植面积，覆盖三江平原、松嫩平原和大兴安岭等地。可用于研究种植规模的历史变化，不能据此估算当前产量。 [[DOI](https://doi.org/10.57760/sciencedb.iga.00564)]
- **40 位中医药学者的论文题录** · `公开记录` · `CC BY-NC-SA 4.0` — 按学者整理截至 2022 年 8 月的 WoS 论文信息，每表 72 个字段，包括作者、关键词、机构和引用。可用于核查合作发表，不能据此推定师生关系或招生资格。 [[DOI](https://doi.org/10.57760/sciencedb.j00133.00189)] [[发布页](https://www.scidb.cn/detail?dataSetId=eee808a2506f4322a10774f2ba95523c)]
- **明清浙江医家与学术传承数据库** · `公开记录` · `CC0 1.0` — 按文献整理 1368 至 1912 年间的浙江医家资料。第 3 版列出 Excel 和 XML 两种格式，可查医家、著作与学术流派，另附数据论文。 [[DOI](https://doi.org/10.57760/sciencedb.j00001.00461)] [[发布页](https://www.scidb.cn/detail?dataSetId=8e2a5a3742f24d60abaf0262a0fd7a4c)] [[数据论文](https://doi.org/10.11922/11-6035.csd.2022.0043.zh)]
- **上海中药使用量统计（第 2 版）** · `公开记录` — 提供 16 种中药及总体用药情况的年度用量、用药天数和日均用量指标。适合比较统计口径，分析时应保留地区和样本范围。 [[数据集](https://data.mendeley.com/datasets/m6454dskd5/2)] [[DOI](https://doi.org/10.17632/m6454dskd5.2)]
- **中医药中英术语数据集** · `核对发布页` · `CC BY 4.0` — 中英术语对照表。资料整合了教材出版方的译名和两套国际术语来源，适合核对同一概念的不同英译。第 2 版数据与《中国科学数据》论文分列。 [[论文](https://doi.org/10.11922/csdata.2021.0009.zh)] [[版本 DOI](https://doi.org/10.57760/sciencedb.j00001.00213)]
- **中医体质量表计分代码** · `文件可见` · `CC BY 4.0` · `列出 3 个文件` — 中医体质量表 CCMQ 的 SAS 代码、SPSS 语法和一份 Excel 测试表，用来按问卷计算体质。2021 年 1 月发布，许可 CC BY 4.0。 [[DOI](https://doi.org/10.5281/zenodo.4431679)] [[数据](https://zenodo.org/records/4431679)]
- **12 类药用花卉图像分类数据** · `核对发布页` — 第 2 版有 1,716 张原图，按 8∶1∶1 划分训练、验证和测试集。发布方对训练和验证图像做了增强。原图来自网络检索，复用前还要核对图片权利。 [[DOI](https://doi.org/10.17632/r3z6vp396m.2)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34926737/)] [[Mendeley Data v2](https://data.mendeley.com/datasets/r3z6vp396m/2)] [[论文](https://doi.org/10.1016/j.dib.2021.107655)]
- **kiang/tcml** · `文件可见` — 台湾地区中药许可证的第三方归档，列出表格和 JSON 版本。代码标为 MIT，数据单列 CC BY 及署名要求。许可状态以原发证部门公告为准。 [[代码](https://github.com/kiang/tcml)] [[数据许可](https://github.com/kiang/tcml/blob/ed978adbe4213b0125a9fc44e06da93b04e551a7/LICENSE-DATA)]
- **葡语针灸诊断与选穴一致性资料** · `文件可见` · `CC BY 4.0` — 收录 69 个葡语中医诊断名和 361 个穴位名，可比较六位专家与教材的选穴差异。登记页另列 R 分析脚本。这里只索引研究资料。 [[DOI](https://doi.org/10.17632/kbgsnjtbvy.1)] [[数据集](https://data.mendeley.com/datasets/kbgsnjtbvy/1)]
- **模拟针刺实验的感觉评分与生理信号** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 实验资料说明列出基线表、针感和三类生理测量，包括心率、皮肤电导及瞳孔大小。可据此核对主观记录和仪器信号的区别。 [[DOI](https://doi.org/10.6084/m9.figshare.1094881.v1)] [[发布页](https://figshare.com/articles/dataset/phantom_acupuncture_project_dataset/1094881)]

<a name="catalog-topic-2"></a>

## 中药组方 / 提取物

- **中药扰动转录组图谱** · `文件可见` · `CC BY 4.0` · `列出 4 个文件` — 论文引用 Figshare 第 6 版。发布说明中有 362 项研究实验的元数据，文件页列出 3 个压缩包和 1 个工作簿。引用时请保留来源编号。 [[论文](https://doi.org/10.1038/s41597-026-06988-9)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.31094347.v6)]
- **中药化学成分毒性实验库** · `访问受限` — 从公开毒理学文献整理的中药化学成分毒性实验记录，含体内和体外实验。示例药物包括闹羊花、斑蝥、巴豆、洋金花、附子和轻粉。字段有给药途径、实验物种、LD50 等毒性指标、毒性剂量、靶器官和病理表现，并保留 PMID。 [[数据集](https://doi.org/10.57760/sciencedb.015ml)]
- **中医世家** — 在线查阅中医古籍、药材、方剂和医案。方剂索引 25425 项，可按首字或拼音找；药材索引 11307 项。 [[网站](https://www.zysjw.com.cn/)] [[方剂](https://www.zysjw.com.cn/zhongyaofang/index.html)] [[药材](https://www.zysjw.com.cn/zhongyaocai/index.html)]
- **TCMToxDB** · `公开入口` — TCMToxDB 区分方剂、药材和成分等层次。论文介绍了按条目浏览与下载的方法，本次核实到网站入口，未测试批量下载。 [[论文](https://doi.org/10.1093/database/baag019)] [[网站](https://www.sdu-idea.cn/TCMToxDB)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13083690/)]
- **TCM-QM 的 TCMSP 候选来源表** · `文件可见` · `ODBL 1.0` · `列出 1 个文件` — 研究团队在 2025 年 7 月 18 日保存的候选表，含 6,542 个 TCMSP 编号，对应 6,527 个不同的 PubChem 编号。可追溯药材名称和候选来源，最终数据另列。数据库和单条内容分别有许可说明。 [[版本 DOI](https://doi.org/10.5281/zenodo.25014086)] [[研究数据](https://doi.org/10.5281/zenodo.25010167)]
- **TCMDI** · `核对发布页` — 中药与其他药物相互作用的机器学习评测。仓库提供实验脚本，项目说明把数据指向外部网盘，未确认全部文件的访问权限。 [[数据集](https://github.com/hellowangqian/TCMDI)]
- **TCM-QM** · `文件可见` · `CC BY 4.0` · `列出 20 个文件` — 1.2.0 版保留 3,196 个分子的描述符和结构表，另附复核资料。候选来源表涉及 6,527 个不同的 PubChem 编号，两者的统计对象不同。旧版 1.1.0 仍可查，TCMSP 来源字段适用单独条款。 [[版本 DOI](https://doi.org/10.5281/zenodo.25010167)] [[1.1.0](https://doi.org/10.5281/zenodo.22173180)] [[旧版页面](https://zenodo.org/records/22173180)] [[候选来源](https://doi.org/10.5281/zenodo.25014086)] [[处理工具](https://doi.org/10.5281/zenodo.25030799)]
- **TCM-MS2Link** · `公开记录` · `CC BY-NC 4.0` — 把中药—化合物知识层TCM-MolLink与质谱数据收成可供模型使用的统一数据集。 [[数据集](https://doi.org/10.57760/sciencedb.31921)]
- **Cross-linguistic TCM Formula Names** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 中医方剂名称的跨语言对照表，覆盖中文、日本汉方、韩国韩医和英文，Zenodo 说明依据台湾官方方剂书和常用临床文献整理，文件为 xlsx。 [[数据集](https://zenodo.org/records/18724305)] [[版本 DOI](https://doi.org/10.5281/zenodo.18724305)]
- **CHM-315** · `文件可见` · `CC BY 4.0` · `列出 35 个文件` — 中药材细粒度图像集，DataCite 说明包含 315 类常用中药、共 126000 张图像，每类 400 张。 [[数据集](https://doi.org/10.6084/m9.figshare.32745123)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.32745123.v1)]
- **白泽中医药基原鉴定图像数据集** · `访问受限` — 资料将植物生境、原植物及药用部位照片与中文名、拉丁名和分类信息对应起来。V2 为受限访问，影像权利归拍摄者及所属机构，使用前需获得授权。 [[数据集](https://doi.org/10.57760/sciencedb.41638)] [[说明](https://www.scidb.cn/detail?dataSetId=3a1fa6c3dfac429484a7d645d16953e7)]
- **古代经典名方关键信息表** — 官方公布的经典名方关键信息，不是患者病历。三份通知分别是 2020 年 7 首、2023 年「竹叶石膏汤」等 25 首、2025 年「旋覆代赭汤」等 43 首。2025 年附表逐味给出基原、炮制规格和折算剂量。旋覆代赭汤中甘草为炒甘草 41.40 克、半夏为清半夏 34.50 克。 [[2020通知](http://www.natcm.gov.cn/kejisi/zhengcewenjian/2020-11-10/18132.html)] [[2023通知](http://www.natcm.gov.cn/kejisi/gongzuodongtai/2023-07-28/31404.html)] [[2025通知](http://www.natcm.gov.cn/kejisi/gongzuodongtai/2025-02-12/35831.html)] [[2025PDF](https://www.nmpa.gov.cn/directory/web/nmpa/images/1739501159108056814.pdf)]
- **传统方剂—疾病关系标注语料** · `文件可见` · `CC BY 4.0` · `列出 13 个文件` — TFDR 为文献中出现的传统方剂和疾病标注关系，可用于测试信息抽取。第 1 版列出 6 份 TSV、5 个 Python 文件和 2 份文本，标注关系不等于疗效证据。 [[论文](https://doi.org/10.1038/s41597-025-04377-2)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.27073672.v1)]
- **TCMP-300** · `文件可见` — 论文报告 300 类药用植物共 52,089 张图像。Figshare 第 2 版列出类别信息表和图像压缩包。DataCite 标注 CC BY 4.0，Figshare 接口许可字段为空，复用前需核对原图权利。 [[论文](https://doi.org/10.1038/s41597-025-05522-7)] [[代码](https://github.com/winycg/TCMP-300)] [[数据 v2](https://doi.org/10.6084/m9.figshare.29432726.v2)] [[数据 v1](https://doi.org/10.6084/m9.figshare.29432726.v1)] [[文件目录](https://figshare.com/articles/dataset/TCMP-300/29432726)] [[识别演示](https://huggingface.co/spaces/winycg/TCMPRecognition)] [[相关模型](https://huggingface.co/winycg/TCMP_CLS_MODEL)] [[HF 另版](https://huggingface.co/datasets/anzhulin/tcmp-300)]
- **NPASS** · `文件可见` — NPASS 下载页分列 2026 版和两个旧版。可按研究需要选择天然产物、物种来源、活性记录和文献索引。复现实验时应写明版本，外部数据库字段的权利另核。 [[网站](https://bidd.group/NPASS/)] [[说明](https://bidd.group/NPASS/about.php)] [[DOI](https://doi.org/10.1093/nar/gkaf1196)] [[下载](https://bidd.group/NPASS/downloadnpass.html)]
- **HERB 2.0 本草组鉴** · `公开入口` — HERB 2.0 增加临床试验和荟萃分析资料。比较药材与靶点之间的联系时，先看证据来自文献、实验还是临床研究。已核对新版入口，尚未确认整库下载条件。 [[网站](http://herb.ac.cn/v2)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701625/)] [[DOI](https://doi.org/10.1093/nar/gkae1037)] [[HERB v1](https://doi.org/10.1093/nar/gkaa1063)]
- **174 首经典方剂结构表与预测结果** · `公开记录` · `CC BY-NC 4.0` — ScienceDB 收录 174 首教材方剂，按 2020 年版《中国药典》统一名称和单位。另存的预测值不能当作实测疗效。同作者在 Zenodo 列出 174 首方剂的 1,249 条组成记录。两处分别标注 CC BY-NC 4.0 与 CC BY 4.0，文件是否相同待核。 [[DOI](https://doi.org/10.57760/sciencedb.25857)] [[发布页](https://www.scidb.cn/detail?dataSetId=975ad8c99352465da519add9135ca105)] [[预测结果](https://doi.org/10.57760/sciencedb.25859)] [[同作者方剂表](https://doi.org/10.5281/zenodo.18222225)]
- **中医证候标准化数据库** — 浙江中医药大学作者发表的证候标准化综合库。论文报告624个证候、133518首方剂、8073种疾病、8259味中药、43413个成分和17602个靶点。站点可打开，前端脚本含证候与 TCMSSD 内容；未启用脚本时页面为空。本次未看到整库下载入口。 [[网站](http://tcmssd.ratcm.cn/)] [[DOI](https://doi.org/10.1016/j.phymed.2024.155486)]
- **中药植物基因组数据库 2.0** — 初版论文报告 160 种植物和 195 份基因组。2.0 版范围扩大，使用时要区分植物种数、基因组份数和药材条目数。 [[网站](https://cbcb.cdutcm.edu.cn/TCMPG2/)] [[DOI](https://doi.org/10.48130/mpb-0024-0004)] [[TCMPG v1](https://doi.org/10.1093/hr/uhac060)]
- **CMAUP 有用植物集体分子活性库** · `文件可见` — CMAUP 2.0 的下载页把植物分类、全部成分、活性成分和靶点分表列出。比较研究规模时，要分清全部成分和筛出的活性成分，且该库覆盖的植物不限于中药。 [[网站](https://www.bidd.group/CMAUP/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767869/)] [[DOI](https://doi.org/10.1093/nar/gkad921)] [[下载说明](https://www.bidd.group/CMAUP/download.html)]
- **BATMAN-TCM 2.0 中药成分–靶点注释库** · `公开入口` — 从成分找靶点，或由靶点反查成分。2.0 论文说明可按已知和预测关系批量下载。旧网址目前转到新的查询入口，实际下载条件仍需确认。 [[网站](http://bionet.ncpsb.org.cn/batman-tcm/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767940/)] [[DOI](https://doi.org/10.1093/nar/gkad926)] [[当前入口](https://batman.app.bio-it.tech/batman-tcm/)]
- **TCMBank 中药–成分–靶点–疾病库** · `公开入口` — 首页介绍药材、成分、疾病和基因靶点之间的关系。下载页可以打开，本次未能核实具体文件及获取条件。文章提到的计算预测还需独立验证。 [[网站](http://tcmbank.cn/)] [[DOI](https://doi.org/10.1038/s41392-023-01339-1)] [[下载说明](http://tcmbank.cn/Download)]
- **ITCM 整合中医药与药效转录组平台** · `文件可见` — 下载页把方剂、药材、成分、靶点和疾病分开列出，另有人工整理的关系和参考来源。追踪一条关系时，可以先查两端的名称和编号，再对照原始文献。 [[网站](http://itcm.biotcm.net/)] [[DOI](https://doi.org/10.1093/bib/bbad027)] [[下载说明](http://itcm.biotcm.net/download.html)]
- **ETCM 2.0 中医药百科全书** · `公开入口` — ETCM 2.0 把古方、中成药、药材和成分连在一起。查询时先确认处方或成分的具体版本，再看哪些靶点属于预测。已核对入口，尚未确认整库下载条件。 [[网站](http://www.tcmip.cn/ETCM2/front/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10326295/)] [[DOI](https://doi.org/10.1016/j.apsb.2023.03.012)]
- **DCABM-TCM 中药入血成分与代谢物库** · `文件可见` — 原站公告已暂停在线查询，保留中药入血成分、药材等文件清单。发布方允许非商业使用，并要求引用原论文。比较不同研究时应区分样本来源和检测条件。 [[网站](http://bionet.ncpsb.org.cn/dcabm-tcm/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428213/)] [[DOI](https://doi.org/10.1021/acs.jcim.3c00365)]
- **藏药材资源数据库** · `公开入口` — 中国科学院西北高原生物研究所按学名、拉丁名、药材名和药用部位列出藏药材。可以用来核对同名异物与基原，批量导出和复用许可待核。 [[网站](https://nwipb.cas.cn/zy/zyc/index.html)]
- **治法–处方与药材剂量表** · `文件可见` — 按治法、处方和药材编号整理的表格，含多种文件格式及预测脚本。不同格式可能描述同一批记录，统计前需去重。 [[数据集](https://github.com/lin-haust/TCM-prescription-datasets)]
- **TCM-Suite** · `公开入口` — TCM-suite 有两个入口。Holmes 用标记基因做药材鉴定，Watson 可查方剂、药材、化合物、蛋白和疾病的关联。复现 SC-DHG 时请对照作者引用的 2023 年数据存档，当前网站内容可能已有变化。 [[网站](https://tcm-suite.geneis.cn/)] [[DOI](https://doi.org/10.1002/imt2.47)] [[数据存档](https://doi.org/10.5281/zenodo.10432947)]
- **SymMap 2.0 症状映射中医药数据库** · `文件可见` — 2.0 下载页分别列出 698 味药、2,285 个中医症状和 1,148 个现代医学症状。数据表与检索词表分开，核对两个术语是否对应时请保留原始编号。 [[网站](http://www.symmap.org/)] [[数据](http://www.symmap.org/download/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323958/)] [[DOI](https://doi.org/10.1093/nar/gky1021)]
- **LTM-TCM 中西医分子表型链接库**（官网已挂） — 把十四个中药库，以及临床记录和古籍，接到症状、方剂、植物、成分和靶点上。库里有 1928 个症状、48126 首方、9122 种植物、34967 个成分和 13109 个靶点。cloud.tasly.com 这次域名解析不到。 [[原网站](http://cloud.tasly.com/#/tcm/home)] [[DOI](https://doi.org/10.1016/j.phrs.2022.106185)]
- **HIT 2.0 草药成分靶点库**（服务异常） — 人工审核的草药成分–靶点活性对（约1237成分/2208靶点），覆盖2000–2020文献；门户可打开，分析后端端口当前不通 [[网站](http://hit2.badd-cao.net/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728248/)] [[DOI](https://doi.org/10.1093/nar/gkab1011)]
- **SuperTCM 中药生物文化数据库**（官网已挂） — Charité 把药典和多来源资料收成一个库：6516 味中药、5372 个植物物种、55772 个活性成分、543 个靶点、254 条 KEGG 通路、8634 种疾病。tcm.charite.de 这次域名解析不到。 [[原网站](http://tcm.charite.de/supertcm)] [[论文](https://europepmc.org/article/MED/34656056)] [[DOI](https://doi.org/10.1016/j.biopha.2021.112315)]
- **TCMIO 中医药免疫肿瘤学数据库** · `公开入口` — 可按方剂、药材或成分查找肿瘤免疫研究中的靶点和通路。下载页还列出返回 JSON 的查询接口。查到方法说明，未实测接口是否仍可用。 [[网站](http://tcmio.xielab.net/)] [[数据](http://tcmio.xielab.net/download)] [[DOI](https://doi.org/10.3389/fphar.2020.00439)]
- **Sowa Rigpa Materia Medica Dataset** — Data in Brief 公开的藏医（Sowa Rigpa）常用本草拉丁学名数据集。论文从《四部医典》等经典和嘎务多吉的本草分类里选出近 700 种常用药，给出藏文、Wylie 转写和拉丁学名，补充材料随文发布。作者来自甘肃中医药大学藏医学院、威斯康星大学麦迪逊分校和青海民族大学药学院。数据来源地写的是成都中医药大学民族医药学术传承创新研究中心。 [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC7689029/)] [[DOI](https://doi.org/10.1016/j.dib.2020.106498)]
- **傣药基原植物数据库**（服务异常） — 中国科学院西双版纳热带植物园在植物园联盟平台上的傣药基原植物库（傣医）。首页版权为2018年，简介写明傣医四塔、五蕴与解药理论。物种列表地址返回跳转提示，匿名状态下未见可浏览的物种清单。 [[网站](https://espc.cubg.cn/daim/index/index.html)]
- **YaTCM 中药方剂–成分–靶点库**（官网已挂） — 1813 首方、6220 味药、47696 个天然产物，并带靶点和通路分析。南开原站这次返回 403。 [[原网站](http://cadd.pharmacy.nankai.edu.cn/yatcm/home)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280608/)] [[DOI](https://doi.org/10.1016/j.csbj.2018.11.002)]
- **TCMID 2.0 中医药整合数据库**（官网已挂） · `核对发布页` — 华东师范大学团队建设的方剂、中药、成分与靶点数据库。Zenodo 存档沿用论文 DOI，不能据此确认整个数据库可下载或许可范围。与新加坡的 TCM-ID 区分。 [[原网站](http://www.megabionet.org/tcmid/)] [[数据](https://zenodo.org/records/8066910)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC5753259/)] [[DOI](https://doi.org/10.1093/nar/gkx1028)]
- **TCMAnalyzer 中药化学信息学分析平台**（官网已挂） — 中山大学药物研发中心的网络分析工具。可以按骨架查一味药里可能有活性的成分，也能把分子、靶点、通路和疾病连成图。rcdd.org.cn 这次打开超时。 [[原网站](http://www.rcdd.org.cn/tcmanalyzer)] [[论文](https://pubmed.ncbi.nlm.nih.gov/29420025/)] [[DOI](https://doi.org/10.1021/acs.jcim.7b00549)]
- **香港浸会大学中药方剂图像数据库** · `可在线查阅` — 浸大中英文查询页均可打开，英文页列出 182 首方剂。可按分类查组成、剂型、功用和方歌。做配伍检索时，可先核对方名，再逐味查看组成，避免把别名算成不同方剂。 [[网站](https://library.hkbu.edu.hk/electronic/libdbs/cmfid/)] [[English](https://sys01.lib.hkbu.edu.hk/cmed/cmfid/index.php?lang=eng)] [[HKBU 2018](https://library.hkbu.edu.hk/announcement/2018/20180322_e-resources_ChiMed_Formulae_Images_Database.html)]
- **TCM-Mesh 中药网络药理学分析库**（官网已挂） — 做中药复方的网络药理。库里有 6235 味药、383840 个化合物、14298 个基因、6204 种疾病，以及 163221 条副作用记录和 71 条毒性记录。原站这次返回 403。 [[原网站](http://mesh.tcm.microbioinformatics.org/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC5460194/)] [[DOI](https://doi.org/10.1038/s41598-017-03039-7)]
- **TM-MC 东北亚传统药物成分库** · `文件可见` — 韩国韩医学研究院 TM-MC 2.0 整理中日韩药典所载药材的化学成分。2026 年 6 月 15 日的下载页分列药材、成分、蛋白、疾病和方剂关系，可按研究问题选表。 [[网站](https://tm-mc.kr)] [[原网站](http://informatics.kiom.re.kr/compound/)] [[DOI](https://doi.org/10.1186/s12906-015-0758-5)] [[2.0论文](https://doi.org/10.1186/s12906-023-04331-y)] [[下载](https://tm-mc.kr/download.jsp)]
- **CEMTDD 中国少数民族传统药物数据库** — 以维吾尔药、哈萨克药等民族药为主的草药、化合物、靶点和疾病库，论文写约 621 味草药。 [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4627337/)] [[DOI](https://doi.org/10.18632/oncotarget.3789)]
- **TCMSP 中药系统药理学数据库** · `公开入口` — TCMSP 同时列出旧版 2.3 和新平台。引用药材、成分、靶点或疾病关系时应说明使用哪个版本。旧版数据表的许可不能直接套用于新平台全部功能。 [[网站](https://www.tcmsp-e.com/tcmsp.php)] [[DOI](https://doi.org/10.1186/1758-2946-6-13)]
- **香港浸会大学中药材图像数据库** · `公开图像目录` — 从药材形态查来源和性状，分类页可按根及根茎、花、果实与种子等部位浏览。药材与原植物分库收录，检索页可能要求浏览器验证。 [[网站](https://library.hkbu.edu.hk/electronic/libdbs/mmd/)] [[分类](https://library.hkbu.edu.hk/electronic/libdbs/mmd/class_chs.html)]
- **CVDHD 心血管病本草数据库**（官网已挂） — 收心血管相关本草里分出来的天然产物，用来做虚拟筛选和网络药理。有 35230 个化合物的三维结构，并对接到 2395 个靶蛋白，同时连着疾病、通路和临床标志物。原北大站点这次打开超时。 [[原网站](http://pkuxxj.pku.edu.cn/CVDHD)] [[DOI](https://doi.org/10.1186/1758-2946-5-51)]
- **TCM Database@Taiwan 中药三维结构库**（官网已挂） — 从 453 味药材里收了 2 万多种纯化合物，每种都有二维和三维结构，用来做虚拟筛选。原站 tcm.cmu.edu.tw 这次打开超时。 [[原网站](http://tcm.cmu.edu.tw/)] [[论文](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0015939)] [[DOI](https://doi.org/10.1371/journal.pone.0015939)]
- **香港浸会大学药用植物图像数据库** · `公开图像目录` — 从植物形态入手，按中英文对照查名称、照片和介绍。校方介绍收录逾千种植物。要辨认制成药材后的外观，还要对照药材库。进入检索页时可能需要浏览器验证。 [[网站](https://library.hkbu.edu.hk/electronic/libdbs/mpd/)] [[HKBU 2012](https://library.hkbu.edu.hk/announcement/20120330_e-resources_MPID.html)] [[ALA](https://library.hkbu.edu.hk/announcement/20120601_ALA_InnovativeAward_backup.html)] [[HKBU 2013](https://scm.hkbu.edu.hk/content/ito/en/_jcr_content.ssocheck.json?pathPdf=%2Fcontent%2Fdam%2Fscm-assets%2Fscm%2Fnews-and-resource%2Fnewsletters%2FSCM_Newsletter_13.pdf#page=12)]
- **TCMGeneDIT 中药–基因–疾病文本挖掘库**（官网已挂） — 从文献里把中药、基因、疾病、功效和成分对上，并接上通路和蛋白相互作用。tcm.lifescience.ntu.edu.tw 这次域名解析不到。 [[原网站](http://tcm.lifescience.ntu.edu.tw/)] [[论文](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2584015/)] [[DOI](https://doi.org/10.1186/1472-6882-8-58)]
- **香港浸会大学中药标本资料库** · `公开图像目录` — 按馆藏标本查药材品种和真伪鉴别资料。可与药用植物图像库对照，使用时请区分植物、药用部位和馆藏标本。检索系统本次要求浏览器验证，未核实当前记录总数。 [[网站](https://library.hkbu.edu.hk/electronic/libdbs/scm_specimen.html)] [[HKBU 2012](https://library.hkbu.edu.hk/announcement/20120601_ALA_InnovativeAward_backup.html)] [[HKBU 2013](https://scm.hkbu.edu.hk/content/ito/en/_jcr_content.ssocheck.json?pathPdf=%2Fcontent%2Fdam%2Fscm-assets%2Fscm%2Fnews-and-resource%2Fnewsletters%2FSCM_Newsletter_13.pdf#page=12)]
- **TCM-ID 中医药信息数据库（NUS BIDD）** · `公开入口` — 新加坡团队的 TCM-ID 提供方剂、药材、成分、靶点和药代信息检索。请与 TCMID 2.0 分开引用。阅读 2006 年原文时一并核对 2020 年更正。 [[网站](https://www.bidd.group/TCMID/)] [[论文](https://doi.org/10.1038/sj.bjp.0706945)] [[更正](https://doi.org/10.1111/bph.15297)]

<a name="catalog-topic-3"></a>

## 临床结构化 / 处方

- **Open-CRC-TCM 结直肠癌中医多模态研究资料** · `核对发布页` — 项目按病案、对话、古籍检索、试题和知识图谱等用途划分子集。各部分采用不同授权，获取与复用需要逐项核对。 [[数据集](https://huggingface.co/datasets/huangrende/Open-CRC-TCM)]
- **根尖周炎文献中的 49 张中药处方** · `公开记录` — 作者从 47 项研究整理出 49 方，标明给药途径并统一药名。可研究文献用词与方剂共现，不能把文献汇总当作连续门诊记录。 [[数据集](https://data.mendeley.com/datasets/gybscbscfm/1)] [[DOI](https://doi.org/10.17632/gybscbscfm.1)]
- **CWF 症状、疾病和中药编码验证子集** · `仅样本或子集` — 公开部分是验证子集，涉及症状、疾病和中药编码。发布方说明完整数据与知识图谱需要学术申请，页面所述整体规模不能当作下载量。 [[数据集](https://data.mendeley.com/datasets/d2j42jc3js/1)] [[DOI](https://doi.org/10.17632/d2j42jc3js.1)]
- **赵汉青门诊处方（2025）** · `核对发布页` — 赵汉青 2025 年中医内科门诊的去标识处方：122 名患者、335 张处方、5951 条药味记录，每味药有克剂量。初诊 75 张、复诊 260 张。给药途径以口服汤剂为主（315 张），另有冲服 8 张、外洗 8 张、外用 4 张。每日两次 333 张，每日三次 2 张。 [[数据集](https://doi.org/10.5281/zenodo.21947836)] [[代码](https://github.com/zhhqtt/zhao-hanqing-tcm-dataset-2025)] [[v1.3.1](https://zenodo.org/records/21973162)]
- **胆石症中医证候代谢组** · `文件可见` — 论文对应 Metabolomics Workbench 项目 PR002641。项目按研究列出胆石症相关数据、发布日期和下载项，可逐一核对样本来源。 [[论文](https://doi.org/10.1038/s41597-025-06537-w)] [[数据存档](https://doi.org/10.21228/M88K1M)] [[PR002641](https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?Mode=Project&ProjectID=PR002641)]
- **肿瘤研究使用的中医证候积分表** · `公开记录` · `CC0 1.0` — 可查一项研究如何定义和记录证候评分。使用前应对照原研究人群、评价时点和计分规则，不能当作通用诊断标准。 [[DOI](https://doi.org/10.57760/sciencedb.xbyxb.00200)] [[发布页](https://www.scidb.cn/detail?dataSetId=e26b47dcf53242689e511de2a037544c)]
- **汉派中医骨伤诊疗数据集** · `授权使用` — 武汉市中医医院数据产品；报道包含16.8万条结构化诊疗数据、3600个经验方与汉派骨伤辨证思维链，已在湖北数据流通平台完成交易。仅核验发布报道，未发现可匿名批量下载的数据包。 [[新闻](https://www.cntcm.com.cn/content/202610/16/c505880.html)]
- **广安门医院慢性胃炎数据集** · `机构或授权` — 2026年完成产权登记的中医专病数据集，用于科研与大模型领域适配。报道区分院内使用、院外协同科研和产品交易，未给本数据集规模或公开下载；医院总体资源量不能当作该集样本数。 [[新闻](https://www.cntcm.com.cn/content/202609/24/c505607.html)]
- **古今医案云平台** — 中国中医科学院中医药信息研究所的医案检索、结构化与挖掘平台。该所2026年9月20日新闻写明，现行资源已形成110余万条高质量结构化古今医案，另有1963万条科研分析数据，注册用户约5.3万人。需注册或机构登录，未见公开批量下载。部分院校试用页仍写约50万条，与这一口径不同。 [[网站](https://www.yiankb.com/)]
- **TCMCPD** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 从病案整理的结构化库：4895 名患者、12900 次就诊、703 味中药，就诊–证候 11879 条，就诊–药味 63192 条。剂量单位以克为主（61386），另有钱 1067、枚 364、片 240、两 69、分 64、毫升 2。并连接症状、成分和靶点，附 Neo4j 节点和边。作者说明不转发受版权限制的医案原文。 [[数据集](https://doi.org/10.5281/zenodo.20929034)]
- **TCM4NSCLC** — 来自一位资深中医门诊的 3,790 条非小细胞肺癌病例记录，包含重复就诊，用于辨证、处方及真实世界研究。 [[论文](https://doi.org/10.1038/s41597-026-07912-x)]
- **TCM-YOLO 舌诊研究的临床资料目录** · `访问受限` — 该记录对应一项可解释舌诊模型研究。Zenodo 的书目可查，临床文件受限。登记页没有给出足够的样本说明，暂不列样本量和类别分布。 [[DOI](https://doi.org/10.5281/zenodo.19480854)]
- **TCM-Andrology-EMR** · `需核对同意和使用范围` — 数据卡报告67,073次就诊、25,103名患者，金标准26,923条，提供按患者切分的JSONL；药味无剂量，舌脉字段稀缺。作者明确未做伦理审查与患者知情同意；仅作资源索引，数据来源与再利用依据需进一步核实。 [[数据集](https://huggingface.co/datasets/johnson/TCM-Andrology-EMR)]
- **肝病症状与证候对照数据** · `公开记录` — 发布页列出 11,250 条诊断记录，症状和证候分别放在两张工作表。复用前需要确认两表如何关联，记录数不能直接作患者数。 [[数据集](https://data.mendeley.com/datasets/pxz9nmhhy9/1)] [[DOI](https://doi.org/10.17632/pxz9nmhhy9.1)]
- **AcuiQ** · `公开入口` — 按症状找针灸文献中的选穴记录，可回查出处和证据类型。AcuiQ 原创说明标注 CC BY 4.0。协议汇编可署名分析，但条款限制整库或大部分记录再发布，引用文献的权利另核。 [[网站](https://acuiq.com)] [[MCP](https://acuiq.com/api/mcp)] [[API](https://acuiq.com/openapi.json)] [[数据](https://acuiq.com/wiki/research/conformance)] [[条款](https://acuiq.com/terms)]
- **糖尿病足研究中的舌象特征和临床指标** · `公开记录` · `列出 1 个文件` — 相关研究纳入 391 人。发布说明列有舌象数值、足底硬度和临床指标。登记清单只有一个约 120 KB 的文件，不能据此认定包含整套原始照片。 [[DOI](https://doi.org/10.57760/sciencedb.17163)] [[发布页](https://www.scidb.cn/detail?dataSetId=501878dbe49d49a380cd3ef35d9a3503)] [[论文](https://doi.org/10.3389/fphys.2024.1473659)]
- **六经辨证数据集** · `文件可见` — 项目将六经辨证材料分为 MYD 和 TCM-FD 两份 JSON 文件。说明较短，来源版本、标签定义和许可待核。 [[数据集](https://github.com/JustinWYJ/TCMdataset)]
- **TCM-Lung 肺系病辨证处方编码集** · `仅样本或子集` — 项目报告处理了 14,948 条肺系病案，只公开其中 4,484 条编码记录。可查症状、证候、治法和处方编号的关系，不能用全量数字描述开放子集。 [[代码](https://github.com/2020MEAI/PresRecST)] [[论文](https://doi.org/10.1093/jamia/ocae066)]
- **Famous Old TCM Doctors Cases** · `文件可见` — 来源于《当代名老中医典型医案集》的当代名老中医门诊病案，数据卡写明每案含病情描述、辨证论治思路和治疗方药。 [[数据集](https://huggingface.co/datasets/TCMLM/real_clinical_cases_of_Famous_Old_TCM_Doctors)]
- **滑脉、弦脉与沉脉的 2,758 条记录** · `访问受限` — 发布方列出滑脉 413 条、弦脉 365 条、沉脉 1,980 条。信号已归一化，三组规模相差较大。记录数不能直接换算为受试者人数。 [[DOI](https://doi.org/10.57760/sciencedb.09756)] [[发布页](https://www.scidb.cn/detail?dataSetId=05669defa1344275b6f4557c771d131c)]
- **2 型糖尿病湿热证辨识数据和算法** · `公开记录` — 发布页列出一份 CSV 表格和一个代码包。配套研究比较了六种机器学习方法，用问卷记录的症状和体征辨识湿热证。数据和论文各有许可，使用前请分别核对。 [[DOI](https://doi.org/10.5281/zenodo.7053152)] [[论文](https://doi.org/10.1016/j.heliyon.2023.e13289)]
- **中医失眠医案的机器学习研究资料** · `核对发布页` · `CC BY 4.0` — 作者报告汇集一位医师的 654 例失眠医案，用于分析诊疗记录中的规律。该数字来自研究说明，原始医案的开放范围待核。 [[DOI](https://doi.org/10.21227/bws0-nm98)] [[发布页](https://ieee-dataport.org/documents/research-insomnia-traditional-chinese-medicine-diagnosis-and-treatment-based-machine)]
- **舌象、声音与脉象联合体质辨识配套数据** · `核对发布页` — 与 2019 年同名体质研究直接关联。数据页列有下载入口，注册元数据仍保留曾经的限期开放标记。未核实是否包含原始音频、图像或波形。 [[数据集](https://data.mendeley.com/datasets/cxtph3tjsg/1)] [[DOI](https://doi.org/10.17632/cxtph3tjsg.1)] [[论文](https://doi.org/10.1016/j.eujim.2019.04.001)]
- **TCM-PD / PTM 方剂–症状推荐集** · `文件可见` — 处方主题模型使用的症状和中药编号数据。项目说明区分原始的 98,334 首和预处理后的 33,765 首，并限定研究用途，禁止商业使用。 [[代码](https://github.com/yao8839836/PTM)] [[DOI](https://doi.org/10.1109/TKDE.2017.2787158)]

<a name="catalog-topic-4"></a>

## 通用中文医疗

- **四模型中文医学文献标引测试集** · `公开记录` · `CC BY-NC 4.0` — 从100篇随机中文医学研究论文抽取要点，由四个大模型做抽取和摘要并打准确分。 [[数据集](https://doi.org/10.57760/sciencedb.o00130.03231)]
- **PromptCBLUE 中文医疗NLP指令化评测** · `仅样本或子集` — 把 16 项中文医疗理解任务改写为生成式指令。仓库的 toy_examples 只展示格式，完整评测数据需经竞赛平台另取。 [[代码](https://github.com/michael-wzhu/PromptCBLUE)]
- **Huatuo-26M 大规模中文医疗问答** · `文件可见` — 目前最大的开源中文医疗QA（约2600万对），含百科/图谱/问诊；精简版Huatuo-Lite常被拿来SFT或RAG [[论文](https://arxiv.org/abs/2305.01526)] [[正式发表](https://aclanthology.org/2025.findings-naacl.211/)] [[代码](https://github.com/FreedomIntelligence/Huatuo-26M)] [[数据集](https://huggingface.co/datasets/FreedomIntelligence/Huatuo26M-Lite)]
- **DISC-Med-SFT 医疗对话指令数据** · `文件可见` — 复旦DISC配套的约47万条医疗对话SFT（图谱三元组+真实问诊重构），不含偏好数据 [[数据集](https://huggingface.co/datasets/Flmc/DISC-Med-SFT)] [[论文](https://arxiv.org/abs/2308.14346)]
- **ChiMed 中文医疗多阶段语料（Qilin-Med）** · `文件可见` — Qilin-Med发布的约3GB中文医疗语料（CPT/SFT/DPO），与预训练集ChiMed 2.0不是同一资源 [[数据集](https://huggingface.co/datasets/williamliu/ChiMed)] [[论文](https://arxiv.org/abs/2310.09089)]
- **CMExam 中文执业医师考试评测集** · `文件可见` — 六万多道中文医考选择题，带疾病组、科室等多维标注。项目说明将用途限于学术研究，不应把仓库的 Apache 2.0 标签直接套到考试题目上。 [[论文](https://arxiv.org/abs/2306.03030)] [[代码](https://github.com/williamliujl/CMExam)]
- **CMB 中文综合医学评测（Exam + Clin）** · `文件可见` — 中大深圳FreedomIntelligence的中文医疗综合基准：CMB-Exam约28万题+CMB-Clin复杂病案，中医论文里最常见的西医/综合对照榜 [[论文](https://arxiv.org/abs/2308.08833)] [[正式发表](https://aclanthology.org/2024.naacl-long.343/)] [[代码](https://github.com/FreedomIntelligence/CMB)] [[数据集](https://huggingface.co/datasets/FreedomIntelligence/CMB)]
- **中文医疗社区问答与知识图谱** · `公开记录` · `CC BY-SA 4.0` — 发布说明列出社区问答、知识图谱和训练代码。面向一般中文医疗问题，适合用来比较引入图谱前后的问答流程，具体中医内容占比待核。 [[DOI](https://doi.org/10.57760/sciencedb.j00133.00066)] [[发布页](https://www.scidb.cn/detail?dataSetId=96a9880be8804cc1b69b4ec26d48a6c2)]
- **IMCS-21 智能医疗问诊对话** · `文件可见` — 约 4,116 场儿科咨询，带意图、症状、实体和报告标注。仓库列出数据目录，测试集由天池托管。重训成绩与论文结果应分开比较。 [[DOI](https://doi.org/10.1093/bioinformatics/btac817)] [[代码](https://github.com/lemuria-wchen/imcs21)] [[CBLUE任务](https://github.com/lemuria-wchen/imcs21-cblue)]
- **CBLUE 中文生物医学语言理解评测** · `核对发布页` — 中文医疗语言理解基准，覆盖实体识别、关系抽取和诊断归一化等任务。项目另列天池数据入口，下载条件以平台和各子任务为准。 [[论文](https://aclanthology.org/2022.acl-long.544/)] [[代码](https://github.com/CBLUEbenchmark/CBLUE)]
- **MedDialog 中英医疗对话** · `核对发布页` — 中文医患对话研究，项目介绍约 110 万次对话。原仓库本轮返回 404，补列 EMNLP 论文和另一份项目说明。原平台保留数据权利，完整数据的访问条件待确认。 [[正式发表](https://aclanthology.org/2020.emnlp-main.743/)] [[项目说明](https://github.com/sidney1994/Medical-Dialogue-System)] [[论文](https://arxiv.org/abs/2004.03329)] [[旧仓库（本次无法访问）](https://github.com/UCSD-AI4H/Medical-Dialogue-System)]
- **webMedQA 在线医疗咨询问答** · `文件可见` — 中文医疗问答匹配集，约 6.3 万个问题，训练、验证和测试压缩包单列。复用论坛内容前要另外确认原始来源的授权。 [[DOI](https://doi.org/10.1186/s12911-019-0761-8)] [[代码](https://github.com/hejunqing/webMedQA)]
- **CMeKG 中文医学知识图谱** · `说明与示例` — 工具仓库给出中文医学分词、实体识别和关系抽取示例，可查关系表和训练样例。没有核实完整知识图谱的获取方式。 [[代码](https://github.com/king-yyf/CMeKG_tools)]
- **cMedQA2 中文社区医疗问答** · `文件可见` — 中文医疗社区问答匹配数据第 2.0 版，约 10.8 万 个问题。问题、答案和候选集合分开保存，项目限定非商业研究用途。 [[代码](https://github.com/zhangsheng93/cMedQA2)]
- **cMedQA v1 中文社区医疗问答** · `文件可见` — 中文医疗社区问答匹配数据第 1.0 版，约 5.4 万 个问题。问题、答案和候选集合分开保存，项目限定非商业研究用途。 [[代码](https://github.com/zhangsheng93/cMedQA)] [[论文](https://doi.org/10.3390/app7080767)]

<a name="catalog-topic-5"></a>

## 东亚传统医学

- **京都藏《松斋医话》转录本** · `公开记录` · `列出 1 个文件` — 1852 年江户刊本。以医者笔记记录请诊、出诊、诊金与贫困病家的照护，可用于研究近世日本的医患关系。 [[DOI](https://doi.org/10.5281/zenodo.24765637)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003198)]
- **京都藏《左传医事拔钞》转录本** · `公开记录` · `列出 1 个文件` — 日本汉文抄本，摘录《左传》及注疏中的医事叙述。0.3.0 版把 326 个辨读单元对应到 18 幅图，采用 AI 辅助校读，仍需专家复核。 [[DOI](https://doi.org/10.5281/zenodo.24785296)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002714)]
- **京都藏《跻寿馆学规》与《医庠诸生局学规》转录本** · `公开记录` · `列出 1 个文件` — 合订本记录江户时期医学生的学习和生活规范。带朱笔改动的稿本可与 1863 年刊本对照，适合研究医学教育制度的变化。 [[DOI](https://doi.org/10.5281/zenodo.24725954)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003717)]
- **京都藏《古今医书目录》四卷转录本** · `公开记录` · `列出 1 个文件` — 凡例署 1804 年。按门类记录医籍的作者、卷数、引用和存佚，可与其他目录核对同书异名、不同卷数和传本。 [[DOI](https://doi.org/10.5281/zenodo.24729351)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002493)]
- **京都藏《医书目录稿本》四册转录本** · `公开记录` · `列出 1 个文件` — 按时代和类别查书名、作者、卷数及版本。摘录唐宋书目和朝鲜《医方类聚》中的记录，适合追查同一部医书在不同地区的著录。 [[DOI](https://doi.org/10.5281/zenodo.24726305)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00013358)]
- **京都藏《医家七要》附《脉候编》转录本** · `公开记录` · `列出 1 个文件` — 同册保存诊察文献和脉候记录。可比较四诊相关术语、汉字与片假名的写法，以及作者如何引用前人记述。 [[DOI](https://doi.org/10.5281/zenodo.24733947)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000449)]
- **京都藏《本朝医书目录》转录本** · `公开记录` · `列出 1 个文件` — 多纪元简编写的日本医书目录稿，涉及本草、针灸、养生等门类。部分条目注明残卷、题签和异本，另有朝鲜医书简目。 [[DOI](https://doi.org/10.5281/zenodo.24733358)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00005182)]
- **京都藏《大须真福寺所藏故纸中涉医事者抄写》转录本** · `公开记录` · `列出 1 个文件` — 未署抄年，摘录疾病、宗教照护和知识传授的相关文字。13 幅均可定位，转录者标明第 7 幅右侧有省录，引用时需回到原图。 [[DOI](https://doi.org/10.5281/zenodo.24442277)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001353)]
- **牛津藏《皮肤新编》与中英医名表转录本** · `公开记录` · `列出 1 个文件` — 1874 年广州刊本，牛津馆藏号 Sinica 1790。转录保留中英医名、原表位置与疑读处，适合查晚清译名。未附原图，尚未完成人工双校。 [[DOI](https://doi.org/10.5281/zenodo.24147444)] [[馆藏原书](https://digital.bodleian.ox.ac.uk/objects/82eb7f9d-ea3e-4f71-a835-74f2c5164161/)] [[书目](https://east-asian.bodleian.ox.ac.uk/catalog/volume_1541)]
- **韩医证候与疼痛灾难化量表的语义对齐** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 将量表的不同维度与韩医证候概念进行语义比较，提供图谱、对齐结果和审计记录。匹配结果供提出研究假设，不能说明两种概念在临床上等价。 [[DOI](https://doi.org/10.5281/zenodo.22972963)] [[发布页](https://zenodo.org/records/22972963)] [[各版记录](https://doi.org/10.5281/zenodo.20589259)]
- **日本汉方与其他用药的共同报告分析** · `访问受限` · `CC BY 4.0` — 研究整理日本自发报告库中的共同报告信号，涉及分析代码、词表和补充表。两个版本同属一项，文件均受限。共同报告频次不能用作发生率或因果证据。 [[DOI](https://doi.org/10.5281/zenodo.25513132)] [[发布页](https://zenodo.org/records/25513132)] [[前一版](https://doi.org/10.5281/zenodo.25476631)] [[各版记录](https://doi.org/10.5281/zenodo.25218755)]
- **东亚医学协会针灸经络图版库** · `公开图像目录` — 按经络横向比较不同年代的图版。目录列出王执中、滑伯仁、张介宾等五组来源，时间从 1220 年到 1950 年。图版与底本的使用条件应逐件核查。 [[网站](https://aeam.jp/keiraku/)]
- **东亚医学协会医学古典文本** · `可查目录` — 日本东亚医学协会的古典文本目录。可按书名查《素问》《灵枢》《金匮要略》《难经》等。引用前需再查底本、转录方式与具体版本。 [[网站](https://aeam.jp/koten/)] [[原始文件](https://aeam.jp/wp/wp-content/uploads/2024/03/shanghanlun.pdf)]
- **VTM-TDA Benchmark** · `文件可见` · `CC BY 4.0` · `列出 4 个文件` — 从杜德利《越南药用植物与药物》整理的越南传统医学计算基准，含724个已与POWO、PubChem等对齐的基原，以及1635条历史处方。 [[数据集](https://zenodo.org/records/23075405)] [[版本 DOI](https://doi.org/10.5281/zenodo.23075405)]
- **TreeProbe** · `公开入口` — TreeProbe 用藏医知识考察模型在不同医学传统之间的表现。预印本指向匿名项目页，本次只核到入口，文件和复用条款仍待确认。 [[论文](https://arxiv.org/abs/2608.00640)] [[代码](https://anonymous.4open.science/r/TreeProbe/)]
- **TibMed-CSP 藏医病历结构化与术语对照** · `文件可见` · `CC BY 4.0` · `列出 2 个文件` — 发布说明列出藏医文本结构化的参考实现、模型检查点和 4,826 份记录，分两个压缩包。此处仅收题录，未检查个体记录或确认可用授权。 [[版本 DOI](https://doi.org/10.5281/zenodo.24151220)]
- **千叶大学藏《脉诀简略》数字转录本** · `公开记录` — 1680 年刊本以汉字和片假名解释脉诊术语，目录题名与卷首题名不同。转录者保留异名并记录夹页正反面的位置。AI 辅助转录未完成人工通校，原图需另查馆藏。 [[DOI](https://doi.org/10.5281/zenodo.25646808)] [[原书目录](https://kokusho.nijl.ac.jp/biblio/300055146)] [[馆藏](https://alc.chiba-u.jp/c-arc/koisho/)]
- **千叶大学藏《脉学辑要》数字转录本** · `公开记录` — 三卷合订，序署 1795 年。转录本把脉名、历代医家引文及编者按语与原图位置对应，便于核查引文出处。AI 辅助转录仍有疑读，馆藏影像没有随附。 [[DOI](https://doi.org/10.5281/zenodo.25465224)] [[原书目录](https://kokusho.nijl.ac.jp/biblio/300054564)] [[馆藏](https://alc.chiba-u.jp/c-arc/koisho/)]
- **韩医领域嵌入对比学习数据** · `文件可见` — 从韩医术语与本体构造的query–positive–negatives（约11.3万对），用于BGE-M3等检索微调 [[数据集](https://huggingface.co/datasets/cnupo23/korean-medicine-embedding-dataset)]
- **医师修订的汉方问诊基准** · `访问受限` — 日语汉方问诊评测包含 74 个场景和 310 条评分标准。参考回答由模型起草、医师修订，不宜当作医师独立答题基线。1.3.0 版代码可查，Zenodo 文件当前受限。 [[论文](https://doi.org/10.64898/2026.10.07.26365005)] [[版本记录](https://doi.org/10.5281/zenodo.23129442)] [[评测代码](https://github.com/medicalcloud/kampobench)]
- **日本 JADER 汉方共同报告分组统计** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 按利尿剂类别整理 2,538 份符合研究标准的自发报告。存档含汇总计数和核验脚本。共同报告情况不能用来计算用药者的实际风险或证明因果关系。 [[版本 DOI](https://doi.org/10.5281/zenodo.25384209)]
- **千叶大学藏《医学玄旨》数字转录本** · `公开记录` — 1728 年刊本分上下两册，包含脉诊和医学图式。转录者把文字定位到 69 幅原图，另标存疑字和作者名异文。AI 辅助转录尚未完成全文人工校订，原图请查馆藏。 [[DOI](https://doi.org/10.5281/zenodo.25432088)] [[原书目录](https://kokusho.nijl.ac.jp/biblio/300055451)] [[馆藏](https://alc.chiba-u.jp/c-arc/koisho/)]
- **HerbPairIAM** · `文件可见` · `CC BY 4.0` · `列出 9 个文件` — 汉方复方药物不良反应信号的成分归因数据与模型产物，Zenodo 记录含 HerbPairIAM zip 及 README。 [[数据集](https://zenodo.org/records/19326537)] [[版本 DOI](https://doi.org/10.5281/zenodo.20821998)]
- **健康成人韩医诊察数据集** · `向作者申请` — 论文介绍健康成人的韩医诊察指标与多年采集过程。作者说明因涉及隐私，数据不公开，研究者需联系通讯作者申请。 [[论文](https://doi.org/10.3390/healthcare12090918)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11083928/)]
- **VietMedKG** · `文件可见` — 越南传统医学知识图谱与任务基准。项目列出数据目录，已补上预印本和 ACM 正式论文，引用时可区分发表版本。 [[数据集](https://github.com/HySonLab/VietMedKG)] [[正式发表](https://doi.org/10.1145/3744740)] [[预印本](https://doi.org/10.1101/2024.08.07.606195)]
- **Polyglot Asian Medicine Knowledge Graph** · `可在线查阅` — 多语亚洲医药知识图谱可以按药名检索。项目页说明了对应的系统论文，未核到可再分发的完整图谱文件。 [[数据](https://kgraph.sg/polyglot/)] [[论文](https://doi.org/10.1007/978-981-99-8088-8_1)]
- **庆应义塾大学富士川文库古医书** · `逐件核权` — 庆应义塾大学公开富士川文库中的 997 册图像，目录可查书名、年代、版本和索书号。与京都大学分藏部分可用 IIIF 对读，两校图像的使用条件分别核查。 [[网站](https://dcollections.lib.keio.ac.jp/ja/koisho)] [[分藏说明](https://dcollections.lib.keio.ac.jp/en/koisho/explanation)]
- **京都大学富士川文库数字古医书** · `逐件核权` — 京都大学富士川文库收有和汉医书。与庆应藏本对读时要记录馆名、书名、卷次和图像编号。京都馆方按收藏单位规定用图条件，部分图像需注明馆藏、网页链接和改动情况。 [[网站](https://rmda.kulib.kyoto-u.ac.jp/collection/fujikawa)] [[条款](https://rmda.kulib.kyoto-u.ac.jp/reuse)]
- **KampoDB** · `公开入口` — KampoDB 列出 298 首汉方、180 种生药和 3,002 个天然化合物。查询关联时应区分已有文献记录与计算预测。CC BY-SA 4.0 仅适用于该库原创数据。 [[网站](https://wakanmoview.inm.u-toyama.ac.jp/kampo/)] [[关于](https://wakanmoview.inm.u-toyama.ac.jp/kampo/about/)] [[DOI](https://doi.org/10.1038/s41598-018-29516-1)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/30046160/)] [[许可](https://wakanmoview.inm.u-toyama.ac.jp/kampo/about/#copyright)]
- **韩医药素材银行药材目录 (KMMB)** · `公开入口` — 韩国韩医药振兴院的材料目录列出 691 条药材记录，支持按名称和索引检索，可查看异名、学名与基原植物。复制发布或向第三方提供资料前应核对机构许可。 [[药材目录](https://kminfra.nikom.or.kr/kmmb/module/herbs/index.do?menu_idx=11)] [[条款](https://kminfra.nikom.or.kr/nikom/html.do?menu_idx=111)]
- **韩医古典数据库 Mediclassics 检索指南** · `在线阅读` — 可对照韩医典籍汉字原文、韩译和校勘注。2026 年 6 月的数据库条款限定个人非商业浏览，研究采集、批量使用、再发布和 AI 用途须先获书面批准。 [[指南](https://info.mediclassics.kr/document/guide/mediclassics-guide)] [[条款](https://info.mediclassics.kr/document/guide/license)] [[机构](https://kiom.re.kr/board.es?bid=0002&mid=a10205000000)]
- **KMCRIC** · `公开入口` — 庆熙大学 KMCRIC 将循证韩医文献、药物相互作用和标准经穴分开检索。循证库介绍列出 2010 年起的系统综述、随机对照试验和机制研究。批量获取权限待核。 [[数据中心](https://www.kmcric.com/database/data_main)] [[中心介绍](https://www.kmcric.com/about/head_of_centre)] [[条款](https://www.kmcric.com/etc/agreement)]
- **药用植物综合信息数据库 (MPDB)** · `公开入口` — 日本药用植物综合图鉴，提供植物、生药和成分等信息的检索入口。可区分常规图鉴记录与馆方另列的代表性生药测量资料。 [[网站](https://mpdb.nibn.go.jp/)] [[汉方列表](https://mpdb.nibn.go.jp/mpdb-bin/list_data.cgi?category=syohou&lang=)] [[药局方生药](https://mpdb.nibn.go.jp/mpdb-bin/list_data.cgi?category=jplist&lang=ja)]
- **TradMPD**（官网已挂） — 富山大学和汉医药学综合研究所的传统医药数据库。文部科学省区域创新集群计划在2008–2012年资助。库里有生药基原、性味归经、汉方组成、适应和文献，处方文献一万余篇。和汉药实验文库含近80个化合物，以及80种生药热水提取物和80个汉方提取物的化学与生物测定，2024年起提供生物测定下载。数据库站点这次返回 503，研究所门户仍列出这个地址。 [[网站](https://dentomed.toyama-wakan.net/en/)] [[说明](https://dentomed.toyama-wakan.net/index_en)]
- **KNApSAcK KAMPO 汉方处方与生药库** · `文件可见` — 日本生命科学数据库档案列出 1,581 种汉方与 278 种生药的关系。引用数据请选择档案 DOI。馆方标注日本版 CC BY-SA 2.1，使用时须保留指定署名。 [[数据集](https://dbarchive.biosciencedbc.jp/data/knapsack-kampo/)] [[DOI](https://doi.org/10.1093/pcp/pcr165)] [[数据 DOI](https://doi.org/10.18908/lsdba.nbdc01343-000)] [[说明](https://dbarchive.biosciencedbc.jp/jp/knapsack-kampo/desc.html)] [[下载](https://dbarchive.biosciencedbc.jp/jp/knapsack-kampo/download.html)] [[条款](https://dbarchive.biosciencedbc.jp/jp/knapsack-kampo/lic.html)]
- **东邦大学额田文库数字古医书** · `逐件核权` — 日本东邦大学额田文库将 43 种、275 册医学书数字化，可查看《本草纲目》《灵枢》等书影。比较不同版本时建议记录卷册和图号，复制图像的条件须向馆方核实。 [[网站](https://www.toho-u.ac.jp/archives/nukada_bunko/index.html)]
- **OASIS 韩国传统医学信息门户** — 韩国韩医学研究院的传统医学文献与资源门户。2007年6月以韩医论文检索系统上线，2009年7月改版为传统医学信息门户，可检索韩医论文与本草资料 [[网站](https://oasis.kiom.re.kr/)]
- **KTKP Traditional Medicine** — 韩国知识产权部的传统知识门户中的韩医部分。英文介绍写明数据库于2005–2007年以韩国传统医学文献编成，2007年12月开始检索服务。介绍页当前结构计数为药材5500、处方7103、病证12500，并关联功效、主治、方药和专利分类号。 [[介绍](https://koreantk.com/ktkp2014/about/introduction.page)] [[药材](https://koreantk.com/ktkp2014/medicine/list-by-act-part.page)] [[处方](https://koreantk.com/ktkp2014/prescription/list-by-index.page)] [[病证](https://koreantk.com/ktkp2014/disease/list-by-index.page)]
- **EKAT** · `在线阅读` — 日本东洋医学会整理汉方随机对照试验和荟萃分析。结构化摘要通常一项试验一页，可查研究设计、结局、安全性记录及摘录者评论。收录范围有制剂和年代限制。 [[网站](https://www.jsom.or.jp/ebm/ekat/)]
- **ETHMEDmmm**（官网已挂） · `公开入口` — 富山大学民族药物资料馆按药材种类和标本件数分别统计。和汉药栏有 461 种、8,942 件，另列泰药、尤纳尼等分库。使用标本图像要向馆方申请，改变用途须再次申请。 [[网站](https://ethmed.toyama-wakan.net/)] [[条款](https://www.inm.u-toyama.ac.jp/mmmw/permission.html)]

<a name="catalog-topic-6"></a>

## 原始书籍 / 预训练语料

- **中医药古籍 OCR · 10 份样本，9 个书名** · `仅样本或子集` — 10 份样本涉及 9 个书名，包括《保命集》《敖氏伤寒金镜录》。其中《白喉条辨》有两个来源编号。每份均列出影印文件、OCR 文本和分卷表，可核对识别差错。 [[数据集](https://huggingface.co/datasets/SHPDRG/zhongyi-ancient-books-sample-10)]
- **ShizhenGPT 语料的第三方检索索引** · `文件可见` — 第三方将已有语料整理为全文、向量和图像检索索引，附处理说明。引用时应同时标明原始语料及加工版本。 [[数据集](https://huggingface.co/datasets/wulezhi/tcm-kb-shizhengpt)]
- **xsw22/Traditional-Chinese-Medicine-Dataset-Pretrain** · `文件可见` — 面向大语言模型预训练的中医药中文语料数据集，发布于 Hugging Face（2026年6月）。 [[数据集](https://huggingface.co/datasets/xsw22/Traditional-Chinese-Medicine-Dataset-Pretrain)]
- **越南语中医药继续预训练文本 · 仓库题录** · `核对发布页` — 发布页按越南语中医药继续预训练命名，只有文本字段。训练集 1,549 条，测试集 82 条。原始出处、语言比例和许可仍缺说明，未核验文本质量。 [[数据集](https://huggingface.co/datasets/Maverfrick/Continued-Pretraining-Vietnamese-TCM)]
- **数字中医校书郎（CMETA）** · `需登录` — 平台支持把《伤寒论》《金匮要略》等底本影像与文字并排校读，可选择保留页界或转换异体字。界面要求使用 Google 登录，导出权限与每种底本的使用范围仍需核对。 [[网站](https://cmeta.lctseng.csie.org/)]
- **中国哲学书电子化计划·黄帝内经** · `在线阅读` — 既有资源补录（首发年份未确认）。黄帝内经章节化全文与相关底本入口，可定位素问篇章并关联影印馆藏。页面英文译文标注AI及用户来源，不能作为专家审定英译金标准；本轮未核验批量导出许可。 [[网站](https://ctext.org/huangdi-neijing)]
- **中华古籍智慧化服务平台** · `公开入口` — 既有资源补录（首发年份未确认）。国家图书馆牵头的综合古籍平台，提供全文、版本与知识检索，并列出OCR、句读和版本比对工具。可作为医家类文献补充来源；全库规模不等于中医古籍规模，未验证批量文本导出。 [[网站](https://guji.nlc.cn/)]
- **中医药智慧数字图书馆** · `可查目录` — 从中国中医科学院图书馆的书目入口可分别查民国图书、古籍影印本、民族医药书和期刊。网站设有登录入口，是否能阅读某本书的全文需逐本核对。 [[网站](https://tsg.cintcm.cn/)]
- **上海中医药大学馆藏古籍库** · `校园访问` — 上海中医药大学图书馆介绍的馆藏古籍库提供善本高清影像，部分扫描分辨率超过 600 DPI。需按校方要求通过校园网或 VPN 访问，引用影像还要核对馆方条件。 [[说明](https://lib.shutcm.edu.cn/Home/dbdetails/0eb195a0-b9ca-4248-ae41-c356a772cd96)]
- **tc_medical_base** · `需确认访问条件` — 五部中医典籍的条文级语料共 3569 条，并带有 sentence-BERT 向量，书目为宋本伤寒论、桂林古本伤寒杂病论、金匮玉函经、金匮要略方论和傅青主女科。 [[数据集](https://huggingface.co/datasets/huckiyang/tc_medical_base)]
- **中医经典全文语料（内经/伤寒/金匮/温病等 115 部）** · `机构或授权` — 主库 v1 收录 115 部中医典籍，提供 Parquet 文件。另附同一发布者的十个分类样本入口，每个页面只提供三部作品的样本，完整版需另行授权。 [[数据集](https://huggingface.co/datasets/wangekxy/classical-tcm-canon)] [[方书](https://huggingface.co/datasets/wangekxy/tcm-formulary)] [[医案](https://huggingface.co/datasets/wangekxy/tcm-case-records)] [[本草](https://huggingface.co/datasets/wangekxy/tcm-materia-medica)] [[针灸](https://huggingface.co/datasets/wangekxy/tcm-acupuncture-classics)] [[医集](https://huggingface.co/datasets/wangekxy/tcm-collected-works)] [[诊断](https://huggingface.co/datasets/wangekxy/tcm-diagnostics)] [[妇儿](https://huggingface.co/datasets/wangekxy/tcm-gynecology-pediatrics)] [[工具书](https://huggingface.co/datasets/wangekxy/tcm-reference-compendia)] [[养生](https://huggingface.co/datasets/wangekxy/tcm-health-cultivation)] [[外科](https://huggingface.co/datasets/wangekxy/tcm-external-surgical)]
- **Tao-Shanghan-Corpus** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 可下载的《伤寒论》文献语料，把条文、注文和异文分开。2026 年 8 月 11 日发布的 1.0 版有条文记录 681 条，其中正条文 398 条，对齐的历史注文 2958 条，异文 616 条。许可是 CC BY 4.0。 [[DOI](https://doi.org/10.5281/zenodo.21889089)] [[数据](https://zenodo.org/records/21889089)]
- **TCM Ancient-to-Modern Open Metadata** · `说明与示例` — 古文今译受控语料的公开元数据伴随集：9,610条索引、固定切分、版本登记与哈希，以及10条独立编写的示例译文。实验古文、现代参考译文和教师推理轨迹不公开；不能将元数据当成9,610对可训练平行文本。 [[数据集](https://huggingface.co/datasets/xs12345/TCM-Ancient-Modern-Open)] [[代码](https://github.com/xiesi1234/R1-TCM-Translator)]
- **中医典籍与教材文本 · 21 份 Markdown** · `核对发布页` — 含《伤寒论》《千金翼方》等古籍及近现代教材。可据目录定位篇名，引用前需核对版本。资料页仅说明供学习研究使用，未核实逐部作品的权利。 [[数据集](https://huggingface.co/datasets/wobure/zhongyi-books)]
- **ShizhenGPT 中医预训练语料（论文报告共 15B+ tokens：Stage1 文本 11.92B 含 6.3B 中医语料，Stage2 多模态正文 3.8B、附录 3.84B）** · `文件可见` — ShizhenGPT 中医预训练语料（论文报告共 15B+ tokens：Stage1 文本 11.92B 含 6.3B 中医语料，Stage2 多模态正文写 3.8B tokens，附录写 3.84B tokens） [[数据集](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT)] [[第三方教材子集](https://huggingface.co/datasets/A1C/TCM_Book_Corpus)]
- **ChiMed 2.0 中文医疗预训练数据集（覆盖中医语料）** [[论文](https://arxiv.org/abs/2507.15275)]
- **BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine** · `文件可见` — 北京智源人工智能研究院（BAAI）IndustryCorpus2 行业语料库中的中医药专题子集（2024年9月发布），适用于中医药大模型预训练与领域适应。 [[数据集](https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine)]
- **国医典藏（中国中医古籍数字资源库）** — 中国中医科学院中医药信息研究所/图书馆的中医古籍图文库，现行入口为第4版站点。公开介绍收录先秦至清末民国医药典籍，可见口径为2500余种至3000余种，支持基本、高级和后控检索以及图文对照。校园网或注册查阅，不是公开批量下载。 [[网站](https://gydc-v4.cintcm.cn/)]
- **中医药慢性咳嗽研究摘要语料** · `公开记录` — 语料来自论文摘要，用于主题建模。分析时统计的是文献中的主题和词语，不能据此推算患者人数。 [[DOI](https://doi.org/10.57760/sciencedb.j00133.00391)] [[发布页](https://www.scidb.cn/detail?dataSetId=ec1b16a2e48a4273af9b056e23ecce15)]
- **高质量中医预训练数据集（医案/典籍/百科等）** · `文件可见` — 非网络来源高质量中医预训练数据集（约 1GB），含临床案例、名家典籍、医学百科等，99% 简体中文 [[数据集](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain)]
- **国家中医药古籍数字图书馆** — 中国中医科学院中医药信息研究所自2022年起建设的古籍与传统知识发布门户，设古典医籍、民国文献、版本目录等分馆，并链出国医典藏等阅读系统。门户页可打开；读全文需进入分馆，不是公开批量下载。 [[网站](http://www.cintcm.com/)]
- **700 项中医药古籍文本** · `文件可见` — 按序号列出近 700 项中医药古籍文本，可从文件名查书名。各文本的底本和校勘情况需另核，不宜直接当作权威版本引用。 [[数据集](https://github.com/xiaopangxia/TCM-Ancient-Books)]
- **中医笈成** · `公开下载` — 可按医经、方书和医案等分类检索并追溯版本。项目对公有领域古籍所做的编排、标点和附注采用 CC0，自撰介绍等用 CC BY 4.0。图片和个别资料须另查。 [[网站](https://jicheng.tw/tcm/book/)] [[下载](https://jicheng.tw/tcm/download.html)] [[许可](https://jicheng.tw/tcm/copyright.html)]
- **中华医典（商业电子丛书，第6版为网页版）** — 商业电子丛书《中华医典》的现行销售站（飞熊科技）。站点写明收录古籍1156部、约4.5亿字，2000年获得国家电子出版物提名奖，裘沛然编审并题名。第6版是网页版，购买注册后使用，不是公开下载。 [[网站](https://www.zhyd1999.com/)]

<a name="catalog-topic-7"></a>

## 评测基准

- **CMed-Eval 中文医学综合评测** · `项目目录` — 中文综合医学评测，含 15 类任务、19 个子数据集。项目列出评测代码，题目涉及知识抽取、临床知识运用与医学伦理。未核实完整题库的获取条件。 [[论文](https://arxiv.org/abs/2612.16947)] [[PDF](https://arxiv.org/pdf/2612.16947.pdf)] [[代码](https://github.com/zhaozhao436/CMed-Eval)]
- **TCM-EviSelect: Evidence Selection Labels for Chinese Traditional Medicine Question Answering** · `仅开放标注` · `CC BY 4.0` · `列出 1 个文件` — 面向中医问答的证据选择标注，训练集 26,432 对，开发集 4,978 对。公开包保留编号和标签，未附原文和逐题测试标签，需另行取得并对齐来源文本。 [[Zenodo](https://zenodo.org/records/24035358)] [[概念DOI](https://doi.org/10.5281/zenodo.24035357)] [[版本DOI](https://doi.org/10.5281/zenodo.24035358)]
- **SQRCD 方剂区分与反事实评测资料** · `核对发布页` — 第 4 版提供评测代码、配置、派生结果和去标识的标注一致性资料。受限的第三方原始库和评审工作表不在包内，代码与数据许可需分开查。 [[数据集](https://zenodo.org/records/22103254)] [[DOI](https://doi.org/10.5281/zenodo.22103254)]
- **80 个中医术语的英译选择与模型回答** · `公开记录` · `列出 1 个文件` — 同一个术语有几种英译时，模型会选哪种、怎么解释，切换到标准编写场景后会不会改选？附表逐项列出候选词与三轮输出，便于复查。 [[DOI](https://doi.org/10.5281/zenodo.21783713)] [[论文](https://doi.org/10.1075/term.00097.yu)]
- **TCM-RobustSDT** · `文件可见` · `CC BY 4.0` · `列出 137 个文件` — 分别评估单次就诊和连续病历中的中医临床推理。项目给出 8 项单次就诊指标和 6 项连续病历指标，并公布自动评分模型及使用说明。 [[数据集](https://doi.org/10.6084/m9.figshare.33054974)] [[项目](https://github.com/DYJG-research/TCM-RobustSDT)] [[评分模型](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.33054974.v2)]
- **病机思维链证候识别数据** · `访问受限` — 比较病机推理与证候标注的数据，包含结构化病案、参考标签和模型预测。登记页公开，数据访问受限。 [[数据集](https://doi.org/10.57760/sciencedb.35044)]
- **中药功效术语切分与概念匹配评估** · `文件可见` · `CC BY 4.0` · `MIT` · `列出 1 个文件` — 同一批 180 对表达按不同粒度切分，比较概念映射结果。可查字符偏移、图谱节点与复现脚本，评估表不含原文。表格和脚本分别使用 CC BY 4.0 和 MIT。 [[DOI](https://doi.org/10.5281/zenodo.25221188)] [[发布页](https://zenodo.org/records/25221188)] [[各版记录](https://doi.org/10.5281/zenodo.25221187)]
- **Zhiyu’an 中药处方风险筛查教学评测** · `公开记录` — 69 道题用于开发，96 道内部评测题和 76 道外部评测题用于计分。发布物含标签、模型预测和复核脚本，不含第三方题干。作者保留所有权利，仅供查验。 [[DOI](https://doi.org/10.5281/zenodo.25556646)]
- **WHO TCM Terminology LLM Evaluation Set** · `文件可见` · `CC BY 4.0` · `列出 2 个文件` — 用于评估大模型充当中医术语评价者的数据，DataCite 说明含 376 条来自 2022 年 WHO 中医国际标准术语的术语对照。 [[数据集](https://zenodo.org/records/21852353)] [[版本 DOI](https://doi.org/10.5281/zenodo.21852354)]
- **TongueBench** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 数据存档提供 2,694 张经过质量检查的舌照和文件级元数据。模型比较、提示策略和评分规则见关联论文，不能据此假定所有实验标注均附在压缩包中。 [[DOI](https://doi.org/10.3389/frai.2026.1943004)] [[代码](https://github.com/mengyiha/TongueBench-Open)] [[数据集](https://zenodo.org/records/20701288)] [[版本 DOI](https://doi.org/10.5281/zenodo.20701289)]
- **三位医师标注的 1,194 张多标签舌像** · `公开记录` — 资料包括舌色、舌形、裂纹、齿痕、苔色和苔厚六类标注及问卷信息，另有标注一致性评价。2023 年首次登记，2026 年更新至 V4。登记许可为 CC BY-NC-ND 4.0。 [[DOI](https://doi.org/10.57760/sciencedb.11000)] [[发布页](https://www.scidb.cn/detail?dataSetId=8417299de5ef4f3db5ec62e01a969d54)]
- **TCWMSDT：面向脾胃病中西医辨证论治任务的大模型多维度评测框架** · `文件可见` — 围绕脾胃病辨证论治的中西医结合评测。目录把任务数据、考试资料、提示词和评测程序分列，复现实验时应注明使用的任务和评分口径。 [[GitHub](https://github.com/DYJG-research/TCWMSDT)]
- **TCMTheoryEval 六经辨证评测** · `公开记录` — 面向大模型的六经辨证任务。1.0.0 版列出训练、验证、测试三组文件和编号对照表。登记页未提供样本量及划分方法，引用时需再核对。 [[DOI](https://doi.org/10.5281/zenodo.22660878)]
- **TCMProof 智能体推理评测与运行记录** · `公开记录` — 公开部分包含 120 组测试问题和 4 套系统的 480 条运行轨迹，记录智能体查询了什么、调用了哪些工具。题目由研究者构造，完整题库未公开。数据与文档采用 CC BY 4.0，代码为 MIT。 [[DOI](https://doi.org/10.5281/zenodo.23729476)]
- **TCMPHal 中药学问答幻觉检测数据集** · `文件可见` — 中药学问答中的幻觉检测集，项目说明为一万组带标注问答。目录列出数据压缩包和检测脚本，可对照直接回答、提供知识与引入检索结果三种条件。 [[论文](https://aclanthology.org/2026.lrec-1.552/)] [[数据与代码](https://github.com/hanninaa/TCMP)] [[会议](https://lrec.elra.info/lrec2026-main-552)]
- **从病机到处方的真实病历推理基准** · `文件可见` · `CC BY-NC 4.0` · `列出 1 个文件` — 项目公开 2,000 份测试输入。每份回答分七部分，须用同一种语言提交全部结果。参考答案未公开，由项目组统一评分。数据集标注限非商业研究。 [[论文](https://arxiv.org/abs/2610.04215)] [[数据集](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/tree/a9861606e41ccb03a1f2f485452016db9fec2253/data)] [[版本说明](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md)] [[代码](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/tree/a9861606e41ccb03a1f2f485452016db9fec2253/code)] [[申请表](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/tree/a9861606e41ccb03a1f2f485452016db9fec2253/form)] [[许可](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/LICENSE)]
- **TCMAcuEval 针灸与中医多题型评测** · `文件可见` · `CC BY 4.0` · `列出 15 个文件` — 作者将多种题型放在同一个针灸与中医评测集中，并说明题目经过专家核对。数据集名称中的 0.9.1 与 Figshare 发布版 v3 指代不同。 [[版本 DOI](https://doi.org/10.6084/m9.figshare.32616153.v3)]
- **TCM-LCR 中医知识、摘要与连贯推理评测** · `文件可见` · `CC BY 4.0` · `列出 5 个文件` — 包含知识考查、摘要生成、连贯推理和处方调整四类任务。作者说明标注分三个阶段完成，发布页列出五个 JSON 文件。 [[版本 DOI](https://doi.org/10.6084/m9.figshare.33196971.v1)]
- **TCM-DiagCommit** · `文件可见` — 从 1,834 个源病例生成 23,842 条任务记录，分三次提供线索。衍生任务标为 CC BY 4.0，代码为 MIT，原始 TCM-SD 另标 CC BY-NC-SA 4.0。复用前需核对各部分授权。 [[论文](https://arxiv.org/abs/2610.37243)] [[代码](https://github.com/Ethan-ai637/TCM-DiagCommit)] [[数据集](https://github.com/Ethan-ai637/TCM-DiagCommit/tree/main/data)] [[任务许可](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/LICENSE-DATA.md)] [[源数据说明](https://github.com/Borororo/ZY-BERT)]
- **TCM-BEST4SDT 辨证论治及知识、伦理与安全评测** · `文件可见` · `CC BY 4.0` · `列出 25 个文件` — 基准含 600 条样本。Figshare 第 8 版共列 25 个文件，含数据、评测脚本和插图。数据存档标注 CC BY 4.0，代码仓库另列 Apache-2.0。 [[数据集](https://github.com/DYJG-research/TCM-BEST4SDT)] [[论文](https://arxiv.org/abs/2512.02816)] [[正式发表](https://doi.org/10.1038/s41597-026-07587-4)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.30615956.v8)]
- **TCM-AQA61 / CME-AQA 针灸推拿动作质量评估** · `公开下载` · `CC BY-NC 4.0` — 在模拟训练平台用第一和第三人称同步拍摄针灸与推拿操作，附两名专业人员的评估。可在杜伦大学查数据，视频与标注限非商业用途。 [[论文](https://arxiv.org/abs/2606.28104)] [[DOI](https://doi.org/10.1109/TNSRE.2026.3705649)] [[代码](https://github.com/FrancisXZhang/cme-aqa)] [[数据](https://researchdata.durham.ac.uk/collections/r1jm214p229)] [[数据许可](https://github.com/FrancisXZhang/cme-aqa/blob/47f4015a5cecbb881d0fc5b5e34eca7f075eb45c/LICENSE.md)]
- **TCM-3CEval 核心知识·经典理解·临床决策三轴评测** · `访问受限` — 正式论文列出 450 个项目，涵盖基础知识、经典理解和临床决策。可在 MedBench 查评测入口。获取数据需联系平台团队或通讯作者，处理与计分脚本可另行申请。 [[论文](https://arxiv.org/abs/2503.07041)] [[正式发表](https://doi.org/10.1038/s43856-026-01631-5)] [[获取说明](https://pmc.ncbi.nlm.nih.gov/articles/PMC13392112/)] [[评测](https://medbench.opencompass.org.cn/track)] [[团队说明](https://www.shutcm.edu.cn/2026/0519/c6665a173384/page.htm)]
- **TCM Term Prompt-Language Responses** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 18 个中医术语在 6 个通用模型、中英马来三种提示语言、各 3 次运行下生成的 972 条模型回答，并附 WHO 2007 与 2022 术语参照。 [[数据集](https://zenodo.org/records/22208549)] [[版本 DOI](https://doi.org/10.5281/zenodo.22208550)]
- **六个模型的中医术语译法比较** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 比较 2007 和 2022 年两版 WHO 术语表中英译不同的 80 个中医术语。六个模型在六段中文语境中分别进行三轮翻译，可核查同一模型前后是否一致。 [[版本 DOI](https://doi.org/10.5281/zenodo.22209064)]
- **MTCMB 中医多任务评测基准（知识/推理/安全）** · `核对发布页` — 中医多任务评测基准，12 个数据集、7,100 个样本，覆盖知识、推理、方剂与安全任务（Scientific Data 2026）。 [[数据集](https://github.com/Wayyuanyuan/MTCMB)] [[论文](https://arxiv.org/abs/2506.01252)] [[正式发表](https://doi.org/10.1038/s41597-026-07967-w)] [[数据存档](https://zenodo.org/records/20465629)]
- **LingLanMedBench 多任务中医评测基准** · `文件可见` — LingLanMedBench（原 LingLanMiDian）：5 大域、13 个子任务，共 25,620 条专家核验样本；每个子任务从完整集内选取 400 条构成 Hard 子集。 [[数据集](https://github.com/TCMAI-BJTU/LingLan)] [[论文](https://arxiv.org/abs/2602.01779v2)] [[Hugging Face](https://huggingface.co/datasets/TCMLLM/LingLan)]
- **中医处方推荐评测的分组与数据泄漏核查** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 发布者提供分组清单、按组划分的训练测试资料及评测文件。适合检查原始样本和增强样本是否跨组重复。病例使用需另核授权和脱敏范围。 [[版本 DOI](https://doi.org/10.5281/zenodo.20625612)]
- **FreqYOLO 舌苔目标检测代码与图像资料** · `核对发布页` — 研究用轻量化 YOLO12 分析舌苔图像。这里并列 Figshare 第 1 版与 Zenodo 同名记录。DataCite 标注 CC BY 4.0，Figshare 许可栏为空，请分别核实代码和图像的使用条件。 [[DOI](https://doi.org/10.6084/m9.figshare.35236300)] [[Zenodo 同名记录](https://doi.org/10.5281/zenodo.24741444)] [[Figshare v1](https://doi.org/10.6084/m9.figshare.35236300.v1)]
- **针灸与溃疡性结肠炎咨询的五模型评分资料** · `公开记录` — 资料把 33 道标准化问题、五个模型的 165 条回答和两位评价者的评分对应起来，另附评分细则和统计脚本。适合研究同一回答在不同评分者之间的差异。 [[DOI](https://doi.org/10.57760/sciencedb.014xy)] [[发布页](https://www.scidb.cn/detail?dataSetId=b6ea61266b634cc0b17e16d4cc4d8841)]
- **Lynricsy/TraditionalChineseMedicine-Benchmark** · `说明与示例` — 中医药评测项目。当前文件列表只有说明或演示材料，没有可核实的完整评测集。 [[数据集](https://huggingface.co/datasets/Lynricsy/TraditionalChineseMedicine-Benchmark)]
- **TongueProjectTCM Color Classification** · `文件可见` — TongueProjectTCM 舌图像颜色分类数据，数据卡列出图像和整数标签，训练集 807 条、验证集 121 条。 [[数据集](https://huggingface.co/datasets/TongueProjectTCM/color-classification-opensource)]
- **TongueDx 远程舌诊多标签数据集** · `需确认访问条件` — 4,650 人的 5,109 张舌照，标注八种属性。访问需填表申请，限非商业学术研究。用它训练模型时，发布方要求输出附实验性质提示。 [[数据集](https://github.com/tonguedx/tonguedx)] [[论文](https://arxiv.org/abs/2501.03053)]
- **TongueAtlas-4K** · `访问受限` · `CC BY 4.0` — 项目介绍列出 4,000 张舌照及 22 类舌象标注。Zenodo 当前将文件设为受限，许可标签本身不能用来判断是否能下载。 [[数据集](https://zenodo.org/records/17557646)] [[版本 DOI](https://doi.org/10.5281/zenodo.17557646)]
- **TCMEval-SDT 辨证思维评测（专家标注病案）** · `文件可见` · `CC BY 4.0` · `列出 8 个文件` — TCMEval-SDT 含 300 份辨证案例。论文引用 Figshare 第 4 版，当前第 5 版列出 8 个文件。复现实验要先确认所用题目、答案和脚本版本。 [[DOI](https://doi.org/10.1038/s41597-025-04772-9)] [[论文](https://www.nature.com/articles/s41597-025-04772-9)] [[代码](https://github.com/zhuyan166/TCMEval)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.27184596.v5)] [[早期版本 DOI](https://doi.org/10.6084/m9.figshare.27184596.v4)]
- **中药处方审核评测基准** · `文件可见` · `CC BY 4.0` · `列出 6 个文件` — 328道处方规范性与合理性选择题，面向中药处方安全审核评测 [[论文](https://doi.org/10.1038/s41597-025-06387-6)] [[数据](https://doi.org/10.6084/m9.figshare.29651261.v3)] [[代码](https://github.com/zhuyan166/TCMEval/tree/main/evaluation/TCMEval-PA)]
- **TCM-Vision-Benchmark 中医视觉评测（药材识别/望诊等，约 7k 题）** · `文件可见` [[数据集](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark)] [[aunaun 镜像](https://huggingface.co/datasets/aunaun/TCM-Vision)]
- **标准化舌象病理标注数据集** · `核对发布页` — 共 6,719 张舌照，训练、验证和测试分别为 5,594、572、553 张。两个项目介绍都写 21 类，实际清单各列 20 个名称，编号 0–19。最后两项 xinfeiao 与 xinfeitu 的顺序相反，复用前先核对标注映射。期刊说明标注可免费用于学术研究。 [[论文](https://arxiv.org/abs/2507.18288)] [[数据](https://doi.org/10.5061/dryad.1c59zw48r)] [[代码](https://github.com/btbuIntelliSense/Intelligent-tongue-diagnosis-detection-dataset)] [[期刊论文](https://doi.org/10.62762/bish.2026.303296)] [[期刊配套项目](https://github.com/m28805746-max/Intelligent-tongue-diagnosis-detection-dataset)]
- **中医辨证辨病与处方推荐评测数据** · `访问受限` — 1,500 份脱敏病历分为训练 800、验证 200、测试 500。主办方要求提交保密承诺书，供非营利科研使用。按比赛说明，验证集不带标签，测试集不公开。赛后能否申请仍需确认。 [[申请说明](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)] [[任务论文](https://aclanthology.org/2025.ccl-2.45/)] [[评测代码](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation)]
- **TCM-Ladder 中医多模态问答评测基准 (NeurIPS 2025)** · `文件可见` — 中医多模态问答基准，含 52,169 个问答对，并包含图像、音频和视频数据（NeurIPS 2025）。 [[数据集](https://github.com/orangeshushu/TCM-Ladder)] [[HF](https://huggingface.co/datasets/timzzyus/TCM-Ladder)] [[榜单](https://tcmladder.com)] [[论文](https://arxiv.org/abs/2505.24063)] [[正式发表](https://proceedings.neurips.cc/paper_files/paper/2025/file/cbdd26a4490f5a8dad0d732508714029-Paper-Datasets_and_Benchmarks_Track.pdf)] [[Xuqiang2026 镜像](https://huggingface.co/datasets/Xuqiang2026/TCM-Ladder)]
- **TCM-Eval 动态可扩展中医评测基准** · `公开入口` — 第二版论文列出 6,099 道选择题，表 4 按年份和人工命题分组。复核时可比较各组，特别留意新增考题的表现。项目页提供榜单，未核实整套题目下载。与 WISE 2025 同名研究分开著录。 [[论文](https://arxiv.org/abs/2511.07148)] [[平台](https://tcmeval.bamaidical.com)] [[arXiv v2](https://arxiv.org/html/2511.07148v2)] [[TCM-PQ-Exam](https://tcmeval.bamaidical.com/leaderboard)]
- **TCM-5CEval 五维中医深度评测** · `访问受限` — 从 30 门课程选出 2,260 道题，分为基础知识 270 道、经典理解 628 道、临床决策 534 道、中药与方剂 485 道、非药物疗法 343 道。论文建议向 MedBench 团队或通讯作者申请。 [[论文](https://arxiv.org/abs/2511.13169)] [[获取说明](https://arxiv.org/html/2511.13169v1)] [[评测](https://medbench.opencompass.org.cn/home)]
- **SYD_NK 内科证候测试集** · `文件可见` — 366 条中医内科证候测试样本，每条是证候名加一段第一人称症状叙述。作者说明材料来自《中医内科学》，由中医学生校对，用于证候辨证。Apache-2.0。 [[数据集](https://huggingface.co/datasets/XiaoEnn/Syndrome_Differentiation_NK_test)]
- **MetaAcuPoint** · `文件受限` · `CC BY 4.0` — MetaAcuPoint 用虚拟人生成手部图像和标注，供穴位定位研究。Zenodo 能查题录，文件访问受限。页面上的许可标记不代表可以直接下载。 [[论文](https://doi.org/10.3390/healthcare13233093)] [[版本 DOI](https://doi.org/10.5281/zenodo.17713204)]
- **Chinese Drug Name Overreliance Set** · `文件可见` — 论文 Do "New Snow Tablets" Contain Snow? 的实验数据，用于检验大模型是否凭名称判断中药成分，卡内链接 arXiv:2504.03786。 [[数据集](https://huggingface.co/datasets/med-llm/tcm-llm-overrely-on-names)]
- **AcuSim** · `核对发布页` · `CC0 1.0` — 以合成图像和对应位置标注研究头颈部穴位定位。原论文和 Dryad 数据入口分列，合成图像表现与真实人像上的验证需分开看。 [[论文](https://doi.org/10.1038/s41597-025-04934-9)] [[Dryad](https://doi.org/10.5061/dryad.zs7h44jkz)]
- **AVDD-TCMI 面诊与音视频研究数据说明** · `需核对同意和使用范围` — 项目说明列出 1,230 份样本，医院组 282 份、学生组 948 份，未预先划定训练集和测试集。涉及未成年人和敏感健康信息，使用前需另核实伦理审查、同意范围和数据保护要求。 [[项目](https://github.com/Mar-rill3/AVDD-TCMI-dataset)] [[代码](https://github.com/Mar-rill3/AVDD-TCMI)] [[论文](https://doi.org/10.1016/j.eswa.2026.132655)]
- **舌象图像与三项特征标注 · 七种处理版本** · `需核对同意和使用范围` — 基础版分为 746 条训练、214 条验证、106 条测试。分割版为 619、181、94 条。另有增强、裁剪和未划分版本。标签向量长度为 3，未证实标签顺序、患者去重或授权范围。 [[384](https://huggingface.co/datasets/e1010101/tongue-images-384)] [[分割](https://huggingface.co/datasets/e1010101/tongue-images-384-segmented)] [[分割与增强](https://huggingface.co/datasets/e1010101/tongue-images-384-segmented-augmented)] [[增强](https://huggingface.co/datasets/e1010101/tongue-images-384-augmented)] [[未划分](https://huggingface.co/datasets/e1010101/tongue-images-nosplit)] [[未划分与分割](https://huggingface.co/datasets/e1010101/tongue-images-nosplit-segmented)] [[未划分与裁剪](https://huggingface.co/datasets/e1010101/tongue-images-nosplit-cropped)]
- **ZhongJing-OMNI 中医多模态评测（含舌诊）** · `说明与示例` — 基准介绍选择题、开放问答、医案和舌照问答。原发布页和另一份同名目录仅列出说明、示意图等 4 个文件。尚未核实完整题库的获取方式。 [[数据集](https://huggingface.co/datasets/CMLM/ZhongJing-OMNI)] [[项目说明](https://github.com/pariskang/ZhongJing-OMNI)]
- **泰国传统医学 Tri-Dhat 舌像分类资料** · `公开记录` — 两份发布记录都研究泰国传统医学 Tri-Dhat 舌像三分类与迁移学习。尚未确认文件是否一致，合并训练或划分测试集前请先排重。标签定义也需要与中医舌诊分别核对。 [[DOI](https://doi.org/10.5281/zenodo.12525502)] [[IEEE DataPort](https://doi.org/10.21227/56cx-0f96)]
- **TCMEval 方剂分类示例** · `仅样本或子集` — 作者描述的完整任务涉及 2,442 条记录。当前项目目录只核到示例工作簿和说明，不能把 2,442 条当作已发布文件中的样本量。 [[数据集](https://github.com/zhuyan166/TCMEval/tree/main/evaluation/TCMEval-Formula)]
- **TCMBench 中医药大模型全面评测基准** · `仅样本或子集` — 包含三个层次、13 个子任务。项目页提供示例和评分代码，另列 BARTScore、BERTScore、SKScore 等指标所需资源。评分资源可查，完整题库的开放情况仍待核对。 [[数据集](https://github.com/ywjawmw/TCMBench)] [[论文](https://arxiv.org/abs/2406.01126)] [[评分模型](https://huggingface.co/WJing123/TCMBench_code)]
- **HWTCMBench 中医能力评测集** · `文件可见` [[数据集](https://huggingface.co/datasets/Monor/hwtcm)]
- **CMMLU Traditional Chinese Medicine** · `文件可见` — CMMLU 中医测试集，数据卡写明可用 load_dataset 加载 185 条样本，文件为 traditional_chinese_medicine.json。 [[数据集](https://huggingface.co/datasets/shuyuej/CMMLU-Traditional-Chinese-Medicine-Benchmark)]
- **食物染色和非染色舌苔对照图像** · `公开记录` — 第二版收录进食染色食物后 5、10、30 分钟的图像，也提供非染色舌苔供对照。适合检查模型是否把暂时的颜色变化当成稳定特征。登记许可含非商业及禁止演绎限制。 [[DOI](https://doi.org/10.57760/sciencedb.j00001.00822)] [[发布页](https://www.scidb.cn/detail?dataSetId=223214839b224f798a40120dcec4576a)] [[论文](https://doi.org/10.11922/11-6035.csd.2023.0114.zh)]
- **TCM-SD 中医辨证评测基准** · `文件可见` · `CC BY-NC-SA 4.0` — 54,152 条记录涉及 148 个证候，训练、验证和测试文件分列。数据按 CC BY-NC-SA 4.0 发布，MIT 适用于代码。预训练语料另有来源限制。 [[论文](https://arxiv.org/abs/2203.10839)] [[正式发表](https://aclanthology.org/2022.ccl-1.80/)] [[代码](https://github.com/Borororo/ZY-BERT)] [[数据](https://tianchi.aliyun.com/dataset/dataDetail?dataId=139034)]

<a name="catalog-topic-8"></a>

## 考试数据集

- **MLEC-QA 中医试题答案复核记录** · `文件可见` — 第三方复核了中医测试部分 3,087 道题，并单列争议和暂缓使用的题目。可用来追踪答案分歧，不能把复核结果当作官方勘误。 [[数据集](https://huggingface.co/datasets/agent-embassy/mlec-qa-tcm-checked-answers-slice-1)]
- **带执业医师参照的中医考试基准（公开版与论文口径不同）** · `文件可见` — 论文报告38,279题和101名执业医师；当前HF数据卡为qa 33,872题、医师标注5,250题（102名医师、15,151次作答）。两个配置不可直接相加为独立题数，使用时需固定公开版本。CC BY-NC-SA 4.0。 [[论文](https://arxiv.org/abs/2609.33014)] [[数据集](https://huggingface.co/datasets/TechTCM/TCMQA)]
- **TCMLE** · `文件可见` — 中医执业医师与执业助理医师资格考试题库共 7956 题，其中助理医师 2700 题、执业医师 5256 题，含真题和模拟题。 [[数据集](https://huggingface.co/datasets/Bolin97/TCMLE)]
- **TCMEval-CPE 中医考研评测** · `文件可见` · `CC BY 4.0` · `列出 3 个文件` — 项目说明列出 2023 年中医综合考试的 165 道选择题。GitHub 展示示例，Figshare 第 4 版另列两个工作簿和一个笔记本。引用试题前请核对原题权利。 [[版本 DOI](https://doi.org/10.6084/m9.figshare.28682180.v4)] [[代码](https://github.com/zhuyan166/TCMEval/tree/main/evaluation/TCMEval-CPE)]
- **TCM-Text-Exams 近年中医执业/考研真题文本基准** · `文件可见` [[数据集](https://huggingface.co/datasets/FreedomIntelligence/TCM-Text-Exams)]
- **SylvanL/Traditional-Chinese-Medicine-Exam** · `文件可见` — 中医执业与专业考试题库数据集，发布于 Hugging Face（2024年10月），适用于中医药问答微调与考试评测。 [[数据集](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Exam)]
- **Taiwan TCM Examination MCQ** · `文件可见` — 来自台湾考选部网站的国家中医考试历届试题，README 写明年份为民国 96 至 111 年且不含 110 年，仓库文件为 basic theory of traditional Chinese medicine.csv。 [[数据集](https://huggingface.co/datasets/Liavan/Traditional-Chinese-Medicine-Multiple_choice_question)]
- **TCM Humanities MCQ** · `文件可见` — 中医药语言模型团队整理的选择题，数据卡写明内容为医学人文、医学伦理和医师法规，来自中国医师资格考试相关题目，规模标注为不到 1000 条。 [[数据集](https://huggingface.co/datasets/TCMLM/TCM_Humanities)]
- **医疗大模型中文考试评估** · `文件可见` — 整理多种中文医考题供大模型测试。仓库有处理后的数据目录，比较模型前要对照考试种类、题目年份和所用子集。 [[数据集](https://github.com/jingnant/Medical-LLMs-Chinese-Exam)]
- **JTB Taiwan TCM Exam Questions** · `需确认访问条件` — JTB Tech 整理的台湾考选部中医相关试题，README 写明覆盖民国 90 年至 113 年，科目包括中医内科学、中医基础医学和中医临床医学。 [[数据集](https://huggingface.co/datasets/JTBTechnology/tcm_exam_questions)]
- **2023 Pharmacist Licensure Examination TCM Track** · `文件可见` — 2023 年中国执业药师资格考试中药学轨道试题，数据卡写明来自网络收集，并指向 FreedomIntelligence/HuatuoGPT-II 仓库。 [[数据集](https://huggingface.co/datasets/FreedomIntelligence/2023_Pharmacist_Licensure_Examination-TCM_track)]

<a name="catalog-topic-9"></a>

## 指令/对话数据集

- **HSQ-TD（健身气功指令微调数据集）** · `公开记录` · `CC BY-NC-SA 4.0` — 数据登记页介绍了健身气功相关的 57,843 条微调指令。样本由教材和文献整理而来，复用前需区分数据集许可和原始教材权利。 [[数据集](https://doi.org/10.57760/sciencedb.35843)]
- **黄帝内经SFT指令集** · `文件可见` — 杏核配套约2009条内经相关指令数据，含thinking/output字段 [[数据集](https://huggingface.co/datasets/zsyjsld/neijing-sft-v1.2)]
- **TriCM-DF Acupuncture Corpus** · `文件可见` — 面向中医大模型的专家审核指令语料，在针灸子领域按共识、专家经验和感知三个维度发布；仓库公开文本表，图像和视频文件不随包提供。 [[数据集](https://huggingface.co/datasets/Shutcm-TCME/TriCMDF)]
- **TCMNSCLC 非小细胞肺癌中医推理真实世界数据集** · `需确认访问条件` — 非小细胞肺癌中医推理资料，涵盖辨证、治法与处方。Zenodo 说明列出训练、验证、测试各 3,032、379、379 条，共 3,790 条记录，不能据此计算独立患者人数。两个平台的申请与许可说明不同。 [[数据集](https://huggingface.co/datasets/zhangxinxin0428/TCMNSCLC)] [[DOI](https://doi.org/10.5281/zenodo.21027568)]
- **TCM Medical Case Commentary Generation** · `访问受限` — 面向中医医案评注生成任务。发布方说明包括 510 条标准化原始医案以及配套评注，数据登记为受限访问。 [[数据集](https://doi.org/10.57760/sciencedb.j00133.00679)]
- **Gancao-TCM-Instruct** · `文件可见` — 甘草中医诊疗指令数据集公开版含 25000 例、125000 条样本，覆盖疾病诊断、证候诊断、治法选择、基础方剂选择和具体中药选择。 [[数据集](https://huggingface.co/datasets/GancaoDoctorAI/gancao-tcm-instruct)]
- **Fu_TCM** · `文件可见` — 已核验Fu_bianzheng.json、Fu_text.json、Fu_vision.json和图像文件；仓库共505个文件，标注Apache-2.0，但数据卡没有来源、样本统计或标注说明。图像文件名包含现代诊断图谱书名，底层素材授权尚待核对。 [[数据集](https://huggingface.co/datasets/fudanxai/Fu_TCM)]
- **白泽中医药问答语料库 V1–V3** · `文件可见` — 发布者分三版列出中医药问答。V1 有 4,735 条，V2 正文写明 10,578 条，V3 报告 157,438 条。版本可能重叠，不能把三版相加。V3 目录中有两个数据文件。 [[数据集](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3)] [[配套模型](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model)] [[V2](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V2)] [[V1](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V1)] [[Awwsomes 镜像](https://huggingface.co/datasets/Awwsomes/Baize-TCM-Corpus-for-Large-Language-Models-V3)]
- **tw-tcm** · `核对发布页` — 早期资料列有 8,145 条训练样本。此次公开访问返回 401，目前无法确认可用性、内容和许可。 [[数据集](https://huggingface.co/datasets/minyichen/tw-tcm)]
- **hwtcm-deepseek-r1-distill-data** · `文件可见` — 海维团队用 DeepSeek 从网络原文蒸馏的中医推理问答指令数据。作者说明未经人工审查。 [[数据集](https://huggingface.co/datasets/Monor/hwtcm-deepseek-r1-distill-data)]
- **ShizhenGPT 多模态指令微调数据（文本/视觉/语音/ECG 等，论文 Table 3 合计约 31.1 万条）** · `文件可见` [[数据集](https://huggingface.co/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT)]
- **TCM Knowledge Q&A** · `访问受限` — 基于中医经典整理的问答材料。登记库标明访问受限，公开页面可查项目说明，样本和训练权限需要另行确认。 [[数据集](https://doi.org/10.57760/sciencedb.j00133.00565)]
- **中医药知识问答实验数据** · `访问受限` — 包含中医药问答、提示所用知识图谱和知识库以及实验结果。登记库列为受限访问，需核对论文所用版本与实际可申请范围。 [[数据集](https://doi.org/10.57760/sciencedb.j00133.00319)]
- **中医药团体标准知识问答集** · `访问受限` — 发布方从有全文的团体标准整理了 3,000 对问答。可追踪问题构建方法和标准来源。文件受限，标准原文的使用条件需单独确认。 [[DOI](https://doi.org/10.57760/sciencedb.j00133.00455)] [[发布页](https://www.scidb.cn/detail?dataSetId=0b210e2e1ec04dc5bf243b3aa1fe6067)]
- **hwtcm-sft-v1** · `文件可见` — 海维团队的中医单轮问答指令集，7096条。语料来自网站、论坛和书籍，由多个模型转成问答，并按专业性、安全性和流畅性评分。 [[数据集](https://huggingface.co/datasets/Monor/hwtcm-sft-v1)]
- **高质量中医 SFT 数据集** · `文件可见` [[数据集](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT)]
- **TCM_19W_DataSet-SFT (part)** · `仅样本或子集` — 数据卡写明这是非网络来源的高质量中医指令微调数据的一部分，仓库文件为 TCM19W_Part1.json。 [[数据集](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)]
- **TCMChat-dataset-600k 中药知识问答与推荐指令数据** · `文件可见` [[数据集](https://huggingface.co/datasets/ZJUFanLab/TCMChat-dataset-600k)]
- **中国药典指令数据集** · `文件可见` — 扁仓项目单列的药典任务目录，覆盖知识问答和处方书写。题目源自《中国药典》一部，原书和派生数据的使用条件需分别确认。 [[数据](https://github.com/QLU-NLP/BianCang/tree/main/ChP-TCM)] [[论文](https://arxiv.org/abs/2411.11027)]
- **中医药指令数据集 ShenNong_TCM_Dataset** · `文件可见` [[数据集](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset)]
- **MedChatZH 中医问诊数据集** · `文件可见` — 项目分别列出约 76.4 万条医学指令对话和 200 万条医学与通用混合对话。两组可能重合。项目声明限非商业研究使用。 [[代码](https://github.com/tyang816/MedChatZH)] [[数据集](https://huggingface.co/datasets/tyang816/MedChatZH)] [[配套论文](https://pubmed.ncbi.nlm.nih.gov/38503097/)]
- **中文医疗在线问诊数据集 ChatMed_Consult_Dataset（110,113 条）** · `文件可见` — 中文在线问诊数据，110,113 条。问题来自问诊网站，回答是 GPT-3.5 写的。 [[数据集](https://huggingface.co/datasets/michaelwzhu/ChatMed_Consult_Dataset)]
- **CMtMedQA 仲景真实多轮医患对话（约 7 万条）** · `文件可见` — 项目报告约 7 万条中文医患多轮对话。另列千条测试题，其中 200 条涉及医疗问答安全。用于研究追问与对话评估，覆盖一般医学，不能当作纯中医语料。 [[数据集](https://huggingface.co/datasets/Suprit/CMtMedQA)] [[项目说明](https://github.com/SupritYoung/Zhongjing)] [[配套论文](https://doi.org/10.1609/aaai.v38i17.29907)]

<a name="catalog-topic-10"></a>

## 知识图谱

- **TCM-SO 中医症状本体** · `文件可见` · `CC BY 4.0` — 中英双语症状本体。项目说明论文描述 v4.10，v4.14 重新归类 243 项，另有 92 项待专家裁定。2,329 条映射中有 522 条精确匹配，其余为近似匹配。引用时请注明版本。 [[代码](https://github.com/Pinellia7ternata/TCM-Symptom-Ontology-v4.10)] [[版本总览](https://doi.org/10.5281/zenodo.22803649)] [[v4.10](https://doi.org/10.5281/zenodo.23256742)] [[v4.14](https://doi.org/10.5281/zenodo.24580325)] [[v4.8](https://doi.org/10.5281/zenodo.22803650)]
- **本草典开放数据（本草、方剂、证型、腧穴）** · `文件可见` · `CC BY-SA 4.0` — 本草典提供双语 JSON、字段说明和校验值。v1 文件清单列 365 条本草、112 首方剂和 208 个腧穴。同页另有 335 味的覆盖统计，引用时应说明取自哪张表。编辑数据采用 CC BY-SA 4.0，代码另用 MIT。 [[网站](https://bencaodian.org/zh/about/data/)] [[数据](https://bencaodian.org/data/v1/herbs.json)] [[许可](https://bencaodian.org/zh/about/license/)]
- **医宗金鉴知识三元组** · `公开记录` · `CC BY-NC 4.0` — 从《医宗金鉴》抽取的25571条知识三元组，覆盖中药、方剂、疾病、穴位和医理，关系类型1105种。 [[数据集](https://doi.org/10.57760/sciencedb.013fv)]
- **中药功效图谱推断关系与专家复核** · `文件可见` · `CC BY 4.0` · `列出 9 个文件` — 初评从 20,591 条推断关系中抽取 100 条，由三位临床专家独立评价。第 2 版补充逐条评分和统计汇总，可对照机器推断和人工判断的差异。 [[DOI](https://doi.org/10.5281/zenodo.25444495)] [[发布页](https://zenodo.org/records/25444495)] [[第 1 版](https://doi.org/10.5281/zenodo.22088806)]
- **TCMEFO** · `文件可见` · `CC BY 4.0` · `列出 7 个文件` — 中医功效形式化本体，DataCite 说明用于功效概念、关系和中药实例的分层可计算表示。 [[数据集](https://doi.org/10.6084/m9.figshare.32677743)] [[版本 DOI](https://doi.org/10.6084/m9.figshare.32677743.v2)]
- **TCM Disease-Pattern-Symptom-Herb KG v2** · `文件可见` · `CC BY 4.0` · `列出 3 个文件` — 图谱连接疾病、证候、症状和中药，提供节点表和关系表。可对照衍生的药物功效数据，追溯研究如何从图谱整理功效标签。 [[数据集](https://zenodo.org/records/18173423)] [[版本 DOI](https://doi.org/10.5281/zenodo.20061549)] [[衍生数据](https://doi.org/10.5281/zenodo.22168291)] [[论文](https://doi.org/10.1055/a-2841-4549)] [[DataCite](https://api.datacite.org/dois/10.5281/zenodo.20061549)]
- **SC-DHG 超图关联预测复现资料** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 包含关系表、预设负样本、实体名称和预先计算的向量。复现时需区分数据快照、算法代码和运行结果，发布者没有随包提供训练检查点。 [[版本 DOI](https://doi.org/10.5281/zenodo.21438148)] [[代码](https://github.com/wudachui3215-glitch/SC-DHG)] [[来源](https://doi.org/10.5281/zenodo.10432947)]
- **针灸文献中的穴位信息在综述中保留了多少** · `公开记录` — 资料包含 79 个穴位的子集和 282 个穴位的完整网络，附五次随机划分和与教材的对照结果。1.2 版更正了说明文档。图中连边表示文献共现，不能直接解释为疗效。 [[DOI](https://doi.org/10.5281/zenodo.23833690)]
- **灵枢症状中心上下文知识图谱** · `可在线查阅` — 灵枢以症状为线索连接中西医概念，可在门户浏览图谱。预印本将整库导出列为后续发布内容，本次未核实完整下载。 [[论文](https://arxiv.org/abs/2608.20402)] [[网站](https://www.tcmkg.com/)]
- **EviTCM 可追溯证据的中医药知识图谱** · `暂未开放` — 发布说明列出 151,530 个节点和 1,234,279 条关系，并为关联记录保留证据位置。Zenodo 将文件标为暂不开放，登记的解禁日期为 2027 年 9 月 30 日，届时仍需复核。 [[DOI](https://doi.org/10.5281/zenodo.25009493)]
- **Chinese Herbal Efficacy Relations** · `文件可见` · `CC BY 4.0` · `列出 10 个文件` — 把中药功效说明整理成药物与功效的对应关系，可用来研究方剂标签预测。发布者将 2.1 版标为从病、证、症状与中药知识图谱 2.0 派生。 [[数据集](https://zenodo.org/records/18207409)] [[版本 DOI](https://doi.org/10.5281/zenodo.22168291)] [[来源](https://doi.org/10.5281/zenodo.20061549)] [[论文](https://doi.org/10.1055/a-2841-4549)] [[DataCite](https://api.datacite.org/dois/10.5281/zenodo.22168291)]
- **Acu361** · `文件可见` · `CC BY-SA 4.0` · `列出 1 个文件` — Acu361 v1.0.2 把 361 个标准经穴标在一具 Z-Anatomy 人体模型上。309 个双侧穴与 52 个中线穴共对应 670 个坐标，位置由七位针灸师讨论确定。还可查看 14 条经脉、27 项骨度分寸及七层解剖结构。坐标仅对应这具模型。数据用 CC BY-SA 4.0，代码用 MIT。 [[Zenodo](https://zenodo.org/records/24448794)] [[概念DOI](https://doi.org/10.5281/zenodo.24448101)] [[GitHub](https://github.com/Elwyn921/Acu361)] [[HF](https://huggingface.co/datasets/EWAN921/Acu361)] [[网站](https://elwyn921.github.io/Acu361/)] [[版本 DOI](https://doi.org/10.5281/zenodo.25508274)]
- **疼痛随机试验中的针灸方案知识图谱** · `公开记录` — 这份图谱按随机试验中的分组追踪针灸方案，方便区分同一研究里各组接受了什么干预。发布页列出一个压缩包，未说明试验总数或图谱规模。 [[DOI](https://doi.org/10.5281/zenodo.24710767)]
- **TCM-MKG 中医药多维知识图谱** · `公开记录` — TCM-MKG 汇集 30 多个来源，连接中医术语、饮片和药性。图谱可用于核对方剂关系。保留论文原有数据入口，另附 2026 年 10 月发布的版本，该版限非商业使用。 [[数据](https://zenodo.org/records/15395588)] [[论文](https://doi.org/10.1016/j.jpha.2025.101342)] [[2026 版](https://doi.org/10.5281/zenodo.23202835)] [[第三方图格式](https://huggingface.co/datasets/JX-Lab/TCM-MKG)]
- **OpenTCM 妇科古籍知识图谱（约 4.8 万实体 / 15.2 万关系）** · `核对发布页` — 可查妇科古籍知识图谱的构建代码和文献引用方式。项目说明把 MIT 代码许可与语料、提取结果和索引分开，完整图谱能否复用需另核。 [[代码](https://github.com/OpenTCM01/OpenTCM)] [[论文](https://arxiv.org/abs/2504.20118)]
- **20 味常用中药知识图谱** · `核对发布页` — 中国中医科学院中医药信息所整理了中药、功效、症状、证候与疾病之间的关系。作者说明中提供申请使用的途径，登记许可含非商业限制。 [[DOI](https://doi.org/10.57760/sciencedb.21294)] [[发布页](https://www.scidb.cn/detail?dataSetId=d03a288820ac4b43ae431bfeb7e318a8)]
- **针灸知识图谱** · `文件可见` — 作者提供 RDF、JSON 目录、穴位词表和文献检索式。可以从指南、论文、临床试验等来源追溯图谱中的概念。未核实统一的数据复用许可。 [[论文](https://doi.org/10.1093/jamia/ocaf179)] [[数据集](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12844574/)]
- **AcuGRL 穴位与疾病表型关系图** · `核对发布页` · `CC BY 4.0` — 研究把穴位和疾病表型组织成异构图，用于学习节点表示。可从 IEEE 题录追踪图构建方法，图文件及权重需另核。 [[DOI](https://doi.org/10.21227/k31k-0335)] [[发布页](https://ieee-dataport.org/documents/acugrl-knowledge-guided-heterogeneous-graph-representation-learning-exploring-regularity)]
- **五部伤寒书知识图谱** · `公开记录` · `CC BY-NC-SA 4.0` — 从《伤寒论》《伤寒类方》《伤寒悬解》《伤寒论浅注》《伤寒九十论》抽出的知识图谱。节点 26771 个，关系 8272 条，CSV 可以导入 Neo4j。2024 年发布在 ScienceDB。 [[DOI](https://doi.org/10.57760/sciencedb.j00133.00432)]
- **中药异构网络结构集** · `公开记录` · `CC0 1.0` — 这份异构网络资料可从 Dryad 追溯到配套论文。数据为第 6 版，2024 年发布，论文后来发表。引用时请分别列出数据和论文的 DOI。 [[论文](https://doi.org/10.1016/j.dib.2024.110962)] [[数据存档](https://doi.org/10.5061/dryad.wh70rxwx9)]
- **DragonTCM** · `文件可见` — 由 American Dragon 及 Penner 著作整理的中医知识库，数据卡报告1,119条病证、2,580首方剂、1,044味中药与28,735条关系；作者说明由AI自动解析，可能含不准确处，许可为CC-BY-NC-4.0。 [[数据](https://huggingface.co/datasets/f-galkin/DragonTCM)]
- **中医 Neo4j 知识图谱** · `文件可见` — 仓库列出小型三元组文件和 Neo4j 示例，可用来理解症状节点与关系查询。没有据此认定整个知识图谱均已公开。 [[数据集](https://github.com/ywjawmw/TCM_KG)]
- **中医证候本体与疾病–证候–方剂关联平台**（服务异常） — 中国中医科学院中药研究所等建设的证候本体平台。iMeta 2023论文写明整理319个证候、8045种疾病和1359首方剂，并关联基因、疾病与方剂。论文页可核；前台页面当前没有可读的证候内容。与 ETCM 同在 tcmip.cn，但是独立证候系统。未见免登录的整库镜像。 [[网站](http://www.tcmip.cn/Syndrome/front/)] [[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10989962/)]
- **中医临床诊疗术语 第3部分：治法** · `可查目录` — 治法分册。标注研究资料时，可与疾病、证候分册分开索引。2023-03-17 实施，替代 GB/T 16751.3-1997。 [[网站](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=E8BBBAB76E1AF1498C5DA5DFBB2194EC)] [[标准详情](https://std.samr.gov.cn/gb/search/gbDetailed?id=n4DC0jaTmtU%3D&mode=p)]
- **中医临床诊疗术语 第1部分：疾病** · `可查目录` — 疾病名称分册。整理病历时可将疾病名和证候名分开校对。2023-03-17 实施，替代 GB/T 16751.1-1997。 [[网站](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=7377FB06FF43DC321BB6A4BF7DAA7F39)] [[标准详情](https://std.samr.gov.cn//gb/search/gbDetailed?id=F78920661011B223E05397BE0A0AE533)]
- **TCM-QG 中医文献问题生成（CHIP2020）** — 中医文献问题生成数据，3500 篇，每篇由人标了 1 到 4 对问答。许可是 CC BY-NC 2.0。 [[数据](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86895)] [[资料](http://openkg.cn/dataset/tcm-qg)]
- **TCM-NER 中药说明书实体识别（OpenKG / CHIP）** — 中药说明书的实体识别数据，用来做用药知识图谱。许可是 CC BY-NC 2.0。 [[数据](https://tianchi.aliyun.com/dataset/dataDetail?dataId=86819)] [[资料](http://openkg.cn/dataset/tcm-ner)]
- **中医临床诊疗术语 第2部分：证候** · `可查目录` — 证候分册。可用于比较模型输出与数据集所用的证候名称。2021-11-26 实施，替代 GB/T 16751.2-1997。 [[网站](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=C71A9DAD24CB1252F12439D1F045DA6A)] [[标准详情](https://std.samr.gov.cn/gb/search/gbDetailedCNF?id=D1E86BE73A31430EE05397BE0A0A206B)]
- **中医病证分类与代码** · `可查目录` — 用于核对中医病证分类和代码。历史编码应标明所用版本。2021-10-11 实施，替代 GB/T 15657-1995。 [[网站](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=41FD9D06E5BE4F84EA1D8D07101BED2C)] [[标准详情](https://std.samr.gov.cn/gb/search/gbDetailedCNF?id=CE1E6A1DD54558F6E05397BE0A0A68DF)]
- **经穴名称与定位** · `可查目录` — 按名称和定位查经穴。对比穴位定位图像集时，先核对标注依据的版次。2021-11-26 实施，替代 GB/T 12346-2006。 [[网站](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=397548AE7248D3D87DD15E0AB8107185)] [[标准详情](https://std.samr.gov.cn/gb/search/gbDetailedCNF?id=D1E86BE73ADD430EE05397BE0A0A206B)]
- **中医药知识服务平台** — 中国中医科学院中医药信息研究所维护的知识服务首页，面向知识检索、知识图谱和疾病画像。同一信息所的中医学专业知识服务系统关于页写明，2019年起受中国工程科技知识中心委托建设专业知识服务，汇聚病证、方剂、中药与文献资源。首页可打开；高校试用说明要求校园网注册登录，未见公开批量下载。 [[网站](https://www.tcmkb.cn/)]
- **ICD-11 传统医学病情补充章** — WHO 对 ICD-11 补充章 Traditional Medicine Conditions 的官方说明。该章用于发病数据的可选双编码，不用于死亡报告。当前模块 I 覆盖源于古代中国、现用于中国、日本、韩国及其他地区的传统医学病情。本页是章节说明，具体编码在 ICD-11 浏览器中查阅，页面公开。 [[网站](https://www.who.int/standards/classifications/frequently-asked-questions/traditional-medicine)]
- **WHO 西太平洋区标准针灸穴位定位** · `在线阅读` — WHO 西太平洋区办事处2008年出版、2009年重印的穴位定位标准。IRIS 记录写明包含体表定位方法和361个穴位，用于教学、科研、临床、出版和学术交流，并提供英文 PDF。中国、日本、韩国专家参与定位协调。记录页公开。 [[网站](https://iris.who.int/handle/10665/353407)] [[英文原书](https://iris.who.int/bitstream/handle/10665/353407/9789290613831-eng.pdf?isAllowed=y&sequence=1#page=11)]

<a name="catalog-topic-11"></a>

## 其他

- **TCMNP（tcmnetpharma runtime dataset）** · `文件可见` — TCMNP 供 tcmnetpharma 使用。两个 Zenodo 存档都写作 v1.3.0，分别对应 19 张表，但镜像的文件标识不完全相同。引用时请写明所用版本 DOI，另核上游条款。 [[Zenodo](https://zenodo.org/records/23681367)] [[DOI](https://doi.org/10.5281/zenodo.23681367)] [[Hugging Face](https://huggingface.co/datasets/Zenodo-ML/TCMNetPharma-TCMNP-Traditional-Chinese-Medicine-Network-Pharmacology-Data)] [[GitHub](https://github.com/271705024/tcmnetpharma)] [[另一次存档](https://zenodo.org/records/23974983)] [[另一镜像](https://huggingface.co/datasets/Zenodo-ML/TCMNetPharma-TCMNP-Traditional-Chinese-Medicine-Network-Pharmacology-Da)]
- **TCM-Flow** · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 用于中医药虚拟筛选研究的存档。目录列有一个压缩包，登记说明未提供可核对的样本规模，引用时请注明版本 DOI。 [[Zenodo](https://zenodo.org/records/23600813)] [[DOI](https://doi.org/10.5281/zenodo.23600814)]
- **EthnoMedOne** · `文件可见` · `CC BY 4.0` · `列出 13 个文件` — 汇集多种中国民族医药传统的结构化记录，提供 SQLite 数据库与对应 CSV 表。可按相同字段比较不同资料来源，术语含义仍需回到各传统的原始记录核实。 [[Zenodo](https://zenodo.org/records/23553717)] [[DOI](https://doi.org/10.5281/zenodo.23553718)]
- **TCM-EviBase** · `文件可见` · `CC BY 4.0` · `MIT` · `列出 4 个文件` — 汇集中药、方剂、疾病和证候等记录，附文献来源。原始观察和计算预测分开标记，可用来核查图谱里一条关系有哪类证据支持。 [[Zenodo](https://zenodo.org/records/21398897)] [[DOI](https://doi.org/10.5281/zenodo.21398897)] [[GitHub](https://github.com/TCM-EviBase/TCM-EviBase)]

<a name="catalog-topic-12"></a>

## 语料/指令

- **TCM-YIAN 中医医案结构化抽取** · `访问受限` — 面向医案信息抽取的指令微调数据。10 月 2 日登记的版本限制访问，公开说明未列病例数、抽取字段或训练测试划分。 [[DOI](https://doi.org/10.5281/zenodo.23096666)]
- **TCM-m3 检索训练数据** · `公开记录` — 同一发布者提供的向量检索资料，文件为 retrieval_data.jsonl。数据卡没有说明样本来源和划分，使用前需另核。 [[数据集](https://huggingface.co/datasets/cduoduo/TCM-m3-SFT-dataset)] [[相关模型](https://huggingface.co/cduoduo/TCM-m3)]
- **TCM-Rerank-v2-m3 排序训练数据** · `公开记录` — 同一发布者提供的候选重排序资料，文件为 reranker_data.jsonl。数据卡没有说明样本来源和划分，使用前需另核。 [[数据集](https://huggingface.co/datasets/cduoduo/TCM-Rerank-v2-m3-SFT-dataset)] [[相关模型](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3)]

<a name="catalog-topic-13"></a>

## 古医籍 AI 辅助转录

按研究任务找版本。幅数指发布者记录的原图数量。同一页可能含多则医案，也可能有缺字。引用请对照馆藏，转录版和原图的许可分别核对。

[医案与叙事 (8)](#texts-1) · [医家与书目 (5)](#texts-2) · [术语与分类 (6)](#texts-3) · [古籍识读与标注 (8)](#texts-4) · [医学问答与外来词 (4)](#texts-5)

<a name="texts-1"></a>

### 医案与叙事

- **京都藏《庚午医案会集》转录本** · v0.2.0 · 21 幅 · `公开记录` · `列出 1 个文件` — 分条记录病情和医者观察。转录保留原图定位及缺漏标记，适合比较医案的分段方式。 [[DOI](https://doi.org/10.5281/zenodo.24812456)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002360)]
- **京都藏《转翁医谭》转录本** · v0.1.0 · 26 幅 · `公开记录` · `列出 1 个文件` — 附《抱神堂医话》卷六。医者的往诊记录写到既往诊治和后续变化，适合按时间梳理事件。 [[DOI](https://doi.org/10.5281/zenodo.24765922)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00004263)]
- **京都藏《祐之医话》转录本** · v0.1.0 · 33 幅 · `公开记录` · `列出 1 个文件` — 1857 年抄记，把医者生平、往诊和病家照护写在一起。可从有名有姓的人物和事件练习叙事分段。 [[DOI](https://doi.org/10.5281/zenodo.24766116)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003653)]
- **京都藏《小儿医案》转录本** · v0.1.0 · 53 幅 · `公开记录` · `列出 1 个文件` — 儿科写本混排病候描述、病例和附注，卷末还保留传抄题记。可用于辨认不同类型的段落。 [[DOI](https://doi.org/10.5281/zenodo.24764461)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003232)]
- **京都藏《医话·惠美三白口授》转录本** · v0.1.0 · 22 幅 · `公开记录` · `列出 1 个文件` — 门人笔记保留儿科、妇科和杂症的口述病例。可区分病情叙述与医者评论，局部缺漏已有标记。 [[DOI](https://doi.org/10.5281/zenodo.24763850)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001224)]
- **京都藏《医案启蒙》转录本** · v0.1.0 · 21 幅 · `公开记录` · `列出 1 个文件` — 从医案与治验的区别讲到求诊书信和写作范例，卷末列有称谓。可研究怎样划分人物、书信和病例段落。 [[DOI](https://doi.org/10.5281/zenodo.24763965)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000827)]
- **京都藏《医案学步》转录本** · v0.1.0 · 148 幅 · `公开记录` · `列出 1 个文件` — 自笔稿三册包含两册《译文》和一册《射覆原文》。适合研究医案改写与段落对应，不能直接假定逐句对齐。 [[DOI](https://doi.org/10.5281/zenodo.24763456)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00013357)]
- **京都藏《悬囊医案》转录本** · v0.1.0 · 32 幅 · `公开记录` · `列出 1 个文件` — 高取忠的四十一则医案还保留地点、赠诗和一幅带文字的腹形图。可研究文本、地点和插图之间的联系。 [[DOI](https://doi.org/10.5281/zenodo.24730874)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002320)]

<a name="texts-2"></a>

### 医家与书目

- **京都藏《医事略说》转录本** · v0.1.0 · 32 幅 · `公开记录` · `列出 1 个文件` — 藤田大信 1808 年医论，讨论古方及吉益东洞等人的学说。朱墨校订和旁注可帮助区分正文与后加意见。 [[DOI](https://doi.org/10.5281/zenodo.24765368)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001032)]
- **京都藏《医方验录》转录本** · v0.1.0 · 39 幅 · `公开记录` · `列出 1 个文件` — 内题《医方集录》。条目带有引书和双行小注，适合把方名、出处和注文拆开检索。 [[DOI](https://doi.org/10.5281/zenodo.24765199)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001138)]
- **京都藏《本朝书籍目录·医书部》转录本** · v0.1.0 · 13 幅 · `公开记录` · `列出 1 个文件` — 衣关顺庵编本汇集多种旧书目中的医书条目。可把书名、出处和不同目录中的异名关联起来。 [[DOI](https://doi.org/10.5281/zenodo.24727855)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00005188)]
- **京都藏《本朝方今医林传》转录本** · v0.1.0 · 29 幅 · `公开记录` · `列出 1 个文件` — 又题《海内医林传》，序于 1828 年。可从医家名录核对别号、师承和著作，重建当时的学术联系。 [[DOI](https://doi.org/10.5281/zenodo.24727529)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00005189)]
- **京都藏《医学蒙求注解》转录本** · v0.1.0 · 122 幅 · `公开记录` · `列出 1 个文件` — 四字短题串联医家、书名和引文，另有注文、训点。京都藏图在跋文中途结束，引用末尾时须查其他版本。 [[DOI](https://doi.org/10.5281/zenodo.24707663)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000904)]

<a name="texts-3"></a>

### 术语与分类

- **京都藏《医术闻书》转录本** · v0.1.0 · 19 幅 · `公开记录` · `列出 1 个文件` — 卷内题作《药种能毒并制法》。药名旁的小字读音可用于核对汉字、片假名和不同药名写法。 [[DOI](https://doi.org/10.5281/zenodo.24765285)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001015)]
- **普林斯顿藏《纂修医学入门》转录本** · v0.1.1 · 410 幅 · `公开记录` · `列出 1 个文件` — 普林斯顿藏 1775 年刊本，六卷十二册。可从分卷转录检索四诊和本草名词，引用时要核对缺字标记。 [[DOI](https://doi.org/10.5281/zenodo.24733381)] [[馆藏原书](https://catalog.princeton.edu/catalog/9940941083506421)] [[IIIF](https://figgy.princeton.edu/concern/scanned_resources/2b4d1201-ebcf-424c-8c66-671c42306b1e/manifest)]
- **普林斯顿藏《医学启蒙汇编》转录本** · v0.1.1 · 641 幅 · `公开记录` · `列出 1 个文件` — 普林斯顿藏 1666 年刊本，六卷十二册。正文与便于背诵的歌诀并列，可比较同一概念在两种文体中的写法。 [[DOI](https://doi.org/10.5281/zenodo.24733372)] [[馆藏原书](https://catalog.princeton.edu/catalog/9939240113506421)] [[IIIF](https://figgy.princeton.edu/concern/scanned_resources/045766c4-a87b-494e-963a-ac1289433055/manifest)]
- **京都藏《医家名数》转录本** · v0.1.0 · 113 幅 · `公开记录` · `列出 1 个文件` — 1752 年刊本按数字归纳术语和引文，分为五类。可追踪同一术语的类别、释义和引书。 [[DOI](https://doi.org/10.5281/zenodo.24728317)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000919)]
- **京都藏《医家大业要览》转录本** · v0.1.1 · 86 幅 · `公开记录` · `列出 1 个文件` — 1705 年刊本分天、地、人三册，汇集脉学、脏腑和证候条文。可按卷比较术语和原有训读。 [[DOI](https://doi.org/10.5281/zenodo.24711476)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00019862)]
- **千叶大学藏《仲景十二法考》转录本** · v0.2.0 · 23 幅 · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 权田直助怎样把张仲景的治法分为十二类？可从方名、双栏小注和卷末附方入手，按 23 幅原图核对。两份 AI 读稿经过对照，仍需人工校读。 [[版本 DOI](https://doi.org/10.5281/zenodo.25419493)] [[馆藏原书](https://kokusho.nijl.ac.jp/biblio/300055425)] [[IIIF](https://kokusho.nijl.ac.jp/biblio/300055425/manifest)]

<a name="texts-4"></a>

### 古籍识读与标注

- **京都藏《医方内外集》转录本** · v0.2.0 · 44 幅 · `公开记录` · `列出 1 个文件` — 写本把图、正文、眉批和小字放在同一页。可测试版面识别，注意转录中标出的疑字与缺漏。 [[DOI](https://doi.org/10.5281/zenodo.24812522)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001162)]
- **京都藏《医学小鉴集》转录本** · v0.2.0 · 41 幅 · `公开记录` · `列出 1 个文件` — 脉诊图、药名别称、饮食条目和朱笔旁注并存。可把图中文字与正文分开识别，再核对原图。 [[DOI](https://doi.org/10.5281/zenodo.24812477)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000871)]
- **京都藏《医书杂记》转录本** · v0.3.0 · 36 幅 · `公开记录` · `列出 1 个文件` — 写本按原图定位到 537 个文字单元，标有六处缺漏。署名许可只覆盖本版自有说明和编排，底本及图像另核。 [[DOI](https://doi.org/10.5281/zenodo.24787735)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001022)] [[馆藏条款](https://rmda.kulib.kyoto-u.ac.jp/reuse)]
- **京都藏《医林蒙求》转录本** · v0.1.0 · 160 幅 · `公开记录` · `列出 1 个文件` — 1805 年刊本三册。可对照标点、训读和分册文字，发布者另标出一处局部缺漏。 [[DOI](https://doi.org/10.5281/zenodo.24706460)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001220)]
- **京都藏《一本堂医事说约》转录本** · v0.1.0 · 81 幅 · `公开记录` · `列出 1 个文件` — 乾坤两册带有 1808 年序。正文附训点，部分栏位标有缺漏。可对照原图研究汉文的日语读序。 [[DOI](https://doi.org/10.5281/zenodo.24712331)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000467)]
- **京都藏《医学至要抄》转录本** · v0.1.1 · 116 幅 · `公开记录` · `列出 1 个文件` — 1699 年刊本收经脉图、穴名和十四经说明。可对照图中标签与正文，发现同名异写。 [[DOI](https://doi.org/10.5281/zenodo.24733546)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000874)]
- **京都藏《医学辨害》转录本** · v0.3.0 · 766 幅 · `公开记录` · `列出 1 个文件` — 1681 年刊本共十三册。保留汉文旁的假名和训点，适合研究机器怎样识别正文、读音和阅读顺序。疑字需回看原图。 [[DOI](https://doi.org/10.5281/zenodo.24699716)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000903)]
- **千叶大学藏《伤寒金匮药方分量考》转录本** · v0.2.0 · 69 幅 · `文件可见` · `CC BY 4.0` · `列出 1 个文件` — 这部 1812 年的日本医籍从钱币图、尺度和引文考察古代量制。69 幅原图可与保留旁训的转录本对读。AI 读稿尚未完成人工通校，仅供文献研究。 [[版本 DOI](https://doi.org/10.5281/zenodo.25426538)] [[馆藏原书](https://kokusho.nijl.ac.jp/biblio/300055052)] [[IIIF](https://kokusho.nijl.ac.jp/biblio/300055052/manifest)]

<a name="texts-5"></a>

### 医学问答与外来词

- **东京大学藏《医事报简》转录本** · v0.1.0 · 56 幅 · `公开记录` · `列出 1 个文件` — 东京大学藏 1771 年刊本，上下两册。书信中保留不同医者对同一病例的判断，可按写信人和事件顺序梳理。 [[DOI](https://doi.org/10.5281/zenodo.24765495)] [[馆藏原书](https://kokusho.nijl.ac.jp/biblio/100273175)] [[IIIF](https://kokusho.nijl.ac.jp/biblio/100273175/manifest)]
- **京都藏《医家俗谈》转录本** · v0.1.1 · 101 幅 · `公开记录` · `列出 1 个文件` — 两卷抄本用汉字和片假名讨论医学流派、病名及照护。可比较医家怎样用通俗语言解释专门概念。 [[DOI](https://doi.org/10.5281/zenodo.24724546)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000913)]
- **京都藏《医家さとし草》转录本** · v0.1.0 · 23 幅 · `公开记录` · `列出 1 个文件` — 内题《医喻》，由医者口授、门人笔录，序于 1833 年。可比较书中面向医家和病家两类读者的表达。 [[DOI](https://doi.org/10.5281/zenodo.24733930)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000906)]
- **京都藏《医事或问答话》转录本** · v0.1.0 · 49 幅 · `公开记录` · `列出 1 个文件` — 京都藏本把诊脉、人体构造等问题写成问答，还用片假名记录荷兰语。可比较同一个概念的汉字写法与外来语读音。 [[DOI](https://doi.org/10.5281/zenodo.24725839)] [[馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00022834)]

[分类总览](Home.md) · [研究方向](Topics.md) · [资料速查](QuickFind.md) · [分类说明](Taxonomy.md) · [检索方法](Discovery.md)
