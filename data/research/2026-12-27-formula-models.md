# 拿到一张方子后，模型到底要预测什么？

[English](#what-does-the-model-predict) · [论文索引](../../wiki/Papers.md) · [专利索引](../../wiki/Patents.md)

**从方剂推功效**和**从症状找候选药物**的输入、答案和评价方法都不同。读结果时，先确认分数对应哪一个问题。

| 研究问题 | 论文和样本 | 怎样读结果 |
| --- | --- | --- |
| 一首方可以有几种功效？ | [TCM2Vec](https://doi.org/10.1007/s11042-023-14701-w) 用 31,114 首无标签方剂预训练，再分别研究 1,036 首单标签和 1,723 首多标签方剂。 | 单标签任务选一类，多标签任务允许多选。三组规模各自报告，不能据此推算去重总量。 |
| 怎样识别少见功效？ | [S-TextBLCNN](https://pmc.ncbi.nlm.nih.gov/articles/PMC8727750/) 取 2,664 首卒中相关方剂，按 19 个功效类别逐一判断。 | 确认过采样发生在哪个环节，观察每类召回率。 |
| 加入药性和图关系是否有帮助？ | [HPE-GCN](https://pubmed.ncbi.nlm.nih.gov/35597515/) 选用 214 首补益方。[TCMRGAT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12705623/) 研究 2,301 首卒中相关方剂。 | 前者报告宏平均 F1，后者区分类别平衡与不平衡两种设置。不能按一个数值给这两项研究排名。 |
| 给定症状，前几项推荐和参考记录有多接近？ | [SMRGAT](https://pubmed.ncbi.nlm.nih.gov/37257707/) 看前五项，[MRHAF](https://pubmed.ncbi.nlm.nih.gov/41396747/) 报告前十项。 | 对照两者的候选范围、取前几项及参考集合。与文献记录重合不能证明临床有效。 |

## 从代码找回实验材料

[作者说明](https://github.com/Gao-WQ/TCM2Vec)只提供部分数据。核对的是提交 `081df0b` 的文件目录，未下载样例、训练模型或独立复跑。

1. [FMh2v/data](https://github.com/Gao-WQ/TCM2Vec/tree/081df0bc3338224567040c8fe1f15634982a2396/FMh2v/data) 列有无标签文本和别名表。可先查同一种药的不同写法怎样处理。
2. [DECNN/data](https://github.com/Gao-WQ/TCM2Vec/tree/081df0bc3338224567040c8fe1f15634982a2396/DECNN/data) 分列 `multi_classes.xlsx` 和 `multi_labels.xlsx`。文件名能帮助定位任务，样本数量仍以实际拿到的版本为准。
3. [预训练脚本](https://github.com/Gao-WQ/TCM2Vec/tree/081df0bc3338224567040c8fe1f15634982a2396/FMh2v/run)和[分类模型](https://github.com/Gao-WQ/TCM2Vec/tree/081df0bc3338224567040c8fe1f15634982a2396/DECNN/models)分开存放。复现报告要写明使用了哪套表示、标签和划分。

## 继续查团队和专利

[湖南中医药大学丁长松教授](https://xxgc.hnucm.edu.cn/info/1012/6209.htm)的研究方向包括可解释的方效研究。[2021 年开题](https://xxgc.hnucm.edu.cn/info/1011/3541.htm)和[2024 年答辩公告](https://xxgc.hnucm.edu.cn/info/1020/5813.htm)可核对具体师生与课题。招生名额和毕业去向另查当年公告。

同校的两项专利可按任务分别查阅。每行的申请公开和授权公告属于同一件申请。专利文本和论文使用的方法、数据是否相同，需另找证据。

| 任务 | 申请公开 | 授权公告 | 同族编号 |
| --- | --- | --- | --- |
| 方剂功效分类 | [CN115050481A](https://patents.google.com/patent/CN115050481A/zh) | [CN115050481B](https://patents.google.com/patent/CN115050481B/zh) | 83160800 |
| 候选中药推荐 | [CN119517319A](https://patents.google.com/patent/CN119517319A/zh) | [CN119517319B](https://patents.google.com/patent/CN119517319B/zh) | 94646786 |

## What does the model predict?

- **Efficacy labels from a formula.** TCM2Vec uses 31,114 unlabeled formulas, then tests single-label (1,036) and multi-label (1,723) tasks separately. S-TextBLCNN trains 19 binary classifiers on 2,664 formulas. HPE-GCN uses 214 tonic formulas, whereas TCMRGAT analyzes 2,301 stroke-related prescriptions. Check label definitions, population, class balance and metrics before comparing scores.
- **Ranked herbs from symptoms.** SMRGAT evaluates five suggestions and MRHAF reports precision among ten. Agreement with a reference list does not establish clinical benefit.
- **Replication.** Follow the pinned links above to find the pretraining files, alias table and separate classification examples. Only a subset of the data is public. This inventory checks file listings and has no independent performance results.
- **Provenance.** The university notices establish historical supervision at the proposal and defence stages. Each patent row pairs an application publication with its grant. Similar tasks alone cannot establish that a patent implements a particular paper.
