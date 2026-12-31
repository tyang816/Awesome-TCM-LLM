# 数据和模型要看哪个版本

2026 年 12 月 31 日 · [数据集](../../wiki/Datasets.md) · [模型](../../wiki/Models.md) · [团队](../../wiki/People.md) · [专利](../../wiki/Patents.md) · [English](#checking-versions-and-access)

## 取得资料前先看什么

| 研究任务 | 可从这里开始 | 核对结果 |
| --- | --- | --- |
| 试用韩医问答模型 | [训练语料](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko) · [模型版本](https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db) · [研究报告](https://doi.org/10.5281/zenodo.25782961) | 发布者说明第一版有 12 道留出题的答案在训练集中出现。第二版做了去重。按基础模型和语料版本核对所需的微调权重，同时查看模型说明中的非商业研究限制。 |
| 选择评测题 | [KMMLU-Pro 2026](https://huggingface.co/datasets/HAERAE-HUB/KMMLU-Pro-2026) | 分韩医师与韩药师两种考试。2026 年分别有 276 和 241 题。先核对版本、职业类别及私人研究条件。 |
| 比对方药网络 | [TCMSeek 图谱](https://doi.org/10.5281/zenodo.25659654) · [TCMKD 论文](https://doi.org/10.1016/j.jpha.2025.101297) · [研究团队](https://zyd.cdutcm.edu.cn/bcjyzxyjy/jxgl/content_141039) | TCMSeek 公布了 280,975 个节点、22 类关系的图谱，但项目后端和自建质谱资料未随附。TCMKD 是另一平台，论文列出七类人工核对的资料，可追查具体作者。 |
| 复现网络药理学分析 | [tcmnetpharma 0.2.2](https://doi.org/10.5281/zenodo.25825391) · [变更记录](https://github.com/271705024/tcmnetpharma/blob/main/NEWS.md) | R 代码为 GPL-3.0-only，另行发布的 TCMNP 数据标为 CC BY-NC-SA 4.0。保留两套许可说明。 |
| 追溯古籍用字 | [千叶大学藏本书目与影像](https://kokusho.nijl.ac.jp/biblio/300054466) · [辅助转录](https://doi.org/10.5281/zenodo.25741169) | 用 1695 年刊本核对同身寸和穴名。分清印刷正文、书眉墨笔与机器转录，需引用时回看原页。 |
| 核查材料能否下载 | [药材照片目录](https://www.data.go.kr/data/15086080/fileData.do) · [越南 SYNDIAG 论文](https://doi.org/10.12928/telkomnika.v22i5.25831) · [存档文件清单](https://zenodo.org/records/14090014) | 韩国目录提供照片元数据。SYNDIAG 的存档列出论文 PDF。两者均不能据此认定底层照片或规则库已经发布。 |

## 可能重名的记录

- 韩国两件脉诊专利同日申请，分别以[虚实](https://patents.google.com/patent/KR100869514B1/ko)和[大细](https://patents.google.com/patent/KR100869515B1/ko)为分类目标。按申请号、同族号和技术内容区分。美国的[草药色谱分类](https://patents.google.com/patent/US7496453B2/en)可与新近的深度学习论文比较特征提取方法。
- 62 条新数据集记录中，有些是大型集合的不同专题。专题间的方剂和证候可能重叠，比较规模时不要直接相加。3 个韩医模型系列保留 10 份不同微调权重的文件标识。按具体模型卡、底座和数据源分别核对条件。
- 31 条新人员记录中，学校资料支持 3 条博士生导师和 14 条硕士生导师资格。其余人员按可核实的作者、项目或研究岗位列出。招生名额另查对应年度简章。

## Checking versions and access

For the Korean models, match the training split to the model revision and the base weights. Three entries cover ten distinct LoRA weight files. The first training release shares answers with twelve held-out prompts, according to the depositor. The second release revises the split. The professional examination sets are separate resources.

A graph release can omit the backend. A photo index can lack image files. One Vietnamese expert system deposit lists the paper, with no rule base in the file list. For old books, compare generated text with the corresponding facsimile. For software, check separate data terms. The source links above distinguish these cases.

The searches included Korean public data, Japan's union catalogue of early books, Zenodo, Hugging Face, institutional pages and patent publications in multiple languages. This update adds 62 dataset records, three model series, eight papers or tools, 31 researcher records and 57 patent families. Follow-up work includes file-level verification for earlier model listings, uncertain family relationships and university records without current admissions information.
