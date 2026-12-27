# 从舌照和病历读懂中医 AI 专利

[English](#english) · [研究任务](../../README.md) · [MedChatZH](2026-12-27-medchatzh.md)

从记录怎样采集、模型看到了什么到同族去重。专利记载的是技术方案，临床表现需要另查研究证据。

| 研究问题 | 怎样核对 | 原始出处 |
|---|---|---|
| 舌照发黄，是颜色变了还是灯变了？ | 一张色卡可以帮你看出相机偏色。研究者还要决定人眼怎样区分相邻的舌色，以及模型怎样给颜色打分。 对照三份专利时，分别记下校色方法、人工分级和数值单位。 | [24 色参照](https://patents.google.com/patent/CN102509318A/en) · [人工分级](https://patents.google.com/patent/CN104586397A/zh) · [高光谱测量](https://patents.google.com/patent/CN116824252A/zh) |
| 模型到底从舌照中看到了什么？ | 描出舌体轮廓、分辨舌质颜色、结合文字分类，是三个不同的任务。 如果文字里已经写了颜色，模型就可能直接读到答案。可以把文字遮住，再用相同照片重测。 | [舌体与舌苔](https://patents.google.com/patent/CN119067984A/en) · [舌质颜色](https://patents.google.com/patent/CN110378882B/en) · [图文分类](https://patents.google.com/patent/CN121010568A/en) |
| 脉搏波形为什么对不齐？ | 阵列里的每个传感器对应一个位置。把脉压和血流图像放在一起时，又多了一条时间轴。 先查测点和接触压力，再查采样频率。穴位数字模型也要解决多种信号怎样对应同一位置的问题。 | [传感器阵列](https://patents.google.com/patent/CN105832296A/zh) · [脉压和血流](https://patents.google.com/patent/CN120458529B/zh) · [穴位定位](https://patents.google.com/patent/CN120260807A/en) |
| 四诊记录能否拼成一次就诊？ | 座椅和支架决定人坐在哪里，采集系统记录面色、舌象和声音，问答流程决定何时拍照。 试着用就诊编号和时间把一段录音与照片配对。核对错配、漏拍和重复记录。 | [四诊舱](https://patents.google.com/patent/CN108042114A/zh) · [分项采集](https://patents.google.com/patent/CN111986745A/zh) · [语音触发](https://patents.google.com/patent/CN116884648A/en) |
| 写进病历的信息来自哪一次问诊？ | 病历抽取先标出原话和类别。多次就诊放进同一索引后，后来的结论也可能出现在检索结果里。 评测首次问诊时按时间截取资料。再单独检查问答模型给出的依据能否在当时查到。 | [病历实体](https://patents.google.com/patent/CN117708338A/en) · [跨次就诊索引](https://patents.google.com/patent/CN120878018A/zh) · [图谱问答](https://patents.google.com/patent/CN120596623A/zh) |
| 检索到的处方和模型写的草案有什么区别？ | 检索可以返回一条已有记录，生成模型还会组织新的表述。核查前先把两部分分开。 追溯原始就诊记录，标明模型新增的部分，再看每轮验证究竟检查了什么。 | [相似记录](https://patents.google.com/patent/CN121506403B/en) · [图谱生成](https://patents.google.com/patent/CN119479985A/zh) · [两轮核查](https://patents.google.com/patent/CN120412893A/en) |
| 两个文献号代表两项发明吗？ | 四诊与体质问卷方案有中国公开文本和国际申请文本。另一个病历抽取方案在中国先公开，随后发布授权公告。 前者看同族和优先权，后者对照同一个申请号。清点方案时保留各文献号，避免重复计数。 | [国际申请](https://patents.google.com/patent/WO2019071836A1/zh) · [中国公开](https://patents.google.com/patent/CN107767953A/zh) · [病历抽取授权公告](https://patents.google.com/patent/CN117708338B/zh) |

### 继续找资料

- **舌象与校色**
  - [CN102509318A · 用 24 块标准色校正数字舌照](https://patents.google.com/patent/CN102509318A/en)
  - [CN104586397A · 舌色类别的分界怎样对应人的观感](https://patents.google.com/patent/CN104586397A/zh)
  - [CN116824252A · 从高光谱舌照同时读出颜色类别和数值](https://patents.google.com/patent/CN116824252A/zh)
  - [CN119067984A · 用 SAM 分开舌体和舌苔区域](https://patents.google.com/patent/CN119067984A/en)
  - [CN110378882B · 结合神经网络多层特征区分舌质颜色](https://patents.google.com/patent/CN110378882B/en)
  - [CN121010568A · 把舌照与文字标注一起交给模型分类](https://patents.google.com/patent/CN121010568A/en)
- **传感器、设备与四诊**
  - [CN105832296A · 用传感器阵列记录脉搏信号](https://patents.google.com/patent/CN105832296A/zh)
  - [CN120458529B · 同时记录腕部脉压与微循环影像](https://patents.google.com/patent/CN120458529B/zh)
  - [CN120260807A · 用同步传感器和人体数字模型定位穴位](https://patents.google.com/patent/CN120260807A/en)
  - [CN108042114A · 让座椅和采集装置在四诊舱内配合](https://patents.google.com/patent/CN108042114A/zh)
  - [CN111986745A · 把面舌图像、声音和问诊记录分开采集](https://patents.google.com/patent/CN111986745A/zh)
  - [CN116884648A · 让语音问诊与图像采集按顺序进行](https://patents.google.com/patent/CN116884648A/en)
  - [CN106580257A · 图像采集箱与脉象采集臂如何配合](https://patents.google.com/patent/CN106580257A/en)
  - [CN206044608U · 采集设备如何连接云端中医专家系统](https://patents.google.com/patent/CN206044608U/zh)
  - [WO2019071836A1 · 四诊仪和体质量表如何合并信息](https://patents.google.com/patent/WO2019071836A1/zh)
- **病历与问答**
  - [CN117708338A · 从中文病历里标出实体并分到四诊类别](https://patents.google.com/patent/CN117708338A/en)
  - [CN120878018A · 把主诉、舌照和脉搏波形放进同一病历索引](https://patents.google.com/patent/CN120878018A/zh)
  - [CN120596623A · 怎样让中医问答系统查到知识图谱里的资料](https://patents.google.com/patent/CN120596623A/zh)
- **检索和推理**
  - [CN121506403B · 用病历、舌象和脉图检索已有处方](https://patents.google.com/patent/CN121506403B/en)
  - [CN119479985A · 用知识图谱检索病历线索并生成处方草案](https://patents.google.com/patent/CN119479985A/zh)
  - [CN120412893A · 处方推荐系统怎样安排两轮核查](https://patents.google.com/patent/CN120412893A/en)
  - [CN120319395A · 把病历补充和药证关系推理分开看](https://patents.google.com/patent/CN120319395A/en)

### 培养与研究方向

- [陈凯先](https://people.ucas.ac.cn/~0009438) · 国科大主页列出药物设计学和中药学两个招生专业，并记录他曾于 2005 至 2014 年担任上海中医药大学校长。
- [范骁辉](https://person.zju.edu.cn/fanxh) · 实验室还做单细胞和空间组学，研究方向覆盖中药组分和健康产品研发。
- [高俊虹](https://www.acuworld.ac.cn/info_content_ds.jsp?id=922) · 针灸研究所 2025 年的介绍提到，他牵头制定了两项学会标准，成果还包括三项软件著作权。
- [谷晓红](https://jichu.bucm.edu.cn/xygk/jxkyjg/jys/wbjys/szdw6/220d8b80aef84862a6355b25dfef5f29.htm) · 她也是《温病学》国家级一流本科课程带头人，主持该课程的虚拟教研室。
- [郭淑贞](https://jichu.bucm.edu.cn/xygk/jxkyjg/syzx/kysyzx/szdw28/9c337b804aed4160aaa36a33703db7da.htm) · 学院 2017 年的介绍列出两项研究问题，分别是清热解毒法干预心衰的机制和气虚证的现代解释。
- [罗志明](https://faculty.xmu.edu.cn/luozhiming/zh_CN/index.htm) · 其中一个儿科项目把病情随时间的变化画成图，用来研究病历怎样分词、怎样标出医学实体。
- [覃文军](https://faculty.neu.edu.cn/tanwenjun/zh_CN/index.htm) · 学校记录了学生团队的竞赛成果，他指导的学生曾获“互联网+”全国赛两项银奖和一项铜奖。
- [荣培晶](https://www.acuworld.ac.cn/info_content.jsp?id=1583) · 研究所 2021 年的介绍还列出博士后合作指导工作，研究涉及针灸作用机制、临床和成果转化。
- [苏松志](https://iai.xmu.edu.cn/team/PI/PI2024/jcll/zndmtjs.htm) · 厦门大学 2024 年团队页还列出三维重建、增强现实和机器学习理论等方向。
- [孙茂松](https://nlp.csai.tsinghua.edu.cn/staff/sms/) · 他的学术背景从计算机转向语言研究。本科和硕士在清华读计算机，2004 年在香港城市大学完成计算语言学博士学业。
- [唐赟](https://pharmacy.ecust.edu.cn/2008/1203/c2795a29378/page.htm) · 他所在团队还开发了 admetSAR，用分子的多种表示方法研究药物在体内的过程及毒性预测。
- [王本友](https://www.slai.edu.cn/zh-hans/teacher/208) · 深圳河套学院主页还列出语音与视频理解、多语言模型、数学推理和人与智能体交互等方向。
- [王昊奋](https://faculty.tongji.edu.cn/wanghaofen/zh_CN/index.htm) · 他参与发起中文开放知识图谱联盟 OpenKG，在上海交通大学取得工学博士学位。
- [王英龙](https://bdi.qlu.edu.cn/2021/1222/c10714a176991/page.htm) · 大数据研究院 2022 年发布的简介还列出他担任中澳国际健康技术联合实验室主任的经历。
- [张文强](https://iipl.fudan.edu.cn/70/e4/c45863a684260/page.htm) · 复旦的个人页还介绍了自主心智发育机器人的研制工作，以及他在智能机器人研究院和智能信息处理重点实验室的任职。

核对日期为 2026-12-28。

## English

[Research tasks](../../README_EN.md) · [MedChatZH](2026-12-27-medchatzh.md#english)

### Reading TCM AI patents through images and clinical notes. These records describe designs. Clinical performance needs separate evidence.

| Research question | What to check | Primary sources |
|---|---|---|
| Did the tongue color change, or did the lighting change? | A reference chart helps detect camera color shifts. Researchers still have to define what looks different to an observer and how a model scores that difference. Record the calibration method, human rating scale and units of the numerical prediction separately. | [24 patches](https://patents.google.com/patent/CN102509318A/en) · [Perceptual scale](https://patents.google.com/patent/CN104586397A/zh) · [Hyperspectral estimates](https://patents.google.com/patent/CN116824252A/zh) |
| What could the model actually see? | Outlining the tongue, estimating its color and classifying a photo with text are three different tasks. If a caption already names the color, the model can read the answer. Repeat the test on the same images with captions hidden. | [Tongue and coating](https://patents.google.com/patent/CN119067984A/en) · [Color categories](https://patents.google.com/patent/CN110378882B/en) · [Image and text](https://patents.google.com/patent/CN121010568A/en) |
| Why might pulse traces fail to line up? | Each element in a sensor array has its own position. Adding blood flow images introduces a second time series. Check sensor placement and pressure before comparing sampling rates. Mapping acupoints also requires aligning measurements in space. | [Sensor array](https://patents.google.com/patent/CN105832296A/zh) · [Flow and pressure](https://patents.google.com/patent/CN120458529B/zh) · [Point mapping](https://patents.google.com/patent/CN120260807A/en) |
| Can four observations be traced to one visit? | Seats and supports set the position, instruments record images and audio, and a voice prompt can determine when a photo is taken. Try pairing each recording with its photo using visit IDs and times. Count missing, repeated and mismatched captures. | [Examination booth](https://patents.google.com/patent/CN108042114A/zh) · [Separate inputs](https://patents.google.com/patent/CN111986745A/zh) · [Voice trigger](https://patents.google.com/patent/CN116884648A/en) |
| Which visit supplied the information? | Extraction marks the original phrases and their categories. A shared index across visits can also surface later conclusions. For an initial consultation, set a time cutoff. Then check whether the evidence behind each answer was available at that time. | [Entity extraction](https://patents.google.com/patent/CN117708338A/en) · [Visit index](https://patents.google.com/patent/CN120878018A/zh) · [Graph questions](https://patents.google.com/patent/CN120596623A/zh) |
| How does a retrieved prescription differ from a generated draft? | Retrieval can return a stored record. Generation may introduce new text. Mark the boundary before evaluating the result. Find the original record, mark generated additions and identify what each validation step actually checks. | [Similar records](https://patents.google.com/patent/CN121506403B/en) · [Graph generation](https://patents.google.com/patent/CN119479985A/zh) · [Two checks](https://patents.google.com/patent/CN120412893A/en) |
| Do two publication numbers mean two inventions? | A questionnaire system has both Chinese and international publications. A separate extraction method has a Chinese application publication and a grant. Check family and priority for the first example and the shared application number for the second. Preserve each publication number when counting distinct designs. | [International filing](https://patents.google.com/patent/WO2019071836A1/zh) · [Chinese publication](https://patents.google.com/patent/CN107767953A/zh) · [Extraction grant](https://patents.google.com/patent/CN117708338B/zh) |

### Further reading

- **Images and color**
  - [CN102509318A · A 24-patch color target for tongue photographs](https://patents.google.com/patent/CN102509318A/en)
  - [CN104586397A · Relating tongue color categories to visual perception](https://patents.google.com/patent/CN104586397A/zh)
  - [CN116824252A · Categorical and numeric tongue color from hyperspectral images](https://patents.google.com/patent/CN116824252A/zh)
  - [CN119067984A · Using SAM to outline the tongue and coating](https://patents.google.com/patent/CN119067984A/en)
  - [CN110378882B · Combining network layers to classify tongue body color](https://patents.google.com/patent/CN110378882B/en)
  - [CN121010568A · Classifying tongue photos alongside text annotations](https://patents.google.com/patent/CN121010568A/en)
- **Sensors and examination systems**
  - [CN105832296A · Recording pulse signals with a sensor array](https://patents.google.com/patent/CN105832296A/zh)
  - [CN120458529B · Synchronized wrist pulse and microcirculation records](https://patents.google.com/patent/CN120458529B/zh)
  - [CN120260807A · Mapping acupoints with synchronized sensors](https://patents.google.com/patent/CN120260807A/en)
  - [CN108042114A · Positioning the seat and sensors in an examination booth](https://patents.google.com/patent/CN108042114A/zh)
  - [CN111986745A · Separate inputs for four examination methods](https://patents.google.com/patent/CN111986745A/zh)
  - [CN116884648A · Coordinating speech prompts and image capture](https://patents.google.com/patent/CN116884648A/en)
  - [CN106580257A · Integrating imaging and pulse acquisition hardware](https://patents.google.com/patent/CN106580257A/en)
  - [CN206044608U · Connecting local instruments to a cloud expert system](https://patents.google.com/patent/CN206044608U/zh)
  - [WO2019071836A1 · Combining examination signals and a constitution questionnaire](https://patents.google.com/patent/WO2019071836A1/zh)
- **Records and dialogue**
  - [CN117708338A · Extracting entities and examination categories from clinical notes](https://patents.google.com/patent/CN117708338A/en)
  - [CN120878018A · Indexing complaints, tongue photos and pulse traces](https://patents.google.com/patent/CN120878018A/zh)
  - [CN120596623A · A knowledge graph for multimodal TCM questions](https://patents.google.com/patent/CN120596623A/zh)
- **Retrieval and inference**
  - [CN121506403B · Retrieving existing prescriptions from notes and images](https://patents.google.com/patent/CN121506403B/en)
  - [CN119479985A · Retrieving graph evidence for draft prescriptions](https://patents.google.com/patent/CN119479985A/zh)
  - [CN120412893A · Two checks in a prescription recommendation system](https://patents.google.com/patent/CN120412893A/en)
  - [CN120319395A · Separating record completion from graph reasoning](https://patents.google.com/patent/CN120319395A/en)

### Research and supervision

- [Benyou Wang](https://www.slai.edu.cn/zh-hans/teacher/208) · The Shenzhen Hetao profile also lists audio and video models, multilingual systems, mathematical reasoning and human interaction with agents.
- [Haofen Wang](https://faculty.tongji.edu.cn/wanghaofen/zh_CN/index.htm) · He helped launch the OpenKG initiative for open Chinese knowledge graphs and earned an engineering doctorate from Shanghai Jiao Tong University.
- [Junhong Gao](https://www.acuworld.ac.cn/info_content_ds.jsp?id=922) · A 2025 institute profile credits him with leading two acupuncture society standards and lists three software copyrights.
- [Kaixian Chen](https://people.ucas.ac.cn/~0009438) · The UCAS profile lists drug design and Chinese materia medica as graduate fields and records a 2005–2014 term as president of Shanghai University of Traditional Chinese Medicine.
- [Maosong Sun](https://nlp.csai.tsinghua.edu.cn/staff/sms/) · He studied computer science at Tsinghua for his first two degrees and completed a doctorate in computational linguistics at City University of Hong Kong in 2004.
- [Peijing Rong](https://www.acuworld.ac.cn/info_content.jsp?id=1583) · The institute’s 2021 profile also lists postdoctoral supervision and work spanning acupuncture mechanisms, clinical studies and translation.
- [Shuzhen Guo](https://jichu.bucm.edu.cn/xygk/jxkyjg/syzx/kysyzx/szdw28/9c337b804aed4160aaa36a33703db7da.htm) · A 2017 faculty profile lists studies of a heat-clearing approach in heart failure and work on how to interpret qi deficiency in modern research.
- [Songzhi Su](https://iai.xmu.edu.cn/team/PI/PI2024/jcll/zndmtjs.htm) · The 2024 Xiamen University team page also lists 3D reconstruction, augmented reality and machine learning theory.
- [Wenjun Qin](https://faculty.neu.edu.cn/tanwenjun/zh_CN/index.htm) · The university reports that students he advised won two silver medals and a bronze at the national Internet Plus competition.
- [Wenqiang Zhang](https://iipl.fudan.edu.cn/70/e4/c45863a684260/page.htm) · His Fudan biography describes work on a developmental robot and roles at the university’s robotics institute and intelligence processing lab.
- [Xiaohong Gu](https://jichu.bucm.edu.cn/xygk/jxkyjg/jys/wbjys/szdw6/220d8b80aef84862a6355b25dfef5f29.htm) · She leads a nationally recognized undergraduate course on warm diseases and heads its virtual teaching group.
- [Xiaohui Fan](https://person.zju.edu.cn/fanxh) · The lab also studies single cells and spatial patterns in tissue, alongside work on herbal components and health products.
- [Yinglong Wang](https://bdi.qlu.edu.cn/2021/1222/c10714a176991/page.htm) · The institute’s 2022 biography lists a directorship at the joint China–Australia laboratory for health technology.
- [Yun Tang](https://pharmacy.ecust.edu.cn/2008/1203/c2795a29378/page.htm) · His team also developed admetSAR and studies how different molecular representations inform predictions of drug disposition and toxicity.
- [Zhiming Luo](https://faculty.xmu.edu.cn/luozhiming/zh_CN/index.htm) · One pediatric project maps changes in illness over time to study word segmentation and medical entity recognition in clinical notes.

Sources checked on 28 December 2026.
