# 针刺动作、脑电与脑影像怎么对照

[English](#english) · [模拟训练与教学评价](2026-12-28-simulation.md) · [主站](https://tcmlm.cn/)

先问测的是谁。传感指套记录操作者的动作，脑电和血氧反映参与者不同时间尺度的信号。再问标签来自现场记录、事后量表，还是另一个算法。

| 问题 | 先看 | 核对 |
| --- | --- | --- |
| 动作能从脑电分出来吗？ | [戴上传感指套后，怎样识别针刺动作](https://doi.org/10.1016/j.compbiomed.2022.105827) | [捻转和提插在脑电网络上有哪些差异](https://doi.org/10.1109/tnsre.2019.2939655) · 指套论文第 8 条参考文献指向脑电研究。两篇的观测对象不同。 |
| 准确率能直接比较吗？ | [怎样从脑电的空间和频率信息识别针刺状态](https://doi.org/10.1109/jbhi.2025.3601173) | [脑电状态怎样从一种转到另一种](https://doi.org/10.1016/j.neuroscience.2026.12.015) · 区分刺激状态的准确率与离线标签一致率不能混用。 |
| 有多少独立操作者？ | [一名针灸师与六十名模拟患者的同步脑电资料](https://figshare.com/articles/dataset/Inter-brain_similarity_and_connectivity_based_on_EEG_hyperscanning_during_patient_acupuncturist_interactions/33286716/1) | [模拟患者和针灸师之间的脑信号如何同步？](https://doi.org/10.1002/hbm.26120) · 60 对脑电记录共用一名操作者。近红外研究另列。 |
| 能下载哪些文件？ | [无先兆偏头痛脑影像研究的补充文档](https://datadryad.org/dataset/doi:10.5061/dryad.2f82381) | [阿尔茨海默病脑影像研究的两份压缩包](https://datadryad.org/dataset/doi:10.5061/dryad.6r74j69) · 一个目录只有 Word 文档，另一个按前后测列出两个压缩包。 |

**读图更正**　[期刊勘误](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2021.773069/full)将补图 S2A 中的静息对照改为全部对照。复核结果时请使用更正后的说明。

## 动作、针感与脑电标签

| 来源 | 能查到什么 |
| --- | --- |
| [戴上传感指套后，怎样识别针刺动作](https://doi.org/10.1016/j.compbiomed.2022.105827) | 团队用阵列触觉指套记录 15 名中医师的操作，研究如何从接触信号中辨认动作。 |
| [捻转和提插在脑电网络上有哪些差异](https://doi.org/10.1109/tnsre.2019.2939655) | 研究比较健康人足三里两类手法下的脑电同步情况，把不同通道的相位关系转成网络特征，再用分类器区分手法。 |
| [从脑电区分足三里的捻转与留针状态](https://doi.org/10.1109/jbhi.2025.3540924) | 团队记录 28 名健康参与者的头皮脑电，利用 Transformer 同时提取局部和整体变化，区分不同针刺状态。 |
| [上海中医药大学针刺动作分析工具 AMA](https://github.com/SHUTCM-tcme/AMA) · [b061d411c](https://github.com/SHUTCM-tcme/AMA/tree/b061d411c8181d8440445b6502904e5b6b6d99cf) | 软件说明列出六处手指关节的三维跟踪数据。它先标出波峰和波谷供人工检查，再计算平均速度、幅度和周期。 项目说明保留软件著作权，未见明确开源许可。复用请向权利人确认。 项目自述版本为 1.1，列上海中医药大学为著作权人。仅核对说明和目录，未运行代码。 |
| [唐文超](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) | 上海中医药大学中医药人工智能学院教授。研究针刺手法的传感测量和中医大模型评测。校方报道列为 TCM-3CEval 共同通讯作者，TCM-5CEval 预印本也将他列入通讯作者。2027 年目录第 8 页（1005Z5）。方向 03 研究中医药信息的智能分析和应用，属于学术学位。 |
| [脑电状态怎样从一种转到另一种](https://doi.org/10.1016/j.neuroscience.2026.12.015) | 作者用隐马尔可夫模型把足三里实验的脑电分成若干状态，再把状态间的转换画成有向网络。 在留出的时间段上，提插和捻转的预测与离线算法分别有 86.25% 和 88.20% 一致。参照标签也由算法生成。 |
| [怎样从脑电的空间和频率信息识别针刺状态](https://doi.org/10.1109/jbhi.2025.3601173) | 研究把电极位置和频率特征分开表征，用 Transformer 识别实验状态，最高准确率为 95.71%。 复现时应先核对同一个人的记录能否同时进入训练和测试。这个数字仅适用于文中分类任务。 |
| [针刺相关脑活动怎样随时间和距离变化](https://doi.org/10.1007/s11571-025-10408-w) | 作者从皮层活动中寻找主要节点，再分析信号在脑区之间的传播次序和距离。 论文讨论顶叶节点和信号随距离衰减的现象。可对照头皮电极位置与估算出的脑区位置。 |
| [脑电频谱中的节律和背景怎样分开](https://doi.org/10.1109/tnsre.2024.3492014) | 研究分别估计有明显周期的脑电活动和没有固定周期的背景变化，比较两者在不同区域的分布。 可对照 α 波功率和左顶叶的背景斜率，检查频段总功率掩盖了哪些信息。 |
| [足三里实验中的脑电功率和脑区联系](https://doi.org/10.1109/tnsre.2018.2828143) | 研究在健康人中记录多通道脑电，比较单个频段的功率和不同通道之间的联系。 文中报告 δ 和 α 频段网络的小世界特征。单个频段的强度和全网传递效率应分别读。 |
| [怎样把脑电曲线转成网络再比较](https://doi.org/10.1007/s11571-014-9297-x) | 研究使用 15 名健康参与者右侧足三里实验的脑电，把波形中的点连成图，分析各频段的复杂程度。 先核对波形转图的规则，再比较网络效率。同一条信号换一种连线办法也可能得到不同结果。 |
| [怎样压缩脑电网络来识别不同手法](https://doi.org/10.1109/tnsre.2022.3157380) | 研究用带标签的 ISOMAP 将随时间变化的网络压缩到少数维度，再交给循环神经网络识别手法。 降维时已使用类别标签。复现应在每个训练折内单独学习降维方式。 |
| [用循环神经网络研究额叶怎样参与信号传递](https://doi.org/10.1109/jbhi.2022.3158963) | 作者结合足三里实验的脑电与循环神经网络，研究额叶是否会影响信息流向。 模型中的稳定状态可以帮助解释假设，还需要独立的生理证据验证。 |
| [九名志愿者的脑电网络如何随连线门槛变化](https://pubmed.ncbi.nlm.nih.gov/21942182/) | 研究记录 9 名健康学生的 22 个头皮电极信号，在不同门槛下计算网络节点和路径的性质。 比较同类研究时要同时看电极数与阈值。门槛会改变保留下来的连接数量。 |
| [综述如何解释针刺研究中的脑网络变化](https://doi.org/10.13702/j.1000-0607.20210130) | 综述从脑连接研究出发，整理针刺相关网络的作用位置、出现条件和时间变化。 可据此给论文标记观察时间和实验条件，再比较哪些研究回答了相同的问题。 |

## 脑电微状态与实验对照

| 来源 | 能查到什么 |
| --- | --- |
| [得气评分与短暂脑电状态的切换](https://doi.org/10.3389/fnins.2021.715512) | 16 名健康参与者接受脑电记录。研究把手法过程与前后的触觉及静息时段分开比较。 作者报告 B 到 C 状态的转移概率与得气评分有关。这种关联还需在其他人群中检验。 |
| [得气实验中额叶和运动区的血氧变化](https://doi.org/10.3389/fnins.2021.693623) | 20 名健康参与者参加近红外实验。作者将手法期与多种对照比较，观察前额叶与运动区的血氧信号。 期刊更正说明补图 S2A 的比较对象应为全部对照。读图时不能只按静息对照解释。 |
| [卒中随访中怎样同时读脑电、血氧和量表](https://doi.org/10.1109/jbhi.2025.3527074) | 研究跟踪卒中患者短期内的脑网络变化，分别采集脑电、近红外血氧和临床量表资料。 比较变化前要把同一参与者的时间点对齐，并分别报告信号和量表结果。 |
| [曲池实验中哪些脑电状态持续得更久](https://doi.org/10.1007/s10548-024-01077-9) | 研究比较 16 名实验组与 18 名对照组参与者，分针刺前、针刺、留针和结束后观察四类脑电微状态。 每种状态持续多久、出现多少次和状态间怎样切换分别反映不同现象。 |
| [曲池实验中脑电功率和连接效率如何变化](https://doi.org/10.3233/thc-236037) | 作者从同一组脑电中提取功率谱和脑网络特征，观察曲池刺激前后通道间联系的变化。 文中报告部分网络联系和信息传递效率下降。比较其他研究时先对齐频段和网络定义。 |
| [主观针感怎样与脑电记录对应](https://doi.org/10.1007/s11571-025-10233-1) | 30 名健康参与者填写针感量表并接受多通道脑电记录。研究将进针和留针两个阶段分开。 作者报告进针时的量表指数更高。量表、实验阶段和模型标签应分栏保留。 |
| [把全脑网络和感觉运动区放在一起看](https://doi.org/10.1093/cercor/bhae127) | 研究从多个尺度描述脑活动，分别讨论全脑组织和运动区、感觉区的相互联系。 整体效率和特定区域之间的联系回答不同问题，比较时要注明计算范围。 |
| [观看针刺视频和实际刺激有哪些共同脑电特征](https://doi.org/10.3389/fnins.2023.1123466) | 健康参与者观看左右太溪穴的针刺视频并进行想象。研究比较想象与真实刺激中的脑节律。 读结果时区分观看、想象与身体受到刺激三个条件。部分节律相似仍可能有不同来源。 |
| [激光痛实验怎样同时观察脑电和心电](https://doi.org/10.1038/s41598-017-13633-4) | 双盲交叉实验比较两种针刺条件下的主观评分、脑电振荡和心电记录。 同一个人参加不同条件。分析时应保留配对关系，并核查实验顺序。 |
| [卒中患者短期脑电变化出现在哪些指标上](https://doi.org/10.3389/fnins.2026.1946735) | 作者分析多通道脑电中的频谱功率、通道之间的同步和全网结构。 论文报告功率和平均相位同步指标有变化，整体网络结构的变化未获统计支持。 |
| [针灸脑机接口从观察到反馈还差什么](https://doi.org/10.3389/fbioe.2026.1977706) | 综述检索三个数据库至 2026 年 9 月，提出五级框架，用来区分观察信号、识别状态与反馈调节。 作者强调独立验证和前瞻性试验。可以用这套框架核查一个系统是否实际用到了反馈。 |
| [认知相关针刺研究用了哪些脑电指标](https://doi.org/10.13703/j.0255-2930.20250814-k0004) | 综述覆盖脑电节律、短暂状态和脑功能网络等分析方式，讨论它们和认知研究的关系。 对照研究时把认知量表和信号特征分别记录，并注明随访时间。 |
| [怎样研究得气的实时反馈](https://doi.org/10.13702/j.1000-0607.20260385) | 作者讨论怎样把主观针感、外周信号和脑活动联系起来，并提出动态解码的研究方向。 这篇文章提出研究思路。用作系统设计依据时应另查设备和独立测试记录。 |
| [用治疗前脑电微状态研究抑郁症患者的反应差异](https://doi.org/10.1016/j.jad.2026.122550) | 研究纳入 50 名首次发作且未用药的患者，分析基线脑电与临床特征，预测八周经皮颅耳穴电刺激后的反应。 |

## 同一对参与者如何同时记录

| 来源 | 能查到什么 |
| --- | --- |
| [一名针灸师与六十名模拟患者的同步脑电资料](https://figshare.com/articles/dataset/Inter-brain_similarity_and_connectivity_based_on_EEG_hyperscanning_during_patient_acupuncturist_interactions/33286716/1) · [文件清单](https://api.figshare.com/v2/articles/33286716) · [10.6084/m9.figshare.33286716.v1](https://doi.org/10.6084/m9.figshare.33286716.v1) | 研究记录一名针灸师和 60 名健康参与者的同步脑电。60 对互动记录分成真实和模拟刺激两组。 DataCite 标注 CC BY 4.0，Figshare 接口许可栏为空。复用前核对发布方授权。 目录列出预处理后的脑电压缩包。60 对记录共用同一名针灸师，无法用这些数据检验对新操作者的适用性。 |
| [模拟患者和针灸师之间的脑信号如何同步？](https://doi.org/10.1002/hbm.26120) | 70 名健康参与者扮演模拟患者，与一名针灸师配对。研究比较两种条件下的脑间同步特征。 |
| [相邻足阳明穴位组合的分析代码与汇总资料](https://www.scidb.cn/detail?dataSetId=64aeb8e6b4cc4dc290acf54573c3cf46) · [10.57760/sciencedb.01c00](https://doi.org/10.57760/sciencedb.01c00) | ScienceDB 登记了比较相邻足阳明穴位组合的分析代码和去标识汇总数据。 DataCite 标注 CC BY 4.0，使用前另查代码依赖。 登记说明只确认汇总资料。若要重新训练个体预测模型，还需核实是否提供逐人数据。 |
| [烧山火和透天凉的近红外实验怎样设对照](https://doi.org/10.3389/fnhum.2022.1103872) | 研究分析 30 名健康参与者的近红外记录，比较两种复合手法引发的脑区反应。 两组各自与基线有差异，但两种手法之间未见显著差异。这两种比较应分别报告。 |
| [三种补泻手法的血氧信号有何异同](https://doi.org/10.3389/fnhum.2023.1159378) | 35 名健康参与者参加近红外研究。研究分别分析皮层活动和脑区之间的功能联系。 作者观察到相似的血氧反应。比较三组前应核对共同基线和各组的直接比较。 |
| [怎样比较单侧与双侧条件下的运动区网络](https://doi.org/10.1016/j.brainresbull.2025.111393) | 这项卒中研究在不同侧别的刺激条件下记录运动区信号，比较两个半球之间的活动。 解读时应按受影响的一侧对齐记录。网络指标和随访中的运动能力要分别核对。 |
| [合谷实验怎样从血氧波动中提取网络](https://doi.org/10.3390/s19020394) | 作者记录 11 名健康参与者的近红外信号，考察不同频段下的皮层联系。 文中比较两段频率下的网络。复现需记录频带范围、预处理和连接计算方法。 |
| [用近红外信号比较三类手法下的脑网络](https://doi.org/10.1016/j.neuroimage.2026.121726) | 35 名健康参与者接受三种实验条件，团队用功能近红外光谱记录信号，再用图论描述网络组织。 |

## 脑影像、补充文档和开放文件

| 来源 | 能查到什么 |
| --- | --- |
| [静息态脑影像怎样用于无先兆偏头痛研究](https://doi.org/10.1212/wnl.0000000000008962) | 作者用 230 名参与者的静息态功能磁共振资料研究偏头痛识别，并在另一项分析中跟踪针刺前后的指标变化。 第 4 项研究报告 116 人。分类与症状变化的关联分开解读，不能把各分析样本数直接相加。 |
| [无先兆偏头痛脑影像研究的补充文档](https://datadryad.org/dataset/doi:10.5061/dryad.2f82381) · [文件清单](https://datadryad.org/api/v2/versions/32231/files) · [10.5061/dryad.2f82381](https://doi.org/10.5061/dryad.2f82381) | Dryad 登记指向一篇机器学习研究。当前版本只有一份 Word 补充文档，文件大小为 493,920 字节。 登记为 CC0 1.0。使用研究资料前仍需核对隐私和伦理条件。 论文报告的数据量与公开目录中的文件类型要分开看。这个版本未列出逐人磁共振影像。 |
| [阿尔茨海默病研究怎样比较针刺前后的脑活动](https://doi.org/10.1371/journal.pone.0196933) | 研究纳入 14 名阿尔茨海默病患者和 14 名对照，比较静息状态的局部活动与脑区之间的联系。 Dryad 目录按针刺前后列出两份压缩包。要做配对分析还需核对文件内部的参与者编号。 |
| [阿尔茨海默病脑影像研究的两份压缩包](https://datadryad.org/dataset/doi:10.5061/dryad.6r74j69) · [文件清单](https://datadryad.org/api/v2/versions/19079/files) · [10.5061/dryad.6r74j69](https://doi.org/10.5061/dryad.6r74j69) | Dryad 第 1 版按针刺前和针刺后分别列出两份 RAR 文件，合计 1,726,476,479 字节。 登记为 CC0 1.0。使用研究资料前仍需核对隐私和伦理条件。 目录里前测文件名拼作 Befor_acupuncture.rar。只核对了文件目录，未解压确认内部格式、记录人数或配对编号。 |
| [针刺与模拟对照研究的临床和脑网络工作簿](https://figshare.com/articles/dataset/_b_From_Regulating_Spirit_to_Brain_Networks_Clinical_and_Resting-State_Connectivity_Changes_Following_Baihui_Shenmen_Acupuncture_in_Depression_b_/35117683/1) · [文件清单](https://api.figshare.com/v2/articles/35117683) · [10.6084/m9.figshare.35117683.v1](https://doi.org/10.6084/m9.figshare.35117683.v1) | 研究将 80 名首次发病的抑郁症患者分成两组，各 40 人，另招募 40 名健康对照。目录列出一份 Excel 工作簿。 DataCite 标注 CC BY 4.0，Figshare 接口许可栏为空。复用前核对发布方授权。 健康对照单独招募。目录没有列出脑扫描原始文件，登记说明也提醒基线差异尚未得到支持。 |
| [从脑影像能否分辨身体何处受到刺激](https://doi.org/10.1155/2020/8307580) | 研究用多体素模式分析检验刺激位置能否从脑部反应中区分，并比较不同触觉刺激方式。 位置和刺激类型可能同时影响分类结果。可以分条件检查每种位置的混淆情况。 |
| [身体感受到的刺激和看到的视频如何分开比较](https://doi.org/10.1093/cercor/bhad364) | 24 名健康参与者接受身体刺激与观看视频两类实验，研究在三个强度下记录功能磁共振信号。 观看条件中没有同步手法刺激。读图时逐一核对感觉、视觉和强度条件。 |
| [怎样检查针灸脑影像研究的质量控制](https://doi.org/10.1155/2016/3685785) | 综述检查 1995 至 2014 年的 PubMed 文献，整理参与者、操作者和实验过程的控制方式。 检查方法是否报告完整，再判断两项影像研究的结果是否适合放在一起比较。 |
| [腹针研究怎样用脑网络预测症状变化](https://doi.org/10.1016/j.neuroscience.2024.10.002) | 46 名女性参与者分两组，均接受相同的药物背景治疗，另分别接受真实或模拟针刺。研究分析网络内和网络间的联系。 两组人数为 22 和 24。预测个体变化与比较组间平均值需要不同的验证办法。 |
| [皮炎识别与针刺反应分组是两道题](https://doi.org/10.2147/jaa.s454807) | 研究纳入 41 名特应性皮炎患者和 40 名健康对照，分析瘙痒相关脑区的影像特征。 区分患者与对照时用到的人群，和区分患者内部高低反应时用到的人群不同。应分别核对样本数。 |
| [偏头痛针灸研究怎样组合多种脑影像证据](https://doi.org/10.3389/fnins.2021.674852) | 这篇综述回顾约十年的偏头痛针灸脑影像工作，梳理不同分析方法观察到的变化。 作者建议用不同成像方式交叉检验。复核时先标记研究是否使用同一批参与者。 |
| [足三里和阳陵泉对应的脑网络怎样比较](https://doi.org/10.3389/fnins.2025.1740153) | 研究把两个位置接近的穴位分别映射到功能连接网络，再与常见脑网络和神经递质分布图比较。 图谱上的空间对应需要和同一参与者身上的直接测量分开记录。 |
| [用代谢影像研究痛经参与者的疼痛变化](https://doi.org/10.3389/fneur.2022.884770) | 研究随机分配 42 人，利用正电子发射断层成像的代谢特征进行多变量预测，观察三个周期。 论文报告合并组模型的决定系数为 0.25。它衡量连续结果的拟合程度，不能写成分类准确率。 |
| [慢性疼痛脑影像研究怎样报告刺激和对照](https://doi.org/10.3389/fnins.2026.1819418) | 研究者检索八个数据库至 2025 年 3 月 27 日，整理慢性疼痛针刺研究中的功能磁共振结果。 作者用 STRICTA 评估针刺干预的报告质量。对照条件与采集时段也需要分别提取。 |
| [把十五项疼痛影像研究的坐标放在一起看](https://doi.org/10.3389/fnins.2022.906875) | 研究汇总 15 项肌肉骨骼疼痛影像研究的 183 个激活位置，分析不同研究的坐标是否聚集。 183 是激活位置数。汇总时另列样本人数，并检查同一批参与者有没有出现在多篇论文中。 |

## 天津与成都的研究团队

| 来源 | 能查到什么 |
| --- | --- |
| [于海涛](https://seea.tju.edu.cn/info/1013/1594.htm) | 校方列出的主持项目研究针刺脑活动的动态建模及手法量化，也涉及足三里相关神经信号的编码。 可从早期网络研究读到脑电的空间与频率特征，再看状态预测如何选择参照标签。学院页面另列访学经历。 |
| [王江](https://seie.tju.edu.cn/info/1032/25102.htm) | 主要研究神经系统建模。学院记录的项目包括神经元内在特性与针刺信号编码，以及神经元特性预测。 学院列明 2015 至 2018 年的针刺网络编码项目。可对照论文和专利中各自的建模任务。 |
| [邓斌](https://seea.tju.edu.cn/info/1384/4881.htm) | 研究控制科学和神经信息处理。校方项目记录包括针刺手法和多个时间尺度下的神经信号编码。 可从汇集手法与传感器读数的专利，回看其参与的脑电网络和手法识别论文。 |
| [魏熙乐](https://seea.tju.edu.cn/info/1013/1514.htm) | 研究检测技术与神经信号。校方资料列有研究放电历史与针刺编码关系的项目及手法相关论文。 校方将他列为该项目的第二位参与人员。可对照共同署名的论文和专利，分别核对作者和发明人顺序。 |
| [司霄鹏](https://mstu.tju.edu.cn/info/1221/3371.htm) | 研究脑信号与智能识别，参与神经工程教学。校方列出用近红外记录研究针感的成果，论文还包括脑电微状态分析。 学院列举学生继续深造、到河南科技大学等高校任教及进入医疗技术企业的去向。页面没有完整届别或总人数，无法据此计算就业率。 |
| [明东](https://mstu.tju.edu.cn/info/1193/1324.htm) | 校方列出脑机交互与人机共融海河实验室、智能医学工程研究中心等平台负责人经历。署名工作包括得气期间的脑电和血氧变化。 两项研究分别记录脑电微状态和近红外信号。共同署名只记录合作，招生与指导关系另核。 |
| [曾芳](https://www.cdutcm.edu.cn/info/1004/1005.htm) | 成都中医药大学教授、博士生导师、校长。做针灸效应与人工智能辅助临床决策，团队研究大模型参与腧穴配伍决策。 |

## 实验平台、传感器和预测模型

| 来源 | 能查到什么 |
| --- | --- |
| [用可编程芯片分析针刺神经电信号](https://patents.google.com/patent/CN105160205A/es) · CN105160205A | 天津大学的专利把针刺神经电信号的编码分析放在可编程芯片平台上。 同族 54801061 [CN105160205B](https://patents.google.com/patent/CN105160205B/zh) CN201510582631.3A 公开稿与授权公告共用申请号。可核对模型名称和硬件平台，信号来源另查原始实验。 |
| [把手法动作和局部信号放在同一套记录里](https://patents.google.com/patent/CN107153760A/zh) · CN107153760A | 系统把手法记录与温度、血流和肌电等局部测量联系起来，并描述动作反馈装置。 同族 59793529 [CN107153760B](https://patents.google.com/patent/CN107153760B/zh) CN201710306897.4A 先区分动作测量和身体反应，再核对两种信号的时间对应。 |
| [在电针装置中记录手法模拟的设计](https://patents.google.com/patent/CN116807873A/zh) · CN116807873A | 申请文本讨论把手法中的旋转动作与电刺激结合起来，便于分开描述两种输入。 同族 88111585  可据此检查实验是否分别报告机械运动和电刺激参数。设备效果另查实测研究。 |
| [磁共振环境中的针刺实验怎样同步记录](https://patents.google.com/patent/CN103784143A/zh) · CN103784143A | 申请文件把影像采集、刺激输出、声像监护和数据分析纳入一套实验系统。 同族 50660508  可对照论文核查刺激事件和扫描时间如何对齐。申请书未提供可复用的影像数据。 |
| [韩国科学技术院的生理信号反馈电针系统](https://patents.google.com/patent/KR20140102879A/ko) · KR20140102879A | 韩国公开文本描述由传感电极读取生理信号，再经控制芯片生成反馈的设计。 同族 51747452  原文使用生理信号这一上位概念。要归入脑电系统还需明确输入来源。 |
| [用脑电特征和反馈更新评分的专利方案](https://patents.google.com/patent/CN120617053A/zh) · CN120617053A | 申请书描述从脑电中提取特征、生成候选评分并随反馈调整的计算流程。 同族 96962338  专利中的评分需要与独立试验结果分开。申请人名称按检索页登记。 |
| [把多条生理通路的预测合并起来](https://patents.google.com/patent/CN117497134B/en) · CN117497134B | 申请团队为神经、内分泌和免疫通路分别设计网络，再将预测结果组合。 同族 89684684 [CN117497134A](https://patents.google.com/patent/CN117497134A/zh) CN202311532785.2A 对照公开与授权文本时，分别检查模型输入和融合方式。性能需查独立评测。 |

## 训练系统为什么分列

| 来源 | 能查到什么 |
| --- | --- |
| [用压力信号和相机记录背部取穴练习](https://patents.google.com/patent/CN114067625A/zh) · CN114067625A | 训练模型配有压力传感器和相机，帮助记录练习者选取的位置和动作。 同族 80231395  评估时可分别查看位置误差和动作记录。申请人按检索页英文名保留。 |
| [把实体针灸模型与虚拟模型对齐](https://patents.google.com/patent/CN111524433A/zh) · CN111524433A | 系统读取实体模型上的传感器，并将三维虚拟模型和实物对齐，用于混合现实训练。 同族 71910934  先看虚实模型能否对齐，再评估学员操作。申请人中文名仍待核实。 |
| [虚拟针灸训练怎样记录人体姿态和操作位置](https://patents.google.com/patent/CN111540263A/zh) · CN111540263A | 系统允许改变虚拟人体姿态，并按照控制器数据展示操作位置和方向。 同族 71978095  与同一天申请的混合现实系统有两名共同发明人，申请号和同族号不同。 |
| [针刺手法视频标注与教学评估表](https://doi.org/10.6084/m9.figshare.31878754.v1) | 四份表分列内部建模、外部验证和两类手法教学结果。可以核对训练与验证的区别，发布清单未确认提供原始视频。 |

2026 年 12 月 28 日核对。模型和数据只查阅发布说明、配置及文件目录。核实授权范围请查相关登记簿和权利人说明。

# English

## Comparing movements, EEG and brain imaging

[Simulation and assessment](2026-12-28-simulation.md#english) · [TCMLM](https://tcmlm.cn/en/)

Start with the person being measured. Finger sensors record the operator, while EEG and blood oxygen track the participant on different time scales. Check whether labels come from observations, questionnaires or another algorithm.

| Question | Start with | Check |
| --- | --- | --- |
| Decoding actions | [An action recognition method for manual acupuncture techniques using a tactile array finger cot](https://doi.org/10.1016/j.compbiomed.2022.105827) | [Modulation Effect of Acupuncture on Functional Brain Networks and Classification of Its Manipulation With EEG Signals](https://doi.org/10.1109/tnsre.2019.2939655) · Reference 8 in the tactile study leads to the EEG paper. The studies measure different people. |
| Comparing scores | [Spatiospectral Representation and Neural Decoding of Somatic Perception of Acupuncture Stimulations](https://doi.org/10.1109/jbhi.2025.3601173) | [Structured network representation of EEG-based brain state transition dynamics under acupuncture stimulation](https://doi.org/10.1016/j.neuroscience.2026.12.015) · State classification accuracy and agreement with an offline algorithm measure different targets. |
| Independent practitioners | [Inter-brain similarity and connectivity based on EEG hyperscanning during patient‒acupuncturist interactions](https://figshare.com/articles/dataset/Inter-brain_similarity_and_connectivity_based_on_EEG_hyperscanning_during_patient_acupuncturist_interactions/33286716/1) | [The increased inter-brain neural synchronization in prefrontal cortex between simulated patient and acupuncturist during acupuncture stimulation: Evidence from functional near-infrared spectroscopy hyperscanning](https://doi.org/10.1002/hbm.26120) · All 60 EEG dyads share one practitioner. The optical study is separate. |
| Available files | [Data from: An fMRI-based neural marker for migraine without aura](https://datadryad.org/dataset/doi:10.5061/dryad.2f82381) | [Data from: Modulation of functional activity and connectivity by acupuncture in patients with Alzheimer disease as measured by resting-state fMRI](https://datadryad.org/dataset/doi:10.5061/dryad.6r74j69) · One directory has a Word supplement. The other lists two time-specific archives. |

**Figure correction**　The [journal notice](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2021.773069/full) changes the comparator in supplementary figure S2A from rest to all controls.

## Movements, sensation and EEG labels

| Source | What to check |
| --- | --- |
| [An action recognition method for manual acupuncture techniques using a tactile array finger cot](https://doi.org/10.1016/j.compbiomed.2022.105827) | A tactile array finger cot recorded movements from 15 practitioners for classification from contact signals. |
| [Modulation Effect of Acupuncture on Functional Brain Networks and Classification of Its Manipulation With EEG Signals](https://doi.org/10.1109/tnsre.2019.2939655) | The study turns pairwise EEG phase synchrony into network features to distinguish two manipulation types in healthy participants. |
| [Acupuncture State Detection at Zusanli (ST-36) Based on Scalp EEG and Transformer](https://doi.org/10.1109/jbhi.2025.3540924) | A Transformer uses local and global features of scalp EEG from 28 healthy volunteers to distinguish stimulation states at ST36. |
| [Acupuncture Manipulation Analysis (AMA)](https://github.com/SHUTCM-tcme/AMA) · [b061d411c](https://github.com/SHUTCM-tcme/AMA/tree/b061d411c8181d8440445b6502904e5b6b6d99cf) | The software takes 3D trajectories of six finger joints. Users can review detected peaks and troughs before computing velocity, amplitude and cycle duration. The README identifies a copyright holder. No explicit open source licence was confirmed. Ask before reuse. The README identifies version 1.1 and Shanghai University of Traditional Chinese Medicine as the copyright owner. Only the documentation and directory were checked. |
| [Wenchao Tang](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) | Professor at Shanghai University of Traditional Chinese Medicine. He studies acupuncture measurement and is a corresponding author on TCM-3CEval and TCM-5CEval. 2027 catalogue, p. 8 (1005Z5). Academic track 03 focuses on intelligent analysis and applications of Chinese medicine information. |
| [Structured network representation of EEG-based brain state transition dynamics under acupuncture stimulation](https://doi.org/10.1016/j.neuroscience.2026.12.015) | A hidden Markov model represents EEG states during ST36 experiments as nodes with directed transitions. Agreement with offline labels was 86.25% for lifting and thrusting and 88.20% for rotation in held-out time segments. The reference labels were algorithmic. |
| [Spatiospectral Representation and Neural Decoding of Somatic Perception of Acupuncture Stimulations](https://doi.org/10.1109/jbhi.2025.3601173) | A Transformer decoded experimental states from separated spatial and spectral features. The highest reported accuracy was 95.71%. Check whether recordings from one participant can enter both sets. The score concerns the experimental classification task. |
| [Spatial-temporal representation of cortical neural activity evoked by acupuncture stimulation](https://doi.org/10.1007/s11571-025-10408-w) | The study identifies cortical hubs and analyses the timing and distance of signal propagation between regions. The findings concern parietal hubs and attenuation with distance. Distinguish scalp sensors from estimated cortical locations. |
| [Spatiotemporal Dynamics of Periodic and Aperiodic Brain Activity Under Peripheral Nerve Stimulation With Acupuncture](https://doi.org/10.1109/tnsre.2024.3492014) | The authors separate periodic rhythms from the aperiodic background and compare their spatial patterns. Compare alpha power with the left parietal background slope to see what total band power may obscure. |
| [Modulation of Spectral Power and Functional Connectivity in Human Brain by Acupuncture Stimulation](https://doi.org/10.1109/tnsre.2018.2828143) | Multichannel EEG from healthy participants supports comparisons of band power and connectivity between channels. The authors report small-world features in delta and alpha networks. Band strength and network efficiency describe different properties. |
| [WLPVG approach to the analysis of EEG-based functional brain network under manual acupuncture](https://doi.org/10.1007/s11571-014-9297-x) | The authors turn EEG series from 15 healthy participants into graphs to compare sub-band complexity during right ST36 stimulation. Review how the graph is constructed before comparing efficiency. Edges depend on the visibility rules. |
| [Latent Characteristics and Neural Manifold of Brain Functional Network Under Acupuncture](https://doi.org/10.1109/tnsre.2022.3157380) | Supervised ISOMAP reduces changing EEG networks to a few dimensions before recurrent classification of manual techniques. The embedding uses labels. Fit it separately inside each training fold during replication. |
| [Gating Attractor Dynamics of Frontal Cortex Under Acupuncture via Recurrent Neural Network](https://doi.org/10.1109/jbhi.2022.3158963) | The team combines ST36 EEG and recurrent models to examine a proposed role for the frontal cortex in routing information. Stable states in the model help interpret the hypothesis. Independent physiological evidence is needed to validate it. |
| [Influence of acupuncture of Zusanli (ST 36) on connectivity of brain functional network in healthy subjects](https://pubmed.ncbi.nlm.nih.gov/21942182/) | EEG from 22 scalp electrodes in nine healthy students was analysed across several thresholds for drawing connections. Report both sensor count and threshold. Thresholding changes how many connections survive. |
| [Review on characteristics of acupuncture-activated network regulatory effect based on brain connectomics](https://doi.org/10.13702/j.1000-0607.20210130) | This review organises connectivity studies by the location, conditions and timing of reported changes. Record observation windows and conditions before grouping studies by research question. |

## Microstates and controls

| Source | What to check |
| --- | --- |
| [The Temporal Dynamics of EEG Microstate Reveals the Neuromodulation Effect of Acupuncture With Deqi ](https://doi.org/10.3389/fnins.2021.715512) | The study follows EEG in 16 healthy participants across manipulation and tactile and resting controls. The reported probability of switching from B to C correlated with sensation ratings. Replication in other populations is needed. |
| [Acupuncture With deqi Modulates the Hemodynamic Response and Functional Connectivity of the Prefrontal-Motor Cortical Network](https://doi.org/10.3389/fnins.2021.693623) | A near-infrared study of 20 healthy participants compares prefrontal and motor responses across manipulation and control periods. The journal corrected the comparator in supplementary Figure S2A to all controls. The contrast extends beyond rest. |
| [Short-Term Longitudinal Study on Brain Network Informatics of Stroke Patients Under Acupuncture and Motor Imagery Intervention](https://doi.org/10.1109/jbhi.2025.3527074) | A short longitudinal stroke study combines EEG, near-infrared measurements and clinical scales. Align visits within each participant and report physiological signals and scale outcomes separately. |
| [Modulation of Brain Activities in Healthy Individuals by Acupuncture at Quchi (LI11)](https://doi.org/10.1007/s10548-024-01077-9) | The study compares four EEG microstates across four periods in groups of 16 and 18 participants. Duration, frequency and transitions describe different aspects of each state. |
| [Altered brain functional networks after Quchi (LI 11) acupuncture: An EEG analysis](https://doi.org/10.3233/thc-236037) | Power spectra and functional networks from the same EEG recordings are compared around LI11 stimulation. The study reports lower connectivity and efficiency on selected measures. Match bands and network definitions before comparing studies. |
| [The potential associations between acupuncture sensation and brain functional network: a EEG study](https://doi.org/10.1007/s11571-025-10233-1) | Thirty healthy participants provided sensation ratings alongside multichannel EEG. Insertion and retention were analysed separately. The reported sensation index was higher during insertion. Keep ratings, phases and prediction labels in separate fields. |
| [Multi-scale analysis of acupuncture mechanisms for motor and sensory cortex activity based on SEEG data](https://doi.org/10.1093/cercor/bhae127) | The study examines brain activity at several scales, from global organisation to interactions between motor and sensory areas. Global efficiency and local interactions answer different questions. Report the scale of each calculation. |
| [Neural oscillations during acupuncture imagery partially parallel that of real needling](https://doi.org/10.3389/fnins.2023.1123466) | Healthy volunteers watched videos of left and right KI3 stimulation. The study compares rhythms during imagery and actual stimulation. Distinguish watching, imagery and physical stimulation. Similar rhythms can have different origins. |
| [Acupuncture analgesia involves modulation of pain-induced gamma oscillations and cortical network connectivity](https://doi.org/10.1038/s41598-017-13633-4) | A double-blind crossover experiment compares subjective ratings, EEG oscillations and ECG under two acupuncture conditions during laser pain. Keep observations paired by participant and check condition order. |
| [Dynamic EEG network responses to acupuncture stimulation in patients with stroke: a neurophysiological study](https://doi.org/10.3389/fnins.2026.1946735) | The authors examine spectral power, synchronisation between channels and overall network structure in stroke participants. The reported changes concerned power and mean phase synchronisation. Changes in overall topology lacked statistical support. |
| [Brain-computer interfaces in acupuncture research: current evidence and methodological challenges](https://doi.org/10.3389/fbioe.2026.1977706) | A review of three databases through September 2026 proposes five levels for assessing observation, decoding and feedback in acupuncture research. The authors call for independent validation and prospective trials. Check whether a system actually uses feedback. |
| [Research status and prospects of electroencephalogram characteristics in acupuncture for cognitive dysfunction](https://doi.org/10.13703/j.0255-2930.20250814-k0004) | This review compares EEG rhythms, transient states and network measures in acupuncture studies of cognition. Keep cognitive scores and signal features separate and record follow-up duration. |
| [Discussion on the closed-loop regulation strategy for acupuncture "<i>Deqi</i>" based on brain-computer interface and its peripheral-central mechanisms](https://doi.org/10.13702/j.1000-0607.20260385) | The authors discuss links between subjective sensations, peripheral signals and brain activity and propose dynamic decoding studies. This is a research proposal. Consult device and independent test reports before drawing implementation conclusions. |
| [Toward precision acupuncture for depression: EEG microstate biomarkers and explainable machine learning for TECAS response](https://doi.org/10.1016/j.jad.2026.122550) | Researchers used baseline EEG and clinical features in 50 first-episode, drug-naive patients to study response after eight weeks of transcutaneous cranial and auricular stimulation. |

## Paired measurements and near-infrared signals

| Source | What to check |
| --- | --- |
| [Inter-brain similarity and connectivity based on EEG hyperscanning during patient‒acupuncturist interactions](https://figshare.com/articles/dataset/Inter-brain_similarity_and_connectivity_based_on_EEG_hyperscanning_during_patient_acupuncturist_interactions/33286716/1) · [Files](https://api.figshare.com/v2/articles/33286716) · [10.6084/m9.figshare.33286716.v1](https://doi.org/10.6084/m9.figshare.33286716.v1) | The study pairs one acupuncturist with 60 healthy volunteers for simultaneous EEG. The 60 dyads were assigned to real or sham stimulation. DataCite says CC BY 4.0. The Figshare API licence field was empty. Confirm rights before reuse. The listing names a preprocessed EEG archive. All 60 dyads share a practitioner, so transfer to new practitioners remains untested. |
| [The increased inter-brain neural synchronization in prefrontal cortex between simulated patient and acupuncturist during acupuncture stimulation: Evidence from functional near-infrared spectroscopy hyperscanning](https://doi.org/10.1002/hbm.26120) | Seventy healthy volunteers acting as patients interacted with one practitioner. The study compared inter-brain synchrony across two conditions. |
| [Analysis code and summary data: Shared and Differential Brain Responses to Adjacent Foot Yangming Acupoint Combinations](https://www.scidb.cn/detail?dataSetId=64aeb8e6b4cc4dc290acf54573c3cf46) · [10.57760/sciencedb.01c00](https://doi.org/10.57760/sciencedb.01c00) | ScienceDB lists analysis code and de-identified summary data comparing adjacent Foot Yangming point combinations. CC BY 4.0 on DataCite. Check dependencies separately. The deposit describes summaries. Check for participant-level measurements before attempting individual prediction. |
| [Methodological issues of the central mechanism of two classic acupuncture manipulations based on fNIRS: suggestions for a pilot study](https://doi.org/10.3389/fnhum.2022.1103872) | Near-infrared recordings from 30 healthy participants were used to compare two compound techniques, Shaoshanhuo and Toutianliang. Both differed from baseline. Their direct comparison showed no significant difference. Keep the two contrasts separate. |
| [The regulations on cortical activation and functional connectivity of the dorsolateral prefrontal cortex-primary somatosensory cortex elicited by acupuncture with reinforcing-reducing manipulation](https://doi.org/10.3389/fnhum.2023.1159378) | A near-infrared study in 35 healthy participants compares cortical responses and connectivity across three manual techniques. The authors report similar haemodynamic responses. Check the shared baseline and direct comparisons across conditions. |
| [Characteristic of motor-related cortical network during stimulating at the affected or bilateral limbs of stroke patients by acupuncture](https://doi.org/10.1016/j.brainresbull.2025.111393) | A stroke study compares motor-area signals and interactions between hemispheres under unilateral and bilateral conditions. Align records by the affected side. Check network outcomes and follow-up motor assessments separately. |
| [Cortical Network Response to Acupuncture and the Effect of the Hegu Point: An fNIRS Study](https://doi.org/10.3390/s19020394) | Near-infrared recordings from 11 healthy participants were analysed to compare cortical connections across frequency bands in a Hegu study. The analysis distinguishes two frequency bands. Preserve the ranges, preprocessing and connectivity method. |
| [The regulations on topological organization of prefrontal-sensorimotor cortical network elicited by tonifying and reducing manipulations of acupuncture: A graph theory analysis study based on fNIRS](https://doi.org/10.1016/j.neuroimage.2026.121726) | The study records functional near-infrared signals from 35 healthy participants under three conditions and compares network topology. |

## Imaging, supplements and files

| Source | What to check |
| --- | --- |
| [An fMRI-based neural marker for migraine without aura](https://doi.org/10.1212/wnl.0000000000008962) | Resting-state fMRI from 230 participants informed migraine classification. A separate analysis tracked marker changes around acupuncture. Study 4 reports 116 participants. Distinguish classification from correlation with symptom changes. Do not sum study counts without checking overlap. |
| [Data from: An fMRI-based neural marker for migraine without aura](https://datadryad.org/dataset/doi:10.5061/dryad.2f82381) · [Files](https://datadryad.org/api/v2/versions/32231/files) · [10.5061/dryad.2f82381](https://doi.org/10.5061/dryad.2f82381) | The Dryad deposit links to a machine learning paper. Its one listed file is a 493,920-byte Word supplement. CC0 1.0 in the record. Check privacy and research ethics conditions separately. Distinguish the study population from the file listing. This version lists no individual MRI scans. |
| [Modulation of functional activity and connectivity by acupuncture in patients with Alzheimer disease as measured by resting-state fMRI](https://doi.org/10.1371/journal.pone.0196933) | The study compares resting activity and functional connectivity in 14 participants with Alzheimer’s disease and 14 controls. Dryad lists archives for before and after stimulation. Pairing requires participant identifiers inside the files. |
| [Data from: Modulation of functional activity and connectivity by acupuncture in patients with Alzheimer disease as measured by resting-state fMRI](https://datadryad.org/dataset/doi:10.5061/dryad.6r74j69) · [Files](https://datadryad.org/api/v2/versions/19079/files) · [10.5061/dryad.6r74j69](https://doi.org/10.5061/dryad.6r74j69) | Dryad version 1 lists two RAR files for before and after stimulation, totalling 1,726,476,479 bytes. CC0 1.0 in the record. Check privacy and research ethics conditions separately. The baseline filename reads Befor_acupuncture.rar. The contents, participant counts and pairing keys were not inspected. |
| [From “Regulating Spirit” to Brain Networks: Clinical and Resting-State Connectivity Changes Following Baihui–Shenmen Acupuncture in Depression](https://figshare.com/articles/dataset/_b_From_Regulating_Spirit_to_Brain_Networks_Clinical_and_Resting-State_Connectivity_Changes_Following_Baihui_Shenmen_Acupuncture_in_Depression_b_/35117683/1) · [Files](https://api.figshare.com/v2/articles/35117683) · [10.6084/m9.figshare.35117683.v1](https://doi.org/10.6084/m9.figshare.35117683.v1) | Eighty patients with a first episode of depression were allocated equally to two arms. Forty healthy controls were recruited separately. The deposit lists one spreadsheet. DataCite says CC BY 4.0. The Figshare API licence field was empty. Confirm rights before reuse. The comparison cohort was recruited separately. No raw scans are listed. The authors caution that baseline separation was unsupported. |
| [Spatial Information of Somatosensory Stimuli in the Brain: Multivariate Pattern Analysis of Functional Magnetic Resonance Imaging Data](https://doi.org/10.1155/2020/8307580) | Multivoxel pattern analysis tests whether brain responses distinguish stimulus locations across different sensory modalities. Location and stimulus type can both affect decoding. Examine confusion patterns separately for each modality. |
| [Graded brain fMRI response to somatic and visual acupuncture stimulation](https://doi.org/10.1093/cercor/bhad364) | Twenty-four healthy participants completed physical and visual conditions at three levels during functional MRI. The visual condition lacked concurrent manual stimulation. Match sensory, visual and intensity conditions when reading the maps. |
| [The Status of the Quality Control in Acupuncture-Neuroimaging Studies](https://doi.org/10.1155/2016/3685785) | The review examines PubMed literature from 1995 to 2014 for participant, practitioner and procedural controls in acupuncture imaging. Check procedural reporting before comparing results from imaging studies. |
| [Integration patterns of functional brain networks can predict the response to abdominal acupuncture in patients with major depressive disorder](https://doi.org/10.1016/j.neuroscience.2024.10.002) | Forty-six women were allocated to real or sham acupuncture with common background medication. The analysis examines within-network and between-network integration. The groups contained 22 and 24 participants. Prediction of individual change needs different validation from group comparisons. |
| [Neural Biomarkers for Identifying Atopic Dermatitis and Assessing Acupuncture Treatment Response Using Resting-State fMRI](https://doi.org/10.2147/jaa.s454807) | The study examines itch-related imaging features in 41 participants with atopic dermatitis and 40 healthy controls. Disease classification and response grouping involve different subsets. Check sample counts for each analysis. |
| [Revealing the Neural Mechanism Underlying the Effects of Acupuncture on Migraine: A Systematic Review](https://doi.org/10.3389/fnins.2021.674852) | This review covers roughly a decade of neuroimaging work on migraine and acupuncture across several analysis methods. The authors call for cross-validation across modalities. Check for shared participants between studies. |
| [Localization of brain networks activated by acupuncture at anatomically adjacent acupoints in healthy participants: neuroimaging evidence and implications for migraine and stroke](https://doi.org/10.3389/fnins.2025.1740153) | The study maps ST36 and GB34 to functional networks and compares them with canonical networks and neurotransmitter distributions. Keep spatial correspondence with reference maps distinct from direct measurements in participants. |
| [Brain Mechanism of Acupuncture Treatment of Chronic Pain: An Individual-Level Positron Emission Tomography Study](https://doi.org/10.3389/fneur.2022.884770) | A randomised study of 42 participants examines multivariate prediction from PET metabolic patterns over three cycles. The pooled model reports an R² of 0.25. This is a continuous-outcome metric and cannot be read as classification accuracy. |
| [Functional brain alterations associated with acupuncture for chronic pain: a scoping review of fMRI studies](https://doi.org/10.3389/fnins.2026.1819418) | The review searched eight databases through 27 March 2025 for fMRI studies of acupuncture in chronic pain. The authors used STRICTA to evaluate reporting. Extract control conditions and acquisition windows separately. |
| [Coordinate-based (ALE) meta-analysis of acupuncture for musculoskeletal pain](https://doi.org/10.3389/fnins.2022.906875) | A coordinate-based analysis tests convergence across 183 activation foci from 15 imaging studies of musculoskeletal pain. The 183 foci are locations. Record participant counts separately and check whether studies reused cohorts. |

## Teams in Tianjin and Chengdu

| Source | What to check |
| --- | --- |
| [Haitao Yu](https://seea.tju.edu.cn/info/1013/1594.htm) | His projects include dynamic modelling of brain activity, measurement of manual techniques and coding of ST36-related neural signals. Follow the work from network analysis to spectral features and reference labels for state prediction. The faculty profile also documents visiting research. |
| [Jiang Wang](https://seie.tju.edu.cn/info/1032/25102.htm) | His research includes modelling neural systems and examining how intrinsic neuronal properties influence the encoding of acupuncture signals. The department lists a 2015–2018 project on neural encoding. Compare the modelling tasks in his papers and patents. |
| [Bin Deng](https://seea.tju.edu.cn/info/1384/4881.htm) | His control engineering work includes acupuncture techniques and neural encoding across several time scales. Compare the patent on manual skills and sensor readings with his EEG network studies. |
| [Xile Wei](https://seea.tju.edu.cn/info/1013/1514.htm) | His work in measurement and neural signals includes a project on the role of firing history in encoding acupuncture responses. The department lists him second on the project. Check author and inventor order independently. |
| [Xiaopeng Si](https://mstu.tju.edu.cn/info/1221/3371.htm) | His work covers brain signal recognition, neural engineering education, near-infrared responses and EEG microstates during acupuncture. The school lists further study, university teaching including at Henan University of Science and Technology, and medical technology jobs. Cohort sizes and placement rates are unavailable. |
| [Dong Ming](https://mstu.tju.edu.cn/info/1193/1324.htm) | His profile lists leadership in brain–computer interaction and intelligent medical engineering. His co-authored papers examine EEG and haemodynamic changes during acupuncture. The studies record EEG microstates and near-infrared responses separately. Co-authorship documents collaboration. Supervision and admissions require separate evidence. |
| [Fang Zeng](https://www.cdutcm.edu.cn/info/1004/1005.htm) | Professor, doctoral supervisor, and president of Chengdu University of Traditional Chinese Medicine. Works on acupuncture effects and AI-assisted clinical decisions, including large models for acupoint combination. |

## Instrumentation, sensing and models

| Source | What to check |
| --- | --- |
| [FPGA analysis of neural signals during acupuncture](https://patents.google.com/patent/CN105160205A/es) · CN105160205A | The Tianjin University filing describes a programmable hardware platform for analysing neural encoding during acupuncture. Family 54801061 [CN105160205B](https://patents.google.com/patent/CN105160205B/zh) CN201510582631.3A The application and grant share a filing number. Check the experiment separately for signal provenance. |
| [Combining movement and local sensor readings](https://patents.google.com/patent/CN107153760A/zh) · CN107153760A | The design links manual movements with temperature, blood flow and muscle signals and describes a feedback device. Family 59793529 [CN107153760B](https://patents.google.com/patent/CN107153760B/zh) CN201710306897.4A Separate operator movements from physiological responses and check how their timestamps align. |
| [An electroacupuncture device with simulated manual motion](https://patents.google.com/patent/CN116807873A/zh) · CN116807873A | The filing describes a design that combines rotation with electrical stimulation as two distinct inputs. Family 88111585  Check whether studies report motion and electrical parameters separately. Performance requires independent testing. |
| [Coordinating an acupuncture MRI experiment](https://patents.google.com/patent/CN103784143A/zh) · CN103784143A | The application describes MRI acquisition, stimulus output, audiovisual monitoring and data analysis in one research system. Family 50660508  Compare event timing with MRI acquisition in research papers. The filing describes equipment. |
| [KAIST electroacupuncture feedback system](https://patents.google.com/patent/KR20140102879A/ko) · KR20140102879A | The Korean application describes sensing electrodes and a controller that uses physiological signals for feedback. Family 51747452  The source uses a broad biosignal category. Verify the input before classifying the device as EEG-based. |
| [A patent proposal for EEG feature scoring and feedback](https://patents.google.com/patent/CN120617053A/zh) · CN120617053A | The application describes extracting EEG features, assigning candidate scores and updating them using feedback. Family 96962338  Distinguish the proposed scores from independent evaluation. The applicant name follows the index. |
| [Combining neural models of several physiological pathways](https://patents.google.com/patent/CN117497134B/en) · CN117497134B | The inventors propose separate neural models for nervous, endocrine and immune pathways and combine their predictions. Family 89684684 [CN117497134A](https://patents.google.com/patent/CN117497134A/zh) CN202311532785.2A Compare inputs and fusion across the application and grant. Independent evaluation is needed for performance claims. |

## Distinguishing training systems

| Source | What to check |
| --- | --- |
| [Pressure and camera data in back-point localisation training](https://patents.google.com/patent/CN114067625A/zh) · CN114067625A | A back simulator uses pressure sensors and a camera to record site selection and movement. Family 80231395  Evaluate location error separately from movement records. The applicant name follows the English index. |
| [Registering a physical simulator to a virtual model](https://patents.google.com/patent/CN111524433A/zh) · CN111524433A | The design registers a virtual 3D model to a physical simulator with sensors for mixed-reality practice. Family 71910934  Check registration quality before evaluating learners. The original Chinese applicant name remains unconfirmed. |
| [Body pose and position in virtual acupuncture training](https://patents.google.com/patent/CN111540263A/zh) · CN111540263A | A virtual trainer varies body pose and displays the position and direction of a tracked controller. Family 71978095  A mixed-reality filing from the same day shares two inventors. The application and family numbers differ. |
| [Acupuncture skill annotations and teaching outcomes](https://doi.org/10.6084/m9.figshare.31878754.v1) | Four tables separate internal development, external validation and teaching outcomes for two techniques. Availability of the original videos is unconfirmed. |

Checked on 28 December 2026 using public descriptions, configurations and file listings. Consult the relevant registers and rights holders for legal status and permissions.
