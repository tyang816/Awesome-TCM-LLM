# 中医药 AI 研究资料库 · Awesome TCM LLM

中文 · [English](README_EN.md) ｜ [主站阅读](https://tcmlm.cn/) · [按任务查找](https://tcmlm.cn/topics/#guides) · [新手指南](wiki/Getting-Started.md) · [站内搜索](https://tcmlm.cn/catalog/) · [资料速查](wiki/QuickFind.md) · [贡献指南](CONTRIBUTING.md) · [更新记录](data/research/)

**7,701 条资料** · 更新于 2027-01-01 · [分类总览](wiki/Home.md) · [JSON 索引](data/catalog.json) · [收录进度与缺口](wiki/Coverage.md)

| 目标 | GitHub 目录 | 官网 |
| --- | --- | --- |
| **查论文** | [论文与工具 3222](wiki/Papers.md) · [综述 402](wiki/Surveys.md) · [附代码 85](wiki/QuickFind.md#catalog-topic-2) | [筛选](https://tcmlm.cn/papers/) |
| **核查临床研究** | [登记号、方案与论文](wiki/ClinicalStudies.md) | [对读样本与时间](https://tcmlm.cn/topics/study-registrations/) |
| **找数据** | [完整目录 796](wiki/Datasets.md) · [版本与访问 796](wiki/QuickFind.md#catalog-topic-3) | [筛选](https://tcmlm.cn/datasets/) |
| **选模型** | [模型与产品 196](wiki/Models.md) · [中医权重入口 97](wiki/QuickFind.md#catalog-topic-1) | [筛选](https://tcmlm.cn/models/) |
| **做评测** | [评测集](wiki/Benchmarks.md#catalog-topic-1) · [评测论文](wiki/Benchmarks.md#catalog-topic-2) | [筛选](https://tcmlm.cn/benchmarks/) |
| **找导师** | [按地区与机构 808](wiki/People.md) · [专家与规范](wiki/Expert.md) | [筛选](https://tcmlm.cn/people/) |
| **学中医** | [课程与大纲 227](wiki/Courses.md) · [入门指南](wiki/Getting-Started.md) | [筛选](https://tcmlm.cn/materials/) |
| **追踪进展** | [专利 1174](wiki/Patents.md) · [新闻 162](wiki/News.md) · [期刊更正 16](wiki/QuickFind.md#catalog-topic-4) | [专利](https://tcmlm.cn/patents/) · [新闻](https://tcmlm.cn/news/) |

**按研究方向** · [智能体 50](wiki/Topics.md#catalog-topic-1) · [舌像 353](wiki/Topics.md#catalog-topic-2) · [脉象 114](wiki/Topics.md#catalog-topic-3) · [针灸 346](wiki/Topics.md#catalog-topic-4) · [安全评价 103](wiki/Topics.md#catalog-topic-5)

在这里核对题录和原始出处。在 [TCMLM](https://tcmlm.cn/) 读中英文解读、追踪论文与模型的关系、比较数据版本。两端分批更新，部分详情需登录。

## 从研究任务入手

### MedChatZH 如何学习中医问诊？

**[MedChatZH: A tuning LLM for traditional Chinese medicine consultations](https://doi.org/10.1016/j.compbiomed.2024.108290)**

Yang Tan et al. · *Computers in Biology and Medicine* · 2024 · 172, 108290

MedChatZH 以 Baichuan-7B 为基础，先继续学习中医书籍，再用通用和医疗问答做指令微调。项目分别发布模型权重和对话数据。

[读论文导读与文件说明](https://tcmlm.cn/topics/medchatzh/) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/38503097/) · [BibTeX](data/citations/medchatzh.bib) · [RIS](data/citations/medchatzh.ris) · [代码](https://github.com/tyang816/MedChatZH) · [问诊数据](https://huggingface.co/datasets/tyang816/MedChatZH) · [模型权重](https://huggingface.co/tyang816/MedChatZH) · [复现实验](data/research/2026-12-27-medchatzh.md) · [哪些论文引用了它](data/research/2026-12-27-medchatzh.md#按方向找引用这篇论文的研究) · [模型档案（需登录）](https://tcmlm.cn/items/medchatzh/)

作者在项目中注明仅限非商业研究。Hugging Face 标注为 Apache-2.0，使用前请向作者确认。

### 其他研究任务

选择一个方向查看论文、代码和实验材料。每组都附有 [TCMLM 专题导读](https://tcmlm.cn/topics/#guides)，可查研究背景、版本差异和复现条件。

<details>
<summary>中医问诊与大模型 · 3 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#models)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 运行文本模型 | [扁仓 (BianCang)](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct) | [论文](https://doi.org/10.1109/jbhi.2025.3612415) · [代码](https://github.com/QLU-NLP/BianCang) |
| 比较推理训练阶段 | [灵丹-V2 (Lingdan-V2)](https://huggingface.co/TCMLLM/Lingdan-8B-R1) | [论文](https://arxiv.org/abs/2610.14705) · [代码](https://github.com/TCMAI-BJTU/Lingdan-V2) |
| 选中医大模型和训练数据 | [ChatTCM](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain) · [白泽语料](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) | [60 个版本入口与文件类型](data/research/2026-12-27-model-files.md) · [下载前查版本](data/research/2026-12-28-model-versions.md) |

</details>

<details>
<summary>病历、四诊与辨证 · 9 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#clinical)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 分析图像与四诊信号 | [ShizhenGPT](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni) | [论文](https://aclanthology.org/2026.findings-emnlp.2037/) · [代码](https://github.com/FreedomIntelligence/ShizhenGPT) · [数据](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| 选择舌照数据 | [TCM-Tongue](https://doi.org/10.5061/dryad.1c59zw48r) · [DMT](https://github.com/yjy-97/DMT/blob/main/README.md) | [13 份资料与标注](data/research/2026-12-27-tongue.md) · [舌象、脉象和闻诊怎么比](data/research/2026-12-27-diagnostic-signals.md) |
| 怎么比较中医 AI 实验 | [舌图分割](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · [SinoMedminer](https://github.com/Tianyi-TCM/SinoMedMiner/tree/88e19c95a575251af61df6e0ea4a0150aa2d2dd6) | [从照片、病历到方剂的七个问题](data/research/2026-12-28-tongue-mining.md) |
| 从病历找证据 | [识别术语](https://huggingface.co/Monor/hwtcmner) · [检索段落](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3) | [对照模型、数据版本与使用条件](data/research/2026-12-28-clinical-text.md) |
| 复现呼吸系统辨证实验 | [LEAF](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1990580/full) · [脚本和特征表](https://zenodo.org/records/22994254) | [从 54,152 条病历中选出 3,253 条](data/research/2026-12-27-leaf-replication.md) |
| 看懂证候分组 | [隐树分析六步](https://doi.org/10.1016/j.phymed.2022.154392) · [Lantern](https://cse.hkust.edu.hk/~lzhang/tcm/resource.html) | [从症状清单到隐树与计分](data/research/2026-12-28-syndrome-patterns.md) |
| 追溯舌照、脉搏波和腹诊数据 | [舌色标准](https://www.iso.org/standard/70523.html) · [腕脉与心电](https://pubmed.ncbi.nlm.nih.gov/40800731/) | [设备、数据、师承和论文](data/research/2026-12-28-diagnostic-evidence.md) |
| 读懂四诊和药材感知实验 | [96 次录音来自几个人？](data/research/2026-12-29-four-examinations.md) | [从采集到评价](https://tcmlm.cn/topics/four-examinations/) · [RIS](data/citations/four-examinations.ris) · [BibTeX](data/citations/four-examinations.bib) |
| 核对评测样本与指标 | [5,120 道题来自多少张图？](data/research/2026-12-29-evaluation-units.md) | [看懂评测数字](https://tcmlm.cn/topics/evaluation-units/) · [题录与计数](data/research/2026-12-29-source-checks.md) · [RIS](data/citations/evaluation-units.ris) · [BibTeX](data/citations/evaluation-units.bib) |

</details>

<details>
<summary>评测与临床教学 · 5 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#evaluate)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 评测多模态问答 | TCM-Ladder | [论文](https://proceedings.neurips.cc/paper_files/paper/2025/file/cbdd26a4490f5a8dad0d732508714029-Paper-Datasets_and_Benchmarks_Track.pdf) · [代码](https://github.com/orangeshushu/TCM-Ladder) · [数据](https://huggingface.co/datasets/timzzyus/TCM-Ladder) · [榜单](https://tcmladder.com) |
| 评测多轮问诊 | [KampoBench](https://github.com/medicalcloud/kampobench) · [临床技能考试](https://doi.org/10.1186/s12909-022-03264-3) | [脚本、评分表与题库权限](data/research/2026-12-28-clinical-exams.md) · [怎样读懂评测分数](data/research/2026-12-28-clinical-training.md) |
| 评估 AI 模拟问诊 | [模拟患者](https://doi.org/10.13048/jkm.24013) · [评分与反馈](https://doi.org/10.13048/jkm.24067) | [考试与评分表](data/research/2026-12-28-clinical-teaching.md) · [模拟训练与反馈](data/research/2026-12-28-simulation.md) |
| 从考题到临床技能，怎样评测中医 AI | [CTCMB](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [灵兰代码](https://github.com/TCMAI-BJTU/LingLan/tree/ab76a50018de65d2b9de44b3292105e80cf2a2e0) | [六站考核](https://jwc.ahtcm.edu.cn/info/1161/5641.htm) · [选题与评分指南](data/research/2026-12-28-tcm-assessment.md) |
| 复核中医大模型成绩 | [KampoBench](https://github.com/medicalcloud/kampobench/tree/322623d45428a15df44d820d7f7e366c0e4d70c7) · [MTCMB](https://github.com/Wayyuanyuan/MTCMB/tree/faffd813c67fe012cef74277a23270d5dd6db9b8) | [15 个工具的版本、评分方法与许可](data/research/2026-12-28-benchmark-reproduction.md) |

</details>

<details>
<summary>文献、术语与数据标准 · 10 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#start)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 统一研究数据的标注 | [7 组国标与 ISO 对照](data/research/2026-12-27-standards-and-data.md) | 舌象、脉象、图谱与临床术语 |
| 比较汉越医籍翻译 | [逐字读音设置](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json) · [YHCT](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/003cddc56c909101b727fd90e36ec20597d6988d) | [版本、试题与 21 个专利族](data/research/2026-12-28-medical-translation.md) |
| 核对数据与代码版本 | [脉搏波文件](https://doi.org/10.6084/m9.figshare.28287185.v1) · [IF-RCNet](https://doi.org/10.5281/zenodo.14874334) | [脉搏、舌图与体质问卷](data/research/2026-12-27-data-versions.md) |
| 从古籍与处方中提取信息 | [CHDSC](https://doi.org/10.1155/2020/1862168) · [TCM Index](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) | [19 篇方法实例与 11 份统计口径](data/research/2026-12-27-text-mining.md) |
| 核对中医英译 | [术语与评测选用指南](wiki/Terminology.md) | [376 组对照](https://doi.org/10.5281/zenodo.21852354) |
| 从论文提取关系 | [TFDR](https://doi.org/10.6084/m9.figshare.27073672.v1) · [MHDR](https://doi.org/10.6084/m9.figshare.29555549.v2) | [方剂与单味药语料对照](data/research/2026-12-27-evidence-corpora.md) |
| 从病历中找出术语 | [人工标注](https://doi.org/10.1186/s12911-020-1079-2) · [DG-SpanTCM](https://doi.org/10.1038/s41598-025-22283-w) | [比较标注方法和数据申请条件](data/research/2026-12-27-clinical-text-and-versions.md) |
| 核对东亚医籍与模型数据 | [东医宝鉴](https://doi.org/10.1155/2014/329563) · [韩医检索](https://huggingface.co/datasets/cnupo23/korean-medicine-embedding-dataset) | [比较语料、版本与评测](data/research/2026-12-27-east-asian-models-and-texts.md) |
| 核对古医书转录 | [行医八事图](https://doi.org/10.5281/zenodo.24763564) | [馆藏原书](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002347) · [原图与转录对照](data/research/2026-12-27-kyoto-and-ai.md) |
| 从医案识别中医术语 | [新安医案标注](https://www.sinomed.ac.cn/article.do?ui=2025441516) · [12 篇论文](data/research/2026-12-29-tcm-entity-recognition.md) | [标注、评测与问答](https://tcmlm.cn/topics/entity-recognition/) · [RIS](data/citations/tcm-entity-recognition.ris) · [BibTeX](data/citations/tcm-entity-recognition.bib) |

</details>

<details>
<summary>中药与方剂 · 10 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#herbs)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 识别中药材 | [95 类药材图像](https://figshare.com/articles/dataset/Chinese_Materia_Medica_Image_Dataset/13073087/1) · [HerbMet](https://github.com/syysha0k/HerbMet) | [图像、光谱和代谢组怎么选](data/research/2026-12-28-herbal-identification.md) · [模型看对部位了吗](data/research/2026-12-28-herbal-evidence.md) |
| 复查图谱、处方数据与古籍底本 | [SCEIKG](https://doi.org/10.1145/3815178) · [Set2Set](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | [图谱版本与 33 份馆藏对照](data/research/2026-12-27-graphs-and-editions.md) |
| 比较方剂分类与中药推荐 | [TCM2Vec](https://doi.org/10.1007/s11042-023-14701-w) · [SMRGAT](https://doi.org/10.1016/j.jep.2023.116693) | [样本、代码和专利](data/research/2026-12-27-formula-models.md) |
| 追查食药问答的证据 | [ShiYao-Bench](https://doi.org/10.5281/zenodo.24750598) · [ShenNongDiet](https://doi.org/10.1186/s13020-026-01505-x) | [补充文档](https://doi.org/10.6084/m9.figshare.33346790.v1) · [目录、医案与验证](data/research/2026-12-28-food-evidence.md) |
| 选择中药数据库 | [TCMID](https://doi.org/10.1093/nar/gkx1028) · [TCM-ID](https://www.bidd.group/TCMID/) | [MAMGN-HTI](https://doi.org/10.3390/bioengineering12101085) · [版本、证据与团队](data/research/2026-12-28-herbal-databases.md) |
| 比较中药处方推荐方法 | [HPR-GTCL](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) · [TCMPR](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) | [检查训练集划分](https://doi.org/10.5281/zenodo.20625612) · [代码、指标和专利](data/research/2026-12-28-prescription-ranking.md) |
| 追溯方剂推荐的资料来源 | [韩医处方接口](https://www.data.go.kr/data/15179472/openapi.do) · [RippleNet](https://doi.org/10.13048/jkm.25017) | [清华学位论文](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=277798) · [中日韩资料对照](data/research/2026-12-28-east-asian-formulas.md) |
| 核对中西药联用提醒 | [医院研究](https://pubmed.ncbi.nlm.nih.gov/25733840/) · [WHO](https://www.who.int/publications/i/item/9789240019140) | [分类模型](https://doi.org/10.5281/zenodo.21249900) · [读懂提示与报告](data/research/2026-12-29-herb-drug-evidence.md) |
| 用照片识别药用植物和饮片 | [原图与物种](https://doi.org/10.57760/sciencedb.013q9) · [增量评测](https://doi.org/10.5281/zenodo.25017102) | [选图评分](data/research/2026-12-28-herbal-images.md) · [越南标签](data/research/2026-12-28-herbal-labels.md) · [真伪与产地](data/research/2026-12-28-herbal-auth.md) |
| 比较辨证与药名预测 | [TCM-TBOSD](https://aclanthology.org/2025.ccl-2.45/) · CCL 2025 | [四篇报告对照](data/research/2026-12-27-ccl-and-patents.md) · [数据申请](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md) · [主站解读（需登录）](https://tcmlm.cn/items/tcm-tbosd/) |

</details>

<details>
<summary>针灸与穴位 · 4 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#acupuncture)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 选择针灸 AI 数据 | [CS-A](https://doi.org/10.6084/m9.figshare.c.7030580.v1) · [AcuSim](https://doi.org/10.5061/dryad.zs7h44jkz) | [12 份资料与复现条件](data/research/2026-12-27-acupuncture.md) · [定位误差与训练反馈](data/research/2026-12-28-acupoint-measurement.md) · [核对教学证据](data/research/2026-12-28-training-evidence.md) · [核对 AI 与试验证据](data/research/2026-12-28-acupuncture-evidence.md) |
| 评估针灸与推拿训练 | [CME-AQA](https://doi.org/10.1109/tnsre.2026.3705649) · [读片一致性](https://doi.org/10.3390/diagnostics12112732) | [核对文件、样本和评分](data/research/2026-12-27-rehabilitation-and-cohorts.md) |
| 比较针刺动作与脑信号 | [指套传感器](https://doi.org/10.1016/j.compbiomed.2022.105827) · [脑电分类](https://doi.org/10.1109/tnsre.2019.2939655) | [双人脑电](https://doi.org/10.6084/m9.figshare.33286716.v1) · [脑影像与对照组](data/research/2026-12-28-acupuncture-brain.md) |
| 建立针灸教学检索库 | [多语穴名](https://iris.who.int/handle/10665/207716) · [培训基准](https://iris.who.int/handle/10665/341723) | [三维装置](https://patents.google.com/patent/TWM622486U/zh) · [选版本、查证据](data/research/2026-12-29-acupuncture-training.md) |

</details>

<details>
<summary>研究团队与专利 · 3 个问题</summary>

[在主站按这一方向选读](https://tcmlm.cn/topics/#teams)

| 研究问题 | 原始资料 | 版本、方法与解读 |
| --- | --- | --- |
| 怎样读四诊专利 | [舌照校色](https://patents.google.com/patent/CN102509318A/en) · [病历抽取](https://patents.google.com/patent/CN117708338A/en) | [七个问题看采集、推理和同族](data/research/2026-12-28-exam-signals.md) · [同族与研究团队](data/research/2026-12-28-patent-reading.md) |
| 从专利找研究团队 | [典籍知识图谱](https://patents.google.com/patent/CN109190113A/zh) · [谢永红](https://faculty.ustb.edu.cn/YonghongXie/zh_CN/index.htm) | [核对同族、导师和毕业去向](data/research/2026-12-28-patent-teams.md) |
| 按同族查专利 | [脉象采集](https://patents.google.com/patent/CN104224138A/zh) · [中药推荐](https://patents.google.com/patent/CN115171842A/zh) | [同族去重](data/research/2026-12-27-patent-families.md) · [按任务读 34 个专利族](data/research/2026-12-27-patent-evidence.md) |

</details>

[如何引用数据库](https://tcmlm.cn/about/cite/) · [版本记录](https://tcmlm.cn/about/versions/) · [使用与许可](https://tcmlm.cn/about/reuse/) · [贡献与纠错](https://tcmlm.cn/about/contribute/)

## 分栏精选与历史记录

<a name="中医模型与权重"></a>
<details>
<summary>中医模型与权重</summary>


按发布形式分组。模型卡、权重、代码和训练数据的使用条件可能不同。

<details>
<summary>有权重入口的模型，共 22 个</summary>

| 模型 | 年 | 机构 | 特色 | 链接 |
| --- | :---: | --- | --- | --- |
| **仲景 (ZhongJing)** | 2026 | 福耀科技大学 | 研究把中医专家整理的问诊思路写进指令，并比较多轮问诊的信息收集情况。论文… | [论文](https://doi.org/10.26599/TST.2025.9010046) · [权重](https://huggingface.co/CMLM/ZhongjingGPT1_13B) · [代码](https://github.com/pariskang/CMLM-ZhongJing) |
| **知方丹台** | 2026 | 首都师范大学 | RAG · 图谱 | [论文](https://arxiv.org/abs/2509.05867) · [权重](https://huggingface.co/tczzx6/ZhiFangDanTai1.0) |
| **灵丹-V2 (Lingdan-V2)** | 2026 | 北京交通大学 | 处方 · 推理 | [论文](https://arxiv.org/abs/2610.14705) · [权重](https://huggingface.co/TCMLLM/Lingdan-8B-R1) · [代码](https://github.com/TCMAI-BJTU/Lingdan-V2) · [4B-SFT](https://huggingface.co/TCMLLM/Lingdan-4B-SFT) · [8B-SFT](https://huggingface.co/TCMLLM/Lingdan-8B-SFT) · [14B-SFT](https://huggingface.co/TCMLLM/Lingdan-14B-SFT) · [4B-R1](https://huggingface.co/TCMLLM/Lingdan-4B-R1) · [4B-Base](https://huggingface.co/TCMLLM/Lingdan-4B-Base) · [8B-Base](https://huggingface.co/TCMLLM/Lingdan-8B-Base) · [14B-Base](https://huggingface.co/TCMLLM/Lingdan-14B-Base) |
| **杏核 (Xinghe)** | 2026 | Xinghe-TCM | 推理 · 古籍 | [权重](https://huggingface.co/zsyjsld/Xinghe1.2-9B) · [数据](https://huggingface.co/datasets/zsyjsld/neijing-sft-v1.2) |
| **中医体质 Qwen3-8B 量化权重** | 2026 | — | 作者把体质分类和中医基础知识微调到 Qwen3-8B 上。目录可查 Q4… | [权重](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-gguf) |
| **TCM-Qwen3.5-9B-SFT-R2** | 2026 | Xxiao2023 (Hugging Face) | 推理 | [权重](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-SFT-R2) |
| **TCM-Qwen2.5-7B-SFT** | 2026 | — | 作者在 Qwen2.5-7B 上微调中医问答模型，原始发布有四个权重分片… | [权重](https://huggingface.co/Xxiao2023/TCM-Qwen2.5-7B-SFT-V1) |
| **Qwen3.5-9B 中医继续预训练** | 2026 | — | 该项目在 Qwen3.5-9B 上继续预训练中医文本。固定版本列出一个约… | [权重](https://huggingface.co/arthur789/qwen3.5-9b-tcm-cpt) |
| **MiMo-9B-TCM-Andrology-LoRA** | 2026 | johnson (Hugging Face) | 处方 | [权重](https://huggingface.co/johnson/MiMo-9B-TCM-Andrology-LoRA) · [数据](https://huggingface.co/datasets/johnson/TCM-Andrology-EMR) |
| **Fu-TCM-9B** | 2026 | fudanxai (Hugging Face account) | 9B 版的八个分片合计约 18.82 GB。模型卡仅标出 Apache-… | [权重](https://huggingface.co/fudanxai/Fu-TCM-9B) · [数据](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| **Fu-TCM-27B** | 2026 | 复旦大学 | 多模态 | [论文](https://arxiv.org/abs/2610.38333) · [权重](https://huggingface.co/fudanxai/Fu-TCM-27B) · [数据](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| **ViTCM-LLM** | 2025 | Tsinghua Shenzhen International Graduate School | 多模态 · RAG | [论文](https://doi.org/10.1109/bibm66473.2025.11357113) · [权重](https://huggingface.co/Mark-CHAE/ViTCM-LLM) · [代码](https://github.com/jw-chae/ViTCM_LLM) |
| **TCM-VisResolve (TCM-VR)** | 2025 | 云南民族大学 | 多模态 | [论文](https://doi.org/10.1109/BIBM66473.2025.11356679) · [权重](https://huggingface.co/dylanyang963/TCM-VR) |
| **白泽 (Baize-TCM-LLM)** | 2025 | 中国中医科学院中药研究所 | 白泽以 Qwen3 为底座，提供中医问答模型和分版本语料库。第三方转换页… | [权重](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model) · [数据](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) |
| **扁仓 (BianCang)** | 2025 | 齐鲁工业大学 | 扁仓项目按底座、参数规模和训练阶段提供六套权重。用它做中医问答时，先选指… | [论文](https://arxiv.org/abs/2411.11027) · [权重](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct) · [代码](https://github.com/QLU-NLP/BianCang) |
| **ShizhenGPT** | 2025 | 香港中文大学(深圳)等 | 多模态 | [正式发表](https://aclanthology.org/2026.findings-emnlp.2037/) · [预印本](https://arxiv.org/abs/2508.14706) · [权重](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni) · [代码](https://github.com/FreedomIntelligence/ShizhenGPT) · [预训练数据](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) · [指令数据](https://huggingface.co/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| **MedChatZH** | 2024 | 华东理工大学 | MedChatZH 以 Baichuan-7B 为基础，先继续学习中医书… | [论文](https://doi.org/10.1016/j.compbiomed.2024.108290) · [代码](https://github.com/tyang816/MedChatZH) · [权重](https://huggingface.co/tyang816/MedChatZH) · [数据](https://huggingface.co/datasets/tyang816/MedChatZH) |
| **灵丹 (Lingdan)** | 2024 | 北京交通大学 | 灵丹项目提供中医知识编码与临床推理研究资料。原团队列出 13B 底座和处… | [论文](https://doi.org/10.1093/jamia/ocae087) · [权重](https://huggingface.co/TCMLLM/Lingdan-13B-Base) · [代码](https://github.com/TCMAI-BJTU/LingdanLLM) |
| **仲景（CMtMedQA 线，Yang et al.）** | 2024 | 华东师范大学等 | 中文医学对话模型，基于 Ziya-LLaMA-13B。可分别查继续预训练… | [论文](https://doi.org/10.1609/aaai.v38i17.29907) · [权重](https://huggingface.co/Suprit/Zhongjing-LLaMA-base) · [代码](https://github.com/SupritYoung/Zhongjing) · [数据](https://huggingface.co/datasets/Suprit/CMtMedQA) |
| **TCMChat** | 2024 | 浙江大学 | TCMChat 研究中药知识问答与推荐，分预训练和指令微调两个阶段。配套… | [论文](https://doi.org/10.1016/j.phrs.2024.107530) · [权重](https://huggingface.co/ZJUFanLab/TCMChat-600k) · [代码](https://github.com/ZJUFanLab/TCMChat) · [数据](https://huggingface.co/datasets/ZJUFanLab/TCMChat-dataset-600k) |
| **ChatTCM** | 2024 | — | SylvanL 发布了 ChatTCM 两个阶段的模型及配套数据。做对照… | [权重](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain) · [预训练数据](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) · [指令数据](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| **神农大模型 (ShenNong-TCM-LLM)** | 2023 | 华东师范大学 | 神农团队从中医知识图谱选择实体，再用模型生成指令，最后微调 LLaMA。… | [权重](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM) · [代码](https://github.com/michael-wzhu/ShenNong-TCM-LLM) · [数据](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset) |

</details>

<details>
<summary>只有论文或产品、没有核验权重的（49）</summary>

<details>
<summary>2026 · 16</summary>

- [*Zenodo*] **药材横切面分类模型的 150 份权重** 五种网络各有两套配置、三个随机种子和五折训练结果，共 150 份模型权重。Zenodo 页面列出的 12 项文件是外层打包清单。 [[DOI](https://doi.org/10.5281/zenodo.23934271)] [[文件目录](https://zenodo.org/records/23934271)] [[系列 DOI](https://doi.org/10.5281/zenodo.23934270)]
- [*Chinese Medicine*] **DFGLM-TCM** DFGLM-TCM 分开处理通用知识和医生经验。知识部分用 22 GB 语料，经验部分用约 5,000 份门诊记录和 2,000 份经审核的扩充案例。公开附件为 PDF。代码与训练、验证数据需另行申请。 [北京中医药大学，智谱华章] [[DOI](https://doi.org/10.1186/s13020-026-01512-y)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42665833/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13523272/)] [[论文附件](https://doi.org/10.6084/m9.figshare.33384091.v1)] [[附件集合](https://doi.org/10.6084/m9.figshare.c.8681263.v1)] [[Europe PMC](https://europepmc.org/article/MED/42665833)]
- [*JMIR Medical Informatics*] **TongueVLM** TongueVLM 先用视觉编码器提取舌图特征，再结合文字生成舌象描述、推断体质。论文分别报告多项任务结果，引用时需说明具体任务。 [合肥工业大学，安徽中医药大学等] [[论文](https://doi.org/10.2196/87237)] [[JMIR](https://medinform.jmir.org/2026/1/e87237)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41818740/)] [[预印本](https://doi.org/10.2196/preprints.87237)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022551/)]
- [*Chinese Medicine*] **GastroTCM** 清华大学和中日友好医院等团队把消化内科资料检索与多轮问诊结合起来。论文用约 2000 万个词元微调 Llama3-8B，分别评估单轮回答和追问效果。检索模块还单独比较了缺少依据的回答。 [清华大学，中日友好医院等] [[论文](https://link.springer.com/article/10.1186/s13020-025-01295-8)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41566401/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12825222/)] [[DOI](https://doi.org/10.1186/s13020-025-01295-8)]
- [*Digital Chinese Medicine*] **青囊 (QingNangTCM)** 基于 GLM-4-9B-Chat，以 P-Tuning v2 适配中医问答与临床推理；构建 100,000 条 QnTCM_Dataset 训练语料。 [河北北方学院] [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.002)]
- [*ISCTIS 2026*] **舌面多模态融合智能诊断** 舌-面多模态特征融合+LLM驱动的中医智能诊断 [厦门理工学院] [[DOI](https://doi.org/10.1109/ISCTIS70043.2026.11572361)]
- **砭石云中医** **砭石云中医**是智慧眼基于已备案砭石多模态大模型的中医方案，用症状到方药的知识图谱支持四诊采集和辅助辨证。 [智慧眼科技] [[官网](https://www.a-eye.cn/news_list/420.html)] [[网站](https://www.a-eye.cn/news_list/356.html)]
- **岐元** **岐元**是上海中医药大学附属第七人民医院的中医垂类大模型，采用预训练、领域微调和专家强化学习，支持生成式病历和名老中医 Agent 数字孪生。 [上海中医药大学附属第七人民医院] [[新闻](https://finance.sina.com.cn/jjxw/2026-07-26/doc-inikassr0678770.shtml)]
- [*Information Fusion*] **天医 (Tianyi)** 南京中医药大学等提出 7.6B 参数中医大模型，按读书—临证—跟师多阶段训练，配套TCMEval评测与真实世界验证（Information Fusion 2026年2月） [南京中医药大学] [[正式发表](https://doi.org/10.1016/j.inffus.2025.103663)] [[论文](https://arxiv.org/abs/2505.13156)] [[新闻](https://blog.sciencenet.cn/blog-279293-1501581.html)]
- **华族本草** 贵州医科大学团队牵头的“华族本草”面向民族药资料，结合古籍与知识图谱，探索成分检索、药材质量研究和教学等用途。 [贵州医科大学，中药功效成分发掘与利用全国重点实验室] [[新闻](https://www.news.cn/tech/20260804/f973d6fa9de640328fec0194c63335a3/c.html)] [[官网](https://www.gmc.edu.cn/info/1059/30300.htm)]
- [*APWeb-WAIM 2025*] **TCM-R1** TCM-R1 研究如何用组相对策略优化（GRPO）改进中医任务表现。会议在 2025 年举行，正式论文章节在 2026 年出版，页码为 322–337。 [西南大学] [[会议记录](https://apweb2025.sau.edu.cn/Research_Papers.html)] [[Crossref](https://api.crossref.org/works/10.1007/978-981-95-5640-3_21)] [[论文](https://link.springer.com/chapter/10.1007/978-981-95-5640-3_21)] [[DOI](https://doi.org/10.1007/978-981-95-5640-3_21)]
- [*世界科学技术-中医药现代化*] **TCM Classic-Translator（中医古籍今译）** 何佳怡等研究中医古籍今译，用监督微调和注释信息辅助文言文转为白话文。文章刊于《世界科学技术－中医药现代化》2026 年第 6 期，2043–2051 页。 [中国中医科学院中医药信息研究所，南京中医药大学人工智能与信息技术学院] [[当期目录](https://coaa.istic.ac.cn/openjournal/periodical/sjkxjs-zyxdh?activeIssue=006&activeYear=2026&page=2&prePage=1&titleAuthor=)] [[引文定位](https://sc.cipsc.org.cn/mt/conference/2026/files/accepted-papers/paper-005.pdf#page=9)] [[DOI](https://doi.org/10.11842/wst.20250916005)]
- [*Digital Chinese Medicine*] **Qwen-TCM-Dia** 基于 Qwen2.5 的中医泄泻专科模型，以两阶段 LoRA 完成领域续训和思维链指令微调，连接症状、病机、治法与方药。 [首都医科大学附属北京中医医院，北京中医药大学等] [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.003)]
- [*arXiv*] **Med-Shicheng（师承）** 沿用 Tianyi 的多阶段训练思路，在 Qwen2.5-1.5B-Base 上实施续训、监督微调和 KTO，学习 5 位中医名家的经验，覆盖 7 类任务。 [南京中医药大学等] [[论文](https://arxiv.org/abs/2603.23520)] [[代码](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng)]
- [*Chinese Herbal Medicines*] **HerbWise** 面向传统草药（THM）的领域大模型，服务草药现代化与标准化 [成都中医药大学] [[DOI](https://doi.org/10.1016/j.chmed.2026.02.010)]
- [*arXiv*] **DongYuan** 中西医结合脾胃病诊断LLM框架，融合中医辨证与西医诊断推理。arXiv PDF 署名河北省中医院、中科院自动化所、中科闻歌与天津大学 [河北省中医院，中国科学院自动化研究所等] [[论文](https://arxiv.org/abs/2603.28191)]

</details>

<details>
<summary>2025 · 22</summary>

- [*Chinese Medicine*] **悬壶 (XuanHuGPT)** 悬壶在 ChatGLM2-6B 上分别用 LoRA 和 P-Tuning v2 微调，使用神农问答等 10 万条样本。 [河北北方学院] [[DOI](https://doi.org/10.1186/s13020-025-01200-3)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41291896/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12648848/)]
- [*Chinese Medicine*] **TCM-DS** TCM-DS 结合低秩微调和检索来推荐食疗方。方法部分写 DeepSeek-LLM-7B，摘要写 DeepSeek R1，复现实验前需确认具体版本。研究数据需向通讯作者申请。 [澳门科技大学] [[DOI](https://doi.org/10.1186/s13020-025-01249-0)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41243110/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621383/)] [[论文附件](https://doi.org/10.6084/m9.figshare.30633005.v1)] [[附件集合](https://doi.org/10.6084/m9.figshare.c.8150720.v1)]
- [*Expert Systems with Applications*] **岐伯 (Qibo)** 团队结合持续预训练和监督微调构建岐伯，使用 Qibo-Benchmark 考察中医问答与自然语言处理。2025 年期刊版以 Yongzhe Jia 为第一作者，2024 年预印本第三版以 Heyi Zhang 为第一作者。 [天津大学，天津中医药大学] [[正式发表](https://doi.org/10.1016/j.eswa.2025.127672)] [[论文](https://arxiv.org/abs/2403.16056)] [[DOI](https://doi.org/10.1016/j.eswa.2025.127672)] [[原刊](https://www.sciencedirect.com/science/article/pii/S0957417425012941)]
- [*arXiv*] **DoPI** DoPI 用一个模型引导追问，另一部分采用孙思邈框架进行判断。论文用模拟对话评估两者如何配合。 [天津大学，香港中文大学等] [[论文](https://arxiv.org/abs/2507.04877)] [[预印本登记](https://doi.org/10.48550/arxiv.2507.04877)] [[第 1 版作者稿](https://arxiv.org/abs/2507.04877v1)] [[第 1 版作者稿 PDF](https://arxiv.org/pdf/2507.04877v1)]
- [*arXiv*] **RACE-Align** RACE-Align 从神农问答生成成对的回答，在 Qwen3-1.7B 上训练模型选择更符合给定标准的回答。作者同时比较了自动评分和人工盲评。 [上海科技大学，河南大学，辽宁中医药大学] [[arXiv](https://arxiv.org/abs/2506.02726)] [[预印本登记](https://doi.org/10.48550/arxiv.2506.02726)] [[第 1 版作者稿](https://arxiv.org/abs/2506.02726v1)] [[第 1 版作者稿 PDF](https://arxiv.org/pdf/2506.02726v1)]
- [*Applied Sciences*] **Gen-SynDi** 韩国团队设计了 28 个以疲劳为主诉的虚拟问诊案例，供学生练习询问病史、辨证和疾病诊断。16 位专家试用后对教学效果和操作便利性评分。 [College of Korean Medicine, Wonkwang University, Iksan 54538, Republic of Korea，College of Korean Medicine, Woosuk University, Jeon-Ju 54987, Republic of Korea，Dongje Medical Co., Ltd., Daegu 42187, Republic of Korea，College of Medicine, Yeungnam University, Daegu 42415, Republic of Korea] [[DOI](https://doi.org/10.3390/app15094862)]
- [*Computers in Biology and Medicine*] **TCM-KLLaMA** 知识图谱与大模型融合的中医方剂智能生成模型。PubMed 40056842 署名浙江工商大学与西湖大学医学院附属杭州市第一人民医院 [浙江工商大学，西湖大学医学院附属杭州市第一人民医院] [[DOI](https://doi.org/10.1016/j.compbiomed.2025.109887)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40056842)] [[Europe PMC](https://europepmc.org/article/MED/40056842)]
- **薪火中国药** 北京中医药大学的“薪火中国药”用于中医药教学和科研。校方发布了教学应用和服务备案资料，可分开核对产品名称、使用场景与时间。 [北京中医药大学，科大讯飞，中国中医药出版社] [[官网](https://www.bucm.edu.cn/xwgl/6762cbff37ae4939829bbd3efae96225.htm)] [[网站](https://www.bucm.edu.cn/bzyyw/1c0b0fe535764fcc886c87b560caa0ee.htm)] [[新闻](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202604/t20260423_4605343.html)]
- [*arXiv*] **智明堂 (ZMT-M1)** 团队用带推理过程的问答微调 DeepSeek-R1，并在 TCM-Eval 上评测。第二版表 4 的总分是 96.26，引言写 96.32，第 4.2 节写 96.17。引用时请标明具体位置，差异原因待核。 [北京航空航天大学，北京智明堂科技有限公司，Beijing Zhiyan AI Technology Co., Ltd.，广州中医药大学] [[论文](https://arxiv.org/abs/2511.07148)] [[平台](https://tcmeval.bamaidical.com)] [[arXiv v2](https://arxiv.org/html/2511.07148v2)] [[TCM-PQ-Exam](https://tcmeval.bamaidical.com/leaderboard)]
- **张仲景中医药大模型** **张仲景中医药大模型**由河南中医药大学与北京科技大学等联合发布，覆盖智能辨证、证素推荐、经方应用和方药分析，并接入临床辅助诊疗。 [河南中医药大学，北京科技大学] [[官网](https://hactcm.edu.cn/info/1022/211754.htm)] [[网站](https://news.ustb.edu.cn/info/1981/67772.htm)]
- **广医·岐智** 广安门医院发布的“广医·岐智”面向导诊、预问诊和病历整理。院方另有 2.0 版本介绍，说明了智能体怎样参与就诊流程。 [中国中医科学院广安门医院] [[新闻](https://www.gamyy.cn/gzb/news/big/113898.html)] [[官网](https://www.gamyy.cn/gzb/news/big/110133.html)] [[网站](https://www.gamyy.cn/gzb/news/big/114632.html)]
- **女娲 (Nüwa / TCM-Nvwa)** 一套中医大模型训练流程：持续预训练、监督微调、奖励模型和 RLAIF，底座是 Ziya-LLaMA-13B。仓库放了部分预训练、问答和奖励数据，权重没有单独放出来。 [[代码](https://github.com/synbol/TCM-Nvwa)]
- [*arXiv*] **天惠 (TianHui)** 面向12类中医场景的领域LLM（DeepSeek-R1-Distill-Qwen-14B+PT/SFT），开源代码与评测脚本。arXiv PDF 署名成都中医药大学智能医学院 [成都中医药大学] [[论文](https://arxiv.org/abs/2509.19834)] [[代码](https://github.com/JYfantast/TianHui)]
- **固生堂中医大脑** 固生堂介绍了“中医大脑”怎样接入门诊系统，把病情采集、病历生成和名医经验检索连接起来。 [固生堂] [[网站](https://www.gstzy.cn/news/detail/10/14125.html)] [[官网](https://www.gstzy.cn/news/detail/10/14076.html)]
- **众星·长白岐黄** 吉林工商学院与长春中医药大学等单位合作研发“众星·长白岐黄”。校方介绍了面向家庭用户和医生的两个使用入口。 [长春中医药大学，吉林工商学院，长春工程学院] [[官网](https://www.jlbtc.edu.cn/info/1042/93113.htm)] [[新闻](https://news.cnjiwang.com/jwyc/202512/4006547.html)]
- **伊尹中医经典大模型** 中医在线的伊尹模型以医典和经方经验为主要知识来源。中国中医药网报道了它在嵩县基层医疗机构的使用场景。 [中医在线，中原药谷] [[新闻](https://www.cntcm.com.cn/content/202509/17/c284139.html)]
- **任度·素问** 传神语联的早期发布稿使用“任度·素问”，现有产品页用“传神素问”。两处都介绍了主动问诊和面向不同用户的服务。 [传神语联] [[发布记录](https://www.transn.com/mobile/about_us/consult/article/1924766101036437505)] [[产品页](https://www.transn.com/ai/suwen)] [[网站](https://www.transn.com/about_us/consult/article/1965645664716955649)]
- **中医横琴 (Hengqin-R1)** 广州中医药大学的发布会记录介绍了中医药广东省实验室的 Hengqin-R1，以及团队在其上开发的中医、西医和中西药联用三个智能体。 [中医药广东省实验室（横琴实验室）] [[网站](https://www.gzucm.edu.cn/info/1621/109561.htm)] [[官网](https://www.hengqin.gov.cn/macao_zh_hans/hzqgl/dtyw/dtxx/content/post_3807664.html)]
- [*IEEE ICIP 2025*] **MCM** 多智能体协同的中医多模态诊断框架（ICIP 2025） [上海计算机软件技术开发中心] [[代码](https://github.com/JerryMazeyu/MCM)] [[正式发表](https://doi.org/10.1109/icip55913.2025.11084334)]
- [*arXiv*] **Ladder-base (GRPO-TCM)** TCM-Ladder团队提出的首个GRPO强化学习对齐中医LLM。arXiv PDF 署名密苏里大学与上海中医药大学等 [密苏里大学，上海中医药大学等] [[论文](https://arxiv.org/abs/2510.17402)]
- [*IEEE BIBM 2025*] **ChatGLM-FGIDs-TCM** 知识融合的ChatGLM中医临床决策支持模型，面向功能性胃肠病（FGIDs） [中国医学科学院/北京协和医学院] [[DOI](https://doi.org/10.1109/BIBM66473.2025.11356283)]
- [*arXiv*] **BenCao（指令微调本草助手）** 基于ChatGPT自然语言指令对齐的中医多模态助手，对接舌象API与知识库，部署于GPTs Store（区别于华驼/本草）。arXiv HTML 署名密苏里大学与上海中医药大学等 [密苏里大学，上海中医药大学等] [[论文](https://arxiv.org/abs/2510.17415)]

</details>

<details>
<summary>2024 · 9</summary>

- [*Scientific Reports*] **CPMI-ChatGLM** CPMI-ChatGLM 在 ChatGLM-6B 上微调，面向中成药说明书问答。原论文比较 P-Tuning v2 和 LoRA，第 11 页列出说明书标注来源和项目地址。权重下载与许可仍待确认。 [安徽中医药大学，中国中医科学院安徽中医药计算机应用研究所] [[DOI](https://doi.org/10.1038/s41598-024-56874-w)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38493251/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10944515/)]
- **智赋岐黄天功** 智赋岐黄的“天功”产品页介绍了医案、四诊设备和体质辨识之间的关系，另有团队与技术合作说明。 [智赋岐黄，哈尔滨工业大学] [[官网](https://qihuang-ai.com/ai-platform/tiangong)] [[网站](https://qihuang-ai.com/about)]
- **数智本草** 天士力和华为云发布的“数智本草”将语言问答与分子计算放在同一项目中，面向中药文献检索、知识整理和药物研发研究。 [天士力，华为云] [[新闻](https://www.news.cn/politics/20240509/be28f085474b45fd9d6829766195568d/c.html)] [[网站](https://tjdsj.tjcac.gov.cn/tjsg/hyzx/202405/t20240523_6632807.html)] [[官网](https://www.huawei.com/cn/huaweitech/publication/202503/pioneer-developers-of-huaweicloud)]
- **数智岐黄** **数智岐黄**由华东师范大学联合上海中医药大学等研发，1.0提供中医药问答、健康咨询和知识图谱交互，2.0升级为覆盖中西药数据的多模态大模型。 [华东师范大学，上海中医药大学，临港实验室] [[官网](https://www.ecnu.edu.cn/info/1426/65503.htm)] [[网站](https://www.shanghai.gov.cn/nw4411/20240120/1a19dcf117f7430b971db72e53ed4d9b.html)] [[新闻](https://hub.baai.ac.cn/view/41476)]
- **天河·灵枢** 国家超级计算天津中心与天津中医药大学等单位合作开发“天河·灵枢”。院校发布资料区分以针灸为起点的 1.0 和拓展到多个科室的 2.0。 [国家超级计算天津中心，天津中医药大学，现代中医药海河实验室] [[网站](https://www.tjutcm.edu.cn/info/1047/2084.htm)] [[官网](https://www.nscc-tj.cn/xwxq.php?id=628)] [[新闻](https://www.tjlgbj.gov.cn/tjlgb/system/2025/08/09/030003838.shtml)]
- **大数中医 (BigDataTCM)** 河南工业大学复杂性科学研究院与阿帕斯联合研发的中医垂直领域大模型（34B），提供医疗问答、诊断支持与中医知识服务 [河南工业大学] [[代码](https://github.com/HAUT-CS/BigDataTCM)]
- **大医金匮** 中科闻歌与中国中医科学院合作的“大医金匮”把中医问答、医案和健康管理接在一起。公开材料分别介绍了中医模型和可交互的健康管理平台。 [中科闻歌，中国中医科学院] [[项目介绍](https://www.wenge.com/cityMini/site/a/202511/19/details_53_4793.html)] [[发布报道](https://www.wenge.com/cityMini/site/a/202511/19/details_53_4862.html)] [[网站](https://tcm.wenge.com/)]
- **仲思** 招联的“仲思”与高校和医院合作，面向知识问答和问诊病历生成。发布报道介绍了深圳基层医疗场景中的使用方式。 [招联消费金融，中山大学，广州中医药大学深圳医院] [[新闻](https://www.stcn.com/article/detail/1454029.html)]
- [*Computer Methods and Programs in Biomedicine Update*] **TCM-GPT** 面向中医领域自适应的高效预训练大模型。期刊元数据署名北京邮电大学与伦敦大学学院 [北京邮电大学，伦敦大学学院] [[DOI](https://doi.org/10.1016/j.cmpbup.2024.100158)] [[论文](https://arxiv.org/abs/2311.01786)]

</details>

<details>
<summary>2023 · 2</summary>

- **黄帝 (HuangDi)** 基于 Ziya-LLaMA-13B 的中医古籍知识问答大模型，预训练融合 22 本"十三五"中医教材与中医网站语料，古籍指令数据 SFT（图书馆论坛 2024 报道） [南京大学, 郑州大学] [[代码](https://github.com/Zlasejd/HuangDI)]
- **岐黄问道** 南京大经中医发布的“岐黄问道”把中医知识图谱用于问答和辨证辅助。发布会上还介绍了模型的训练过程和应用场景。 [南京大经中医药信息技术有限公司] [[新闻](https://js.cnr.cn/rdzt/qnjs/qnjsgdxw/20230801/t20230801_526358407.shtml)]

</details>


</details>

<details>
<summary>通用中文医疗模型，常当底座或对照（33）</summary>

<details>
<summary>2026 · 3</summary>

- [*Hugging Face*] **华佗 GPT 视觉模型第二代** 华佗 GPT 视觉模型第二代先用医学图文对训练，再用强化学习改进图像问答。团队发布了 8B、27B 两种模型和一款评分模型。作者限定为学术研究，禁止用于分诊、诊断和治疗决策。 [FreedomIntelligence] [[作者项目](https://github.com/FreedomIntelligence/HuatuoGPT-Vision-2)] [[作者引用论文](https://openreview.net/forum?id=0BXKsjKlFJ)] [[预训练资料](https://huggingface.co/datasets/FreedomIntelligence/PubMedVision-Plus)] [[强化学习资料](https://huggingface.co/datasets/FreedomIntelligence/PubMedVision-RL)] [[8B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-8B)] [[版本 344c6ed0](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-8B/tree/344c6ed0acd7793224b239fd5c64f1afd9cd496c)] [[27B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-27B)] [[版本 62cd157a](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-27B/tree/62cd157ac55bb53db4d96f47f3b41ee57b2e561f)] [[评分模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-Grader)] [[版本 6c689230](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-Grader/tree/6c689230e0cccaa8ec5c57f96a34cc625be41db8)]
- [*arXiv*] **百川-M3 (Baichuan-M3)** 百川 M3 在 Qwen3-235B-A22B 上训练，研究如何在医疗对话中主动追问并减少编造。标准版列出 95 个主要分片和一份加快生成的辅助权重，四位量化版列出 25 个分片。 [百川智能] [[论文](https://arxiv.org/abs/2602.06570)] [[代码](https://github.com/baichuan-inc/Baichuan-M3-235B)] [[模型](https://huggingface.co/baichuan-inc/Baichuan-M3-235B)] [[版本 03a1fd5e](https://huggingface.co/baichuan-inc/Baichuan-M3-235B/tree/03a1fd5e4d5045b175cd850c576b1f92b335261e)] [[235B 四位量化](https://huggingface.co/baichuan-inc/Baichuan-M3-235B-GPTQ-INT4)] [[版本 a48aeb5d](https://huggingface.co/baichuan-inc/Baichuan-M3-235B-GPTQ-INT4/tree/a48aeb5d1f7c46d630ada879c1182428a643f639)] [[预印本登记](https://doi.org/10.48550/arxiv.2602.06570)]
- [*arXiv*] **华佗 GPT 第三代** 华佗 GPT 第三代用 OnePO 直接训练医学推理能力。9B 和 27B 版分别基于 Qwen3.5-9B 和 Qwen3.8-27B，另有 8B 评分模型。3 月发布的同名 8B、32B 和盘古 7B 在说明中采用 SeedRL，复现实验时应注明版本。 [FreedomIntelligence] [[作者项目](https://github.com/FreedomIntelligence/HuatuoGPT-3)] [[技术报告](https://arxiv.org/abs/2610.05966)] [[OnePO 方法](https://openreview.net/forum?id=M8eyUQldfx)] [[训练资料](https://huggingface.co/datasets/FreedomIntelligence/OnePO-Medical-20K)] [[OnePO 9B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B)] [[版本 6870b60e](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B/tree/6870b60e54d41cfef88ab36478d9d15d4b9bd7bc)] [[OnePO 27B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B)] [[版本 e759ddae](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B/tree/e759ddae4d3ccaabd7b9e303791f8c867d443215)] [[8B 评分模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-Grader-8B)] [[版本 8b17b10d](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-Grader-8B/tree/8b17b10df7d80a9401a8d4207686dbbacd956bc9)] [[早期 8B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B)] [[版本 507f63a1](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B/tree/507f63a1d7f09e1baeb1dba11cee2e5944062377)] [[早期 32B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-32B)] [[版本 2f080fed](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-32B/tree/2f080fedb7d9cffa33b555f7d42563fa44960fec)] [[早期 Pangu 7B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu)] [[版本 e640e950](https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-7B-Pangu/tree/e640e950369b0a75c62a8d04a4754e1e4d2a52f4)] [[预印本登记](https://doi.org/10.48550/arxiv.2610.05966)]

</details>

<details>
<summary>2025 · 4</summary>

- [*arXiv*] **百川-M2 (Baichuan-M2)** 百川 M2 在 Qwen2.5-32B 上结合自动检查与强化学习，研究医学推理。标准版含 14 个主要分片，四位量化版有四个。两版各有一份用于加快生成的辅助模型权重。 [百川智能] [[论文](https://arxiv.org/abs/2509.02208)] [[代码](https://github.com/baichuan-inc/Baichuan-M2-32B)] [[模型](https://huggingface.co/baichuan-inc/Baichuan-M2-32B)] [[版本 360f684d](https://huggingface.co/baichuan-inc/Baichuan-M2-32B/tree/360f684d3cd527a4ef986c54071015eb0e6def58)] [[32B 四位量化](https://huggingface.co/baichuan-inc/Baichuan-M2-32B-GPTQ-Int4)] [[版本 babed715](https://huggingface.co/baichuan-inc/Baichuan-M2-32B-GPTQ-Int4/tree/babed7159ff26cb3682ce9ef7c3d82a008015ed8)] [[预印本登记](https://doi.org/10.48550/arxiv.2509.02208)]
- [*arXiv*] **百川-M1 (Baichuan-M1)** 百川 M1 的 14B 基础版和指令版各提供六个权重分片。团队报告用约 20 万亿个词元从头训练，资料覆盖医学与通用领域。模型采用专门的社区许可，商业使用需另行联系许可方。 [百川智能] [[论文](https://arxiv.org/abs/2502.12671)] [[代码](https://github.com/baichuan-inc/Baichuan-M1-14B)] [[模型](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Instruct)] [[Base](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Base)] [[版本 c1798dfc](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Instruct/tree/c1798dfc9dab0270eb10180a0611cb607d5276d2)] [[版本 f64d3030](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Base/tree/f64d3030590d6c28c46c6cd44d046d57522cca0c)] [[预印本登记](https://doi.org/10.48550/arxiv.2502.12671)]
- **太一2 (Taiyi-2)** 太一二代改用 GLM4-9B。两个平台上的四个权重分片同名、同大小且 SHA-256 一致。项目说明引用的 JAMIA 论文介绍第一代太一。 [大连理工大学] [[模型](https://huggingface.co/DUTIR-BioNLP/Taiyi2-chat)] [[代码](https://github.com/DUTIR-BioNLP/Taiyi-LLM)] [[版本 0acea94f](https://huggingface.co/DUTIR-BioNLP/Taiyi2-chat/tree/0acea94f3cacf55f9a66d41aa8373b4a2aea41d1)] [[ModelScope](https://modelscope.cn/models/DUTIRbionlp/Taiyi2-chat)]
- [*arXiv*] **卫宁WiNGPT3** 卫宁第三代医疗推理模型（32B，底座Qwen2.5），多阶段SFT+RL与长思维链，对接WiNEX医院流程；技术报告和代码已公开，权重未核验可下载 [卫宁健康] [[论文](https://arxiv.org/abs/2505.17387)] [[代码](https://github.com/winninghealth/WiNGPT3)]

</details>

<details>
<summary>2024 · 6</summary>

- [*arXiv*] **明医 (MING)** 中文医疗问诊大模型 MING，以稀疏 LoRA 混合专家（MING-MoE）增强医疗多任务学习能力（arXiv 2024） [上海交通大学] [[论文](https://arxiv.org/abs/2404.09027)] [[相关 MedCare](https://aclanthology.org/2024.findings-emnlp.619/)] [[代码](https://github.com/MediaBrain-SJTU/MING)]
- [*JAMIA*] **太一 (Taiyi)** 太一是基于 Qwen-7B 的中英双语生物医学模型。Hugging Face 的 Safetensors 和 PyTorch 版本各有八个分片。ModelScope 的八个 PyTorch 分片与前者对应文件的 SHA-256 一致。 [大连理工大学] [[DOI](https://doi.org/10.1093/jamia/ocae037)] [[代码](https://github.com/DUTIR-BioNLP/Taiyi-LLM)] [[模型](https://huggingface.co/DUTIR-BioNLP/Taiyi-LLM)] [[版本 0973d98a](https://huggingface.co/DUTIR-BioNLP/Taiyi-LLM/tree/0973d98a6a923fe531093b3f8989435d51a9b28a)] [[ModelScope](https://modelscope.cn/models/DUTIRbionlp/Taiyi-LLM)]
- [*arXiv*] **华佗GPT-o1 (HuatuoGPT-o1)** 华佗 GPT-o1 用有明确答案的医学题训练推理模型，发布了 7B、8B、70B 和 72B 四版，另有两款 3B 模型检查答案。70B 版的说明文字和元数据对基础模型大小的记录不一致。 [香港中文大学(深圳)，深圳市大数据研究院] [[论文](https://arxiv.org/abs/2412.18925)] [[代码](https://github.com/FreedomIntelligence/HuatuoGPT-o1)] [[模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-7B)] [[推理训练数据](https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT)] [[可核对答案的题目](https://huggingface.co/datasets/FreedomIntelligence/medical-o1-verifiable-problem)] [[版本 6487c807](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-7B/tree/6487c8071a3f87702a6816ba7a09f38921b685ed)] [[8B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-8B)] [[版本 afc8b260](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-8B/tree/afc8b260e5b3dee9233863cf2de3080f3094442a)] [[70B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-70B)] [[版本 a10f06ad](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-70B/tree/a10f06ad04115c5205da2cf63b2e06b5e9d13ac9)] [[72B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-72B)] [[版本 6048ce0e](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-72B/tree/6048ce0eb9fd9221d64deef3f9dd6d0597b00b2f)] [[Llama 3B 评分模型](https://huggingface.co/FreedomIntelligence/medical_o1_verifier_3B)] [[版本 c285f67f](https://huggingface.co/FreedomIntelligence/medical_o1_verifier_3B/tree/c285f67f186cebb61d70950af1576dc2d52e4cba)] [[Qwen 3B 评分模型](https://huggingface.co/FreedomIntelligence/medical_o1_verifier_3B_Qwen2.5)] [[版本 b0f125ac](https://huggingface.co/FreedomIntelligence/medical_o1_verifier_3B_Qwen2.5/tree/b0f125acead08f5cdce284dbb7e94fe26f30d964)] [[预印本登记](https://doi.org/10.48550/arxiv.2412.18925)]
- [*arXiv*] **华佗GPT-Vision (HuatuoGPT-Vision)** 华佗 GPT-Vision 用医学图像与文字训练多模态问答模型。7B 和 34B 各有原始发布与 Transformers 版本。团队还列出基于 Qwen2.5-VL 的 7B 版和 8B 视觉对齐权重。 [香港中文大学(深圳)，深圳市大数据研究院] [[论文](https://arxiv.org/abs/2406.19280)] [[代码](https://github.com/FreedomIntelligence/HuatuoGPT-Vision)] [[模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B-Qwen2.5VL)] [[视觉训练资料](https://huggingface.co/datasets/FreedomIntelligence/PubMedVision)] [[多模态评测](https://huggingface.co/datasets/FreedomIntelligence/Medical_Multimodal_Evaluation_Data)] [[7B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B)] [[版本 34dfcdbb](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B/tree/34dfcdbb7728ff38da865839f342b88c4cf6ef39)] [[34B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-34B)] [[版本 0f77069c](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-34B/tree/0f77069c398c8ffd0cbe41618c157f999b23052e)] [[7B-hf](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B-hf)] [[版本 a092ca65](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B-hf/tree/a092ca6536fe74015770f603e24b4e1538f0f2ac)] [[34B-hf](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-34B-hf)] [[版本 18c30267](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-34B-hf/tree/18c3026786404c72b01877de4f4bb0b1f63104b5)] [[版本 451ac324](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B-Qwen2.5VL/tree/451ac32400e36cfd07b41b62cbe63e6894895b38)] [[8B-Alignment](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-8B-Alignment)] [[版本 eb401a54](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-8B-Alignment/tree/eb401a54aad4dc49c0bf4b59d660d06a85e8af40)] [[预印本登记](https://doi.org/10.48550/arxiv.2406.19280)]
- [*ACL*] **ChiMed-GPT** 中科大等团队训练的中文医疗模型。ACL 2024 正式论文表 2 把训练材料分成文档、问答、对话和偏好样本。第三方发布的 GGUF 另记为 1.0 版的量化文件。 [中国科学技术大学，华盛顿大学，粤港澳大湾区数字经济研究院] [[正式发表](https://aclanthology.org/2024.acl-long.386/)] [[正式版 DOI](https://doi.org/10.18653/v1/2024.acl-long.386)] [[论文](https://arxiv.org/abs/2311.06025)] [[代码](https://github.com/synlp/ChiMed-GPT)] [[模型](https://huggingface.co/SYNLP/ChiMed-GPT-1.0)] [[量化版](https://huggingface.co/capricornstone/ChiMed-GPT-1.0-Q4_K_M-GGUF/tree/aa474ea13c21895cb9756f4ff5fb1873e5d28e84)] [[固定版本](https://huggingface.co/SYNLP/ChiMed-GPT-1.0/tree/08526472592ce49ebd1d380ac423ec7045190f32)] [[预印本版本](https://arxiv.org/abs/2311.06025v3)] [[项目版本](https://github.com/synlp/ChiMed-GPT/tree/4b7b31274c1021a907c4ba265269569862bdedd0)]
- [*arXiv*] **Apollo** Apollo 面向包括中文在内的多语种医学问答。作者发布了 0.5B 到 72B 的七种规模，其中四种还有 GGUF 格式。项目按语言提供配套语料和评测入口。 [香港中文大学(深圳)，深圳市大数据研究院] [[论文](https://arxiv.org/abs/2403.03640)] [[代码](https://github.com/FreedomIntelligence/Apollo)] [[模型](https://huggingface.co/FreedomIntelligence/Apollo-7B)] [[配套语料](https://huggingface.co/datasets/FreedomIntelligence/ApolloCorpus)] [[配套评测](https://huggingface.co/datasets/FreedomIntelligence/XMedbench)] [[版本 cdcaf229](https://huggingface.co/FreedomIntelligence/Apollo-7B/tree/cdcaf22934b01e9684fb48dce74d81b2af8da86a)] [[0.5B](https://huggingface.co/FreedomIntelligence/Apollo-0.5B)] [[版本 1a57c382](https://huggingface.co/FreedomIntelligence/Apollo-0.5B/tree/1a57c382aa040f76e22a40fdf2953030fcdff7f5)] [[1.8B](https://huggingface.co/FreedomIntelligence/Apollo-1.8B)] [[版本 73072ac1](https://huggingface.co/FreedomIntelligence/Apollo-1.8B/tree/73072ac1c8ec6200f50de8f48a8019fd787faa33)] [[2B](https://huggingface.co/FreedomIntelligence/Apollo-2B)] [[版本 4049fc07](https://huggingface.co/FreedomIntelligence/Apollo-2B/tree/4049fc07e95649c91e86be4458faf935bdc106b8)] [[6B](https://huggingface.co/FreedomIntelligence/Apollo-6B)] [[版本 79341c13](https://huggingface.co/FreedomIntelligence/Apollo-6B/tree/79341c13933692b35ab0937e909d961e6dd51c1d)] [[34B](https://huggingface.co/FreedomIntelligence/Apollo-34B)] [[版本 b3772a94](https://huggingface.co/FreedomIntelligence/Apollo-34B/tree/b3772a948f21f23fc7ceed89613e51d95a37008c)] [[72B](https://huggingface.co/FreedomIntelligence/Apollo-72B)] [[版本 dd07d4ff](https://huggingface.co/FreedomIntelligence/Apollo-72B/tree/dd07d4ff68a51585b92d397a8ba73cc3eafc1b07)] [[0.5B-GGUF](https://huggingface.co/FreedomIntelligence/Apollo-0.5B-GGUF)] [[版本 e572ff2c](https://huggingface.co/FreedomIntelligence/Apollo-0.5B-GGUF/tree/e572ff2cd7e3fae7a228fd870b28d455a1667dfb)] [[2B-GGUF](https://huggingface.co/FreedomIntelligence/Apollo-2B-GGUF)] [[版本 48d372ef](https://huggingface.co/FreedomIntelligence/Apollo-2B-GGUF/tree/48d372efaad68b364a81819b07c30b28e15608d2)] [[6B-GGUF](https://huggingface.co/FreedomIntelligence/Apollo-6B-GGUF)] [[版本 2c062532](https://huggingface.co/FreedomIntelligence/Apollo-6B-GGUF/tree/2c0625327cc0372ee10b3c6b866d99c2a41df91f)] [[7B-GGUF](https://huggingface.co/FreedomIntelligence/Apollo-7B-GGUF)] [[版本 81f89fd9](https://huggingface.co/FreedomIntelligence/Apollo-7B-GGUF/tree/81f89fd9076d5b3b19d5e785bb6f97f01878b43d)] [[预印本登记](https://doi.org/10.48550/arxiv.2403.03640)]

</details>

<details>
<summary>2023 · 20</summary>

- [*arXiv*] **麒麟-Med (Qilin-Med)** 团队把医学知识分阶段加入中文文本模型。项目目录把预训练、指令训练和偏好训练分开，并给出各自的输入文件名。 [北京大学，香港科技大学（广州）等] [[论文](https://arxiv.org/abs/2310.09089)] [[代码](https://github.com/williamliujl/Qilin-Med)] [[数据集](https://huggingface.co/datasets/williamliu/ChiMed)] [[预印本版本](https://arxiv.org/abs/2310.09089v2)] [[项目版本](https://github.com/williamliujl/Qilin-Med/tree/9b96dc6232af1685f46db6d63f7cfc1dee9d6ed6)]
- [*arXiv*] **本草[原名：华驼(HuaTuo)]** 哈工大社会计算与信息检索研究中心做的本草，原来叫华驼。它用中文医学知识做指令微调，论文是 2023 年的 HuaTuo。同组后来又写了知识微调的工作，2025 年 2 月登在 ACM TKDD。 [哈尔滨工业大学] [[论文](https://arxiv.org/abs/2304.06975)] [[相关论文](https://arxiv.org/abs/2309.04175)] [[期刊](https://doi.org/10.1145/3686807)] [[代码](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese)]
- **扁鹊-2 (BianQue-2)** 扁鹊 2.0 在 ChatGLM-6B 上训练中文医疗对话，研究模型怎样追问并根据上下文作答。目录列出三个权重分片。作者明确限于非商业研究。 [华南理工大学，广东省数字孪生人重点实验室] [[代码](https://github.com/scutcyr/BianQue)] [[模型](https://huggingface.co/scutcyr/BianQue-2)] [[版本 e03d0191](https://huggingface.co/scutcyr/BianQue-2/tree/e03d019157e7f8480f3df1c56bda53b1b2d5360a)]
- [*arXiv*] **扁鹊 (BianQue)** 扁鹊 1.0 在 ChatYuan-large-v2 上联合训练指令回答与多轮追问。发布页有一份模型权重。2.0 改用 ChatGLM-6B，两版所需的基础模型和使用条款有差异。 [华南理工大学，广东省数字孪生人重点实验室] [[代码](https://github.com/scutcyr/BianQue)] [[论文](https://arxiv.org/abs/2310.15896)] [[1.0 权重](https://huggingface.co/scutcyr/BianQue-1.0)] [[版本 ff60a237](https://huggingface.co/scutcyr/BianQue-1.0/tree/ff60a237bb50a8b4c7f8fb6f896957ea821bfbe4)] [[预印本登记](https://doi.org/10.48550/arxiv.2310.15896)]
- **孙思邈 (Sunsimiao)** 孙思邈的 Qwen2-7B 版列出九个权重分片。早期 Baichuan-7B 版提供合并后的两个分片，也可查到两份大小不同的微调权重。旧版和新版需分别核对许可。 [华东理工大学] [[代码](https://github.com/X-D-Lab/Sunsimiao)] [[Qwen2-7B 版](https://modelscope.cn/models/X-D-Lab/Sunsimiao-Qwen2-7B)] [[0.1M 对话版](https://modelscope.cn/models/thomas/Sunsimiao-01M-Chat)] [[0.1M 微调权重](https://modelscope.cn/models/thomas/Sunsimiao-01M-Chat-lora)] [[早期微调权重](https://modelscope.cn/models/thomas/Sunsimiao_lora)]
- **启真医学大模型 (QiZhenGPT)** 中文医疗场景、药品知识问答、优化疾病、手术、检验等 [浙江大学] [[代码](https://github.com/CMKRG/QiZhenGPT)]
- **卫宁WiNGPT2** 卫宁的 WiNGPT2 基于通义千问，面向医学问答与多轮对话。14B 和 7B 两版分别列出六个和四个权重分片。项目还要求遵守所用千问版本的条款。 [卫宁健康] [[模型](https://huggingface.co/winninghealth/WiNGPT2-14B-Chat)] [[7B](https://huggingface.co/winninghealth/WiNGPT2-7B-Chat)] [[代码](https://github.com/winninghealth/WiNGPT2)] [[版本 89235168](https://huggingface.co/winninghealth/WiNGPT2-14B-Chat/tree/892351684fec04922817b0e441df39784456d500)] [[版本 e059bb97](https://huggingface.co/winninghealth/WiNGPT2-7B-Chat/tree/e059bb9781b40c2f728c1d12c46c3923456f0632)]
- [*arXiv*] **华佗GPT-II (HuatuoGPT-II)** 华佗 GPT 第二代的 7B、13B 版基于 Baichuan2，34B 版基于 Yi。项目还提供 7B 和 34B 的四位、八位量化权重，并公开了评测用的 480 道执业药师中药学试题。 [香港中文大学(深圳)，深圳市大数据研究院] [[论文](https://arxiv.org/abs/2311.09774)] [[代码](https://github.com/FreedomIntelligence/HuatuoGPT-II)] [[模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B)] [[预训练指令](https://huggingface.co/datasets/FreedomIntelligence/HuatuoGPT2-Pretraining-Instruction)] [[监督微调](https://huggingface.co/datasets/FreedomIntelligence/HuatuoGPT2-SFT-GPT4-140K)] [[中药学考试题](https://huggingface.co/datasets/FreedomIntelligence/2023_Pharmacist_Licensure_Examination-TCM_track)] [[版本 1490cc91](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B/tree/1490cc91a93d2d0d2fdc9d3681bc1c5099cde163)] [[13B](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-13B)] [[版本 02ec6423](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-13B/tree/02ec64234b0a44e2484e1e6ff5ee542d91f7d40f)] [[34B](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B)] [[版本 2529bc0a](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B/tree/2529bc0a0aec119e67fcedac306b5053b3b0a453)] [[7B-4bits](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B-4bits)] [[版本 f24e8742](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B-4bits/tree/f24e874220a47a67a829c219ecb6ed258adc965f)] [[7B-8bits](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B-8bits)] [[版本 e5e08e97](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B-8bits/tree/e5e08e97c2ec2f87c9807f01a90e66a0c2d0904d)] [[34B-4bits](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B-4bits)] [[版本 8b19a704](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B-4bits/tree/8b19a704bdba22f4cefb324e7a0c30c164254497)] [[34B-8bits](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B-8bits)] [[版本 f2c062da](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-34B-8bits/tree/f2c062da4dfe9980bc152a984f1a43ffb0971a5c)] [[预印本登记](https://doi.org/10.48550/arxiv.2311.09774)]
- [*Findings of EMNLP 2023*] **华佗GPT** 华佗 GPT 的 7B 版使用 Baichuan-7B。13B 版只提供相对原模型的改动，需与 Ziya-LLaMA-13B-Pretrain-v1 合并使用。团队另行发布了给回答打分的 7B 模型和微调资料。 [香港中文大学(深圳)，深圳市大数据研究院] [[DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.725)] [[论文](https://aclanthology.org/2023.findings-emnlp.725/)] [[代码](https://github.com/FreedomIntelligence/HuatuoGPT)] [[微调数据](https://huggingface.co/datasets/FreedomIntelligence/HuatuoGPT-sft-data-v1)] [[7B](https://huggingface.co/FreedomIntelligence/HuatuoGPT-7B)] [[版本 67f06036](https://huggingface.co/FreedomIntelligence/HuatuoGPT-7B/tree/67f0603659ec598cb72c700fa15434408488f7bd)] [[13B 差分权重](https://huggingface.co/FreedomIntelligence/HuatuoGPT-13b-delta)] [[版本 4960978c](https://huggingface.co/FreedomIntelligence/HuatuoGPT-13b-delta/tree/4960978c68a8b338ea3115c3b453aae338464b10)] [[7B 奖励模型](https://huggingface.co/FreedomIntelligence/HuatuoGPT-reward-model-7B)] [[版本 b8331632](https://huggingface.co/FreedomIntelligence/HuatuoGPT-reward-model-7B/tree/b83316321b349ccca1c0d2aef0256d6af86861ea)]
- [*Findings of EMNLP 2023*] **SoulChat** SoulChat 在 ChatGLM-6B 上微调，研究多轮对话中的倾听、共情与安慰。作者提供三个权重分片和配套论文，将项目用途限定为非商业研究。 [华南理工大学，广东省数字孪生人重点实验室] [[论文](https://arxiv.org/abs/2311.00273)] [[代码](https://github.com/scutcyr/SoulChat)] [[模型](https://huggingface.co/scutcyr/SoulChat)] [[版本 aac9e279](https://huggingface.co/scutcyr/SoulChat/tree/aac9e2792191bc37cc43d952fb450c495de715bb)] [[DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.83)] [[出版方](https://aclanthology.org/2023.findings-emnlp.83)] [[预印本登记](https://doi.org/10.48550/arxiv.2311.00273)]
- [*arXiv*] **Qilin-Med-VL 中文医学图像问答模型** 研究先让模型学会把医学图像与文字对应起来，再用指令训练它描述图像、回答问题。项目列出两个权重版本，可作通用中文医疗对照。 [[论文](https://arxiv.org/abs/2310.17956)] [[核对版本](https://arxiv.org/abs/2310.17956v2)] [[代码](https://github.com/williamliujl/Qilin-Med-VL)] [[代码版本](https://github.com/williamliujl/Qilin-Med-VL/tree/05d04ae9b82470fe6ce45e94fa68b14174736a76)] [[模型](https://huggingface.co/williamliu/Qilin-Med-VL)] [[Chat](https://huggingface.co/williamliu/Qilin-Med-VL-Chat)] [[数据集](https://huggingface.co/datasets/williamliu/ChiMed-VL)]
- **PULSE** PULSE 的 7B 和 20B 版分别在 BLOOMZ-7b1-mt 和 InternLM-20B 上微调。两版都提供 PyTorch 和 Safetensors 两种文件格式。作者对权重采用 AGPL-3.0，对程序采用 Apache-2.0。 [上海人工智能实验室] [[代码](https://github.com/openmedlab/PULSE)] [[模型](https://huggingface.co/OpenMEDLab/PULSE-7bv5)] [[权重许可](https://github.com/openmedlab/PULSE/blob/main/MODEL_LICENSE)] [[程序许可](https://github.com/openmedlab/PULSE/blob/main/LICENSE)] [[版本 48a0fb09](https://huggingface.co/OpenMEDLab/PULSE-7bv5/tree/48a0fb094e3ea51aa5341415377e9a880778fe2d)] [[20B v5](https://huggingface.co/OpenMEDLab/PULSE-20bv5)] [[版本 29198eb5](https://huggingface.co/OpenMEDLab/PULSE-20bv5/tree/29198eb50e300192760c714da0104ca0882745c1)]
- **MedicalGPT** 开源中文医疗LLM训练框架（预训练/SFT/RLHF/DPO），也被大量中医微调实验当作基线实现 [[代码](https://github.com/shibing624/MedicalGPT)]
- [*arXiv*] **IvyGPT** 基于 LLaMA 的中文医疗问答模型，用高质量医患 QA 与 RLHF 微调，CMB 论文对照列表中的开源基线。arXiv PDF 署名澳门理工大学 [澳门理工大学] [[论文](https://arxiv.org/abs/2307.10512)] [[代码](https://github.com/Ivy0529/IvyGPT)]
- [*arXiv*] **DoctorGLM** 基于ChatGLM-6B的早期开源中文问诊模型，用多科室医患数据做LoRA/P-Tuning，常出现在2023年中文医疗对照表。arXiv HTML 署名上海科技大学、联影智能、复旦大学华山医院等 [上海科技大学，联影智能等] [[论文](https://arxiv.org/abs/2304.01097)] [[代码](https://github.com/xionghonglin/DoctorGLM)]
- [*arXiv*] **DISC-MedLLM** 复旦团队在 Baichuan-13B 上训练中文问诊对话模型，结合重写的医患对话和知识图谱问答。公开训练集不含人工筛选的行为偏好数据。 [复旦大学] [[论文](https://arxiv.org/abs/2308.14346)] [[代码](https://github.com/FudanDISC/DISC-MedLLM)] [[模型](https://huggingface.co/Flmc/DISC-MedLLM)] [[数据集](https://huggingface.co/datasets/Flmc/DISC-Med-SFT)] [[项目说明](https://github.com/FudanDISC/DISC-MedLLM/blob/7e84ece91eb2eebcf0fef336b754510d3ac8c7bb/README.md)] [[固定版本](https://huggingface.co/Flmc/DISC-MedLLM/tree/c63decba7cb81129fba4157e1d2cc86eca3da44f)] [[预印本版本](https://arxiv.org/abs/2308.14346v1)]
- [*arXiv*] **ClinicalGPT** ClinicalGPT 在病历、医学知识、考试题和多轮咨询等资料上微调。作者提供中文基础版的 16 个权重分片，明确要求仅用于研究，禁止商业和临床用途。 [北京邮电大学] [[论文](https://arxiv.org/abs/2306.09968)] [[模型](https://huggingface.co/medicalai/ClinicalGPT-base-zh)] [[版本 dbbea8f6](https://huggingface.co/medicalai/ClinicalGPT-base-zh/tree/dbbea8f6ace2c98d1657825a0291c36cd17c5f78)] [[预印本登记](https://doi.org/10.48550/arxiv.2306.09968)]
- **ChatMed** ChatMed-Consult 的 LoRA 微调权重需配合 Chinese-LLaMA-Alpaca-Plus-LoRA-7B 使用。模型说明称训练用了 50 万余条在线问答，公开数据卡列出 110,113 条。两处统计范围尚未对齐。中医分支另见神农项目。 [华东师范大学] [[代码](https://github.com/michael-wzhu/ChatMed)] [[模型](https://huggingface.co/michaelwzhu/ChatMed-Consult)] [[问答数据](https://huggingface.co/datasets/michaelwzhu/ChatMed_Consult_Dataset)] [[中医分支](https://github.com/michael-wzhu/ShenNong-TCM-LLM)] [[版本 d7be8b5a](https://huggingface.co/michaelwzhu/ChatMed-Consult/tree/d7be8b5a66407ed4af07585a7cb1531e7910604b)]
- **ChatGLM-Med** 哈工大SCIR用中文医学知识图谱指令微调的ChatGLM-6B，与本草/华驼同源数据，CMB常用对照 [哈尔滨工业大学] [[代码](https://github.com/SCIR-HI/Med-ChatGLM)]
- **CareGPT** 开源中文医疗LLM全流程训练框架（预训练到DPO）与配套权重，常被复现中文医疗微调。README 写明由澳门理工大学应用科学学院完成 [澳门理工大学] [[代码](https://github.com/WangRongsheng/CareGPT)]

</details>


</details>

<details>
<summary>闭源中文医疗产品，无核验权重（4）</summary>

- **讯飞星火医疗** 科大讯飞的星火医疗大模型X1，2025年3月发布，用在讯飞晓医上。报道里的测试数据来自讯飞晓医、智医助理等真实场景。 [科大讯飞] [[官网](https://www.xunfeihealthcare.com/)] [[新闻](https://www.cn-healthcare.com/article/20250303/wap-content-585822.html)]
- **蚂蚁阿福 / 蚂蚁医疗大模型** 2024年7月5日，支付宝在世界人工智能大会发布多模态医疗大模型，基座是百灵，能看药品、报告和影像。2025年12月15日，健康应用AQ升级为蚂蚁阿福，可以拍皮肤、检查报告和药盒来问。 [蚂蚁集团] [[官网](https://www.antafu.com/)] [[新闻稿](https://www.antgroup.com/news-media/press-releases/1720166400000)] [[新闻](https://www.antgroup.com/news-media/press-releases/1765785600000)]
- **腾讯混元医疗** 腾讯健康基于混元的闭源医疗大模型，覆盖问答、导诊、病历与影像；天衍实验室发布，无公开权重 [腾讯] [[官网](https://healthcare.tencent.com/)] [[新闻](https://healthcare.tencent.com/news/1603)]
- [*Sci China Life Sci*] **盘古药物分子大模型 (PanGu Drug Model)** 华为云与中科院上海药物所的闭源分子预训练模型（约17亿小分子），做属性预测/生成/优化；数智本草曾以其为底座之一 [华为云，中国科学院上海药物研究所] [[DOI](https://doi.org/10.1007/s11427-022-2239-y)] [[官网](https://www.huaweicloud.com/cases/pgyw.html)]

</details>

<details>
<summary>日韩汉方 / 韩医模型与系统（1）</summary>

- **KAMPO LLM** 官网仍开：VARYTEX 与日本东洋医学会合作的闭源汉方 API；页面写明 471 题评测 Pro 97.4%、Flash 92.1%，无公开权重 [VARYTEX，日本东洋医学会] [[官网](https://kampollm.varytex.co.jp/)]

</details>

<details>
<summary>Hugging Face 上的其他尺寸和 GGUF（87）</summary>

- **Qwen 韩医问答与古籍翻译适配器** · `仅增量权重` · `APACHE 2.0` — Qwen3.8-27B 与 Qwen4-35B-A3B 各配两版韩医 LoRA。第二版增加教材处方与药材问答，划分时还排除了评测处方的加减方和合方。 [[Qwen3.8-27B v2](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2)] [[Qwen3.8-27B v2 版本](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2/tree/ef4250a3669809963ebdb996ce457e8705315354)] [[Qwen4-35B-A3B v2](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2)] [[Qwen4-35B-A3B v2 版本](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2/tree/9f27f26bccffd39ea94f649551dff24e7e339a45)] [[Qwen3.8-27B v1](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora)] [[Qwen3.8-27B v1 版本](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora/tree/0e3e9212ba9e8c7690f21a4eb0247a92b0cb7179)] [[Qwen4-35B-A3B v1](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora)] [[Qwen4-35B-A3B v1 版本](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora/tree/1a2824dfdbbc3260d896dcbf508eafd874ab5800)] [[报告](https://doi.org/10.5281/zenodo.25782961)] [[训练集](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)]
- **MedGemma 2 韩医问答与古籍翻译适配器** · `仅增量权重` — 两套微调权重分别用于 MedGemma 2 的 E4B 与 26B-A4B 版本，训练材料来自第一版韩医语料。作者只调整了语言模型的部分参数，图像和音频编码器保持不变。 [[medgemma-2-26B-A4B-it v1](https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora)] [[medgemma-2-26B-A4B-it v1 版本](https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora/tree/101722328d19fc0a613e860bcd791f1409cee497)] [[medgemma-2-E4B-it v1](https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora)] [[medgemma-2-E4B-it v1 版本](https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora/tree/8ba710bcf325226acd16234a0ddf776939bfe552)] [[报告](https://doi.org/10.5281/zenodo.25782961)] [[训练集](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)] [[底座条件](https://developers.google.com/health-ai-developer-foundations/terms)]
- **Gemma 4 韩医问答与古籍翻译适配器** · `仅增量权重` · `APACHE 2.0` — 这组韩医 LoRA 覆盖 Gemma 4 的 12B、26B-A4B 和 31B 三个底座。31B 同时提供两版训练结果，两版留出题目有变化，不能直接对比生成任务的分数。 [[gemma-4-31B-it v2](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2)] [[gemma-4-31B-it v2 版本](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2/tree/ba26dfa303b0d983cf70812573c168db76427dc6)] [[gemma-4-12B-it v1](https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora)] [[gemma-4-12B-it v1 版本](https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora/tree/6e5b1d35446ac683672f07c63ed6693b92193457)] [[gemma-4-26B-A4B-it v1](https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora)] [[gemma-4-26B-A4B-it v1 版本](https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora/tree/ccf69fcb21dd83c7d781f938ee12671af25bf356)] [[gemma-4-31B-it v1](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora)] [[gemma-4-31B-it v1 版本](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora/tree/46fe94af86cdc11b6810747cbe297e2062ebd0bc)] [[报告](https://doi.org/10.5281/zenodo.25782961)] [[训练集](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)]
- **知微 ZhiWei-TCM 0.8B** · `权重可见` — 知微 0.8B 基于 Qwen3.5-0.8B，可单独运行，也可辅助另一模型预测后续词。原团队分别提供 Safetensors 权重和 F16、Q8_0 两种 GGUF 文件，标注 CC BY-NC-SA 4.0。 [[模型](https://huggingface.co/JayShen0507/ZhiWei-TCM-0.8B)] [[版本 284b8111](https://huggingface.co/JayShen0507/ZhiWei-TCM-0.8B/tree/284b81117f8530d3eb0a55f626e0109fb12c8366)] [[ModelScope](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-0.8B)]
- **知微 ZhiWei-TCM 27B** · `权重可见` — 知微 27B 在 Hugging Face 列出两个原版权重分片和五个 GGUF 文件。ModelScope 的 GGUF 目录列出 24 个文件，部分版本拆成多份。另有与 Qwen3.5-27B 搭配的 LoRA 微调权重。 [[模型](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B)] [[GGUF](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF)] [[LoRA](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-LoRA)] [[版本 aeaec0b3](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B/tree/aeaec0b323fe245a3104a6161f83dbb4f97f30d8)] [[版本 def21db5](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF/tree/def21db586ea23de8fe6c78c0518747499c62de0)] [[版本 9f485960](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-LoRA/tree/9f485960babd25e57eb0ae2c69a57350cca82d2d)] [[ModelScope 27B-GGUF](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-GGUF)] [[ModelScope 27B-LoRA](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-LoRA)]
- **韩医文本问答 · cnupo23 的 Qwen3.8-27B 合并版** · `文件可见` · `APACHE 2.0` — 发布者在 Qwen3.8-27B 上用韩医文本问答做微调，再合并权重。训练用 159,498 条。模型卡只报告验证损失，尚无按题型划分的测试结果。 [[模型](https://huggingface.co/cnupo23/qwen3.8-27b-kiom)] [[底座](https://huggingface.co/Qwen/Qwen3.8-27B)] [[权重版本](https://huggingface.co/cnupo23/qwen3.8-27b-kiom/tree/be5bf572c032c24c84da9523902d6d2c4975f8db)]
- **Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029** · `权重可见` — 发布者用中医文本继续训练 Qwen3.5-9B 的指令版，冻结视觉参数，再把新增参数并回模型。本次训练未新增视觉任务或指令微调。 [[模型](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029)] [[版本 7c660c17](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029/tree/7c660c1793e1811a68bb2af4b121c442476af171)]
- **SHENNONG 神农 · 传统医药文本模型** · `权重可见` — 作者报告用 88,082 条传统医药样例微调 1.5B 版，另有较小的 0.5B 版。模型卡披露了 200 题测试的计分方法与局限，结果仅对应所测版本。第三方另列 12 个 GGUF 文件，含 F16。 [[1.5B](https://huggingface.co/cptlight/shennong-1.5b-sft)] [[0.5B](https://huggingface.co/cptlight/shennong-0.5b-sft)] [[代码](https://github.com/cptlight/shennong)] [[GGUF · mradermacher](https://huggingface.co/mradermacher/shennong-1.5b-sft-GGUF/tree/d1960c43be020499279dab06b7cb674ff66da264)] [[版本 6ace62d7](https://huggingface.co/cptlight/shennong-1.5b-sft/tree/6ace62d7ce633598dbdd49110a9f02daf290cd4e)] [[版本 ad18af24](https://huggingface.co/cptlight/shennong-0.5b-sft/tree/ad18af24b54d314141cd65d0da64a3b486a42074)]
- **汉越医籍翻译 · Qwen3.6-27B 读音辅助版 v2** · `文件可见` — 推理配置增加汉越读音提示。先查 hanviet.json 逐字取音，未收录的字保留原样，再把读音和原句一起交给模型。 [[模型](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2)] [[版本目录](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/tree/9c43729001dc8c7cc0953544f3320fb03b7c5a92)] [[推理设置](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json)]
- **汉越医籍翻译 · Qwen3.6-27B 量化版** · `文件可见` — 推理配置指定将古代医籍、药性歌诀和现代中文译为越南语，保留中医术语的汉越读法。提供 Q4_K_M 和 Q8_0 两种文件。 [[模型](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF)] [[版本目录](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/tree/466f7654c290ccc31862cad6f0e483b19bd3ac70)] [[推理设置](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/blob/466f7654c290ccc31862cad6f0e483b19bd3ac70/inference.json)]
- **TraceMed · 中医问答示例与模型权重** · `权重可见` — 仓库提供 Qwen3 架构的文本生成权重、配置和对话模板，展示辨证、方剂比较及选择题示例。 [[模型](https://huggingface.co/GancaoDoctorAI/TraceMed)] [[版本 bfef0147](https://huggingface.co/GancaoDoctorAI/TraceMed/tree/bfef0147608602d142c04a4b26cc178c6dfb1023)] [[模型配置](https://huggingface.co/GancaoDoctorAI/TraceMed/blob/bfef0147608602d142c04a4b26cc178c6dfb1023/config.json)]
- **Qwen3-8B 中药学问答 LoRA** · `权重可见` — 这份微调权重使用 Unsloth 的四位 Qwen3-8B，LoRA 秩为 32。另一个仓库提供三种合并后的 GGUF 文件。训练涉及教材，复用前需核对原始资料的许可。 [[模型](https://huggingface.co/chenhaodev/tcm-qwen3-8b-lora)] [[GGUF](https://huggingface.co/chenhaodev/tcm-qwen3-8b-gguf)] [[版本 b097e797](https://huggingface.co/chenhaodev/tcm-qwen3-8b-lora/tree/b097e797705988e444bfc87fc3427f69771f4c86)] [[版本 9adbdffc](https://huggingface.co/chenhaodev/tcm-qwen3-8b-gguf/tree/9adbdffcd0dcdd08c472ec48e7e2c53e5ce306c4)]
- **Qwen3-8B 中医体质与基础理论 LoRA** · `仅增量权重` — 项目面向体质分类和中医基础理论。微调权重需要 Unsloth 的四位 Qwen3-8B，LoRA 秩为 16。训练材料与模型文件的许可需分别核实。 [[模型](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-lora)] [[版本 fa4c5f11](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-lora/tree/fa4c5f11d5323bb9539db4457c924f31f2db9638)]
- **华佗视觉模型的舌图增量权重** · `仅增量权重` — 这份舌图模型提供一份微调权重，需与 HuatuoGPT-Vision-7B 配合使用。尚未核实训练数据、评测结果或再使用许可。 [[模型](https://huggingface.co/wwabc/tongue-diagnosis-lora)] [[版本 056c26e5](https://huggingface.co/wwabc/tongue-diagnosis-lora/tree/056c26e52d3d3156dedf705d1ab74d7b0fdedbd3)]
- **TCM-RM-Qwen3-8B 中医临床推理评分模型** · `权重可见` — TCM-RobustSDT 团队用它给缺少专家标准答案的开放题评分。配套项目列出评分规则和评测任务，可用于复查自动评分与专家判断的差异。 [[模型](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B)] [[评测代码](https://github.com/DYJG-research/TCM-RobustSDT)] [[评测数据](https://doi.org/10.6084/m9.figshare.33054974)] [[版本 a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/tree/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e)] [[分片索引 a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/blob/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e/model.safetensors.index.json)]
- **杏核 1 · 《黄帝内经》推理模型** · `权重可见` — 作者基于 Qwen3.5-9B-Instruct 微调，报告训练三轮、195 步。原版完整权重和三种 GGUF 量化文件分别发布。 [[模型](https://huggingface.co/zsyjsld/Xinghe1-9B)] [[版本 a95f92cd](https://huggingface.co/zsyjsld/Xinghe1-9B/tree/a95f92cde25846e3a5cf36fcb9c477499b406d83)] [[模型配置](https://huggingface.co/zsyjsld/Xinghe1-9B/blob/a95f92cde25846e3a5cf36fcb9c477499b406d83/config.json)] [[量化版](https://huggingface.co/zsyjsld/Xinghe1-9B-GGUF)] [[版本 7cd52867](https://huggingface.co/zsyjsld/Xinghe1-9B-GGUF/tree/7cd52867566636bc18f546c55154244430784e9d)] [[ModelScope](https://modelscope.cn/models/zsyjsld/Xinghe1-9B)]
- **Zhongjing-ACP 三组角色微调权重** · `权重可见` — 基于 Zhongjing-LLaMA-base 的预立医疗照护计划对话项目。助手、情境生成和评价三个角色各有一份微调权重，配置中的秩均为 32。 [[模型](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP)] [[版本 9481d9b4](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff)] [[微调配置 1](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/assistant_zhongjing/adapter_config.json)] [[微调配置 2](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/evaluator_zhongjing/adapter_config.json)] [[微调配置 3](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/vignette_zhongjing/adapter_config.json)]
- **舌照分类模型文件（somtamrich 发布）** · `权重可见` — 仓库仅列出一个 best_model.pt 和简短许可信息。项目名表明用途为舌照分类，类别定义、网络结构、训练来源及评测尚待发布方说明。 [[模型](https://huggingface.co/somtamrich/tcm-tongue-classification-model)] [[版本 f0432348](https://huggingface.co/somtamrich/tcm-tongue-classification-model/tree/f0432348728c8197df8100cccee4ce85654e2216)]
- **扁仓推理版 7B（XenonAesir 发布）** · `权重可见` — 第三方发布的推理模型。模型卡列出扁仓与 Qwen2.5 两个 7B 指令模型，目录有 4 个权重分片。训练集、推理过程和独立测试结果待查。 [[模型](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B-Instruct)] [[版本 a4283ce4](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B-Instruct/tree/a4283ce4ff7d1034ef22c44e195c776bd2816f64)] [[ModelScope](https://modelscope.cn/models/XenonAesir/BianCang-Reasoner-7B-Instruct)]
- **TOM 舌像分割权重与桌面程序** · `文件可见` — 目录列出单独的 TOM_S.pth 权重和 Windows、macOS 安装文件。权重约 48.5 MB，安装包不是额外的模型。 [[模型](https://huggingface.co/orangeshushu/TOM)] [[版本目录](https://huggingface.co/orangeshushu/TOM/tree/9d6d43fa5c65a138bd0e2d2aa41b411be0d3a3ee)] [[项目](https://github.com/orangeshushu/TOM-Tongue-Segmentation-Model)] [[论文](https://doi.org/10.1016/j.eswa.2026.131499)]
- **越南药材图像分类 Duoclieu（104 个标签）** · `权重可见` — 模型用视觉 Transformer 分类。配置列出 104 个标签，目录有一份 safetensors 权重。图像处理器将图片缩放至 224 × 224，再缩放像素值和归一化。未查到权重许可。 [[资料页](https://huggingface.co/Tunghoangtrung/Duoclieu)] [[固定版本](https://huggingface.co/Tunghoangtrung/Duoclieu/tree/f1d1be60b9295023c7e50e99398c7d905c125c12)] [[类别表](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/config.json)] [[图像处理](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/preprocessor_config.json)]
- **岐黄 AI · LSAN 中医分类模型** · `权重可见` — 用标签注意力网络做中医分类研究，附 PyTorch 权重和词表说明。模型卡未公布完整标签定义或独立测评。 [[LSAN](https://huggingface.co/zw1223/qihuang-ai-model)] [[版本 0d5c31d1](https://huggingface.co/zw1223/qihuang-ai-model/tree/0d5c31d17e80324dda58ba83e9d4aa6b6fb5e9a5)]
- **小道 (Dao1)** · `权重可见` — 小道基于 Qwen3-30B-A3B，共有约 300 亿参数，每次计算激活约 30 亿。目录列出 13 个权重分片。作者禁止将本模型及衍生版本用于商业或医疗场景。 [[模型](https://huggingface.co/CMLM/Dao1-30b-a3b)] [[DOI](https://doi.org/10.57967/hf/7969)] [[版本 931d8507](https://huggingface.co/CMLM/Dao1-30b-a3b/tree/931d85072cd42c9e002ff69eb5dc1a2adbe3dca3)]
- **西红花图像分类模型 Saffron Verify** · `权重可见` — 模型卡列出 512 × 512 输入，区分 Lacha、Mogra 和掺假样本。作者报告的 98.96% 来自增强后的 192 个验证样本，原目录只有 41 张验证图。 [[资料页](https://huggingface.co/Arko007/saffron-verify-pretrained)] [[固定版本](https://huggingface.co/Arko007/saffron-verify-pretrained/tree/7f0437393cb7d6a0ea7df4c564c7861a2976e631)] [[模型说明](https://huggingface.co/Arko007/saffron-verify-pretrained/blob/7f0437393cb7d6a0ea7df4c564c7861a2976e631/README.md)]
- **杏核内经推理模型** · `权重可见` — 杏核 1.2 基于 Qwen3.5-9B，训练后将新增参数合入底座。原发布者还提供五种 GGUF 文件，可按推理环境选择。 [[模型](https://huggingface.co/zsyjsld/Xinghe1.2-9B)] [[GGUF](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF)] [[版本 e2efac2f](https://huggingface.co/zsyjsld/Xinghe1.2-9B/tree/e2efac2f264a344c4f57d45853d478f958ef702f)] [[版本 83ebe445](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF/tree/83ebe44589a4a849a039e57b453b87d02d379ffa)] [[ModelScope](https://modelscope.cn/models/zsyjsld/Xinghe1.2-9B)]
- **ABL-TCM 中医实体识别实验权重** · `权重可见` — 24 个参数文件对应多组模型和消融实验。复算表 3 至表 5 要向作者申请主数据。复算表 6 可配合天池数据和公开权重，完整重训还要核对额外文件。 [[权重](https://huggingface.co/henry1211/ABL-TCM)] [[代码](https://github.com/Zshiner/ABL-TCM)] [[论文](https://doi.org/10.1109/access.2024.3454278)] [[权重目录说明](https://huggingface.co/henry1211/ABL-TCM/blob/dbc371f1c834d6381716b88c6c7d1fa33b97c57d/README.md)] [[复算步骤](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/README.md)] [[版本 dbc371f1](https://huggingface.co/henry1211/ABL-TCM/tree/dbc371f1c834d6381716b88c6c7d1fa33b97c57d)]
- **DeepPulse M3 · 中医段落检索** · `权重可见` — 这款检索模型从 BGE-M3 微调。另一个发布页面的模型文件标识和配置与原版相同，合并计数。第三方还提供一份 Q8_0 格式的 GGUF 文件。 [[模型](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3)] [[版本 a7e0fbfb](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3/tree/a7e0fbfb496b7153eab736184af8ee344e6faa8f)] [[模型配置](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3/blob/a7e0fbfb496b7153eab736184af8ee344e6faa8f/config.json)] [[GGUF 00c08828](https://huggingface.co/Merlinoz11/DeepPulse-Embedding-m3-Q8_0-GGUF/tree/00c088285c547b9188ddd3d6f6e58ec88e92de5c)] [[镜像目录](https://huggingface.co/WangLong213/DeepPulse-Embedding-m3/tree/e9c0cb976139b259a6ab69edefdf4a1977fe3556)]
- **DeepPulse 0.6B · 中医段落检索** · `权重可见` — 发布方从 Qwen3-Embedding-0.6B 微调，用于按问题查找相关医学段落。模型配置中的隐藏层宽度为 1,024。 [[模型](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b)] [[版本 3cc142bc](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b/tree/3cc142bc6acd063364e3d749fb822919544d33bb)] [[模型配置](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b/blob/3cc142bc6acd063364e3d749fb822919544d33bb/config.json)]
- **深度把脉 (DeepPulse)** · `权重可见` — 指令版和推理版各有 40 个分片，每版的分片合计 159,358,036,600 字节。两版文件标识不同。另有第三方为两版各提供 11 个 GGUF 文件。 [[Instruct](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1)] [[Thinking](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1)] [[版本 d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/tree/d042a278557ea3d84512cf39043c4defe4a42e39)] [[版本 af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/tree/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce)] [[GGUF fb539fa1](https://huggingface.co/mradermacher/DeepPulse-80B-Thinking-V0.1-GGUF/tree/fb539fa18335c9a3fb86fd6e4986582af5fc0958)] [[GGUF 7cb55e90](https://huggingface.co/mradermacher/DeepPulse-80B-Instruct-V0.1-GGUF/tree/7cb55e90e555adf5529610014d8182ab2cc11eaf)] [[分片索引 af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/blob/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce/model.safetensors.index.json)] [[分片索引 d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/blob/d042a278557ea3d84512cf39043c4defe4a42e39/model.safetensors.index.json)]
- **s1pitz 的百类药用植物识别模型** · `权重可见` — 标签同时列学名和常用名，例如第 0 号是秋葵。预处理文件把短边设为 224 像素。 [[资料页](https://huggingface.co/s1pitz/convnext-medicinal-plants)] [[固定版本](https://huggingface.co/s1pitz/convnext-medicinal-plants/tree/9a94ea6e858e8cc852f646c6779f2f2669dc22af)] [[配置](https://huggingface.co/s1pitz/convnext-medicinal-plants/blob/9a94ea6e858e8cc852f646c6779f2f2669dc22af/config.json)] [[图像预处理](https://huggingface.co/s1pitz/convnext-medicinal-plants/blob/9a94ea6e858e8cc852f646c6779f2f2669dc22af/preprocessor_config.json)]
- **Llama 3.2 中医主题微调权重** · `权重可见` — 模型卡列出 Llama-3.2-3B-Instruct 的 Unsloth 版本。目录把同一个模型的权重分成两份，合计约 6.43 GB。 [[模型](https://huggingface.co/danielli2003/llama3.2-3b-tcm-sft)] [[固定版本](https://huggingface.co/danielli2003/llama3.2-3b-tcm-sft/tree/78b81cc5ad6c494f8216eef8d167fdba500bd2ae)]
- **TCM-rag 的 Qwen2.5 微调增量** · `文件可见` — 模型卡指定 Qwen2.5-7B-Instruct 为底座。约 323 MB 的文件只记录微调带来的变化，使用时还要准备匹配的原模型。 [[模型](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b)] [[固定版本](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b/tree/e939814d9f0cceda69c9650974f03ae381c2857f)]
- **NYCU 中医证型重排 · Qwen3 Reranker** · `权重可见` — 拿到候选证型后，按与病例的相关程度重新排序。发布页列出 0.6B 权重。项目文档中的 4B 训练示例没有对应的公开权重链接。 [[0.6B Reranker](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD)] [[代码](https://github.com/NYCU-CGI-LLM/TCMEmbeddingModel)] [[TCM-SD](https://github.com/Borororo/ZY-BERT)] [[版本 3764c4b2](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD/tree/3764c4b22f5b36316df7fa98701904de54e8c3af)]
- **NYCU 中医证型检索 · Qwen3 Embedding** · `权重可见` — 把病例和证型转成可比较的向量，用来找出相关证型。0.6B 版有一个权重文件，4B 版分两片。项目另附训练和检索评估说明。 [[0.6B](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD)] [[4B](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD)] [[代码](https://github.com/NYCU-CGI-LLM/TCMEmbeddingModel)] [[TCM-SD](https://github.com/Borororo/ZY-BERT)] [[版本 4ed7b94b](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD/tree/4ed7b94b7fd008138022f665e36cf5aa43761582)] [[版本 58ac8e56](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD/tree/58ac8e56d9f2e47dd203286eb0fdc1d139b46c4d)]
- **AYUSH 七类药用植物叶片识别** · `权重可见` — 模型用 Xception 给叶片照片分类。配置指定 299 像素输入，七个标签包含姜、姜黄和印度楝。 [[资料页](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier)] [[固定版本](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/tree/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8)] [[模型说明](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/blob/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8/README.md)] [[配置](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/blob/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8/config.json)]
- **Releer/Traditional_Chinese_Medicine_Agent** · `公开下载` — 发布页列出中医智能体的检索和应用代码，未在文件清单中找到可独立运行的模型权重。可从此处了解项目结构。 [[模型](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent)] [[版本 d7c8d36c](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent/tree/d7c8d36c0ee776baae9670aab94e4639b6b7d056)]
- **Qwen3 中医主题的 Q4_K_M 文件** · `权重可见` — 目录列出一个约 2.50 GB 的 Q4_K_M 格式文件。元数据标识为 Qwen3 架构。没有找到能确认训练语料、评测结果或许可的模型卡。 [[模型](https://huggingface.co/Croaker3/Qwen3-4B-hwtcm-shennong)] [[固定版本](https://huggingface.co/Croaker3/Qwen3-4B-hwtcm-shennong/tree/fb4624cc1831a2a362dc43a8f2f8cda4018a49f8)]
- **catmeomeo 越南语药材图像分类（78 类）** · `权重可见` — 配置列出 78 个越南语标签，次序与 Laimaimai 版本相同。模型文件标识不同，推理结果需要分别验证。 [[资料页](https://huggingface.co/catmeomeo/herbal_identification)] [[固定版本](https://huggingface.co/catmeomeo/herbal_identification/tree/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d)] [[类别表](https://huggingface.co/catmeomeo/herbal_identification/blob/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d/config.json)] [[图像处理](https://huggingface.co/catmeomeo/herbal_identification/blob/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d/preprocessor_config.json)]
- **仲景 3 · 1.5B V2（CMLL）** · `核对发布页` — V2 以 Qwen2.5-1.5B-Instruct 为底座。早期 1.5B 需先确认访问条件。两版各列两个分片，文件标识不同。DOI 对应早期版本。另有第三方 Q8_0 文件。 [[1.5B V2](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2)] [[早期版本 DOI](https://doi.org/10.57967/hf/4751)] [[1.5B original](https://huggingface.co/CMLL/ZhongJing-3-1_5b)] [[GGUF · moonlitwolf](https://huggingface.co/moonlitwolf/ZhongJing-3-1_5b_V2-Q8_0-GGUF/tree/2ac1e6d84f56afc354b7ec7052a9a0e8cb2a4ac6)] [[版本 fc631fd9](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2/tree/fc631fd976b195099905d86ff5707002bf4c1d9c)] [[版本 5e6322c7](https://huggingface.co/CMLL/ZhongJing-3-1_5b/tree/5e6322c72fb85444f889d284631a2e30e114b512)]
- **中药植物图像分类 · 300 类 ResNet** · `权重可见` — 两个仓库列出的模型文件标识相同。在线演示加载另一份检查点，先把短边缩放到 256 像素，再从中心裁出 224 像素的正方形，最后用 ResNet-50 区分 300 类植物。尚未比对加载后的参数。 [[TCMP CLS](https://huggingface.co/winycg/TCMP_CLS_MODEL)] [[TCM ResNet50d](https://huggingface.co/winycg/TCM-resnet50d)] [[识别演示](https://huggingface.co/spaces/winycg/TCMPRecognition)] [[项目说明](https://github.com/winycg/TCMP-300)] [[配套资料](https://doi.org/10.6084/m9.figshare.29432726.v2)] [[演示源码](https://huggingface.co/spaces/winycg/TCMPRecognition/blob/204d8c4fdf8eb75b2456b1ec23b017d059b9d354/app.py)] [[版本 645540e9](https://huggingface.co/winycg/TCMP_CLS_MODEL/tree/645540e930b37a6babd725a60d01d49a5c110a7d)] [[版本 9b2ff5bc](https://huggingface.co/winycg/TCM-resnet50d/tree/9b2ff5bc6f86fa625557bf6890e9cc8749e76948)]
- **TCMquestion 中医问答微调 · Q8_0** · `权重可见` — 发布者称使用 DeepSeek 8B 和中医指令数据微调。目录列出一个 Q8_0 文件。未指明底座的精确版本、数据发布者或独立评测结果。 [[GGUF](https://huggingface.co/Jingfenglin/TCMquestion)] [[版本 c6788cc2](https://huggingface.co/Jingfenglin/TCMquestion/tree/c6788cc26dbb372855a2ee0d91387944d2225e10)]
- **zhongyi315 中医问答与辨证分析微调权重** · `仅增量权重` — 主目录提供约 168 MB 的微调参数文件，需配合 DeepSeek-R1-Distill-Llama-8B。另查同一账号的三个相近入口，均未列出可用的权重文件。 [[模型](https://huggingface.co/yyxa9/zhongyi315)] [[LoRA](https://huggingface.co/yyxa9/zhongyi315/blob/6a2fa3df4c286fb4ac1936bb2d3af826b6d428ce/adapter_config.json)] [[zhongyi315-4 文件表](https://huggingface.co/yyxa9/zhongyi315-4/tree/a5b70fa5ad6db3091714b0ba7e0276303358b34c)] [[zhongyi315-3 文件表](https://huggingface.co/yyxa9/zhongyi315-3/tree/d2ecbf20619fdd643114cd86680393a3c9ec5c18)] [[zhongyi315-gguf 文件表](https://huggingface.co/yyxa9/zhongyi315-gguf/tree/815121557a17a7cc7f3741a527021c9c0569c784)] [[版本 6a2fa3df](https://huggingface.co/yyxa9/zhongyi315/tree/6a2fa3df4c286fb4ac1936bb2d3af826b6d428ce)]
- **同一 TAIDE 底座的三份中医微调文件** · `文件可见` — 三份发布都要配合 TAIDE-LX-8B-Chat 使用。每份约 168 MB，文件大小一样，内容校验值各不相同。 [[ALL](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL)] [[ALL 版本](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL/tree/19bc0ed0989f3ca16e44a865b1de08b45848cc07)] [[3 月试验版](https://huggingface.co/AlinaTsai/Llama-3.1_8b_TCM_LLM_1000_TEST)] [[3 月试验版 版本](https://huggingface.co/AlinaTsai/Llama-3.1_8b_TCM_LLM_1000_TEST/tree/f77047418e785a2a58bc91bcceb853c4f8976a85)] [[2 月试验版](https://huggingface.co/AlinaTsai/TCM_LLM_1000_TEST_model)] [[2 月试验版 版本](https://huggingface.co/AlinaTsai/TCM_LLM_1000_TEST_model/tree/cd7aaabe99e1bc716feee9b758c384ef76c17bcc)]
- **中医正理 · Qwen2.5-3B 增量权重** · `仅增量权重` — 主目录列出约 240 MB 的微调权重，需与 Qwen2.5-3B-Instruct 配合使用。另有一份训练过程中的检查点。 [[模型](https://huggingface.co/yyxa9/zhongyizhengliu)] [[版本目录](https://huggingface.co/yyxa9/zhongyizhengliu/tree/244db96c908f1e1aaa86f175c57983fa67594e32)]
- **中医正理 · Qwen2.5-3B 两分片版** · `文件可见` — 发布页说明以 Qwen2.5-3B-Instruct 做中医知识微调。目录中有两份模型分片和索引，合计约 6.17 GB。和同作者的增量权重分开记录，尚未验证两者输出是否相同。 [[模型](https://huggingface.co/yyxa9/zhongyizhengliu2)] [[版本目录](https://huggingface.co/yyxa9/zhongyizhengliu2/tree/305e08518fafceca93e3842490de253f54df73f2)]
- **AttenUNet 舌体分割** · `权重可见` — 从照片中分出舌体区域。两个版本都列出网络结构与权重。YC split 示例写的是 29 号文件，目录里只有 25 号，复现时需先核对。 [[AttenUNet](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet)] [[YC split](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split)] [[版本 c661223d](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet/tree/c661223d740e702d4d8a7e749e58a48ec2e19a83)] [[版本 768482cc](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split/tree/768482cc868c04a9b9acbeed24768835a4294d00)]
- **TCM-1.5B-GRPO 权重** · `权重可见` — 模型卡标注底座为 Qwen2.5-1.5B-Instruct，训练方法标签为 GRPO。目录列出一份约 3.09 GB 的模型权重。 [[模型](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO)] [[固定版本](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO/tree/a8cae73b84f978b1779691edba9649ce321cc642)]
- **DeepSeek-R1 蒸馏版 Qwen 7B 中医问答微调** · `权重可见` — 主版本说明使用了神农指令数据。主版本和同作者的 -50 版各列四个 PyTorch 分片，另附与四位 DeepSeek-R1-Distill-Qwen-7B 搭配使用的微调权重。第三方另列 12 个 GGUF 文件。 [[模型](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM)] [[训练数据](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset)] [[7B -50](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM-50)] [[GGUF](https://huggingface.co/mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF)] [[版本 46c81e80](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM/tree/46c81e80481ed4455ebdc7e1d7d01308d49fdebc)] [[版本 e9cf928c](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM-50/tree/e9cf928cbe4a0a745bfedc1c8f2d22a8624b11d0)] [[版本 8687ae42](https://huggingface.co/mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF/tree/8687ae422d6d394ff9c2a494855e6f9bec1bd415)]
- **中医问题该查哪一类数据库** · `权重可见` — 作者称用中文 BERT 把中医问题分给相应数据库。目录列出约 409 MB 的权重，尚未给出可复核的分类清单或评测结果。 [[模型](https://huggingface.co/XiaoEnn/tcm_RouterModel)] [[固定版本](https://huggingface.co/XiaoEnn/tcm_RouterModel/tree/f1c43e569dfaa789e91f455eca0baa2ff11f179c)]
- **仲景 GPT1 13B · CMLL 合并版** · `需确认访问条件` — CMLL 列出 15 份 BF16 权重分片，配置指向百川。它与 CMLM 的 13B 版使用相同的分词文件。没有公开合并记录能证明两者使用同一份微调权重。 [[13B merge](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge)] [[CMLM LoRA](https://huggingface.co/CMLM/ZhongjingGPT1_13B)] [[版本 a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c)] [[版本 305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91)]
- **第三方 DeepSeek-R1-MedChatZH 的 GGUF 转换** · `权重可见` — mradermacher 列出 12 个 GGUF 文件，来源为 tain198127 发布的模型。文件包含多种量化精度和 F16。 [[资料页](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF)] [[固定版本](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/tree/caa90a4cf961361075affb8ae569c2cde3fd22ac)] [[模型说明](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/blob/caa90a4cf961361075affb8ae569c2cde3fd22ac/README.md)]
- **tain198127 发布的 DeepSeek-R1-DeepSeek-R1-MedChatZH** · `权重可见` — 第三方发布页列出的基础模型是 DeepSeek-R1-Distill-Llama-8B 的四位版本。目录包括四个 PyTorch 分片和一份微调参数。 [[资料页](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH)] [[固定版本](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/tree/d245e58af8028d2ca3a6530e92dc04e1242c5b9a)] [[模型说明](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/blob/d245e58af8028d2ca3a6530e92dc04e1242c5b9a/README.md)] [[配置](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/blob/d245e58af8028d2ca3a6530e92dc04e1242c5b9a/config.json)]
- **TCM-m3 中医检索向量模型** · `权重可见` — 把问题和资料编码为向量，供中医文献检索。与同一作者的重排序模型配合时，先由它找出候选段落，再对候选排序。 [[模型](https://huggingface.co/cduoduo/TCM-m3)] [[检索数据](https://huggingface.co/datasets/cduoduo/TCM-m3-SFT-dataset)] [[排序模型](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3)] [[版本 09aba1cb](https://huggingface.co/cduoduo/TCM-m3/tree/09aba1cbd3adaa108004e2b86ec30a7cbe1de6ff)]
- **TCM-Rerank-v2-m3 中医检索重排序** · `权重可见` — 对问题与候选文本的相关性重新评分。可与 TCM-m3 配合比较排序前后的证据命中情况。发布页未提供完整训练细节。 [[模型](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3)] [[排序数据](https://huggingface.co/datasets/cduoduo/TCM-Rerank-v2-m3-SFT-dataset)] [[向量模型](https://huggingface.co/cduoduo/TCM-m3)] [[版本 9f71792e](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3/tree/9f71792ed48bc43441ab7dcd3486c072e18cad4a)]
- **白泽中医大模型** · `权重可见` — 同一发布方提供 V1、V2、V3 各自的 16 位与 4 位版本。可先固定代际再比较模型大小和量化差异，训练语料与权重分开核对。 [[模型](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model)] [[8B-16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit)] [[V3 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit)] [[V2 · 16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit)] [[V2 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit)] [[V1 · 16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit)] [[V1 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit)] [[版本 7520dc08](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model/tree/7520dc083543cc1eab851cfed61e70d0a89df03e)] [[版本 37b71b7a](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit/tree/37b71b7aa8ff309b148fccd8803028b7b3a435f8)] [[版本 7b15a268](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit/tree/7b15a2683f7a0eb2ae99b09c48c7db4e2d33a3db)] [[版本 38e38f6b](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit/tree/38e38f6b4fd9e38e09bffbc91b4129713d7b2532)] [[版本 f37afea3](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit/tree/f37afea3e4961a286d706c1b77cab33da1b1c937)] [[版本 7ea983ed](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit/tree/7ea983ed794dcdd9d1af4f1a73b3043d166fd14c)] [[版本 40ac0af7](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit/tree/40ac0af787b47b1b626167632cc20e01e21f4bd4)] [[GGUF f8599a2b](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF/tree/f8599a2bb09bca92e897ba878bb52b7fdfccfdd8)]
- **仲景** · `核对发布页` — 13B 版需先接受访问条件。它提供约 1.67 MB 的增量权重，配合 Baichuan2-13B-Chat 使用。1.8B 版搭配 Qwen1.5-1.8B-Chat，三处目录对应同一份增量。 [[ZhongjingGPT1_13B](https://huggingface.co/CMLM/ZhongjingGPT1_13B)] [[ZhongJing-2-1.8B](https://huggingface.co/CMLM/ZhongJing-2-1_8b)] [[CMLL 13B merge](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge)] [[yanderong · 1.8B](https://huggingface.co/yanderong/ZhongJing-2-1_8b/tree/e784380badf95bab4c1a8136de28aad3f6f49b91)] [[gptgreatwall · 1.8B](https://huggingface.co/gptgreatwall/ZhongJing-2-1_8b/tree/b0121b0d1289f9bc75b5e48ac56bc406e5be79e4)] [[项目说明](https://github.com/pariskang/CMLM-ZhongJing)] [[13B DOI](https://doi.org/10.57967/hf/4831)] [[版本 305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91)] [[版本 4174d275](https://huggingface.co/CMLM/ZhongJing-2-1_8b/tree/4174d2755677b5fb3f9339ba6a31cb31d8f4052e)] [[版本 a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c)] [[1.8B 版本 DOI](https://doi.org/10.57967/hf/2548)]
- **ShizhenGPT 系列** · `权重可见` — 保留原团队发布的 5 个版本。另核对了两个第三方视觉语言模型入口，其中 7B 的 4 个分片、32B 的 14 个分片均与原发布页的同名权重标识逐一一致。 [[7B-LLM](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM)] [[7B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL)] [[7B-Omni](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni)] [[32B-LLM](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM)] [[32B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL)] [[版本 e6b41ad7](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM/tree/e6b41ad7a2badb3754ca1f86d6941de77c367847)] [[版本 f3a2f098](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541)] [[版本 eba6bb64](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni/tree/eba6bb64df2712c856a4b905e4fa4835eb558e4d)] [[版本 770d8762](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM/tree/770d87629a28661e9416de28e94d6ff96479f954)] [[版本 c31c8dc0](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c)]
- **扁仓 (BianCang) 系列** · `权重可见` — 扁仓的 Qwen2 7B、Qwen2.5 7B 和 14B 均有基础版和指令版。两处发布的 28 个权重分片逐一同名、同大小且 SHA-256 一致。六份模型说明均限定学术研究用途。 [[Qwen2.5-7B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct)] [[Qwen2.5-14B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct)] [[Qwen2-7B](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B)] [[Qwen2-7B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct)] [[Qwen2.5-7B](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B)] [[Qwen2.5-14B](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B)] [[版本 cd3e8614](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct/tree/cd3e86142ed04a6d2d40b262e8bf36c3c3b267bc)] [[版本 78359910](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct/tree/78359910883acb5e87779cccf5c31bb9c63625f7)] [[版本 abf08a86](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B/tree/abf08a86ac938bc6936e86568dbff6dc66868bd3)] [[版本 8dac5892](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct/tree/8dac58922a449ce100c8a40d907f5fc8f73836b4)] [[版本 48819bd7](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B/tree/48819bd7671b6733cb6d3c44a141057cf96ed194)] [[版本 2a815e1b](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B/tree/2a815e1b15d6dc6b3030e56750d75c632786541a)] [[ModelScope Qwen2-7B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2-7B-Instruct)] [[ModelScope Qwen2.5-7B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-7B-Instruct)] [[ModelScope Qwen2.5-7B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-7B)] [[ModelScope Qwen2-7B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2-7B)] [[ModelScope Qwen2.5-14B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-14B-Instruct)] [[ModelScope Qwen2.5-14B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-14B)]
- **TCMConverse-14B-SFT** · `权重可见` — 以 Qwen2.5-14B-Instruct 为底座做中医问答微调，共 8 个权重分片。作者称训练使用完整的 TCM_19W 数据，公开链接只提供其中一部分。 [[模型](https://huggingface.co/cduoduo/TCMConverse-14B-SFT)] [[部分训练数据](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[版本 44278094](https://huggingface.co/cduoduo/TCMConverse-14B-SFT/tree/442780948f0443195693661ad77431880020654b)]
- **TCMConverse-7B-SFT** · `权重可见` — 以 Qwen2.5-7B-Instruct 为底座做中医问答微调，共 4 个权重分片。作者称训练使用完整的 TCM_19W 数据，公开链接只提供其中一部分。 [[模型](https://huggingface.co/cduoduo/TCMConverse-7B-SFT)] [[部分训练数据](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[版本 eebb5bd7](https://huggingface.co/cduoduo/TCMConverse-7B-SFT/tree/eebb5bd7647dd314e1f6d7e41730bfa3e30f7a57)]
- **TCMConverse-4B-SFT** · `权重可见` — 以 Qwen1.5-4B-Chat 为底座做中医问答微调，共 2 个权重分片。作者称训练使用完整的 TCM_19W 数据，公开链接只提供其中一部分。 同一作者的 DPO、PPO 两页仅有说明，未列出权重。 [[模型](https://huggingface.co/cduoduo/TCMConverse-4B-SFT)] [[部分训练数据](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[DPO 说明](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-DPO-Alignment)] [[PPO 说明](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-PPO-MultiReward-Alignment)] [[版本 5797aa82](https://huggingface.co/cduoduo/TCMConverse-4B-SFT/tree/5797aa82c8e0a6f83d1d36cef754fa8cfbcce761)]
- **ViT-384 舌象特征识别** · `权重可见` — 三个版本均用于辨识裂纹、红点和齿痕。新增的两款分别以 ViT Base 16 和 ViT Large 32 为底座。三份权重不同，未确认同一独立测试集上的表现。 [[ViT-384](https://huggingface.co/e1010101/vit-384-tongue-image)] [[ViT Base 16 · augmented](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented)] [[ViT Large 32](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented)] [[相关图像](https://huggingface.co/datasets/e1010101/tongue-images-384)] [[版本 ec543434](https://huggingface.co/e1010101/vit-384-tongue-image/tree/ec543434385f545b1a22fc89fbad8d4abbd1105a)] [[版本 ce2bc43c](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented/tree/ce2bc43cd31e6c7bbe614ae730517ba655109d55)] [[版本 3203aca9](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented/tree/3203aca91c6bc4ec3e43d1805896764868de3f94)]
- **dima806 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Amla，第 1 号是 Curry。 [[资料页](https://huggingface.co/dima806/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/dima806/medicinal_plants_image_detection/tree/ee9577b422c1e26c2db18b010572cfea6db66d6c)] [[配置](https://huggingface.co/dima806/medicinal_plants_image_detection/blob/ee9577b422c1e26c2db18b010572cfea6db66d6c/config.json)] [[图像预处理](https://huggingface.co/dima806/medicinal_plants_image_detection/blob/ee9577b422c1e26c2db18b010572cfea6db66d6c/preprocessor_config.json)]
- **Qwen2.5 中医微调与四档 GGUF 文件** · `权重可见` — 同一版本列出微调增量和 BF16、Q4_K_M、Q5_K_M、Q8_0 四种 GGUF 文件。模型卡给出的底座是 unsloth 的 Qwen2.5-7B 四位版本。 [[模型](https://huggingface.co/ElonYi/Qwen2.5-7B-zhongyi)] [[固定版本](https://huggingface.co/ElonYi/Qwen2.5-7B-zhongyi/tree/1acb0083f65016ce8109747dc2ae4cb895dadc2c)]
- **Laimaimai 越南语药材图像分类（78 类）** · `权重可见` — 这份 78 类模型的第 74 号输出为 78_Cam_thao_day。与 77 类表相比，后面三个标签的位置都向后移动了一位。 [[资料页](https://huggingface.co/Laimaimai/herbal_identification)] [[固定版本](https://huggingface.co/Laimaimai/herbal_identification/tree/d96f404b9cedeb227af3eb4215ce5c2a464c4313)] [[类别表](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/config.json)] [[图像处理](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/preprocessor_config.json)]
- **ShangHanLun · Llama 3.1 微调与两种 GGUF 文件** · `权重可见` — 同一项目同时列出秩为 16 的 LoRA 权重、F16 和 Q4_K_M 两种 GGUF 文件。配置指向 Llama 3.1 8B Instruct 的四位版本。 [[模型](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun)] [[版本 f3461c2e](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d)] [[微调配置 1](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/blob/f3461c2ec4810797e560de94f37df7277e92ae4d/adapter_config.json)]
- **中医问答与分阶段微调文件** · `文件可见` — 一组中医问答相关文件分别依赖 Qwen1.5 和 Llama 3.1。作者另列分阶段版本。选择时先核对底座和指令版本。 [[Qwen 问答版](https://huggingface.co/soaring0616/tcm_faq_data_ZJmodel1)] [[Qwen 问答版 版本](https://huggingface.co/soaring0616/tcm_faq_data_ZJmodel1/tree/5b215b0a71c59b07dd1675df4d62f3f1790b1f10)] [[Llama 问答版](https://huggingface.co/soaring0616/tcm_faq_data_model1)] [[Llama 问答版 版本](https://huggingface.co/soaring0616/tcm_faq_data_model1/tree/2a1df8359006cf1d271b88223c85383705a8178c)] [[分阶段版](https://huggingface.co/soaring0616/tcm_ft_model_unsloth_multistage2)] [[分阶段版 版本](https://huggingface.co/soaring0616/tcm_ft_model_unsloth_multistage2/tree/8c9695545bce076881015b9ff4324a3e4fd9a280)]
- **LongLe3102000 v3 越南语药材图像分类（77 类）** · `权重可见` — v3 与同一账号的另一份分类器使用相同的 77 项标签顺序，权重文件标识不同。两份均按 224 × 224 输入。 [[资料页](https://huggingface.co/LongLe3102000/herbal_identification_v3)] [[固定版本](https://huggingface.co/LongLe3102000/herbal_identification_v3/tree/9cda562f92798c6772db41681baaab13cf9f8b4d)] [[类别表](https://huggingface.co/LongLe3102000/herbal_identification_v3/blob/9cda562f92798c6772db41681baaab13cf9f8b4d/config.json)] [[图像处理](https://huggingface.co/LongLe3102000/herbal_identification_v3/blob/9cda562f92798c6772db41681baaab13cf9f8b4d/preprocessor_config.json)]
- **LongLe3102000 越南语药材图像分类（77 类）** · `权重可见` — 模型按 77 个越南语药材标签分类。图像处理器把输入缩放到 224 × 224。编号从零计数时，第 74 号输出对应 7_Can_khuong。 [[资料页](https://huggingface.co/LongLe3102000/herbal_identification)] [[固定版本](https://huggingface.co/LongLe3102000/herbal_identification/tree/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928)] [[类别表](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/config.json)] [[图像处理](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/preprocessor_config.json)]
- **funkepal 药用植物图像分类与非植物标签** · `权重可见` — 模型有 41 个输出，第 32 号是 Not_a_plant。统计植物类别时要把这个标签单独列出。 [[资料页](https://huggingface.co/funkepal/vit-medicinal-plant-finetune)] [[固定版本](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/tree/fdefbffedb6798b982684e8a67d55a87957c13e6)] [[模型说明](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/blob/fdefbffedb6798b982684e8a67d55a87957c13e6/README.md)] [[配置](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/blob/fdefbffedb6798b982684e8a67d55a87957c13e6/config.json)]
- **仲景 2 · CMLL 发布版本** · `权重可见` — 1.8B 可查合并版、4bit 版和 GGUF 文件。0.5B 的两组 LoRA 需要配合 Qwen1.5-0.5B-Chat，主权重文件不同。仓库中的训练中间版本未单列。 [[1.8B merge](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge)] [[1.8B 4bit](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit)] [[0.5B LoRA](https://huggingface.co/CMLL/ZhongJing-2-0_5b1)] [[1.8B GGUF](https://huggingface.co/CMLL/ZhongJing-2-1_8b-GGUF)] [[0.5B LoRA 2](https://huggingface.co/CMLL/ZhongJing-2-0_5b2)] [[版本 30c199d4](https://huggingface.co/CMLL/ZhongJing-2-0_5b1/tree/30c199d4897681c310ae85f94a25567e1a4e6dde)] [[版本 5561d3ab](https://huggingface.co/CMLL/ZhongJing-2-0_5b2/tree/5561d3aba3e0acbbd829710c06a5f8b9f759b1dd)] [[版本 bd470f93](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit/tree/bd470f933958954fcfb8fcc631fd6285171da8ec)] [[版本 e04f3c82](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge/tree/e04f3c823353953f7cd3225624dc8d4dba016fd5)] [[版本 dd034b05](https://huggingface.co/CMLL/ZhongJing-2-1_8b-GGUF/tree/dd034b056cdf8b146d09ee290677ef6679218bee)]
- **HWTCMNER · 中医术语识别** · `权重可见` — 从文本中标出来源、方剂、证型、病名、症状和本草六类实体。配置包含 12 个起始或延续标签和 1 个实体外标签。 [[模型](https://huggingface.co/Monor/hwtcmner)] [[版本 d61d95ac](https://huggingface.co/Monor/hwtcmner/tree/d61d95ac41ef68d455a0571ac7d6b96dbb6f7299)] [[模型配置](https://huggingface.co/Monor/hwtcmner/blob/d61d95ac41ef68d455a0571ac7d6b96dbb6f7299/config.json)]
- **hareeshr 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Amla，第 1 号是 Curry。 [[资料页](https://huggingface.co/hareeshr/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/hareeshr/medicinal_plants_image_detection/tree/237c5204982511aee0b17bf7adfc307078551f6f)] [[配置](https://huggingface.co/hareeshr/medicinal_plants_image_detection/blob/237c5204982511aee0b17bf7adfc307078551f6f/config.json)] [[图像预处理](https://huggingface.co/hareeshr/medicinal_plants_image_detection/blob/237c5204982511aee0b17bf7adfc307078551f6f/preprocessor_config.json)]
- **AK1818 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Amla，第 1 号是 Curry。 [[资料页](https://huggingface.co/AK1818/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/AK1818/medicinal_plants_image_detection/tree/6ef3bac3bd22a9457ee6dc22a713977687d73bbf)] [[配置](https://huggingface.co/AK1818/medicinal_plants_image_detection/blob/6ef3bac3bd22a9457ee6dc22a713977687d73bbf/config.json)] [[图像预处理](https://huggingface.co/AK1818/medicinal_plants_image_detection/blob/6ef3bac3bd22a9457ee6dc22a713977687d73bbf/preprocessor_config.json)]
- **MedChatZH** · `权重可见` — 作者提供 Safetensors 和 PyTorch 两种格式的权重文件，每个约 14 GB。按加载工具选择一种即可。另有第三方提供 12 个 GGUF 文件，量化效果需单独评测。项目限定非商业研究用途。 [[medchatzh](https://huggingface.co/tyang816/MedChatZH)] [[代码](https://github.com/tyang816/MedChatZH)] [[配套论文](https://pubmed.ncbi.nlm.nih.gov/38503097/)] [[第三方 GGUF](https://huggingface.co/mradermacher/MedChatZH-GGUF)] [[版本 7f285beb](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab)] [[版本 bb7b8708](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96)]
- **TCMChat** · `权重可见` — ZJUFanLab 把 TCMChat-600k 的预训练与指令微调文件分别放在 pretrain 和 sft 目录，选择时要同时记录目录名和仓库版本。 [[TCMChat-600k](https://huggingface.co/ZJUFanLab/TCMChat-600k)] [[版本 fe48b065](https://huggingface.co/ZJUFanLab/TCMChat-600k/tree/fe48b0658edca575ffac004d7de18b9883a8d59d)]
- **灵丹** · `权重可见` — 原团队的灵丹 13B 底座和处方版各有 3 个权重分片。第三方另外提供 12 个底座 GGUF 文件和 11 个处方版 GGUF 文件。 [[Lingdan-13B-Base](https://huggingface.co/TCMLLM/Lingdan-13B-Base)] [[Lingdan-13B-PR](https://huggingface.co/TCMLLM/Lingdan-13B-PR)] [[代码](https://github.com/TCMAI-BJTU/LingdanLLM)] [[13B 处方版 GGUF](https://huggingface.co/mradermacher/Lingdan-13B-PR-GGUF/tree/f29d330eca0acb7d2b6036405e3b68a1e0f2ce11)] [[13B 底座 GGUF](https://huggingface.co/mradermacher/Lingdan-13B-Base-GGUF/tree/554ef29e665742ad61737a9392ab4643b9843c9a)] [[版本 eba50541](https://huggingface.co/TCMLLM/Lingdan-13B-Base/tree/eba505414b932dcac1c4060c4dd08fe14b7ca759)] [[版本 cc7e1c0f](https://huggingface.co/TCMLLM/Lingdan-13B-PR/tree/cc7e1c0fd159b5e143cd9f46c3b9fa34f12662fd)]
- **ChatTCM全参SFT版** · `权重可见` — ChatTCM 在同团队的预训练版本上继续学习指令与回答。目录列出四个权重分片，训练数据另有独立入口。 [[模型](https://huggingface.co/SylvanL/ChatTCM-7B-SFT)] [[版本 af1efcad](https://huggingface.co/SylvanL/ChatTCM-7B-SFT/tree/af1efcad5902405f98a062734ee9f1cf5b4ebebe)]
- **ChatTCM** · `权重可见` — ChatTCM 的第一阶段从 Qwen2-7B-Instruct 出发，用中医语料继续预训练。本版列出六个权重分片，另有后续指令微调版。 [[ChatTCM-7B-Pretrain](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain)] [[版本 a3257079](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain/tree/a3257079370fea7ac3c7743a1490b457411d6d71)]
- **rahulgawade 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Aloevera，第 1 号是 Jackfruit。 [[资料页](https://huggingface.co/rahulgawade/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/tree/f7f1a71fc10d89986dcbb0542cd63f02556aa467)] [[配置](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/blob/f7f1a71fc10d89986dcbb0542cd63f02556aa467/config.json)] [[图像预处理](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/blob/f7f1a71fc10d89986dcbb0542cd63f02556aa467/preprocessor_config.json)]
- **tayyab786 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Doddpathre，第 1 号是 Arali。 [[资料页](https://huggingface.co/tayyab786/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/tayyab786/medicinal_plants_image_detection/tree/37da1953167166f29319bbfb36ae5fe97e7ff254)] [[配置](https://huggingface.co/tayyab786/medicinal_plants_image_detection/blob/37da1953167166f29319bbfb36ae5fe97e7ff254/config.json)] [[图像预处理](https://huggingface.co/tayyab786/medicinal_plants_image_detection/blob/37da1953167166f29319bbfb36ae5fe97e7ff254/preprocessor_config.json)]
- **Ayush7871 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Jackfruit，第 1 号是 Ashoka。 [[资料页](https://huggingface.co/Ayush7871/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/tree/009da15aa78eb1fbe066bad13d359797dbbc5acc)] [[配置](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/blob/009da15aa78eb1fbe066bad13d359797dbbc5acc/config.json)] [[图像预处理](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/blob/009da15aa78eb1fbe066bad13d359797dbbc5acc/preprocessor_config.json)]
- **Hom-ksd 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Doddapatre，第 1 号是 Ganike。 [[资料页](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/tree/baeb2cd857f199e8aa9d866024c3f98421c1e195)] [[配置](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/blob/baeb2cd857f199e8aa9d866024c3f98421c1e195/config.json)] [[图像预处理](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/blob/baeb2cd857f199e8aa9d866024c3f98421c1e195/preprocessor_config.json)]
- **JanR317 的 99 类药用植物识别模型** · `权重可见` — 模型按 224 × 224 像素图像分类，0 号为姜（Ginger）。另一个常见版本的 52 个标签名都能在这里找到。 [[资料页](https://huggingface.co/JanR317/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/JanR317/medicinal_plants_image_detection/tree/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe)] [[配置](https://huggingface.co/JanR317/medicinal_plants_image_detection/blob/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe/config.json)] [[图像预处理](https://huggingface.co/JanR317/medicinal_plants_image_detection/blob/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe/preprocessor_config.json)]
- **yadnyeshkhotre2001 的 52 类药用植物识别模型** · `权重可见` — 输入为 224 × 224 像素。第 0 号是 Ashwagandha，第 1 号是 Basale。 [[资料页](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection)] [[固定版本](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/tree/b3a412b42733fddf935f62f4d60f1775ef12c1a0)] [[配置](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/blob/b3a412b42733fddf935f62f4d60f1775ef12c1a0/config.json)] [[图像预处理](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/blob/b3a412b42733fddf935f62f4d60f1775ef12c1a0/preprocessor_config.json)]
- **五种中药图像分类示例** · `权重可见` — 页面展示百合、党参、枸杞、槐花、金银花的样图和分类权重，未交代如何划分训练集与测试集。 [[模型](https://huggingface.co/Bazaar/cv_chinese_medicine_classification)] [[版本 435fc3bc](https://huggingface.co/Bazaar/cv_chinese_medicine_classification/tree/435fc3bcef355f141e25d6ee00ef847be8d888b8)]
- **神农** · `文件可见` — 神农的 LoRA 微调权重需与 Chinese-LLaMA-Alpaca-Plus-LoRA-7B 搭配使用。模型说明介绍了神农 v0.2 指令数据的生成方法，并明确限于非商业学术研究。 [[ShenNong-TCM-LLM](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM)] [[训练数据](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset)] [[版本 e2c08ef3](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM/tree/e2c08ef328a1b965ac7058cb60f44479e5e732ef)]

</details>

[第三方 GGUF 转换与原模型对照](wiki/Models.md#gguf-conversions)


</details>

<a name="论文"></a>
<details>
<summary>论文</summary>


收方法、评测、系统与重要中医药论文（领域大模型在「中医模型与权重」）。完整列表共 3222 篇，写在 [Wiki · 论文](wiki/Papers.md)，也可在 [项目页](https://tcmlm.cn/) 按标签筛选。

- **Agent**（30）：问诊流程、多智能体
- **多模态 / 四诊**（185）：舌、面、脉
- **RAG / 知识图谱**（148）：检索和医案、方剂图谱
- **处方 / 组方**（295）：荐药、组方、药对
- **抽取 / 编码器**（35）：NER、关系抽取、BERT 类编码器
- **评测论文**（215）：基准和考试；要下载评测集走「数据集」
- **平台 / 工具**（55）：编目、门户、可运行工具
- **其他方法**（706）：对齐、提示、专科任务
- **更早的工作**（1553）：专家系统、舌脉、本体、早期编码器


</details>

<a name="数据集"></a>
<details>
<summary>数据集</summary>


完整列表共 796 个，写在 [Wiki · 数据集](wiki/Datasets.md) 与 [Wiki · 评测基准](wiki/Benchmarks.md)，按用途分组；也可在 [项目页](https://tcmlm.cn/) 检索。

- **分类统计**：公开资料整理（218） · 中药组方 / 提取物（77） · 临床结构化 / 处方（31） · 通用中文医疗（19） · 东亚传统医学（263） · 原始书籍 / 预训练语料（31） · 评测基准（62） · 考试数据集（14） · 指令/对话数据集（25） · 知识图谱（49） · 其他（4） · 语料/指令（3）


</details>

<a name="综述"></a>
<details>
<summary>综述</summary>


完整列表共 402 篇，写在 [Wiki · 综述](wiki/Surveys.md)，按年份收着；这里列最近 5 篇。

- [*Spectrochim Acta A Mol Biomol Spectrosc*] **Machine learning algorithms empower traditional Chinese medicine: Breakthrough approaches from chemical component analysis to pharmacological mechanism research** 作者回顾 2022 至 2026 年的研究，按成分鉴定、加工过程分析和药理机制研究三类用途比较机器学习方法，讨论各环节的数据限制。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42830003/)] [[Europe PMC](https://europepmc.org/article/MED/42830003)] [[DOI](https://doi.org/10.1016/j.saa.2026.128859)]
- [*Natural product research*] **Repurposing traditional Chinese medicine as a therapeutic strategy in Alzheimer's disease** Muhammad F、Ren H、Chen Z、Li H 等于 2026.12.19 发表在 Natural product research 的中医药综述论文，围绕“Repurposing traditional Chinese medicine as a therapeutic strategy in Alzheimer's disease”展开系统研究… [[DOI](https://doi.org/10.1080/14786419.2026.2776595)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43216119/)]
- [*Frontiers in medicine*] **A bibliometric and visualization analysis of traditional Chinese medicine for bacillary dysentery (Shigella infection): research hotspots and future trends** Wang Y、Sun C、Dong S、Yuan S、Chen Q、Su Y 等于 2026.12.18 发表在 Frontiers in medicine 的中医药综述论文（开放获取），围绕“A bibliometric and visualization analysis of traditional Chinese medicine for bacil… [[论文](https://europepmc.org/article/PMC/PMC13878575)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13878575/)] [[PDF](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13878575/pdf/?tool=EBI)]
- [*Phytotherapy Research*] **Zou Z 等 2026：中药防治放射性肠损伤的肠道菌群-代谢物-宿主轴机制综述（Phytotherapy Research）** Zou Z、Liu H、Yang Y、Shi Z 等（电子科技大学医学院附属绵阳市中心医院等）在 Phytotherapy Research 发表综述《Traditional Chinese Herbal Medicine for Radiation-Induced Intestinal Injury: The Gut Microbiota-Metaboli… [绵阳市中心医院，电子科技大学医学院] [[DOI](https://doi.org/10.1002/ptr.70577)]
- [*Chinese Medicine*] **Liu H 等 2026：中药配体垂钓：策略、应用与未来展望（Chinese Medicine）** Haitao Liu、Zheng Wei、Haibo Hu、Xiangjian Zhong、Donghui Peng、Hao Huang、Bin Hu（赣南医科大学、赣州市人民医院等）在 Chinese Medicine 2026年第21卷第1期发表综述《Ligand fishing for Chinese herbal medicines: strateg… [赣南医科大学药学院，赣州市人民医院，郑州大学第一附属医院] [[论文](https://cmjournal.biomedcentral.com/articles/10.1186/s13020-026-01555-1)] [[DOI](https://doi.org/10.1186/s13020-026-01555-1)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13879177/)]


</details>

<a name="导师"></a>
<details>
<summary>导师</summary>


[按地区和机构找导师与研究人员](wiki/People.md)。共 808 份人物档案，其中 388 份已单列校方导师资格依据。招生名额请查当年简章。

**按单位类型**

| 分类 | 人数 |
| --- | ---: |
| 高校 | 679 |
| 科研院所 | 22 |
| 产业 | 46 |
| 医院 | 61 |

**按地区**

| 分类 | 人数 |
| --- | ---: |
| 北京 | 95 |
| 天津 | 42 |
| 河北 | 5 |
| 山西 | 4 |
| 内蒙古 | 8 |
| 辽宁 | 9 |
| 吉林 | 4 |
| 黑龙江 | 4 |
| 上海 | 61 |
| 江苏 | 45 |
| 浙江 | 18 |
| 安徽 | 13 |
| 福建 | 18 |
| 江西 | 18 |
| 山东 | 33 |
| 河南 | 13 |
| 湖北 | 16 |
| 湖南 | 31 |
| 广东 | 31 |
| 广西 | 13 |
| 海南 | 16 |
| 重庆 | 11 |
| 四川 | 37 |
| 贵州 | 14 |
| 云南 | 9 |
| 西藏 | 3 |
| 陕西 | 3 |
| 甘肃 | 12 |
| 青海 | 19 |
| 宁夏 | 6 |
| 新疆 | 3 |
| 香港 | 36 |
| 澳门 | 25 |
| 台湾 | 25 |
| 日本 | 28 |
| 韩国 | 35 |
| 新加坡 | 5 |
| 马来西亚 | 10 |
| 越南 | 1 |
| 泰国 | 2 |
| 美国 | 4 |
| 澳大利亚 | 12 |
| 英国 | 3 |
| 瑞士 | 1 |
| 比利时 | 1 |
| 希腊 | 1 |
| 西班牙 | 1 |
| 其他 | 4 |


</details>

<a name="学习资料"></a>
<details>
<summary>学习资料</summary>


[课程与大纲 · 227](wiki/Courses.md) · [人工智能与数据科学 · 21](wiki/Courses.md#catalog-topic-1) · [到 TCMLM 对照教学方案](https://tcmlm.cn/topics/ai-courses/)

想做大模型，先比较各校的课程表。想给医案或古籍做标注，可以从辨证、医古文和原文出处查起。点击课程名直达校方或平台，能看到大纲的课程也可能需要注册或选课。

</details>

<a name="专家资料"></a>
<details>
<summary>专家资料</summary>


[专业资料与标准](wiki/Expert.md) 共 723 条。按术语与数据模型、仪器、药材和检测等主题查标准，也可查药典、古籍与项目。相关新闻指向原有记录。

| 分类 | 数量 |
| --- | ---: |
| 临床规范 | 28 |
| 标准 | 399 |
| 药典与质量规范 | 38 |
| 医保与药品目录 | 7 |
| 经典名方与制剂 | 7 |
| 古籍与医案 | 30 |
| 传承与人才 | 19 |
| 科研与项目 | 161 |
| 民族医药与国际化 | 27 |
| 药材与产业 | 7 |


</details>

<a name="专利"></a>
<details>
<summary>专利</summary>


[查看 1174 条专利题录和同族链接](wiki/Patents.md)，涵盖中医大模型、问诊、处方分析及舌脉采集。下列为最近 5 条。

- [*CN123299704A*] **基于超图与多视图融合的中药推荐方法及系统** 方案把症状共现、中药共现和症状与中药的对应关系放在一起比较。2026 年 10 月 10 日提交，12 月 15 日公开，同族号为 102385543。 [北京大学，北京博雅全健智算科技有限公司] 同族 102385543 [[公开](https://patents.google.com/patent/CN123299704A/zh)] [[公开记录核对](https://eureka.patsnap.com/patent/CN123299704A)]
- [*CN123277786A*] **一种基于证候锚点与药理靶点的中药组方筛选方法及系统** 将证候拆成可以比较的要素，结合药材属性筛选候选组合。可沿记录追查筛选依据。 [江西中医药大学] 同族 102363531 [[公开](https://patents.google.com/patent/CN123277786A/zh)] [[同族记录](https://patents.google.com/patent/CN123277786A/en)]
- [*CN123277661A*] **一种基于多模态大模型的中医问诊辨证辅助决策系统及方法** 问诊系统整理多种来源的观察结果，并查找初步判断中相互矛盾的线索。 [湖南中医药高等专科学校] 同族 102346346 [[公开](https://patents.google.com/patent/CN123277661A/zh)] [[同族记录](https://patents.google.com/patent/CN123277661A/en)]
- [*CN123277580A*] **一种基于固本调和策略的中医处方生成方法及系统** 把病历中记录的症状与处方配对，再按顺序预测方中药物。可检查生成顺序是否影响最终药物集合。 [南京中医药大学] 同族 102367310 [[公开](https://patents.google.com/patent/CN123277580A/zh)] [[同族记录](https://patents.google.com/patent/CN123277580A/en)]
- [*CN123244413A*] **基于舌象图像的数据处理方法及装置、存储介质** 分别提取舌面图像和舌下络脉图像中的特征，再合并分析。核查数据时应确认两张图是否来自同一次采集。 [Sanliwu Wisdom Beijing Medical Technology Co ltd] 同族 102238108 [[公开](https://patents.google.com/patent/CN123244413A/zh)] [[同族记录](https://patents.google.com/patent/CN123244413A/en)]


</details>

<a name="新闻"></a>
<details>
<summary>新闻</summary>


完整列表共 162 条，写在 [Wiki · 新闻](wiki/News.md)，按时间倒序收着；这里列最近 5 条。

- [2026.12.21] 新华社2026年12月21日金边报道，2026澜湄地区传统医药合作大会在柬埔寨金边举行，柬埔寨卫生部大臣及澜湄六国传统医药专家齐聚一堂，深化区域传统医药交流合作与临床实践互鉴。 [[链接](https://english.news.cn/20261221/273a02f2c5d747a99efaeea618f65372/c.html)]
- [2026.12.20] 新华社2026年12月20日报道，自1996年首批中国援纳米比亚医疗队协助卡图图拉医院建立中医针灸科室以来，30年间累计派出17批医疗队，以中医针灸诊疗服务当地患者、促进中纳传统医学交流。 [[链接](https://www.news.cn/world/20261220/3eb6a81c1ff74ccda861a3a194a9ad85/c.html)]
- [2026.12.18] 国家中医药管理局规划财务司工作动态，官网发布时间2026-12-18 08:56。近日，智慧中医医院试点项目中期推进交流会在江苏南京召开，国家中医药局党组成员、副局长王思成出席并讲话。会议指出，智慧中医医院试点项目旨在加快推进数智赋能中医药传承创新发展。 [[国家中医药管理局](http://www.natcm.gov.cn/guicaisi/gongzuodongtai/2026-12-18/39406.html)]
- [2026.12.16] 香港浸会大学中医药学院卞兆祥教授团队与兰州大学世界卫生组织指南实施与知识转化合作中心陈耀龙教授团队联合发布首个以临床问题为导向的人工智能驱动中西医协作临床证据平台 ACE-iMed（AI-empowered Clinical Evidence for Integrated Chinese-Western Medicine）。 [[新闻稿](https://www.hkbu.edu.hk/zh_cn/whats-new/press-release/2026/1216-hkbu-launches-evidence-platform-for-integrated-chinese-western-medicine-to-break-down-language-barriers-support-clinical-practice-and-research-and-advance-the-internationalisation-of-chinese-medicine.html)] [[平台](https://www.aceimed.org/)]
- [2026.12.15] 国家中医药管理局2026年12月15日公开答复十四届全国人大四次会议第0129号建议，披露截至目前全国乡镇卫生院和社区卫生服务中心已设置中医馆4.2万个，覆盖率达97%以上，并持续推进中医馆服务能力提升与中医阁建设。 [[国家中医药管理局](http://www.natcm.gov.cn/bangongshi/gongzuodongtai/2026-12-15/39353.html)]


</details>

---

要搜索或按标签筛，用[项目页](https://tcmlm.cn/)。说明写在 [Wiki](wiki/Home.md)。
改条目请编辑 `data/catalog.yml`，再运行 `python3 scripts/build_readme.py`，不要直接改这个 README。
