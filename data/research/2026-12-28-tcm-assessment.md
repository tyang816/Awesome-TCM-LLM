# 从中医考题到临床技能，评测时该看什么？

[English](#english) · [查方剂出处](2026-12-28-east-asian-formulas.md) · [主站](https://tcmlm.cn/)

先写出要比较的能力。一组病例后面可以有多道题，同一份病历也可以删减线索或分次作答。分组时保留来源编号，按原始病例拆分训练和测试，再分别报告病例数、作答次数和分数。

选择题看答对几题。开放题先说明允许哪些替代答案、由谁评分以及如何处理分歧。考查沟通和临床操作还需要可观察的步骤。笔试分数不能直接预测临床表现。

复核示例。灵兰完整集中的 5,200 个困难项目已经计入 25,620 项总数。TCM-BEST4SDT 按一篇论文和一份第 8 版数据引用。模型与医师的盲评项目开放的是程序和汇总图，逐例作答没有公开。

## 怎样选考试题

| 资料与出处 | 能核对什么 |
| --- | --- |
| [TCM-Text-Exams 近年中医执业/考研真题文本基准](https://huggingface.co/datasets/FreedomIntelligence/TCM-Text-Exams) | 数据卡列出 1,088 题。2024 年执业药师、医师和助理医师三组共 802 题，另两组考研题分别有 147 和 139 题。 平台的自动行数统计生成失败。1,088 是五组报告值的合计，未逐题重数。 |
| [JTB Taiwan TCM Exam Questions](https://huggingface.co/datasets/JTBTechnology/tcm_exam_questions) | JTB Tech 将台湾考选部中医试题整理为 combined.csv，来源跨民国 90 至 113 年（2001 至 2024 年）。文件需按平台流程取得访问权限。 资料卡未确认每年每科是否齐备。当前没有核实逐年题数或再分发许可。 |
| [医疗大模型中文考试评估](https://github.com/jingnant/Medical-LLMs-Chinese-Exam) | MLCE 项目整理 2017 至 2021 年三类中文医考。目录分医师 3,000 题、药师 2,400 题、护士 1,200 题，合计 6,600 题。 这是综合医考对照。三类试卷不能整体计入中医专科题。 |
| [神农中医选择题评测的早期代码副本](https://github.com/kermit3322/TCMEB/tree/6723615441547f8bccb9909406b2f8cfd6144111) · [查看文件](https://github.com/kermit3322/TCMEB/blob/6723615441547f8bccb9909406b2f8cfd6144111/evaluate/A12_bench.py) | TCMBench 的分支保留早期神农评测说明。单题干有 1,600 题，198 组病例题对应 642 个子题，1,481 组配伍题对应 3,231 个子题。 三份示例 JSON 每份都不足 1.2 KB。上述数字来自说明表，不能据此宣称完整试卷已随仓库发布。 目录未确认覆盖整套代码的许可，复用前请联系发布者并另核上游资料。 |
| [CTCMB 中医知识、语言与辨证评测资料](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [查看文件](https://github.com/TrustedGPT/CTCMB/blob/a191fd0c8496a8785b16514837b510e004931bce/ReadMe_cn.md) | 项目按中医知识问答、语言生成、语言理解、诊断和推理五类能力组织比较。固定版本列有 14 个 JSONL 数据文件及对应说明。 14 是文件数。先对照任务说明、作答形式和参考答案列。项目页的发表信息仍有占位文字。 仓库列 Apache-2.0。外部考题、病例和模型的授权需单独核对。 |
| [ZhongJing-TCM 出题与筛选程序](https://github.com/pariskang/ZhongJing-TCM-Benchmark/tree/80a6758153874147ab5310103d6d56d09f1b3173) · [查看文件](https://github.com/pariskang/ZhongJing-TCM-Benchmark/blob/80a6758153874147ab5310103d6d56d09f1b3173/src/m8_evaluate.py) | 先整理文本和主题，再生成问题、过滤题目和统计结果。说明称目标题库有 9 类、175 个主题、12,000 题，固定提交的成品目录只列占位文件。 可检查生成程序、提示和测试。仅靠这版仓库无法复核整套题库的题数和难度划分。 目录未确认覆盖整套代码的许可，复用前请联系发布者并另核上游资料。 |

## 哪里有可查的评分程序

| 资料与出处 | 能核对什么 |
| --- | --- |
| [CTCMB 的作答和评分程序](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [查看文件](https://github.com/TrustedGPT/CTCMB/blob/a191fd0c8496a8785b16514837b510e004931bce/main.py) | 同一仓库分开提供模型调用、答案整理和各类任务的评分代码。可从主程序追到各任务独立的处理文件。 先确认任务编号和模型输出格式，逐个记录评分定义。没有重新运行排行榜。 仓库列 Apache-2.0。外部考题、病例和模型的授权需单独核对。 |
| [决明评测系统的辨证评分和选项生成程序](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef) · [查看文件](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/evaluate.py) | 决明仓库分别列出辨证评分程序、候选项生成代码、考研试题样例和处方审核材料。 记录使用的子任务和选项生成规则。不要把样例表的行数当成全套考题数量。 目录未确认覆盖整套代码的许可，复用前请联系发布者并另核上游资料。 |
| [灵兰多任务中医评测程序](https://github.com/TCMAI-BJTU/LingLan/tree/ab76a50018de65d2b9de44b3292105e80cf2a2e0) · [查看文件](https://github.com/TCMAI-BJTU/LingLan/blob/ab76a50018de65d2b9de44b3292105e80cf2a2e0/simple-evals/simple_evals.py) | 灵兰为考试选择、实体提取和诊疗决策提供不同程序。完整集有 25,620 项，困难集从 13 个任务各取 400 项。 困难集共 5,200 项，已包含在完整集中。比较模型要写清用哪一组、哪个任务及计分规则。 项目对数据标注 CC BY 4.0，代码及外部依赖的许可另核。 |
| [PromptCBLUE 的输出整理与计分工具](https://github.com/michael-wzhu/PromptCBLUE/tree/b0753a61a7c1f4e1ae171109f8a59037ff0a5543) · [查看文件](https://github.com/michael-wzhu/PromptCBLUE/blob/b0753a61a7c1f4e1ae171109f8a59037ff0a5543/src/evaluation/evaluate.py) | 脚本先把生成文本处理成各项任务需要的格式，再交给对应的评价程序。可查输出样式、解析失败和任务得分的区别。 这是中文医疗通用对照。用在中医子任务上时，先核对标签、术语和数据来源。 目录未确认覆盖整套代码的许可，复用前请联系发布者并另核上游资料。 |
| [CMed-Eval 的抽取与综合评分程序](https://github.com/zhaozhao436/CMed-Eval/tree/89c6cc421484815749a7d0bf5a9f7c0f569eae2f) · [查看文件](https://github.com/zhaozhao436/CMed-Eval/blob/89c6cc421484815749a7d0bf5a9f7c0f569eae2f/code/dataset_cfg.py) | 程序提供实体识别、关系抽取和汇总评分入口。项目把中医药说明书抽取放在 CME1，列有 1,997 条样本。 固定目录仅见代码、许可和项目说明。215,152 指论文覆盖的全部任务样本。 仓库列 Apache-2.0。外部考题、病例和模型的授权需单独核对。 |
| [CMed-Eval 中文医学综合评测](https://arxiv.org/abs/2612.16947) | CMed-Eval 覆盖 15 项任务、19 个子数据集，共 215,152 条样本。中医药说明书实体抽取占 1,997 条，归入 CME1。 完整训练、验证和测试集分别报告 195,153、12,000 和 7,999 条。代码目录未列完整数据。 |
| [LingLanMedBench 多任务中医评测基准](https://github.com/TCMAI-BJTU/LingLan) | LingLanMedBench（原 LingLanMiDian）：5 大域、13 个子任务，共 25,620 条专家核验样本；每个子任务从完整集内选取 400 条构成 Hard 子集。 |

## 怎样比较模型和医生

| 资料与出处 | 能核对什么 |
| --- | --- |
| [中医师与大模型盲评分的分析程序](https://github.com/orangeshushu/TCM-Evaluation/tree/3838bd9e61039beedeaded56b476e88519e4e80d) · [查看文件](https://github.com/orangeshushu/TCM-Evaluation/blob/3838bd9e61039beedeaded56b476e88519e4e80d/Figure%20code/heat_map_all_results.py) | 项目给出模型调用模板、汇总图和分析代码。60 个入选病例由模型和医师分别作答，评审按九个维度打分。 没有公开逐例病历、个人作答和专家逐项评分，不能从图表反推出这些材料。 目录未确认覆盖整套代码的许可，复用前请联系发布者并另核上游资料。 |
| [Large Language Models Versus Physicians in Traditional Chinese Medicine: A Real-World Clinical Case Evaluation](https://arxiv.org/abs/2609.17544) | 作者收集62家医院349例脱敏门诊病例，用其中60例比较16个大语言模型和60名执业中医师，并由5名资深中医专家按9个诊疗维度盲评。 |
| [从病机到处方的真实病历推理基准](https://arxiv.org/abs/2610.04215) | TCMClinicalReason-Bench 列出 2,000 份测试输入。需要用一种语言依次写完七部分推理，再交给项目组评分。发布目录包含推理程序与中英文申请表。 请先区分公开测试输入和非公开参考答案。项目将使用范围限定在非商业研究。 |
| [TCM-DiagCommit](https://arxiv.org/abs/2610.37243) | TCM-DiagCommit 从 1,834 个源病例生成 23,842 条任务记录，在三个阶段逐步提供线索。可检查模型在哪一步确定或改变判断。 先按源病例划分数据，避免同一病例变体横跨训练与测试。原始 TCM-SD、衍生任务和代码分别核许可。 |
| [TCM-RobustSDT](https://doi.org/10.6084/m9.figshare.33054974) | TCM-RobustSDT 有 2,800 份单次就诊样本，分原始、信息删减、口语改写和线索冲突四组，每组 700。另有 150 份连续病历，合计 501 次就诊。 单次就诊的变体不能当作新增患者。连续病历按病例计数和按就诊次数计数回答不同问题。 |
| [TCM-BEST4SDT](https://doi.org/10.1038/s41597-026-07587-4) | TCM-BEST4SDT 把 300 份辨证论治案例与知识、伦理、安全三类各 100 道题放在同一基准中。论文、评测代码和数据版本分别列出。 |
| [TCM-BEST4SDT 辨证论治及知识、伦理与安全评测](https://github.com/DYJG-research/TCM-BEST4SDT) · [Figshare v8](https://doi.org/10.6084/m9.figshare.30615956.v8) | 基准含 600 条样本。Figshare 第 8 版共列 25 个文件，含数据、评测脚本和插图。数据存档标注 CC BY 4.0，代码仓库另列 Apache-2.0。 |
| [用同一份问卷和校准训练，医师辨证能否更一致](https://doi.org/10.1089/acm.2008.0488) | 10 名中医从业者围绕颞下颌关节问题进行诊断训练。研究报告的评分者间相关系数从 0.112 升到 0.618，不同诊断的变化不一。 相关系数不能当作正确率。设计模型裁判前，可先规定医师怎样处理分歧，再用相同病例检验。 |
| [韩国瘀血证量表如何分年验证](https://doi.org/10.1155/2017/8049481) | 研究涉及 887 人，用 2013 年资料建模，再用 2014 年资料复核。验证集报告的灵敏度为 84.6%，特异度为 83.1%。 对照量表时先看医院构成和参照判断。跨年份验证仍需与跨国家、跨语言验证分开。 |

## 从模拟病人到分站考试

| 资料与出处 | 能核对什么 |
| --- | --- |
| [龙华医院怎样把智能问诊和三维操作放进一门课](https://xxgk.shutcm.edu.cn/_t89/2025/0926/c1341a169212/page.htm) | 龙华智学一期以《中医外科学》为示范，把模拟病人问诊、临床思维练习和三维操作连起来，教师可以查看学习反馈。 校方发布的是平台启用报道。病例数量、评分细则和对照教学效果还要查后续研究。 |
| [安徽中医药大学的六站毕业考核](https://jwc.ahtcm.edu.cn/info/1161/5641.htm) | 1,222 名毕业生参加了六站考核。三站有标准化病人，另三站没有，内容涉及辨证、技能操作和中药辨识。 人数涵盖多个专业，学校没有在这篇报道中公布逐题成绩。 |
| [山东中医住院医师结业前的模拟考核](https://syzx.sdutcm.edu.cn/info/1112/3738.htm) | 177 名规培学员参加模拟考核，分别练习辨证论治、查体、辅助检查判读、中药辨识及中西医基本操作。 学校披露的是模拟考核的组织与内容，不能由参加人数计算正式考试通过率。 |
| [台中中医住院医师如何考沟通与临床操作](https://www.cmu.edu.tw/news_detail.php?id=5165) | 2022 年 7 月 10 日，14 名中医住院医师参加临床技能测验。标准化病人配合考官观察问诊、病情解释、沟通、针灸和伤科操作。 报道另提 50 名实习学生拟参加下一梯次，不能把两批人数合成这次考试的样本。 |
| [侯甫苇](https://webap.cmu.edu.tw/TchEportfolio/index_1/gsuresearch) · [考核报道](https://www.cmu.edu.tw/news_detail.php?id=5165) | 侯甫葦在台中中国医药大学任教。校方记录了他在附设医院中医伤科的临床工作，也列出物理治疗与中医两方面的教育经历。 校方 2022 年的中医临床技能测验报道列他为考场主任。代表综述涉及膝骨关节炎和耳穴研究。招生资格和名额待查。 |
| [颜宏融](https://webap.cmu.edu.tw/TchEportfolio/index_1/hungrongyen) · [考核报道](https://www.cmu.edu.tw/news_detail.php?id=5165) | 顏宏融的校方履历列出中医儿科和中西医结合工作。研究可从免疫学、转化医学以及使用台湾医保资料的服务利用分析三个方向查找。 校方在 2022 年的考核报道中列他为现场指导。这里只记录该次教学活动，未据此认定具体学生的指导关系或当前名额。 |
| [膝骨关节炎中医研究如何区分疼痛和功能结局](https://doi.org/10.1016/j.jtcme.2015.06.002) | 作者系统检索至 2013 年 8 月，纳入 18 项随机对照试验，分别检查疼痛、身体功能及研究偏倚。 比较综述先核检索截止时间、干预类别和证据分级。引用时不要把不同量表上的改善混成一个结论。 |
| [耳穴疗法的历史、研究假说与证据范围](https://doi.org/10.1155/2015/495684) | 这篇综述分开介绍耳针、按压、电刺激等不同做法，回顾相关机制假说和临床研究范围。 同一个术语下可能有不同刺激方式和研究设计。作者指出机制和证据仍需进一步研究。 |

## 课堂、医院和志愿服务

| 资料与出处 | 能核对什么 |
| --- | --- |
| [中医选修课前后，医学生的知识和态度如何变化](https://doi.org/10.1186/s12906-024-04704-x) | 89 名一、二年级学生完成课前课后两份问卷，知识平均分从 3.82 升到 4.05，积极态度比例的差异没有达到统计显著。 知识测验和态度问卷反映的是近期学习结果，研究没有据此测量临床表现。 |
| [全英文中医课程中，医学和非医学学生关注什么](https://doi.org/10.25259/nmji_21_2023) | 国内四所大学以问卷比较两类学生。两组都希望课程融入中国文化，也看重现代研究对理解中医的帮助。 这是横断面自评，适合了解学习需求。想比较英语教学的成效，还需要对照组和课程前后的测量。 |
| [韩医学生在参加医疗志愿活动前接受了哪些训练](https://doi.org/10.3831/kpi.2025.28.1.24) | 韩国一所大学调查了三个学生社团。受访者都接受过准备培训，只有 11.5% 接受了校级正规培训，67.3% 希望改进常规课程。 读报告时区分社团培训、学校培训和实际考核。满意度不能衡量临床技能是否达标。 |
| [中医师的胜任力怎样拆成可调查的项目](https://doi.org/10.21037/atm-23-888) | 研究从问卷中提取 21 项，归为职业价值、基础医学知识、沟通、临床技能和信息管理五类，进一步分析各类与胜任力的关系。 这五类可用于逐项设计评分表。把面向医师的问卷用于模型评测前，需要重新定义可观察行为并验证评分一致性。 |
| [澳大利亚注册中医师认为哪些能力最重要](https://doi.org/10.1186/1472-6963-8-27) | 维多利亚州调查收回 228 份问卷，回复率为 32.5%。受访者最看重针灸操作和调配草药处方等实务能力。 调查记录的是当时注册人员的看法。未回复者可能有不同需求，也不能据此推定现行注册标准。 |
| [纽约一所中医院校怎样把循证实践放进课程](https://doi.org/10.1089/acm.2019.0456) | 项目先培训教师和临床带教人员，再由课程委员会把循证实践纳入教学。91% 的教师和 97% 的临床带教人员参加了正式培训。 这两个百分比的分母不同。报告还单列培训满 10 小时的人数比例，适合用来区分参与和培训强度。 |
| [中医硕士生对毕业后参与研究有多大兴趣](https://doi.org/10.1016/j.explore.2016.06.002) | 研究向 420 名学生发出问卷，收回 176 份。各年级普遍认可研究价值，较高年级对毕业后参与科研和攻读博士的兴趣较低。 这是不同年级间的对照，不能解释为同一批学生的兴趣逐年下降，也没有跟踪实际就业。 |
| [中医教学门诊如何设计前瞻性资料采集](https://doi.org/10.1089/acm.2008.0224) | 研究记录了门诊如何减轻填表负担、调整随访、培训人员，并为数据维护配置人力。 可从这篇文章查资料采集的组织方式。它没有提供可直接下载的门诊病历库。 |
| [巴西针灸住院医师培训是怎样安排的](https://doi.org/10.1136/acupmed-2012-010184) | 2012 年的文章介绍巴西针灸专科培训沿革和两年共 5,760 小时的课程安排，并说明培训与专科考试的关系。 用于比较不同地区当时的培养安排。现行学时和报考要求需要另查当地主管部门。 |
| [针灸博士生如何参与创伤中心的临床教学](https://doi.org/10.1089/acu.2021.0041) | 这份教学合作报告说明如何把针灸与东方医学博士生带入医院的疼痛管理场景，并回顾 323 名连续收治且接受针灸的患者记录。 患者记录数与受训学生数分开看。回顾性报告无法独立说明培训效果或干预的因果效应。 |

## 把考核内容追到研究团队

| 资料与出处 | 能核对什么 |
| --- | --- |
| [LingLanMedBench（灵兰）](https://arxiv.org/abs/2602.01779v2) | LingLanMedBench（原 LingLanMiDian）：5 大域、13 个子任务，共 25,620 条专家核验样本；每个子任务从完整集内选取 400 条构成 Hard 子集。 |
| [周雪忠](https://faculty.bjtu.edu.cn/8029/) · [论文](https://arxiv.org/abs/2602.01779v2) | 北京交通大学教授、博士生导师，研究中医药人工智能、网络医学和真实世界数据。可从 SymMap 查看症状映射，从 HTINet2 了解图谱预测，再对读 TCMLLM-PR 和 PrescDRL 的处方任务。团队介绍列出在读学生 40 余名、累计培养学生百余名，并欢迎计算机、人工智能、数学和医工交叉背景的学生联系。人数为团队口径。 北京交通大学教师名录列周雪忠为教授、博士生导师和人工智能系系主任。灵兰评测第二版预印本共 20 名作者，他列在末位。 |
| [扁仓 (BianCang)](https://arxiv.org/abs/2411.11027) | 扁仓项目按底座、参数规模和训练阶段提供六套权重。用它做中医问答时，先选指令版。继续训练可对照相同规模的基础版。 |
| [鹿文鹏](https://nlp.qlu.edu.cn/wenpeng_lu/) · [论文](https://pubmed.ncbi.nlm.nih.gov/40991600/) | 教授、博士生导师，带领齐鲁工业大学团队研发扁仓。是 CCL 2025 中医评测总结的通讯作者，也参与了结合症状与舌象预测药名的发明。校方主页列有课题、学生培养和毕业去向。课题组公布了 23 名已毕业研究生的去向，未单列中医方向，其中 14 人考取博士研究生、9 人就业。升学单位举例包括北京理工大学、东南大学和新西兰奥塔哥大学。 齐鲁工业大学列鹿文鹏为教授、博士生导师和自然语言处理与认知计算团队负责人。扁仓期刊论文的作者表列他为第 9 位。 |

## 数据库版本和观察单位

| 资料与出处 | 能核对什么 |
| --- | --- |
| [平胃散研究如何从成分库找到候选靶点](https://doi.org/10.3390/biom13091322) | 研究从 TM-MC 筛选候选成分，再结合 ChEMBL 和疾病数据库构建网络，列出 26 个与炎症性肠病相关的核心候选靶点。 网络、分子对接和动力学模拟提供的是计算线索。论文发表于 2023 年，不能套用 TM-MC 后续版本的记录数。 |
| [五苓散系统药理研究如何界定输入成分](https://doi.org/10.1016/j.jep.2019.112129) | 作者以 TM-MC 为起点，按类药性和口服生物利用度得到 232 个候选成分，再分析与高血压相关的成分、靶点和疾病关系。 232 是筛选后的候选成分数，不能解释为有效药物数。复核时应记录数据库快照与筛选条件。 |
| [韩国轻度认知障碍项目如何记录随访变化](https://doi.org/10.3389/fneur.2024.1440111) | 这项回顾性研究报告 17 名完成者六个月内的认知测评和前额叶活动变化，项目同时包含韩药和针灸。 样本量小且干预并用，不能把前后变化单独归因于针灸、药物或某项训练。 |
| [韩医师知道怎样报告药物不良事件吗](https://doi.org/10.3390/healthcare13131620) · [预印本](https://doi.org/10.20944/preprints202505.2133.v1) | 1,021 名韩医师完成问卷，只有约 5% 表示自己曾提交不良事件报告。研究还调查了报告流程中的困难。 Crossref 将这份预印本指向同一篇正式论文。引用和计数时保留版本关系。 |

## 软件、教学与交互设计专利

| 资料与出处 | 能核对什么 |
| --- | --- |
| [一种支持方剂学翻转课堂的移动学习平台](https://patents.google.com/patent/CN107154188A/zh) · CN107154188A | 把课前多媒体学习、同学讨论和师生交流放到移动平台，便于分开观察自学和课堂互动。 2017 年申请公开文本。查教学设计时还要寻找实际课程的独立评价。 同族编号 59797216 |
| [一种中医药智能诊疗系统及创建方法](https://patents.google.com/patent/CN113140310B/zh) · CN113140310B | 系统将症状、证候要素、治法和药性组合分步关联，便于查看每一步输入和输出。 2021 年公开，2024 年授权公告。申请人栏记作个人，不能据发明人姓名补写机构。 同族编号 76817665 [CN113140310A](https://patents.google.com/patent/CN113140310A/zh) |
| [动态三维人体经络系统](https://patents.google.com/patent/JP7588425B2/ja) · JP7588425B2 | 把人体三维解剖图像、穴位资料和经络循行视频放在一个可交互的显示系统里。 以日本申请号对应 2023 年公开和 2024 年授权公告。页面上的异体字标记已按显示文字整理。 同族编号 85287945 [JP2023031308A](https://patents.google.com/patent/JP2023031308A/ja) |
| [把口味偏好纳入汉方药选择提示](https://patents.google.com/patent/JP6857333B2/ja) · JP6857333B2 | 先根据症状或体质筛选，再把对味道和气味的偏好用于说明候选药是否容易服用。 同一申请在 2020 年公开、2021 年授权公告。原页发明人同名重复显示，按一个署名保留。 同族编号 71890808 [JP2020119144A](https://patents.google.com/patent/JP2020119144A/ja) |
| [基于虚拟环境的韩医临床模拟系统](https://patents.google.com/patent/KR20250039353A/en) · KR20250039353A | 针对不同韩医诊疗和考核场景生成模拟训练信息，适合与标准化病人和对话式模拟训练比较。 2024 年公开的母案和 2025 年公开的分案共享优先权日，但申请号不同。 同族编号 90884320 [KR20240053366A](https://patents.google.com/patent/KR20240053366A/ko) |

2026 年 12 月 28 日核对公开题录、说明和文件目录。未重跑模型或下载受限考题和病例。

# English

## Assessing TCM from exam questions to clinical skills

[Formula sources](2026-12-28-east-asian-formulas.md#english) · [TCMLM](https://tcmlm.cn/en/)

Start with the capability being compared. A case can support multiple questions, shortened variants or staged answers. Keep the source ID, split by original case and report case counts, responses and scores separately.

For selected answers count correct responses. For free text specify acceptable alternatives, raters and disagreement handling. Communication and procedures require observable steps. Written scores alone cannot establish clinical performance.

Three checks help prevent overcounting. The 5,200 hard LingLan items are included in 25,620 full items. Cite TCM-BEST4SDT as one paper and one version 8 deposit. The blinded study releases code and figures while individual responses remain unavailable.

## Choosing an exam set

| Record and source | What to check |
| --- | --- |
| [ShizhenGPT text exam benchmark](https://huggingface.co/datasets/FreedomIntelligence/TCM-Text-Exams) | The card lists 1,088 questions. Three professional exams in 2024 contribute 802, with another 147 and 139 from two postgraduate groups. The automated row summary failed. The 1,088 total sums five documented groups, without an independent row count. |
| [JTB Taiwan TCM examination questions](https://huggingface.co/datasets/JTBTechnology/tcm_exam_questions) | JTB Tech lists combined.csv for Taiwan examination material spanning 2001–2024. The dataset is gated. Annual and subject coverage, item counts and redistribution rights remain unverified. |
| [Chinese medical examinations for language models](https://github.com/jingnant/Medical-LLMs-Chinese-Exam) | MLCE lists 6,600 Chinese exam items from 2017–2021. It reports 3,000 physician, 2,400 pharmacist and 1,200 nursing questions. This is a general medical comparison. Do not count every paper as a specialist TCM exam. |
| [Early ShenNong multiple-choice evaluation fork](https://github.com/kermit3322/TCMEB/tree/6723615441547f8bccb9909406b2f8cfd6144111) · [Inspect file](https://github.com/kermit3322/TCMEB/blob/6723615441547f8bccb9909406b2f8cfd6144111/evaluate/A12_bench.py) | This TCMBench fork preserves an early ShenNong design. It reports 1,600 individual items, 642 subquestions in 198 case groups and 3,231 subquestions in 1,481 shared-option groups. Each of the three example JSON files is under 1.2 KB. Counts are reported in the documentation, with no full release verified here. No repository-wide software licence confirmed. Ask the provider and check underlying materials separately. |
| [CTCMB task files and evaluation criteria](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [Inspect file](https://github.com/TrustedGPT/CTCMB/blob/a191fd0c8496a8785b16514837b510e004931bce/ReadMe_cn.md) | CTCMB compares knowledge, generation, comprehension, diagnosis and reasoning. The selected revision lists 14 JSONL files and corresponding descriptions. The count refers to files. Check task format and reference columns. Publication fields in the project description still contain placeholders. The repository lists Apache-2.0. Check exams, clinical material and model rights separately. |
| [ZhongJing-TCM generation and evaluation pipeline](https://github.com/pariskang/ZhongJing-TCM-Benchmark/tree/80a6758153874147ab5310103d6d56d09f1b3173) · [Inspect file](https://github.com/pariskang/ZhongJing-TCM-Benchmark/blob/80a6758153874147ab5310103d6d56d09f1b3173/src/m8_evaluate.py) | The code organises texts, generates questions, filters them and produces statistics. The README describes 12,000 questions across 175 topics in nine categories. The final directory lists only a placeholder. Inspect the pipeline, prompts and tests. The full item count and difficulty split cannot be reproduced from this checkout alone. No repository-wide software licence confirmed. Ask the provider and check underlying materials separately. |

## Locating task and scoring code

| Record and source | What to check |
| --- | --- |
| [CTCMB answer generation and scoring tools](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [Inspect file](https://github.com/TrustedGPT/CTCMB/blob/a191fd0c8496a8785b16514837b510e004931bce/main.py) | The repository separates model calls, answer handling and task-specific scoring. Start with the entry point and inspect each scoring module. Record task IDs, output formats and scoring definitions. Leaderboard results have not been rerun. The repository lists Apache-2.0. Check exams, clinical material and model rights separately. |
| [TCMEval diagnostic scoring and option construction](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef) · [Inspect file](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/evaluate.py) | The TCMEval repository lists scoring and option generation for pattern reasoning, graduate exam examples and prescription review materials. Record the subtask and option rules. The sample spreadsheet cannot establish full benchmark size. No repository-wide software licence confirmed. Ask the provider and check underlying materials separately. |
| [LingLanMedBench task runners](https://github.com/TCMAI-BJTU/LingLan/tree/ab76a50018de65d2b9de44b3292105e80cf2a2e0) · [Inspect file](https://github.com/TCMAI-BJTU/LingLan/blob/ab76a50018de65d2b9de44b3292105e80cf2a2e0/simple-evals/simple_evals.py) | LingLan separates exam, extraction and decision tasks. Its 25,620 full items include a hard selection of 400 from each of 13 tasks. The 5,200 hard items are a subset. Report the split, task and metric for each comparison. The data are marked CC BY 4.0. Check code and dependency licences separately. |
| [PromptCBLUE post-processing and scoring scripts](https://github.com/michael-wzhu/PromptCBLUE/tree/b0753a61a7c1f4e1ae171109f8a59037ff0a5543) · [Inspect file](https://github.com/michael-wzhu/PromptCBLUE/blob/b0753a61a7c1f4e1ae171109f8a59037ff0a5543/src/evaluation/evaluate.py) | The scripts convert generated text into task-specific formats before scoring. They help separate formatting and parsing issues from task scores. This is a general Chinese medical reference. Verify labels, terminology and provenance before using it for a TCM task. No repository-wide software licence confirmed. Ask the provider and check underlying materials separately. |
| [CMed-Eval extraction and scoring code](https://github.com/zhaozhao436/CMed-Eval/tree/89c6cc421484815749a7d0bf5a9f7c0f569eae2f) · [Inspect file](https://github.com/zhaozhao436/CMed-Eval/blob/89c6cc421484815749a7d0bf5a9f7c0f569eae2f/code/dataset_cfg.py) | The repository lists entity extraction, relation extraction and score aggregation. Its CME1 table includes 1,997 traditional medicine leaflet records. The pinned tree contains code, licence and documentation. The reported 215,152 items cover all tasks. The repository lists Apache-2.0. Check exams, clinical material and model rights separately. |
| [CMed-Eval: A Systematic Chinese Medical Benchmark for Evaluating Large Language Models](https://arxiv.org/abs/2612.16947) | CMed-Eval reports 215,152 examples across 15 tasks and 19 datasets. The CME1 task includes 1,997 examples of entity extraction from Chinese medicine leaflets. The study lists 195,153 training, 12,000 validation and 7,999 test items. The full data are absent from the code tree. |
| [LingLanMedBench](https://github.com/TCMAI-BJTU/LingLan) | LingLanMedBench (formerly LingLanMiDian): 25,620 expert-verified items across 13 subtasks and five domains. Each subtask has a 400-item Hard subset selected from its full set. |

## Comparing models and clinicians

| Record and source | What to check |
| --- | --- |
| [Analysis tools for a blinded physician and LLM comparison](https://github.com/orangeshushu/TCM-Evaluation/tree/3838bd9e61039beedeaded56b476e88519e4e80d) · [Inspect file](https://github.com/orangeshushu/TCM-Evaluation/blob/3838bd9e61039beedeaded56b476e88519e4e80d/Figure%20code/heat_map_all_results.py) | The release provides model call templates, aggregate figures and analysis code. Models and physicians responded to 60 selected cases for scoring along nine dimensions. Patient texts, individual answers and expert scoring records are withheld. Figures cannot substitute for the original observations. No repository-wide software licence confirmed. Ask the provider and check underlying materials separately. |
| [Large Language Models Versus Physicians in Traditional Chinese Medicine: A Real-World Clinical Case Evaluation](https://arxiv.org/abs/2609.17544) | From 349 de-identified outpatient cases at 62 hospitals, the authors used 60 cases to compare 16 large language models with 60 practicing traditional Chinese medicine physicians, scored blindly by five senior experts across nine diagnostic and therapeutic dimensions. |
| [TCMClinicalReason-Bench](https://arxiv.org/abs/2610.04215) | TCMClinicalReason-Bench lists 2,000 test inputs. Responses must cover seven reasoning blocks in one language for central scoring. The release includes inference scripts and application forms in two languages. Separate published inputs from undisclosed reference labels. The project specifies noncommercial research use. |
| [TCM-DiagCommit](https://arxiv.org/abs/2610.37243) | TCM-DiagCommit derives 23,842 task records from 1,834 source cases and provides clues in three stages. Compare when the model commits or revises its answer. Split by source case to avoid variant leakage. Check terms for TCM-SD, derived tasks and code separately. |
| [TCM-RobustSDT](https://doi.org/10.6084/m9.figshare.33054974) | TCM-RobustSDT reports four single-visit conditions of 700 each, covering original, reduced, colloquial and conflicting information. A separate longitudinal set has 150 records and 501 visits. Variants are not additional patients. Counting longitudinal records and counting visits answer different questions. |
| [TCM-BEST4SDT](https://doi.org/10.1038/s41597-026-07587-4) | TCM-BEST4SDT combines 300 cases with 100 questions each on knowledge, ethics and safety. The paper, scripts and versioned dataset have separate links. |
| [TCM-BEST4SDT](https://github.com/DYJG-research/TCM-BEST4SDT) · [Figshare v8](https://doi.org/10.6084/m9.figshare.30615956.v8) | The benchmark has 600 examples. Figshare version 8 lists 25 files including data, scripts and illustrations. The deposit is CC BY 4.0 and the code repository lists Apache-2.0. |
| [Effects of questionnaire-based diagnosis and training on inter-rater reliability among practitioners of traditional Chinese medicine](https://doi.org/10.1089/acm.2008.0488) | Ten practitioners received questionnaire-based calibration for temporomandibular joint disorders. The reported inter-rater correlation rose from 0.112 to 0.618, with variation by diagnosis. Correlation is distinct from accuracy. Define how clinicians resolve disagreement and test the rubric on common cases before comparing model judges. |
| [The Optimal Cut-Off Value of Blood Stasis Syndrome Score in BSS Diagnosis in Korea](https://doi.org/10.1155/2017/8049481) | The study included 887 participants and used separate years for modelling and validation. The 2014 set yielded 84.6% sensitivity and 83.1% specificity. Check participating hospitals and reference assessments. A later-year test alone does not establish transfer across languages or countries. |

## From simulated patients to skill stations

| Record and source | What to check |
| --- | --- |
| [Longhua Hospital links simulated interviews to 3D practice](https://xxgk.shutcm.edu.cn/_t89/2025/0926/c1341a169212/page.htm) | Longhua’s first training release connects simulated patient interviews, reasoning exercises and 3D practice in a Chinese surgery course, with feedback for teachers. This launch report does not establish case counts, grading details or comparative learning gains. |
| [Six-station graduation assessment in Anhui](https://jwc.ahtcm.edu.cn/info/1161/5641.htm) | Six stations assessed 1,222 graduates. Three used standardised patients and three did not. Tasks covered reasoning, procedures and herb identification. The cohort spans several majors. The report does not publish item-level results. |
| [Mock residency assessment in Shandong](https://syzx.sdutcm.edu.cn/info/1112/3738.htm) | A mock assessment involved 177 trainees and covered pattern reasoning, physical examination, interpretation of tests, herb identification and procedural skills. The reported attendance cannot be used to compute the pass rate for a qualifying examination. |
| [Clinical communication and procedures in a Taichung OSCE](https://www.cmu.edu.tw/news_detail.php?id=5165) | On 10 July 2022, 14 residents took a clinical skills examination involving standardised patients, interviewing, explanations, communication, acupuncture and traumatology. The article mentions a planned class of 50 interns separately. Do not add them to the observed cohort. |
| [Pu-Wei Hou](https://webap.cmu.edu.tw/TchEportfolio/index_1/gsuresearch) · [Exam report](https://www.cmu.edu.tw/news_detail.php?id=5165) | Pu-Wei Hou teaches at China Medical University in Taichung. His profile lists Chinese traumatology at its hospital and training in physical therapy and Chinese medicine. The university names him as examination director in 2022. His reviews cover knee osteoarthritis and auricular therapy. Graduate supervision and places remain unverified. |
| [Hung-Rong Yen](https://webap.cmu.edu.tw/TchEportfolio/index_1/hungrongyen) · [Exam report](https://www.cmu.edu.tw/news_detail.php?id=5165) | The university profile covers Chinese paediatrics and integrative practice. Research includes immunology, translation and studies of healthcare use based on Taiwan insurance data. The 2022 account lists his guidance at the assessment. This event provides no evidence of specific graduate supervision or current places. |
| [Traditional Chinese medicine in patients with osteoarthritis of the knee](https://doi.org/10.1016/j.jtcme.2015.06.002) | The authors reviewed trials available through August 2013, including 18 randomised trials, and examined pain, physical function and risk of bias separately. Check the search cutoff, intervention groups and evidence grades before comparing outcomes across different scales. |
| [The History, Mechanism, and Clinical Application of Auricular Therapy in Traditional Chinese Medicine](https://doi.org/10.1155/2015/495684) | This review distinguishes approaches including auricular acupuncture, pressure and electrical stimulation, then surveys proposed mechanisms and areas of clinical research. Interventions and study designs vary under the same umbrella term. The authors call for stronger evidence on mechanisms and applications. |

## Teaching, placements and service

| Record and source | What to check |
| --- | --- |
| [A pre- and post-course survey of an elective Chinese medicine curriculum among junior Western medical students in Taiwan](https://doi.org/10.1186/s12906-024-04704-x) | Among 89 junior students completing both surveys, mean knowledge scores rose from 3.82 to 4.05. The change in positive attitudes was not statistically significant. The paired responses describe short-term learning and attitudes. They do not measure performance with patients. |
| [Perception of traditional Chinese medicine (TCM) among Chinese medical and non-medical students taking the all-English-taught TCM course](https://doi.org/10.25259/nmji_21_2023) | A survey at four Chinese universities compared medical and nonmedical students in English-taught TCM courses. Both groups valued cultural context and modern research. The cross-sectional survey records preferences. Assessing the effect of teaching in English would require comparable groups and longitudinal measures. |
| [Experience and Prior-Education in Medical Volunteering among Korean Medicine Students: a survey study](https://doi.org/10.3831/kpi.2025.28.1.24) | Students from three Korean medicine clubs at one university all reported preparation for volunteering. Only 11.5% received formal university training and 67.3% wanted improvements in regular classes. Separate club preparation, university instruction and assessed competence. Satisfaction alone cannot establish readiness. |
| [Investigating the factors affecting the competence of a traditional Chinese medicine practitioner using structural equation model](https://doi.org/10.21037/atm-23-888) | The analysis grouped 21 questionnaire items into professional values, basic medical knowledge, communication, clinical skills and information management. The domains can inform a rubric. Applying it to model outputs requires observable criteria and a new agreement study. |
| [Desired Chinese medicine practitioner capabilities and professional development needs: a survey of registered practitioners in Victoria, Australia](https://doi.org/10.1186/1472-6963-8-27) | A Victorian survey received 228 responses, a 32.5% return rate. Respondents placed particular weight on practical work such as acupuncture and dispensing herbal prescriptions. The findings reflect respondents at the time. They cannot establish current registration requirements or the views of nonrespondents. |
| [Developing, Integrating, and Implementing Evidence-Informed Practice Curricula Throughout a Chinese Medicine Degree Program](https://doi.org/10.1089/acm.2019.0456) | A New York college trained academic and clinical staff before integrating evidence-informed practice into teaching. Formal training reached 91% of faculty and 97% of clinical supervisors. Faculty and clinical supervisors have separate denominators. The report also distinguishes attendance from reaching ten hours of training. |
| [Survey of Chinese Medicine Students to Determine Research and Evidence-Based Medicine Perspectives at Pacific College of Oriental Medicine](https://doi.org/10.1016/j.explore.2016.06.002) | Of 420 master’s students contacted, 176 responded. Students across years valued research, while later cohorts reported less interest in research after graduation and in doctoral study. Differences across cohorts cannot establish individual decline or actual graduate destinations. |
| [The development of a prospective data collection process in a traditional Chinese medicine teaching clinic](https://doi.org/10.1089/acm.2008.0224) | A teaching clinic revised forms, follow-up procedures, staff training and resources for prospective data collection. Use this report for data collection design. It does not supply an open patient-record dataset. |
| [Teaching acupuncture: the Brazilian Medical Residency Programme](https://doi.org/10.1136/acupmed-2012-010184) | A 2012 account describes Brazil’s acupuncture residency, including a two-year, 5,760-hour programme and the history of specialty examinations. Compare the historical structure with other programmes. Verify present requirements separately. |
| [Integration of Doctor of Acupuncture and Oriental Medicine (DAOM) Students in a Trauma Center's Acute Pain Service: In-Person and Remote Training and Patient Care](https://doi.org/10.1089/acu.2021.0041) | A collaboration brought doctoral acupuncture students into a trauma centre and reviewed 323 consecutive patients receiving inpatient acupuncture for pain. The patient count is separate from the learner count. The retrospective design cannot establish training or treatment effects. |

## Following a task to the research team

| Record and source | What to check |
| --- | --- |
| [LingLanMedBench](https://arxiv.org/abs/2602.01779v2) | LingLanMedBench (formerly LingLanMiDian): 25,620 expert-verified items across 13 subtasks and five domains. Each subtask has a 400-item Hard subset selected from its full set. |
| [Xuezhong Zhou](https://faculty.bjtu.edu.cn/8029/) · [Paper](https://arxiv.org/abs/2602.01779v2) | Professor and doctoral supervisor at Beijing Jiaotong University working on TCM informatics, network medicine and real-world data. Follow SymMap and HTINet2 for representation methods, then compare the prescription tasks in TCMLLM-PR and PrescDRL. The profile reports over 40 current students and more than 100 trained across the team. It welcomes backgrounds in computing, AI, mathematics and interdisciplinary medical engineering. Beijing Jiaotong University lists Xuezhong Zhou as professor, doctoral supervisor and head of the AI department. He is last among 20 authors on LingLanMedBench v2. |
| [BianCang](https://arxiv.org/abs/2411.11027) | BianCang offers six releases. Select an instruction checkpoint for dialogue and compare the matching base release for continued training. |
| [Wenpeng Lu](https://nlp.qlu.edu.cn/wenpeng_lu/) · [Paper](https://pubmed.ncbi.nlm.nih.gov/40991600/) | Professor and doctoral supervisor who led BianCang. Corresponding author of the Task 9 overview and a named inventor on a patent combining symptoms with tongue images. His university profile documents student outcomes. The group reports 23 graduates across research areas, of whom 14 entered doctoral programs and nine entered employment. Examples of doctoral destinations include Beijing Institute of Technology, Southeast University and the University of Otago. Qilu University of Technology lists Wenpeng Lu as professor, doctoral supervisor and NLP team lead. He is ninth on the journal byline for BianCang. |

## Database versions and units of observation

| Record and source | What to check |
| --- | --- |
| [In Silico Analysis of Pyeongwi-San Involved in Inflammatory Bowel Disease Treatment Using Network Pharmacology, Molecular Docking, and Molecular Dynamics](https://doi.org/10.3390/biom13091322) | The authors screened TM-MC compounds, combined ChEMBL and disease records and identified 26 candidate targets in an inflammatory bowel disease network. Network and simulation results generate hypotheses. Later TM-MC releases cannot be assumed to reproduce the 2023 input set. |
| [A systems pharmacology approach to investigate the mechanism of Oryeong-san formula for the treatment of hypertension](https://doi.org/10.1016/j.jep.2019.112129) | Starting with TM-MC, the study retained 232 candidate compounds using drug-likeness and oral bioavailability criteria and mapped links to hypertension-related targets. The 232 candidates are computational selections. Record the input snapshot and filters when reproducing the analysis. |
| [Effectiveness of Korean medicine treatments in improving cognitive function and prefrontal cortex activity in older individuals with mild cognitive impairment: retrospective observational study](https://doi.org/10.3389/fneur.2024.1440111) | A retrospective Korean programme tracked cognition and prefrontal activity over six months in 17 completers receiving a combined herbal and acupuncture intervention. The small combined-intervention cohort cannot isolate the contribution of any component. |
| [The Knowledge, Attitudes, and Experiences of Traditional Korean Medicine Doctors in the Spontaneous Reporting of Adverse Drug Events: A Cross-Sectional Survey](https://doi.org/10.3390/healthcare13131620) · [Preprint](https://doi.org/10.20944/preprints202505.2133.v1) | Among 1,021 Korean medicine doctors surveyed, about 5% said they had filed an adverse event report. The study examined reporting barriers. Crossref identifies this manuscript as a preprint of the journal paper. Account for that link when counting studies. |

## Patents covering software, training and interaction

| Record and source | What to check |
| --- | --- |
| [Mobile learning for a flipped course in formula studies](https://patents.google.com/patent/CN107154188A/zh) · CN107154188A | The design combines multimedia preparation, peer discussion and interaction with instructors in a mobile course on formulas. This is a 2017 application publication. Look separately for evaluations of teaching outcomes. Family 59797216 |
| [A TCM diagnostic support system and its construction](https://patents.google.com/patent/CN113140310B/zh) · CN113140310B | The system links symptoms, pattern elements, treatment principles and combinations of herbal properties in stages. The filing was published in 2021 and granted in 2024. The register lists an individual, with no institutional inference from the inventors. Family 76817665 [CN113140310A](https://patents.google.com/patent/CN113140310A/zh) |
| [Interactive three-dimensional meridian display](https://patents.google.com/patent/JP7588425B2/ja) · JP7588425B2 | The design combines three-dimensional anatomy, point information and videos of meridian pathways in an interactive display. One Japanese filing links the 2023 publication and 2024 grant. Display markup around variant characters was removed. Family 85287945 [JP2023031308A](https://patents.google.com/patent/JP2023031308A/ja) |
| [Kampo selection support incorporating taste and smell preferences](https://patents.google.com/patent/JP6857333B2/ja) · JP6857333B2 | After selection based on symptoms or constitution, the system uses taste and odour preferences to explain palatability. The 2020 publication and 2021 grant share a filing. The duplicated display of one inventor is recorded once. Family 71890808 [JP2020119144A](https://patents.google.com/patent/JP2020119144A/ja) |
| [Korean medicine clinical simulation in a virtual environment](https://patents.google.com/patent/KR20250039353A/en) · KR20250039353A | The system supplies practice scenarios for Korean medicine consultation and assessment in a virtual environment. The parent publication in 2024 and divisional publication in 2025 share a priority date but have different application numbers. Family 90884320 [KR20240053366A](https://patents.google.com/patent/KR20240053366A/ko) |

Public records, descriptions and file listings checked on 28 December 2026. No models rerun or restricted exams or cases downloaded.
