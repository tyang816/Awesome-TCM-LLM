# 怎样比较中医病历中的术语识别研究？
# Comparing entity recognition in Chinese medicine records

先确认一条记录指什么，再选评测方法。整份病历、病历片段、术语类型和术语出现次数回答的是不同问题。

Check the unit first. A record, an excerpt, an entity type and a mention are different units.

| 研究问题 · Question | 先看什么 · Starting point | 如何比较 · What to compare |
| --- | --- | --- |
| 主诉里哪些字是症状名？ · Symptom names | [BioNLP 2012](https://aclanthology.org/W12-2428/) · [JBI 2014](https://doi.org/10.1016/j.jbi.2013.09.008) | 看字词特征与边界标法。两篇的作者和篇幅有差异。 · Compare features and span boundaries. The bylines differ. |
| 不同标注者能否分出同样的术语？ · Agreement | [2019 初稿 · Preprint](https://doi.org/10.21203/rs.2.16418/v1) · [2020 论文 · Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7132896/) | 10,197 条病历片段，4 大类、13 种类型，平均一致性 0.936。 · The 10,197 excerpts cover 13 types in four groups. The 0.936 score measures human agreement. |
| 词典漏掉了哪些词？ · Missing dictionary terms | [2021 远程监督 · Distant supervision](https://doi.org/10.2196/28219) | 先看漏标的词如何处理，再看人工评测集上的 F1。 · Check how false negatives were filtered before interpreting the test score. |
| 一个术语里又包含另一个术语怎么办？ · Nested spans | [DG-SpanTCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC12583629/) | 回顾性病历需申请。CMeEE 是另一套数据。 · The retrospective records require a request. CMeEE is a separate resource. |
| 较小模型能否学会识别术语？ · Knowledge distillation | [HerbBank / FormulaBank / CaseBank](https://pmc.ncbi.nlm.nih.gov/articles/PMC13490540/) | 在作者的 StudentDataset 上，同一模型蒸馏后 F1 提高 6.67 个百分点。 · On StudentDataset, the authors report a gain of 6.67 F1 percentage points over the same model without distillation. |

2019 年初稿和 2020 年期刊论文五位作者顺序相同，都列出 1,104 个实体和 67,799 个词元。两份登记未标明版本关系，引用时请写明采用哪一份。期刊论文说明，研究数据可向通讯作者合理申请。

The two versions list the same five authors in order and report 1,104 entities and 67,799 tokens. Neither Crossref record declares a version link. Identify the version cited. The journal article directs data requests to the corresponding author.

## 研究人员与原始资料 · People and sources

[王亚强 · Yaqiang Wang](https://rjgcxyen.cuit.edu.cn/info/1003/1568.htm) · [叶莹 · Ying Ye](https://zyd.cdutcm.edu.cn/jcyxy/szdw/yjsds/zyx/zylcjc/content_85347) · [2010–2021 综述 · Review](https://pubmed.ncbi.nlm.nih.gov/35600940/)

成都中医药大学的导师页列出叶莹的硕士生导师资格和两篇合著。当前招生名额请查学校公告。查专利时，可从主诉实体识别、古籍中的加减关系和跨句关系三个问题入手。

The faculty page documents Ye’s master’s supervision and two coauthored publications. Check current admissions separately. The patent entries below address related tasks. Authorship or shared data should be checked independently.

[问诊文本 · Consultations](https://patents.google.com/patent/CN109918644B/zh) · [古籍关系 · Historical formulas](https://patents.google.com/patent/CN115409036B/zh) · [跨句关系 · Document-level relations](https://patents.google.com/patent/CN117151102A/zh)

[公开数据目录](../../wiki/Datasets.md) · [Datasets](../../wiki/Datasets_EN.md) · [专利](../../wiki/Patents.md) · [Patents](../../wiki/Patents_EN.md)

2026-12-27 · 依据论文、机构目录和公开题录整理。未取得受限病历，未复跑模型。 · Based on papers, institutional records and public metadata. No restricted records were obtained or models rerun.
