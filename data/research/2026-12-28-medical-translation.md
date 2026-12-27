# 中医 AI 资料怎么比？从汉越医籍翻译到专利同族

[English](#english) · [研究任务](../../README.md) · [早期专利导读](2026-12-27-patent-evidence.md)

### 一句古文，两种输入

先选一条含方名、药名的短句，保留底本和页码。固定量化方式，分别看术语、句意和漏译。第二套配置增加汉越读音，文件内容也变了，单靠这两次结果无法分辨读音的作用。

- [汉越医籍翻译 · Qwen3.6-27B 量化版](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/tree/466f7654c290ccc31862cad6f0e483b19bd3ac70) · [推理设置](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/blob/466f7654c290ccc31862cad6f0e483b19bd3ac70/inference.json) · Q4_K_M 16,810,713,536 字节 (87c9c412ba31), Q8_0 29,047,083,456 字节 (e8c32d61e810)
- [汉越医籍翻译 · Qwen3.6-27B 读音辅助版 v2](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/tree/9c43729001dc8c7cc0953544f3320fb03b7c5a92) · [推理设置](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json) · Q4_K_M 16,810,713,632 字节 (78f601b06731), Q8_0 29,047,083,552 字节 (3ba33abe47ca)

括号内为文件 SHA-256 的前 12 位。只查文件清单和设置，未运行模型。以下两份试题也未查到明确许可，复用前请联系发布者。

### 试题、答案和撤回记录

- [YHCT-MCQ-Reasoning-10K · 越南语传统医学问答记录](https://huggingface.co/datasets/Maverfrick/YHCT-MCQ-Reasoning-10K/tree/ca14075a06e2471979f9f2f61766767a19ba128b) · 版本说明列出 10,174 条训练记录和 535 条测试记录。每条包含来源、页码、题型、答案字母和对话等字段。
- [YHCT V2.1 · 越南传统医学 500 道试题](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/003cddc56c909101b727fd90e36ec20597d6988d) · 第二版和 2.1 版各列 500 题。新版更换全部题号，200 项临床描述经 AI 辅助改写，答案单独保管。 [旧版](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/9b063f4cce274f1ad7ae544f95bcf7ef337132e9)
- [VietMed-MCQ 的版本登记](https://api.datacite.org/dois/10.48550/arxiv.2601.03792)记录作者在 2026-06-10 撤回预印本。这里不把摘要题量计入可用试题。
- 韩医师资格考试研究的[预印本](https://arxiv.org/abs/2303.17807v2)、[期刊论文](https://doi.org/10.1371/journal.pdig.0000416)和[更正](https://doi.org/10.1371/journal.pdig.0001000)一起读，按一项研究计。

### 21 个专利族，36 份公开文本

针灸记录有六份文本，其中两份日本文本共用一个申请号。药对预测的中国申请和荷兰申请有相同优先权日和同族号。下表提出复核问题，专利文本本身不能证明临床效果或当前权利状态。

| 研究任务 | 公开文本 | 核对什么 |
|---|---|---|
| 针灸前后的症状变化如何与操作记录对应？ | [US20230178210A1](https://patents.google.com/patent/US20230178210A1/en) · [DE112021000738T5](https://patents.google.com/patent/DE112021000738T5/zh) · [CN115104158A](https://patents.google.com/patent/CN115104158A/zh) · [JP2022039510A](https://patents.google.com/patent/JP2022039510A/en) · [WO2022044912A1](https://patents.google.com/patent/WO2022044912A1/en) · [JP6892169B1](https://patents.google.com/patent/JP6892169B1/en) | 日本的两份文本共用一个申请号。比较前后评分时，还要问有没有对照组和随访。 |
| 怎样把《伤寒论》中的病、证、症、法、方连起来？ | [CN114996477A](https://patents.google.com/patent/CN114996477A/en) · [CN114996477B](https://patents.google.com/patent/CN114996477B/zh) | 试用一段原文检查“证”和“症”有没有混在一起，再沿关系回到原句。 |
| 中医药知识图谱里的属性变了，查询结果怎么跟着变？ | [CN118395021A](https://patents.google.com/patent/CN118395021A/en) · [CN118395021B](https://patents.google.com/patent/CN118395021B/zh) | 用同一实体在两个日期的记录测试，核对结果能否指明对应版本。 |
| 大模型如何回答中药炮制问题？ | [CN119537544A](https://patents.google.com/patent/CN119537544A/zh) | 比较两种炮制方法时，逐条核对回答中的原料名、步骤和原文出处。 |
| 怎样从中医古籍目录定位知识图谱的原文？ | [CN117494811A](https://patents.google.com/patent/CN117494811A/zh) · [CN117494811B](https://patents.google.com/patent/CN117494811B/zh) | 同一古籍换个版本，页码就可能变化。核对时先记录底本和卷次。 |
| 分完舌色后，怎样量化偏红或偏紫的程度？ | [CN116543414A](https://patents.google.com/patent/CN116543414A/zh) | 查表时把类别正确率和颜色数值误差分开，另看拍摄光源有没有统一。 |
| 问完症状，系统何时还需要看舌象？ | [CN112216383A](https://patents.google.com/patent/CN112216383A/zh) · [CN112216383B](https://patents.google.com/patent/CN112216383B/zh) | 分别记录少问了几题，以及加入舌象后哪些判断发生变化。 |
| 病历里的不同说法怎样归成同一个症状？ | [CN109102899A](https://patents.google.com/patent/CN109102899A/zh) | 用包含否定和时间变化的句子检查匹配结果，避免把过去的症状当成当前表现。 |
| 用药物组合和剂量预测方剂的功效类别 | [CN106803012B](https://patents.google.com/patent/CN106803012B/zh) · [CN106803012A](https://patents.google.com/patent/CN106803012A/zh) | 同名方剂的不同版本若被分到训练和测试两边，分数可能偏高。先按方源去重。 |
| 舌象、脉象和问诊信息怎样合在一起？ | [CN1759804A](https://patents.google.com/patent/CN1759804A/zh) | 把缺少脉象和缺少舌象的情况分开测试，观察推断结果是否稳定。 |
| 怎样在一套装置里采集舌象、面象和脉象？ | [CN205215184U](https://patents.google.com/patent/CN205215184U/zh) | 先核对采集部件和连接方式。模型识别性能还要另查实验。 |
| 如何把病症和药物特征换算成组方分数？ | [CN107729714A](https://patents.google.com/patent/CN107729714A/zh) | 处方指数是模型的计算结果。判断疗效还需核对患者结局和研究设计。 |
| 从中药工艺知识图谱到生产路线 | [CN117076689A](https://patents.google.com/patent/CN117076689A/zh) | 从一个候选步骤反查设备、原料和工艺条件，再看有没有试制验证。 |
| 四诊资料进入医院数据系统后怎样使用？ | [CN107066814A](https://patents.google.com/patent/CN107066814A/en) | 逐步核对哪些内容由医生填写、哪些由系统检索，哪些来自计算。 |
| 中医辅助分析的训练数据和上传资料如何区分？ | [CN116364278A](https://patents.google.com/patent/CN116364278A/en) | 先核对历史库和上传样本有无重叠，再看新样本的结果。 |
| 写病历时怎样查找相似的旧医案？ | [CN114528419A](https://patents.google.com/patent/CN114528419A/zh) | 先检查相似的理由能否从病历原文核实，并排除同一病例的重复记录。 |
| 症状组合如何分别用于证型和方剂预测？ | [CN116580808A](https://patents.google.com/patent/CN116580808A/en) | 分别报告两项预测结果，并检查证型出错时方剂预测如何变化。 |
| 用古籍与图神经网络研究中药药对 | [CN118212977A](https://patents.google.com/patent/CN118212977A/zh) · [NL2037986A](https://patents.google.com/patent/NL2037986A/en) · [NL2037986B1](https://patents.google.com/patent/NL2037986B1/zh) | 古籍共现、模型预测和实验验证要分开记录。中国和荷兰三份文本属于一个专利族。 |
| 如何从中药名称查到一段可读的回答？ | [CN118349657B](https://patents.google.com/patent/CN118349657B/zh) · [CN118349657A](https://patents.google.com/patent/CN118349657A/zh) | 保留每次检索走过的关系，检查回答有没有超出图谱所提供的信息。 |
| 问诊系统下一步该问什么？ | [CN119581064B](https://patents.google.com/patent/CN119581064B/en) · [CN119581064A](https://patents.google.com/patent/CN119581064A/zh) | 比较提问顺序时，同时记录提问数和遗漏的关键信息。 |
| 从症状共现到证型识别 | [CN113593698B](https://patents.google.com/patent/CN113593698B/en) · [CN113593698A](https://patents.google.com/patent/CN113593698A/zh) | 先按病例划分训练集和测试集，再检查建图时有没有混入测试资料。 |

核对日期为 2026-12-28。

## English

[Research tasks](../../README_EN.md) · [Earlier patent guide](2026-12-27-patent-evidence.md#english)

### One sentence, two input formats

Choose a short sentence with a formula and ingredient names. Record the edition and page, hold quantization constant and check terminology, meaning and omissions. Both the input and the files change in v2, so the effect of readings is not isolated.

- [Han–Viet medical translation · Qwen3.6-27B GGUF](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/tree/466f7654c290ccc31862cad6f0e483b19bd3ac70) · [Inference settings](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/blob/466f7654c290ccc31862cad6f0e483b19bd3ac70/inference.json) · Q4_K_M 16,810,713,536 bytes (87c9c412ba31), Q8_0 29,047,083,456 bytes (e8c32d61e810)
- [Han–Viet medical translation · Qwen3.6-27B with readings, v2](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/tree/9c43729001dc8c7cc0953544f3320fb03b7c5a92) · [Inference settings](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json) · Q4_K_M 16,810,713,632 bytes (78f601b06731), Q8_0 29,047,083,552 bytes (3ba33abe47ca)

Parentheses give the first 12 SHA-256 characters. Only listings and settings were inspected. No model was run. Neither these releases nor the question sets below list clear reuse terms.

### Questions, answers and withdrawals

- [YHCT-MCQ-Reasoning-10K · Vietnamese traditional medicine questions](https://huggingface.co/datasets/Maverfrick/YHCT-MCQ-Reasoning-10K/tree/ca14075a06e2471979f9f2f61766767a19ba128b) · The release lists 10,174 training and 535 test records. Its schema includes source and page identifiers, question type, an answer letter and a message sequence.
- [YHCT V2.1 · 500 Vietnamese traditional medicine questions](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/003cddc56c909101b727fd90e36ec20597d6988d) · Both v2.0 and v2.1 list 500 questions. The update changes all identifiers and reports 200 AI-assisted rewrites of case descriptions. Answers are held separately. [Earlier version](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/9b063f4cce274f1ad7ae544f95bcf7ef337132e9)
- The [VietMed-MCQ registration](https://api.datacite.org/dois/10.48550/arxiv.2601.03792) records a withdrawal on 2026-06-10. Its abstract count is excluded from available questions.
- Read the Korean licensing [preprint](https://arxiv.org/abs/2303.17807v2), [article](https://doi.org/10.1371/journal.pdig.0000416) and [correction](https://doi.org/10.1371/journal.pdig.0001000) as one study.

### 21 families and 36 patent publications

Six publications concern acupuncture records. Two Japanese documents share an application. The Chinese and Dutch filings on herb pairs have the same priority date and family ID. The questions below guide reading. Verify clinical claims and current rights separately.

| Task | Publications | Reading check |
|---|---|---|
| Linking acupuncture sessions to symptom reports | [US20230178210A1](https://patents.google.com/patent/US20230178210A1/en) · [DE112021000738T5](https://patents.google.com/patent/DE112021000738T5/zh) · [CN115104158A](https://patents.google.com/patent/CN115104158A/zh) · [JP2022039510A](https://patents.google.com/patent/JP2022039510A/en) · [WO2022044912A1](https://patents.google.com/patent/WO2022044912A1/en) · [JP6892169B1](https://patents.google.com/patent/JP6892169B1/en) | Both Japanese publications share one application. Check for a comparison group and follow-up before interpreting score changes. |
| A graph of five concept types in the Treatise on Cold Damage | [CN114996477A](https://patents.google.com/patent/CN114996477A/en) · [CN114996477B](https://patents.google.com/patent/CN114996477B/zh) | Trace a relation back to its passage and check whether symptoms and patterns remain distinct. |
| Tracking changing attributes in a Chinese medicine graph | [CN118395021A](https://patents.google.com/patent/CN118395021A/en) · [CN118395021B](https://patents.google.com/patent/CN118395021B/zh) | Query the same entity at two dates and check whether the result identifies its source version. |
| Using a knowledge graph to train a model for herb processing questions | [CN119537544A](https://patents.google.com/patent/CN119537544A/zh) | For two preparations, check the material, sequence of steps and supporting passages separately. |
| Finding passages for a graph of medical classics | [CN117494811A](https://patents.google.com/patent/CN117494811A/zh) · [CN117494811B](https://patents.google.com/patent/CN117494811B/zh) | Record the edition and volume before checking page numbers against another printing. |
| Quantifying redness and purple hues after tongue classification | [CN116543414A](https://patents.google.com/patent/CN116543414A/zh) | Separate classification accuracy from colour estimation error and check the lighting conditions. |
| Deciding when a symptom interview needs tongue information | [CN112216383A](https://patents.google.com/patent/CN112216383A/zh) · [CN112216383B](https://patents.google.com/patent/CN112216383B/zh) | Count questions saved and identify the decisions that change when tongue information is added. |
| Normalizing symptom phrases before pattern matching | [CN109102899A](https://patents.google.com/patent/CN109102899A/zh) | Test negation and time expressions to see whether a past symptom becomes a current finding. |
| Predicting formula categories from ingredients and dose | [CN106803012B](https://patents.google.com/patent/CN106803012B/zh) · [CN106803012A](https://patents.google.com/patent/CN106803012A/zh) | Group related formula versions by source before splitting the data to reduce leakage. |
| Combining tongue and pulse features with interview data | [CN1759804A](https://patents.google.com/patent/CN1759804A/zh) | Withhold pulse and tongue inputs separately and compare the stability of the inferred patterns. |
| A device for collecting tongue, face and pulse information | [CN205215184U](https://patents.google.com/patent/CN205215184U/zh) | Check the components and their connections. Recognition performance needs separate experiments. |
| Scoring formulas with fuzzy representations of symptoms and herbs | [CN107729714A](https://patents.google.com/patent/CN107729714A/zh) | A formula score is a model output. Treatment effects require outcome data and a suitable study design. |
| Planning a manufacturing route with a process graph | [CN117076689A](https://patents.google.com/patent/CN117076689A/zh) | For a proposed step, trace equipment, inputs and operating conditions and look for pilot validation. |
| Following four-examination records through hospital analytics | [CN107066814A](https://patents.google.com/patent/CN107066814A/en) | Identify clinician entries, retrieved records and computed outputs at each step. |
| Separating model training and uploaded records | [CN116364278A](https://patents.google.com/patent/CN116364278A/en) | Check overlap between uploaded cases and the historical library before interpreting performance on new records. |
| Retrieving similar cases while writing a clinical record | [CN114528419A](https://patents.google.com/patent/CN114528419A/zh) | Verify the reason for each match in the original text and separate duplicate records of one case. |
| Separate predictions for patterns and formulas | [CN116580808A](https://patents.google.com/patent/CN116580808A/en) | Report the two predictions separately and check how formula outputs change when a pattern is misclassified. |
| Predicting herb pairs from historical records and graph features | [CN118212977A](https://patents.google.com/patent/CN118212977A/zh) · [NL2037986A](https://patents.google.com/patent/NL2037986A/en) · [NL2037986B1](https://patents.google.com/patent/NL2037986B1/zh) | Record historical co-occurrence, predictions and experiments separately. The Chinese and two Dutch publications share a family. |
| Turning a traversal of a herb graph into an answer | [CN118349657B](https://patents.google.com/patent/CN118349657B/zh) · [CN118349657A](https://patents.google.com/patent/CN118349657A/zh) | Trace the relations used in retrieval and check whether the answer adds unsupported information. |
| Choosing the next symptom question | [CN119581064B](https://patents.google.com/patent/CN119581064B/en) · [CN119581064A](https://patents.google.com/patent/CN119581064A/zh) | Compare question counts alongside important information missed by each ordering. |
| From symptom co-occurrence to pattern recognition | [CN113593698B](https://patents.google.com/patent/CN113593698B/en) · [CN113593698A](https://patents.google.com/patent/CN113593698A/zh) | Split cases before graph construction and check whether any test cases contributed to the graph. |

Checked on 2026-12-28.
