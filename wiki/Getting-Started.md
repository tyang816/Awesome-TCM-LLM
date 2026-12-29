# 从一个研究问题开始

[English](Getting-Started_EN.md) · [分类总览](Home.md) · [速查权重、代码和版本](QuickFind.md) · [主站检索](https://tcmlm.cn/catalog/)

如果你只知道研究问题，先走下表的第一列。已经有论文题名、DOI、仓库名或专利公开号，可以直接在 GitHub 题录里查出处。需要对照一篇论文用过哪些数据、和其他模型怎么比，打开同一行的 TCMLM 导读。

| 研究问题 | 在这里核对来源 | 在 TCMLM 阅读 |
| --- | --- | --- |
| MedChatZH 如何学习中医问诊？ | [期刊论文](https://doi.org/10.1016/j.compbiomed.2024.108290) · [代码](https://github.com/tyang816/MedChatZH) · [训练数据](https://huggingface.co/datasets/tyang816/MedChatZH) · [权重](https://huggingface.co/tyang816/MedChatZH) | [两步训练、文件、评测与许可](https://tcmlm.cn/topics/medchatzh/) |
| 如何从医案中识别术语？ | [12 篇研究](../data/research/2026-12-29-tcm-entity-recognition.md) · [RIS](../data/citations/tcm-entity-recognition.ris) · [BibTeX](../data/citations/tcm-entity-recognition.bib) | [从标注到检索问答](https://tcmlm.cn/topics/entity-recognition/) |
| 中医模型能否复现？ | [模型与权重](Models.md) · [配套代码](QuickFind.md#catalog-topic-2) | [选模型](https://tcmlm.cn/topics/model-selection/) · [辨认模型文件](https://tcmlm.cn/topics/model-files/) |
| 怎样构建术语识别或检索系统？ | [术语与关系提取](Papers-extract.md) · [知识图谱](Papers-rag-kg.md) | [从病历找证据](https://tcmlm.cn/topics/clinical-text/) · [古籍与图谱](https://tcmlm.cn/topics/classics/) |
| 舌照和脉搏波要看什么？ | [多模态论文](Papers-multimodal.md) · [数据集](Datasets.md) | [核对采集条件](https://tcmlm.cn/topics/diagnostic-evidence/) · [对照舌象数据](https://tcmlm.cn/topics/tongue-datasets/) |
| 两个问答成绩能否直接比较？ | [评测题和基准](Benchmarks.md) · [评测论文](Papers-eval.md) | [对照题库](https://tcmlm.cn/topics/tcm-qa-benchmarks/) · [核对复现条件](https://tcmlm.cn/topics/benchmark-reproduction/) |
| 中药研究从哪里找依据？ | [组方与推荐](Papers-prescription.md) · [工具与数据库](Papers-tool.md) | [中药数据库](https://tcmlm.cn/topics/herbal-databases/) · [读懂联用风险证据](https://tcmlm.cn/topics/herb-drug-evidence/) |
| 怎样查专利和研究团队？ | [公开号与同族](Patents.md) · [导师资料](People.md) | [由专利找团队](https://tcmlm.cn/topics/patent-teams/) · [研究关系图](https://tcmlm.cn/topics/research-network/) |
| 想写综述，怎么做记录？ | [按研究方向查论文](Papers.md) · [综述](Surveys.md) · [检索方法](Discovery.md) | [检索导读](https://tcmlm.cn/topics/literature-search/) · [固定版本的综述配套页](https://tcmlm.cn/review/) |
| 怎样查政策、标准、教学资源？ | [参考资料](Expert.md) · [课程](Courses.md) | [标准与数据](https://tcmlm.cn/topics/standards/) · [教学评测](https://tcmlm.cn/topics/clinical-training/) |

## 用 MedChatZH 做一份能复核的阅读记录

1. 从 [PubMed](https://pubmed.ncbi.nlm.nih.gov/38503097/) 核对题名、作者、期刊和 DOI。记录你读的是 2024 年期刊版还是早期预印本。
2. 在[作者数据目录](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769)核对文件。医学对话和混合对话可能重合，先查去重方法，再计算样本总数。
3. 在[作者权重目录](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab)选择一种文件格式，记录版本、配置和分词器。第三方量化文件需另列。
4. 查清测试集来源、输入模板和生成参数。记录模型回答在哪些条件下得到，区分原论文报告和自己的复核结果。作者说明限制为非商业研究，其他用途请向作者确认。
5. [查看完整复现笔记及后续引用](../data/research/2026-12-27-medchatzh.md) · [BibTeX](../data/citations/medchatzh.bib) · [RIS](../data/citations/medchatzh.ris)

## 哪一份版本应该写进论文？

- 使用单项成果时，优先引原文和原发布版本。项目名称相同也要核对发布者、机构和仓库地址。
- 使用这一份 GitHub 题录做分析时，记录仓库提交、检索式、筛选条件和日期。纸面记录与独立研究的数量需要分开计算。
- 使用主站关联资料或图表时，另记[网站版本](https://tcmlm.cn/about/versions/)、是否免登录、筛选范围及访问日期。[下载数据库引文](https://tcmlm.cn/about/cite/)
- 模型、数据、论文和代码可以分别有许可。[使用与许可](https://tcmlm.cn/about/reuse/) · [贡献资料与纠错](https://tcmlm.cn/about/contribute/) · [覆盖与缺口](Coverage.md)

本站供科研与学习。避免上传病历、账号凭据和未公开文件。
