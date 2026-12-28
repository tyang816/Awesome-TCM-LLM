# 中药推荐模型都选出五味药，分数能直接比吗？

[English](#english) · [中药数据库](2026-12-28-herbal-databases.md) · [主站](https://tcmlm.cn/)

先做一次纸上核算。假设参考集合有 8 个编号，模型选出 5 个，命中 3 个。前五名的精确率为 3/5，召回率为 3/8，F1 为 6/13。三者衡量的方面不同。再检查各病例单独打分后求平均，和汇总所有命中再算分，得出的结果是否一致。

课程项目使用 805 个候选项。读者复核时需要保留候选列表、训练和测试分组、评分规则、外部信息四项。下面的比较只讨论研究记录和程序，不提供用药建议。

| 我想核对 | 先查 | 再查 |
| --- | --- | --- |
| 模型见过相同的病例吗？ | [中医处方推荐评测的分组与数据泄漏核查](https://doi.org/10.5281/zenodo.20625612) | [DA-TCMPO 如何用生成样本优化处方预测](https://doi.org/10.1111/bph.70319) · 同一原始样本和衍生样本放在一起。 |
| 额外用了说明书吗？ | [HerbConsensus 怎样处理罕见症状组合](https://github.com/poppyyan1028/HerbConsensus/tree/ead4b0c4c4edaf7c72c88c1c3002f2a3062e18d0) | [北京交通大学推荐系统课程的中药实验](https://github.com/LiyiFeng-Pro/herb-recommendation/tree/b7778579531ef20e65d72ba3d9f7839845651ce1) · 区分说明书和课程名称向量。 |
| 复现时从哪段代码开始？ | [TCMPR 子网术语映射处方推荐](https://doi.org/10.1155/2022/4845726) | [TCMPR 症状术语映射与处方推荐代码](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) · 先对照症状映射。 |
| 如何追到原团队？ | [HPR-GTCL 如何结合症状语义与图结构推荐中药](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) | [陈兴](https://science.jiangnan.edu.cn/info/1017/8499.htm) · 看论文署名和合作报道。 |
| 申请和授权会重复计数吗？ | [中医智能处方系统如何合并复方和单味药](https://patents.google.com/patent/TW202211249A/en) | [黄升腾](https://www.cmu.edu.tw/news_detail.php?id=5387) · 同一申请号只列一条。 |

**复现前请注意**　程序链接固定到核过的提交。部分项目依赖课程资料或外部权重。这里只核对版本和说明，没有运行训练或重算榜单。

## 从症状到候选药材

| 来源 | 读者可以核对什么 |
| --- | --- |
| [HPR-GTCL 如何结合症状语义与图结构推荐中药](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) | 团队先让语言模型学习中医症状的表达，再用图模型和对比学习连接症状与药材。论文报告了两套数据上的表现，并从分子层面分析结果。 比较两套数据时要逐一核实候选药材集合、每次取几味药以及评分分母。 |
| [TCMPR 子网术语映射处方推荐](https://doi.org/10.1155/2022/4845726) | 草药-症状知识图谱（1.8 万实体 / 10 万关系）+ 子网术语映射，用 CNN 做处方推荐 |
| [SMGCN](https://arxiv.org/abs/2002.08575) | SMGCN 通过症状与药物的连接、症状共现和药物共现三种关系学习证候表示。已补 ICDE 2020 论文和作者提供的 Set2Set 入口。 |
| [PresRecST](https://doi.org/10.1093/jamia/ocae066) | 按「辨证—立法—荐药」递进推荐中药处方（JAMIA 2024）；配套公开 TCM-Lung 编码子集与 TCM-PD 复现表，代码在 GitHub |
| [TCMLLM-PR: evaluation of large language models for prescription recommendation in traditional Chinese medicine](https://doi.org/10.1016/j.dcmed.2025.01.007) | TCMLLM-PR 用 P-Tuning v2 微调 ChatGLM-6B。论文比较了八类来源的 68,654 条样本，分别报告同来源测试和跨来源迁移结果。示例限研究使用。 |
| [灵丹-V2 (Lingdan-V2)](https://github.com/TCMAI-BJTU/Lingdan-V2) | 基于 Qwen3。4B、8B 和 14B 均有基础版和监督微调版。另列出 4B、8B 的推理权重，14B 推理版保留原项目的 ModelScope 入口。 |
| [灵丹](https://huggingface.co/TCMLLM/Lingdan-13B-Base) | 原团队的灵丹 13B 底座和处方版各有 3 个权重分片。第三方另外提供 12 个底座 GGUF 文件和 11 个处方版 GGUF 文件。 |
| [怎样把中医辨证任务分配到本地与云端](https://doi.org/10.1109/tcbb.2019.2914447) | 作者提出由本地设备和云端共同处理资料的框架，并用高血压和感冒的辨证任务比较几种模型。 对照模型时先核实每个环节能看到哪些信息。 |
| [RTGN 如何从中医病历中找相似患者](https://doi.org/10.1109/jbhi.2024.3510884) | 研究把广安门医院 719 名患者的多维资料整理成图，考察症状表述不一致时如何衡量患者之间的相似度。 按患者区分训练和测试，避免把同一个人的两次就诊当成独立样本。 |
| [TCMFP 如何给候选方剂排序](https://doi.org/10.1093/bib/bbad102) | 作者结合网络靶点、药材评分和遗传算法，对候选组合进行筛选，并用功能相似性等信息核查评分。 先查药材评分用的知识来源，再看验证时是否重复使用了这些信息。 |
| [TCMBERT 怎样利用中医书籍和少量病历](https://doi.org/10.1016/j.artmed.2021.102232) | 作者先在中医书籍上训练模型，再用数量有限的病历学习从症状到处方的对应关系。 分别报告书籍和病历的出处，并检查两部分是否收录了相同医案。 |
| [DA-TCMPO 如何用生成样本优化处方预测](https://doi.org/10.1111/bph.70319) | 作者建立疾病与中药处方数据集，使用扩散模型扩充样本，并设计去噪环节减少生成误差。 核对原始记录和衍生样本是否被分到同一组。 |
| [如何用通路特征生成候选方剂](https://doi.org/10.1093/bib/bbaf403) | 研究从转录组和基因集富集结果建立药材与通路的联系，再用多层感知机筛选候选。 保留通路数据库版本和筛选阈值。 |

## 图模型与偏好学习的实现

| 来源 | 读者可以核对什么 |
| --- | --- |
| [药材、成分和靶点如何参与处方评分](https://github.com/LingQiong-AI-Lab/TCM_prescription_generation/tree/5ea4acdd0158c0e0ff895ce774b1122bf88739e6) · 5ea4acdd01 | 项目用 Node2Vec 表示药材、成分和靶点之间的关系，再用多层感知机给方剂打分。 版本内有图表示和推荐模型两个程序。重现实验前另查原始网络。 代码标注 Apache-2.0，数据和外部权重另查许可。 |
| [CrossHerb 如何连接症状与分子信息](https://github.com/2020MEAI/CrossHerb/tree/794bb479e23e39c43dad654523ec7b155eaabf90) · 794bb479e2 | 仓库提供跨领域对比学习程序，把表型和分子层面的信息一起用于方剂预测。 先查不同图中药材编号怎样对应，再检查训练集与测试集是否重叠。 未核实明确的复用许可，请先向发布者确认。 |
| [TCMNet 怎样同时预测证候和药材](https://github.com/liannecha/tcmnet/tree/91b27b5d5558b5bb3af934d9cdafb12e30401e65) · 91b27b5d55 | 模型将症状映射到中医概念，同时输出证候和候选药材。项目提供了推理服务的代码。 两个任务分别核对标注和分数，尤其要检查推理时是否使用了人工证候。 未核实明确的复用许可，请先向发布者确认。 |
| [TCMPR 症状术语映射与处方推荐代码](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) · b4b8d218a6 | 项目通过症状之间的局部网络处理表述差异，再预测处方。目录中能找到症状向量和模型代码。 建议先对比同义症状映射前后的输入，再比较推荐结果。 未核实明确的复用许可，请先向发布者确认。 |
| [TCMPRM 如何用合成医案研究医师偏好](https://github.com/TioRean/TCMPRM/tree/dfe7ed6852cc7940926242167e46961208ddad76) · dfe7ed6852 | 项目用合成医案和可核对的问题研究不同医师的处方偏好，目录把问题生成、医案评价和通用测试分开。 分开报告合成题成绩和真实病历上的验证，不能据前者推断临床表现。 代码标注 Apache-2.0，数据和外部权重另查许可。 |
| [LAMGCN 如何把药材推荐作为多标签学习任务](https://github.com/Sporot/LAMGCN/tree/f3eedfd2cd0153c296047927f2fcaa9f595ed723) · f3eedfd2cd | 目录中有建图、数据预处理和图模型代码。每条输入可对应多味药材，适合研究如何处理多个标签。 项目说明较短，数据切分和指标实现需要从程序另核。 未核实明确的复用许可，请先向发布者确认。 |
| [SA-SDN 怎么分开表示症状信息](https://github.com/forHaobo/SA-SND-code/tree/8c8c871dd246191b6bc1d8ae802e2227a004e65e) · 8c8c871dd2 | 作者按证候相关的症状特征组织推荐模型，分别提供注意力、模型和数据处理代码。 说明中写作 SA-SDN，仓库路径为 SA-SND-code。两个拼法指向此处的同一项目。 未核实明确的复用许可，请先向发布者确认。 |
| [MSyn-GCN 语言模型弱标注与多图学习代码](https://doi.org/10.5281/zenodo.22710750) | MSyn-GCN 把大模型产生的证候标签用于多图学习。论文配套仓库存有固定的输入说明、弱标签和配置，另有通用代码仓库。 |
| [HSynGCN 分层证候图卷积研究代码](https://doi.org/10.5281/zenodo.23941736) | HSynGCN 按层次归纳证候并调整常见特征的权重。发布说明区分 Set2Set 的原始划分、项目重分的数据和附加药性矩阵。 |
| [CFHR-TCM 的共现特征实验代码](https://doi.org/10.5281/zenodo.18503070) | 归档版本保留 CFHR-TCM 的实现，可沿代码追查历史记录怎样转成症状与药物的共现特征，再进入排序模型。 |

## 同为五味候选，实验设置差在哪

| 来源 | 读者可以核对什么 |
| --- | --- |
| [HerbConsensus 怎样处理罕见症状组合](https://github.com/poppyyan1028/HerbConsensus/tree/ead4b0c4c4edaf7c72c88c1c3002f2a3062e18d0) · ead4b0c4c4 | 项目把课程数据中学到的症状和药材关系与药品说明书中的统计信息结合，从 805 味候选中选出 5 味。 与只用课程数据的模型比较时，单列说明书带来的变化。隐藏测试集的分数无法在本地复算。 代码标注 MIT，数据和外部权重另查许可。 |
| [四个分支怎样合并中药推荐结果](https://github.com/4everCookie/tcm-prescription-recommendation/tree/a8b55e61f23136526de97689b0ee27343b4a5e1f) · a8b55e61f2 | 代码把症状与药材的条件频率、神经网络等分支加权合并，输出五个候选。 项目同时报告本地和平台分数，比较前要看两边的数据划分。 未核实明确的复用许可，请先向发布者确认。 |
| [用稀疏残差和双线性交互推荐五味候选药](https://github.com/Plantann/HerbRecommendation/tree/2b84045638851d6cbac741b67bb4ef417df27266) · 2b84045638 | 项目面向 805 个候选，提供训练入口、消融分析及离线校验步骤，便于拆开检查各部分的贡献。 先核实折叠分组和重复症状，再看各模块对前五名的影响。 未核实明确的复用许可，请先向发布者确认。 |
| [从初排到重排的五味药推荐实验](https://github.com/MWW197/HerbRecommendation-2026/tree/29cb4445ed739e81e80875fbcfad659a674c82e9) · 29cb4445ed | 作者保存了固定配置，列有初始评分、训练和重排程序，输入来自另行提供的课程包。 用同一份划分分别看初排与重排结果，记录外部课程包的版本。 未核实明确的复用许可，请先向发布者确认。 |
| [北京交通大学推荐系统课程的中药实验](https://github.com/LiyiFeng-Pro/herb-recommendation/tree/b7778579531ef20e65d72ba3d9f7839845651ce1) · b777857953 | 项目说明给出了课程数据和名称向量的准备方式、训练入口和结果校验。每条记录从 805 个候选里选 5 个。 按整张处方分别评分再求平均，避免药材较多的处方占过大权重。 未核实明确的复用许可，请先向发布者确认。 |
| [中医处方推荐评测的分组与数据泄漏核查](https://doi.org/10.5281/zenodo.20625612) | 发布者提供分组清单、按组划分的训练测试资料及评测文件。适合检查原始样本和增强样本是否跨组重复。病例使用需另核授权和脱敏范围。 |
| [SMGCN 的 Set2Set 处方基准入口](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | 用症状集与处方中的药物集合做推荐研究。下游研究可能重新划分样本、补充药性特征或引入证候弱标签。比较结果前要查输入是否相同。 |

## 数据从哪里来

| 来源 | 读者可以核对什么 |
| --- | --- |
| [教材中的症状、疾病与方剂对应表](https://github.com/lin-haust/TCM-Prescription-Recommendation/tree/685dd86927df0278d05ecd1280ac233a83a86340) · 685dd86927 | 作者从中医教材整理症状、疾病和处方之间的关系，说明中列有 343 类疾病和 900 多首经典处方。目录还列有建模程序。 这些数字来自项目说明。教材中的关系与真实门诊处方需要分开统计。 未核实明确的复用许可，请先向发布者确认。 |
| [全局与局部协同建模的处方推荐资料](https://doi.org/10.5281/zenodo.24035595) | 登记题名指向中药处方推荐，署名为 Xinyi Jiang 和 Qi Zhao。存档仅列一份压缩包，未给出可直接复核的样本量和测试划分。 用版本 DOI 引用。作者同名不足以确认所属团队或对应论文。 |
| [TCMKG 图数据库快照（AIeathumberger）](https://huggingface.co/datasets/AIeathumberger/TCMKG/tree/281b3fe6aff192202190db8daae1942f5267ce6e) | 该版本列出 Neo4j 存储文件和索引。说明页缺少数据出处、关系定义和生成过程，暂时只能核对发布者、版本与目录。 同名论文与这个仓库的关系未确定。复用前应向发布者核查来源、兼容版本与授权。 |
| [中医证候本体与疾病–证候–方剂关联平台](https://pmc.ncbi.nlm.nih.gov/articles/PMC10989962/) | SoFDA 按证候组织疾病与方剂资料。论文报告收录 319 个证候、8,045 种疾病和 1,359 首方剂，适合查术语的对应范围。论文介绍了公开查询和分析结果导出。原站本轮未返回可读结果，导出范围仍需核实。 先确定证候名称，再对照疾病和方剂。保留每组关系的出处。 可查论文，在线导出待核 |
| [五部伤寒书知识图谱](https://doi.org/10.57760/sciencedb.j00133.00432) | 五部伤寒医书的图谱以两张 CSV 表存储。节点表列 26,771 个实体，关系表列 8,272 条三元组。导入时用实体编号匹配首尾两端。 按古籍版本记录出处。节点数和关系数不能用来估算方剂总数。 可查 ScienceDB 登记 |
| [TCM Disease-Pattern-Symptom-Herb KG v2](https://zenodo.org/records/18173423) | 图谱连接疾病、证候、症状和中药，提供节点表和关系表。可对照衍生的药物功效数据，追溯研究如何从图谱整理功效标签。 先按实体编号合并药材异名，再核对疾病与证候有无混用。 公开节点和关系表目录 |
| [Cross-linguistic TCM Formula Names](https://zenodo.org/records/18724305) | 中医方剂名称的跨语言对照表，覆盖中文、日本汉方、韩国韩医和英文，Zenodo 说明依据台湾官方方剂书和常用临床文献整理，文件为 xlsx。 先查同名方的组成和剂型，再决定是否合并中日韩记录。 多语名称表公开目录 |
| [Chinese Herbal Efficacy Relations](https://zenodo.org/records/18207409) | 把中药功效说明整理成药物与功效的对应关系，可用来研究方剂标签预测。发布者将 2.1 版标为从病、证、症状与中药知识图谱 2.0 派生。 衍生标签和原始图谱有共同来源。测试集要检查标签是否已在训练资料中出现。 公开功效关系表目录 |
| [古代经典名方关键信息表](https://www.nmpa.gov.cn/directory/web/nmpa/images/1739501159108056814.pdf) | 三份官方通知分别列出 2020 年 7 首、2023 年 25 首和 2025 年 43 首经典名方。附表可查原书出处、药材基原和炮制规格，适合做方名校对和版本追踪。按批次核对国家中医药管理局和药监部门的通知与附表。引用时注明发布年份、方名和表格出处。 按通知日期和方剂原书查版本。保留表格里的来源，不按名称直接合并。 可查三批政府公告与附表入口 |

## 从配伍、成分到靶点

| 来源 | 读者可以核对什么 |
| --- | --- |
| [双路超图如何预测成分与靶点的联系](https://doi.org/10.1016/j.compbiolchem.2026.109507) | 模型分别组织药材与成分、疾病与靶点两类关系，用图上的随机游走和高阶关系学习预测可能的联系。 复查测试成分或靶点是否在训练中出现过。 |
| [MAGED 如何对照症状、药性和基因表达](https://doi.org/10.1016/j.jep.2026.121218) | 研究把药性、分层的症状信息与干预后的基因表达变化放到同一个模型里，探索不同层面的资料如何互相补充。 核对基因表达的实验条件与症状的记录来源。 |
| [从表达变化分析咳嗽变异性哮喘的药材组合](https://doi.org/10.3389/fphar.2025.1594308) | 研究把转录变化、图神经网络和网络距离结合起来，考察药材靶点与疾病相关基因之间的联系。 网络中的距离不能直接说明患者获益。 |
| [怎样读中医药网络分析研究](https://doi.org/10.1016/j.phymed.2024.156256) | 综述梳理节点连接、聚类、路径、模块和功能注释等方法，说明它们在中医药研究中各自回答什么问题。 先确认节点和边的定义，再比较不同论文中的中心性。 |
| [OptiSyn 如何分析方剂中成分的协同关系](https://doi.org/10.1186/s13020-026-01385-1) | 研究将网络拓扑、分子对接与既有用药资料放入多层图卷积模型，考察成分组合及其可能的分工。 区分网络推断、实验检测和作者对配伍的解释。 |
| [怎样用神经网络研究湿疹合剂的配伍](https://doi.org/10.3389/fphar.2025.1593783) | 研究先以色谱和质谱鉴定 136 种化合物，再结合反向传播神经网络研究配伍优化。 复查模型优化的具体指标及样品来源。 |
| [双超图如何连接天然成分与潜在靶点](https://doi.org/10.1093/bib/bbaf399) | 研究分别构建药材与成分、疾病与靶点的超图，借助成分和靶点之间的联系把两部分连起来。 对新靶点的评估需要检查被隐藏的关系是否从其他表重新引入。 |
| [怎样从方剂组成预测多种功效标签](https://doi.org/10.1155/2017/8279109) | 论文比较加入配伍信息的主题模型和使用词频及药性特征的多标签分类器。一个方剂可以对应多个标签。 核对标签是从原文提取还是后续标注，并检查同方异名。 |
| [用深度学习预测化合物与蛋白质的关系](https://doi.org/10.3389/fphar.2024.1465890) | 论文研究如何用同一模型覆盖多种蛋白，讨论这类预测在药物研究和中医药分析中的用途。 通用任务的成绩要在具体中药成分集合上另行验证。 |

## 处方、就诊和样本数

| 来源 | 读者可以核对什么 |
| --- | --- |
| [韩国医保记录中的功能性消化不良方药使用情况](https://doi.org/10.1155/2022/3306420) | 研究用全国性资料分析方药的使用量、费用和就诊特点，分开统计处方与合并疾病。 保险申报只能说明记录了哪些服务，实际服用情况另查。 |
| [从藏药处方中整理高原病相关用药规律](https://doi.org/10.19540/j.cnki.cjcmm.20180112.001) | 作者统计处方中常见的药材搭配，再用熵聚类归纳 13 组核心组合。 记录处方的来源和聚类条件，便于复核结果。 |
| [含诃子藏药处方的组合规律](https://doi.org/10.19540/j.cnki.cjcmm.20170121.019) | 研究围绕含诃子的处方归纳 14 组常见搭配，讨论药材在这些处方中的分布。 固定一种药材筛选出的频率不能代表全部藏药处方。 |
| [类风湿关节炎处方中不同剂型如何比较](https://doi.org/10.1007/s11655-020-3480-1) | 研究回顾 6,829 名患者的 35,898 张中药处方，比较不同剂型下的用药分布。 同一人可有多张处方，报告时请注明统计单位。 |
| [台湾地区骨质疏松相关中药处方如何组合](https://doi.org/10.1155/2012/752837) | 作者从保险资料中筛选相关处方，用关联规则整理常一起开出的中药制品。 检查纳入人群和时间段后再与其他疾病比较。 |
| [高血压处方中的复方与单味药怎样同用](https://doi.org/10.1186/s12906-015-0690-8) | 研究分别统计复方和单味药的开方频率，再查找常见的共同开方组合。 复方里已有的药材可能另以单味药出现，展开组成后再去重。 |
| [怎样从方剂记录中分析甘草的不同搭配](https://doi.org/10.1016/j.phymed.2014.07.006) | 作者用频次统计考察甘草与其他药材一起出现的规律，并讨论不同处方语境下的解释。 处方中的共同出现不能证明相互作用的方向。 |
| [从新冠相关中医方案中挖掘药对](https://doi.org/10.1186/s13020-021-00427-0) | 研究用关联规则寻找反复出现的搭配，再从网络资料中提出可能的机制。 保留正式论文记录。频次和机制假设均不能替代疗效验证。 |
| [经验医师的失眠方中有哪些常见组合](https://doi.org/10.1007/s11655-011-0841-9) | 论文用多种数据分析方法比较经验医师处方里的药材组合，讨论不同算法得到的规律。 注意样本如何筛选，尤其是是否只收录了结局较好的记录。 |
| [乳腺癌相关方剂的关联规则分析](https://doi.org/10.1186/1479-5876-10-s1-s12) | 研究对纳入方剂的药性和搭配进行编码，统计乳腺癌复发与转移相关文献中常见的组方特征。 文献中出现的频率和临床效果要分开看。 |
| [台湾地区的处方数和中药制品条数有何差别](https://doi.org/10.1002/pds.1611) | 样本包含 220,123 张处方和 1,073,030 条中药制品记录。一张处方通常列有多种制品。 重算频率时注明分母是处方还是制品条目。 |
| [艾滋病相关中医方剂的配伍资料怎样整理](https://doi.org/10.1016/s0254-6272(13)60033-3) | 研究整理既有方剂中的药材及其组合，用数据分析描述不同搭配的关系。 这些资料适合研究组方记录，不能据此提出治疗方案。 |
| [台湾地区更年期女性的中医就诊与处方记录](https://doi.org/10.3109/13697130903060081) | 作者按就诊原因和服务类型整理资料，既记录中药处方，也考察针灸等服务。 统计中药使用时请从所有就诊记录中区分出开方记录。 |

## 工程如何落到检索、记录与核对

| 来源 | 读者可以核对什么 |
| --- | --- |
| [韩国古方检索与配药系统](https://patents.google.com/patent/KR102276155B1/ko) · KR102276155B1 | 系统按医书与方名组织记录，让使用者在配药时查找方中药材的基础、物理和药理资料。 区分方名检索与药材信息展示。申请公开和授权公告均在本条。 同族编号 74238472 [KR20210009636A](https://patents.google.com/patent/KR20210009636A/ko) |
| [中医智能处方系统如何合并复方和单味药](https://patents.google.com/patent/TW202211249A/en) · TW202211249A | 系统把复方还原为组成药材，把重复出现的单味药合并统计，便于核对原料量。 2022 年申请公开，2023 年发布授权公告。登记号和发明人名单见原文。 同族编号 81731789 [TWI797477B](https://patents.google.com/patent/TWI797477B/zh) |
| [从药柜到发药的中药追溯系统](https://patents.google.com/patent/TWM627460U/zh) · TWM627460U | 系统用识别码关联药柜位置、调剂和发药记录，便于查找一份药材在哪个环节被处理。 这是实用新型公告。比较系统时核实哪些环节实际记录了识别码。 同族编号 82560109 |
| [利用参照方药性特征设计方剂](https://patents.google.com/patent/CN101744843A/en) · CN101744843A | 公开文本用参照方的药性作为目标，将候选方的药性整理成矩阵进行比较。 用它了解早期量化方法，实际效果要另查实验。 同族编号 42472858 |
| [用向量分析中药方剂功效](https://patents.google.com/patent/CN102122325B/zh) · CN102122325B | 方法把单味药和组合的功效表示为向量，计算整张方剂的功效特征。 可对照后来的多标签分类研究，检查标签从哪里来。 同族编号 44250883 [CN102122325A](https://patents.google.com/patent/CN102122325A/zh) |
| [从中医文本抽取实体和关系构建知识图谱](https://patents.google.com/patent/CN116049426B/zh) · CN116049426B | 先用规则提取实体和关系，人工审核其中一部分作为训练材料，再用模型处理其他记录。 核对人工审核覆盖范围，以及训练集和待处理记录如何划分。 同族编号 86115448 [CN116049426A](https://patents.google.com/patent/CN116049426A/zh) |
| [美国公开的模块化中药组方系统](https://patents.google.com/patent/US20070059386A1/en) · US20070059386A1 | 申请提出把常用方药组织成可组合的模块，用有限的模块描述多种组合。 这是申请公开文本。模块的组合规则可与算法推荐的输入作比较。 同族编号 37855472 |
| [按兼症调整中药处方的推荐方法](https://patents.google.com/patent/CN116469527B/zh) · CN116469527B | 方法从预设的兼症和候选药物集合出发，以系数和权重计算选择概率，给已有处方生成备选调整。 比较算法前先确认是否已有基础方，这会改变任务难度。 同族编号 87175114 [CN116469527A](https://patents.google.com/patent/CN116469527A/zh) |
| [用功效语义网络展示方剂组成](https://patents.google.com/patent/CN106446498A/zh) · CN106446498A | 方法将方剂中的功效描述组织成语义网络，对比简单叠加与网络推理产生的结果，并用图形展示。 对照功效向量时，检查网络里哪些关系参与推断。 同族编号 58183249 |

## 顺着作者表查团队

| 来源 | 读者可以核对什么 |
| --- | --- |
| [陈兴](https://science.jiangnan.edu.cn/info/1017/8499.htm) | 陈兴团队与辽宁科技大学合作研究中药处方推荐。团队将症状语义、药材关系和对比学习结合，又从分子靶点角度分析模型给出的候选。 校方履历可查研究经历。了解具体模型时，另读 HPR-GTCL 的输入设计和评价方法。 |
| [赵琪](https://www.ustl.edu.cn/dxxy/info/1029/4134.htm) | 赵琪研究机器学习和生物信息学，参与 HPR-GTCL 研究。合作团队用图模型研究症状与处方之间的对应。 核对论文的署名单位与合作报道，招生计划需要按年份单独查证。 |
| [黄升腾](https://www.cmu.edu.tw/news_detail.php?id=5387) | 中国医药大学中医学系教授兼系主任、附设医院中医部主任。研发人工智能中医临床教学。 |

2026 年 12 月 28 日核对。权利状态请查主管机构。招生和师生关系另核。

# English

## Can you compare two models that each recommend five herbs?

[Herbal databases](2026-12-28-herbal-databases.md#english) · [TCMLM](https://tcmlm.cn/en/)

Consider eight reference IDs, five predictions and three hits. Precision at five is 3/5, recall is 3/8 and F1 is 6/13. Check whether the evaluation averages per-case scores or pools all hits before scoring.

For course projects with 805 candidates, keep the vocabulary, splits, scoring rule and external inputs. The comparisons below concern research records and software only.

| Question | Start here | Cross-check |
| --- | --- | --- |
| Seen the case before? | [Leakage audit for TCM prescription recommendation](https://doi.org/10.5281/zenodo.20625612) | [A deep neural network model for optimizing traditional Chinese medicine prescriptions with data augmentation](https://doi.org/10.1111/bph.70319) · Keep derived examples with the originals. |
| External labels? | [HerbConsensus](https://github.com/poppyyan1028/HerbConsensus/tree/ead4b0c4c4edaf7c72c88c1c3002f2a3062e18d0) | [Top-five herb ranking course project](https://github.com/LiyiFeng-Pro/herb-recommendation/tree/b7778579531ef20e65d72ba3d9f7839845651ce1) · Separate product labels from course vectors. |
| Where is the code? | [TCMPR 子网术语映射处方推荐](https://doi.org/10.1155/2022/4845726) | [TCMPR symptom mapping and prescription code](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) · Trace symptom mapping. |
| Who contributed? | [Graph Transformer Architecture with Semantic Enhancement and Contrastive Learning for Herbal Prescription Recommendation](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) | [Xing Chen](https://science.jiangnan.edu.cn/info/1017/8499.htm) · Match the byline to institutional records. |
| Publication or grant? | [Combining formula and single-herb records in an intelligent prescription system](https://patents.google.com/patent/TW202211249A/en) | [Sheng-Teng Huang](https://www.cmu.edu.tw/news_detail.php?id=5387) · Group by application number. |

**Before reproducing a result**　Code links point to verified commits. Some projects require course materials or external weights. We checked versions and documentation without retraining or recalculating rankings.

## From symptoms to candidates

| Source | What to check |
| --- | --- |
| [Graph Transformer Architecture with Semantic Enhancement and Contrastive Learning for Herbal Prescription Recommendation](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) | HPR-GTCL combines domain-specific language representations with graph attention and contrastive learning. The paper evaluates two datasets and examines molecular links. Check each dataset’s candidate set, cutoff and denominator before comparing results. |
| [TCMPR 子网术语映射处方推荐](https://doi.org/10.1155/2022/4845726) | Herb-symptom knowledge graph (~18k entities / ~100k relations) plus subnetwork term mapping and a CNN for prescription recommendation. |
| [SMGCN](https://arxiv.org/abs/2002.08575) | SMGCN models symptom–herb links and co-occurrence within symptoms and herbs. The ICDE 2020 paper and the authors’ Set2Set directory are linked. |
| [PresRecST](https://doi.org/10.1093/jamia/ocae066) | Progressive herb-prescription recommendation following syndrome differentiation then treatment planning (JAMIA 2024); ships a public encoded TCM-Lung subset and a TCM-PD reproduction table. |
| [TCMLLM-PR: evaluation of large language models for prescription recommendation in traditional Chinese medicine](https://doi.org/10.1016/j.dcmed.2025.01.007) | The authors adapted ChatGLM-6B with P-Tuning v2. They report within-source tests and transfer experiments using 68,654 examples from eight sources. The project restricts use to research. |
| [Lingdan-V2](https://github.com/TCMAI-BJTU/Lingdan-V2) | The Qwen3 family has base and supervised versions at 4B, 8B and 14B. The Hub lists 4B and 8B reasoning weights. The existing 14B reasoning link points to ModelScope. |
| [Lingdan](https://huggingface.co/TCMLLM/Lingdan-13B-Base) | The original Lingdan 13B base and prescription models each have three weight shards. A third party lists twelve base GGUF files and eleven prescription GGUF files. |
| [A Unified Smart Chinese Medicine Framework for Healthcare and Medical Services](https://doi.org/10.1109/tcbb.2019.2914447) | The framework shares work between local devices and the cloud and compares models on syndrome recognition for hypertension and colds. Check what information is available at each stage. |
| [RTGN: Robust Traditional Chinese Medicine Graph Networks for Patient Similarity Learning](https://doi.org/10.1109/jbhi.2024.3510884) | RTGN represents records from 719 patients at Guang’anmen Hospital as a graph and considers variation in clinical descriptions when estimating patient similarity. Split by patient to keep repeat visits together. |
| [TCMFP: a novel herbal formula prediction method based on network target's score integrated with semi-supervised learning genetic algorithms](https://doi.org/10.1093/bib/bbad102) | TCMFP combines network targets, herb scores and genetic search to rank candidate formulas and examines measures such as functional similarity. Check whether validation reuses knowledge that went into scoring. |
| [A novel transfer learning model for traditional herbal medicine prescription generation from unstructured resources and knowledge](https://doi.org/10.1016/j.artmed.2021.102232) | TCMBERT first learns from TCM books and then adapts to prescription generation with a limited set of clinical records. Trace both corpora and check for overlapping cases. |
| [A deep neural network model for optimizing traditional Chinese medicine prescriptions with data augmentation](https://doi.org/10.1111/bph.70319) | DA-TCMPO introduces a disease and prescription dataset, augments it with a diffusion model and uses a noise-aware module to refine samples. Keep original and augmented records in the same split. |
| [Prioritizing pathway signature using deep learning approach: a novel strategy for traditional Chinese medicine formula generation and optimization](https://doi.org/10.1093/bib/bbaf403) | The study derives herb–pathway links from transcriptomes and gene set enrichment and uses a multilayer perceptron for candidate selection. Record pathway database versions and selection thresholds. |

## Graph models and preferences

| Source | What to check |
| --- | --- |
| [Graph-based prescription scoring by LingQiong AI Lab](https://github.com/LingQiong-AI-Lab/TCM_prescription_generation/tree/5ea4acdd0158c0e0ff895ce774b1122bf88739e6) · 5ea4acdd01 | Node2Vec represents herb, compound and target links. A multilayer perceptron then scores formulas. The release includes embedding and ranking scripts. Trace the input network separately. Code marked Apache-2.0. Check data and third-party weights separately. |
| [CrossHerb](https://github.com/2020MEAI/CrossHerb/tree/794bb479e23e39c43dad654523ec7b155eaabf90) · 794bb479e2 | This repository provides cross-domain contrastive learning code for herbal prediction with phenotype and molecular knowledge. Check herb IDs across graphs and inspect train and test overlap. No clear reuse license verified. Contact the publisher before reuse. |
| [TCMNet by liannecha](https://github.com/liannecha/tcmnet/tree/91b27b5d5558b5bb3af934d9cdafb12e30401e65) · 91b27b5d55 | The model links symptoms to TCM concepts for joint syndrome prediction and herb recommendation. The repository includes inference code. Score the tasks separately and check whether reference syndromes enter inference. No clear reuse license verified. Contact the publisher before reuse. |
| [TCMPR symptom mapping and prescription code](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) · b4b8d218a6 | TCMPR uses local network structure to map symptom variants before prediction. The listing includes embeddings and model code. Compare the mapped and original symptoms before evaluating predictions. No clear reuse license verified. Contact the publisher before reuse. |
| [TCMPRM](https://github.com/TioRean/TCMPRM/tree/dfe7ed6852cc7940926242167e46961208ddad76) · dfe7ed6852 | The project studies individual prescribing preferences through synthetic cases and verifiable questions. It separates generation, case evaluation and general tests. Report synthetic evaluations separately from validation on clinical records. Code marked Apache-2.0. Check data and third-party weights separately. |
| [LAMGCN](https://github.com/Sporot/LAMGCN/tree/f3eedfd2cd0153c296047927f2fcaa9f595ed723) · f3eedfd2cd | The repository lists graph construction, preprocessing and model code for a multilabel herb recommendation task. Documentation is brief. Check the code for splits and metric definitions. No clear reuse license verified. Contact the publisher before reuse. |
| [SA-SDN](https://github.com/forHaobo/SA-SND-code/tree/8c8c871dd246191b6bc1d8ae802e2227a004e65e) · 8c8c871dd2 | SA-SDN studies syndrome-aware herb recommendation and separates attention, model and data routines. The README uses SA-SDN and the path uses SA-SND-code. Both refer to this repository. No clear reuse license verified. Contact the publisher before reuse. |
| [MSyn-GCN · research software](https://doi.org/10.5281/zenodo.22710750) | MSyn-GCN uses model-generated pattern labels for multi-graph learning. The submission package describes fixed inputs, weak labels and settings separately from the general repository. |
| [HSynGCN · research software](https://doi.org/10.5281/zenodo.23941736) | HSynGCN combines a syndrome hierarchy with IDF weighting. Its documentation distinguishes the original Set2Set files from the study split and added herb features. |
| [CFHR-TCM · software](https://doi.org/10.5281/zenodo.18503070) | This CFHR-TCM snapshot lets readers trace how co-occurrence features enter herb ranking. |

## Five-item lists, different setups

| Source | What to check |
| --- | --- |
| [HerbConsensus](https://github.com/poppyyan1028/HerbConsensus/tree/ead4b0c4c4edaf7c72c88c1c3002f2a3062e18d0) · ead4b0c4c4 | The project combines a two-tower model trained on course data with statistics from product labels to select five of 805 herbs. Report the contribution of external product labels separately. Hidden test scores cannot be reconstructed locally. Code marked MIT. Check data and third-party weights separately. |
| [Four-branch ranking by 4everCookie](https://github.com/4everCookie/tcm-prescription-recommendation/tree/a8b55e61f23136526de97689b0ee27343b4a5e1f) · a8b55e61f2 | The method combines weighted symptom frequencies, a neural branch and other signals for a five-item shortlist. The project reports local and platform scores. Check the splits before comparing them. No clear reuse license verified. Contact the publisher before reuse. |
| [Sparse residual and bilinear herb ranking](https://github.com/Plantann/HerbRecommendation/tree/2b84045638851d6cbac741b67bb4ef417df27266) · 2b84045638 | The project ranks 805 candidates and includes training, ablations and an offline verification procedure. Check fold assignments and duplicated symptom sets before comparing the top five. No clear reuse license verified. Contact the publisher before reuse. |
| [HerbRecommendation 2026 by MWW197](https://github.com/MWW197/HerbRecommendation-2026/tree/29cb4445ed739e81e80875fbcfad659a674c82e9) · 29cb4445ed | A fixed configuration accompanies scripts for initial scoring, training and reranking. Course inputs are acquired separately. Use the same split for ranking and reranking and record the external course release. No clear reuse license verified. Contact the publisher before reuse. |
| [Top-five herb ranking course project](https://github.com/LiyiFeng-Pro/herb-recommendation/tree/b7778579531ef20e65d72ba3d9f7839845651ce1) · b777857953 | The course project documents input files, name vectors, training and result checks for selecting five of 805 herbs. Check that the score is averaged across prescriptions and document the weighting of longer lists. No clear reuse license verified. Contact the publisher before reuse. |
| [Leakage audit for TCM prescription recommendation](https://doi.org/10.5281/zenodo.20625612) | Use the grouping manifest and evaluation splits to check overlap between original and augmented cases. Verify ethical clearance before using case data. |
| [SMGCN Set2Set prescription benchmark](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | A symptom-set to herb-set benchmark. Later projects may change the split, add herb features or use weak labels. Check input equivalence before comparing results. |

## Input provenance

| Source | What to check |
| --- | --- |
| [Textbook symptom, disease and formula tables](https://github.com/lin-haust/TCM-Prescription-Recommendation/tree/685dd86927df0278d05ecd1280ac233a83a86340) · 685dd86927 | The project describes 343 disease categories and over 900 classic prescriptions from textbooks and lists modeling scripts alongside tables. The counts come from project documentation. Separate textbook relationships from encounter records. No clear reuse license verified. Contact the publisher before reuse. |
| [Synergy-aware global and local prescription recommendation dataset](https://doi.org/10.5281/zenodo.24035595) | The deposit lists one archive for a prescription recommendation project by Xinyi Jiang and Qi Zhao. Sample size and evaluation splits are undocumented in the record. Cite the version DOI. Matching names alone cannot establish the associated team or paper. |
| [TCMKG graph store snapshot by AIeathumberger](https://huggingface.co/datasets/AIeathumberger/TCMKG/tree/281b3fe6aff192202190db8daae1942f5267ce6e) | The release lists Neo4j store files and indexes. Its card lacks provenance, relation definitions and construction details. Only the publisher, revision and listing are verified. A link to the similarly named paper is unconfirmed. Check provenance, compatibility and permission before reuse. |
| [SoFDA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10989962/) | SoFDA organises disease and formula records by pattern. The paper reports 319 patterns, 8,045 diseases and 1,359 formulas. The article describes queries and result exports. A live export could not be verified during this check. Start with the syndrome term, then compare diseases and formulas. Keep a source for each link. Article available, export unconfirmed |
| [Knowledge graph of five Shanghan texts](https://doi.org/10.57760/sciencedb.j00133.00432) | Two CSV tables describe five works on cold damage. The record lists 26,771 entities and 8,272 triples. Use entity IDs to join endpoints. Record the edition of each text. Neither node nor edge counts give the number of formulas. ScienceDB record |
| [TCM Disease-Pattern-Symptom-Herb KG v2](https://zenodo.org/records/18173423) | This graph links diseases, patterns, symptoms and herbs through node and edge tables. Compare the derived herb–efficacy deposit to trace the source of efficacy labels. Resolve herb aliases by ID and check the distinction between diseases and syndromes. Node and edge tables listed |
| [Cross-linguistic TCM Formula Names](https://zenodo.org/records/18724305) | Cross-linguistic table of TCM formula names in Chinese, Japanese Kampo, Korean Han medicine, and English, compiled from official formularies and clinical references in Taiwan. Compare ingredients and dosage forms before merging names across languages. Multilingual table listing |
| [Chinese Herbal Efficacy Relations](https://zenodo.org/records/18207409) | Herb–efficacy links support formula label prediction. The deposit identifies the disease–pattern–symptom–herb graph v2.0 as a source of this v2.1 release. Derived labels and the source graph overlap. Inspect the training inputs for test labels. Efficacy relation listing |
| [Official reference tables for classical formulas](https://www.nmpa.gov.cn/directory/web/nmpa/images/1739501159108056814.pdf) | Official notices list 7 formulas in 2020, 25 in 2023 and 43 in 2025. The tables support source tracing and comparison of names, material origins and preparation specifications. Use the notices and attached tables by batch. Cite the issuing body, year and formula. Keep the notice date and original book reference. A name alone is insufficient for merging. Three official notices and table links |

## Combinations, compounds and targets

| Source | What to check |
| --- | --- |
| [Dual-stream decoupled hypergraph learning for compound-target interaction prediction in traditional Chinese medicine](https://doi.org/10.1016/j.compbiolchem.2026.109507) | Two streams represent compound–herb and target–disease groups. The model combines random walks and higher-order associations to predict interactions. Check whether test compounds or targets appeared in training. |
| [MAGED: Multimodal attentive graph learning with gene expression dynamics on knowledge graphs for TCM target prediction](https://doi.org/10.1016/j.jep.2026.121218) | MAGED combines herb properties, symptom hierarchies and changes in gene expression after an intervention in a multimodal graph model. Check assay conditions and the source of the symptom records. |
| [Understanding the molecular basis of herbal medicines for cough variant asthma under the guidance of traditional herbal theories](https://doi.org/10.3389/fphar.2025.1594308) | The study combines transcriptional perturbations, graph learning and network distance to examine links between herb targets and disease genes in cough-variant asthma. Network proximity alone cannot establish patient benefit. |
| [Advances in the application of network analysis methods in traditional Chinese medicine research](https://doi.org/10.1016/j.phymed.2024.156256) | This review organizes network measures, clustering, paths, modules and functional annotation by their use in TCM research. Define nodes and edges before comparing centrality across studies. |
| [OptiSyn: an interpretable, multi-omics-driven graph convolutional network framework for synergy-oriented drug combination design in disease treatment](https://doi.org/10.1186/s13020-026-01385-1) | OptiSyn combines network topology, docking and prior medication knowledge in a graph convolutional model of compound combinations. Separate network inferences, experimental data and interpretations. |
| [Compatibility optimization of the traditional Chinese medicines 'Eczema mixture' based on back-propagation artificial neural network and non-dominated sorting genetic algorithm](https://doi.org/10.3389/fphar.2025.1593783) | The study identifies 136 compounds by chromatography and mass spectrometry and examines a formula with a backpropagation network. Trace the optimization target and specimen source. |
| [Identifying novel therapeutic targets of natural compounds in traditional Chinese medicine herbs with hypergraph representation learning](https://doi.org/10.1093/bib/bbaf399) | Two hypergraphs represent herb–compound and disease–target groups, connected by compound–target links. Check that withheld interactions are absent from other tables. |
| [Prescription Function Prediction Using Topic Model and Multilabel Classifiers](https://doi.org/10.1155/2017/8279109) | The study compares a compatibility-aware topic model with multilabel classifiers using term weights and herb attributes. Check how labels were assigned and whether aliases cross splits. |
| [A general prediction model for compound-protein interactions based on deep learning](https://doi.org/10.3389/fphar.2024.1465890) | This work models compound–protein interactions across multiple proteins and discusses potential applications in TCM research. Test general model performance on the target herbal compound collection. |

## Prescriptions, visits and samples

| Source | What to check |
| --- | --- |
| [Herbal Medicine Prescriptions for Functional Dyspepsia: A Nationwide Population-Based Study in Korea](https://doi.org/10.1155/2022/3306420) | The Korean study examines herbal prescribing, costs and comorbidities in nationwide records for functional dyspepsia. Claims capture billed services. Actual intake needs independent evidence. |
| [Study on medication laws of Tibetan medicine in treatment of plateau disease based on data mining technology](https://doi.org/10.19540/j.cnki.cjcmm.20180112.001) | The study counts combinations in Tibetan prescriptions for altitude illness and uses entropy clustering to identify 13 core groups. Keep the prescription sources and clustering settings. |
| [Analysis on composition principles of Tibetan medicine containing Terminalia chebula by data mining](https://doi.org/10.19540/j.cnki.cjcmm.20170121.019) | The authors examine Tibetan formulas containing Terminalia chebula and summarize 14 recurring combinations. A sample restricted to one ingredient cannot represent all Tibetan formulas. |
| [Data Mining Study on Prescription Patterns of Different Dosage Forms of Chinese Herbal Medicines for Treating and Improving Immune-Inflammatory Indices in Patients with Rheumatoid Arthritis](https://doi.org/10.1007/s11655-020-3480-1) | The study compares dosage forms in 35,898 prescriptions from 6,829 patients with rheumatoid arthritis. Distinguish unique patients from prescription counts. |
| [Prescription patterns of chinese herbal products for osteoporosis in taiwan: a population-based study](https://doi.org/10.1155/2012/752837) | The authors apply association rules to identify frequently co-prescribed herbal products in Taiwanese insurance data for osteoporosis. Check population and period before comparing diagnoses. |
| [Frequency and co-prescription pattern of Chinese herbal products for hypertension in Taiwan: a Cohort study](https://doi.org/10.1186/s12906-015-0690-8) | The authors count formulas and single herbs separately and examine co-prescribing patterns for hypertension. Expand formula ingredients before checking for duplicate herbs. |
| [Data mining and frequency analysis for licorice as a "Two-Face" herb in Chinese Formulae based on Chinese Formulae Database](https://doi.org/10.1016/j.phymed.2014.07.006) | The paper examines how often licorice appears with other ingredients and discusses how those combinations vary by context. Co-occurrence cannot determine the direction of an interaction. |
| [The important herbal pair for the treatment of COVID-19 and its possible mechanisms](https://doi.org/10.1186/s13020-021-00427-0) | The study mines recurring pairs from TCM recommendations for COVID-19 and explores potential mechanisms using network evidence. Cite the journal article. Frequency and proposed mechanisms cannot establish efficacy. |
| [Patterns of herbal combination for the treatment of insomnia commonly employed by highly experienced Chinese medicine physicians](https://doi.org/10.1007/s11655-011-0841-9) | The paper compares methods for identifying herbal combinations in insomnia prescriptions from experienced practitioners. Check whether selection favored cases with positive outcomes. |
| [Using association rules mining to explore pattern of Chinese medicinal formulae (prescription) in treating and preventing breast cancer recurrence and metastasis](https://doi.org/10.1186/1479-5876-10-s1-s12) | Association rules describe recurring properties and combinations in formulas discussed in the breast cancer recurrence and metastasis literature. Separate publication frequency from treatment outcomes. |
| [The prescribing of Chinese herbal products in Taiwan: a cross-sectional analysis of the national health insurance reimbursement database](https://doi.org/10.1002/pds.1611) | The sample contains 220,123 prescriptions and 1,073,030 entries for herbal products. Each prescription can list several products. State whether the denominator is prescriptions or product entries. |
| [Herbal compatibility of traditional Chinese medical formulas for acquired immunodeficiency syndrome](https://doi.org/10.1016/s0254-6272(13)60033-3) | The study examines the distribution of herbs and combinations in a collection of TCM formulas concerning AIDS. Use this material for prescription research only. |
| [Prescription pattern of traditional Chinese medicine for climacteric women in Taiwan](https://doi.org/10.3109/13697130903060081) | The study groups Taiwanese records for women of menopausal age by reason for visit and service type, including prescriptions and acupuncture. Separate visits with prescriptions from all encounters. |

## Retrieval, recording and reconciliation

| Source | What to check |
| --- | --- |
| [Korean formula lookup and dispensing system](https://patents.google.com/patent/KR102276155B1/ko) · KR102276155B1 | The system indexes formulas by book and name and displays material properties and pharmacological information during dispensing. Check lookup and ingredient display separately. Both publication stages are linked. Family 74238472 [KR20210009636A](https://patents.google.com/patent/KR20210009636A/ko) |
| [Combining formula and single-herb records in an intelligent prescription system](https://patents.google.com/patent/TW202211249A/en) · TW202211249A | The system expands formulas into ingredients and aggregates repeated herbs to review total raw material amounts. The application appeared in 2022 and the grant in 2023. See the original for identifiers and inventors. Family 81731789 [TWI797477B](https://patents.google.com/patent/TWI797477B/zh) |
| [Herbal traceability from storage to dispensing](https://patents.google.com/patent/TWM627460U/zh) · TWM627460U | Identifiers connect cabinet locations, preparation and dispensing records to trace handling steps. This is a utility model. Check where the identifiers are actually recorded. Family 82560109 |
| [Formula design using a reference property profile](https://patents.google.com/patent/CN101744843A/en) · CN101744843A | The application encodes herb properties in a matrix and compares candidate formulas with a reference profile. Use this as an early quantitative method and seek independent evaluation. Family 42472858 |
| [Vector analysis of functions assigned to herbal formulas](https://patents.google.com/patent/CN102122325B/zh) · CN102122325B | The method represents functions of herbs and combinations as vectors and computes a formula-level profile. Compare the source of functional labels with later multilabel studies. Family 44250883 [CN102122325A](https://patents.google.com/patent/CN102122325A/zh) |
| [Building a TCM graph from entities and relations extracted from text](https://patents.google.com/patent/CN116049426B/zh) · CN116049426B | Rules extract initial entities and relations. A reviewed subset trains a model to process the remaining records. Check review coverage and how examples were separated from the remaining records. Family 86115448 [CN116049426A](https://patents.google.com/patent/CN116049426A/zh) |
| [US publication on modular Chinese herbal formulas](https://patents.google.com/patent/US20070059386A1/en) · US20070059386A1 | The application describes a limited set of formula modules that can be combined in different ways. This is an application publication. Compare the module rules with inputs to a recommender. Family 37855472 |
| [Adjusting a candidate prescription for accompanying symptoms](https://patents.google.com/patent/CN116469527B/zh) · CN116469527B | The method uses coefficients and weights to rank possible changes to an existing formula for accompanying symptoms. Check whether a base formula is supplied before comparing methods. Family 87175114 [CN116469527A](https://patents.google.com/patent/CN116469527A/zh) |
| [Representing formulas with a semantic network of functions](https://patents.google.com/patent/CN106446498A/zh) · CN106446498A | A semantic network organizes functional descriptions and visualizes results from aggregation and inference. When comparing vectors and networks, inspect the relations used in inference. Family 58183249 |

## Following bylines to research groups

| Source | What to check |
| --- | --- |
| [Xing Chen](https://science.jiangnan.edu.cn/info/1017/8499.htm) | Chen’s group collaborates with the University of Science and Technology Liaoning on prescription recommendation, combining symptom semantics and graph learning with analysis of molecular targets. Use the university profile for his research background and the HPR-GTCL paper for inputs and evaluation. |
| [Qi Zhao](https://www.ustl.edu.cn/dxxy/info/1029/4134.htm) | Zhao works on machine learning and bioinformatics. Zhao co-authored HPR-GTCL on graph-based analysis of symptoms and prescriptions. Check the byline and collaboration announcement. Verify admissions for each year separately. |
| [Sheng-Teng Huang](https://www.cmu.edu.tw/news_detail.php?id=5387) | Professor and chair of the School of Chinese Medicine at China Medical University, and director of the Chinese medicine department at its hospital. Develops AI for clinical teaching in Chinese medicine. |

Checked 28 December 2026. Consult the relevant register for legal status. Verify admissions and supervision separately.
