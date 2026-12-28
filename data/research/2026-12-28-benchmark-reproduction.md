# 中医大模型的成绩能复现吗？

[English](#english) · [返回研究任务](../../README.md)

比较两个分数前，写下测试集版本、原病例数、实际题量、模型版本、提示、答案解析、评分器和重复次数。下表的提交号固定到本次核对的代码。本文只核查项目说明和入口，未运行模型。

## 先看三个容易混淆的例子

- [KampoBench](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · 代码采用 MIT。[题库 1.3.0](https://doi.org/10.5281/zenodo.23129442) 的文件受限。[测量设置](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_measurement_settings.md) · [评分结果表](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_results_rev74.md)
- [TCM-DiagCommit](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · 1,834 个来源病例衍生出 23,842 行记录。按病例检查划分，按任务查看作答代价。
- [MTCMB](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · 十二个子集采用不同计分方式。对照[正式论文](https://doi.org/10.1038/s41597-026-07967-w) · [数据存档](https://zenodo.org/records/20465629)

## 比较模型前先问七个问题

[KampoBench 论文](https://doi.org/10.64898/2026.10.07.26365005) · 题库版本 [1.0.0](https://doi.org/10.5281/zenodo.22899890) · [1.1.0](https://doi.org/10.5281/zenodo.22906775) · [1.2.0](https://doi.org/10.5281/zenodo.22907266) · [1.3.0](https://doi.org/10.5281/zenodo.23129442)

| 问题 | 建议记录 | 对照来源 |
| --- | --- | --- |
| 程序能下载，题库也能拿到吗？ | 先查代码提交，再核对题库版本。还要看哪一个模型负责回答，哪一个模型负责打分。这里核对了文档与版本，未重新运行评测。 | [KampoBench 程序](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · [测量设置](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_measurement_settings.md) · [题库 1.3.0](https://doi.org/10.5281/zenodo.23129442) |
| 两篇调查能合并人数吗？ | 先核对纳入条件和样本是否重叠。另有一项两家医院、20 人的研究，分别看虚实、寒热和方剂选择的一致性。它回答的是另一个问题。 | [医师问卷](https://doi.org/10.1002/tkm2.1418) · [按本科课程分组](https://doi.org/10.1002/tkm2.70027) · [系统和医师的一致性](https://pubmed.ncbi.nlm.nih.gov/42366780/) |
| 答对一题怎么算？ | TCWMSDT 把选项打乱后评测三轮。TCMBench 还评价解释。复核总分前，先列出每项任务的权重、重复次数和评分方法。 | [MTCMB 计分](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · [TCWMSDT 评测](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) · [TCMBench 解释评价](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) |
| 一行数据等于一个病例吗？ | 按原始病例核查训练集和测试集有没有重叠。再看模型能否追问或推迟作答。纵向任务还要分清病历份数和就诊次数。 | [TCM-DiagCommit 作答策略](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · [TCM-SD 病历分类](https://arxiv.org/abs/2203.10839) · [TCM-RobustSDT 连续就诊](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) |
| 一个人能有几个证候标签？ | 一项研究用 2,218 份病例比较专家判断的一致性。读模型成绩时，也要确认有几人做标注，以及意见不同时怎样定稿。 | [多标签症状筛选](https://doi.org/10.1360/zf2011-41-11-1372) · [问诊问题与证候](https://doi.org/10.1186/1749-8546-7-9) · [专家判断一致性](https://doi.org/10.1007/s11655-014-1822-6) |
| 引文能支持回答中的哪一句？ | OpenTCM 分开检索古籍和现代论文。用 TCM-EviBase 查药物与靶点时，再标清哪些来自文献，哪些来自计算。 | [古籍解读研究](https://doi.org/10.12677/acm.2026.1641552) · [OpenTCM 引文检索](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) · [TCM-EviBase 证据查询](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) |
| 评测引用了哪份规范？ | 以世界针联的偏头痛指南为例，英文推荐摘要便于定位。要核对证据等级、适用人群和例外条件，还得回到完整指南。 | [技术规范编写方法](https://doi.org/10.1097/gscm.0000000000000055) · [安全风险术语](https://doi.org/10.13703/j.0255-2930.20221017-k0011) · [偏头痛推荐摘要](https://doi.org/10.1016/j.wjam.2024.06.003) |

## 对照工具、数据和许可

| 工具说明 | 代码提交 | 资料 | 许可文件 |
| --- | --- | --- | --- |
| [KampoBench 日语问诊评分程序](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) | [322623d454](https://github.com/medicalcloud/kampobench/tree/322623d45428a15df44d820d7f7e366c0e4d70c7) | [资料出处](https://doi.org/10.5281/zenodo.23129442) | [MIT](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/LICENSE) |
| [四象体质问卷的 R 分析程序](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/README.md) | [4b2327a875](https://github.com/sk2013ny/sasang-self-perception-psychometrics/tree/4b2327a8759b5b030484b09f9bc0b5f320e676a0) | [资料出处](https://doi.org/10.5281/zenodo.20374965) | [MIT](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/LICENSE) |
| [MTCMB 十二项中医任务评分程序](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) | [faffd813c6](https://github.com/Wayyuanyuan/MTCMB/tree/faffd813c67fe012cef74277a23270d5dd6db9b8) | [资料出处](https://github.com/Wayyuanyuan/MTCMB) | [Apache-2.0](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/LICENSE.txt) |
| [TCWMSDT 脾胃病辨证评测程序](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) | [6b0b576359](https://github.com/DYJG-research/TCWMSDT/tree/6b0b5763593e4719c4f0ca69f011bbaaf368edc4) | [资料出处](https://github.com/DYJG-research/TCWMSDT) | [Apache-2.0](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/LICENSE) |
| [TCM-BEST4SDT 分任务评测程序](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/README.md) | [60407f2140](https://github.com/DYJG-research/TCM-BEST4SDT/tree/60407f21403b3097a84bc9bb206b4715c296ecc6) | [资料出处](https://github.com/DYJG-research/TCM-BEST4SDT) | [Apache-2.0](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/LICENSE) |
| [CMeKG 中文医学实体与关系抽取工具](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/README.md) | [8975d942a7](https://github.com/king-yyf/CMeKG_tools/tree/8975d942a74ab49d35829de877411267095422da) | [资料出处](https://github.com/king-yyf/CMeKG_tools) | [MIT](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/LICENSE) |
| [OpenTCM 古籍与现代文献检索程序](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) | [52cefa4267](https://github.com/OpenTCM01/OpenTCM/tree/52cefa4267f7d6ee06d0fefea405894bae015b05) | [资料出处](https://github.com/OpenTCM01/OpenTCM) | [MIT](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/LICENSE) |
| [TCMClinicalReason 病例推理与提交程序](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) | [a9861606e4](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/tree/a9861606e41ccb03a1f2f485452016db9fec2253) | [资料出处](https://arxiv.org/abs/2610.04215) | [CC BY-NC 4.0](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/LICENSE) |
| [TCM-DiagCommit 分阶段证据评测程序](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) | [5dfea9a6fd](https://github.com/Ethan-ai637/TCM-DiagCommit/tree/5dfea9a6fd5ec826e4ab391548fac88e81a5be46) | [资料出处](https://arxiv.org/abs/2610.37243) | [MIT](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/LICENSE) |
| [TCM-EviBase 证据检索与部署工具](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) | [c5a3ce86ed](https://github.com/TCM-EviBase/TCM-EviBase/tree/c5a3ce86edfe494c2677990010e4c841e6eeb20a) | [资料出处](https://doi.org/10.5281/zenodo.21398897) | [MIT](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/LICENSE) |
| [TCM-RobustSDT 信息变化和复诊评测程序](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) | [ddc6f2217d](https://github.com/DYJG-research/TCM-RobustSDT/tree/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9) | [资料出处](https://doi.org/10.6084/m9.figshare.33054974) | [Apache-2.0](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/LICENSE) |
| [ShizhenGPT 多模态演示程序](https://github.com/FreedomIntelligence/ShizhenGPT/blob/e0644499d22db211e3363337afe236b47246a51e/README.md) | [e0644499d2](https://github.com/FreedomIntelligence/ShizhenGPT/tree/e0644499d22db211e3363337afe236b47246a51e) | [资料出处](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark) | 待核 |
| [TCMBench 选择题和解释评测工具](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) | [c3168875e2](https://github.com/ywjawmw/TCMBench/tree/c3168875e299627472085c58a6b312c041ba6494) | [资料出处](https://github.com/ywjawmw/TCMBench) | 待核 |
| [tcmnetpharma 网络药理学 R 工具包](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/README.md) | [eeb86b2f8c](https://github.com/271705024/tcmnetpharma/tree/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8) | [资料出处](https://doi.org/10.5281/zenodo.23681367) | [GPL-3.0](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/LICENSE) |
| [TongueBench 单图多标签评测示例](https://github.com/mengyiha/TongueBench-Open/blob/2f908bccde25b812e520580764371eeb46425b33/README.md) | [2f908bccde](https://github.com/mengyiha/TongueBench-Open/tree/2f908bccde25b812e520580764371eeb46425b33) | [资料出处](https://doi.org/10.3389/frai.2026.1943004) | 待核 |

许可列仅指所链接的文件。tcmnetpharma 另有商业使用限制说明。数据、模型、派生资料和外部服务都要单独查条件。

## 逐项检查评分条件

- [KampoBench 日语问诊评分程序](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · 九月测量记录采用空系统消息、各接口默认温度和 20,000 的输出上限。比较实验还要注明实际评分模型及截断情况。
- [四象体质问卷的 R 分析程序](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/README.md) · 复查论文先定位 v1.0.0 标签，再和当前提交比较。保留问卷编码和随机设置，避免把两次计算当成同一版本。
- [MTCMB 十二项中医任务评分程序](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · 记录子集、答案抽取方式和计分脚本提交号。数据存档与论文也各有独立编号。
- [TCWMSDT 脾胃病辨证评测程序](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) · 核对是否采用三轮设置，记录每轮选项顺序。自由回答还要保留评分提示和裁判版本。
- [TCM-BEST4SDT 分任务评测程序](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/README.md) · 记录四类题的得分和题量，核对评分方式，再决定如何汇总。论文、代码提交和 Figshare 文件版本分别引用。
- [CMeKG 中文医学实体与关系抽取工具](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/README.md) · 通用医学工具用于中医古籍前，先抽查异名和古今词义。模型下载条件另行核对。
- [OpenTCM 古籍与现代文献检索程序](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) · 要验证引文能否复现，请核对索引输入、检索记录和回答。展示样例只能说明界面怎样呈现结果。
- [TCMClinicalReason 病例推理与提交程序](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) · 先看提交格式和数据申请条件。公开推理程序无法单独提供完整病例或官方评分结果。
- [TCM-DiagCommit 分阶段证据评测程序](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · 1,834 份来源病例派生出 23,842 行配对记录。按来源病例核对划分，另查数据许可文件和原 TCM-SD 条款。
- [TCM-EviBase 证据检索与部署工具](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) · v1.0.0 的代码快照、数据库和运行所需文件分别发布。只取得源码时不能假定已具备完整运行资料。
- [TCM-RobustSDT 信息变化和复诊评测程序](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) · 先按同一病例的不同表达对齐，再查复诊顺序。分别报告样本数、就诊数、模型和自动评分器。
- [ShizhenGPT 多模态演示程序](https://github.com/FreedomIntelligence/ShizhenGPT/blob/e0644499d22db211e3363337afe236b47246a51e/README.md) · 比较演示结果时记录模型版本、输入类型与对话模板。单个演示不能替代按测试集计算的成绩。
- [TCMBench 选择题和解释评测工具](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) · 选择正确与解释可信要分别检查。保留评分脚本、具体子任务和提示模板。
- [tcmnetpharma 网络药理学 R 工具包](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/README.md) · 仓库同时提供 GPL 文件与限制商业使用的说明。代码和数据使用范围要分开确认，不能只看一个许可标签。
- [TongueBench 单图多标签评测示例](https://github.com/mengyiha/TongueBench-Open/blob/2f908bccde25b812e520580764371eeb46425b33/README.md) · 示例只处理一张图。复核整套基准还需要完整样本范围、参考标注、模型版本和汇总规则。

## 研究人员和团队

- [畝田一司](https://www.fmu.ac.jp/research/researcher/detail.php?id=AecLYLbz9BXtv7B) · 研究日本医师使用汉方的习惯和对诊断软件的需求，参与汉方问诊模型评测、临床判断一致性和药物警戒研究。
- [井元清哉](https://www.u-tokyo.ac.jp/focus/ja/people/people002945.html) · 统计科学和基因组信息学研究者，参与汉方处方统计、寒热判断的机器学习研究及诊断软件评价。
- [伊東秀憲](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202001011324294560) · 在汉方与针灸临床工作之外，参与医师问卷和汉方诊断支持系统与医师判断的对照研究。
- [李国正](https://xxjs.njucm.edu.cn/2016/0913/c468a6807/pagem.htm) · 研究中医问诊数据中的症状筛选与多标签分类，也参与舌象特征处理和面部光泽分类。

## 问诊、分类和医师调查

- [怎样从多标签问诊记录中筛选症状](https://doi.org/10.1360/zf2011-41-11-1372) · 一位患者可能同时具有多个证候。研究用冠心病问诊记录和酵母数据测试特征筛选，并比较保留的特征数量和多标签分类表现。
- [怎样核对大模型解读中医古籍的依据](https://doi.org/10.12677/acm.2026.1641552) · 论文将古籍、医案、规范术语和方药知识结合起来，用检索与知识图谱约束回答。阅读时可分别检查术语识别、引文出处和评价样本。
- [日本医师怎样使用汉方，哪些环节需要软件支持](https://doi.org/10.1002/tkm2.1418) · 2024 年 1 月 23 至 24 日的在线调查共 28 个问题，分析了 652 份回答。研究同时询问处方经验、辨证习惯和软件需求。
- [大学学过汉方的医师，开方习惯有何不同](https://doi.org/10.1002/tkm2.70027) · 同一团队按本科是否学过汉方比较 220 人和 331 人。两组年龄结构也有差异，不能仅凭这项问卷判断课程造成了行为变化。
- [一条症状指向某个证候，反过来也成立吗](https://doi.org/10.1186/1749-8546-7-9) · 研究用相对关联密度衡量冠心病问诊中症状与证候的单向联系，再根据联系强弱筛选问题。
- [一个病例可以同时有几个证候吗](https://doi.org/10.1186/1755-8794-8-s3-s4) · 研究把高血压病例的 129 项表现作为输入，同时判断 12 种证候标签。作者比较了对少数类别补充采样前后的多标签分类方法。
- [中医师对心血管病例的辨证有多一致](https://doi.org/10.1007/s11655-014-1822-6) · 研究用 2,218 份病例分析不同证候的判断一致性，并比较参与判断的专家人数变化时结果怎样变化。
- [心系证候问诊表怎样把症状写成题目](https://doi.org/10.3736/jcim20090103) · 作者从主诉、现病史和既往史等资料出发整理问诊量表，报告 66 个症状变量和量表的信度。
- [同一份汉方病例，不同医师判断有多接近](https://doi.org/10.1089/acm.2020.0298) · 研究让医师对照 64 人的病例资料，分开计算虚实、寒热等判断的一致性，虚实部分的加权一致率为 85.9%。
- [如何从日本医保记录统计汉方使用](https://doi.org/10.1155/2013/576973) · 作者分析逾 6,711 万条医保结算记录，从患者使用情况观察日本汉方处方，与面向医师的调查互为补充。
- [自觉怕冷和医师辨为冷症有何区别](https://doi.org/10.1155/2013/398458) · 研究从 4,016 位初诊者出发，对比自述怕冷的部位与医师判断，并讨论不同人群中的差异。
- [日本政府如何资助汉方研究](https://doi.org/10.1016/j.imr.2019.11.006) · 研究对三个数据库去重，整理 1997 至 2017 年的 2,246 条资助记录，其中 985 条为新申请项目。
- [美国汉方制剂的流通资料能说明什么](https://doi.org/10.1177/27536130261488463) · 研究整理厂商披露的美国市场五种汉方制剂流通排序，并讨论与日本常见用药统计的口径差异。
- [面部光泽分类怎样受色彩空间影响](https://doi.org/10.1007/s11655-016-2492-3) · 研究把六种特征提取方法放到四种色彩空间中比较，观察面部光泽分类对图像表示的敏感程度。
- [用近邻方法给高血压病例标注多种证候](https://doi.org/10.1155/2012/837245) · 研究把不同来源的特征合并，再用多标签近邻分类处理同一病例出现多个证候的情况。

## 标准文本、推荐摘要和制定方法

- [世界针联技术规范 · 灸法](https://doi.org/10.1016/j.wjam.2024.07.001) · 世界针联灸法技术规范的英文期刊文本。可按卷期和页码核对出处，建立中英文术语对应表。
- [世界针联技术规范 · 头针](https://doi.org/10.1016/j.wjam.2024.05.002) · 世界针联头针技术规范的英文期刊文本。可按卷期和页码核对出处，建立中英文术语对应表。
- [世界针联技术规范 · 拔罐](https://doi.org/10.1016/j.wjam.2024.07.002) · 世界针联拔罐技术规范的英文期刊文本。可按卷期和页码核对出处，建立中英文术语对应表。
- [世界针联技术规范 · 电针](https://doi.org/10.1016/j.wjam.2024.03.006) · 世界针联电针技术规范的英文期刊文本。可按卷期和页码核对出处，建立中英文术语对应表。
- [世界针联技术规范 · 毫针](https://doi.org/10.1016/j.wjam.2024.05.001) · 世界针联毫针技术规范的英文期刊文本。可按卷期和页码核对出处，建立中英文术语对应表。
- [世界针联技术规范 · 技术规范的起草规则](https://doi.org/10.1097/gscm.0000000000000055) · 文章解读世界针联怎样编写针灸技术规范，便于追溯各项标准的共同框架。
- [世界针联针灸指南推荐摘要 · 戒烟](https://doi.org/10.1097/gscm.0000000000000048) · 世界针联戒烟指南的英文推荐摘要，载于第 3 卷第 1 期第 17-24 页。检索完整证据时还需查原指南。
- [世界针联针灸指南推荐摘要 · 偏头痛](https://doi.org/10.1016/j.wjam.2024.06.003) · 世界针联偏头痛指南的英文推荐摘要，载于第 34 卷第 3 期第 204-212 页。检索完整证据时还需查原指南。
- [世界针联针灸指南推荐摘要 · 过敏性鼻炎](https://doi.org/10.1016/j.wjam.2024.06.002) · 世界针联过敏性鼻炎指南的英文推荐摘要，载于第 34 卷第 3 期第 179-188 页。检索完整证据时还需查原指南。
- [世界针联针灸指南推荐摘要 · 女性尿失禁](https://doi.org/10.1016/j.wjam.2024.06.004) · 世界针联女性尿失禁指南的英文推荐摘要，载于第 34 卷第 3 期第 189-196 页。检索完整证据时还需查原指南。
- [世界针联针灸指南推荐摘要 · 非特异性腰痛](https://doi.org/10.1016/j.wjam.2024.06.005) · 世界针联非特异性腰痛指南的英文推荐摘要，载于第 34 卷第 3 期第 213-221 页。检索完整证据时还需查原指南。
- [世界针联针灸指南推荐摘要 · 胃食管反流病](https://doi.org/10.1016/j.wjam.2024.03.008) · 世界针联胃食管反流病指南的英文推荐摘要，载于第 34 卷第 3 期第 197-203 页。检索完整证据时还需查原指南。
- [国际针灸标准怎样转成可调查的问题](https://doi.org/10.13703/j.0255-2930.20240723-k0003) · 作者综合问卷、文献、半结构化访谈和专家咨询，讨论如何评估针灸标准的实施与转化。
- [如何追溯世界针联戒烟指南的形成过程](https://doi.org/10.13703/j.0255-2930.20231226-k0005) · 文章梳理 WFAS 007.2-2023 的编制过程、结构和特点，便于在多语种索引中核对指南与推荐摘要。
- [九国问卷如何参与针灸技术标准设计](https://doi.org/10.1155/2021/9508061) · 研究发出 60 份问卷，收到来自 9 个国家的 51 份有效回复，整理针灸技术规范应覆盖的重点。
- [针灸安全风险控制标准怎样确定术语](https://doi.org/10.13703/j.0255-2930.20221017-k0011) · 作者说明世界针联针灸安全风险控制通用要求的制定过程并分析术语，适合检查多语言词表的定义来源。
- [偏头痛针灸指南如何比较候选方案](https://doi.org/10.13703/j.0255-2930.20230531-k0006) · 文章回顾世界针联偏头痛指南制定期间如何对 59 个候选方案进行临床价值评价。
- [女性尿失禁指南怎样组织专家共识](https://doi.org/10.13703/j.0255-2930.20230605-k0001) · 作者以世界针联指南为例，分析改良德尔菲法中的专家组成、共识流程和结果。

核对日期为 2026 年 12 月 28 日。标准和指南按题录提供来源，临床应用请查权威原文。

# English

[All research tasks](../../README_EN.md)

Record release, source cases, task rows, model version, prompt, answer parsing, grader and repetitions before comparing scores. Each commit below pins the code reviewed. This is a documentation check. Models were not run.

## Three checks before comparing scores

- [KampoBench](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · MIT code. [Question bank 1.3.0](https://doi.org/10.5281/zenodo.23129442) has restricted files. [Settings](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_measurement_settings.md) · [Results](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_results_rev74.md)
- [TCM-DiagCommit](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · 1,834 source cases generated 23,842 rows. Check splits by case and action costs by task.
- [MTCMB](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · Twelve subsets use different metrics. Check the [published article](https://doi.org/10.1038/s41597-026-07967-w) · [Archive](https://zenodo.org/records/20465629)

## Seven questions before comparing models

[KampoBench study](https://doi.org/10.64898/2026.10.07.26365005) · Question bank releases [1.0.0](https://doi.org/10.5281/zenodo.22899890) · [1.1.0](https://doi.org/10.5281/zenodo.22906775) · [1.2.0](https://doi.org/10.5281/zenodo.22907266) · [1.3.0](https://doi.org/10.5281/zenodo.23129442)

| Question | What to record | Sources |
| --- | --- | --- |
| Can you get the questions as well as the code? | Record the code revision and question bank release separately. Identify the model answering the questions and the one grading them. We checked documentation and versions without rerunning the benchmark. | [KampoBench code](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · [Measurement settings](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/kampobench_measurement_settings.md) · [Question bank 1.3.0](https://doi.org/10.5281/zenodo.23129442) |
| Can you add the two survey samples? | Check eligibility and possible participant overlap before pooling. A separate two-hospital study of 20 people measured agreement on deficiency or excess, cold or heat and formula choice. It addresses a different question. | [Physician survey](https://doi.org/10.1002/tkm2.1418) · [Comparison by training](https://doi.org/10.1002/tkm2.70027) · [Agreement with physicians](https://pubmed.ncbi.nlm.nih.gov/42366780/) |
| What counts as a correct answer? | TCWMSDT shuffles options across three rounds. TCMBench also evaluates explanations. Write down weights, repetitions and scoring rules for each task before comparing totals. | [MTCMB scoring](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · [TCWMSDT evaluation](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) · [TCMBench explanations](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) |
| Is every row a separate case? | Check for train and test overlap by source case. Find out whether the model may ask for more information or defer. In longitudinal tasks, count records and visits separately. | [TCM-DiagCommit choices](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · [TCM-SD classification](https://arxiv.org/abs/2203.10839) · [TCM-RobustSDT visits](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) |
| Can one patient have several labels? | One study examined agreement across 2,218 cases. Check how many people labelled the data and how disagreements were resolved before interpreting model performance. | [Multi-label selection](https://doi.org/10.1360/zf2011-41-11-1372) · [Symptoms and patterns](https://doi.org/10.1186/1749-8546-7-9) · [Expert agreement](https://doi.org/10.1007/s11655-014-1822-6) |
| Which claim does a citation support? | OpenTCM searches classical texts and modern papers separately. When exploring compounds and targets in TCM-EviBase, mark which links come from publications and which come from calculations. | [Classical text study](https://doi.org/10.12677/acm.2026.1641552) · [OpenTCM citations](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) · [TCM-EviBase evidence](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) |
| Which document defines the criteria? | The English summary of WFAS migraine recommendations helps locate the guidance. Consult the full guideline for evidence ratings, target population and exceptions. | [Drafting specifications](https://doi.org/10.1097/gscm.0000000000000055) · [Safety terminology](https://doi.org/10.13703/j.0255-2930.20221017-k0011) · [Migraine recommendations](https://doi.org/10.1016/j.wjam.2024.06.003) |

## Tools, data and terms

| Tool guide | Code commit | Data or study | Licence file |
| --- | --- | --- | --- |
| [KampoBench consultation grader](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) | [322623d454](https://github.com/medicalcloud/kampobench/tree/322623d45428a15df44d820d7f7e366c0e4d70c7) | [Source](https://doi.org/10.5281/zenodo.23129442) | [MIT](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/LICENSE) |
| [Sasang self-perception analysis in R](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/README.md) | [4b2327a875](https://github.com/sk2013ny/sasang-self-perception-psychometrics/tree/4b2327a8759b5b030484b09f9bc0b5f320e676a0) | [Source](https://doi.org/10.5281/zenodo.20374965) | [MIT](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/LICENSE) |
| [MTCMB scoring across twelve subsets](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) | [faffd813c6](https://github.com/Wayyuanyuan/MTCMB/tree/faffd813c67fe012cef74277a23270d5dd6db9b8) | [Source](https://github.com/Wayyuanyuan/MTCMB) | [Apache-2.0](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/LICENSE.txt) |
| [TCWMSDT evaluation for digestive case reasoning](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) | [6b0b576359](https://github.com/DYJG-research/TCWMSDT/tree/6b0b5763593e4719c4f0ca69f011bbaaf368edc4) | [Source](https://github.com/DYJG-research/TCWMSDT) | [Apache-2.0](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/LICENSE) |
| [TCM-BEST4SDT benchmark runner](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/README.md) | [60407f2140](https://github.com/DYJG-research/TCM-BEST4SDT/tree/60407f21403b3097a84bc9bb206b4715c296ecc6) | [Source](https://github.com/DYJG-research/TCM-BEST4SDT) | [Apache-2.0](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/LICENSE) |
| [CMeKG medical entity and relation tools](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/README.md) | [8975d942a7](https://github.com/king-yyf/CMeKG_tools/tree/8975d942a74ab49d35829de877411267095422da) | [Source](https://github.com/king-yyf/CMeKG_tools) | [MIT](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/LICENSE) |
| [OpenTCM retrieval and citation application](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) | [52cefa4267](https://github.com/OpenTCM01/OpenTCM/tree/52cefa4267f7d6ee06d0fefea405894bae015b05) | [Source](https://github.com/OpenTCM01/OpenTCM) | [MIT](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/LICENSE) |
| [TCMClinicalReason inference and submission tools](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) | [a9861606e4](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/tree/a9861606e41ccb03a1f2f485452016db9fec2253) | [Source](https://arxiv.org/abs/2610.04215) | [CC BY-NC 4.0](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/LICENSE) |
| [TCM-DiagCommit staged evidence evaluator](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) | [5dfea9a6fd](https://github.com/Ethan-ai637/TCM-DiagCommit/tree/5dfea9a6fd5ec826e4ab391548fac88e81a5be46) | [Source](https://arxiv.org/abs/2610.37243) | [MIT](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/LICENSE) |
| [TCM-EviBase evidence explorer and deployment tools](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) | [c5a3ce86ed](https://github.com/TCM-EviBase/TCM-EviBase/tree/c5a3ce86edfe494c2677990010e4c841e6eeb20a) | [Source](https://doi.org/10.5281/zenodo.21398897) | [MIT](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/LICENSE) |
| [TCM-RobustSDT robustness evaluation suite](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) | [ddc6f2217d](https://github.com/DYJG-research/TCM-RobustSDT/tree/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9) | [Source](https://doi.org/10.6084/m9.figshare.33054974) | [Apache-2.0](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/LICENSE) |
| [ShizhenGPT multimodal demo](https://github.com/FreedomIntelligence/ShizhenGPT/blob/e0644499d22db211e3363337afe236b47246a51e/README.md) | [e0644499d2](https://github.com/FreedomIntelligence/ShizhenGPT/tree/e0644499d22db211e3363337afe236b47246a51e) | [Source](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark) | Unconfirmed |
| [TCMBench choice and explanation evaluation](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) | [c3168875e2](https://github.com/ywjawmw/TCMBench/tree/c3168875e299627472085c58a6b312c041ba6494) | [Source](https://github.com/ywjawmw/TCMBench) | Unconfirmed |
| [tcmnetpharma R toolkit](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/README.md) | [eeb86b2f8c](https://github.com/271705024/tcmnetpharma/tree/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8) | [Source](https://doi.org/10.5281/zenodo.23681367) | [GPL-3.0](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/LICENSE) |
| [TongueBench single-image evaluation demo](https://github.com/mengyiha/TongueBench-Open/blob/2f908bccde25b812e520580764371eeb46425b33/README.md) | [2f908bccde](https://github.com/mengyiha/TongueBench-Open/tree/2f908bccde25b812e520580764371eeb46425b33) | [Source](https://doi.org/10.3389/frai.2026.1943004) | Unconfirmed |

The licence column refers to the linked file. tcmnetpharma also carries a commercial-use restriction notice. Review terms for data, weights, derivatives and services separately.

## What to verify for each tool

- [KampoBench consultation grader](https://github.com/medicalcloud/kampobench/blob/322623d45428a15df44d820d7f7e366c0e4d70c7/README.md) · The September settings use no system message, provider temperature defaults and a 20,000 output cap. Report grader identity and truncation.
- [Sasang self-perception analysis in R](https://github.com/sk2013ny/sasang-self-perception-psychometrics/blob/4b2327a8759b5b030484b09f9bc0b5f320e676a0/README.md) · Start with tag v1.0.0, then compare the current commit. Retain item coding and random settings with the results.
- [MTCMB scoring across twelve subsets](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · Record subset, answer extraction and code revision. The archive and published paper have their own identifiers.
- [TCWMSDT evaluation for digestive case reasoning](https://github.com/DYJG-research/TCWMSDT/blob/6b0b5763593e4719c4f0ca69f011bbaaf368edc4/README.md) · Check that all three rounds ran and record option order. Retain judge version and rubric for free text.
- [TCM-BEST4SDT benchmark runner](https://github.com/DYJG-research/TCM-BEST4SDT/blob/60407f21403b3097a84bc9bb206b4715c296ecc6/README.md) · Keep task counts and scores before aggregating. Cite the article, code revision and Figshare version separately.
- [CMeKG medical entity and relation tools](https://github.com/king-yyf/CMeKG_tools/blob/8975d942a74ab49d35829de877411267095422da/README.md) · Check historical vocabulary and synonyms before using these general medical tools on classical texts. Verify model access separately.
- [OpenTCM retrieval and citation application](https://github.com/OpenTCM01/OpenTCM/blob/52cefa4267f7d6ee06d0fefea405894bae015b05/README.md) · Record index inputs, retrieval and generated answers. A prepared example illustrates presentation only.
- [TCMClinicalReason inference and submission tools](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) · Check submission format and access conditions. The inference scripts alone do not supply the full cases or official scores.
- [TCM-DiagCommit staged evidence evaluator](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · The 23,842 paired rows derive from 1,834 source cases. Check splits by source case, the data notice and upstream TCM-SD terms.
- [TCM-EviBase evidence explorer and deployment tools](https://github.com/TCM-EviBase/TCM-EviBase/blob/c5a3ce86edfe494c2677990010e4c841e6eeb20a/README.md) · Source, database and runtime assets are separate v1.0.0 components. Check which were obtained before reporting a reproduction.
- [TCM-RobustSDT robustness evaluation suite](https://github.com/DYJG-research/TCM-RobustSDT/blob/ddc6f2217d285824f3bc3bdb28c36ce871fd57b9/README.md) · Align variations of each case and check visit order. State sample count, visit count, tested model and scorer separately.
- [ShizhenGPT multimodal demo](https://github.com/FreedomIntelligence/ShizhenGPT/blob/e0644499d22db211e3363337afe236b47246a51e/README.md) · Record the checkpoint, input modality and conversation template. A single demonstration cannot establish benchmark performance.
- [TCMBench choice and explanation evaluation](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) · Check answer correctness and explanation quality separately. Keep the scoring script, subtask and prompt together.
- [tcmnetpharma R toolkit](https://github.com/271705024/tcmnetpharma/blob/eeb86b2f8c13c2e4cfac9532740c841a7e9c04e8/README.md) · The repository includes a GPL file and a separate non-commercial notice. Clarify code and data permissions independently.
- [TongueBench single-image evaluation demo](https://github.com/mengyiha/TongueBench-Open/blob/2f908bccde25b812e520580764371eeb46425b33/README.md) · This is a one-image demonstration. A full evaluation requires the complete sample scope, annotations, checkpoint and aggregation rules.

## Researchers and affiliations

- [Kazushi Uneda](https://www.fmu.ac.jp/research/researcher/detail.php?id=AecLYLbz9BXtv7B) · Studies physicians’ use of Kampo and demand for diagnostic support. His publications span chatbot evaluation, clinical agreement and pharmacovigilance.
- [Seiya Imoto](https://www.u-tokyo.ac.jp/focus/ja/people/people002945.html) · A statistician and genome informatics researcher whose collaborations include Kampo prescribing, cold–heat classification and decision support evaluation.
- [Hidenori Ito](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202001011324294560) · His work spans clinical Kampo and acupuncture, physician surveys and comparisons of software with clinicians’ judgements.
- [Guo-Zheng Li](https://xxjs.njucm.edu.cn/2016/0913/c468a6807/pagem.htm) · Li studies symptom selection and multi-label classification in Chinese medicine, with related work on tongue segmentation and facial gloss.

## Interviews, classification and physician surveys

- [Selecting symptoms from multi-label Chinese medicine inquiry data](https://doi.org/10.1360/zf2011-41-11-1372) · A study on coronary disease inquiries and a yeast dataset compares the number of retained features with multi-label classification results.
- [The Application of LLM in the Intelligent Interpretation of Classical Chinese Medical Texts and Clinical Diagnostic Support](https://doi.org/10.12677/acm.2026.1641552) · This study combines classical texts, medical cases, terminology and a knowledge graph for retrieval-assisted interpretation. Check term recognition and citation support separately.
- [Current situation and future issues with Kampo medicine: A survey of Japanese physicians](https://doi.org/10.1002/tkm2.1418) · A 28-question survey on 23–24 January 2024 analysed 652 physicians’ responses on prescribing, pattern use and interest in software.
- [Japanese Online Survey Evaluating the Association Between Undergraduate Education and Clinical Practice in Kampo Medicine](https://doi.org/10.1002/tkm2.70027) · The authors compared 220 physicians with undergraduate Kampo training and 331 without. Age distributions also differed, limiting causal interpretation.
- [Inquiry diagnosis of coronary heart disease in Chinese medicine based on symptom-syndrome interactions](https://doi.org/10.1186/1749-8546-7-9) · The study uses relative associated density to screen inquiry items by directional associations in coronary disease records.
- [Patient classification of hypertension in Traditional Chinese Medicine using multi-label learning techniques](https://doi.org/10.1186/1755-8794-8-s3-s4) · The authors compare multi-label methods for 12 patterns using 129 observations in hypertension records, including an approach with minority oversampling.
- [Analysis of the diagnostic consistency of Chinese medicine specialists in cardiovascular disease cases and syndrome identification based on the relevant feature for each label learning method](https://doi.org/10.1007/s11655-014-1822-6) · Researchers examined agreement on patterns across 2,218 cardiovascular cases and varied the size of the expert group.
- [Development and evaluation of an inquiry scale for diagnosis of heart system syndromes in traditional Chinese medicine](https://doi.org/10.3736/jcim20090103) · A heart-system inquiry scale covers complaints and medical history. The authors report 66 symptom variables and examine reliability.
- [Inter-Rater Reliability of Kampo Diagnosis for Chronic Diseases](https://doi.org/10.1089/acm.2020.0298) · Clinicians assessed records for 64 people. Weighted agreement reached 85.9% for deficiency versus excess. Other modules were scored separately.
- [Prescription of kampo drugs in the Japanese health care insurance program](https://doi.org/10.1155/2013/576973) · The authors analyse over 67 million claims to describe Kampo use from a patient perspective, complementing physician surveys.
- [Statistical analysis of hie (cold sensation) and hiesho (cold disorder) in kampo clinic](https://doi.org/10.1155/2013/398458) · The study examines how reported cold sensation and its location relate to clinical classification in 4,016 first visits.
- [Japanese government research grants for Kampo medicine: aAn overview of 10 years (1997-2017)](https://doi.org/10.1016/j.imr.2019.11.006) · A review of three databases identified 2,246 Japanese Kampo grant records for 1997–2017, including 985 new proposals.
- [Reported Distribution Patterns of Five Kampo Formulations in the United States: Observations from a Single Manufacturer and Comparison with Japanese Prescribing Trends](https://doi.org/10.1177/27536130261488463) · The authors examine a manufacturer's US distribution ranking for five Kampo products and discuss how it differs from Japanese use statistics.
- [Classification of facial diagnosis gloss in Chinese medicine based on different algorithms](https://doi.org/10.1007/s11655-016-2492-3) · Six feature extraction methods were compared across four colour spaces for classifying facial gloss.
- [Intelligent ZHENG Classification of Hypertension Depending on ML-kNN and Information Fusion](https://doi.org/10.1155/2012/837245) · The authors combine feature-level information fusion with multi-label nearest neighbours to classify co-occurring patterns in hypertension records.

## Standards, recommendation summaries and methods

- [World Federation of Acupuncture–Moxibustion Societies (WFAS) Technical Benchmark of Acupuncture and Moxibustion: Moxibustion](https://doi.org/10.1016/j.wjam.2024.07.001) · Journal text of the WFAS technical specification for moxibustion. Use its pages and DOI to align terminology across languages.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Technical Benchmark of Acupuncture and Moxibustion: Scalp Acupuncture](https://doi.org/10.1016/j.wjam.2024.05.002) · Journal text of the WFAS technical specification for scalp acupuncture. Use its pages and DOI to align terminology across languages.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Technical Benchmark of Acupuncture and Moxibustion: Cupping](https://doi.org/10.1016/j.wjam.2024.07.002) · Journal text of the WFAS technical specification for cupping. Use its pages and DOI to align terminology across languages.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Technical Benchmark of Acupuncture and Moxibustion: Electroacupuncture](https://doi.org/10.1016/j.wjam.2024.03.006) · Journal text of the WFAS technical specification for electroacupuncture. Use its pages and DOI to align terminology across languages.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Technical Benchmark of Acupuncture and Moxibustion: Filiform Needle](https://doi.org/10.1016/j.wjam.2024.05.001) · Journal text of the WFAS technical specification for filiform needle. Use its pages and DOI to align terminology across languages.
- [Interpretation of World Federation of Acupuncture-Moxibustion Societies standard, Technical benchmark of acupuncture and moxibustion—General Rules for Drafting](https://doi.org/10.1097/gscm.0000000000000055) · This article explains how WFAS technical specifications are drafted and helps compare their common structure.
- [World Federation of Acupuncture-Moxibustion Societies clinical practice guideline on acupuncture and moxibustion: smoking cessation recommendation summaries](https://doi.org/10.1097/gscm.0000000000000048) · English summary of the WFAS recommendations on smoking cessation. The full guideline is needed to check underlying evidence.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Clinical Practice Guideline on Acupuncture and Moxibustion: Migraine recommendation summaries](https://doi.org/10.1016/j.wjam.2024.06.003) · English summary of the WFAS recommendations on migraine. The full guideline is needed to check underlying evidence.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Clinical Practice Guideline on Acupuncture and Moxibustion: Allergic Rhinitis recommendation summaries](https://doi.org/10.1016/j.wjam.2024.06.002) · English summary of the WFAS recommendations on allergic rhinitis. The full guideline is needed to check underlying evidence.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Clinical Practice Guidelines on Acupuncture and Moxibustion: Female Urinary Incontinence recommendation summaries](https://doi.org/10.1016/j.wjam.2024.06.004) · English summary of the WFAS recommendations on female urinary incontinence. The full guideline is needed to check underlying evidence.
- [World Federation of Acupuncture-Moxibustion Societies Clinical Practice Guideline on Acupuncture-Moxibustion: Non-Specific Low Back Pain recommendation summaries](https://doi.org/10.1016/j.wjam.2024.06.005) · English summary of the WFAS recommendations on non-specific low back pain. The full guideline is needed to check underlying evidence.
- [World Federation of Acupuncture-Moxibustion Societies (WFAS) Clinical Practice Guideline on Acupuncture and Moxibustion: Gastroesophageal Reflux Disease (GERD) recommendation summaries](https://doi.org/10.1016/j.wjam.2024.03.008) · English summary of the WFAS recommendations on gastroesophageal reflux disease. The full guideline is needed to check underlying evidence.
- [Key questions of translational research on international standards of acupuncture-moxibustion techniques: an example from the WFAS <i>Technical Benchmark of Acupuncture and Moxibustion</i>: <i>General Rules for Drafting</i>](https://doi.org/10.13703/j.0255-2930.20240723-k0003) · Questionnaires, literature, interviews and expert consultation inform a study of how acupuncture standards are put into practice.
- [Interpretation of WFAS Clinical practice guideline on acupuncture and moxibustion : smoking cessation ](https://doi.org/10.13703/j.0255-2930.20231226-k0005) · The article explains the development and structure of WFAS 007.2-2023 on smoking cessation.
- [Investigation and Analysis of the Key Objectives of WFAS "Technical Specifications of Acupuncture and Moxibustion: General Rules for the Drafting"](https://doi.org/10.1155/2021/9508061) · The team received 51 valid responses from nine countries after circulating 60 questionnaires on priorities for acupuncture specifications.
- [Developing process and term analysis of WFAS standard: General Requirements for the Risk Control in the Safe Use of Acupuncture ](https://doi.org/10.13703/j.0255-2930.20221017-k0011) · A development history and terminology analysis help trace definitions in WFAS requirements for risk control in acupuncture.
- [Application of clinical value assessment of treatment protocols in guideline development: taking the WFAS Clinical Practice Guideline of Acupuncture and Moxibustion for Migraine as an example](https://doi.org/10.13703/j.0255-2930.20230531-k0006) · This paper describes the evaluation of 59 candidate protocols during development of the WFAS migraine guideline.
- [Exploring the application value of the modified Delphi method in the development process of acupuncture and moxibustion guideline recommendations based on the WFAS Clinical Practice Guideline for Female Urinary Incontinence ](https://doi.org/10.13703/j.0255-2930.20230605-k0001) · A WFAS guideline on female urinary incontinence illustrates panel composition and the modified Delphi process.

Reviewed 28 December 2026. Standards and guideline entries are bibliographic references. Consult the original documents for clinical use.
