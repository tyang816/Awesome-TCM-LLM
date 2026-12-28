# 食药同源与 AI，怎样追查答案依据

[English](#english) · [针刺与脑信号](2026-12-28-acupuncture-brain.md) · [主站](https://tcmlm.cn/)

先看答案是怎么来的。规则可以核对目录，图谱可以定位引文，具体的研究结论还要回到原文。下列材料用于比较研究方法，不提供个人饮食或用药建议。

| 研究问题 | 起点 | 复核方法 |
| --- | --- | --- |
| 格式失误算错答吗？ | [ShiYao-Bench 怎样给食药同源问答打分](https://doi.org/10.5281/zenodo.24750598) | [TCM-Eval 动态可扩展中医评测基准](https://arxiv.org/abs/2511.07148) · 对照规则题与选择题的分母。 |
| 为什么有 102 和 106 两种数字？ | [怎样给古籍里 102 种食药物质的记录分级](https://doi.org/10.5281/zenodo.24750611) | [SCFNT 食药物质参数表（106 项）](https://doi.org/10.57760/sciencedb.01c3d) · 先对齐年代和纳入范围。 |
| 附件里能找到图谱吗？ | [神农膳食 ShenNongDiet 如何检索药膳依据](https://doi.org/10.1186/s13020-026-01505-x) | [ShenNongDiet 论文补充文档](https://doi.org/10.6084/m9.figshare.33346790.v1) · 集合只列一份补充文档。 |
| 模型分数能代替验证吗？ | [从相互作用预测到交叉试验，研究验证了哪一对？](https://doi.org/10.1016/j.phymed.2026.158421) | [聊天模型怎样回答草药和药物能否同用的问题](https://doi.org/10.1016/j.cptl.2026.102842) · 核对验证对象与模型评分单位。 |

## 食药问答，按什么给分

| 来源 | 能查到什么 |
| --- | --- |
| [ShiYao-Bench 怎样给食药同源问答打分](https://doi.org/10.5281/zenodo.24750598) · [版本](https://doi.org/10.5281/zenodo.24616265) | 作者把 300 道题均分为目录核对、禁忌识别和证据判断三组，答案由规则生成。修订稿把输出格式与内容正确性分开计分。 查阅 v2.4 稿件时，先看两种计分口径，再看主表排除了哪些模型。基准分数无法代表诊疗能力。 |
| [问诊智能体下一步应该问什么](https://doi.org/10.5281/zenodo.24750652) · [版本](https://doi.org/10.5281/zenodo.24616364) | 研究以 78 组方证为基础，比较按预期信息增益、随机顺序、常见程度或只保留阳性回答来提问，分析缺失与否定信息的作用。 模型里没有出现的症状与明确否认的症状要分开编码。结果来自模拟问答。 |
| [《伤寒论》方证的区分需要哪些线索](https://doi.org/10.5281/zenodo.24750624) · [版本](https://doi.org/10.5281/zenodo.24616352) | 作者把 78 首方、209 个症状和 74 味药编码成表，用概念分析和聚类比较症状、病程与药物各能区分哪些方证。 主证与或然证的标注会影响结果。论文说明标注一致性复核仍有缺口。 |
| [按原方名查古籍医案，会漏掉多少处方记录](https://doi.org/10.5281/zenodo.24616347) · [版本](https://doi.org/10.5281/zenodo.24616346) | 研究以 4,259 则古籍医案检验经方表的覆盖度。按方名精确匹配，作者报告覆盖率为 6.8%。 同方异名和加减方都会影响结果。这个比例衡量名称匹配，不能解释为开方准确率。 |
| [单人交叉研究中，证候改变会怎样影响估计](https://doi.org/10.5281/zenodo.24750655) · [版本](https://doi.org/10.5281/zenodo.24616369) | 作者在模拟中改变证候状态，比较忽略变化和按状态分层两种估计方法，并检查状态误判等因素的影响。 先看模拟假设、重复次数与误差设置。本研究不能替代真实参与者的试验。 |
| [怎样统计医案中食药物质与脉象的共现](https://doi.org/10.5281/zenodo.24616313) · [版本](https://doi.org/10.5281/zenodo.24616312) | 研究把复合脉象拆成多个词项，再统计与食药物质同时出现的次数。作者报告 102 种物质中有 35 种达到设定的筛选条件。 一则医案能贡献多个脉象词。核对分母时，要区分全部医案和写有脉象的医案。 |
| [食药知识图谱怎样保留出处](https://doi.org/10.5281/zenodo.24616292) · [版本](https://doi.org/10.5281/zenodo.24616291) | 作者报告 FMDH-Graph v2 有 1,267 个节点、2,009 条边，资料来自 28 部医籍的 4,259 则医案、目录和方剂表等。 检查一条边时，区分目录收录、历史共现与作者推导，逐项回查来源。 |

## 目录版本、物质与医案

| 来源 | 能查到什么 |
| --- | --- |
| [怎样给古籍里 102 种食药物质的记录分级](https://doi.org/10.5281/zenodo.24750611) · [版本](https://doi.org/10.5281/zenodo.24616279) | 预印本以 4,259 则医案为基础，按出现次数与集中程度给记录分级，并核对别名和不同语料的影响。 研究采用截至 2023 年的 102 项范围。和 106 项参数表比较前，应先对齐目录年份。 |
| [古代医案与现代论文的证据怎样对照](https://doi.org/10.5281/zenodo.24616321) · [版本](https://doi.org/10.5281/zenodo.24616320) | 预印本以 102 种物质为线索，把 28 部医籍中的 4,259 则医案与现代研究对照，并尝试让多个模型讨论分歧。 先核对文献筛选过程，再检查古今两侧的证据等级是否可比。两边同时出现仍需独立验证。 |
| [比较食药目录时怎样追查原始记录](https://doi.org/10.5281/zenodo.24812608) · [版本](https://doi.org/10.5281/zenodo.24616333) | 作者逐项比较目录记录。修订稿进一步区分能回查原始记录的条目和仅由作者归类的条目，并更正了两处引文。 引用分类结果时保存文件版本、物质形态和证据页。本文仅供研究目录差异。 |
| [同一种食药物质在不同目录里叫什么](https://doi.org/10.5281/zenodo.24616340) · [版本](https://doi.org/10.5281/zenodo.24616339) | 这份论著摘要选取 16 种物质，比较美国、欧盟、加拿大和日本资料中使用的名称、物种与加工形态。 适合查找跨语种名称差异。摘要中的分类需回到各地原始文件逐项核实。 |
| [SCFNT 食药物质参数表（106 项）](https://doi.org/10.57760/sciencedb.01c3d) | 发布者把 106 种物质的寒热、升降、补泻、归经等属性编码成参数，另记润燥、轻重等描述。 登记为 CC BY 4.0，底层来源另核。 先核对字段定义和数值转换方法。参数属于作者的研究框架。 |
| [心律失常相关食药物质文献整理表](https://doi.org/10.57760/sciencedb.nprd.00021) | 登记说明列出文献检索数量调整和药性、药味归属资料。文件需要申请，尚未核实逐项记录。 受限访问，需向数据提供方申请。 登记摘要很短，申请时先确认纳入文献、筛选流程与字段说明。 |

## 膳食推荐能追到哪一步

| 来源 | 能查到什么 |
| --- | --- |
| [神农膳食 ShenNongDiet 如何检索药膳依据](https://doi.org/10.1186/s13020-026-01505-x) | 研究将药膳书籍整理成知识图谱，用图谱推理和语义检索寻找候选依据，同时记录食材搭配限制。 |
| [ShenNongDiet 论文补充文档](https://doi.org/10.6084/m9.figshare.33346790.v1) | 原论文的 Figshare 集合列出一份 Word 附件。研究中的知识图谱、模型程序和整套输入数据能否取得，需要另向作者核实。 登记显示 CC BY + CC0，核对文件与元数据各自的条款。 引用时保留附件版本 DOI 和论文 DOI。集合页与文件页指向同一份附件。 |
| [Yaoshi-RAG（药食同源RAG）](https://doi.org/10.2196/75279) | 基于不确定知识图谱的药食同源膳食推荐RAG，提升LLM个性化与可解释性 |
| [生成式 AI 能怎样辅助传统药物研究](https://doi.org/10.1016/j.phrs.2025.108002) | 综述从文献处理、知识图谱到分子建模，梳理生成式 AI 在民族药研究中的用途，并讨论传统知识的来源和权益。 复用资料前，分别确认原始知识提供者、数据收集方式和模型生成内容的核查办法。 |
| [体检资料能怎样用于中医体质与食养研究](https://doi.org/10.1155/2021/5530717) | 研究利用台湾北部一家医院的体检资料，比较逻辑回归、贝叶斯网络和决策树怎样描述代谢综合征与中医体质的关联。 体检数据分析的是关联。论文提出的膳食应用还需要独立的干预研究检验。 |
| [怎样阅读高血压相关的中医食疗文献](https://doi.org/10.1142/s0192415x16500889) | 这篇叙述性综述向英文读者介绍中医食疗概念及相关中文研究，可以用来追查术语和早期文献。 追查具体结论时，回到被引研究核对设计、样本与对照条件。 |
| [研究如何从多囊卵巢综合征相关中成药里找配伍规律](https://doi.org/10.1097/md.0000000000046633) | 论文整理 2007 至 2024 年的处方资料，识别出 320 种不同药材，再通过频次、组合与聚类分析寻找共同特征。 聚类得到五组候选组合。要复现这些分组，先确认药名合并和共现计数规则。 |

## 药材记录与证候记录怎么数

| 来源 | 能查到什么 |
| --- | --- |
| [TCM Index 中医药专题资料导航](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) · [feaf1fc77](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub/tree/feaf1fc7731a56d5a3bc6b32d668727f0e47a7b9) | 发布者报告总目录有 30,324 个专题。本次可逐项回查其中 16 个。请按具体专题、单位与发布版本引用，跨专题的记录可能重叠。 目录标注 CC BY 4.0，各专题引用资料另查。 新核的两份证候专题和三份药材专题计数单位不同。 |
| [TCM Index · 虚劳与脾相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0007-xulao-spleen-syndrome-herb-n1429-f04281) · [70accbeec](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0007-xulao-spleen-syndrome-herb-n1429-f04281/tree/70accbeec9fcc2f33b8058e1b3bdb4e5c0f355fe) | 发布者整理 1,429 条虚劳涉及脾的证候记录，分别列出症状、方剂、药物和穴位的出现频次。 专题页标注 CC BY 4.0，引用的原始资料另查。 一条证候记录可列多个项目。对照各表的计数单位，不能用记录数代替患者人数。 |
| [TCM Index · 中药与 CYP1A2、口服降糖药](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0003-herbs-affecting-cyp-oral-n1428-a85321) · [5c82b899f](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0003-herbs-affecting-cyp-oral-n1428-a85321/tree/5c82b899f1b468c5835a498a7a066f313ec84e49) | 专题按 CYP1A2 和口服降糖药筛选，汇总 1,428 条药材记录，列出靶点、搭配和加工品等统计表。 专题页标注 CC BY 4.0，引用的原始资料另查。 同一药材可能出现在多个专题。频次仅反映目录里的记录，不能用于估计临床相互作用发生率。 |
| [TCM Index · 中药与 CYP2C9、口服降糖药](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0004-cyp-oral-antidiabetic-interaction-n1427-8a436d) · [d390a0555](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0004-cyp-oral-antidiabetic-interaction-n1427-8a436d/tree/d390a0555bd5966f003c5037a4b22163ace52e9d) | 专题按 CYP2C9 和口服降糖药筛选，汇总 1,427 条药材记录，列出靶点、搭配和加工品等统计表。 专题页标注 CC BY 4.0，引用的原始资料另查。 同一药材可能出现在多个专题。频次仅反映目录里的记录，不能用于估计临床相互作用发生率。 |
| [TCM Index · 中药与 P-gp、口服降糖药](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0005-oral-hypoglycemic-interactions-systems-n1427-e43994) · [c43538d9e](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0005-oral-hypoglycemic-interactions-systems-n1427-e43994/tree/c43538d9e1e59ee7080b4d89d2ae5deaa5c03c1b) | 专题按 P-gp 和口服降糖药筛选，汇总 1,427 条药材记录，列出靶点、搭配和加工品等统计表。 专题页标注 CC BY 4.0，引用的原始资料另查。 同一药材可能出现在多个专题。频次仅反映目录里的记录，不能用于估计临床相互作用发生率。 |
| [TCM Index · 虚劳与肾相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0008-kidney-involved-lao-consumptive-n1427-032d7b) · [056e28db9](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0008-kidney-involved-lao-consumptive-n1427-032d7b/tree/056e28db9a977cdcd5ef219bde8ee07fedb29c6a) | 发布者整理 1,427 条虚劳涉及肾的证候记录，分别列出症状、方剂、药物和穴位的出现频次。 专题页标注 CC BY 4.0，引用的原始资料另查。 一条证候记录可列多个项目。对照各表的计数单位，不能用记录数代替患者人数。 |

## 从文本线索到验证

| 来源 | 能查到什么 |
| --- | --- |
| [从相互作用预测到交叉试验，研究验证了哪一对？](https://doi.org/10.1016/j.phymed.2026.158421) | 研究把药物之间已有的相互作用知识迁移到草药与药物组合，再选取具体组合，开展 18 人交叉试验和体外实验。 论文报告三类任务的微平均 AUROC 为 0.95。交叉试验只检验了其中很小一部分，不能用这一分数判断任意组合。 |
| [聊天模型怎样回答草药和药物能否同用的问题](https://doi.org/10.1016/j.cptl.2026.102842) | 研究把 ChatGPT 4.0 和 Bard PaLM 2 的回答按风险分级，用混淆矩阵与参考资料逐项对照。两种模型都常给出不确定的回答。 查看每类回答中有多少遗漏、误报和不确定项，尤其留意作者如何给模糊回答计分。 |
| [HDI Highlighter 怎样从文献里找出可能的相互作用](https://doi.org/10.1007/s40262-022-01131-4) | 作者用关键词突出论文中涉及草药与药物相互作用的段落，在 120 篇已发表文章上试用这一工具。 被标出的段落便于定位原文。仍要读清研究对象、实验条件和作用方向。 |
| [把化合物和蛋白质放进同一张图，能找到哪些候选靶点](https://doi.org/10.1186/s13020-023-00763-3) | 研究逐步加入化合物之间、蛋白质之间的联系，比较五种算法。作者报告了 32 种草药成分与药物靶点之间的 43 条候选关联。 论文区分了算法预测、分子对接和实验检查。阅读时按每一条关联实际经过的验证环节判断。 |
| [草药与药物相互作用数据库需要保存哪些信息](https://doi.org/10.1124/dmd.121.000420) | 综述比较这类数据库如何查找文献、识别药物名称、提取实验条件和评价结果，说明了自动抽取容易遗漏的环节。 检查数据库能否回到具体文献，是否保留原实验的对象和条件，方便复核同名条目。 |
| [抗血栓相关草药与心血管药物的证据从哪里来](https://doi.org/10.1016/j.phrs.2020.104963) | 综述梳理草药与心血管药物相互作用资料，讨论如何从网络预测共同靶点，再与体外实验等证据对照。 共同靶点只能提供研究线索。读每项结果时先辨认它来自计算、实验还是人体观察。 |
| [研究者如何整理草药补充剂与抗结核治疗的相互作用](https://doi.org/10.1080/03602532.2026.2688186) | 文章按代谢酶和转运蛋白等途径梳理已有研究，比较不同来源的相互作用证据。 检索相同名称时，核对具体制剂和研究环境，避免把不同提取物的结果合并。 |
| [酶实验和网络分析如何研究柯里拉京与西格列汀](https://doi.org/10.1016/j.bcp.2025.116960) | 研究用网络分析筛选候选联系，并在酶抑制实验中比较两种成分单独和合并时的结果。 请对照 CYP3A4 和 CYP2C8 两组实验条件。体外测量无法直接给出人体用药方案。 |
| [预测 UGT1A1 抑制作用时，蛋白结构提供了什么信息](https://doi.org/10.1016/j.isci.2022.105290) | 研究在机器学习模型中引入蛋白质结构与动态信息，用来预测候选化合物对代谢酶 UGT1A1 的抑制作用。 适合对照相互作用研究的建模方法。预测对象是一种酶，不能代替对整味药材的研究。 |
| [中西医结合指南如何处理计算预测的相互作用](https://doi.org/10.1016/j.eujim.2016.11.013) | 方法论文讨论在指南制定中使用文本挖掘和生物信息学的步骤，重点分析怎样处理草药与药物相互作用预测。 阅读时区分作者建议的证据审查流程与正式指南条文。 |

## 怎样区分样品与成分

| 来源 | 能查到什么 |
| --- | --- |
| [怎样用挥发性成分区分黄芪的栽培方式](https://doi.org/10.3390/foods15152624) | 研究比较两种挥发性指纹测量方法，再用随机森林、支持向量机等模型区分不同栽培方式的黄芪样品。 作者提出仍需外部验证。复现时先看产地、批次和种植方式是否能在测试集中分开。 |
| [用可见光和近红外图像识别陈皮霉变](https://doi.org/10.3389/fpls.2026.1883465) | 研究使用 26 个中心波长采集陈皮图像，比较多种算法。改进的 Inception ResNet 在独立测试中的准确率约为 94%。 先核对外部测试样品的来源，再看模型如何区分表面颜色变化与内部变化。 |
| [黄芩的产地和商品规格能从代谢图谱中分开吗](https://doi.org/10.1016/j.talanta.2026.130128) | 研究把黄芩的商品规格和产地作为两个分类问题，结合代谢物筛选、误分类代价和机器学习建立判别模型。 比较两个模型各自使用的特征，并核对不同产地的样品是否覆盖相同规格。 |
| [用生态信息预测唐古特大黄的成分差异](https://doi.org/10.1038/s41538-025-00598-2) | 研究比较随机森林等算法预测总蒽醌含量的表现。随机森林报告的决定系数为 0.56，作者用它进行区域预测。 读分布图时要区分实际取样点和模型估算的区域，并查看未解释的差异。 |
| [研究如何从大规模筛选缩小到栀子成分](https://doi.org/10.3390/molecules28217381) | 作者先对 11,549 个化合物做亲和力预测，再结合栀子成分的吸收研究，记录了 38 种可检出的原型成分。 初筛候选、实际检出的成分和完成活性测定的成分对应不同分母。 |
| [黄芩苷的食品研究和药理研究分别看什么](https://doi.org/10.1007/s00210-025-04523-y) | 综述从不同应用场景梳理黄芩苷的理化性质、制剂研究与应用限制，包括水溶性等问题。 单一成分研究和黄芩整味药材的产地鉴别使用不同的测量单位。 |
| [山楂研究中哪些结果来自提取物，哪些来自单体](https://doi.org/10.3389/fphar.2024.1384189) | 综述梳理山楂提取物和多种单体的肿瘤相关基础研究，按成分和实验途径组织文献。 查阅时保留实验模型、提取方式和研究对象。基础实验不足以判断人体疗效。 |
| [怎样用计算方法筛查骨质疏松相关的药材研究线索](https://doi.org/10.2174/1386207325666220905155923) | 研究结合化学信息学、网络分析和深度学习预测药材成分与靶点的关联，再利用分子对接等方法进一步筛选。 查看哪些关联来自已有数据库，哪些由算法补出，再区分是否经过独立实验。 |

## 中国、日本与韩国的公开专利

| 来源 | 能查到什么 |
| --- | --- |
| [韩国专利怎样用体质和食材资料生成菜单](https://patents.google.com/patent/KR102122763B1/ko) · KR102122763B1 | 韩国授权文本描述如何把体质、食材和健康资料整理成不同的表，再按用户信息选择菜单。 同族 71081885  查看体质类别和食材分类如何编码。专利记录不能证明个体推荐的可靠性。 |
| [把体质调查接入网络配餐的早期方案](https://patents.google.com/patent/KR20040083751A/ko) · KR20040083751A | 这份 2004 年公开的韩国申请介绍如何收集体质和过敏等资料，再把菜单与配送订单联系起来。 同族 37367425  可追踪个性化配餐系统早期的数据流程。未据申请文本判断服务是否上线。 |
| [健康食谱系统中的药膳分享功能](https://patents.google.com/patent/CN114388101A/zh) · CN114388101A | 申请把食谱定制、科普、药膳分享和用户交流放在同一系统中，便于研究早期食疗平台的信息组织。 同族 81197909  区分用户分享的内容和系统生成的结果，另查审核与验证机制。 |
| [日本汉方体质信息怎样与健康状态一起呈现](https://patents.google.com/patent/JP7378224B2/ja) · JP7378224B2 | 日本授权文本描述如何由状态信息得到健康程度和汉方体质信息，随后一并展示。 同族 72985128 [JP2020184121A](https://patents.google.com/patent/JP2020184121A/ja) JP2019086845A 2020 年的公开文本与 2023 年的授权公告对应同一件申请，比较时保留两个版本号。 |
| [先识别体质，再匹配药膳材料的两阶段系统](https://patents.google.com/patent/CN117727426A/zh) · CN117727426A | 申请描述用图像等资料进行体质鉴别，再将鉴别结果输入单独的药膳材料匹配模型。 同族 90201552  分别核对识别环节和匹配环节的评价依据。上游分类错误可能传到后一步。 |
| [中西医结合膳食方案的生成方法与终端](https://patents.google.com/patent/CN111584039A/zh) · CN111584039A | 中南大学湘雅医院申请，公开文本把膳食方案生成分为方法、系统和终端三种实现形式。 同族 72110930  对照同一申请中方法和终端的表述，不能把三种形式算作三项独立成果。 |
| [把体质识别和食材搭配连起来的系统](https://patents.google.com/patent/CN120613103A/zh) · CN120613103A | 公开文本描述采集多种体征信息，使用体质分析、食材属性匹配和图模型生成搭配方案。 同族 96932176  建议逐项核对输入、匹配规则和更新方式。公开文本没有替代独立测试。 |

## 题库与训练数据怎样拿到

| 来源 | 能查到什么 |
| --- | --- |
| [TCM-3CEval 核心知识·经典理解·临床决策三轴评测](https://arxiv.org/abs/2503.07041) | 正式论文列出 450 个项目，涵盖基础知识、经典理解和临床决策。可在 MedBench 查评测入口。获取数据需联系平台团队或通讯作者，处理与计分脚本可另行申请。 处理和计分脚本另行申请，未核实题目再分发许可。 2025 年发布预印本，2026 年正式发表。450 个项目分三类，先核清使用的是哪一版。 |
| [TCM-5CEval 五维中医深度评测](https://arxiv.org/abs/2511.13169) | 从 30 门课程选出 2,260 道题，分为基础知识 270 道、经典理解 628 道、临床决策 534 道、中药与方剂 485 道、非药物疗法 343 道。论文建议向 MedBench 团队或通讯作者申请。 论文说明申请渠道，未核实题库转载许可。 五类题量合计 2,260。按题目汇总会给大类更高权重，应同时保留分项分数。 |
| [tw-tcm](https://huggingface.co/datasets/minyichen/tw-tcm) | 早期资料列有 8,145 条训练样本。此次公开访问返回 401，目前无法确认可用性、内容和许可。 当前无法核实使用许可。 8,145 条来自早期记录，本轮未取得公开清单，不能与另外两套考题直接合并。 |
| [CMed-Eval 中文医学综合评测](https://arxiv.org/abs/2612.16947) | 中文综合医学评测，含 15 类任务、19 个子数据集。项目列出评测代码，题目涉及知识抽取、临床知识运用与医学伦理。未核实完整题库的获取条件。 项目标注 Apache-2.0，原始试题许可另查。 15 类任务和 19 个子数据集使用不同计数单位。先核对任务与题库的对应关系。 |
| [TCM-Eval 动态可扩展中医评测基准](https://arxiv.org/abs/2511.07148) | 第二版论文列出 6,099 道选择题，表 4 按年份和人工命题分组。复核时可比较各组，特别留意新增考题的表现。项目页提供榜单，未核实整套题目下载。与 WISE 2025 同名研究分开著录。 可读项目说明，试题再分发许可待核。 第二版论文区分年代与命题来源。对照榜单时先确认是否使用同一批题。 |
| [中医药中英术语数据集](https://doi.org/10.11922/csdata.2021.0009.zh) | 发布者将教材出版方、WHO 西太区和世界中联的译名进行整理，16,189 条记录合并为 8,975 个术语，分 56 类。数据第 2 版列四位创建者，论文列六位作者。 数据登记标注 CC BY 4.0，术语原始来源另核。 8,975 是合并后的术语数，16,189 是合并前记录数。数据版本 DOI 和论文 DOI 分开引用。 |
| [MedDialog 中英医疗对话](https://aclanthology.org/2020.emnlp-main.743/) | 中文医患对话研究，项目介绍约 110 万次对话。原仓库本轮返回 404，补列 EMNLP 论文和另一份项目说明。原平台保留数据权利，完整数据的访问条件待确认。 原平台保留对话资料权利，使用前需另行核实。 旧仓库复查返回 404。替代说明可帮助了解任务，不能证明原始对话已重新开放。 |
| [白泽中医药问答语料库 V1–V3](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) | 白泽第三版语料卡报告 157,438 组中医问答，分两份 JSON 提供。内容涉及方剂、诊断、针灸与经典医籍等领域。 三版数据卡均标注 Apache-2.0，来源资料另核。 逐一核对了 V1、V2、V3 的版本号。157,438 组是第三版自报数，不能将三版相加。 |

2026 年 12 月 28 日核对。Zenodo 的食药研究为作者存档，按版本归并。专利状态请以主管机构登记簿为准。

# English

## How to trace evidence in food and medicine AI

[Acupuncture and brain signals](2026-12-28-acupuncture-brain.md#english) · [TCMLM](https://tcmlm.cn/en/)

Start with how the answer was produced. Rules check catalogue membership, graphs trace citations and studies test specific hypotheses. This is a research guide only.

| Research question | Start with | Cross-check |
| --- | --- | --- |
| Do format errors count? | [ShiYao-Bench v2 and rule-based scoring](https://doi.org/10.5281/zenodo.24750598) | [TCM-Eval](https://arxiv.org/abs/2511.07148) · Compare the denominators for rules and exam items. |
| Why 102 and 106? | [Grading historical records for 102 food–medicine substances](https://doi.org/10.5281/zenodo.24750611) | [SCFNT Full-Parameter Dataset of 106 Food-Medicine Substances (4+1 Architecture)](https://doi.org/10.57760/sciencedb.01c3d) · Check cohort years and eligibility. |
| Is the graph available? | [ShenNongDiet: a medicine diet recommendation system based on graph-semantic hybrid retrieval and evidence constraint generation](https://doi.org/10.1186/s13020-026-01505-x) | [Additional file 1 of ShenNongDiet: a medicine diet recommendation system based on graph-semantic hybrid retrieval and evidence constraint generation](https://doi.org/10.6084/m9.figshare.33346790.v1) · The collection lists a single document. |
| What was tested? | [Metapath-guided transfer learning with clinical validation for identifying herb-drug interactions](https://doi.org/10.1016/j.phymed.2026.158421) | ["Artificial natural intelligence"? Testing the ability of generative AI platforms to provide accurate medical advice about drug-herb interactions in a natural medicines course](https://doi.org/10.1016/j.cptl.2026.102842) · Compare the tested combinations with scoring units. |

## Scoring food–medicine answers

| Source | What to check |
| --- | --- |
| [ShiYao-Bench v2 and rule-based scoring](https://doi.org/10.5281/zenodo.24750598) · [Releases](https://doi.org/10.5281/zenodo.24616265) | The benchmark splits 300 rule-generated items equally between catalogue checks, contraindication labels and evidence thresholds. The revision separates output format from content. Read both scoring rules in manuscript v2.4 and check which model families were left out of the main ranking. Scores do not establish clinical competence. |
| [Choosing the next question in a simulated interview](https://doi.org/10.5281/zenodo.24750652) · [Releases](https://doi.org/10.5281/zenodo.24616364) | Across 78 formula–pattern units the authors compare expected information gain, random and frequency orders and a positive-only policy. Distinguish an unobserved symptom from an explicit negative. Results come from simulated interviews. |
| [Separating formula patterns in the Shanghan Lun](https://doi.org/10.5281/zenodo.24750624) · [Releases](https://doi.org/10.5281/zenodo.24616352) | The preprint encodes 78 formulas, 209 symptoms and 74 herbs and compares symptom, time and ingredient features through concept analysis and clustering. Results depend on core and optional symptom annotations. Agreement checks were incomplete. |
| [Exact formula names and coverage of historical prescriptions](https://doi.org/10.5281/zenodo.24616347) · [Releases](https://doi.org/10.5281/zenodo.24616346) | The authors report 6.8% coverage when exact formula names from a registry are matched against 4,259 historical cases. Aliases and modified formulas affect the estimate. It measures name matching, not prescribing accuracy. |
| [State changes in single-participant crossover simulations](https://doi.org/10.5281/zenodo.24750655) · [Releases](https://doi.org/10.5281/zenodo.24616369) | Simulations compare a constant-effect estimator with one stratified by changing syndrome state, including sensitivity to misclassification. Inspect assumptions, repetitions and error settings. The simulations do not replace a participant trial. |
| [Counting pulse descriptors in historical food–medicine records](https://doi.org/10.5281/zenodo.24616313) · [Releases](https://doi.org/10.5281/zenodo.24616312) | Composite pulse descriptions are split into terms. The authors report that 35 of 102 substances met their co-occurrence filter. A case can contribute multiple pulse terms. Distinguish all cases from cases with a recorded pulse. |
| [Tracing the sources of a food–medicine knowledge graph](https://doi.org/10.5281/zenodo.24616292) · [Releases](https://doi.org/10.5281/zenodo.24616291) | The authors report 1,267 nodes and 2,009 edges in FMDH-Graph v2, drawing on 4,259 cases from 28 books, catalogues and formula registries. For each edge, distinguish catalogue membership, historical co-occurrence and inference before following the provenance. |

## Catalogue versions, substances and cases

| Source | What to check |
| --- | --- |
| [Grading historical records for 102 food–medicine substances](https://doi.org/10.5281/zenodo.24750611) · [Releases](https://doi.org/10.5281/zenodo.24616279) | The authors grade records from 4,259 historical cases using frequency and concentration, with checks for aliases and corpus effects. This study uses a 102-item cohort through 2023. Align years before comparing it with a 106-item parameter table. |
| [Comparing classical case records and modern evidence](https://doi.org/10.5281/zenodo.24616321) · [Releases](https://doi.org/10.5281/zenodo.24616320) | This preprint compares 4,259 cases from 28 books with modern studies across 102 substances and explores multi-model deliberation. Check screening and grade definitions on both sides. Agreement across sources still needs independent validation. |
| [Tracing source records behind food and medicine catalogue comparisons](https://doi.org/10.5281/zenodo.24812608) · [Releases](https://doi.org/10.5281/zenodo.24616333) | The revision distinguishes classifications backed by traceable source records from the authors’ own classification and corrects two citations. Record revision, substance form and source document. The study is a catalogue comparison, not regulatory guidance. |
| [Matching names and material forms across four regional catalogues](https://doi.org/10.5281/zenodo.24616340) · [Releases](https://doi.org/10.5281/zenodo.24616339) | This research abstract compares the names, species and forms of 16 substances in records from the US, EU, Canada and Japan. Use it for multilingual terminology leads and verify each classification in the source records. |
| [SCFNT Full-Parameter Dataset of 106 Food-Medicine Substances (4+1 Architecture)](https://doi.org/10.57760/sciencedb.01c3d) | This deposit encodes 106 substances by temperature, direction, supplementation and channel entry, with additional descriptors. CC BY 4.0 in the deposit. Check underlying sources. Review field definitions and conversions. The values reflect the authors’ research framework. |
| [Original data on the application of medicinal and dietary homology herbs in the treatment of arrhythmia](https://doi.org/10.57760/sciencedb.nprd.00021) | The record describes literature search count adjustments and classification by medicinal properties and flavour. Files require permission. Restricted access. Consult the depositor before reuse. The description is brief. Confirm included publications, screening steps and column definitions. |

## Tracing dietary recommendations

| Source | What to check |
| --- | --- |
| [ShenNongDiet: a medicine diet recommendation system based on graph-semantic hybrid retrieval and evidence constraint generation](https://doi.org/10.1186/s13020-026-01505-x) | ShenNongDiet uses graph reasoning and semantic search to retrieve dietary references and flag ingredient constraints. |
| [Additional file 1 of ShenNongDiet: a medicine diet recommendation system based on graph-semantic hybrid retrieval and evidence constraint generation](https://doi.org/10.6084/m9.figshare.33346790.v1) | The paper’s Figshare collection lists one Word supplement. Availability of the full graph, software and input data requires separate confirmation. Figshare lists CC BY + CC0. Check file and metadata terms separately. Keep both article and version DOIs. The collection and file pages refer to the same supplement. |
| [Yaoshi-RAG](https://doi.org/10.2196/75279) | Uncertain-KG RAG for medicine–food homology dietary recommendation with personalization and explainability. |
| [Reimagining ethnopharmacology with generative AI: Towards inclusive, ethical, and data-driven traditional medicine](https://doi.org/10.1016/j.phrs.2025.108002) | The review covers language processing, knowledge graphs and molecular modelling in ethnopharmacology, alongside questions about the origins and stewardship of traditional knowledge. Identify knowledge holders, data collection methods and verification procedures for generated claims. |
| [Application of Artificial Intelligence in the Establishment of an Association Model between Metabolic Syndrome, TCM Constitution, and the Guidance of Medicated Diet Care](https://doi.org/10.1155/2021/5530717) | The authors used check-up records from a hospital in northern Taiwan to study constitution and metabolic syndrome with logistic regression, Bayesian networks and decision trees. The analysis concerns associations in health records. Dietary applications require separate intervention studies. |
| [Traditional Chinese Medicine, Food Therapy, and Hypertension Control: A Narrative Review of Chinese Literature](https://doi.org/10.1142/s0192415x16500889) | This narrative review introduces Chinese food therapy concepts and Chinese-language hypertension literature to English readers. Return to each original study to verify its design, sample and comparator. |
| [Formulation principles and mechanisms of TCM patent prescriptions for PCOS: A data mining study from CNIPA](https://doi.org/10.1097/md.0000000000046633) | The authors identified 320 herbs in formula records from 2007 to 2024 and analysed frequencies, combinations and clusters. Five candidate clusters were reported. Reproduction depends on name normalisation and co-occurrence counting. |

## Counting herbs and syndrome entries

| Source | What to check |
| --- | --- |
| [TCM Index multilingual topic directory](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) · [feaf1fc77](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub/tree/feaf1fc7731a56d5a3bc6b32d668727f0e47a7b9) | The publisher reports 30,324 topics. Sixteen have individually checked entries here. Cite the topic, unit and release. Records may overlap across topics. cc-by-4.0 The two new syndrome collections and three herb topics count different units. |
| [TCM Index · Xu Lao patterns involving the spleen](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0007-xulao-spleen-syndrome-herb-n1429-f04281) · [70accbeec](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0007-xulao-spleen-syndrome-herb-n1429-f04281/tree/70accbeec9fcc2f33b8058e1b3bdb4e5c0f355fe) | The publisher summarises 1,429 Xu Lao syndrome entries involving the spleen, with frequencies for symptoms, formulas, herbs and points. The topic repository lists CC BY 4.0. This does not establish permission to reuse underlying papers or third-party materials. Multiple terms can occur in a record. Check table denominators before comparing counts. Entries are not patient counts. |
| [TCM Index · CYP1A2 and oral antidiabetic drugs](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0003-herbs-affecting-cyp-oral-n1428-a85321) · [5c82b899f](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0003-herbs-affecting-cyp-oral-n1428-a85321/tree/5c82b899f1b468c5835a498a7a066f313ec84e49) | This topic uses CYP1A2 and oral antidiabetic drugs as filters for 1,428 herb entries. Tables cover targets, combinations and processed products. The topic repository lists CC BY 4.0. This does not establish permission to reuse underlying papers or third-party materials. The same herb can occur under several filters. Catalogue counts do not estimate clinical interaction rates. |
| [TCM Index · CYP2C9 and oral antidiabetic drugs](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0004-cyp-oral-antidiabetic-interaction-n1427-8a436d) · [d390a0555](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0004-cyp-oral-antidiabetic-interaction-n1427-8a436d/tree/d390a0555bd5966f003c5037a4b22163ace52e9d) | This topic uses CYP2C9 and oral antidiabetic drugs as filters for 1,427 herb entries. Tables cover targets, combinations and processed products. The topic repository lists CC BY 4.0. This does not establish permission to reuse underlying papers or third-party materials. The same herb can occur under several filters. Catalogue counts do not estimate clinical interaction rates. |
| [TCM Index · P-gp and oral antidiabetic drugs](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0005-oral-hypoglycemic-interactions-systems-n1427-e43994) · [c43538d9e](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0005-oral-hypoglycemic-interactions-systems-n1427-e43994/tree/c43538d9e1e59ee7080b4d89d2ae5deaa5c03c1b) | This topic uses P-gp and oral antidiabetic drugs as filters for 1,427 herb entries. Tables cover targets, combinations and processed products. The topic repository lists CC BY 4.0. This does not establish permission to reuse underlying papers or third-party materials. The same herb can occur under several filters. Catalogue counts do not estimate clinical interaction rates. |
| [TCM Index · Xu Lao patterns involving the kidney](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0008-kidney-involved-lao-consumptive-n1427-032d7b) · [056e28db9](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0008-kidney-involved-lao-consumptive-n1427-032d7b/tree/056e28db9a977cdcd5ef219bde8ee07fedb29c6a) | The publisher summarises 1,427 Xu Lao syndrome entries involving the kidney, with frequencies for symptoms, formulas, herbs and points. The topic repository lists CC BY 4.0. This does not establish permission to reuse underlying papers or third-party materials. Multiple terms can occur in a record. Check table denominators before comparing counts. Entries are not patient counts. |

## From text to validation

| Source | What to check |
| --- | --- |
| [Metapath-guided transfer learning with clinical validation for identifying herb-drug interactions](https://doi.org/10.1016/j.phymed.2026.158421) | The study transferred drug interaction knowledge to herbal combinations and tested selected predictions in an 18-person crossover trial and laboratory assays. The micro-average AUROC of 0.95 covers three prediction classes. The trial examined only a small subset of the combinations. |
| ["Artificial natural intelligence"? Testing the ability of generative AI platforms to provide accurate medical advice about drug-herb interactions in a natural medicines course](https://doi.org/10.1016/j.cptl.2026.102842) | Researchers compared ChatGPT 4.0 and Bard PaLM 2 with reference sources using risk categories and confusion matrices. Both often returned tentative answers. Read errors by risk category and check how the study scored ambiguous answers. |
| [HDI Highlighter, The First Intelligent Tool to Screen the Literature on Herb-Drug Interactions](https://doi.org/10.1007/s40262-022-01131-4) | HDI Highlighter uses keywords to flag herb–drug interaction passages. The authors tried it on 120 published articles. Use highlights to locate passages, then read the population, experimental setting and direction of the interaction. |
| [Expanding potential targets of herbal chemicals by node2vec based on herb-drug interactions](https://doi.org/10.1186/s13020-023-00763-3) | The authors added chemical and protein links in stages, compared five algorithms and reported 43 predicted links involving 32 herbal compounds. Trace which links were predicted, examined by docking or taken to an experiment. |
| [Overview of Current Herb-Drug Interaction Databases](https://doi.org/10.1124/dmd.121.000420) | This review compares literature search, entity recognition, extraction of experimental conditions and appraisal of interaction evidence. Check for source citations and the original experimental setting when resolving entries with similar names. |
| [Interactions of antithrombotic herbal medicines with Western cardiovascular drugs](https://doi.org/10.1016/j.phrs.2020.104963) | The review follows evidence on antithrombotic herbs and cardiovascular medicines from network predictions of shared targets to laboratory studies. A shared target offers a lead. Separate computational, experimental and human observations. |
| [Herbal supplements and anti-tuberculosis therapy: unlocking hidden interactions for better multidrug-resistant tuberculosis management](https://doi.org/10.1080/03602532.2026.2688186) | The review organises interaction studies on herbal supplements and tuberculosis treatment by metabolic enzymes, transport proteins and other pathways. Check the preparation and study context before pooling findings for extracts with similar names. |
| [Integrative CYP450 and network pharmacology approach for the assessment of Corilagin's influence on Sitagliptin pharmacokinetics](https://doi.org/10.1016/j.bcp.2025.116960) | This study coupled network analysis with enzyme inhibition assays comparing corilagin and sitagliptin separately and together. Compare the CYP3A4 and CYP2C8 assay conditions. Laboratory measurements alone cannot establish a human regimen. |
| [Machine learning and structure-based modeling for the prediction of UDP-glucuronosyltransferase inhibition](https://doi.org/10.1016/j.isci.2022.105290) | The authors incorporated protein structure and dynamics into machine learning for predicting UGT1A1 inhibition by candidate compounds. Compare the modelling approach with interaction studies. Its endpoint is a single enzyme, with no direct inference for whole herbs. |
| [Developing clinical practice guidelines for the integration of Chinese medicine and biomedicine: A new process](https://doi.org/10.1016/j.eujim.2016.11.013) | This methods paper discusses text mining and bioinformatics during guideline development, with attention to predicted herb–drug interactions. Distinguish the authors’ proposed review process from recommendations in an issued guideline. |

## Plant samples and compound-level studies

| Source | What to check |
| --- | --- |
| [Volatile Fingerprinting and Interpretable Machine Learning for Quality Differentiation of Astragali Radix from Different Cultivation Patterns](https://doi.org/10.3390/foods15152624) | The study compared two volatile fingerprinting methods and used models including random forests and support vector machines to distinguish cultivation patterns of Astragali Radix. Independent validation remains open. Check how origin, batch and growing method are separated in the test data. |
| [Mould deterioration monitoring of Citri Reticulatae Pericarpium using Vis/NIR imaging and an improved Inception ResNet](https://doi.org/10.3389/fpls.2026.1883465) | A 26-wavelength imaging system recorded citrus peel samples. The modified Inception ResNet reached about 94% accuracy in an independent test. Check external sample origins and the distinction between surface colour changes and internal deterioration. |
| [Metabolomics coupled with machine learning highlights metabolite profile differences of Scutellaria baicalensis Georgi from different specifications and geographical origins](https://doi.org/10.1016/j.talanta.2026.130128) | The authors modelled grade and origin of Scutellaria baicalensis separately with metabolite selection, cost-sensitive methods and machine learning. Compare the features in the two models and check whether grades overlap across regions. |
| [Assessing the ecological quality of Rheum tanguticum based on machine learning models and cultivation verification](https://doi.org/10.1038/s41538-025-00598-2) | The study compared models for total anthraquinone content in Rheum tanguticum. Random forest had a reported R² of 0.56 and was used for regional predictions. Distinguish sampling sites from modelled areas and consider the unexplained variation. |
| [Integration of Deep Learning and Sequential Metabolism to Rapidly Screen Dipeptidyl Peptidase (DPP)-IV Inhibitors from Gardenia jasminoides Ellis ](https://doi.org/10.3390/molecules28217381) | The study began with affinity prediction for 11,549 compounds and integrated absorption experiments that identified 38 intact constituents from Gardenia jasminoides. Keep the screened candidates, detected compounds and experimentally assayed compounds separate. |
| [Baicalin: bridging traditional medicine and modern science in food and functional applications](https://doi.org/10.1007/s00210-025-04523-y) | The review examines baicalin across food and pharmacology research, including solubility and formulation limitations. Single-compound research and whole-root authentication use different measurements. |
| [Hawthorn with "homology of medicine and food": a review of anticancer effects and mechanisms](https://doi.org/10.3389/fphar.2024.1384189) | The review organises preclinical cancer research on hawthorn extracts and individual compounds by substance and experimental pathway. Keep the model, extraction method and material in view. Preclinical studies alone cannot establish patient outcomes. |
| [Exploring Anti-osteoporosis Medicinal Herbs using Cheminformatics and Deep Learning Approaches](https://doi.org/10.2174/1386207325666220905155923) | The study combines cheminformatics, networks and deep learning to prioritise compound–target associations for further computational checks. Separate database links from inferred ones and check which predictions have independent experimental support. |

## Chinese, Japanese and Korean patent publications

| Source | What to check |
| --- | --- |
| [Food suggestions using constitution and ingredient records](https://patents.google.com/patent/KR102122763B1/ko) · KR102122763B1 | The Korean grant describes separate tables for constitution, ingredients and health information used to select menus. Family 71081885  Inspect how constitution and ingredient categories are encoded. The grant does not validate individual recommendations. |
| [Early online catering with constitution profiles](https://patents.google.com/patent/KR20040083751A/ko) · KR20040083751A | This Korean application published in 2004 links constitution and allergy records with menus and delivery orders. Family 37367425  This is an early workflow for personalised catering. Service deployment remains unverified. |
| [Sharing medicinal recipes in a meal planning system](https://patents.google.com/patent/CN114388101A/zh) · CN114388101A | The filing groups menu customisation, educational material, medicinal recipes and community discussion in one system. Family 81197909  Distinguish user contributions from generated results and check moderation separately. |
| [Displaying Kampo constitution alongside health status](https://patents.google.com/patent/JP7378224B2/ja) · JP7378224B2 | The Japanese grant derives a health measure and Kampo constitution information from status inputs and displays them together. Family 72985128 [JP2020184121A](https://patents.google.com/patent/JP2020184121A/ja) JP2019086845A The 2020 application publication and 2023 grant share a filing number. Keep both publication identifiers. |
| [Two-stage constitution classification and ingredient matching](https://patents.google.com/patent/CN117727426A/zh) · CN117727426A | The application describes a classifier using images and other inputs, followed by a separate model to match medicinal food ingredients. Family 90201552  Evaluate each stage separately and check how classification errors affect matching. |
| [Generating meal plans that integrate Chinese and Western medicine](https://patents.google.com/patent/CN111584039A/zh) · CN111584039A | Xiangya Hospital’s application describes a method, system and terminal for meal planning across the two medical traditions. Family 72110930  The method and terminal belong to a single application. Count them together. |
| [Combining constitution analysis with ingredient matching](https://patents.google.com/patent/CN120613103A/zh) · CN120613103A | The filing describes collecting multiple signs, analysing constitution and using ingredient properties and a graph model to propose combinations. Family 96932176  Check inputs, matching rules and updates separately. Independent testing is still needed. |

## Access to benchmarks and training data

| Source | What to check |
| --- | --- |
| [TCM-3CEval](https://arxiv.org/abs/2503.07041) | The published benchmark contains 450 items on knowledge, classical texts and clinical decisions. Contact MedBench or the corresponding author for access. Processing and scoring scripts are available on reasonable request. The paper directs data requests to MedBench or the corresponding author. Processing and scoring scripts are available on reasonable request. No blanket redistribution licence confirmed. A 2025 preprint preceded the 2026 journal article. Check the version of the 450-item assessment. |
| [TCM-5CEval](https://arxiv.org/abs/2511.13169) | Table 1 lists 2,260 questions from 30 courses across five domains. Contact MedBench or the corresponding author for access. The preprint directs access requests to MedBench or a corresponding author. No licence for bulk reuse of the question bank was verified. The five counts sum to 2,260. Pooled scoring weights larger categories more heavily. Keep category scores. |
| [tw-tcm](https://huggingface.co/datasets/minyichen/tw-tcm) | Earlier descriptions report 8,145 training examples. The public metadata request now returns HTTP 401. Current contents and access remain unverified. The public metadata request returned HTTP 401. Current licensing and file availability could not be verified. The historical figure of 8,145 could not be reconfirmed. Keep it separate from the two accessible exam collections. |
| [CMed-Eval: A Systematic Chinese Medical Benchmark for Evaluating Large Language Models](https://arxiv.org/abs/2612.16947) | The Chinese medical benchmark spans 15 task types and 19 subsets. Its repository lists code covering extraction, applied knowledge and medical ethics. Access to the complete question bank was not verified. The repository declares Apache-2.0. Check the terms for each underlying dataset independently. The 15 tasks and 19 component datasets are different units. Map tasks to datasets before comparing scores. |
| [TCM-Eval](https://arxiv.org/abs/2511.07148) | Version 2 of the preprint lists 6,099 multiple-choice questions. Compare yearly subsets and hand-crafted items in Table 4. The leaderboard is public. Bulk access to questions is unverified. The similarly named WISE 2025 work has a separate record. The publisher portal and paper are linked. The terms for redistribution of the underlying examination questions were not verified. The second version distinguishes years and question sources. Check the item set before using leaderboard results. |
| [Chinese–English terminology in traditional Chinese medicine](https://doi.org/10.11922/csdata.2021.0009.zh) | The team consolidated 16,189 records from a publisher, WHO Western Pacific and WFCMS into 8,975 terms in 56 categories. Version 2 has four listed creators. The paper lists six authors. ScienceDB registration lists CC BY 4.0. Check the underlying terminology sources separately. The 8,975 terms derive from 16,189 entries. Cite the data release and article separately. |
| [MedDialog](https://aclanthology.org/2020.emnlp-main.743/) | The project describes around 1.1 million Chinese conversations. The previous repository returned 404 during review. Consult the EMNLP paper and alternate project notes. Access and upstream permissions need checking. The project credits haodf.com for Chinese dialogues. Verify permissions separately. The earlier repository returned 404. The alternative notes do not establish renewed access to the dialogues. |
| [Baize TCM question–answer corpus V1–V3](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) | The Baize V3 card reports 157,438 TCM question–answer pairs in two JSON files spanning formulas, diagnosis, acupuncture and classical texts. The three dataset cards list Apache-2.0. Verify upstream licences and overlap independently. All three revisions were checked. The 157,438 pairs refer to V3. The releases may overlap. |

Checked 28 December 2026. Author deposits are grouped by version family. Consult the issuing register for current patent status.
