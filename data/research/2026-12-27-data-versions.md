# 脉搏、舌图和问卷数据怎样对版本

[English](#english) · [研究任务](../../README.md) · [四诊评测](2026-12-27-diagnostic-signals.md)

先记下发布版本、样本单位和适用范围。下表提供公开题录和文件清单入口，图像、病历、问卷回答与软件请按各自的发布条款使用。

| 数据或程序 | 配套研究 | 版本线索 |
|---|---|---|
| [血管年龄研究的短时脉搏信号与处理参数](https://doi.org/10.6084/m9.figshare.28287185.v1) | [短时脉搏波数据怎样用于血管年龄研究](https://doi.org/10.1038/s41597-025-05598-1) | 226 人、1,364 个周期。原始波形、处理结果和参数表共 3 个文件。研究目标是血管年龄。 |
| [IF-RCNet 舌形分类与分割代码](https://doi.org/10.5281/zenodo.14874334) | [IF-RCNet 如何区分舌体形状](https://doi.org/10.1038/s41598-025-91823-1) | 代码标记 v1.0.0。仓库说明与论文摘要使用的模块名不同。 |
| [粤语老年中医体质量表的题目修订对照](https://doi.org/10.6084/m9.figshare.26625598.v1) | [老年人中医体质量表怎样改成粤语版本](https://doi.org/10.1186/s13020-023-00805-w) | 第二份附件对照题目修订。另有试读和验证两组人群资料。 |
| [韩国四象体质问卷与 R 分析程序](https://doi.org/10.5281/zenodo.20374965) | [v1.0.0](https://github.com/sk2013ny/sasang-self-perception-psychometrics/tree/v1.0.0) | 983 人的回答与八步 R 程序。版本说明仍标注投稿中。 |
| [韩国传统医学研究关键词与词频附件](https://doi.org/10.6084/m9.figshare.8795660.v1) | [韩国传统医学研究主题如何随时间变化](https://doi.org/10.1186/s12906-019-2562-0) | 完整关键词表和筛选后词频表分别有 41,873 和 1,123 个词条。 |
| [韩国传统医学医院病历转换为 OMOP 的补充材料](https://doi.org/10.6084/m9.figshare.32087368.v1) | [将韩医院电子病历转换到 OMOP CDM：方法与意义](https://doi.org/10.1186/s12911-026-03418-z) | 目录列一份 Word 附件。医院原始病历不在这份目录中。 |

### 上海舌图有几个独立来源？

[论文](https://doi.org/10.1016/j.dib.2020.106153) · [Harvard Dataverse](https://doi.org/10.7910/dvn/cojzmq) · [DataCite v8](https://api.datacite.org/dois/10.7910/dvn/cojzmq)

论文摘要写 688 张，正文资料表写 668 张，论文另提到 100 张样本。第 8 版登记说明写 668 张中的 95 张，格式列表有 234 项 JPEG。登记页明确指出标注集页面提供样本副本。文件数、图片数和人数不能互换。

| IEEE 登记页面 | 指向同一页面的 DOI | 核查结论 |
|---|---|---|
| [An annotated dataset of tongue images](https://ieee-dataport.org/open-access/annotated-dataset-tongue-images) | [10.21227/7993-ng48](https://doi.org/10.21227/7993-ng48) · [10.21227/9fzv-9h50](https://doi.org/10.21227/9fzv-9h50) · [10.21227/hn2y-rh87](https://doi.org/10.21227/hn2y-rh87) | Harvard 登记指明的样本副本 |
| [A labeled dataset of tongue images](https://ieee-dataport.org/open-access/labeled-dataset-tongue-images) | [10.21227/azdg-sb30](https://doi.org/10.21227/azdg-sb30) · [10.21227/knp5-0e73](https://doi.org/10.21227/knp5-0e73) | 未核对文件，保留各编号 |
| [A sample of the labeled dataset of tongue images](https://ieee-dataport.org/open-access/sample-labeled-dataset-tongue-images) | [10.21227/6rd3-k325](https://doi.org/10.21227/6rd3-k325) · [10.21227/90cb-wy23](https://doi.org/10.21227/90cb-wy23) · [10.21227/t9qt-f241](https://doi.org/10.21227/t9qt-f241) · [10.21227/mtt8-q366](https://doi.org/10.21227/mtt8-q366) | 未核对文件，保留各编号 |

### 三个容易混淆的比较

- [韩国八体质研究怎样比较两组健康志愿者](https://doi.org/10.14814/phy2.15459) · [韩国四象体质分类用哪种算法](https://doi.org/10.5392/jkca.2009.9.10.249) — 八体质中的两类与四象体质分类使用不同标签。
- [从 652 段面部视频提取脉搏波](https://doi.org/10.1016/j.compbiomed.2023.107112) · [怎样把面部关键点变成可比较的参数](https://doi.org/10.21037/atm-22-3580) — 面部视频提取脉搏信号，静态图像测量面部形态。
- [生成图像能否帮助舌图分类](https://doi.org/10.1186/s12880-025-01909-5) · [用生成对抗网络合成腕部脉搏波](https://doi.org/10.3390/s23031450) — 图像合成与波形生成的评价方法不同。

### 脉诊仪、手指定位和脉图

| 论文 | 阅读提示 |
|---|---|
| [把手指感到的脉动变成可记录的信号](https://doi.org/10.1109/iccme.2007.4382059) | 复现时先确认接触位置和施压力度，再看波形。 |
| [怎样给指下脉感设定共同参照](https://doi.org/10.1016/j.eujim.2012.03.004) | 比较同系列结果时，先确认篇次和参照人群。 |
| [用三个传感器同时记录加压时的脉搏](https://doi.org/10.14326/abe.10.113) | 样本只涉及 12 名成年男性，设备测量结果的适用范围有限。 |
| [用多普勒血流速度分析腕脉](https://doi.org/10.4236/jbise.2010.34050) | 多普勒记录的是血流速度，不能直接套用压力波的幅值标准。 |
| [用三维脉图核对脉诊测量](https://doi.org/10.1016/j.eujim.2016.06.017) | 先回到原文确认三条坐标轴分别代表什么。 |
| [早期脉诊设备如何模拟轻按和重按](https://doi.org/10.1142/s0192415x87000199) | 这三档数值是实验负荷。比较不同传感器时还要核对接触面积。 |
| [寸关尺的手指位置如何统一](https://doi.org/10.3727/036012907815844156) | 跨设备复现时记录手腕参照点和传感器间距。 |
| [怎样让手腕回到相同的测量位置](https://doi.org/10.1109/bmei.2011.6098633) | 手腕摆放造成的变化应和生理变化分开检查。 |
| [双传感脉诊仪如何描述脉象](https://doi.org/10.1109/bmei.2011.6098473) | 比较传统描述和波形时，逐项查明变量定义。 |

### 体质、腕脉分类和波形生成

| 论文 | 阅读提示 |
|---|---|
| [韩国四象体质分类用哪种算法](https://doi.org/10.5392/jkca.2009.9.10.249) | 先查清筛选掉了哪些样本，再判断模型适用于谁。 |
| [脑梗死研究中怎样比较脉波与四象体质](https://doi.org/10.3831/kpi.2007.10.2.119) | 区分疾病分组和体质分组，二者的标签含义不同。 |
| [反向传播神经网络怎样区分脉象](https://doi.org/10.1109/icbbe.2007.164) | 网络收敛快慢和新样本识别能力要分别评估。 |
| [韩国八体质研究怎样比较两组健康志愿者](https://doi.org/10.14814/phy2.15459) | 这项研究只比较八体质中的两类。不能直接套用四象体质标签。 |
| [儿童脉搏波幅度与近视的横断面研究](https://doi.org/10.3389/fmed.2026.1815599) | 同一次调查观察到的关联不能证明因果或预测未来变化。 |
| [短时脉搏波数据怎样用于血管年龄研究](https://doi.org/10.1038/s41597-025-05598-1) | 这份资料可用于比较脉搏信号处理方法。预测目标是血管年龄，没有中医脉象标签。 |
| [用生成对抗网络合成腕部脉搏波](https://doi.org/10.3390/s23031450) | 合成波形和真实波形要分开标记。新增周期不能当成新增参与者。 |

### 色卡、面部图像与体质问卷

| 论文 | 阅读提示 |
|---|---|
| [手机看诊怎样还原皮肤和舌头的颜色](https://doi.org/10.1007/s10015-022-00731-4) | 图像颜色和心率是两种输出，需要分别验证。 |
| [不同手机拍出的舌色怎样校准](https://doi.org/10.1007/s10015-020-00627-1) | 比较校色前后的误差，还要保留设备和照明条件。 |
| [从面部、嘴唇和舌象特征辨别虚实](https://doi.org/10.1177/00368504251386320) | 特征提取和整套分型系统的得分要分开读。 |
| [面色和舌象如何用于体质辨识研究](https://doi.org/10.1155/2022/6950529) | 专家讨论涉及九类，评分图验证只针对其中一类。 |
| [从 652 段面部视频提取脉搏波](https://doi.org/10.1016/j.compbiomed.2023.107112) | 先查每人录制几段视频，再确认不同人的数据是否分开评估。 |
| [怎样把面部关键点变成可比较的参数](https://doi.org/10.21037/atm-22-3580) | 关键点数量、最后使用的变量数和受试者人数应分别记录。 |
| [将人脸的颜色和卷积特征用于体质分类](https://doi.org/10.1155/2017/9846707) | 比较前要核对类别数、分布和体质标签如何产生。 |
| [中医面色观察怎样转为仪器测量](https://doi.org/10.3736/jcim20090801) | 这是测量方法的背景资料，不能当成图像模型的测试成绩。 |
| [老年人中医体质量表怎样改成粤语版本](https://doi.org/10.1186/s13020-023-00805-w) | 区分初次试读、问卷验证和专家定稿三步的人数。 |

### 舌体轮廓、齿痕和颜色

| 论文 | 阅读提示 |
|---|---|
| [同时用颜色和位置从照片里找到舌体](https://doi.org/10.1109/icbbe.2009.5162213) | 复现时保留嘴唇等背景区域，才能观察误分割。 |
| [先增强颜色再沿亮度变化寻找舌缘](https://doi.org/10.1109/bibm.2015.7359818) | 要同时核对色调阈值、增强区域和亮度通道。 |
| [用直方图定位舌体再细化边缘](https://doi.org/10.1109/bibm.2014.6999330) | 先检查定位框是否完整，再评价轮廓是否准确。 |
| [不明显的齿痕怎样从舌缘找出来](https://doi.org/10.1109/cisp.2010.5647477) | 边界定位出错时，曲率也会变化。先单独检查分割质量。 |
| [先估计初始轮廓，再让边界贴近舌体](https://doi.org/10.1109/apccas50809.2020.9301710) | 对照不同光照、舌形和分辨率下的失败案例。 |
| [生成图像能否帮助舌图分类](https://doi.org/10.1186/s12880-025-01909-5) | 查看舌图对应的单项结果，并确认测试集只含独立的真实图像。 |
| [舌背照片会透露哪些与任务无关的个人特征](https://doi.org/10.1155/2024/5551209) | 检查不同分组的年龄等特征是否平衡，并遵守原始同意范围。 |
| [舌体分割模型能否适应不同伸舌姿势](https://doi.org/10.1007/s11517-024-03051-w) | 这是可借鉴的口腔图像分割方法，不能由分割分数推断辨证能力。 |
| [融合三种颜色表示分析舌背图像](https://doi.org/10.1016/j.compbiomed.2023.106652) | 应先核对采集设备和颜色预处理能否在另一批照片上复现。 |
| [用高光谱图像分析舌色](https://doi.org/10.1016/j.compmedimag.2008.12.004) | 光谱通道与普通相机的三个颜色通道不同，需注明传感器和波段。 |

### 门诊病历与研究网络

| 论文 | 阅读提示 |
|---|---|
| [流感样疾病病历里有哪些处方组合](https://doi.org/10.2147/jmdh.s521388) | 共现频率描述处方习惯，无法单独说明治疗效果。 |
| [韩国传统医学研究主题如何随时间变化](https://doi.org/10.1186/s12906-019-2562-0) | 原始关键词表和筛选后的词频表用途不同，画网络前先检查收词规则。 |

核查于 2026-12-27。相关研究的并列阅读不代表它们使用了同一批数据。

## English

[Research tasks](../../README_EN.md) · [Diagnostic signals](2026-12-27-diagnostic-signals.md#english)

Start with the release, counting unit and intended task. Use the original terms for images, medical records, questionnaire responses and software.

| Data or software | Study | Version check |
|---|---|---|
| [Short pulse recordings for vascular age prediction](https://doi.org/10.6084/m9.figshare.28287185.v1) | [A short recorded pulse dataset for vascular age prediction in China](https://doi.org/10.1038/s41597-025-05598-1) | 226 participants, 1,364 cycles and three files. The target is vascular age. |
| [IF-RCNet v1.0.0](https://doi.org/10.5281/zenodo.14874334) | [Tongue shape classification based on IF-RCNet](https://doi.org/10.1038/s41598-025-91823-1) | Tag v1.0.0. Module names differ between the repository and the abstract. |
| [TCMECQ-C wording comparison](https://doi.org/10.6084/m9.figshare.26625598.v1) | [Validation of the Cantonese version of the Traditional Chinese Medicine (TCM) Body constitution Questionnaire in elderly people](https://doi.org/10.1186/s13020-023-00805-w) | Supplement 2 compares wording. Pilot and validation groups have separate summaries. |
| [Sasang questionnaire responses and R analysis](https://doi.org/10.5281/zenodo.20374965) | [v1.0.0](https://github.com/sk2013ny/sasang-self-perception-psychometrics/tree/v1.0.0) | 983 responses and an eight-step R analysis. The release describes a submitted manuscript. |
| [OASIS keyword tables and frequencies](https://doi.org/10.6084/m9.figshare.8795660.v1) | [Research trends in Korean medicine based on temporal and network analysis](https://doi.org/10.1186/s12906-019-2562-0) | The full keyword and filtered frequency tables list 41,873 and 1,123 entries. |
| [Korean hospital OMOP conversion supplement](https://doi.org/10.6084/m9.figshare.32087368.v1) | [将韩医院电子病历转换到 OMOP CDM：方法与意义](https://doi.org/10.1186/s12911-026-03418-z) | One Word attachment is listed. Hospital records are not in this inventory. |

### Which Shanghai records share samples?

[Paper](https://doi.org/10.1016/j.dib.2020.106153) · [Harvard Dataverse](https://doi.org/10.7910/dvn/cojzmq) · [DataCite v8](https://api.datacite.org/dois/10.7910/dvn/cojzmq)

The abstract reports 688 images and the data table gives 668. The paper mentions 100 samples. Version 8 describes 95 of 668 and lists 234 JPEG format entries. The record identifies the annotated page as a copy of samples. File, image and participant counts differ.

| IEEE page | DOIs sharing this page | Finding |
|---|---|---|
| [An annotated dataset of tongue images](https://ieee-dataport.org/open-access/annotated-dataset-tongue-images) | [10.21227/7993-ng48](https://doi.org/10.21227/7993-ng48) · [10.21227/9fzv-9h50](https://doi.org/10.21227/9fzv-9h50) · [10.21227/hn2y-rh87](https://doi.org/10.21227/hn2y-rh87) | Identified as a sample copy by Harvard metadata |
| [A labeled dataset of tongue images](https://ieee-dataport.org/open-access/labeled-dataset-tongue-images) | [10.21227/azdg-sb30](https://doi.org/10.21227/azdg-sb30) · [10.21227/knp5-0e73](https://doi.org/10.21227/knp5-0e73) | File equivalence unverified. Retain the identifiers. |
| [A sample of the labeled dataset of tongue images](https://ieee-dataport.org/open-access/sample-labeled-dataset-tongue-images) | [10.21227/6rd3-k325](https://doi.org/10.21227/6rd3-k325) · [10.21227/90cb-wy23](https://doi.org/10.21227/90cb-wy23) · [10.21227/t9qt-f241](https://doi.org/10.21227/t9qt-f241) · [10.21227/mtt8-q366](https://doi.org/10.21227/mtt8-q366) | File equivalence unverified. Retain the identifiers. |

### Three distinctions for replication

- [Lung- and liver-dominant phenotypes of Korean eight constitution medicine have different profiles of genotype associated with each organ function](https://doi.org/10.14814/phy2.15459) · [Comparisons of the Accuracy of Classification Methods in Sasang Constitution Diagnosis with Pulse Waves](https://doi.org/10.5392/jkca.2009.9.10.249) — Comparing two types from the Eight Constitution system differs from Sasang classification.
- [Predicting blood pressure from face videos using face diagnosis theory and deep neural networks technique](https://doi.org/10.1016/j.compbiomed.2023.107112) · [Objective study of the facial parameters of observations in patients with type 2 diabetes mellitus by machine learning](https://doi.org/10.21037/atm-22-3580) — Videos yield pulse signals. Still images supply facial measurements.
- [MedIENet: medical image enhancement network based on conditional latent diffusion model](https://doi.org/10.1186/s12880-025-01909-5) · [Towards Generating Realistic Wrist Pulse Signals Using Enhanced One Dimensional Wasserstein GAN](https://doi.org/10.3390/s23031450) — Image augmentation and waveform generation need different evaluation measures.

### Pulse instruments, finger placement and mapping

| Study | Reading note |
|---|---|
| [A preliminary Research on Analysis of Pulse Diagnosis](https://doi.org/10.1109/iccme.2007.4382059) | Record contact position and applied force before comparing waveforms. |
| [Possibility of quantifying TCM finger-reading sensations: II. An example of health standardization](https://doi.org/10.1016/j.eujim.2012.03.004) | Check the part number and reference population when comparing the series. |
| [Preliminary Study of an Objective Evaluation Method for Pulse Diagnosis using Radial Artery Pulse Measurement Device](https://doi.org/10.14326/abe.10.113) | The small, all-male adult sample limits generalization. |
| [Wrist blood flow signal-based computerized pulse diagnosis using spatial and spectrum features](https://doi.org/10.4236/jbise.2010.34050) | Doppler velocity and pressure wave amplitudes use different scales. |
| [Non-invasive holistic health measurements using pulse diagnosis: I. Validation by three-dimensional pulse mapping](https://doi.org/10.1016/j.eujim.2016.06.017) | Verify the meaning of each axis in the original map. |
| [An objective method of pulse diagnosis](https://doi.org/10.1142/s0192415x87000199) | These values are loads. Compare sensor contact areas before converting them to pressures. |
| [How to standardize 3 finger positions of examiner for palpating radial pulses at wrist in traditional Chinese medicine](https://doi.org/10.3727/036012907815844156) | Record the wrist landmarks and sensor spacing when moving between devices. |
| [The Wrist Fixer System of Three Position and Nine Indicators Pulse Diagnosis Instrument](https://doi.org/10.1109/bmei.2011.6098633) | Check the effect of wrist placement separately from physiological changes. |
| [Exploring the conventional pulse conditions using bi-sensing pulse diagnosis instrument](https://doi.org/10.1109/bmei.2011.6098473) | Check how each traditional descriptor is mapped to a waveform variable. |

### Constitutions, classification and signal generation

| Study | Reading note |
|---|---|
| [Comparisons of the Accuracy of Classification Methods in Sasang Constitution Diagnosis with Pulse Waves](https://doi.org/10.5392/jkca.2009.9.10.249) | Check who was excluded before deciding where the classifier applies. |
| [Comparative Study on the Pulse Wave Variables and Sasang Constitution in Cerebral Infarction Patients and Healthy Subjects](https://doi.org/10.3831/kpi.2007.10.2.119) | Keep the disease groups and constitutional labels separate. |
| [TCM Pulse-Condition Classification Method Based on BP Neural Network](https://doi.org/10.1109/icbbe.2007.164) | Assess training speed separately from performance on unseen recordings. |
| [Lung- and liver-dominant phenotypes of Korean eight constitution medicine have different profiles of genotype associated with each organ function](https://doi.org/10.14814/phy2.15459) | Only two of the eight groups were studied. Do not substitute Sasang labels. |
| [Objective pulse wave amplitude as a potential systemic correlate in childhood myopia: a digital TCM-based study](https://doi.org/10.3389/fmed.2026.1815599) | A cross-sectional association cannot establish cause or predict future changes. |
| [A short recorded pulse dataset for vascular age prediction in China](https://doi.org/10.1038/s41597-025-05598-1) | Use it to compare signal processing. The target is vascular age, without TCM pulse-pattern labels. |
| [Towards Generating Realistic Wrist Pulse Signals Using Enhanced One Dimensional Wasserstein GAN](https://doi.org/10.3390/s23031450) | Flag synthetic waveforms separately. Generated cycles do not add participants. |

### Color charts, facial analysis and questionnaires

| Study | Reading note |
|---|---|
| [Development of telemedicine tools with an emphasis on visual observation](https://doi.org/10.1007/s10015-022-00731-4) | Check color reproduction and heart rate as separate outputs. |
| [Development of a camera-based remote diagnostic system focused on color reproduction using color charts](https://doi.org/10.1007/s10015-020-00627-1) | Record devices and lighting alongside the change in color error. |
| [Traditional Chinese medicine-based pattern differentiation system of deficiency and excess using traditional Chinese medicine-based inspection characteristics](https://doi.org/10.1177/00368504251386320) | Separate individual sign recognition from final classification. |
| [Traditional Chinese Medicine Constitution Identification Based on Objective Facial and Tongue Features: A Delphi Study and a Diagnostic Nomogram for Blood Stasis Constitution](https://doi.org/10.1155/2022/6950529) | The nine-type consensus and the single-type validation have different scopes. |
| [Predicting blood pressure from face videos using face diagnosis theory and deep neural networks technique](https://doi.org/10.1016/j.compbiomed.2023.107112) | Check clips per participant and whether evaluation separates participants. |
| [Objective study of the facial parameters of observations in patients with type 2 diabetes mellitus by machine learning](https://doi.org/10.21037/atm-22-3580) | Record landmarks, retained predictors and participant counts separately. |
| [Deep Convolutional Neural Networks for Classifying Body Constitution Based on Face Image](https://doi.org/10.1155/2017/9846707) | Check the class count, distribution and label source before comparing accuracy. |
| [Determination methods for inspection of the complexion in traditional Chinese medicine: a review](https://doi.org/10.3736/jcim20090801) | Use this as methodological background, not as an image model benchmark. |
| [Validation of the Cantonese version of the Traditional Chinese Medicine (TCM) Body constitution Questionnaire in elderly people](https://doi.org/10.1186/s13020-023-00805-w) | Keep the pilot, validation and expert review groups separate. |

### Tongue outlines, tooth marks and color

| Study | Reading note |
|---|---|
| [A Novel Approach for Tongue Image Extraction Based on Combination of Color and Space Information](https://doi.org/10.1109/icbbe.2009.5162213) | Retain lips and surrounding pixels when checking segmentation errors. |
| [A novel automatic tongue image segmentation algorithm: Color enhancement method based on L*a*b* color space](https://doi.org/10.1109/bibm.2015.7359818) | Verify the hue threshold, region of enhancement and lightness channel. |
| [Automatic tongue image segmentation based on histogram projection and matting](https://doi.org/10.1109/bibm.2014.6999330) | Check whether localization covers the whole tongue before scoring its contour. |
| [The recognition of the teeth marks of tongue based on the improved level set in TCM](https://doi.org/10.1109/cisp.2010.5647477) | A wrong boundary changes curvature. Inspect segmentation quality separately. |
| [Automatic Tongue Image Segmentation Based on Thresholding and an Improved Level Set Model](https://doi.org/10.1109/apccas50809.2020.9301710) | Inspect failures across lighting, tongue shapes and image resolutions. |
| [MedIENet: medical image enhancement network based on conditional latent diffusion model](https://doi.org/10.1186/s12880-025-01909-5) | Read the tongue subset separately and check for an independent real-image test set. |
| [Using Advanced Convolutional Neural Network Approaches to Reveal Patient Age, Gender, and Weight Based on Tongue Images](https://doi.org/10.1155/2024/5551209) | Check demographic balance across splits and respect the scope of consent. |
| [Deep Upscale U-Net for automatic tongue segmentation](https://doi.org/10.1007/s11517-024-03051-w) | This is an adjacent segmentation method. Its scores do not measure syndrome differentiation. |
| [Multiple color representation and fusion for diabetes mellitus diagnosis based on back tongue images](https://doi.org/10.1016/j.compbiomed.2023.106652) | Check whether acquisition and color processing can be reproduced on another image set. |
| [Tongue color analysis and discrimination based on hyperspectral images](https://doi.org/10.1016/j.compmedimag.2008.12.004) | Report the sensor and spectral bands when comparing these results with RGB cameras. |

### Clinic records and literature networks

| Study | Reading note |
|---|---|
| [Diagnostic Features and Prescription Rules of Influenza-Like Illnesses in Traditional Chinese Medicine: A Data Mining Approach](https://doi.org/10.2147/jmdh.s521388) | Co-occurrence describes prescribing patterns and cannot establish effectiveness. |
| [Research trends in Korean medicine based on temporal and network analysis](https://doi.org/10.1186/s12906-019-2562-0) | Review the selection rules before building a network from the filtered keyword table. |

Checked on 27 December 2026. Studies grouped for comparison may use different data.
