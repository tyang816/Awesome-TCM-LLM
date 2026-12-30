# 中医药与 AI 的临床研究登记

2026 年 12 月 30 日 · [中文对照表](../../wiki/ClinicalStudies.md) · [English index](../../wiki/ClinicalStudies_EN.md) · [主站导读](https://tcmlm.cn/topics/study-registrations/) · [RIS](../citations/registered-studies.ris) · [BibTeX](../citations/registered-studies.bib)

## 先看研究，再数论文

| 原始记录 | 读到哪里 | 容易混淆的数 |
| --- | --- | --- |
| [肺病辨证](https://clinicaltrials.gov/study/NCT03274908) · [论文](https://doi.org/10.2196/23082) | 摘要的 Methods 和 Results | 项目预计入组 200 万。论文用 14,075 份病历开发模型，另用 1,000 份独立病历测试。人和病历的计数单位也不同。 |
| [腰痛与脉波](https://clinicaltrials.gov/study/NCT03501771) · [方案](https://doi.org/10.1016/j.conctc.2019.100384) · [研究报告](https://doi.org/10.1155/2019/4024501) | 方案的招募计划、登记人数栏和报告摘要 | 计划 80 人，实际入组 42 人，频谱分析 41 人。人数变化原因需另查。 |
| [舌苔代谢物与胃癌](https://clinicaltrials.gov/study/NCT04793672) · [论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13913887/) | Participant cohort、队列特征和随机森林验证段落 | 项目入组 4,100 人。论文另列九家中心的 1,977 人队列。模型比较使用八家中心 1,648 人，其中 424 人来自独立验证中心。 |
| [太极研究](https://clinicaltrials.gov/study/NCT05690737) · [太极与针灸研究](https://clinicaltrials.gov/study/NCT06967909) · [合并分析](https://doi.org/10.1186/s10194-026-02488-8) | Study sources and participants | 两个登记号、173 名有基线资料的候选者、171 名进入分析的女性。干预开始前的资料可以研究关联，无法衡量预防效果。 |
| [生成式 AI 与中医教学](https://clinicaltrials.gov/study/NCT07891325) | Study Plan、Outcome Measures、Study Record Dates | 38 名实习生按院区分组。记录列出 2025 年 5 月 30 日实际完成，首次公开在 2026 年 10 月 23 日。不能据公开日期推算首次提交日。 |

## 收录范围

本批按 NCT 号去重，保留 127 项研究。72 项为观察性研究，55 项为干预性研究，其中 38 项标明随机分组。核查了 14 条原登记记录，并新增 113 条。另有 41 篇论文明确写出 30 个入选登记号，包括 16 篇方案。32 篇新录，9 篇补充出处。合并使用多项研究的论文只导出一次。

- 44 项在题名、研究说明、干预或结局中提到 AI 或具体学习方法。模型开发、设备辅助和教学研究可分别查看。另有两项只在关键词提到 AI 或机器学习，未计入 44 项。
- 14 项侧重预测或关联分析，50 项侧重数字采集与测量，19 项用于比较研究设计。每条登记只归入一组。
- 入组栏有 79 个预计数和 47 个实际数，另有一条缺失。撤回研究明确记录的 0 人保留为 0。45 条状态不明。19 条的首次公开日严格晚于有完整年月日的实际完成日。
- [NCT04434924](https://clinicaltrials.gov/study/NCT04434924) 改为观察性研究。首次公开日用作登记条目的目录日期，研究开始日另存。状态与时间可能更新，请回到登记历史核对。
- 对 [PMID 32733577](https://pubmed.ncbi.nlm.nih.gov/32733577/) 和 [PMID 39898556](https://pmc.ncbi.nlm.nih.gov/articles/PMC11792153/) 暂只确认文章引用了相应编号。研究人数、设计或分析对象与登记存在差异，样本关系待核。
- 论文中的登记号经摘要、研究方法、伦理声明或明确的试验登记栏核对。背景文献、相同题目、致谢和未经核实的关联推荐均不足以认定研究结果。两项同主题慢性肾病研究 [NCT04559958](https://clinicaltrials.gov/study/NCT04559958) 和 [NCT04708743](https://clinicaltrials.gov/study/NCT04708743) 分列。
- 通过 Crossref 双向核对 4 个预印本编号与 3 篇正式论文的关系。另核对 [补充文件](https://doi.org/10.3389/fphar.2025.1610575.s001) 与[所属方案](https://doi.org/10.3389/fphar.2025.1610575)的关系，均未重复建档。

## Searches and limitations

The [study guide](https://tcmlm.cn/en/topics/study-registrations/) compares source dates, enrolment and analysis sets. The [bilingual public index](../../wiki/ClinicalStudies_EN.md) provides links and citation exports. This is a selected bibliography, with no participant-level records or full text distributed here.

We queried [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/about-api) through API v2.0.5 using the eight expressions below. The returned data timestamp was `2026-12-29T10:00:05`. Search terms covered AI, imaging, devices, Korean medicine and Kampo. Counts overlap. The CJK-only query returned zero and does not establish the absence of relevant studies.

<details><summary>models · 112</summary>

`("traditional Chinese medicine" OR "Chinese medicine" OR "traditional East Asian Medicine" OR "traditional Korean medicine" OR "Kampo" OR "acupuncture" OR "moxibustion" OR "traditional Japanese medicine" OR "TCM syndrome" OR "traditional Asian medicine") AND ("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network" OR "large language model" OR "computer vision" OR "chatbot" OR "language models" OR "AI-assisted" OR "AI-based" OR "AI-powered" OR "AI-driven")`

</details>

<details><summary>tongue · 64</summary>

`("tongue diagnosis" OR "tongue examination" OR "tongue photograph" OR "tongue imaging" OR "tongue images" OR "tongue coating image" OR "tongue image" OR "tongue constitution")`

</details>

<details><summary>pulse · 411</summary>

`("pulse diagnosis" OR "pulse examination" OR "pulse wave analyzer" OR "pulse waveform" OR "pulse spectrum" OR "pulse-taking" OR "pulse-taking device" OR "radial pulse" OR "wrist pulse") AND ("traditional Chinese medicine" OR "Chinese medicine" OR "traditional East Asian Medicine" OR "traditional Korean medicine" OR "Kampo" OR "acupuncture" OR "moxibustion" OR "traditional Japanese medicine" OR "TCM syndrome" OR "traditional Asian medicine")`

</details>

<details><summary>acupoint · 20</summary>

`("acupuncture" OR "acupoint" OR "acupressure" OR "tui na" OR "tuina") AND ("robot" OR "robot-assisted" OR "acupoint location" OR "acupoint localization" OR "automatic identification" OR "intelligent" OR "adaptive algorithm")`

</details>

<details><summary>patterns · 81</summary>

`("syndrome differentiation" OR "constitution identification" OR "pattern identification" OR "syndrome identification" OR "body constitution" OR "pattern differentiation" OR "constitution diagnosis" OR "four diagnostic" OR "four examinations" OR "traditional Chinese medicine diagnosis") AND ("digital" OR "classifier" OR "algorithm" OR "predictive model" OR "decision support" OR "intelligent" OR "automated" OR "recognition" OR "prediction model" OR "natural language processing" OR "data mining" OR "intelligence" OR "AI")`

</details>

<details><summary>ehealth · 12</summary>

`("traditional Chinese medicine" OR "Chinese herbal medicine" OR "Traditional Korean Medicine" OR "Kampo" OR "Chinese Medicine" OR "Traditional East Asian Medicine") AND ("intelligent system" OR "health recommendation" OR "expert system" OR "digital diagnosis" OR "decision support" OR "chatgpt" OR "chat bot" OR "intelligent diagnosis" OR "deepseek" OR "robotic system" OR "image recognition")`

</details>

<details><summary>kampo · 49</summary>

`(Kampo OR "oriental medicine" OR "Sasang" OR "Hanbang" OR "traditional medicine" OR "Chinese herbal" OR "Chinese herb" OR "Chinese patent medicine" OR "traditional medicine pattern") AND ("artificial intelligence" OR "machine learning" OR "deep learning" OR "neural network" OR "large language model" OR "computer vision" OR "chatbot" OR "language models" OR "AI-assisted" OR "AI-based" OR "AI-powered" OR "AI-driven")`

</details>

<details><summary>cn1 · 0</summary>

`(舌诊 OR 中医 OR 中药 OR 针灸 OR 漢方 OR 한의학) AND (AI OR 智能 OR 人工知能 OR 인공지능)`

</details>


The searches returned 621 distinct identifiers. Following 17 earlier references added 13 more distinct identifiers. One more came from the methods of the [pooled migraine study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13721521/). Of these 635 candidates, 182 received a detailed registry check and 127 were selected. This pass prioritised Chinese medicine research with computational or digital measurement components, and selected comparison studies. It does not represent a systematic review of every candidate.

We matched identifiers and publication metadata with [PubMed](https://pubmed.ncbi.nlm.nih.gov/), [Europe PMC](https://europepmc.org/) and [Crossref](https://www.crossref.org/). We checked explicit mentions in abstracts or articles, including methods, ethics and registration notes. Related papers, background citations and acknowledgements require manual assessment. A single paper can use multiple studies and a single study may have multiple reports. Links flagged as identifier-only indicate unresolved cohort membership. Exported citations are for journal publications.

The records cover sites reported in mainland China, Hong Kong, Taiwan, South Korea, Singapore, France, Vietnam and Indonesia. Some entries omit locations. A missing results module does not establish that a paper is absent. Eight entries indicate a plan to share individual participant data. A sharing plan grants no access rights. Check the relevant institution, publication and data provider for conditions.

仍需核查中国临床试验注册中心、WHO ICTRP、ISRCTN、日本 jRCT 和 UMIN、韩国 CRIS 等来源及本地语种论文。登记内容可能修订，部分全文未能经接口读取。后续优先核对不同注册平台的重复记录、试验方案修订、实际分析样本及尚未确认的发表情况。

Further work includes local-language sources, cross-registry duplicates, version history and publications missing from indexed abstracts. The initial results do not cover ChiCTR, WHO ICTRP, ISRCTN, jRCT, UMIN or CRIS comprehensively. A keyword match, a registry entry or a study protocol does not establish clinical efficacy.
