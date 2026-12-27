# 中医 AI 研究怎样比较舌图、病历与方剂？

[English](#english) · [研究任务](../../README.md) · [MedChatZH](2026-12-27-medchatzh.md) · [病历与模型版本](2026-12-28-clinical-text.md)

七个问题，先看输入、标签和计数单位，再看模型分数。

| 研究问题 | 怎样核对 | 原始出处 |
|---|---|---|
| 换手机拍舌图，颜色还能直接比较吗？ | 先看照片在什么光源下拍摄，有没有参考色。颜色校正研究比较不同算法，舌色聚类研究把 595 张舌图投影到平面上，卷积网络则学习给舌色分类。 即使都报告准确率，也要看训练集和测试集使用的设备是否相同。 | [相机校色](https://doi.org/10.1007/978-3-642-13923-9_42) · [595 张舌图的颜色分组](https://doi.org/10.1007/s11548-019-02076-z) · [卷积网络与舌色](https://doi.org/10.1109/icbda.2017.8078731) |
| 舌体的边缘到底是怎么画出来的？ | 李庆利等用光谱差异寻找边缘。后来的全卷积网络逐像素分类，Lw-TISNet 还在不同层次上检查形状和位置。 原刊记录写的是 2007 年第 26 卷 77–80 页。引用这篇中文论文时，请按题名和作者确认，避免误用同年另一篇英文论文的 DOI。 | [中文原刊题录](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · [全卷积网络](https://doi.org/10.1007/978-3-030-04239-4_49) · [轻量分割模型](https://doi.org/10.1007/s11220-021-00375-x) |
| 舌苔分级和舌体分割，分数该怎么看？ | 分割要比较轮廓重叠程度。舌苔分级要看与人工判断是否一致。有研究把检测和分级拆成两套网络，分别报告交并比与一致性系数。 拿到新设备的结果，先把分割、分级和裂纹识别拆开，再看每一类有多少样本。 | [检测与分级](https://doi.org/10.2186/jpr.jpr_d_23_00117) · [少数类别识别](https://doi.org/10.1109/bibm.2013.6732649) · [便携设备](https://doi.org/10.1177/20552076261455223) |
| 换医院之后，原来的模型还管用吗？ | 跨来源舌图分割会从新图像里筛选样本再微调。病历分类和罕见病辨证也要面对来源差异、样本少和标签不一致的问题。 先留出一批从未参与筛选的测试样本，再检查同一患者的记录是否出现在训练和测试两边。 | [舌图迁移学习](https://doi.org/10.1002/cpe.5714) · [跨来源病历分类](https://doi.org/10.1109/iske.2015.99) · [罕见病数据增强](https://doi.org/10.1016/j.compbiomed.2023.107808) |
| 从论文里找到常见药对，要经过哪几步？ | MeDisco/3T 从文献提取超过 1.8 万张方剂。得到结构化记录后，还要统一药名、识别重复报道，才能统计共现和相似度。 SinoMedminer 提供 R 包和网页界面。请记录代码版本、输入字段和去重方法，单独核对处方数据的使用许可。 | [文献提取](https://doi.org/10.1007/11563983_41) · [工具论文](https://doi.org/10.1186/s13020-025-01127-9) · [固定版本代码](https://github.com/Tianyi-TCM/SinoMedMiner/tree/88e19c95a575251af61df6e0ea4a0150aa2d2dd6) |
| 同样是关联规则，为什么结论差别很大？ | 有的研究按药材组合分组，有的把剂量和试验权重放进去，还有研究把共现关系用于安排药房货架。 先写清一条记录代表什么，再看规则支持度和筛选阈值。出现频率不能直接说明疗效。 | [药材组合](https://doi.org/10.1007/978-3-319-41576-5_2) · [剂量与权重](https://doi.org/10.1155/2022/5466011) · [药房布局](https://doi.org/10.1186/s12913-024-11687-5) |
| 86 项试验为什么会有 257 组针灸处方？ | 同一试验可能提供多组记录。抽动障碍研究汇总了 86 项试验、257 组处方和 121 个穴位，三组数字各有含义。 对照另外两篇采用 Apriori 的研究，先看每项试验贡献多少条记录，再判断能否比较规则数量。 | [处方计数](https://doi.org/10.3389/fneur.2022.894951) · [40 项试验](https://doi.org/10.4103/tcmj.tcmj_217_23) · [17 项试验](https://doi.org/10.1155/2021/6649331) |

### 按研究方法查原文

#### 舌象采集与分割

- 2007 · [基于超光谱图像的舌体分割算法](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · 有篇综述的第 57 条引文附了另一篇论文的 DOI。这里按作者、卷页和原刊题名查找。
- 2014 · [厚舌苔为什么会影响舌体分割？](https://doi.org/10.1155/2014/534507) · 查看厚苔、薄苔的分组表现，并检查舌面高光是否影响轮廓。
- 2018 · [全卷积网络怎样分开舌体和嘴唇？](https://doi.org/10.1007/978-3-030-04239-4_49) · 舌体和嘴唇颜色接近时，单独检查最容易粘连的边缘。
- 2010 · [不同相机拍出的舌色怎样校正？](https://doi.org/10.1007/978-3-642-13923-9_42) · 比较算法前，先固定参考色、光源和设备，再区分实时处理和离线校正。
- 2022 · [Lw-TISNet 怎样减小舌体分割模型？](https://doi.org/10.1007/s11220-021-00375-x) · 评估能否在手机上使用时，把模型大小、计算量和设备实测延迟分开记录。
- 2025 · [复杂背景下怎样识别舌体轮廓？](https://doi.org/10.1016/j.bspc.2024.107426) · 复查时把复杂背景、遮挡和不同拍摄角度分别列出，检查测试样本覆盖哪些情况。
- 2020 · [换一批舌图后怎样调整分割模型？](https://doi.org/10.1002/cpe.5714) · 复现实验时保留独立的目标测试集，检查筛选步骤是否偏向容易识别的图像。
- 2026 · [便携式舌象设备怎样从拍照走到分析？](https://doi.org/10.1177/20552076261455223) · 区分轮廓的 Dice 得分和裂纹类别的 F1，并查看家庭采集时有哪些失败样本。

#### 舌色、舌苔与多种输入

- 2021 · [怎样合并眼底照片、舌象和脉象信息？](https://doi.org/10.1155/2021/5556057) · 比较不同输入组合时，还要核实同一批参与者是否都具备三种记录。
- 2017 · [卷积网络如何区分舌色？](https://doi.org/10.1109/icbda.2017.8078731) · 复查需要知道色类由谁标注、使用什么光源、是否跨设备测试。
- 2021 · [把颜色、纹理和深层舌图特征放在一起比较](https://doi.org/10.1016/j.jbi.2021.103693) · 复核融合的贡献时，要在同一组测试对象上对照只使用一种特征的模型。
- 2023 · [ExpACVO 研究如何衔接舌体分割和分类？](https://doi.org/10.1016/j.bspc.2023.104635) · 先看数据来源和测试切分。分割质量与疾病分类准确率应分别记录。
- 2013 · [类别数量悬殊时，怎样评估舌苔分类？](https://doi.org/10.1109/bibm.2013.6732649) · 同时记录每一类的样本数、召回率和混淆情况，避免多数类别掩盖少数类别。
- 2020 · [如何把舌色画在一张平面图上？](https://doi.org/10.1007/s11548-019-02076-z) · 对照原图检查各组的颜色分布，不能把算法分组直接当成临床类别。
- 2026 · [如何融合不同颜色空间的舌图信息？](https://doi.org/10.3389/fphys.2026.1926646) · 核查分组依据与样本比例。模型在研究样本中的分类能力不能直接用于判断个人病情。
- 2024 · [找到舌体以后，怎样给舌苔分级？](https://doi.org/10.2186/jpr.jpr_d_23_00117) · 报告的定位交并比为 0.885，分级一致性系数为 0.826。两者衡量不同步骤。
- 2024 · [五种网络识别舌图特征的初步比较](https://doi.org/10.3389/fpsyt.2024.1361177) · 先查参与者构成和测试集划分。研究样本中的关联不能用于个人心理诊断。

#### 病历与辨证

- 2024 · [TLDA 怎样利用有限的罕见病病历做辨证？](https://doi.org/10.1016/j.compbiomed.2023.107808) · 增强数据应只从训练集产生。复查时先看患者如何划分，再看增强方法。
- 2011 · [证候相似时，算法会怎样分错？](https://doi.org/10.1186/1749-8546-6-1) · 模拟能检验算法在设定条件下的表现。真实门诊的误差仍需用患者记录验证。
- 2015 · [病历来源变化后，分类方法还能用吗？](https://doi.org/10.1109/iske.2015.99) · 题录未给出两组病历的完整构成。复现前核实来自哪些机构、包含哪些标签。
- 2017 · [粗糙集和模糊数学怎样用于病历分类？](https://doi.org/10.3233/jifs-15958) · 检查特征选择有没有用到测试记录，并核实各类别的划分标准。
- 2018 · [怎样把经络测量与胆固醇数据转成分类规则？](https://doi.org/10.3233/jifs-169864) · 检查测量设备、指标阈值和独立验证人群。探索性分类结果不能替代临床检验。
- 2018 · [如何从 2 型糖尿病中医病历中挖掘信息？](https://doi.org/10.1109/bibm.2018.8621283) · 复现前核实病历中保留了哪些字段，尤其要看诊断名称是否已出现在输入文本中。
- 2019 · [怎样统计乳腺癌资料中的证候关联？](https://doi.org/10.1109/ssci44817.2019.9003024) · 对照规则时查看每个证候的病例总数，再比较置信度和提升度。
- 2019 · [从 6,475 份住院记录观察症状分组](https://doi.org/10.1016/j.cmpb.2018.02.014) · 住院记录数可能包含重复就诊，先核实每名患者贡献了多少条记录。
- 2016 · [韩医卒中辨证模型在哪些样本上容易分错？](https://doi.org/10.1155/2016/1912897) · 比较错误率时同时记录筛除了多少病例，尤其要保留边界样本的去向。
- 2012 · [K-SPI-Stroke 问卷怎样验证辨证结果？](https://doi.org/10.1186/1472-6882-12-55) · 区分量表内部一致性、医生判断和分类准确率。三者不能用同一个数代替。

#### 方剂、软件和专利

- 2023 · [DGSCAM 怎样从候选药材生成处方？](https://doi.org/10.1155/2023/3301605) · 复现时分开看药材匹配和医生打分，两项指标回答的问题不同。
- 2005 · [MeDisco/3T 怎样从论文中找出常见药对？](https://doi.org/10.1007/11563983_41) · 先看同一方剂被多篇论文重复报道时如何计数。
- 2016 · [把处方中的药材分组，能找到什么规律？](https://doi.org/10.1007/978-3-319-41576-5_2) · 分组结果取决于处方来源和筛选阈值，不能直接推断治疗效果。
- 2004 · [早期中国中医药专利数据库记录了什么？](https://doi.org/10.1016/s0172-2190(03)00110-8) · 按发表年份理解资料范围。查今天的专利状态还需核对各专利局记录。
- 2020 · [怎样从中医药专利中提取名称和共现组合？](https://doi.org/10.1109/ithings-greencom-cpscom-smartdata-cybermatics50389.2020.00132) · 复现时记录专利族、文本版本和术语合并方式，避免同一发明重复计数。
- 2019 · [如何从失眠病历中整理用药规律？](https://doi.org/10.1109/bibm47256.2019.8982941) · 先确认研究按患者、就诊次数还是处方计数。同一患者复诊会影响频率。
- 2025 · [SinoMedminer 如何把处方整理成可分析的表？](https://doi.org/10.1186/s13020-025-01127-9) · 固定代码版本为 88e19c9，包版本为 0.0.0.9000。代码许可和输入资料的授权要分别确认。
- 2022 · [怎样在方剂关联规则中保留剂量信息？](https://doi.org/10.1155/2022/5466011) · 复核权重来源、剂量单位和分组边界。规则的排序不能直接用来确定用量。
- 2024 · [处方共现规律能怎样帮助安排药房位置？](https://doi.org/10.1186/s12913-024-11687-5) · 文中估算了调剂效率的变化。复查时区分算法测算与药师现场计时。

#### 古籍与跨传统研究

- 2026 · [二十部古籍怎样对照不同医学传统的药材？](https://doi.org/10.1186/s13002-026-00925-1) · 对照异名时保留典籍、年代和药用部位。名称相似还需查证物种。
- 2025 · [《四部医典》与阿育吠陀典籍有哪些共同记录？](https://doi.org/10.3389/fphar.2025.1595646) · 阅读比例时先核对分母，食物、药材与功效描述使用的统计单位不同。
- 2012 · [怎样整理藏医方剂的组方规律？](https://doi.org/10.4268/cjcmm20121604) · 可用于设计字段和术语映射。摘要没有提供可下载的完整方剂数据集。

#### 选穴规律

- 2013 · [从呼吸系统疾病文献查找选穴规律](https://doi.org/10.1109/imccc.2013.175) · 题录能确认研究问题。比较频次前还要查文献范围、同名穴位和每条记录的定义。
- 2026 · [从九个数据库查找痛经针灸处方的组合](https://doi.org/10.2147/jpr.s579686) · 把文献中直接统计的组合与算法预测的作用通路分开阅读。
- 2024 · [从 40 项试验提取的选穴规则怎样读？](https://doi.org/10.4103/tcmj.tcmj_217_23) · 规则数量、穴位数量和试验数量分别计数。共现频繁不能证明组合更有效。
- 2021 · [如何从 17 项试验比较选穴组合？](https://doi.org/10.1155/2021/6649331) · 同一试验中不同组别怎样计数，会改变规则的支持度。
- 2022 · [86 项试验为什么能整理出 257 组处方？](https://doi.org/10.3389/fneur.2022.894951) · 先查每项试验贡献多少组记录。把每组处方都当作独立试验会高估证据量。
- 2018 · [怎样从阿尔茨海默病文献整理针灸处方？](https://doi.org/10.1016/s0254-6272(18)30995-6) · 检查不同数据库是否收录同一研究，并核对中英文穴位名称和编号。

### 题录和版本核查

李庆利等人的中文论文可按[原刊卷页](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue)查找。[综述第 57 条引文](https://api.crossref.org/works/10.1515/mr-2021-0018)的作者和页码支持这一归属，但 DOI 指向[另一篇论文](https://pubmed.ncbi.nlm.nih.gov/18059676/)。

SinoMedminer [版本说明](https://github.com/Tianyi-TCM/SinoMedMiner/blob/88e19c95a575251af61df6e0ea4a0150aa2d2dd6/DESCRIPTION)标注 0.0.0.9000。[代码许可](https://github.com/Tianyi-TCM/SinoMedMiner/blob/88e19c95a575251af61df6e0ea4a0150aa2d2dd6/LICENSE.md)为 MIT。复用处方、图像或临床资料前请另核来源和许可。

核对日期为 2026 年 12 月 28 日。

## English

[Research tasks](../../README_EN.md) · [MedChatZH](2026-12-27-medchatzh.md#english) · [Clinical data and models](2026-12-28-clinical-text.md#english)

### Comparing tongue images, clinical notes and formula records

| Research question | What to check | Primary sources |
|---|---|---|
| Can tongue colors be compared across phones? | Start with lighting and a color reference. One study compares correction methods, another maps 595 images onto a color plane, and a third trains a network to label tongue color. Look for a test set from a different device before drawing conclusions about a change of camera. | [Color calibration](https://doi.org/10.1007/978-3-642-13923-9_42) · [Clustering 595 images](https://doi.org/10.1007/s11548-019-02076-z) · [Color classification](https://doi.org/10.1109/icbda.2017.8078731) |
| How does a model find the tongue boundary? | Li and colleagues used spectral differences. Fully convolutional networks classify pixels, while Lw-TISNet combines positions and shapes at several scales. Use the Chinese journal record from 2007, volume 26, pages 77–80. A later reference attaches the DOI of another paper published that year. | [Original journal record](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · [Fully convolutional network](https://doi.org/10.1007/978-3-030-04239-4_49) · [Lightweight segmentation](https://doi.org/10.1007/s11220-021-00375-x) |
| How do coating grades differ from segmentation scores? | Segmentation measures contour overlap. Coating grades require agreement with human ratings. One study trained two networks and reported intersection over union and kappa separately. For a new device, separate segmentation, grading and fissure detection, then check the sample count for each class. | [Detection and grading](https://doi.org/10.2186/jpr.jpr_d_23_00117) · [Class imbalance](https://doi.org/10.1109/bibm.2013.6732649) · [Portable imaging](https://doi.org/10.1177/20552076261455223) |
| What happens when a model moves to another hospital? | Cross-domain segmentation can select images from a new source for fine-tuning. Record classification and rare disease studies face changes in source, sample size and labels. Keep a target test set outside every selection step. Check whether a patient's records appear in both training and testing. | [Image transfer](https://doi.org/10.1002/cpe.5714) · [Record classification](https://doi.org/10.1109/iske.2015.99) · [Rare disease augmentation](https://doi.org/10.1016/j.compbiomed.2023.107808) |
| How do papers become counts of herb pairs? | MeDisco/3T extracted over 18,000 formulas from publications. Normalize herb names and resolve repeat reports before computing co-occurrence or similarity. SinoMedminer offers an R package and web interface. Record the code revision, input fields and deduplication rules. Verify permissions on the data separately. | [Literature extraction](https://doi.org/10.1007/11563983_41) · [Software article](https://doi.org/10.1186/s13020-025-01127-9) · [Pinned code](https://github.com/Tianyi-TCM/SinoMedMiner/tree/88e19c95a575251af61df6e0ea4a0150aa2d2dd6) |
| Why do association rules vary across studies? | One study groups herbs, another retains doses and trial weights, and a third uses co-occurrence to organize pharmacy shelves. Define one record before comparing support and thresholds. Frequency alone does not establish effectiveness. | [Herb groups](https://doi.org/10.1007/978-3-319-41576-5_2) · [Dose and weighting](https://doi.org/10.1155/2022/5466011) · [Pharmacy layout](https://doi.org/10.1186/s12913-024-11687-5) |
| How can 86 trials yield 257 point prescriptions? | A trial can contribute several groups. A study of tic disorders counted 86 trials, 257 prescriptions and 121 points. Each number describes a different unit. Compare how many records each trial contributes in the two Apriori studies before comparing rule counts. | [Counting prescriptions](https://doi.org/10.3389/fneur.2022.894951) · [40 trials](https://doi.org/10.4103/tcmj.tcmj_217_23) · [17 trials](https://doi.org/10.1155/2021/6649331) |

### Papers by method

#### Acquisition and segmentation

- 2007 · [Automated tongue segmentation algorithm based on hyperspectral image](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · Reference 57 in a later review carries a DOI for another paper. Use the journal title, authors and pages here.
- 2014 · [A Comparative Study of Contemporary Color Tongue Image Extraction Methods Based on HSI](https://doi.org/10.1155/2014/534507) · Look at results by coating thickness and inspect whether glare affects the contour.
- 2018 · [Automated Tongue Segmentation in Chinese Medicine Based on Deep Learning](https://doi.org/10.1007/978-3-030-04239-4_49) · Inspect the lip boundary separately when tongue and lip colors are similar.
- 2010 · [A Comparative Study of Color Correction Algorithms for Tongue Image Inspection](https://doi.org/10.1007/978-3-642-13923-9_42) · Fix the color reference, lighting and camera before comparing real-time and offline correction.
- 2022 · [Lw-TISNet: Light-Weight Convolutional Neural Network Incorporating Attention Mechanism and Multiple Supervision Strategy for Tongue Image Segmentation](https://doi.org/10.1007/s11220-021-00375-x) · For mobile deployment, separate model size and computation from latency measured on the device.
- 2025 · [Attention guided tongue segmentation with geometric knowledge in complex environments](https://doi.org/10.1016/j.bspc.2024.107426) · Check which backgrounds, occlusions and camera angles the test images cover.
- 2020 · [An iterative transfer learning framework for cross‐domain tongue segmentation](https://doi.org/10.1002/cpe.5714) · Reserve independent target images for testing and check for bias toward easier cases.
- 2026 · [A portable non-contact tongue imaging system with automated analysis for community and home settings](https://doi.org/10.1177/20552076261455223) · Distinguish contour Dice from fissure F1 and check which home images failed acquisition.

#### Tongue color, coating and multimodal input

- 2021 · [Artificial Intelligence-Based Diagnosis of Diabetes Mellitus: Combining Fundus Photography with Traditional Chinese Medicine Diagnostic Methodology](https://doi.org/10.1155/2021/5556057) · For a fair comparison, check which participants have all three measurements.
- 2017 · [Classification of tongue color based on CNN](https://doi.org/10.1109/icbda.2017.8078731) · Check who assigned the color categories, how images were illuminated and whether testing crossed devices.
- 2021 · [A tongue features fusion approach to predicting prediabetes and diabetes with machine learning](https://doi.org/10.1016/j.jbi.2021.103693) · Compare the combined system against each feature family on the same test participants.
- 2023 · [ExpACVO-Hybrid Deep learning: Exponential Anti Corona Virus Optimization enabled Hybrid Deep learning for tongue image segmentation towards diabetes mellitus detection](https://doi.org/10.1016/j.bspc.2023.104635) · Check the source and split first. Keep segmentation quality separate from classification accuracy.
- 2013 · [Classification of tongue coating using Gabor and Tamura features on unbalanced data set](https://doi.org/10.1109/bibm.2013.6732649) · Report per-class counts, recall and confusion to expose errors in less common classes.
- 2020 · [Tongue color clustering and visual application based on 2D information](https://doi.org/10.1007/s11548-019-02076-z) · Inspect the original images for each cluster before interpreting any clinical category.
- 2026 · [Fusion color space analysis of tongue image characteristics in different stages of metastatic colorectal cancer and three-class model construction](https://doi.org/10.3389/fphys.2026.1926646) · Check group definitions and class balance. Study performance does not support individual staging.
- 2024 · [Developing tongue coating status assessment using image recognition with deep learning](https://doi.org/10.2186/jpr.jpr_d_23_00117) · The reported intersection over union of 0.885 and kappa of 0.826 refer to different steps.
- 2024 · [Evaluating deep learning techniques for identifying tongue features in subthreshold depression: a prospective observational study](https://doi.org/10.3389/fpsyt.2024.1361177) · Check participant selection and test splits. These research associations cannot diagnose an individual.

#### Clinical records and pattern identification

- 2024 · [TLDA: A transfer learning based dual-augmentation strategy for traditional Chinese Medicine syndrome differentiation in rare disease](https://doi.org/10.1016/j.compbiomed.2023.107808) · Check patient splits first and confirm that augmentation uses only training records.
- 2011 · [Misdiagnosis and undiagnosis due to pattern similarity in Chinese medicine: a stochastic simulation study using pattern differentiation algorithm](https://doi.org/10.1186/1749-8546-6-1) · Use simulation to study specified conditions. Estimating errors in practice requires patient records.
- 2015 · [Cross-Domain Learning Based Traditional Chinese Medicine Medical Record Classification](https://doi.org/10.1109/iske.2015.99) · The citation does not fully describe the two collections. Verify institutions and label sets before replication.
- 2017 · [An aided diagnosis model of sub-health based on rough set and fuzzy mathematics: A case of TCM](https://doi.org/10.3233/jifs-15958) · Check that feature selection excluded the test records and verify how each class was defined.
- 2018 · [A hybrid rule mining approach for cardiovascular disease detection in traditional Chinese medicine](https://doi.org/10.3233/jifs-169864) · Check the instrument, thresholds and independent validation cohort. The exploratory classifier cannot replace clinical testing.
- 2018 · [An Analysis and Research of Type-2 Diabetes TCM Records Based On Text Mining](https://doi.org/10.1109/bibm.2018.8621283) · Verify which fields were retained and whether a diagnosis already appears in the input.
- 2019 · [Research on Association Rules of Breast Cancer and TCM : Syndrome Based on Data Mining](https://doi.org/10.1109/ssci44817.2019.9003024) · Check case counts for each pattern before comparing confidence and lift.
- 2019 · [Symptom-based network classification identifies distinct clinical subgroups of liver diseases with common molecular pathways](https://doi.org/10.1016/j.cmpb.2018.02.014) · Check how many admissions each patient contributes before treating records as independent cases.
- 2016 · [The Study of Misclassification Probability in Discriminant Model of Pattern Identification for Stroke](https://doi.org/10.1155/2016/1912897) · Record how many cases were excluded under each rule and track borderline cases.
- 2012 · [Reliability and validity of the Korean Standard Pattern Identification for Stroke (K-SPI-Stroke) questionnaire](https://doi.org/10.1186/1472-6882-12-55) · Distinguish questionnaire consistency, clinician assessments and classification accuracy.

#### Formulas, software and patents

- 2023 · [TCM Prescription Generation via Knowledge Source Guidance Network Combined with Herbal Candidate Mechanism](https://doi.org/10.1155/2023/3301605) · Keep overlap with reference herbs separate from physician ratings. They measure different outcomes.
- 2005 · [Text Mining for Clinical Chinese Herbal Medical Knowledge Discovery](https://doi.org/10.1007/11563983_41) · Check how the analysis counts a formula reported in multiple papers.
- 2016 · [The Study of the Compatibility Rules of Traditional Chinese Medicine Based on Apriori and HMETIS Hypergraph Partitioning Algorithm](https://doi.org/10.1007/978-3-319-41576-5_2) · The groups depend on record selection and thresholds. The analysis does not establish treatment effects.
- 2004 · [China traditional Chinese Medicine (TCM) Patent Database](https://doi.org/10.1016/s0172-2190(03)00110-8) · Read coverage in its historical context. Check current patent office records for later changes.
- 2020 · [Application of NER and Association Rules to Traditional Chinese Medicine Patent Mining](https://doi.org/10.1109/ithings-greencom-cpscom-smartdata-cybermatics50389.2020.00132) · Record the patent family, text version and term normalization to avoid counting one invention multiple times.
- 2019 · [Research on treatment and medication rule of insomnia treated by TCM based on data mining](https://doi.org/10.1109/bibm47256.2019.8982941) · Find out whether counts refer to patients, visits or prescriptions. Repeat visits can change the frequencies.
- 2025 · [SinoMedminer: an R package and shiny application for mining and visualizing traditional Chinese medicine herbal formulas](https://doi.org/10.1186/s13020-025-01127-9) · The checked revision is 88e19c9 and the package version is 0.0.0.9000. Check code and input data permissions separately.
- 2022 · [Discovery of Traditional Chinese Medicine Prescription Patterns Containing Herbal Dosage Based on Multilevel Top-K Weighted Association Rules](https://doi.org/10.1155/2022/5466011) · Verify weights, units and bin definitions. Rule rankings do not establish dosing.
- 2024 · [Application of association rules and simulated annealing algorithms in optimizing traditional Chinese medicine placement schemes](https://doi.org/10.1186/s12913-024-11687-5) · Distinguish gains estimated from the model from time measured during actual dispensing.

#### Historical texts across traditions

- 2026 · [Quantitative comparison of similarities and differences in medicinal materials used by Tibetan medicine and the three traditional medicines (6th-10th Century AD)](https://doi.org/10.1186/s13002-026-00925-1) · Retain text, date and plant part when matching aliases. Similar names still require taxonomic checks.
- 2025 · [A quantitative comparative analysis of the Four Medical Tantras of Tibetan medicine and the Aṣṭāṅga Hṛdaya Saṃhitā of Ayurveda: a focus on diet, medicinal materials, and preparations](https://doi.org/10.3389/fphar.2025.1595646) · Check the denominator for each comparison. Foods, medicinal materials and recorded uses are different units.
- 2012 · [Exploring application of data mining technology in researching composition rules of Tibetan medical formulas](https://doi.org/10.4268/cjcmm20121604) · Use this as a guide to fields and terminology mapping. The abstract does not provide a complete downloadable collection.

#### Acupoint selection

- 2013 · [Knowledge Discovery of Selection Rules for Acupuncture Points in Respiratory Diseases Therapy Based on Partial-Ordered Structure Diagrams](https://doi.org/10.1109/imccc.2013.175) · The record identifies the task. Verify source coverage, point aliases and the unit counted before comparing frequencies.
- 2026 · [Core Acupoint Prescription Patterns for Primary Dysmenorrhea: Data Mining and Network-Based Analysis](https://doi.org/10.2147/jpr.s579686) · Read combinations counted in the literature separately from predicted pathways.
- 2024 · [An Apriori algorithm-based association rule analysis to identify acupoint combinations for treating uremic pruritus](https://doi.org/10.4103/tcmj.tcmj_217_23) · Count rules, points and trials separately. Frequent use alone does not establish comparative benefit.
- 2021 · [An Apriori Algorithm-Based Association Rule Analysis to Identify Acupoint Combinations for Treating Diabetic Gastroparesis](https://doi.org/10.1155/2021/6649331) · How the analysis counts different arms of one trial can change support for a rule.
- 2022 · [Investigating Acupoint Selection and Combinations of Acupuncture for Tic Disorders: An Association Rule Mining and Network Analysis Study](https://doi.org/10.3389/fneur.2022.894951) · Check how many groups each trial contributes. Counting every prescription as an independent trial would inflate the evidence.
- 2018 · [Acupoint combinations used for treatment of Alzheimer's disease: A data mining analysis](https://doi.org/10.1016/s0254-6272(18)30995-6) · Check duplicate reports across databases and reconcile point names with their codes.

### Records and revisions

Check the [original record](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) for Li and colleagues. The authors and pages in [reference 57](https://api.crossref.org/works/10.1515/mr-2021-0018) identify this work, but its DOI points to [a different article](https://pubmed.ncbi.nlm.nih.gov/18059676/).

The [package metadata](https://github.com/Tianyi-TCM/SinoMedMiner/blob/88e19c95a575251af61df6e0ea4a0150aa2d2dd6/DESCRIPTION) gives version 0.0.0.9000. The [code license](https://github.com/Tianyi-TCM/SinoMedMiner/blob/88e19c95a575251af61df6e0ea4a0150aa2d2dd6/LICENSE.md) is MIT. Check permissions separately for formulas, images and records.

Sources checked on 28 December 2026.
