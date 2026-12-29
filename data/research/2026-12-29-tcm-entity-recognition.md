# 从医案识别术语，怎样读懂论文的分数？

[中文专题](https://tcmlm.cn/topics/entity-recognition/) · [English guide](https://tcmlm.cn/en/topics/entity-recognition/) · [RIS](../citations/tcm-entity-recognition.ris) · [BibTeX](../citations/tcm-entity-recognition.bib) · [更多提取研究](../../wiki/Papers-extract.md)

**先看一条原文怎样拆成标签，再看论文报告的分数。** 同一个词可能被标成一个完整术语，也可能被切成两段。即使识别的汉字相同，按完整边界计分时，两种答案的得分也会不同。

**How to read the scores.** First check the source text, span boundaries and label definitions. A word split into two spans might contain exactly the right characters and still fail an exact match. Look for a common test set and scoring rule before comparing results.

| 研究步骤 · Stage | 先核对的问题 · What to check | 对照阅读 · Read together |
| --- | --- | --- |
| 标注 · Annotation | 医案从哪里来？术语、关系分几类？ Do the two samples overlap? | ① 2,384 则新安医案，识别模型加入词典和规则。② 7,621 则，19 类实体和 17 类关系。现有证据不足以合并样本量。 |
| 识别 · Recognition | 字符相对距离和部首各提供什么线索？ What changes in the input? | ③《伤寒论》研究报告 F1 为 88.24%。④ 部首特征研究报告 84.81%。两项实验用的材料和设置不同。 |
| 误差 · Errors | 少数类别、难例和漏标怎样处理？ Which errors does the method address? | ⑤ 多模型组合、难例加权。⑥ 将抽取改写为阅读理解。⑦ 检查词典没有标出的术语。 |
| 建图 · Knowledge graphs | 怎样保留原文证据？ Can you trace an edge back to a sentence? | ⑧ 古籍抽取综述。⑨ 将《王旭高医案》转成可查询的知识元。 |
| 问答 · Retrieval | 回答引自哪条记录？ What is being retrieved? | ⑩ 新安医案。⑪ 1,028 位医家资料。⑫ 674 篇医案。图谱规模、问答质量和临床效果分别核对。 |

## 12 篇研究 · Reading list

- ① [多特征融合的中医古籍医案命名实体识别研究](https://www.yxxxx.ac.cn/yxxxx/article/abstract/20241108) · 医学信息学杂志 · 2024 · [DOI](https://doi.org/10.3969/j.issn.1673-6036.2024.11.008)
- ② [基于新安医案的中医药古籍医案文本结构化标注研究](https://www.sinomed.ac.cn/article.do?ui=2025441516) · 中国数字医学 · 2025
- ③ [基于相对位置自注意力机制的《伤寒论》实体识别](https://xb.njucm.edu.cn/article/doi/10.14148/j.issn.1672-0482.2024.1357) · 南京中医药大学学报 · 2024 · [DOI](https://doi.org/10.14148/j.issn.1672-0482.2024.1357)
- ④ [融合汉字部首的BERT-BiLSTM-CRF中医医案命名实体识别模型](https://www.yxxxx.ac.cn/yxxxx/article/abstract/20230608) · 医学信息学杂志 · 2023 · [DOI](https://doi.org/10.3969/j.issn.1673-6036.2023.06.008)
- ⑤ [A Dynamic Optimization-Based Ensemble Learning Method for Traditional Chinese Medicine Named Entity Recognition](https://doi.org/10.1109/access.2023.3313608) · IEEE Access · 2023
- ⑥ [ANeTCM: A Novel MRC Framework for Traditional Chinese Medicine Named Entity Recognition](https://doi.org/10.1109/access.2024.3444772) · IEEE Access · 2024
- ⑦ [Improving Distantly-Supervised Named Entity Recognition for Traditional Chinese Medicine Text via a Novel Back-Labeling Approach](https://doi.org/10.1109/access.2020.3015056) · IEEE Access · 2020
- ⑧ [面向中医古籍的知识抽取研究进展](https://doi.org/10.11842/wst.20250408002) · 世界科学技术·中医药现代化 · 2025
- ⑨ [基于知识元标引的《王旭高医案》逻辑数据及知识图谱探析](https://doi.org/10.14148/j.issn.1672-0482.2021.0592) · 南京中医药大学学报 · 2021
- ⑩ [基于人工智能的新安医学智能辅助诊疗系统研究](https://doi.org/10.14148/j.issn.1672-0482.2024.1348) · 南京中医药大学学报 · 2024
- ⑪ [基于知识图谱与大语言模型协同的新安医家问答系统研究](https://yxxxx.ac.cn/yxxxx/article/abstract/20260414?st=search) · 医学信息学杂志 · 2026 · [DOI](https://doi.org/10.3969/j.issn.1673-6036.2026.04.014)
- ⑫ [基于知识图谱和大语言模型的中医药治疗帕金森病智能问答研究](https://yxxxx.ac.cn/yxxxx/article/abstract/20260415) · 医学信息学杂志 · 2026 · [DOI](https://doi.org/10.3969/j.issn.1673-6036.2026.04.015)

## 标注时可核对的团体标准 · Association standards

- [T/CIATCM 098—2023 中医药文本数据命名实体信息分类与代码](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsOTAxODQ%28eq%29) · Entity labels
- [T/CIATCM 099—2023 中医药文本数据关系信息分类与代码](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsOTAxODY%28eq%29) · Relation types
- [T/CIATCM 100—2023 中医药文本挖掘数据集构建规范](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsOTAxODg%28eq%29) · Corpus design

三份标准分别涉及实体、关系和语料建设。某项研究是否采用这些标准，要看作者对方法的说明。引用时请引原论文，使用数据或权重前另查许可。书目保留原题名和作者顺序。11 篇列出 DOI，另 1 篇以 SinoMed 记录号定位，未核实的页码留空。

These standards describe entities, relations and corpus construction. Check each paper for evidence of adoption. Cite the original studies and check the terms of any dataset or weights separately. The bibliography preserves original titles and author order, with 11 DOI records and one SinoMed reference. Unverified page ranges are omitted.

[论文索引 · Research index](../../wiki/Papers_EN.md) · [纠错 · Report a correction](https://tcmlm.cn/about/contribute/) · 2026-12-29
