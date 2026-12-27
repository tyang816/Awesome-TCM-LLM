# 针灸 AI 如何定位、记录动作和评估教学？

[English](#english) · [研究任务](../../README.md) · [MedChatZH](2026-12-27-medchatzh.md)

从 7 个问题开始，对照数据存档、专利和论文。涉及不同项目的对照，只说明可比较的研究问题。

| 研究问题 | 怎样核对 | 原始出处 |
|---|---|---|
| 361 个穴位为什么有 670 个坐标？ | Acu361 在一具人体模型上标出 309 个双侧穴位和 52 个中线穴位。左右分开数，就是 670 个位置。 用 CT 重建人体的另一项研究报告约 37% 的穴位能自动关联到解剖标志。这个比例衡量覆盖范围，定位误差还要另测。 | [Acu361 存档](https://zenodo.org/records/25508274) · [CT 人体模型](https://pubmed.ncbi.nlm.nih.gov/24761187/) · [教材与标准](https://pubmed.ncbi.nlm.nih.gov/38649213/) |
| 人和人标的位置差多远？ | 71 名医生在同一人身上标记 23 个穴位。按穴位分别计算，覆盖 95% 标记的区域从 2.7 到 41.4 平方厘米不等。 读算法论文时先查谁做了标注、每个位置有几人复核。面积与单次预测偏差的单位不同。 | [标记分布](https://pubmed.ncbi.nlm.nih.gov/22492604/) · [两处位置对照](https://pubmed.ncbi.nlm.nih.gov/22398924/) · [学生测量工具](https://pubmed.ncbi.nlm.nih.gov/32403998/) |
| 图像里的高分能说明什么？ | 一项分割研究报告 Dice 为 93.89%，另列 2.53 毫米的边界误差指标。模型在这里预测的是一个区域。 如果任务是预测坐标，先查距离单位和图像比例。合成人像上的成绩与真实照片上的表现也应分列。 | [分割研究](https://pubmed.ncbi.nlm.nih.gov/38654571/) · [AcuSim 文件表](https://datadryad.org/api/v2/versions/355967/files) · [MetaAcuPoint 存档](https://zenodo.org/records/17713204) |
| 录像和传感器各记录了什么？ | 手部录像能提取关节轨迹，压力传感器能记录受力。即使它们都随时间画成曲线，纵轴含义也不一样。 比较模型前，先对齐采样时间、单位和动作定义。还要检查训练与验证用到的是不是同一批人。 | [三维追踪](https://pubmed.ncbi.nlm.nih.gov/34779442/) · [师生录像](https://pubmed.ncbi.nlm.nih.gov/28844062/) · [压力记录专利](https://patents.google.com/patent/JP4899048B2/ja) |
| 同一所大学的两份专利如何区分？ | 名古屋工业大学一项设计让模拟器产生触感，另一项把实测的力显示在屏幕上。两位发明人的署名次序也有变化。 按申请号查公开与授权文本，再看同族号。比较韩国光学定位设备时，注意它观测的是光强。 | [虚拟接触](https://patents.google.com/patent/JP4590627B2/ja) · [受力记录公开文本](https://patents.google.com/patent/JP2007252553A/ja) · [光学信号](https://patents.google.com/patent/KR100824332B1/ko) |
| 亮灯答对了，撤掉提示还能做吗？ | 韩国的教学模型可以按题目亮灯，混合现实设备能提示动作偏差。一项课堂研究把 21 名初学者分成同步反馈组和练习后反馈组。 两组都得到反馈。要判断能否独立完成任务，还需要无提示测试，最好隔一段时间再测一次。 | [亮灯教学模型](https://patents.google.com/patent/KR101256050B1/ko) · [混合现实设备](https://patents.google.com/patent/KR102199189B1/ko) · [反馈时机实验](https://pubmed.ncbi.nlm.nih.gov/26406248/) |
| 题名里写了视频，下载目录里有什么？ | 一份教学资料列出四份 CSV，分别是内部建模、外部验证和两组动作的教学结果。目录没有列出原始视频。 先把文件清单、许可和实验设计对照起来。最终成绩、训练前后的变化和学生满意度分别回答不同问题。 | [四份文件](https://figshare.com/articles/dataset/_b_Video-based_acupuncture_manipulation_dataset_with_multi-dimensional_expert_annotations_and_RCT_outcome_data_for_AI-assisted_psychomotor_skill_training_b_/31878754/1) · [虚拟解剖课堂](https://pubmed.ncbi.nlm.nih.gov/31724363/) · [仿体练习](https://pubmed.ncbi.nlm.nih.gov/25689598/) |

### 继续找资料

- **设备与专利族**
  - [虚拟接触如何变成手上的阻力？](https://patents.google.com/patent/JP4590627B2/ja) · JP2004104740A · 同族 35321272 · [JP2005287656A](https://patents.google.com/patent/JP2005287656A/ja) · 这里的接触由程序判定。与后来的压力传感器系统比较时，先区分合成阻力与实测力。JP4590627B2 是 2010-12-01 的授权公告。同一申请此前于 2005-10-20 公开，公开号 JP2005287656A。
  - [在屏幕上比较学员与熟练者的用力变化](https://patents.google.com/patent/JP4899048B2/ja) · JP2006079952A · 同族 38627394 · [JP2007252553A](https://patents.google.com/patent/JP2007252553A/ja) · 公开文本与授权文本来自同一申请。曲线相似程度和真实操作水平需要分别验证。JP4899048B2 是 2012-03-21 的授权公告。同一申请此前于 2007-10-04 公开，公开号 JP2007252553A。
  - [用散射光强度推测穴位位置](https://patents.google.com/patent/KR100824332B1/ko) · KR1020060111262A · 同族 39572269 · 核对实验时要找独立标注的位置和误差范围。专利文献只说明设计思路。KR100824332B1 是 2008-04-24 的授权公告。
  - [按压会亮灯的穴位教学模型](https://patents.google.com/patent/KR101256050B1/ko) · KR1020110090557A · 同族 48178176 · [KR20130027160A](https://patents.google.com/patent/KR20130027160A/ko) · 辨认预设位置与在不同人体上独立定位是两个任务。评估时应另设没有灯光提示的测试。KR101256050B1 是 2013-04-18 的授权公告。同一申请此前于 2013-03-15 公开，公开号 KR20130027160A。
  - [混合现实训练器怎样给动作打分？](https://patents.google.com/patent/KR102199189B1/ko) · KR1020180161711A · 同族 71407727 · [KR20200073492A](https://patents.google.com/patent/KR20200073492A/ko) · 阅读评测时要核对参考范围的来源、设备误差，以及拿掉提示后能否完成同一任务。KR102199189B1 是 2021-01-06 的授权公告。同一申请此前于 2020-06-24 公开，公开号 KR20200073492A。
- **方法与研究细节**
  - [一家美国医疗中心怎样安排 200 小时针灸培训？](https://pubmed.ncbi.nlm.nih.gov/40151435/) · 作者计划跟踪毕业后的工作与服务情况。读者目前能核对的是课程设计和首期构成。
  - [美国、内地与香港的临床见习怎样衔接课堂？](https://pubmed.ncbi.nlm.nih.gov/40308726/) · 各校入学背景、见习机会和考核要求需要逐项核查，个案无法代表整个地区。
  - [练习模型的手感怎么测？](https://pubmed.ncbi.nlm.nih.gov/38322835/) · 材料的物理特性和使用者评价各有参照。学生能否把技能带到新情境，还要另设考核。
  - [美国各地的培训时数能直接比较吗？](https://pubmed.ncbi.nlm.nih.gov/32783507/) · 这份调查反映研究时点的制度差异。当前执业要求须查当地主管部门。
  - [培训结束后，毕业生还会使用所学吗？](https://pubmed.ncbi.nlm.nih.gov/31378632/) · 问卷有未回复者，工作变化由本人回忆。评估实际行为还需独立记录。
  - [在仿体上练习十次，哪些动作发生变化？](https://pubmed.ncbi.nlm.nih.gov/25689598/) · 样本小，指标随动作而变。应把练习后的变化和长期保持能力分开报告。
  - [学生用可调尺找穴位，标记更接近参照点吗？](https://pubmed.ncbi.nlm.nih.gov/32403998/) · 试点只涉及三个位置。要复现实验，应说明谁给出了参照点以及距离怎样量。
  - [温针教学设备能记录哪些练习信息？](https://pubmed.ncbi.nlm.nih.gov/29231334/) · 摘要介绍部件及用途。判断评分是否可信，还需找与独立考官评价的对照。
  - [多位医生分别标记同一穴位，结果散得有多开？](https://pubmed.ncbi.nlm.nih.gov/22492604/) · [后续评论](https://pubmed.ncbi.nlm.nih.gov/22610657/) · 这里量的是标记分布的面积。引用时同时查看后续评论，并区分面积与单个点的距离误差。
  - [能从一次脑影像比较判断练习效果吗？](https://pubmed.ncbi.nlm.nih.gov/23840505/) · 横断面资料无法确定先后顺序。要判断训练前后的变化，需要纵向追踪。
  - [按固定比例推算的头部位置与实测一致吗？](https://pubmed.ncbi.nlm.nih.gov/42343518/) · 把文字标准转换为图像标注时，应留下所用标志、测量方法和个体差异。
  - [两本教材的穴位描述为什么不一样？](https://pubmed.ncbi.nlm.nih.gov/38649213/) · 建设术语库时保留书名、版次和原条目。只看名称容易合并含义不同的记录。
  - [解剖学课堂怎样讲清穴位位置？](https://pubmed.ncbi.nlm.nih.gov/33739620/) · 适合检查标注说明是否清楚。需要误差数值时应另找多人独立标注实验。
  - [如何比较穴位标记与超声定位的血管？](https://pubmed.ncbi.nlm.nih.gov/37596915/) · 空间接近、标注者一致和功能解释需要不同证据。
  - [嵌入式穴位识别装置实际测了什么？](https://pubmed.ncbi.nlm.nih.gov/29972014/) · 复核定位表现时要找参照标记和接触条件，不能只看显示结果。
  - [同一条手臂上的标记怎样变成误差图？](https://pubmed.ncbi.nlm.nih.gov/22398924/) · 分布能反映观察者差异。估算绝对误差还需要独立参照。
  - [分割模型的 93.89% 代表什么？](https://pubmed.ncbi.nlm.nih.gov/38654571/) · 前者描述区域重叠，后者反映边界偏差。两者都不能直接换算成临床操作成功率。
  - [怎样用三维录像记录手指动作？](https://pubmed.ncbi.nlm.nih.gov/34779442/) · 重做分析前要核对关节标记、坐标轴和时间单位。
  - [艾灸机械臂如何协调多个任务？](https://pubmed.ncbi.nlm.nih.gov/33269840/) · 论文可用于了解工程结构。可靠性还要看长期运行和异常工况下的测试记录。
  - [边练边看，还是做完再看动作反馈？](https://pubmed.ncbi.nlm.nih.gov/26406248/) · 两组都收到了反馈。若要估计反馈本身的作用，还需比较无反馈的练习条件。
  - [电子鼻怎样给艾绒分级？](https://pubmed.ncbi.nlm.nih.gov/32872004/) · 样品数有限。判断能否用于新批次时，要查同一样品的重复测量有没有分到训练和测试两边。
  - [光学导航怎样把手法记录变成可分析的轨迹？](https://pubmed.ncbi.nlm.nih.gov/41074511/) · 这是一项动物实验。比较人体教学数据时须分别记录对象、设备和标记方法。
  - [如何把动作拆成空间、时间和稳定性三个维度？](https://pubmed.ncbi.nlm.nih.gov/35793897/) · 教师分布可用于设计指标。用于评分前还要检验指标在不同人群和设备上的可靠性。
  - [光学定位记录的波形能和另一台仪器对上吗？](https://pubmed.ncbi.nlm.nih.gov/41566741/) · 波形相关仍可能伴随系统偏差。应同时查采样时间对齐和误差分布。
  - [研究如何量化转动时的扭矩？](https://pubmed.ncbi.nlm.nih.gov/28664111/) · 做数据表时把角度、频率与扭矩分列，并回到正文核对单位。
  - [虚拟解剖平台改变了课堂上的哪些表现？](https://pubmed.ncbi.nlm.nih.gov/31724363/) · 实操评分与课程满意度要分别看。还要核对考官是否知道学生的组别。
  - [30 名教师和 60 名学生的录像有什么不同？](https://pubmed.ncbi.nlm.nih.gov/28844062/) · 研究按群体比较动作。不能仅凭这个分组把每段教师录像都标成标准答案。
  - [361 个标准穴位怎样映射到三维人体？](https://pubmed.ncbi.nlm.nih.gov/24761187/) · 37% 是自动关联的覆盖率。位置预测误差还要用独立标记计算。
- **课程与作者**
  - [河南中医药大学《针灸学》中国大学MOOC课程（高希言）](https://www.icourse163.org/course/HACTCM-1456089164) · 高希言主讲。课程从针灸发展史讲到经络理论和应用，可先读章节目录，再选练习。开课时间和考核要求请查看当期课程页。
  - [北京中医药大学《针灸学导论》中国大学MOOC课程（马文珠）](https://www.icourse163.org/course/BUCM-387004) · 马文珠主讲。面向大学生、医务人员及感兴趣的读者，用视频和互动介绍针灸史与基本理论。开课时间和考核要求请查看当期课程页。
  - [채윤병](https://khglobal.khu.ac.kr/kmc_kor/user/contents/view.do?menuNo=4200079) · [2015 · PMID 25689598](https://pubmed.ncbi.nlm.nih.gov/25689598/) · [2015 · PMID 26406248](https://pubmed.ncbi.nlm.nih.gov/26406248/)
  - [唐文超](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) · [2021 · PMID 34779442](https://pubmed.ncbi.nlm.nih.gov/34779442/) · [2018 · PMID 28844062](https://pubmed.ncbi.nlm.nih.gov/28844062/)

### 文件版本与使用条件

- [针刺手法视频标注与教学评估表 · v1](https://figshare.com/articles/dataset/_b_Video-based_acupuncture_manipulation_dataset_with_multi-dimensional_expert_annotations_and_RCT_outcome_data_for_AI-assisted_psychomotor_skill_training_b_/31878754/1) · 目录列出内部建模、外部验证和两份教学结果表，四个文件均为 CSV。不能根据标题推定含原始视频。 Figshare 本版的许可栏为空，复用前须确认发布方条件。
- [Acu361 · v1.0.2](https://zenodo.org/records/25508274) · 一个压缩包对应一个参考人体。比较算法前，先对齐双侧穴位、坐标单位和模型版本。 数据采用 CC BY-SA 4.0，代码与人体模型另查声明。
- [针灸文献中的穴位信息在综述中保留了多少 · 1.2](https://zenodo.org/records/23833690) · 完整网络和子集服务于不同实验。查复现结果时要同时记录网络大小和随机划分。 数据采用 CC BY 4.0，代码许可另列。
- [MetaAcuPoint · v1.0](https://zenodo.org/records/17713204) · 存档题名与说明对画面覆盖范围的表述不同，获得授权后应检查图像边界和标注清单。 记录标注 CC BY 4.0，文件仍需申请。
- [AcuSim · 6](https://datadryad.org/api/v2/versions/355967/files) · 第六版文件表列出 acuSim.zip 和 README.md。比较模型时应分开报告合成视角与真实照片上的误差。 Dryad 存档和 GitHub 代码分别核对许可。
- [针灸临床实践指南数据集 · v1.0.1](https://zenodo.org/records/21755739) · 论文引用 v1.0.0。本次核查的 v1.0.1 补充了 DOI 或网址。复现实验时先确认使用的是哪一版。 发布者标注 CC BY 4.0，原指南权利另查。

核对日期为 2026-12-28。核查题录与文件清单，未下载受限文件。专利按文献号和申请号列示，当前权利状态需另查登记簿。

## English

[Research tasks](../../README_EN.md) · [MedChatZH](2026-12-27-medchatzh.md#english)

### Measuring acupuncture AI performance in localization, tracking and education

| Research question | What to check | Primary sources |
|---|---|---|
| Why do 361 points have 670 coordinates? | Acu361 places 309 bilateral points and 52 midline points on one body. Counting both sides gives 670 positions. A CT reconstruction study linked about 37% of points to landmarks automatically. This measures coverage. Localization error requires a separate test. | [Acu361 deposit](https://zenodo.org/records/25508274) · [CT reconstruction](https://pubmed.ncbi.nlm.nih.gov/24761187/) · [Textbook editions](https://pubmed.ncbi.nlm.nih.gov/38649213/) |
| How far apart are human annotations? | Seventy-one physicians marked 23 points on one volunteer. Depending on the point, areas covering 95% of marks ranged from 2.7 to 41.4 square centimetres. Check the annotators and the number of independent checks. A dispersion area and a point prediction distance use different units. | [Mark distributions](https://pubmed.ncbi.nlm.nih.gov/22492604/) · [Two sites](https://pubmed.ncbi.nlm.nih.gov/22398924/) · [Ruler study](https://pubmed.ncbi.nlm.nih.gov/32403998/) |
| What does a high image score mean? | A segmentation study reports a Dice score of 93.89% and a boundary metric of 2.53 mm. It predicts a region. For coordinates, check the distance unit and image scale. Report synthetic and real-image results separately. | [Segmentation](https://pubmed.ncbi.nlm.nih.gov/38654571/) · [AcuSim manifest](https://datadryad.org/api/v2/versions/355967/files) · [MetaAcuPoint record](https://zenodo.org/records/17713204) |
| What does each instrument record? | Video can yield joint trajectories. A pressure sensor measures applied force. Their traces have different vertical axes. Align timestamps, units and task definitions. Check for participant overlap between training and validation. | [3D tracking](https://pubmed.ncbi.nlm.nih.gov/34779442/) · [Video comparison](https://pubmed.ncbi.nlm.nih.gov/28844062/) · [Force sensor patent](https://patents.google.com/patent/JP4899048B2/ja) |
| How do two patents from one university differ? | One Nagoya Institute of Technology design simulates touch. A second displays measured force. The two inventors appear in a different order. Match application numbers before counting families. The Korean optical design measures light intensity. | [Virtual contact](https://patents.google.com/patent/JP4590627B2/ja) · [Force recording publication](https://patents.google.com/patent/JP2007252553A/ja) · [Optical signal](https://patents.google.com/patent/KR100824332B1/ko) |
| What happens when prompts disappear? | An LED model highlights targets. A mixed-reality device reports movement errors. A separate study assigned 21 beginners to concurrent or post-trial feedback. Both groups received feedback. Test learners without prompts and repeat later to measure retention. | [LED model](https://patents.google.com/patent/KR101256050B1/ko) · [Mixed reality](https://patents.google.com/patent/KR102199189B1/ko) · [Feedback timing](https://pubmed.ncbi.nlm.nih.gov/26406248/) |
| Does a video dataset include recordings? | One teaching deposit lists four CSV files for internal modelling, external validation and two movement outcomes. Its manifest lists no raw video. Read the file list, terms and study design together. Final scores, changes over time and satisfaction answer different questions. | [Four files](https://figshare.com/articles/dataset/_b_Video-based_acupuncture_manipulation_dataset_with_multi-dimensional_expert_annotations_and_RCT_outcome_data_for_AI-assisted_psychomotor_skill_training_b_/31878754/1) · [Virtual anatomy](https://pubmed.ncbi.nlm.nih.gov/31724363/) · [Phantom training](https://pubmed.ncbi.nlm.nih.gov/25689598/) |

### Further reading

- **Devices and patent families**
  - [Haptic feedback in an acupuncture simulator](https://patents.google.com/patent/JP4590627B2/ja) · JP2004104740A · Family 35321272 · [JP2005287656A](https://patents.google.com/patent/JP2005287656A/ja) · Contact is a software event. Separate simulated resistance from the measured force in the later sensor system. Grant publication JP4590627B2 is dated 2010-12-01. The same application appeared as JP2005287656A on 2005-10-20.
  - [Comparing measured force traces in acupuncture training](https://patents.google.com/patent/JP4899048B2/ja) · JP2006079952A · Family 38627394 · [JP2007252553A](https://patents.google.com/patent/JP2007252553A/ja) · Both publications refer to one application. Trace similarity and independent proficiency need separate validation. Grant publication JP4899048B2 is dated 2012-03-21. The same application appeared as JP2007252553A on 2007-10-04.
  - [Optical signals for acupoint localization](https://patents.google.com/patent/KR100824332B1/ko) · KR1020060111262A · Family 39572269 · Look for independent location labels and an error distribution in validation studies. The patent describes a design. Grant publication KR100824332B1 is dated 2008-04-24.
  - [An LED acupoint model for interactive quizzes](https://patents.google.com/patent/KR101256050B1/ko) · KR1020110090557A · Family 48178176 · [KR20130027160A](https://patents.google.com/patent/KR20130027160A/ko) · Identifying a preset target differs from locating it across people. Include a separate test without light cues. Grant publication KR101256050B1 is dated 2013-04-18. The same application appeared as KR20130027160A on 2013-03-15.
  - [How a mixed-reality simulator scores movement](https://patents.google.com/patent/KR102199189B1/ko) · KR1020180161711A · Family 71407727 · [KR20200073492A](https://patents.google.com/patent/KR20200073492A/ko) · Check how reference ranges were established, how sensor error was measured and whether the task was repeated without prompts. Grant publication KR102199189B1 is dated 2021-01-06. The same application appeared as KR20200073492A on 2020-06-24.
- **Study methods and limitations**
  - [Development of a Comprehensive Acupuncture Training Curriculum at an Academic Medical Center in Southwest Virginia](https://pubmed.ncbi.nlm.nih.gov/40151435/) · Graduate outcomes were planned for follow-up. The report documents the curriculum and first cohort.
  - [Clinical Training in Acupuncture Schools-From Virginia University of Integrative Medicine to International Perspectives](https://pubmed.ncbi.nlm.nih.gov/40308726/) · Check prerequisites, clinical exposure and assessment for each school before generalizing to a region.
  - [Potential use of polydimethylsiloxane phantom in acupuncture manipulation practice](https://pubmed.ncbi.nlm.nih.gov/38322835/) · Physical measurements and user ratings answer different questions. Transfer of learning requires a separate assessment.
  - [Training hour requirements to provide acupuncture in the United States](https://pubmed.ncbi.nlm.nih.gov/32783507/) · Use the survey for historical comparison. Consult the relevant authority for current requirements.
  - [Outcomes of "Think Acupuncture First": An acupuncture-training program during Family Medicine Residency](https://pubmed.ncbi.nlm.nih.gov/31378632/) · Account for nonresponse and recall. Independent practice records would be needed to check changes in behaviour.
  - [Evaluation of phantom-based education system for acupuncture manipulation](https://pubmed.ncbi.nlm.nih.gov/25689598/) · The sample was small and outcomes differed by movement. Separate immediate changes from retention.
  - [Accuracy of acupuncture point location among first-year acupuncture students: A pilot study evaluating the impact of training and use of an adjustable ruler](https://pubmed.ncbi.nlm.nih.gov/32403998/) · Only three locations were tested. Replication needs the reference annotator and the distance measure.
  - [Design of warm-acupuncture technique training evaluation device](https://pubmed.ncbi.nlm.nih.gov/29231334/) · The abstract describes components. Look for comparisons with independent assessors before interpreting scores.
  - [Acupuncture points are large fields: the fuzziness of acupuncture point localization by doctors in practice](https://pubmed.ncbi.nlm.nih.gov/22492604/) · [Commentary](https://pubmed.ncbi.nlm.nih.gov/22610657/) · The measure is an area. Read the linked commentary and keep dispersion distinct from a prediction distance.
  - [Length of Acupuncture Training and Structural Plastic Brain Changes in Professional Acupuncturists](https://pubmed.ncbi.nlm.nih.gov/23840505/) · A cross-sectional comparison cannot establish temporal order. Measuring change requires longitudinal follow-up.
  - [Identification and investigation of acupoint localization based on the surface morphological characteristics of governor vessel on the head: taking Baihui (GV20) as an example](https://pubmed.ncbi.nlm.nih.gov/42343518/) · Document landmarks, measurement methods and individual variation when converting text into image labels.
  - [Brief discussion of the differences in the acupoint location between Meridians and Acupoints and Acupuncture and Moxibustion ](https://pubmed.ncbi.nlm.nih.gov/38649213/) · Store title, edition and entry with each term. Merging by name alone can hide differences.
  - [Interpretation of acupoint location in traditional Chinese medicine teaching: Implications for acupuncture in research and clinical practice](https://pubmed.ncbi.nlm.nih.gov/33739620/) · Use the discussion to review labelling instructions. Seek independent annotation studies for numerical errors.
  - [Accuracy analysis of traditional acupoint location and the coincidence of cutaneous arterial perforators and acupoints](https://pubmed.ncbi.nlm.nih.gov/37596915/) · Spatial proximity, agreement among annotators and functional interpretation require different evidence.
  - [Design of new-style embedded acupoint recognition device](https://pubmed.ncbi.nlm.nih.gov/29972014/) · Check reference labels and contact conditions when evaluating the displayed location.
  - [Acupuncture point localization varies among acupuncturists](https://pubmed.ncbi.nlm.nih.gov/22398924/) · Dispersion captures observer variation. Absolute error requires an independent reference.
  - [Automatic pterygopalatine fossa segmentation and localisation based on DenseASPP](https://pubmed.ncbi.nlm.nih.gov/38654571/) · One metric measures overlap and the other boundary error. Neither estimates procedural success.
  - [Three-dimensional Finger Motion Tracking during Needling: A Solution for the Kinematic Analysis of Acupuncture Manipulation](https://pubmed.ncbi.nlm.nih.gov/34779442/) · Check joint markers, axis definitions and time units before comparing traces.
  - [Design and application of moxibustion mechanical arm](https://pubmed.ncbi.nlm.nih.gov/33269840/) · Use the paper for system architecture. Reliability needs endurance and fault-condition tests.
  - [Sensorimotor Learning of Acupuncture Needle Manipulation Using Visual Feedback](https://pubmed.ncbi.nlm.nih.gov/26406248/) · Both groups received feedback. Estimating the effect of feedback itself requires a no-feedback condition.
  - [Quality grade classification of China commercial moxa floss using electronic nose: A supervised learning approach](https://pubmed.ncbi.nlm.nih.gov/32872004/) · The sample set is small. Check whether repeated measurements from the same sample crossed the train and test split.
  - [Automatic acquisition and analytic procedure of acupuncture manipulation based on optical navigation](https://pubmed.ncbi.nlm.nih.gov/41074511/) · This is an animal experiment. Keep the subject, device and marker protocol separate from human teaching data.
  - [Study on the quantitative evaluation parameter system for basic acupuncture manipulations based on 3D motion tracking technology](https://pubmed.ncbi.nlm.nih.gov/35793897/) · Teacher measurements inform metric design. Validate reliability across groups and devices before using them for scoring.
  - [Acquisition and objective quantification analysis of acupuncture manipulation parameters based on the optical positioning system](https://pubmed.ncbi.nlm.nih.gov/41566741/) · Correlated traces may retain a systematic offset. Check time alignment and error distributions.
  - [Quantification of the parameters of twisting-rotating acupuncture manipulation using a needle force measurement system](https://pubmed.ncbi.nlm.nih.gov/28664111/) · Keep angle, frequency and torque in separate columns and verify units against the full article.
  - [Application of the interaction teaching mode integrated with virtual anatomy platform in teaching Meridian and Acupoints ](https://pubmed.ncbi.nlm.nih.gov/31724363/) · Separate assessed performance from satisfaction. Check whether assessors knew group allocation.
  - [Motion video-based quantitative analysis of the 'lifting-thrusting' method: a comparison between teachers and students of acupuncture](https://pubmed.ncbi.nlm.nih.gov/28844062/) · Group membership alone cannot justify labelling every teacher recording as a reference example.
  - [Positioning Standardized Acupuncture Points on the Whole Body Based on X-Ray Computed Tomography Images](https://pubmed.ncbi.nlm.nih.gov/24761187/) · The percentage measures coverage of automatic linking. Estimating location error requires independent marks.
- **Courses and authors**
  - [Acupuncture and moxibustion at Henan University of Chinese Medicine](https://www.icourse163.org/course/HACTCM-1456089164) · Gao Xiyan teaches the history of acupuncture, meridian theory and applications. Review the syllabus before choosing exercises. Check the current course page for dates and assessment rules.
  - [Introduction to acupuncture at Beijing University of Chinese Medicine](https://www.icourse163.org/course/BUCM-387004) · Ma Wenzhu introduces the history and principles of acupuncture through videos and interactive material for students, health professionals and general readers. Check the current course page for dates and assessment rules.
  - [Younbyoung Chae](https://khglobal.khu.ac.kr/kmc_kor/user/contents/view.do?menuNo=4200079) · [2015 · PMID 25689598](https://pubmed.ncbi.nlm.nih.gov/25689598/) · [2015 · PMID 26406248](https://pubmed.ncbi.nlm.nih.gov/26406248/)
  - [Wenchao Tang](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) · [2021 · PMID 34779442](https://pubmed.ncbi.nlm.nih.gov/34779442/) · [2018 · PMID 28844062](https://pubmed.ncbi.nlm.nih.gov/28844062/)

### Files, versions and terms

- [Acupuncture skill annotations and teaching outcomes · v1](https://figshare.com/articles/dataset/_b_Video-based_acupuncture_manipulation_dataset_with_multi-dimensional_expert_annotations_and_RCT_outcome_data_for_AI-assisted_psychomotor_skill_training_b_/31878754/1) · The four CSVs cover internal modelling, external validation and two teaching outcomes. Raw video is not listed. DataCite lists CC BY 4.0. Confirm terms on Figshare for each file.
- [Acu361 · v1.0.2](https://zenodo.org/records/25508274) · One archive describes a reference body. Align bilateral labels, coordinate units and model versions before comparison. Zenodo data and the Hugging Face listing specify CC BY-SA 4.0. Code is MIT. See the model attribution notice for Z-Anatomy and BodyParts3D.
- [Loss of Point-Level Prescriptions From Primary Trials to Evidence Synthesis in Acupuncture: A Cross-Sectional Audit Anchored by a Negative Link-Prediction Benchmark (supplementary data and code) · 1.2](https://zenodo.org/records/23833690) · The full network and subset serve different analyses. Record network size and split with each result. CC BY 4.0 (data) / MIT (code)
- [MetaAcuPoint · v1.0](https://zenodo.org/records/17713204) · Title and description differ on anatomical coverage. Confirm image bounds and label inventory after obtaining access. The Zenodo record lists CC BY 4.0 and restricted access. Obtain permission before accessing files.
- [AcuSim · 6](https://datadryad.org/api/v2/versions/355967/files) · The version 6 manifest lists acuSim.zip and README.md. Report errors separately for synthetic views and real photographs. Dryad lists CC0 1.0. The separate GitHub repository states CC BY 4.0. Check the source used.
- [Acupuncture and moxibustion clinical practice guideline dataset · v1.0.1](https://zenodo.org/records/21755739) · The article cites v1.0.0. Release v1.0.1 adds DOI or URL information. Identify the analyzed release before replication. Zenodo and the authors list CC BY 4.0 for the deposit. Consult each original guideline for its own rights.

Checked on 28 December 2026 against metadata and file listings. No restricted files were downloaded. Consult the relevant registers for current patent status.
