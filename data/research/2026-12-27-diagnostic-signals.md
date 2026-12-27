# 舌象、脉象和闻诊研究怎样比较

[English](#english) · [回到研究任务](../../README.md) · [选舌图数据](2026-12-27-tongue.md)

比较前先写下四件事。谁提供了样本，记录以人、图片还是周期计数，标签是谁给的，测试时有没有出现同一个人的其他记录。

### 先查数据和标注

| 资料 | 阅读时注意 |
|---|---|
| [TonguExpert 舌象数据库与在线分析平台](https://www.biosino.org/TonguExpert/index) | 平台列出 5,992 名参与者的脱敏舌图和 697 项特征。9 项分类特征含 4 项人工标注与 5 项模型预测，另外 688 项记录颜色、形状和纹理等连续特征。 |
| [复查舌图样本筛选和裂纹分级](https://doi.org/10.5281/zenodo.24272418) | 这套程序复查 TMC-Tongue 第 5 版与 TonguExpert 的白苔标注、裂纹分级和样本筛选。作者提供核对脚本、环境记录和预期输出。 |
| [舌图筛查综述的第一份补充材料](https://doi.org/10.6084/m9.figshare.30673110.v1) | 出版方在 Figshare 单独登记了第一份补充材料。第 1 版文件目录列出一个压缩包，可按原综述的 DOI 找到正文。 |
| [Dr. Tongue 用局部体征识别多项舌象标签](https://doi.org/10.1609/aaai.v39i2.32230) | 模型先调整图像以减小拍摄环境的影响，再用 SignNet 寻找不同体征。一次预测可以保留多个标签。 |

### 同名 TongueNet 怎样区分

2019 年的工作定位并分割舌体。RTC_TongueNet 和 GA-TongueNet 也研究分割。另有一篇 TongueNet 做多模态、多标签分类。检索时保留 DOI，比较时核对输出是轮廓、位置还是类别。

[TongueNet 2019](https://doi.org/10.1109/access.2019.2946681) · [RTC_TongueNet](https://doi.org/10.1177/20552076241242773) · [GA-TongueNet](https://pubmed.ncbi.nlm.nih.gov/40630393/) · [TongueNet 2025](https://doi.org/10.3389/fphys.2025.1527751)

### 舌体边界和舌苔覆盖

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [用高光谱图像分割舌体](https://doi.org/10.1364/ao.46.008328) | 2007 | 比较普通手机照片之前，先确认输入包含哪些波段。 |
| [用模糊聚类和遗传算法分割彩色舌图](https://doi.org/10.1117/12.382912) | 2000 | 检查初始聚类中心和随机种子对结果的影响。 |
| [改进活动轮廓的起始位置](https://doi.org/10.1109/wcica.2004.1343785) | 2004 | 对照不同起始位置，查看舌尖和舌根附近的轮廓偏差。 |
| [舌体分割前先去除口周干扰](https://doi.org/10.11113/jt.v78.7129) | 2016 | 测试唇色接近舌色、光照不均时的失败样例。 |
| [用随机游走划分舌体与背景](https://doi.org/10.4028/www.scientific.net/amm.462-463.338) | 2013 | 要复现分割，先找出初始标记点是怎样确定的。 |
| [TongueNet 先定位舌体，再勾出轮廓](https://doi.org/10.1109/access.2019.2946681) | 2019 | 同名模型可能做多标签分类。检索时同时注明年份、任务和 DOI。 |
| [用多级阈值切分舌图](https://doi.org/10.1088/1742-6596/1196/1/012072) | 2019 | 在新图像上固定参数复测，避免只报告调参集表现。 |
| [在 DeepLabv3+ 中保留舌体边缘](https://doi.org/10.1049/ipr2.12425) | 2022 | 核对是否把背景也计入平均值，并单看舌体边缘。 |
| [舌苔覆盖到哪里？用改进的 TransUNet 勾边](https://doi.org/10.3390/s24144455) | 2024 | 先看人工标注有没有把舌体和舌苔分开，再比较重叠程度。 |
| [先分割舌体，再判断舌色](https://doi.org/10.1016/j.dcmed.2022.10.002) | 2022 | 用人工轮廓和模型轮廓各测一次，判断分割误差对颜色分类的影响。 |

### 亮度、色卡与反光

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [用色卡和支持向量回归校正舌色](https://doi.org/10.1109/icmlc.2005.1527836) | 2005 | 看色卡覆盖的颜色是否接近真实舌色范围。 |
| [用根多项式回归校正舌图颜色](https://doi.org/10.1109/itaic.2019.8785453) | 2019 | 把拟合色块和检验色块分开，并核对不同光源下的色差。 |
| [用舌图统计颜色分布](https://doi.org/10.1109/tip.2013.2284070) | 2013 | 对比其他色彩空间前，记录相机和校色方法。 |
| [如何选择适合分析舌苔的区域](https://doi.org/10.1109/ipta.2008.4743772) | 2008 | 先看哪些像素被排除，特别是反光和阴影附近。 |
| [去除舌面反光后再做证型分类](https://doi.org/10.1109/bibmw.2012.6470318) | 2012 | 用相同测试图比较去反光前后的变化，核查颜色是否失真。 |
| [亮度改变时，面色测量会怎样变](https://doi.org/10.3736/jcim20111209) | 2011 | 跨设备分析面色时，先核对光照和亮度基准。 |
| [用光谱比较不同面部测点的颜色](https://doi.org/10.3736/jcim20120110) | 2012 | 查看测量点如何定位，问卷分组和证型分组应分别解释。 |
| [TCMINet 如何区分面部不同区域](https://doi.org/10.1109/access.2020.2995202) | 2020 | 复现先核对每个区域的标注规范和数据获取条件。 |

### 舌面特征与多标签任务

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [用模糊规则表示舌诊中的证型判断](https://doi.org/10.1109/fuzzy.1999.793222) | 1999 | 追溯每条规则及其取值范围由谁确定。 |
| [在同一套舌图上比较机器学习方法](https://doi.org/10.1109/icics.2007.4449631) | 2007 | 重做实验时记录特征、预处理方式和样本划分。 |
| [303 张舌图中的形状特征](https://doi.org/10.1109/bibmw.2012.6470316) | 2012 | 看舌头伸出角度和拍摄距离是否影响轮廓。 |
| [用成对样本训练舌图分类器](https://doi.org/10.1109/isssr.2016.021) | 2016 | 构造样本对之前先划分训练与测试人群，避免同一张图出现在两边。 |
| [没有标签的舌图如何参与分类](https://doi.org/10.1109/cisp.2009.5304129) | 2009 | 核对训练是否看过测试图片，区分直推实验与全新样本测试。 |
| [用类别之外的样本约束舌图分类](https://doi.org/10.1109/bmei.2010.5640046) | 2010 | 复现时应写明辅助样本来自哪里，以及如何筛选。 |
| [用颜色词典和成对特征比较舌图](https://doi.org/10.1109/bibm.2016.7822686) | 2016 | 检查词典是否只用训练数据建立。 |
| [把预训练图像特征用于舌图分类](https://doi.org/10.1109/iccia49625.2020.00027) | 2020 | 先确定哪些网络层保持不变，再比较重新训练后的效果。 |
| [把体质研究中的舌象描述改成图像特征](https://doi.org/10.1109/iccwamtip.2015.7493986) | 2015 | 查清体质标签来自量表还是医师判断，以及能否一人多标。 |
| [一套模型如何同时识别多项舌象特征](https://doi.org/10.1109/itoec49072.2020.9141557) | 2020 | 同时报告每项任务的标注量、缺失标签和识别结果。 |
| [用 Cv-Swin Transformer 分类舌象](https://doi.org/10.1109/access.2024.3486118) | 2024 | 图片数量和人数应分别记录，再查十个类别是否均衡。 |
| [TIM-Net 同时查看舌体整体和局部](https://doi.org/10.1049/ipr2.13070) | 2024 | 检查少见标签会不会在筛选阶段被过早舍弃。 |
| [用轻量化 YOLOv8 定位齿痕和裂纹](https://doi.org/10.1038/s41598-025-86001-2) | 2025 | 复现时需注明框的重叠阈值，不能把检测精度当成患者分类准确率。 |
| [用卷积网络比较两组舌图](https://doi.org/10.1049/joe.2019.1151) | 2020 | 两组图片数量相同，实际人群中的类别比例仍需另查。 |
| [舌象和口腔微生物信息怎样一起用于分类](https://doi.org/10.1016/j.heliyon.2024.e29269) | 2024 | 分别看只用图像、只用微生物信息以及合并输入的结果。 |
| [人工智能舌诊研究主要在预测什么](https://doi.org/10.53388/mhm2021b0329001) | 2021 | 整理研究时把图像分割、特征识别和最终分类分开列。 |
| [手机处理舌图需要多少计算量](https://doi.org/10.1109/skima.2016.7916193) | 2016 | 将理论计算量与同一设备上的实测耗时分开报告。 |

### 脉搏测量和传感器

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [韩国脉诊设备如何演变](https://doi.org/10.1016/j.imr.2013.01.003) | 2013 | 跨年代对照时检查传感器数量、取脉部位和施压方式。 |
| [腕脉研究怎么从采集走到评测](https://doi.org/10.1016/j.compbiomed.2022.105312) | 2022 | 复现前先列出传感器类型、采集部位和训练测试划分。 |
| [用可穿戴薄膜传感器捕捉脉搏](https://doi.org/10.1002/adfm.201803413) | 2018 | 先核对器件灵敏度和重复测量误差，再看下游任务。 |
| [非接触测量如何找到腕部脉搏位置](https://doi.org/10.3390/s150509899) | 2015 | 分别核对找到测量点的误差和读出波形的误差。 |
| [用柔性压力传感器寻找清晰的腕脉信号](https://doi.org/10.1002/adma.202410312) | 2025 | 比较设备前先查定位和选取最佳压力的规则。 |
| [边调压力边采集多路腕脉信号](https://doi.org/10.1038/s41378-024-00703-7) | 2024 | 记录各路信号的压力变化，区分压力传感器性能和算法表现。 |
| [采到的脉象能否在另一端复现](https://doi.org/10.19852/j.cnki.jtcm.2025.01.021) | 2025 | 先比对输入和复现的波形，再单独评估脉象分类。 |
| [用光学干涉记录腕部细微起伏](https://doi.org/10.1155/2018/4187349) | 2018 | 与接触式设备比较前，要区分位移和压力两种测量量。 |
| [用麦克风记录寸关尺的脉搏声](https://doi.org/10.3390/s150408712) | 2015 | 脉搏声与说话声的来源不同，查数据时要先分清。 |
| [把多路传感器记录合并为脉搏特征](https://doi.org/10.1109/jbhi.2015.2392132) | 2016 | 检查不同通道是否同步，并与单通道结果比较。 |
| [怎样量化取脉的深浅](https://doi.org/10.1016/j.compbiomed.2014.10.016) | 2015 | 分别记录传感器移动距离和血管本身的变化。 |
| [把双腕六处的脉诊记录转成可比较的数值](https://doi.org/10.1155/2012/685094) | 2012 | 先区分医师评分与传感器原始读数，并查看评分者之间的一致性。 |

### 从波形到分类

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [把腕脉波形分解为少量基本成分](https://doi.org/10.1016/j.cmpb.2022.106766) | 2022 | 比较时先统一类别数和每类人数。 |
| [把光电脉搏信号画成二维图再提取特征](https://doi.org/10.1080/10255842.2021.2002306) | 2022 | 核查图像坐标和缩放方式，避免把绘图差异当作波形差异。 |
| [6,075 个脉搏周期怎样分组比较](https://doi.org/10.1155/2018/1976041) | 2018 | 6,075 是周期数。核对有多少独立受试者，同一人的周期是否跨组。 |
| [用傅里叶级数拟合桡动脉脉搏波](https://doi.org/10.1016/j.cmpb.2018.04.019) | 2019 | 复现时要说明用了多少分量，以及如何判断拟合误差。 |
| [把一维腕脉序列改写成二维特征](https://doi.org/10.1109/jbhi.2016.2628238) | 2017 | 检查矩阵每一行对应多长时间，是否依赖预先切好的脉搏周期。 |
| [从图像里的脉搏曲线区分波形](https://doi.org/10.1007/s10916-016-0568-4) | 2016 | 检查曲线起点偏移或周期长度变化时的识别结果。 |
| [用递归分析比较脉搏波形变化](https://doi.org/10.1016/s0254-6272(13)60073-4) | 2012 | 小样本组间差异还要在独立人群中检验。 |
| [韩国研究如何记录右关脉波](https://doi.org/10.1109/embc.2012.6346100) | 2012 | 保留左右手和采集位置，避免将不同部位的数据混用。 |
| [用阵列信号量化弦脉](https://doi.org/10.1089/acm.2012.0047) | 2012 | 核对每组的人数和类别定义，再读各类识别率。 |
| [用模糊神经网络区分 18 类脉象](https://doi.org/10.1109/iembs.2007.4352997) | 2007 | 查看易混类别和每类样本量，不能单凭总准确率比较系统。 |
| [用序列压缩特征分析不规则脉律](https://doi.org/10.1109/iembs.2005.1615496) | 2005 | 确认每个样本覆盖的时间长度，以及同一受试者是否贡献了多个片段。 |
| [用波速和反射特征描述脉象](https://doi.org/10.1109/icca.2010.5524147) | 2010 | 查清波速由哪些测点估计，反射因子采用什么定义。 |
| [把个人活动记录与脉搏特征结合起来](https://doi.org/10.1109/globecom38437.2019.9014237) | 2019 | 查看活动统计的时间窗与测脉时间是否对应。 |
| [脉象和问诊信息如何共同参与风险分类](https://doi.org/10.1016/j.jbi.2024.104701) | 2024 | 五折结果反映本研究的划分。还需核对不同机构的独立验证。 |

### 声音、医师一致性与多种输入

| 论文或会议报告 | 年份 | 复现前核对 |
|---|---|---|
| [用声音的复杂程度区分闻诊样本](https://doi.org/10.1155/2012/247012) | 2012 | 比较前检查录音内容、话筒和房间噪声是否一致。 |
| [把闻诊声音分解后交给分类器](https://doi.org/10.1504/ijbra.2010.037984) | 2010 | 核对特征选择是否仅在训练样本中完成。 |
| [308 份闻诊声音样本如何分组](https://doi.org/10.3736/jcim20101005) | 2010 | 每组数量相差较大，比较时应同时报告各组结果。 |
| [三位医师对同一组四诊观察有多一致](https://doi.org/10.1089/acm.2008.0554) | 2009 | 建立训练标签时可保留各人的原始判断，再说明怎样形成共识。 |
| [同一批患者的辨证结论为何不同](https://doi.org/10.1089/acm.2005.11.415) | 2005 | 模型复现某位医师的判断，与模型接近多人共识，应分开评估。 |
| [加入中医症状后，分类结果改变了多少](https://doi.org/10.1016/j.biopha.2021.111367) | 2021 | 在同一批样本上比较加入中医特征前后的结果，另查是否按医院留出测试。 |
| [在 Mars500 隔离实验中做多标签辨证](https://doi.org/10.1155/2015/125736) | 2015 | 同一受试者的连续观测相互关联，需按人和时间检查训练测试划分。 |
| [385 名中医师怎样看待可穿戴设备](https://doi.org/10.1177/20552076221102246) | 2022 | 使用意愿和设备测量准确性需要不同的评价方法。 |

### 引用时注意文献状态

以下三条是参考文献中的版本问题，不能据此判断引用它们的论文也已撤回。

- 被引文献 10.1080/24699322.2018.1560081 被列入重复发表通知，汇总证据时请排除这一重复记录。 [查看通知](https://pubmed.ncbi.nlm.nih.gov/38414207/)
- 文献表中的 DOI 10.1007/s10586-022-03939-y 是一则撤稿通知。被撤回的是另一篇舌图分类研究，不能把通知算作独立实验。 [查看通知](https://doi.org/10.1007/s10586-022-03939-y)
- 参考文献所列 258 名门诊患者睡眠与体质研究已被撤回。该通知针对被引研究。 [查看通知](https://pubmed.ncbi.nlm.nih.gov/38152734/)

核查于 2026-12-27。只汇编公开来源和阅读提示。原文、图片、程序和数据的使用条件分别核实。

## English

[Research tasks](../../README_EN.md) · [Tongue datasets](2026-12-27-tongue.md#english)

Start with the participants, unit of analysis, label source and whether another record from the same person appeared during training.

### Start with records and labels

| Source | What to check |
|---|---|
| [TonguExpert image and phenotype database](https://www.biosino.org/TonguExpert/index) | The portal describes de-identified images from 5,992 people and 697 phenotypes. Four manual labels and five predictions form the nine categorical fields. Another 688 features are continuous. |
| [Tongue image sample selection](https://doi.org/10.5281/zenodo.24272418) | This code compares white-coating annotations, fissure grades and sample selection in TMC-Tongue v5 and TonguExpert. It includes checks, an environment record and expected outputs. |
| [Tongue screening review supplement](https://doi.org/10.6084/m9.figshare.30673110.v1) | The publisher registered the first supplement to the tongue screening review on Figshare. Version 1 lists one archive linked to the review DOI. |
| [Dr. Tongue: Sign-Oriented Multi-label Detection for Remote Tongue Diagnosis](https://doi.org/10.1609/aaai.v39i2.32230) | The model reduces acquisition variation before SignNet identifies local signs for multilabel prediction. |

### Which TongueNet?

The 2019 paper localizes and segments the tongue. RTC_TongueNet and GA-TongueNet also address segmentation. A separate TongueNet study tackles multimodal multilabel classification. Keep the DOI and check the output before comparing.

[TongueNet 2019](https://doi.org/10.1109/access.2019.2946681) · [RTC_TongueNet](https://doi.org/10.1177/20552076241242773) · [GA-TongueNet](https://pubmed.ncbi.nlm.nih.gov/40630393/) · [TongueNet 2025](https://doi.org/10.3389/fphys.2025.1527751)

### Tongue outlines and coating masks

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [Automated tongue segmentation in hyperspectral images for medicine](https://doi.org/10.1364/ao.46.008328) | 2007 | Check the available spectral bands before comparing with phone photographs. |
| [Color tongue image segmentation using fuzzy Kohonen networks and genetic algorithm](https://doi.org/10.1117/12.382912) | 2000 | Test sensitivity to cluster initialization and random seeds. |
| [The segmentation of the body of tongue based on the improved snake algorithm in traditional chinese medicine](https://doi.org/10.1109/wcica.2004.1343785) | 2004 | Compare errors at the tip and base under different initial contours. |
| [A FAST AND EFFECTIVE SEGMENTATION ALGORITHM WITH AUTOMATIC REMOVAL OF INEFFECTIVE FEATURES ON TONGUE IMAGES](https://doi.org/10.11113/jt.v78.7129) | 2016 | Test similar lip and tongue colours and uneven lighting. |
| [A Novel Approach for Color Tongue Image Extraction Based on Random Walk Algorithm](https://doi.org/10.4028/www.scientific.net/amm.462-463.338) | 2013 | Identify how foreground and background seeds were set. |
| [Tonguenet: Accurate Localization and Segmentation for Tongue Images Using Deep Neural Networks](https://doi.org/10.1109/access.2019.2946681) | 2019 | Use year, task and DOI to distinguish this work from similarly named multilabel models. |
| [Tongue Image Segmentation using Hybrid Multilevel Otsu Thresholding and Harmony Search Algorithm](https://doi.org/10.1088/1742-6596/1196/1/012072) | 2019 | Freeze parameters before evaluating on fresh images. |
| [An improved tongue image segmentation algorithm based on Deeplabv3+ framework](https://doi.org/10.1049/ipr2.12425) | 2022 | Check whether the mean includes background and examine boundary errors. |
| [A Novel Tongue Coating Segmentation Method Based on Improved TransUNet](https://doi.org/10.3390/s24144455) | 2024 | Check how annotators separated coating from tongue body before comparing overlap. |
| [Tongue image segmentation and tongue color classification based on deep learning](https://doi.org/10.1016/j.dcmed.2022.10.002) | 2022 | Compare manual and predicted masks to isolate the effect of segmentation errors. |

### Brightness, colour charts and glare

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [SVR based color calibration for tongue image](https://doi.org/10.1109/icmlc.2005.1527836) | 2005 | Check coverage of relevant tongue colours in the calibration chart. |
| [Tongue image color correction method based on root polynomial regression](https://doi.org/10.1109/itaic.2019.8785453) | 2019 | Separate calibration and test patches and compare errors across illuminants. |
| [Statistical analysis of tongue images for feature extraction and diagnostics](https://doi.org/10.1109/tip.2013.2284070) | 2013 | Record camera settings and calibration before comparing colour spaces. |
| [Tongue diagnosis method for extraction of effective region and classification of tongue coating](https://doi.org/10.1109/ipta.2008.4743772) | 2008 | Inspect which pixels were excluded around glare and shadows. |
| [ZHENG classification in Traditional Chinese Medicine based on modified specular-free tongue images](https://doi.org/10.1109/bibmw.2012.6470318) | 2012 | Compare the same test images before and after highlight removal for colour distortion. |
| [Influence of brightness value of supranasal point and apex nasi on dominant wavelength and excitation purity in complexion inspection of healthy adults](https://doi.org/10.3736/jcim20111209) | 2011 | Compare illumination and brightness references before pooling data across devices. |
| [Facial spectrum and color characteristics of five viscera reflecting on the face in sub-health status](https://doi.org/10.3736/jcim20120110) | 2012 | Check landmark placement and interpret the two grouping methods separately. |
| [TCMINet: Face Parsing for Traditional Chinese Medicine Inspection via a Hybrid Neural Network With Context Aggregation](https://doi.org/10.1109/access.2020.2995202) | 2020 | Check annotation rules for each region and verify access to TCMID. |

### Visual features and multilabel tasks

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [Medical application of fuzzy theory to the diagnostic system of tongue inspection in traditional Chinese medicine](https://doi.org/10.1109/fuzzy.1999.793222) | 1999 | Trace how each rule and membership range was chosen. |
| [Machine learning for tongue diagnosis](https://doi.org/10.1109/icics.2007.4449631) | 2007 | Record feature definitions, preprocessing and split assignments. |
| [Features for automated tongue image shape classification](https://doi.org/10.1109/bibmw.2012.6470316) | 2012 | Test sensitivity to protrusion angle and camera distance. |
| [Classification of Tongue Images Based on Doublet SVM](https://doi.org/10.1109/isssr.2016.021) | 2016 | Separate participants before constructing pairs to prevent image overlap. |
| [Tongue Image Classification Based on the TSVM](https://doi.org/10.1109/cisp.2009.5304129) | 2009 | Distinguish exposure to unlabelled test inputs from testing on entirely unseen images. |
| [Tongue image classification based on Universum SVM](https://doi.org/10.1109/bmei.2010.5640046) | 2010 | Document the origin and selection of auxiliary examples. |
| [Classification of tongue images based on doublet and color space dictionary](https://doi.org/10.1109/bibm.2016.7822686) | 2016 | Verify that dictionary construction used the training partition alone. |
| [Classifying Tongue Images using Deep Transfer Learning](https://doi.org/10.1109/iccia49625.2020.00027) | 2020 | Identify frozen layers before comparing fine-tuning strategies. |
| [Extraction of tongue feature related to TCM physique based on image processing](https://doi.org/10.1109/iccwamtip.2015.7493986) | 2015 | Identify how constitution labels were assigned and whether multiple labels were allowed. |
| [Research about Tongue Image of Traditional Chinese Medicine(TCM) Based on Artificial Intelligence Technology](https://doi.org/10.1109/itoec49072.2020.9141557) | 2020 | Report annotation counts, missing labels and performance for each task. |
| [Modernizing Tongue Diagnosis: AI Integration With Traditional Chinese Medicine for Precise Health Evaluation](https://doi.org/10.1109/access.2024.3486118) | 2024 | Count participants separately from images and inspect class balance. |
| [TIM‐Net: A multi‐label classification network for TCM tongue images fusing global‐local features](https://doi.org/10.1049/ipr2.13070) | 2024 | Check whether early filtering suppresses rare labels. |
| [Lightweight YOLOv8 for tongue teeth marks and fissures detection based on C2f_DCNv3](https://doi.org/10.1038/s41598-025-86001-2) | 2025 | Report the overlap threshold. Detection scores cannot measure patient-level classification accuracy. |
| [Using convolutional neural network for diabetes mellitus diagnosis based on tongue images](https://doi.org/10.1049/joe.2019.1151) | 2020 | A balanced image set does not establish performance at population prevalence. |
| [Application of intelligent tongue image analysis in Conjunction with microbiomes in the diagnosis of MAFLD](https://doi.org/10.1016/j.heliyon.2024.e29269) | 2024 | Compare image-only, microbiome-only and combined inputs on a common split. |
| [Application of artificial intelligence in tongue diagnosis of traditional Chinese medicine: A review](https://doi.org/10.53388/mhm2021b0329001) | 2021 | Tabulate segmentation, feature recognition and final classification separately. |
| [Computational complexity of image processing algorithms for an intelligent mobile enabled tongue diagnosis scheme](https://doi.org/10.1109/skima.2016.7916193) | 2016 | Report computational complexity and measured device latency separately. |

### Pulse measurement and sensors

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [Development of pulse diagnostic devices in Korea](https://doi.org/10.1016/j.imr.2013.01.003) | 2013 | Compare sensor counts, sites and applied pressure across generations. |
| [Wrist pulse signal acquisition and analysis for disease diagnosis: A review](https://doi.org/10.1016/j.compbiomed.2022.105312) | 2022 | Record sensor type, measurement site and data splits before replication. |
| [Human Pulse Diagnosis for Medical Assessments Using a Wearable Piezoelectret Sensing System](https://doi.org/10.1002/adfm.201803413) | 2018 | Check sensor sensitivity and repeatability before downstream comparisons. |
| [A non-contact pulse automatic positioning measurement system for traditional Chinese medicine](https://doi.org/10.3390/s150509899) | 2015 | Evaluate localization and waveform recovery separately. |
| [Traditional Chinese Medicine (TCM)-Inspired Fully Printed Soft Pressure Sensor Array with Self-Adaptive Pressurization for Highly Reliable Individualized Long-Term Pulse Diagnostics](https://doi.org/10.1002/adma.202410312) | 2025 | Check sensor placement and pressure selection before comparing devices. |
| [Wearable multichannel-active pressurized pulse sensing platform](https://doi.org/10.1038/s41378-024-00703-7) | 2024 | Track pressure per channel and evaluate sensor performance separately from model performance. |
| [Research and development of the pulse acquisition system and the pulse biomimetic reproduction system](https://doi.org/10.19852/j.cnki.jtcm.2025.01.021) | 2025 | Compare the recorded and reproduced signals before scoring pattern recognition. |
| [Precise Detection of Wrist Pulse Using Digital Speckle Pattern Interferometry](https://doi.org/10.1155/2018/4187349) | 2018 | Distinguish skin displacement from pressure when comparing contact sensors. |
| [A study of new pulse auscultation system](https://doi.org/10.3390/s150408712) | 2015 | Keep wrist sounds separate from speech recordings. |
| [An Optimal Pulse System Design by Multichannel Sensors Fusion](https://doi.org/10.1109/jbhi.2015.2392132) | 2016 | Check synchronization and compare the combined system with individual channels. |
| [Neural network study for standardizing pulse-taking depth by the width of artery](https://doi.org/10.1016/j.compbiomed.2014.10.016) | 2015 | Track sensor motion separately from the change in vessel dimensions. |
| [Validation of a novel traditional chinese medicine pulse diagnostic model using an artificial neural network](https://doi.org/10.1155/2012/685094) | 2012 | Distinguish practitioner ratings from sensor output and check inter-rater agreement. |

### From waveform to classification

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [Pressure wrist pulse signal analysis by sparse decomposition using improved Gabor function](https://doi.org/10.1016/j.cmpb.2022.106766) | 2022 | Match the number of classes and participants per class before comparing scores. |
| [Application research of pulse signal physiology and pathology feature mining in the field of disease diagnosis](https://doi.org/10.1080/10255842.2021.2002306) | 2022 | Inspect plotting scales and coordinates for artifacts unrelated to waveform shape. |
| [Pulse Wave Cycle Features Analysis of Different Blood Pressure Grades in the Elderly](https://doi.org/10.1155/2018/1976041) | 2018 | Count participants separately from cycles and check for participant overlap between splits. |
| [Radial artery pulse waveform analysis based on curve fitting using discrete Fourier series](https://doi.org/10.1016/j.cmpb.2018.04.019) | 2019 | State the component count and how the fitting error was measured. |
| [Generalized Feature Extraction for Wrist Pulse Analysis: From 1-D Time Series to 2-D Matrix](https://doi.org/10.1109/jbhi.2016.2628238) | 2017 | Check row duration and whether cycles must be segmented in advance. |
| [A Distinguishing Arterial Pulse Waves Approach by Using Image Processing and Feature Extraction Technique](https://doi.org/10.1007/s10916-016-0568-4) | 2016 | Test sensitivity to shifted starting points and unequal cycle lengths. |
| [Recurrence quantification analysis on pulse morphological changes in patients with coronary heart disease](https://doi.org/10.1016/s0254-6272(13)60073-4) | 2012 | Check whether the observed group differences replicate in an independent cohort. |
| [Characteristics of the pulse wave in patients with chronic gastritis and the healthy in Korean medicine](https://doi.org/10.1109/embc.2012.6346100) | 2012 | Preserve wrist side and measurement position when combining records. |
| [Stringlike pulse quantification study by pulse wave in 3D pulse mapping](https://doi.org/10.1089/acm.2012.0047) | 2012 | Read class definitions and group sizes alongside class-specific scores. |
| [Pulse image recognition using fuzzy neural network](https://doi.org/10.1109/iembs.2007.4352997) | 2007 | Examine class counts and confusion patterns alongside overall accuracy. |
| [Lempel-ziv decomposition based arrhythmic pulses recognition](https://doi.org/10.1109/iembs.2005.1615496) | 2005 | Check recording duration and repeat segments from the same participant. |
| [Feature extraction and recognition for pulse waveform in Traditional Chinese Medicine based on hemodynamics principle](https://doi.org/10.1109/icca.2010.5524147) | 2010 | Check recording sites and the definition of the reflection factor. |
| [Classification of TCM Pulse Diagnoses Based on Pulse and Periodic Features from Personal Health Data](https://doi.org/10.1109/globecom38437.2019.9014237) | 2019 | Check how the activity window aligns with the pulse recording. |
| [Prediction of hypertension risk based on multiple feature fusion](https://doi.org/10.1016/j.jbi.2024.104701) | 2024 | Look for an independent site evaluation in addition to the five folds. |

### Voice, agreement and multiple inputs

| Paper or proceedings | Year | Replication check |
|---|---|---|
| [Nonlinear Analysis of Auscultation Signals in TCM Using the Combination of Wavelet Packet Transform and Sample Entropy](https://doi.org/10.1155/2012/247012) | 2012 | Check utterances, microphones and background noise across groups. |
| [Objective research of auscultation signals in Traditional Chinese Medicine based on wavelet packet energy and support vector machine](https://doi.org/10.1504/ijbra.2010.037984) | 2010 | Check that feature selection used only training observations. |
| [Application of voice signal collection and analysis in traditional Chinese medicine syndrome differentiation of deficiency and excess](https://doi.org/10.3736/jcim20101005) | 2010 | Report each group separately because class sizes differ substantially. |
| [Understanding the reliability of diagnostic variables in a Chinese Medicine examination](https://doi.org/10.1089/acm.2008.0554) | 2009 | Retain individual observations and document the consensus rule. |
| [Variability in the traditional Chinese medicine (TCM) diagnoses and herbal prescriptions provided by three TCM practitioners for 40 patients with rheumatoid arthritis](https://doi.org/10.1089/acm.2005.11.415) | 2005 | Score agreement with one practitioner separately from agreement with a panel. |
| [Modeling of diagnosis for metabolic syndrome by integrating symptoms into physiochemical indexes](https://doi.org/10.1016/j.biopha.2021.111367) | 2021 | Compare feature sets on the same participants and check for a held-out hospital. |
| [Syndrome Differentiation Analysis on Mars500 Data of Traditional Chinese Medicine](https://doi.org/10.1155/2015/125736) | 2015 | Account for repeated observations by checking both participant and time splits. |
| [Perceptions of traditional Chinese medicine doctors about using wearable devices and traditional Chinese medicine diagnostic instruments: A mixed-methodology study](https://doi.org/10.1177/20552076221102246) | 2022 | Assess willingness to use a device separately from measurement accuracy. |

### Publication status

These notices concern specific cited records. They do not establish a retraction of a citing article.

- The cited DOI 10.1080/24699322.2018.1560081 appears in a duplicate publication notice. Exclude the duplicate record when pooling studies. [Notice](https://pubmed.ncbi.nlm.nih.gov/38414207/)
- Cited DOI 10.1007/s10586-022-03939-y is a retraction notice for a separate tongue classification study. Do not count the notice as an experiment. [Notice](https://doi.org/10.1007/s10586-022-03939-y)
- A cited study of sleep and constitution in 258 outpatients was retracted. The notice concerns the cited paper. [Notice](https://pubmed.ncbi.nlm.nih.gov/38152734/)

Checked 2026-12-27. Verify reuse terms for the papers, images, software and data separately.
