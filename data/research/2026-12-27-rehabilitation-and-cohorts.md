# 动作评分、读片一致性和体质分类
# Action scoring, reader agreement and constitution classification

[返回研究任务](../../README.md) · [Research tasks](../../README_EN.md) · 2026-12-27

## 先看要评估什么 / Choose a measure

| 任务 / Task | 看什么 / What to check | 证据边界 / Limits |
| --- | --- | --- |
| [针灸教学观察 / Teaching](https://pubmed.ncbi.nlm.nih.gov/40151438/) | 教师分阶段观察并反馈。Teachers observe and give feedback in stages. | 现场量表，未测试 AI。A teaching rubric without an AI trial. |
| [CME-AQA](https://pubmed.ncbi.nlm.nih.gov/42319862/) | 评级看 F1，计时看绝对误差。Use F1 for ratings and absolute error for timing. | 针灸与推拿各 61 人，未核实跨任务重叠。Each task has 61 participants. Overlap is unconfirmed. |
| [推拿机器人 / Robotics](https://pubmed.ncbi.nlm.nih.gov/43041294/) | 九类动作识别与六类动作控制分开看。Separate classification of nine movements from control tests on six. | 实体测试使用硅胶模型。Physical testing used a silicone phantom. |
| [推拿研究方案 / Protocol](https://pubmed.ncbi.nlm.nih.gov/34941072/) → [结果 / Results](https://pubmed.ncbi.nlm.nih.gov/36359575/) | KCT0006707，100 人，比较不同判读方式的一致性。The same study compared agreement across reading methods. | 非专家用 AI 辅助读片。This measures assisted reading, without a standalone AI accuracy estimate. |

## 找文件 / Locate files

[杜伦大学馆藏 / Durham collection](https://researchdata.durham.ac.uk/collections/r1jm214p229) · [说明 / README](https://researchdata.durham.ac.uk/files/r10z708w527) · [代码版本 / Code snapshot](https://github.com/FrancisXZhang/cme-aqa/tree/47f4015a5cecbb881d0fc5b5e34eca7f075eb45c)

| 任务 / Task | 第一人称 / First-person | 第三人称 / Third-person | 标注 / Annotations |
| --- | --- | --- | --- |
| 针灸 / Acupuncture | [1](https://researchdata.durham.ac.uk/files/r1q524jn87v) · [2](https://researchdata.durham.ac.uk/files/r1mp48sc878) | [1](https://researchdata.durham.ac.uk/files/r1ng451h60p) · [2](https://researchdata.durham.ac.uk/files/r1s4655g68h) | [Accu_extended.xlsx](https://researchdata.durham.ac.uk/files/r19w032309c) |
| 推拿 / Tuina | [1](https://researchdata.durham.ac.uk/files/r1gf06g2723) · [2](https://researchdata.durham.ac.uk/files/r1vd66vz98n) | [1](https://researchdata.durham.ac.uk/files/r147429928b) · [2](https://researchdata.durham.ac.uk/files/r16t053g07s) | [Tuina_extended.xlsx](https://researchdata.durham.ac.uk/files/r12z10wq32r) |

馆藏 11 条记录标为 CC BY-NC 4.0。标注表按实际文件名列出，[项目许可](https://github.com/FrancisXZhang/cme-aqa/blob/47f4015a5cecbb881d0fc5b5e34eca7f075eb45c/LICENSE.md)仍写 CSV。项目把特征提取和预处理列在待办清单。这里只核对文件目录与说明，未下载视频或运行训练。

All 11 records list CC BY-NC 4.0. The licence mentions CSV, while Durham lists XLSX. The project still lists preprocessing and feature extraction as open tasks. This check covers metadata only. Code terms require separate review.

[推拿研究补充资料 / Chuna supplements](https://www.mdpi.com/article/10.3390/diagnostics12112732/s1)有示意图和统计表。个体数据需向作者合理申请。The supplements provide illustrations and aggregate tables. Study data are available on reasonable request.

## 区分不同研究的样本 / Keep cohorts separate

| 出处 / Source | 样本 / Sample | 怎样解读 / Interpretation |
| --- | --- | --- |
| [KCMB 建库报告 / Bank report](https://doi.org/10.1186/s12906-015-0553-3) | 24 家机构，3,711 人 / 24 clinics, 3,711 participants | 2015 年报告口径。Snapshot reported in 2015. |
| [四类信息融合 / Fusion](https://link.springer.com/article/10.1186/1472-6882-12-85) · [修订方法 / Revision](https://doi.org/10.1155/2017/9180159) | 2012 年论文报告 23 家机构、2,973 人 / 23 sites, 2,973 participants in the 2012 paper | 临床资料存入 KCMB，两项人数不能直接相加。The clinical data went to KCMB. Do not sum the counts. |
| [KDC 处方预测 / Formula prediction](https://www.mdpi.com/2218-273X/12/11/1604) | 十家机构筛选出 973 人，另评估 23 份病例 / 973 patients from ten clinics plus a separate evaluation on 23 published cases | 申请须经 KDC 与研究院相关委员会许可。Access requires KDC and KIOM committee permission. |

对照单项输入 / Compare individual inputs · [体型 / Body shape](https://pubmed.ncbi.nlm.nih.gov/22792124/) · [语音 / Voice](https://pubmed.ncbi.nlm.nih.gov/24200041/) · [问卷 / Questionnaire](https://pubmed.ncbi.nlm.nih.gov/36142090/)

## 查师生记录 / Check supervision

- [博士论文致谢 / Thesis acknowledgements](https://hubertshum.com/others/thesisfrancisxiatianzhang.pdf#page=5) · [课题组 / Group](https://www.hubertshum.com/ppl_francisxiatianzhang.htm) · [个人主页 / Profile](https://francisxzhang.github.io/) — Francis Xiatian Zhang 与导师 Hubert P. H. Shum，另可查博士后的任职去向。The thesis names his supervisor and the profiles document later research employment.
- [圆光大学 / Wonkwang University](https://kmed.wku.ac.kr/?p=5596) — 2022 年校方明确列出 우현준 与指导教师 이정한。The report identifies Hyeonjun Woo and supervisor Jung-Han Lee. First author Jin-Hyun Lee shares the initials J. H. Lee.

## 收录边界 / Scope

本轮检索 Europe PMC 的针灸推拿评估、韩医四象与医籍研究，并核对 Crossref、校方和馆藏信息。排除已标撤稿的两项题录 [34336173](https://pubmed.ncbi.nlm.nih.gov/34336173/) 和 [35178115](https://pubmed.ncbi.nlm.nih.gov/35178115/)。专利同族、招生现状、临床数据的现行受理规则待核。

This selection uses Europe PMC, Crossref, university records and the Durham catalogue. Two retracted records were excluded. Patent families, current admissions and present-day clinical data access remain open checks.
