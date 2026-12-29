# 5,120 道题来自多少张图？

[English](#what-was-counted) · [主站中文导读](https://tcmlm.cn/topics/evaluation-units/) · [16 篇论文 RIS](../citations/evaluation-units.ris) · [BibTeX](../citations/evaluation-units.bib) · [数据库入口核对](2026-12-29-database-sources.md)

这组舌象研究从六部专著整理了 **1,278 幅图**，设计了 **5,120 道单选题**。两项任务分别考查舌象特征识别和辅助诊断。引用成绩时先写清任务和题数。要讨论能否推广到新患者，还要查图片来源和划分方法。

## 查原文时先看哪里

| 想核对的问题 | 原文位置 | 摘录时保留什么 |
| --- | --- | --- |
| 题答对了多少 | [舌象研究](https://doi.org/10.19879/j.cnki.1005-5304.202606487) · [摘要方法与结果](https://opaj.napstic.cn/periodicalArticle/0120261200569149) | 27 款模型回答选择题。最好的通用模型两项成绩分别为 67.38% 和 80.91%。 |
| 反复测试增加了多少样本 | [发热辨证](https://doi.org/10.19879/j.cnki.1005-5304.202511566) · [方法](https://opaj.napstic.cn/periodicalArticle/0120260901081648) | 12 诊次用来调整因果图，另外 83 诊次测试三轮。独立测试诊次仍为 83。 |
| 一篇论文能提供几则医案 | [韩国医案分类](https://doi.org/10.13048/jkm.24049) · 摘要 | 343 篇文献提供 454 则医案。最高准确率和最高 F1 分属不同模型。 |
| 进入表格的是哪批人 | [韩医处方预测](https://doi.org/10.3390/biom12111604) · 表 2、表 3 | 973 人入选，其中 709 人特征齐全。另选 23 份已发表病例评估。 |
| 测试结果与训练结果相差多少 | [心绞痛证候分类](https://doi.org/10.19879/j.cnki.1005-5304.202407108) · [结果](https://opaj.napstic.cn/periodicalArticle/0120241200746346) | 平均训练 AUC 0.938，平均验证 AUC 0.927，测试 AUC 0.856，测试的 95% 置信区间为 0.751 至 0.961。 |
| 风险概率是否准确 | [高血压脉图模型](https://doi.org/10.19879/j.cnki.1005-5304.202411097) · [结果](https://opaj.napstic.cn/periodicalArticle/0120250701478986) | 三家医院共 295 人。AUC 看排序，校准曲线看概率，决策曲线看不同阈值下的净获益。 |
| 小类别有没有被忽略 | [流感辨证](https://doi.org/10.19879/j.cnki.1005-5304.202403074) · [方法与结果](https://opaj.napstic.cn/periodicalArticle/0120240901655944) | 1,011 份样本分成 453、152、406 三组。宏平均 F1 对三类给相同权重。 |

### 有两篇论文，会有两批人吗？

[试验方案](https://doi.org/10.1155/2013/348272)与[结果论文](https://doi.org/10.1016/j.jep.2014.06.010)都指向 [NCT01864837](https://clinicaltrials.gov/study/NCT01864837)。登记预计纳入 60 人，结果报告也有 60 人。汇总时保留两篇引文，研究只计一次。30 分钟内的两次图像采集用于检查设备重测。两周后重新读图属于评定者复评。

| 一致性问题 | 分母与对照 |
| --- | --- |
| [评定者之间](https://doi.org/10.1089/acm.2019.0260) | 38 名针灸师判断同一组 10 人的资料。人数和评定次数分列。 |
| [多篇研究之间](https://doi.org/10.1089/acm.2019.0197) | 21 篇纳入文献中，9 项报告两两一致率，平均 57%。另有 7 项报告 Cohen κ，平均 0.34。两组可能重叠，不能把两项统计量合并。 |
| [日本问卷](https://doi.org/10.7730/jscm.2012.24.2.008) | 119 人入组，112 人复测。核对 77 题中的可计算项。 |
| [越南问卷](https://doi.org/10.7730/jscm.2014.26.1.064) | 135 人完成两轮。原表 91 题，78 题进入分析，其中 75 题可计算 κ。见[韩文原文 II.2、III.2 与表 2](https://oak.go.kr/central/journallist/journaldetail.do?article_seq=14716)。 |

### 语料、标注与模型训练量

- [CMID](https://doi.org/10.1186/s12911-020-1122-3) 的 12,000 是问题数。人工标注了 4 个大类和 36 个小类。[迁移后的目录](https://github.com/IMU-MachineLearningSXD/CMID/tree/e5023d580ed608d490f18b23c246520396823f0b)另列模型识别的实体，并限定科研用途。
- [Evi-BERT](https://doi.org/10.3389/frai.2024.1454945) 的 48,523 是来源文献数，24,244 是标注数据点。提取证据信息的 F1 为 0.938。[后续研究](https://doi.org/10.1186/s12874-024-02430-z)以十份系统综述为例测试筛选流程，另看漏检与耗时。
- [ChiMed 初版论文表 1](https://aclanthology.org/W19-5027/)列 46,731 个问题。[项目扩大后的版本](https://github.com/yuanheTian/ChiMed/tree/0eedc713cc253959a6b2cb4919b44bd43535fc42)列 200,744 个问题。[ChiMST 第 3.1 节](https://aclanthology.org/2022.lrec-1.607/)说明又从中抽样标注 1,000 条。[ChiMed-GPT 表 2](https://aclanthology.org/2024.acl-long.386/)按训练阶段列举样本。引用时也要区分 [Qilin-Med 的同名语料](https://github.com/williamliujl/Qilin-Med/tree/9b96dc6232af1685f46db6d63f7cfc1dee9d6ed6)。
- [DISC 项目](https://github.com/FudanDISC/DISC-MedLLM/blob/7e84ece91eb2eebcf0fef336b754510d3ac8c7bb/README.md)描述超过 47 万条训练材料。[公开版本](https://huggingface.co/datasets/Flmc/DISC-Med-SFT/tree/b10eedfc23530ebe257a149b00db73c4162fbfc3)的 [train 划分](https://datasets-server.huggingface.co/info?dataset=Flmc%2FDISC-Med-SFT)有 464,898 行，未公开行为偏好部分。不能通过相减推算未公开样本数。
- [Memory-SAM 摘要](https://arxiv.org/abs/2510.15849v3)评测 600 张照片。[配套公开版本](https://huggingface.co/datasets/Mark-CHAE/SM-Tongue-Public-Original512/tree/b48dd318ae9fab1196871a4737a69e1a4bb228dc)列出 2,155 张图片与 20 个检索示例。两组照片是否重叠，需核对具体划分。

## What was counted?

[Chinese](#5120-道题来自多少张图) · [Read on TCMLM](https://tcmlm.cn/en/topics/evaluation-units/) · [16 articles in RIS](../citations/evaluation-units.ris) · [BibTeX](../citations/evaluation-units.bib) · [Database sources](2026-12-29-database-sources.md)

The tongue-image study drew **1,278 images** from six books and wrote **5,120 multiple-choice questions**. The two tasks tested feature identification and diagnostic reasoning. Report the task and question count alongside accuracy. Generalization to new patients needs separate evidence about image sources and splitting.

| Check | Source location | Data to keep |
| --- | --- | --- |
| Question accuracy | [Tongue images](https://doi.org/10.19879/j.cnki.1005-5304.202606487) · [Methods and results](https://opaj.napstic.cn/periodicalArticle/0120261200569149) | 27 models answered questions. The leading general model scored 67.38% and 80.91% on the two tasks. |
| Repeated testing | [Fever study](https://doi.org/10.19879/j.cnki.1005-5304.202511566) · [Methods](https://opaj.napstic.cn/periodicalArticle/0120260901081648) | 12 visits informed the graph. The same 83 test visits were used in three rounds. |
| Cases per article | [Korean case reports](https://doi.org/10.13048/jkm.24049) · Abstract | 343 papers yielded 454 cases. The leaders for accuracy and F1 differed. |
| Records used in each table | [Prescription prediction](https://doi.org/10.3390/biom12111604) · Tables 2 and 3 | 709 of 973 participants had complete features. A separate evaluation used 23 published cases. |
| Validation and test scores | [Stable angina](https://doi.org/10.19879/j.cnki.1005-5304.202407108) · [Results](https://opaj.napstic.cn/periodicalArticle/0120241200746346) | Mean training AUC 0.938, validation 0.927, test 0.856 with a 95% interval of 0.751 to 0.961. |
| Predicted risk | [Pulse wave study](https://doi.org/10.19879/j.cnki.1005-5304.202411097) · [Results](https://opaj.napstic.cn/periodicalArticle/0120250701478986) | 295 people at three hospitals. AUC assesses ranking, calibration checks predicted probabilities and decision curves assess net benefit at different thresholds. |
| Unequal classes | [Influenza](https://doi.org/10.19879/j.cnki.1005-5304.202403074) · [Methods and results](https://opaj.napstic.cn/periodicalArticle/0120240901655944) | The three groups contained 453, 152 and 406 samples. Macro F1 weights each group equally. |

### Can two papers describe one study?

The [protocol](https://doi.org/10.1155/2013/348272) and [results](https://doi.org/10.1016/j.jep.2014.06.010) refer to [NCT01864837](https://clinicaltrials.gov/study/NCT01864837). The target and reported enrollment were both 60. Keep both citations and count one study. Repeat imaging took place within 30 minutes. Human raters read images again after two weeks.

| Agreement question | Denominator and comparison |
| --- | --- |
| [Raters](https://doi.org/10.1089/acm.2019.0260) | 38 acupuncturists assessed material from the same 10 people. Keep the number of ratings separate. |
| [Review](https://doi.org/10.1089/acm.2019.0197) | Of 21 articles, nine studies reported pairwise agreement averaging 57%. Seven reported Cohen’s κ averaging 0.34. The subsets may overlap and the statistics measure different quantities. |
| [Questionnaire in Japan](https://doi.org/10.7730/jscm.2012.24.2.008) | 119 enrolled and 112 returned. Check which of the 77 items yielded a statistic. |
| [Questionnaire in Vietnam](https://doi.org/10.7730/jscm.2014.26.1.064) | 135 completed both rounds. Of 91 items, 78 entered analysis and 75 allowed κ estimation. See [II.2, III.2 and Table 2 in Korean](https://oak.go.kr/central/journallist/journaldetail.do?article_seq=14716). |

### Corpora, annotations and training counts

- [CMID](https://doi.org/10.1186/s12911-020-1122-3) counts 12,000 questions and two levels of manual intent labels, with 4 and 36 categories. The [new repository](https://github.com/IMU-MachineLearningSXD/CMID/tree/e5023d580ed608d490f18b23c246520396823f0b) distinguishes model-generated entities and limits use to research.
- [Evi-BERT](https://doi.org/10.3389/frai.2024.1454945) describes 48,523 source articles and 24,244 annotation points. An extraction F1 of 0.938 concerns evidence elements. The [follow-up](https://doi.org/10.1186/s12874-024-02430-z) evaluated screening across ten reviews.
- [ChiMed Table 1](https://aclanthology.org/W19-5027/) reports 46,731 questions. The [expanded release](https://github.com/yuanheTian/ChiMed/tree/0eedc713cc253959a6b2cb4919b44bd43535fc42) lists 200,744. [ChiMST §3.1](https://aclanthology.org/2022.lrec-1.607/) explains the sample of 1,000 records. [ChiMed-GPT Table 2](https://aclanthology.org/2024.acl-long.386/) lists training units. Distinguish [Qilin-Med’s collection of the same name](https://github.com/williamliujl/Qilin-Med/tree/9b96dc6232af1685f46db6d63f7cfc1dee9d6ed6).
- The [DISC project](https://github.com/FudanDISC/DISC-MedLLM/blob/7e84ece91eb2eebcf0fef336b754510d3ac8c7bb/README.md) describes over 470,000 training examples. The [public release](https://huggingface.co/datasets/Flmc/DISC-Med-SFT/tree/b10eedfc23530ebe257a149b00db73c4162fbfc3) lists [464,898 train rows](https://datasets-server.huggingface.co/info?dataset=Flmc%2FDISC-Med-SFT) and excludes preference data. Subtracting rounded counts cannot recover the omitted set.
- [Memory-SAM](https://arxiv.org/abs/2510.15849v3) evaluated 600 images. The [companion release](https://huggingface.co/datasets/Mark-CHAE/SM-Tongue-Public-Original512/tree/b48dd318ae9fab1196871a4737a69e1a4bb228dc) describes 2,155 images and 20 retrieval examples. Overlap needs an image-level check.

[资料库 / Catalog](../../README.md) · [收录范围与缺口 / Coverage](../../wiki/Coverage.md) · 2026-12-29
