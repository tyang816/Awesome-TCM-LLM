# 中药材识别模型在看哪里？

[English](#english) · [研究任务](../../README.md) · [MedChatZH](2026-12-27-medchatzh.md)

从药材图像到中医问诊，七个问题帮你核对论文、标注、权重和版本。

| 研究问题 | 怎样核对 | 原始出处 |
|---|---|---|
| 药材认对了，模型也看对部位了吗？ | 四种蓼科药材上，分类分数很高时，热图仍可能漏看形成层周围的区域。 先看分区标注，再按架构、种子和折次选权重。 | [论文](https://doi.org/10.1016/j.engappai.2026.116929) · [分区标注](https://doi.org/10.5281/zenodo.23913572) · [模型权重](https://doi.org/10.5281/zenodo.23934271) |
| 图像数等于独立样本数吗？ | 根横切面研究把约 800 张图扩充到约 3,200 张。 同一原图的变体应放在同一组。双面拍摄和批次采样也要按原样本分组。 | [横切面](https://doi.org/10.3389/fpls.2023.1169709) · [白芍双面](https://doi.org/10.1016/j.foodchem.2023.136169) · [粉末批次](https://doi.org/10.1016/j.jpha.2025.101474) |
| 怎样核对图像任务的范围？ | 积雪草按叶片状态分组，孟加拉国资料按物种分组，印度中部研究还描述了健康状态。 先列物种，再列状态，查哪些组合确实有图。 | [积雪草第 2 版](https://doi.org/10.17632/hrx2kgphy5.2) · [孟加拉国第 1 版](https://doi.org/10.17632/cwws6tcws2.1) · [印度中部](https://doi.org/10.1016/j.dib.2025.112154) |
| 加光谱以后怎么比？ | 先在同一批次比较照片、光谱和两者合用。 分开报告分类和定量误差，再核实平均成绩是否混入其他作物。 | [八类对比](https://doi.org/10.1016/j.saa.2025.127289) · [酸枣仁](https://doi.org/10.1016/j.saa.2026.129137) · [多任务均值](https://doi.org/10.1016/j.aca.2019.08.026) |
| 问诊回答、解释评分和标签可靠性怎么区分？ | MedChatZH 研究问诊对话。另一项研究请 24 位临床读者评价解释。 舌象评测还要核对参考答案如何得到。三项工作不能共用一个成绩。 | [MedChatZH](https://doi.org/10.1016/j.compbiomed.2024.108290) · [解释评分](https://doi.org/10.5281/zenodo.23256175) · [舌象审查](https://doi.org/10.5281/zenodo.23438488) |
| 复现实验要拿哪些文件？ | 模型代码、排序分数和论文里的统计结果各有用途。 先确认能否取得原数据和权重，再决定能复算到哪一步。 | [药材视觉代码](https://doi.org/10.5281/zenodo.23934212) · [CFHR-TCM](https://doi.org/10.5281/zenodo.18503070) · [SafeKG](https://doi.org/10.5281/zenodo.25538938) |
| 古籍原图与转录如何对读？ | 图说、行间注和异体字在连读文本里容易混在一起。 用馆藏号找到原图，再标明引文所据版本。部分转录要另记缺页。 | [眼科图说](https://doi.org/10.5281/zenodo.25695743) · [分类与小注](https://doi.org/10.5281/zenodo.25687034) · [部分转录](https://doi.org/10.5281/zenodo.25686235) |

### 继续找资料

- **图像、光谱与药材鉴别**
  - [复杂背景下，模型能认出哪些有毒中药](https://doi.org/10.1371/journal.pone.0344262) · 查看错分的近似品，再核对每类有多少测试图。照片分类不能判断药材能否安全使用。
  - [药材磨成超细粉后，还能看出原料吗](https://doi.org/10.1016/j.jpha.2025.101474) · 同一批粉末拍出的照片很相似。先看训练和测试有没有按批次隔开。
  - [Herbify 如何合并两类识别药用植物的模型](https://doi.org/10.1186/s13007-025-01421-5) · 分别看两套数据清理前后保留了哪些植物，再比较单个模型与组合结果。
  - [识别药用叶片时，模型在看哪里](https://doi.org/10.1007/s40199-026-00624-y) · 把热图与叶缘、叶脉和背景对照，看看分类器是否依赖拍摄环境。
  - [把近红外光谱和外观照片配对，能分清相似药材吗](https://doi.org/10.1016/j.saa.2025.127289) · 先确认光谱与照片来自同一份样品，再看换仪器或光源后的验证。
  - [酸枣仁真伪鉴别与质量估计分别怎么做](https://doi.org/10.1016/j.saa.2026.129137) · 分类在本研究中达到 100%，定量估计仍要单看预测误差和浓度范围。
  - [用近红外高光谱图像区分石斛种类](https://doi.org/10.3390/s25185625) · 引用结果时写清使用哪组数据，尤其留意预测集包含哪些品种。
  - [101 批菊花怎样区分七个品种](https://doi.org/10.1016/j.talanta.2026.130215) · 按品种核对批次数，避免样本最多的类别掩盖少数品种的错误。
  - [印度中部药用植物叶片图像收了什么](https://doi.org/10.1016/j.dib.2025.112154) · 先查每种植物是否都有两类状态，再决定能否用同一批样本做两项任务。
  - [如何让网络留意药用花卉之间的细微差别](https://doi.org/10.3934/mbe.2023671) · 分别对照原网络、加入注意力的网络和调参后的网络，才能判断收益来自哪里。
  - [用根的横切面区分两种鹅绒藤属植物](https://doi.org/10.3389/fpls.2023.1169709) · 扩充图片不会增加独立根样本。核对同一原图的变体有没有跨训练集和测试集。
  - [积雪草叶片图像是怎样采集和分组的](https://doi.org/10.1016/j.dib.2024.111150) · 下载前对照关联数据的版本和目录，单独统计三组，留意干燥状态和病害标签的区别。
  - [显微镜下，石细胞能帮忙识别哪些中药粉末](https://doi.org/10.1097/md.0000000000034085) · 模型看到的是被挑出的细胞。评估整份粉末时，还要考虑找不到典型细胞的样本。
  - [七种卷积网络如何识别 30 种药用植物](https://doi.org/10.1016/j.heliyon.2023.e23655) · 同为 30 类的图像库，物种名单也可能不同。比较结果前先对齐物种和测试集。
  - [孟加拉国药用植物图像如何按物种分组](https://doi.org/10.1016/j.dib.2023.109211) · 按论文名单和数据目录逐类核对。图片数相同也可能来自不同数量的植株。
  - [高光谱图像中，哪些波长对分类有帮助](https://doi.org/10.1016/j.aca.2019.08.026) · 文中的 96.72% 是跨任务均值。引用药材结果时需回到对应实验表。
  - [怎样识别地榆炭炒制程度](https://doi.org/10.1016/j.jpba.2026.117786) · 文中的满分来自特定样本。先看阶段怎样划分、有没有用另一批原料验证。
  - [白芍产地识别，拍一面和拍两面差多少](https://doi.org/10.1016/j.foodchem.2023.136169) · 同一片白芍的两面应当一起分组，再检查跨产地、批次和年份的表现。
  - [日本栽培芍药的元素组成有什么差别](https://doi.org/10.1248/cpb.c17-00729) · 两组数量差异较大，先核对种植条件和样品处理，再解释聚类差异。
  - [茯苓粉末中不同菌丝的红外信号有什么差别](https://doi.org/10.1016/j.saa.2014.03.010) · 区分同一药材内的组织差异和不同药材间的物种差异，避免误读三类的含义。
  - [红外成像如何分辨混合粉末中的成分](https://doi.org/10.1177/00037028231170597) · 信号分布图能帮助定位成分。要估算整份样品比例，还需单独核实定量方法。
  - [怎样对照青葙子和五种易混品](https://doi.org/10.1016/j.jpba.2022.114802) · 逐种查哪一项特征能区分哪一对样品，留意规则对未收录混淆品的适用范围。
  - [药材煎过以后，哪些显微特征还看得见](https://doi.org/10.1002/jemt.22228) · 叶片、根和残渣分开看。完整药材的鉴别特征未必在残渣中保存。
  - [药材认对了，模型看的部位也对吗](https://doi.org/10.1016/j.engappai.2026.116929) · 同时检查随机化对照和拍摄条件。论文编入 2027 年 2 月卷，DOI 于 2026 年 12 月登记。
  - [积雪草叶片图像数据第 2 版](https://doi.org/10.17632/hrx2kgphy5.2) · 按版本 DOI 下载。训练前查找近重复图像，记录每类实际可读的文件数。
  - [孟加拉国十种药用植物图像第 1 版](https://doi.org/10.17632/cwws6tcws2.1) · 先核对文件夹拼写和物种别名。论文标注的总数与本地解压后的可用数分别记录。
  - [复核药材分类热图的实验代码](https://doi.org/10.5281/zenodo.23934212) · 先从关联记录取得分区标注和权重，再按实验表核对架构与折次。
  - [药材横切面分类模型的 150 份权重](https://doi.org/10.5281/zenodo.23934271) · 对应论文表 6。按架构、配置、种子和折次选文件，测试时沿用该折的数据划分。
- **辨证、问诊与术语**
  - [怎样把辨证知识写进分类模型](https://doi.org/10.1016/j.artmed.2023.102739) · 查看哪些标签在预测时已知，以及规则和测试标签是否由同一批资料整理。
  - [从病历原文判断阴虚和阳虚](https://doi.org/10.1016/j.cmpb.2018.10.011) · 复现前查病历里有没有直接写出证型，并确认同一患者的多次记录如何分组。
  - [症状经常一起出现，能说明什么](https://doi.org/10.1016/j.artmed.2007.10.004) · 分开记录模型找到的症状群和研究者事后给出的证型解释。
  - [从面照和舌照预测处方中出现的药名](https://doi.org/10.1016/j.compbiomed.2024.107920) · 核对真实图像与生成的处方数据如何配对。药名重合率不能衡量用药是否合适。
  - [各地中医文本分布不同时，联邦学习表现如何](https://doi.org/10.3390/e26100871) · 分别看各参与方的类别比例和测试成绩。平均值可能掩盖少数参与方的下降。
  - [舌照和口腔微生物能提供哪些不同信息](https://doi.org/10.1186/s13020-025-01118-w) · 评估舌象预测时，先核查分组标准是否已经包含同一舌象。预印本与期刊论文按同一研究追踪。
  - [CFHR-TCM 怎样利用症状与药物的共现关系](https://doi.org/10.7717/peerj-cs.4146) · 先查共现统计是否只使用训练集。名单重合程度不能回答处方的临床效果。
  - [怎样把证候和方剂的关系写成数学模型](https://doi.org/10.1016/j.dcmed.2026.08.001) · 逐项区分人为给定的变量、模拟得到的变化和来自实际观测的指标。
  - [同一个中医术语在不同地区如何翻译](https://doi.org/10.1038/s41598-026-73832-w) · 先看是否找到合适术语，再看译文是否用了它。两个阶段的分母分别统计。
  - [24 位临床读者如何给 AI 辨证解释打分](https://doi.org/10.5281/zenodo.23256175) · 同一位读者会多次打分。分析时保留读者和病例编号，病例原文需另查 TCM-SD。
  - [SafeKG 如何统计知识图谱遗漏的信息](https://doi.org/10.5281/zenodo.25538938) · 档案不提供完整图谱和模型权重。复算已有分数和重训模型需要的材料不同。
  - [用六个维度模拟证候随时间变化](https://doi.org/10.5281/zenodo.24296557) · 这些案例用于解释模型假设。复算时记录初始条件和代码版本，避免当作真实随访。
  - [CFHR-TCM 的共现特征实验代码](https://doi.org/10.5281/zenodo.18503070) · 以归档版本为准，分别核实训练数据许可、词表与候选列表长度。
  - [支持地区用词差异的中医术语翻译资料](https://doi.org/10.5281/zenodo.22712269) · 按地区和任务核对样例，另查外部词表的使用条件。
  - [评估舌诊模型时，答案里是否已经包含舌象](https://doi.org/10.5281/zenodo.23438488) · 区分没有说明独立性和已经证实标签重复。试验样本不能代表整个 TongueBench。
  - [怎样把辨证推理写成可逐条检查的规则](https://doi.org/10.5281/zenodo.18274440) · 先标出哪些关系由作者定义，再找独立验证材料。可读的推理链本身不能证明判断可靠。
- **教学与文献研究**
  - [面向中医学生和从业者的智能学习环境](https://doi.org/10.25955/35386882.v1) · 2026 年是存档年份。引用原会议请用 2008 年，并区分会议论文、演示稿和后续同题研究。
  - [课堂上如何把穴位和解剖位置放在一起看](https://doi.org/10.1016/j.wneu.2020.02.001) · 文章展示教学功能。判断学习效果还需查看是否有对照组和独立测验。
  - [早期针灸专家系统如何组织教学材料](https://doi.org/10.1007/s10916-010-9647-0) · 可按输入、检索、展示三个环节梳理早期教学软件。文章没有给出当前软件的可用性保证。
  - [1949 年以来中医药教育政策关注什么](https://doi.org/10.3389/fpubh.2025.1692198) · 先核对作者如何选取政策文件和划分年代，再与自动主题分析结果对读。
  - [用主题模型梳理中医药教育政策](https://doi.org/10.2196/72660) · 主题变化能反映文件关注点。判断教学成效还需要学生或院校层面的数据。
  - [穴位注射研究的文献计量复算脚本](https://doi.org/10.5281/zenodo.22094154) · 存档没有附 Web of Science 原始导出。复现时记录检索日期和数据库权限。
  - [中医古籍计算研究手册草稿](https://doi.org/10.5281/zenodo.25245807) · 目录规划和已完成章节要分开看，项目提到的 597 部书是目标范围。
- **千叶大学馆藏**
  - [千叶大学藏《天刑秘录／锁阴治验》转录本](https://doi.org/10.5281/zenodo.25696013) · 区分两篇的内题与落款。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《眼科一家言》转录本](https://doi.org/10.5281/zenodo.25695743) · 图说与医案分开标注。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《田子养生诀》转录本](https://doi.org/10.5281/zenodo.25695033) · 卷末有 1826 和 1849 两处纪年。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《医官玄稿》转录本](https://doi.org/10.5281/zenodo.25692098) · 三卷分装五册，引用时同时标卷和册。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《医戒》转录本](https://doi.org/10.5281/zenodo.25691562) · 引用时分清原作者、译者和 1849 年版本。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《眼科启蒙》转录本](https://doi.org/10.5281/zenodo.25688663) · 1824 年见于序文。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《医事捷径》转录本](https://doi.org/10.5281/zenodo.25688096) · 对照原图里的双行小字。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《眼科复古》转录本](https://doi.org/10.5281/zenodo.25687034) · 保留行间小注和正文的区别。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《温故知新医学范》转录本](https://doi.org/10.5281/zenodo.25686235) · 书影数量不能当作已转录页数。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《眼科辑要》转录本](https://doi.org/10.5281/zenodo.25685321) · 分清 1827 年自序和 1864 年抄写记录。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《眼科守株》转录本](https://doi.org/10.5281/zenodo.25684464) · 对照 1824 年题记与正文。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《银海金针眼科新说》转录本](https://doi.org/10.5281/zenodo.25653316) · 卷首另题《眼科新说》。 AI 辅助转录，引用请对照原图。
  - [千叶大学藏《猫瞳宽窄辨》转录本](https://doi.org/10.5281/zenodo.25649227) · 卷末追考可用于核对引文异同。 AI 辅助转录，引用请对照原图。

### 古籍有哪些修订？

- [千叶大学藏《生生堂醫譚》转录本](https://doi.org/10.5281/zenodo.25649679) → [0.2.1](https://doi.org/10.5281/zenodo.25696048) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [千叶大学藏《北山醫話》转录本](https://doi.org/10.5281/zenodo.25429864) → [0.2.1](https://doi.org/10.5281/zenodo.25695627) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [千叶大学藏《醫事啓源》转录本](https://doi.org/10.5281/zenodo.25427234) → [0.2.1](https://doi.org/10.5281/zenodo.25695676) · 0.2.1 版按原图校订 2 处。引用时请注明所用版本。
- [千叶大学藏《斥醫斷》转录本](https://doi.org/10.5281/zenodo.25649831) → [0.2.1](https://doi.org/10.5281/zenodo.25696078) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [千叶大学藏《桑韓鏘鏗錄醫譚》转录本](https://doi.org/10.5281/zenodo.25465202) → [0.2.2](https://doi.org/10.5281/zenodo.25693015) · 0.2.2 版按原图校订 1 处。引用时请注明所用版本。
- [千叶大学藏《仲景十二法考》转录本](https://doi.org/10.5281/zenodo.25419493) → [0.2.1](https://doi.org/10.5281/zenodo.25692175) → [0.2.2](https://doi.org/10.5281/zenodo.25694962) · 0.2.1 版按原图校订 6 处，0.2.2 版修复 PDF 中“口”字的复制与搜索。引用时请注明所用版本。
- [千叶大学藏《医学玄旨》数字转录本](https://doi.org/10.5281/zenodo.25432088) → [0.2.1](https://doi.org/10.5281/zenodo.25695958) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [千叶大学藏《脉学辑要》数字转录本](https://doi.org/10.5281/zenodo.25465224) → [0.2.1](https://doi.org/10.5281/zenodo.25695866) · 0.2.1 版按原图校订 7 处。引用时请注明所用版本。
- [千叶大学藏《伤寒金匮药方分量考》转录本](https://doi.org/10.5281/zenodo.25426538) → [0.2.1](https://doi.org/10.5281/zenodo.25695559) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《医学小鉴集》转录本](https://doi.org/10.5281/zenodo.24812477) → [0.2.1](https://doi.org/10.5281/zenodo.25691334) · 0.2.1 版按原图校订 2 处。引用时请注明所用版本。
- [京都藏《医方内外集》转录本](https://doi.org/10.5281/zenodo.24812522) → [0.2.1](https://doi.org/10.5281/zenodo.25691296) · 0.2.1 版按原图校订 5 处。引用时请注明所用版本。
- [京都藏《医书杂记》转录本](https://doi.org/10.5281/zenodo.24787735) → [0.3.1](https://doi.org/10.5281/zenodo.25692172) · 0.3.1 版按原图校订 2 处。引用时请注明所用版本。
- [京都藏《庚午医案会集》转录本](https://doi.org/10.5281/zenodo.24812456) → [0.2.1](https://doi.org/10.5281/zenodo.25691421) · 0.2.1 版按原图校订 8 处。引用时请注明所用版本。
- [京都藏《医道》转录本](https://doi.org/10.5281/zenodo.24395906) → [0.2.1](https://doi.org/10.5281/zenodo.25692850) → [0.2.2](https://doi.org/10.5281/zenodo.25693147) · 0.2.1 版按原图校订 1 处，0.2.2 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《医案》转录本](https://doi.org/10.5281/zenodo.24403029) → [0.2.1](https://doi.org/10.5281/zenodo.25695219) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《医事难问附治验一条》转录本](https://doi.org/10.5281/zenodo.24402741) → [0.2.1](https://doi.org/10.5281/zenodo.25693967) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《永禄投剂录》转录本](https://doi.org/10.5281/zenodo.24812207) → [0.2.1](https://doi.org/10.5281/zenodo.25691693) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《卧牛医案·医案篇》转录本](https://doi.org/10.5281/zenodo.24410001) → [0.2.1](https://doi.org/10.5281/zenodo.25694276) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《口病疗法秘传书》转录本](https://doi.org/10.5281/zenodo.24812284) → [0.2.1](https://doi.org/10.5281/zenodo.25691530) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《孔乐实症考学》转录本](https://doi.org/10.5281/zenodo.24812181) → [0.2.1](https://doi.org/10.5281/zenodo.25691771) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《眼科五禽斋方矩》转录本](https://doi.org/10.5281/zenodo.24812225) → [0.2.1](https://doi.org/10.5281/zenodo.25691670) · 0.2.1 版按原图校订 5 处。引用时请注明所用版本。
- [京都藏《儿玉流目疗法》转录本](https://doi.org/10.5281/zenodo.24812239) → [0.2.1](https://doi.org/10.5281/zenodo.25691550) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《今时医谈热痫略钞》转录本](https://doi.org/10.5281/zenodo.24440356) → [0.2.1](https://doi.org/10.5281/zenodo.25695323) · 0.2.1 版按原图校订 2 处。引用时请注明所用版本。
- [京都藏《岁集壬戌杂记》转录本](https://doi.org/10.5281/zenodo.24789381) → [0.2.1](https://doi.org/10.5281/zenodo.25692033) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《见宜翁医按》转录本](https://doi.org/10.5281/zenodo.24399747) → [0.2.1](https://doi.org/10.5281/zenodo.25694465) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《诸说纷纷录》转录本](https://doi.org/10.5281/zenodo.24812642) → [0.2.1](https://doi.org/10.5281/zenodo.25691203) · 0.2.1 版按原图校订 10 处。引用时请注明所用版本。
- [京都藏《诊极图说》转录本](https://doi.org/10.5281/zenodo.24405227) → [0.2.1](https://doi.org/10.5281/zenodo.25695106) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《仁术楼治验·上卷》转录本](https://doi.org/10.5281/zenodo.24410248) → [0.2.1](https://doi.org/10.5281/zenodo.25693893) · 0.2.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《癫痫狂经验编》转录本](https://doi.org/10.5281/zenodo.24404218) → [0.2.1](https://doi.org/10.5281/zenodo.25693112) · 0.2.1 版按原图校订 8 处。引用时请注明所用版本。
- [京都藏《芳翁医谈》转录本](https://doi.org/10.5281/zenodo.24404044) → [0.2.1](https://doi.org/10.5281/zenodo.25693650) · 0.2.1 版按原图校订 2 处。引用时请注明所用版本。
- [京都藏《药笼修治摘要》转录本](https://doi.org/10.5281/zenodo.24812762) → [0.2.1](https://doi.org/10.5281/zenodo.25691188) · 0.2.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《老柳原先生医谈并治验》转录本](https://doi.org/10.5281/zenodo.24812171) → [0.3.1](https://doi.org/10.5281/zenodo.25691873) · 0.3.1 版按原图校订 3 处。引用时请注明所用版本。
- [京都藏《左传医事拔钞》转录本](https://doi.org/10.5281/zenodo.24785296) → [0.3.1](https://doi.org/10.5281/zenodo.25692213) · 0.3.1 版按原图校订 1 处。引用时请注明所用版本。
- [京都藏《大须真福寺所藏故纸中涉医事者抄写》转录本](https://doi.org/10.5281/zenodo.24442277) → [0.2.1](https://doi.org/10.5281/zenodo.25695706) · 0.2.1 版按原图校订 6 处。引用时请注明所用版本。

核对日期为 2026-12-28。

## English

[Research tasks](../../README_EN.md) · [MedChatZH](2026-12-27-medchatzh.md#english)

### Seven checks for image, text and model evidence in Chinese medicine

| Research question | What to check | Primary sources |
|---|---|---|
| Did the classifier use the right tissue? | A high classification score can coexist with missed regions around the cambium in four Polygonaceae materials. Inspect zone masks and match weights by architecture, seed and fold. | [Study](https://doi.org/10.1016/j.engappai.2026.116929) · [Zone masks](https://doi.org/10.5281/zenodo.23913572) · [Weights](https://doi.org/10.5281/zenodo.23934271) |
| How many independent samples are there? | About 800 cross-section photographs became roughly 3,200 augmented images. Keep variants together. Group both views of a slice and repeated batch measurements by source. | [Cross sections](https://doi.org/10.3389/fpls.2023.1169709) · [Two views](https://doi.org/10.1016/j.foodchem.2023.136169) · [Powder batches](https://doi.org/10.1016/j.jpha.2025.101474) |
| What does each image collection cover? | One collection groups Centella leaves by condition, another distinguishes species in Bangladesh, and a third documents health in central India. Map species to conditions and check which combinations actually have examples. | [Centella v2](https://doi.org/10.17632/hrx2kgphy5.2) · [Bangladesh v1](https://doi.org/10.17632/cwws6tcws2.1) · [Central India](https://doi.org/10.1016/j.dib.2025.112154) |
| What does spectroscopy add? | Compare photographs, spectra and their combination on the same batches. Report classification and quantitative errors separately. Check whether averages cover other crops. | [Eight classes](https://doi.org/10.1016/j.saa.2025.127289) · [Seed quality](https://doi.org/10.1016/j.saa.2026.129137) · [Task averages](https://doi.org/10.1016/j.aca.2019.08.026) |
| What do consultations, ratings and labels measure? | MedChatZH studies consultation dialogues. A separate project asks 24 clinicians to rate explanations. For tongue images, inspect how reference labels were made. Keep the three outcomes separate. | [MedChatZH](https://doi.org/10.1016/j.compbiomed.2024.108290) · [Ratings](https://doi.org/10.5281/zenodo.23256175) · [Label review](https://doi.org/10.5281/zenodo.23438488) |
| Which files support replication? | Model code, ranking scores and published results support different checks. Verify access to primary data and weights before defining what you can reproduce. | [Vision code](https://doi.org/10.5281/zenodo.23934212) · [CFHR-TCM](https://doi.org/10.5281/zenodo.18503070) · [SafeKG](https://doi.org/10.5281/zenodo.25538938) |
| How do you check a transcription? | Captions, interlinear notes and variant characters can blur together in a continuous reading. Find the holding, cite the exact transcription release and record coverage gaps. | [Illustrations](https://doi.org/10.5281/zenodo.25695743) · [Annotations](https://doi.org/10.5281/zenodo.25687034) · [Partial text](https://doi.org/10.5281/zenodo.25686235) |

### Further reading

- **Images, spectra and plant identification**
  - [Toxic chinese herbal medicine recognition in real-world images via multi-scale and attention-enhanced EfficientNetV2](https://doi.org/10.1371/journal.pone.0344262) · Check confusion between similar classes and test counts per class. A photograph cannot establish safe use.
  - [UGP system: A deep learning-driven platform for automated identification of ultrafine granular powders using chromatographic fingerprinting](https://doi.org/10.1016/j.jpha.2025.101474) · Check whether photographs of one batch can appear on both sides of the train and test split.
  - [Herbify: an ensemble deep learning framework integrating convolutional neural networks and vision transformers for precise herb identification](https://doi.org/10.1186/s13007-025-01421-5) · Check which species survive cleaning in each collection before comparing the ensemble with each component.
  - [Deep fused explainable neural architecture for the automatic recognition of therapeutic medicinal plants](https://doi.org/10.1007/s40199-026-00624-y) · Compare highlights on veins and margins with highlights on the background to spot possible shortcuts.
  - [Contrastive learning-based fusion of NIR spectroscopy and visual cues for molecular discrimination of Chinese herbal species](https://doi.org/10.1016/j.saa.2025.127289) · Verify sample pairing and look for tests under a different instrument or light source.
  - [Rapid assessment of authenticity and quality of Ziziphi Spinosae semen using multi-source information fusion technology and intelligent sensory technologies](https://doi.org/10.1016/j.saa.2026.129137) · The reported perfect classification score does not measure quantitative error. Inspect the prediction range separately.
  - [Rapid Identification of Dendrobium Species Using Near-Infrared Hyperspectral Imaging Technology](https://doi.org/10.3390/s25185625) · Report the split with the score and check which species are present in the prediction set.
  - [Rapid identification of Chrysanthemi Flos based on multi-source data fusion and machine learning algorithms](https://doi.org/10.1016/j.talanta.2026.130215) · Inspect batch counts and errors per cultivar alongside overall performance.
  - [Central India Medicinal Plant Dataset (CIMPD)](https://doi.org/10.1016/j.dib.2025.112154) · Check whether both health states are represented for every species before designing a joint task.
  - [Image classification of Chinese medicinal flowers based on convolutional neural network](https://doi.org/10.3934/mbe.2023671) · Compare the base network, the attention variant and the tuned model to isolate each change.
  - [Development of a classification model for Cynanchum wilfordii and Cynanchum auriculatum using convolutional neural network and local interpretable model-agnostic explanation technology](https://doi.org/10.3389/fpls.2023.1169709) · Count independent roots and keep transformed copies of a photograph in one split.
  - [Dataset of Centella Asiatica leaves for quality assessment and machine learning applications](https://doi.org/10.1016/j.dib.2024.111150) · Compare the linked release and folder counts. Drying and disease describe different attributes.
  - [Study on identification algorithm of traditional Chinese medicinals microscopic image based on convolutional neural network](https://doi.org/10.1097/md.0000000000034085) · Selected cells are the input. A whole-sample test would also need cases where no typical cells are found.
  - [Assessing deep convolutional neural network models and their comparative performance for automated medicinal plant identification from leaf images](https://doi.org/10.1016/j.heliyon.2023.e23655) · Two 30-class collections can have different species. Match the species list and test split first.
  - [Bangladeshi medicinal plant dataset](https://doi.org/10.1016/j.dib.2023.109211) · Compare the species list with the data folders. Equal image counts can represent different numbers of plants.
  - [Convolutional neural network for hyperspectral data analysis and effective wavelengths selection](https://doi.org/10.1016/j.aca.2019.08.026) · The 96.72% average spans multiple tasks. Look up the medicinal material experiment for its own result.
  - [Intelligent recognition of frying degree in Sanguisorbae Radix Carbonisata based on spectrophotometer, E-nose and NIRS technology combined with machine learning and data fusion strategy](https://doi.org/10.1016/j.jpba.2026.117786) · Interpret the perfect score alongside the stage definitions and any tests on independent batches.
  - [Identification of geographical origins of Radix Paeoniae Alba using hyperspectral imaging with deep learning-based fusion approaches](https://doi.org/10.1016/j.foodchem.2023.136169) · Group both views of a slice together and look for tests across origins, batches and harvest years.
  - [Quality Characterization of Japanese Medicinal Paeoniae Radix by Metallomic Analysis](https://doi.org/10.1248/cpb.c17-00729) · The two groups differ in size. Check growing conditions and sample preparation before interpreting clusters.
  - [Vibrational microspectroscopic identification of powdered traditional medicines: chemical micromorphology of Poria observed by infrared and Raman microspectroscopy](https://doi.org/10.1016/j.saa.2014.03.010) · These classes describe variation within the material. Keep them separate from species labels.
  - [Attenuated Total Reflection Fourier Transform Infrared Mapping for the Identification of the Prescribed and Abnormal Ingredients of Herbal Powder Preparations](https://doi.org/10.1177/00037028231170597) · A map locates signals. Check quantitative calibration before using it to estimate bulk proportions.
  - [Precise identification of Celosia argentea seed and its five adulterants by multiple morphological and chemical means](https://doi.org/10.1016/j.jpba.2022.114802) · Match each feature to the specific pair it distinguishes and check coverage of other lookalikes.
  - [Identification of Daqingye and Banlangen including crude drugs and decoction dregs from three plant species by normal light and fluorescence microscopy](https://doi.org/10.1002/jemt.22228) · Read results separately for leaves, roots and residues since processing can obscure diagnostic structures.
  - [Auditing and improving the alignment between deep model attention and pharmacopoeia diagnostic regions for explainable herbal medicine identification](https://doi.org/10.1016/j.engappai.2026.116929) · Check randomization controls and the single imaging setup. The DOI was registered in December 2026 for the February 2027 volume.
  - [Centella asiatica leaf images · v2](https://doi.org/10.17632/hrx2kgphy5.2) · Use the version DOI, check near duplicates and count readable files by class.
  - [Bangladeshi medicinal plants · v1](https://doi.org/10.17632/cwws6tcws2.1) · Reconcile folder spellings and synonyms and log the usable local count separately from the published total.
  - [Herbal cross-section attention audit · code](https://doi.org/10.5281/zenodo.23934212) · Use the linked masks and weights and match architecture and fold to the experiment table.
  - [Herbal cross-section classifiers · checkpoints](https://doi.org/10.5281/zenodo.23934271) · Match all four identifiers to Table 6 and use the corresponding held-out fold.
- **Patterns, questions and terminology**
  - [Diagnosis knowledge constrained network based on first-order logic for syndrome differentiation](https://doi.org/10.1016/j.artmed.2023.102739) · Check which labels are supplied at prediction time and whether the rules and test labels share a source.
  - [End-to-End syndrome differentiation of Yin deficiency and Yang deficiency in traditional Chinese medicine](https://doi.org/10.1016/j.cmpb.2018.10.011) · Check for explicit diagnostic terms in the input and how repeat visits are split.
  - [Latent tree models and diagnosis in traditional Chinese medicine](https://doi.org/10.1016/j.artmed.2007.10.004) · Separate clusters learned from observations from clinical labels assigned during interpretation.
  - [Two-stream vision transformer based multi-label recognition for TCM prescriptions construction](https://doi.org/10.1016/j.compbiomed.2024.107920) · Inspect how real images and generated prescription data are paired. Label overlap cannot establish appropriateness.
  - [FLCMC: Federated Learning Approach for Chinese Medicinal Text Classification](https://doi.org/10.3390/e26100871) · Compare label proportions and performance for each participant. Aggregate scores can hide local declines.
  - [Clinical study of intelligent tongue diagnosis and oral microbiome for classifying TCM syndromes in MASLD](https://doi.org/10.1186/s13020-025-01118-w) · Check whether the group definitions already include the tongue signs under study. Count the preprint and article once.
  - [CFHR-TCM: a co-occurrence feature-enhanced deep learning framework for personalized herb recommendation in traditional Chinese medicine](https://doi.org/10.7717/peerj-cs.4146) · Check whether counts use the training set alone. List overlap does not measure clinical outcomes.
  - [Formalization, structural representation, and construction of equivalent mathematical expressions for basic theories of traditional Chinese medicine](https://doi.org/10.1016/j.dcmed.2026.08.001) · Distinguish assigned variables, changes produced by simulation and quantities observed in real data.
  - [A variety-aware retrieval-augmented generation framework for terminology support in Chinese medical interpreting](https://doi.org/10.1038/s41598-026-73832-w) · Measure retrieval and actual use in the translation separately, keeping their denominators distinct.
  - [Clinician ratings of TCM explanations](https://doi.org/10.5281/zenodo.23256175) · Preserve reader and case identifiers for repeated measures. Obtain case text separately under TCM-SD terms.
  - [SafeKG · ranking analysis](https://doi.org/10.5281/zenodo.25538938) · The graph and model weights are absent. Recomputing scores and training a model require different inputs.
  - [Six-axis syndrome dynamics · preprint](https://doi.org/10.5281/zenodo.24296557) · Record initial conditions and the code revision. The worked examples are simulated trajectories.
  - [CFHR-TCM · software](https://doi.org/10.5281/zenodo.18503070) · Pin the archived release and verify data rights, vocabulary and candidate cutoffs separately.
  - [VACMI-LLM · terminology resources](https://doi.org/10.5281/zenodo.22712269) · Check examples by region and task. Verify any external glossary terms independently.
  - [Tongue AI reference standards · review record](https://doi.org/10.5281/zenodo.23438488) · Missing documentation does not prove label reuse. Keep the pilot separate from the full TongueBench collection.
  - [Interpretable TCM reasoning · research report](https://doi.org/10.5281/zenodo.18274440) · Identify author-defined links and look for independent validation before interpreting reliability.
- **Education and bibliographic research**
  - [An intelligent learning environment for traditional Chinese medicine practitioners and students](https://doi.org/10.25955/35386882.v1) · The 2026 date belongs to the archive. Use 2008 for the conference and distinguish the paper from its slides and related work.
  - [Application of Acupuncture Acupoint Visual Teaching System by Neural Regulation](https://doi.org/10.1016/j.wneu.2020.02.001) · The paper describes teaching features. Look for a comparison group and independent tests before judging learning outcomes.
  - [Chinese Acupuncture Expert System (CAES)-a useful tool to practice and learn medical acupuncture](https://doi.org/10.1007/s10916-010-9647-0) · Trace data entry, retrieval and display separately. The publication cannot establish current software availability.
  - [The evolution of traditional Chinese medicine education policies in China: themes, characteristics, and experiences-a historical institutionalism analysis based on 197 policy texts](https://doi.org/10.3389/fpubh.2025.1692198) · Check how the authors selected documents and period boundaries before comparing automated topic analysis.
  - [Mapping the Evolution of China's Traditional Chinese Medicine Education Policies: Insights From a BERTopic-Based Descriptive Study](https://doi.org/10.2196/72660) · Topic shifts track policy attention. Evaluating teaching outcomes requires evidence from learners or institutions.
  - [Acupoint injection bibliometrics · R scripts](https://doi.org/10.5281/zenodo.22094154) · Raw Web of Science exports are absent. Record search dates and database access when replicating.
  - [TCM Research Handbook · draft](https://doi.org/10.5281/zenodo.25245807) · Separate the planned outline from written chapters. The 597 works describe intended scope.
- **Chiba holdings**
  - [Tenkei hiroku and Sain chiken · Chiba transcription](https://doi.org/10.5281/zenodo.25696013) · Check the internal title and colophon of each work. Check AI-assisted readings against the images.
  - [Ganka ikkagen · Chiba transcription](https://doi.org/10.5281/zenodo.25695743) · Annotate captions and cases separately. Check AI-assisted readings against the images.
  - [Denshi yōjōketsu · Chiba transcription](https://doi.org/10.5281/zenodo.25695033) · Distinguish the dates 1826 and 1849 at the end. Check AI-assisted readings against the images.
  - [Ikan genkō · Chiba transcription](https://doi.org/10.5281/zenodo.25692098) · Give both textual volume and physical fascicle for the three volumes in five bindings. Check AI-assisted readings against the images.
  - [Ikai · Chiba transcription](https://doi.org/10.5281/zenodo.25691562) · Distinguish the original author, translator and 1849 edition. Check AI-assisted readings against the images.
  - [Ganka keimō · Chiba transcription](https://doi.org/10.5281/zenodo.25688663) · The preface carries the 1824 date. Check AI-assisted readings against the images.
  - [Iji shōkei · Chiba transcription](https://doi.org/10.5281/zenodo.25688096) · Check paired small-print lines against the page. Check AI-assisted readings against the images.
  - [Ganka fukko · Chiba transcription](https://doi.org/10.5281/zenodo.25687034) · Separate interlinear additions from the main text. Check AI-assisted readings against the images.
  - [Onko chishin igakuhan · Chiba transcription](https://doi.org/10.5281/zenodo.25686235) · The image count measures the catalogue, not transcript coverage. Check AI-assisted readings against the images.
  - [Ganka shūyō · Chiba transcription](https://doi.org/10.5281/zenodo.25685321) · Separate the 1827 preface from the 1864 copying note. Check AI-assisted readings against the images.
  - [Ganka shushu · Chiba transcription](https://doi.org/10.5281/zenodo.25684464) · Compare the 1824 inscription with the main text. Check AI-assisted readings against the images.
  - [Ginkai kinshin ganka shinsetsu · Chiba transcription](https://doi.org/10.5281/zenodo.25653316) · The opening title is also given as Ganka shinsetsu. Check AI-assisted readings against the images.
  - [Byōdō kansakuben · Chiba transcription](https://doi.org/10.5281/zenodo.25649227) · Use the closing notes to check quotation variants. Check AI-assisted readings against the images.

### Which transcriptions changed?

- [Seiseidō itan · Chiba transcription](https://doi.org/10.5281/zenodo.25649679) → [0.2.1](https://doi.org/10.5281/zenodo.25696048) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Kitayama iwa · Chiba transcription](https://doi.org/10.5281/zenodo.25429864) → [0.2.1](https://doi.org/10.5281/zenodo.25695627) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Iji keigen · Chiba transcription](https://doi.org/10.5281/zenodo.25427234) → [0.2.1](https://doi.org/10.5281/zenodo.25695676) · 0.2.1 records 2 corrections against scans. Cite the edition used.
- [Seki idan · Chiba transcription](https://doi.org/10.5281/zenodo.25649831) → [0.2.1](https://doi.org/10.5281/zenodo.25696078) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Sōkan shōkenroku idan · Chiba transcription](https://doi.org/10.5281/zenodo.25465202) → [0.2.2](https://doi.org/10.5281/zenodo.25693015) · 0.2.2 records 1 correction against scans. Cite the edition used.
- [Chūkei jūnihō kō · Chiba transcription](https://doi.org/10.5281/zenodo.25419493) → [0.2.1](https://doi.org/10.5281/zenodo.25692175) → [0.2.2](https://doi.org/10.5281/zenodo.25694962) · 0.2.1 records 6 corrections against scans. 0.2.2 fixes copying and searching 口 in the PDF. Cite the edition used.
- [Igaku genshi — Pulse Diagnosis and Medical Diagrams in Edo Japan (1728)](https://doi.org/10.5281/zenodo.25432088) → [0.2.1](https://doi.org/10.5281/zenodo.25695958) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Myakugaku shūyō — A Compendium of Pulse Diagnosis by Taki Motoyasu (Preface dated 1795)](https://doi.org/10.5281/zenodo.25465224) → [0.2.1](https://doi.org/10.5281/zenodo.25695866) · 0.2.1 records 7 corrections against scans. Cite the edition used.
- [Shōkan Kinki yakuhō bunryōkō · Chiba transcription](https://doi.org/10.5281/zenodo.25426538) → [0.2.1](https://doi.org/10.5281/zenodo.25695559) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Igaku shōkanshū · Kyoto transcription](https://doi.org/10.5281/zenodo.24812477) → [0.2.1](https://doi.org/10.5281/zenodo.25691334) · 0.2.1 records 2 corrections against scans. Cite the edition used.
- [Ihō naigaishū · Kyoto transcription](https://doi.org/10.5281/zenodo.24812522) → [0.2.1](https://doi.org/10.5281/zenodo.25691296) · 0.2.1 records 5 corrections against scans. Cite the edition used.
- [Isho zakki · Kyoto transcription](https://doi.org/10.5281/zenodo.24787735) → [0.3.1](https://doi.org/10.5281/zenodo.25692172) · 0.3.1 records 2 corrections against scans. Cite the edition used.
- [Kōgo ian kaishū · Kyoto transcription](https://doi.org/10.5281/zenodo.24812456) → [0.2.1](https://doi.org/10.5281/zenodo.25691421) · 0.2.1 records 8 corrections against scans. Cite the edition used.
- [Medical ethics and learning · Kyoto transcription](https://doi.org/10.5281/zenodo.24395906) → [0.2.1](https://doi.org/10.5281/zenodo.25692850) → [0.2.2](https://doi.org/10.5281/zenodo.25693147) · 0.2.1 records 1 correction against scans. 0.2.2 records 1 correction against scans. Cite the edition used.
- [Ian · Kyoto transcription](https://doi.org/10.5281/zenodo.24403029) → [0.2.1](https://doi.org/10.5281/zenodo.25695219) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Medical questions with an appended case · Kyoto transcription](https://doi.org/10.5281/zenodo.24402741) → [0.2.1](https://doi.org/10.5281/zenodo.25693967) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Eiroku tōsairoku · Kyoto transcription](https://doi.org/10.5281/zenodo.24812207) → [0.2.1](https://doi.org/10.5281/zenodo.25691693) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [Gagyū ian, Ian · Kyoto transcription](https://doi.org/10.5281/zenodo.24410001) → [0.2.1](https://doi.org/10.5281/zenodo.25694276) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [Kōbyō ryōhō hidensho · Kyoto transcription](https://doi.org/10.5281/zenodo.24812284) → [0.2.1](https://doi.org/10.5281/zenodo.25691530) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Multilingual notes and red annotations · Kyoto transcription](https://doi.org/10.5281/zenodo.24812181) → [0.2.1](https://doi.org/10.5281/zenodo.25691771) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [Gokinsai hōku · Kyoto transcription](https://doi.org/10.5281/zenodo.24812225) → [0.2.1](https://doi.org/10.5281/zenodo.25691670) · 0.2.1 records 5 corrections against scans. Cite the edition used.
- [Kodamaryū meryōhō · Kyoto transcription](https://doi.org/10.5281/zenodo.24812239) → [0.2.1](https://doi.org/10.5281/zenodo.25691550) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [A medical manuscript in literary Chinese and Japanese · Kyoto transcription](https://doi.org/10.5281/zenodo.24440356) → [0.2.1](https://doi.org/10.5281/zenodo.25695323) · 0.2.1 records 2 corrections against scans. Cite the edition used.
- [A physician’s collected notes and excerpts · Kyoto transcription](https://doi.org/10.5281/zenodo.24789381) → [0.2.1](https://doi.org/10.5281/zenodo.25692033) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [A physician’s biography bound with Shūi kikaku · Kyoto transcription](https://doi.org/10.5281/zenodo.24399747) → [0.2.1](https://doi.org/10.5281/zenodo.25694465) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Headings and annotations in collected medical opinions · Kyoto transcription](https://doi.org/10.5281/zenodo.24812642) → [0.2.1](https://doi.org/10.5281/zenodo.25691203) · 0.2.1 records 10 corrections against scans. Cite the edition used.
- [Shinkyoku zusetsu · Kyoto transcription](https://doi.org/10.5281/zenodo.24405227) → [0.2.1](https://doi.org/10.5281/zenodo.25695106) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Jinjutsu rōchiken · Kyoto transcription](https://doi.org/10.5281/zenodo.24410248) → [0.2.1](https://doi.org/10.5281/zenodo.25693893) · 0.2.1 records 1 correction against scans. Cite the edition used.
- [Tenkankyō keikenhen · Kyoto transcription](https://doi.org/10.5281/zenodo.24404218) → [0.2.1](https://doi.org/10.5281/zenodo.25693112) · 0.2.1 records 8 corrections against scans. Cite the edition used.
- [Oral accounts recorded by Nakagawa · Kyoto transcription](https://doi.org/10.5281/zenodo.24404044) → [0.2.1](https://doi.org/10.5281/zenodo.25693650) · 0.2.1 records 2 corrections against scans. Cite the edition used.
- [Yakurō shūji tekiyō · Kyoto transcription](https://doi.org/10.5281/zenodo.24812762) → [0.2.1](https://doi.org/10.5281/zenodo.25691188) · 0.2.1 records 3 corrections against scans. Cite the edition used.
- [Recorded teachings and cases with distinct attributions · Kyoto transcription](https://doi.org/10.5281/zenodo.24812171) → [0.3.1](https://doi.org/10.5281/zenodo.25691873) · 0.3.1 records 3 corrections against scans. Cite the edition used.
- [Saden iji batsushō · Medical passages from the Zuo Tradition · Transcription](https://doi.org/10.5281/zenodo.24785296) → [0.3.1](https://doi.org/10.5281/zenodo.25692213) · 0.3.1 records 1 correction against scans. Cite the edition used.
- [Medical excerpts from papers at Ōsu Shinpukuji · Transcription](https://doi.org/10.5281/zenodo.24442277) → [0.2.1](https://doi.org/10.5281/zenodo.25695706) · 0.2.1 records 6 corrections against scans. Cite the edition used.

Sources checked on 28 December 2026.
