# 中医 AI 专利里，系统究竟做了哪一步？

[English](#english) · [研究任务](../../README.md) · [如何核对专利同族](2026-12-27-patent-families.md)

同样叫“智能问答”，有的把一句话改写为查询语句，有的让模型看过检索结果再回答。先确定输出是哪一种，再选评测方法。

下表按 34 个专利族整理 49 份公开文本。A 和 B 文本可能属于同一申请。点击编号看原始题录和引证表。最后一列是阅读建议。

### 从提问到有出处的回答

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 把中药问题转成图谱查询 | [CN117591655A](https://patents.google.com/patent/CN117591655A/zh) | 分别测试药名别称、提问意图和图中没有答案时的表现。 |
| 结合专门训练与多层检索的中医问答 | [CN120429399A](https://patents.google.com/patent/CN120429399A/zh) | 把不开检索和只开检索的结果放在一起，区分两部分的贡献。 |
| 联合向量检索与图谱检索的中医问答 | [CN119170258A](https://patents.google.com/patent/CN119170258A/zh) · [CN119170258B](https://patents.google.com/patent/CN119170258B/zh) | 核对找回的关系是否支持回答里的每一项主张。 |
| 按问题提取子图辅助大模型回答 | [CN120086339A](https://patents.google.com/patent/CN120086339A/zh) | 用相同问题对比只给原文、只给子图和两者都给时的回答。 |
| 先预测证型，再检索资料供大模型回答 | [CN120340777A](https://patents.google.com/patent/CN120340777A/zh) | 单独检查第一步分错时，后续检索能否纠正错误。 |
| 合并多种模型的证候预测结果 | [CN119811689B](https://patents.google.com/patent/CN119811689B/zh) · [CN119811689A](https://patents.google.com/patent/CN119811689A/zh) | 分别检查两级标签的概率校准和不一致情况。 |

### 多轮问诊与信息补全

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 用知识图谱决定下一轮问什么 | [CN110838368A](https://patents.google.com/patent/CN110838368A/zh) · [CN110838368B](https://patents.google.com/patent/CN110838368B/zh) | 查看答非所问、前后矛盾或没有回答时，系统如何继续。 |
| 方言语音与轻量化中医问答 | [CN121054227A](https://patents.google.com/patent/CN121054227A/zh) | 分别统计方言转写错误和回答错误，避免混为一项。 |
| 线上问诊如何发现信息缺口 | [CN120108762B](https://patents.google.com/patent/CN120108762B/zh) · [CN120108762A](https://patents.google.com/patent/CN120108762A/zh) | 检查无法远程取得的资料是否明确保留为缺失。 |
| 把图像、声音、问答和脉象放在一起分析 | [CN107242857A](https://patents.google.com/patent/CN107242857A/zh) | 核对四类资料是否来自同一人、同一次采集。 |
| 把主诉拆成可比较的症状词 | [CN109166619A](https://patents.google.com/patent/CN109166619A/zh) | 测试否定词、时间先后和症状轻重能否保留。 |

### 古籍、医案和视频怎么检索

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 把《本草纲目》草部整理成可查图谱 | [CN117094393A](https://patents.google.com/patent/CN117094393A/zh) | 重点核对古今异名和同一药名指代多个对象的情形。 |
| 把《伤寒论》辨证要素连成分层图谱 | [CN110827990B](https://patents.google.com/patent/CN110827990B/zh) · [CN110827990A](https://patents.google.com/patent/CN110827990A/zh) | 把原文、注解和系统推导出的关系分开核对。 |
| 从病案文字构建中医诊疗图谱 | [CN110334211A](https://patents.google.com/patent/CN110334211A/zh) | 分别核查实体边界、关系方向和原句定位。 |
| 从医案里找出概念之间的联系 | [CN109215797B](https://patents.google.com/patent/CN109215797B/zh) · [CN109215797A](https://patents.google.com/patent/CN109215797A/zh) | 抽查每轮新增的关系能否在具体原句中找到依据。 |
| 利用术语图谱检索中医药视频 | [CN116805013A](https://patents.google.com/patent/CN116805013A/zh) | 抽查专名误识别会不会让相关片段漏检。 |
| 连接针灸文献与病历中的同一概念 | [CN105808931B](https://patents.google.com/patent/CN105808931B/zh) · [CN105808931A](https://patents.google.com/patent/CN105808931A/zh) | 核查同穴异名、部位歧义和原始文献出处。 |
| 可视化针灸古籍和医案的知识联系 | [CN120353938A](https://patents.google.com/patent/CN120353938A/zh) | 把新增节点、修改过的关系和未变化的原文分开看。 |
| 从针灸医案整理症状、证型与方案关系 | [CN120089299A](https://patents.google.com/patent/CN120089299A/zh) | 查看反馈来自谁、如何记分，以及能否追溯更新前的记录。 |

### 图像里的颜色和局部特征

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 分别量化舌体和舌苔的颜色 | [CN110189383A](https://patents.google.com/patent/CN110189383A/zh) · [CN110189383B](https://patents.google.com/patent/CN110189383B/zh) | 跨设备比较时，先看白平衡、光源和人工判色的一致性。 |
| 用多任务网络区分舌象特征 | [CN107977671B](https://patents.google.com/patent/CN107977671B/zh) · [CN107977671A](https://patents.google.com/patent/CN107977671A/zh) | 按人分组评测，并逐项检查少见标签的召回率。 |
| 定位舌面图像里的齿痕 | [CN113989269B](https://patents.google.com/patent/CN113989269B/zh) · [CN113989269A](https://patents.google.com/patent/CN113989269A/zh) | 区分定位准不准和整张图有没有齿痕两种评测。 |

### 证型标签与多种输入

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 用卷积网络整理中医证型库 | [CN120319499A](https://patents.google.com/patent/CN120319499A/zh) | 核查扩充前后各证型的样本量和相似记录。 |
| 把症状输入映射到证型分类 | [CN107016438A](https://patents.google.com/patent/CN107016438A/zh) · [CN107016438B](https://patents.google.com/patent/CN107016438B/zh) | 核对不同病种是否共用同一套标签和评价样本。 |
| 从处方图学习证型分类 | [CN114582497A](https://patents.google.com/patent/CN114582497A/zh) | 检查推理时能否拿到建图所需的处方信息。 |
| 用神经网络整理痛经辨证信息 | [CN112168142B](https://patents.google.com/patent/CN112168142B/zh) · [CN112168142A](https://patents.google.com/patent/CN112168142A/zh) | 查清标注者如何处理多种证型同时出现的记录。 |
| 把多种临床信息接入医案图谱 | [CN115602273A](https://patents.google.com/patent/CN115602273A/zh) | 比较缺少某类输入时，系统还能保留哪些依据。 |

### 方剂检索与候选排序

| 方案 | 公开文本 | 复核时先看什么 |
|---|---|---|
| 按症状与个人特征筛选汉方药组合 | [JP7847910B1](https://patents.google.com/patent/JP7847910B1/en) | 核对哪些信息来自本人，哪些由系统推测，能否改正。 |
| 用《伤寒论》记录学习症状与药物的对应关系 | [CN113539412B](https://patents.google.com/patent/CN113539412B/zh) · [CN113539412A](https://patents.google.com/patent/CN113539412A/zh) | 先核对同方异名和重复条文是否跨越了训练集与测试集。 |
| 用多层图谱整理方剂推理依据 | [CN119943259A](https://patents.google.com/patent/CN119943259A/en) | 查看候选被排除时使用的阈值和证据。 |
| 用超图比较多位患者的证型与状态 | [CN114255851A](https://patents.google.com/patent/CN114255851A/en) | 与仅保留两两关系的图比较时，应使用相同的病例划分。 |
| 用知识图谱查找经典名方 | [CN112614565A](https://patents.google.com/patent/CN112614565A/zh) | 同名方剂可能出自不同版本，先核对底本与条文。 |
| 从问诊描述检索古方 | [CN113268511A](https://patents.google.com/patent/CN113268511A/zh) · [CN113268511B](https://patents.google.com/patent/CN113268511B/zh) | 看结果能否保留原书、卷次、原句和版本信息。 |
| 用图神经网络分析辨治记录 | [CN113628726A](https://patents.google.com/patent/CN113628726A/zh) · [CN113628726B](https://patents.google.com/patent/CN113628726B/zh) | 复核测试记录是否在训练阶段参与了建图。 |

### 顺着引证表读三份文件

主动问诊和《伤寒论》推理都列出了同一份建图申请。先看图谱里有哪些实体，再看两套系统如何使用这些关系。引证表本身不能证明系统使用了对方的代码。

[CN110838368A](https://patents.google.com/patent/CN110838368A/zh) · [CN110827990B](https://patents.google.com/patent/CN110827990B/zh) · [CN110334211A](https://patents.google.com/patent/CN110334211A/zh)

核对日期为 2026-12-27。这里整理的是公开方案，临床表现、实施许可和现行法律状态仍需独立核查。

## English

[Research tasks](../../README_EN.md) · [Checking families](2026-12-27-patent-families.md#english)

A question can be converted to a database query or passed to a language model with retrieved evidence. Choose a test that matches the proposed output.

The tables cover 49 publications from 34 families. A and B documents can refer to the same filing. Follow the numbers to check citations. The last column suggests questions to ask.

### Questions and supporting evidence

| Proposal | Publications | What to check |
|---|---|---|
| Translating herbal questions into graph queries | [CN117591655A](https://patents.google.com/patent/CN117591655A/zh) | Test aliases, intent detection and questions with no matching fact separately. |
| Domain training and multilevel retrieval for TCM questions | [CN120429399A](https://patents.google.com/patent/CN120429399A/zh) | Compare retrieval on and off with training held constant. |
| Vector and graph retrieval for TCM questions | [CN119170258A](https://patents.google.com/patent/CN119170258A/zh) · [CN119170258B](https://patents.google.com/patent/CN119170258B/zh) | Check that the retrieved relations support each claim in the response. |
| Passing question-specific subgraphs to a language model | [CN120086339A](https://patents.google.com/patent/CN120086339A/zh) | Compare text, subgraphs and combined context on identical questions. |
| Pattern classification followed by passage retrieval | [CN120340777A](https://patents.google.com/patent/CN120340777A/zh) | Measure how often retrieval can recover from an incorrect first prediction. |
| Combining probability estimates for pattern prediction | [CN119811689B](https://patents.google.com/patent/CN119811689B/zh) · [CN119811689A](https://patents.google.com/patent/CN119811689A/zh) | Check calibration and disagreements at each label level. |

### Interviews and missing information

| Proposal | Publications | What to check |
|---|---|---|
| Choosing follow-up questions with a clinical graph | [CN110838368A](https://patents.google.com/patent/CN110838368A/zh) · [CN110838368B](https://patents.google.com/patent/CN110838368B/zh) | Examine handling of irrelevant, inconsistent or missing answers. |
| Dialect-aware voice interviews | [CN121054227A](https://patents.google.com/patent/CN121054227A/zh) | Score transcription and response errors separately for each dialect. |
| Identifying missing information in online interviews | [CN120108762B](https://patents.google.com/patent/CN120108762B/zh) · [CN120108762A](https://patents.google.com/patent/CN120108762A/zh) | Verify that unavailable observations remain marked as missing. |
| Joint analysis of four diagnostic modalities | [CN107242857A](https://patents.google.com/patent/CN107242857A/zh) | Verify that all modalities refer to the same person and visit. |
| Normalizing symptoms in free-text complaints | [CN109166619A](https://patents.google.com/patent/CN109166619A/zh) | Test whether negation, chronology and severity survive normalization. |

### Searching texts, case notes and video

| Proposal | Publications | What to check |
|---|---|---|
| Indexing the herb section of Bencao Gangmu | [CN117094393A](https://patents.google.com/patent/CN117094393A/zh) | Look for historical aliases and names that refer to more than one entity. |
| A layered reasoning graph for Shanghan Lun | [CN110827990B](https://patents.google.com/patent/CN110827990B/zh) · [CN110827990A](https://patents.google.com/patent/CN110827990A/zh) | Trace relations separately to primary passages, commentaries and system inferences. |
| Building clinical graphs from case narratives | [CN110334211A](https://patents.google.com/patent/CN110334211A/zh) | Audit entity boundaries, relation direction and sentence provenance separately. |
| Extracting non-taxonomic relations from case records | [CN109215797B](https://patents.google.com/patent/CN109215797B/zh) · [CN109215797A](https://patents.google.com/patent/CN109215797A/zh) | Sample each iteration and trace its new relations back to sentences. |
| Concept-based retrieval of TCM videos | [CN116805013A](https://patents.google.com/patent/CN116805013A/zh) | Inspect whether misrecognized terms hide relevant clips. |
| Mapping acupuncture records to literature concepts | [CN105808931B](https://patents.google.com/patent/CN105808931B/zh) · [CN105808931A](https://patents.google.com/patent/CN105808931A/zh) | Review point aliases, location ambiguities and source passages. |
| Visualizing acupuncture literature and case records | [CN120353938A](https://patents.google.com/patent/CN120353938A/zh) | Compare new nodes and revised relations with unchanged source passages. |
| A feedback graph of acupuncture case records | [CN120089299A](https://patents.google.com/patent/CN120089299A/zh) | Check who supplied feedback, how it was scored and whether prior graph versions remain accessible. |

### Colour and local image features

| Proposal | Publications | What to check |
|---|---|---|
| Quantifying tongue body and coating colours | [CN110189383A](https://patents.google.com/patent/CN110189383A/zh) · [CN110189383B](https://patents.google.com/patent/CN110189383B/zh) | Compare lighting, white balance and agreement among reviewers across devices. |
| Multitask tongue image classification | [CN107977671B](https://patents.google.com/patent/CN107977671B/zh) · [CN107977671A](https://patents.google.com/patent/CN107977671A/zh) | Split by participant and inspect recall for rare labels. |
| Multiscale detection of tooth marks on tongue images | [CN113989269B](https://patents.google.com/patent/CN113989269B/zh) · [CN113989269A](https://patents.google.com/patent/CN113989269A/zh) | Separate localization performance from image-level presence or absence. |

### Pattern labels and multiple inputs

| Proposal | Publications | What to check |
|---|---|---|
| Building a pattern catalogue with a convolutional network | [CN120319499A](https://patents.google.com/patent/CN120319499A/zh) | Compare pattern counts and near duplicates before and after augmentation. |
| Neural classification from symptom inputs | [CN107016438A](https://patents.google.com/patent/CN107016438A/zh) · [CN107016438B](https://patents.google.com/patent/CN107016438B/zh) | Check whether disease groups share labels or evaluation samples. |
| Pattern classification over a prescription graph | [CN114582497A](https://patents.google.com/patent/CN114582497A/zh) | Check which prescription features are actually available at prediction time. |
| DAELA-LSTM for pattern labels in dysmenorrhoea records | [CN112168142B](https://patents.google.com/patent/CN112168142B/zh) · [CN112168142A](https://patents.google.com/patent/CN112168142A/zh) | Check how reviewers treated records with overlapping labels. |
| Combining case graphs and multimodal features | [CN115602273A](https://patents.google.com/patent/CN115602273A/zh) | Check what evidence remains when one modality is absent. |

### Formula retrieval and ranking

| Proposal | Publications | What to check |
|---|---|---|
| Kampo sets conditioned on symptoms and personal attributes | [JP7847910B1](https://patents.google.com/patent/JP7847910B1/en) | Check which attributes are reported or inferred and whether users can correct them. |
| Symptom and herb matching in Shanghan Lun records | [CN113539412B](https://patents.google.com/patent/CN113539412B/zh) · [CN113539412A](https://patents.google.com/patent/CN113539412A/zh) | Check whether formula aliases or duplicate passages cross the train and test split. |
| Multilayer graphs for formula reasoning | [CN119943259A](https://patents.google.com/patent/CN119943259A/en) | Look for the threshold and evidence behind exclusions. |
| Hypergraph learning across groups of patient records | [CN114255851A](https://patents.google.com/patent/CN114255851A/en) | Use the same case split when comparing with pairwise graphs. |
| Graph search for classical formulas | [CN112614565A](https://patents.google.com/patent/CN112614565A/zh) | Check the edition and passage when a formula name has multiple sources. |
| Retrieving historical formulas from interview descriptions | [CN113268511A](https://patents.google.com/patent/CN113268511A/zh) · [CN113268511B](https://patents.google.com/patent/CN113268511B/zh) | Check whether results identify the book, volume, passage and edition. |
| Graph learning over structured TCM records | [CN113628726A](https://patents.google.com/patent/CN113628726A/zh) · [CN113628726B](https://patents.google.com/patent/CN113628726B/zh) | Check whether test records contributed edges during training. |

### Follow a cited document

An interview system and a classical reasoning system both cite the same graph construction publication. Compare graph entities and how each system uses relationships. A citation alone cannot establish code reuse.

[CN110838368A](https://patents.google.com/patent/CN110838368A/zh) · [CN110827990B](https://patents.google.com/patent/CN110827990B/zh) · [CN110334211A](https://patents.google.com/patent/CN110334211A/zh)

Checked on 2026-12-27. Verify clinical performance, licensing and current legal status separately.
