# 中医辨证评测与相关技术资料 / TCM evaluation and related research

## 1. 同一批病历，四种做法 / Four systems on the same task

[主办方总结](https://aclanthology.org/2025.ccl-2.45/)的[第 382 页表 2](https://aclanthology.org/2025.ccl-2.45.pdf#page=7)列出八支队伍。下表只列在[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)中找到、且能按单位和分数核对的四篇系统报告。队号沿用原表，不能当作名次。表中保留公布值，未根据已取舍的小数重新计算。

Eight teams appear in the organizers’ table. We matched four public reports by affiliation and scores. Team labels identify rows, not ranks. B scores are reproduced at the precision reported by the organizers.

| 论文 / Paper | 团队 / Team | 主要做法 / Approach | 辨证辨病 / Task 1 | 药名列表 / Task 2 | 总分 / Overall |
| --- | --- | --- | ---: | ---: | ---: |
| [2025.ccl-2.41](https://aclanthology.org/2025.ccl-2.41/) | Team.5 · 新疆大学 | 扩充训练样本 / Augmentation | 0.5530 | 0.4515 | 0.5022 |
| [2025.ccl-2.42](https://aclanthology.org/2025.ccl-2.42/) | Team.3 · 大连理工大学 | 投票与检索 / Voting and retrieval | 0.5710 | 0.4632 | 0.5171 |
| [2025.ccl-2.43](https://aclanthology.org/2025.ccl-2.43/) | Team.1 · 赣西肿瘤医院 | 分任务微调 / Separate fine-tuning | 0.6480 | 0.4259 | 0.5369 |
| [2025.ccl-2.44](https://aclanthology.org/2025.ccl-2.44/) | Team.8 · 云南大学 | 多轮对话 / Staged dialogue | 0.5390 | 0.4189 | 0.4789 |

- 第一项取辨证、辨病准确率的平均值。第二项综合 Jaccard、F1 和药味数量接近程度。比较预测列表时不涉及剂量或疗效。Task 2 measures list similarity and length. Neither dose nor clinical outcomes were assessed.
- [检索论文](https://aclanthology.org/2025.ccl-2.42/)的验证集与 B 榜分数要分开。论文自述第四名，主办方标为 Team.3，两边总分均为 0.5171。The identifier does not resolve ranking.
- [指令微调报告](https://aclanthology.org/2025.ccl-2.43.pdf#page=1)按中文题名、正文、署名和会议目录著录。ACL 条目的作者字段与中文目录有出入，原文首页英文标题也误指另一任务。The PDF byline and CIPS programme agree on Nanshu Li. The English heading is inconsistent with the Chinese title and results.
- [数据申请规则](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)列出保密承诺和非营利研究限制。训练 800、验证 200、测试 500，测试集不公开。未确认赛后申请是否开放。The submission rules do not establish a current download right.

- `ds-tcm-tbosd` [TCM-TBOSD](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)
- `tcm-tbosd` [TCM-TBOSD 辨证论治评测](https://aclanthology.org/2025.ccl-2.45/)
- `ccl25-tcm-augmentation` [CCL25-Eval任务9系统报告:中医辨证辨病及处方生成中的少样本数据增强方法](https://aclanthology.org/2025.ccl-2.41/)
- `ccl25-tcm-retrieval` [CCL25-Eval任务9系统报告:一种面向中医辨证与处方生成任务的检索增强大模型方法](https://aclanthology.org/2025.ccl-2.42/)
- `ccl25-tcm-instruction` [CCL25-Eval 任务9系统报告:基于大模型及指令微调方法的中医辨证辨病及中药处方生成研究](https://aclanthology.org/2025.ccl-2.43/)
- `ccl25-tcm-multitask` [System Report for CCL25-Eval Task 9: Leveraging Chain-of-Thought and Multi-task Learning for Optimized Traditional Chinese Medicine Diagnosis and Treatment](https://aclanthology.org/2025.ccl-2.44/)
