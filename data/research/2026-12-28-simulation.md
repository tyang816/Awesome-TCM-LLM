# 练习、模拟器与临床技能考试

[English](#english) · [更多药用植物图像](2026-12-28-herbal-labels.md)

同样是“练习后进步了”，记录动作、问学生感受和请考官评分回答的是三个问题。先选要验证的结果，再找资料。

| 想查什么 | 从这里开始 | 先核对 |
| --- | --- | --- |
| 装置还能重现什么？ | [怎样让腹诊模型的不同部位软硬有别](https://doi.org/10.1002/tkm2.1015) | 触感和阻力如何校准 |
| 评分靠得住吗？ | [两名评分者怎样给针刺动作打分](https://pubmed.ncbi.nlm.nih.gov/24843965/) | 两名评分者的一致性 |
| 学生怎样评价课程？ | [浙江大学医学留学生中医课程问卷（2018–2019）](https://data.mendeley.com/datasets/7rdppkyzy2/1) | 157 名调查对象，133 人回答 |
| 这份模型从哪里来？ | [第三方 DeepSeek-R1-MedChatZH 的 GGUF 转换](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF) | 转换仓库的基础模型字段 |

## 先看输入与评分怎么对应

| 来源 | 能查到什么 |
| --- | --- |
| [针刺手法模拟研究从机械装置走向虚拟环境](https://pubmed.ncbi.nlm.nih.gov/21936390/) | 综述把模拟研究分为机械装置与虚拟环境两类，讨论怎样记录专家动作和检验重现程度。 先找动作参照，再看装置怎样重放动作。重放精度与临床效果需要分开验证。 |
| [怎样在肩髎穴的三维模型中加入力反馈](https://pubmed.ncbi.nlm.nih.gov/19803245/) | 研究用 VOXEL-MAN 重建肩髎穴周围组织，再把力学模型连接到触觉设备。 按图像分割、组织建模和触觉输出三个环节阅读。研究场景限于一个穴位。 |
| [两名评分者怎样给针刺动作打分](https://pubmed.ncbi.nlm.nih.gov/24843965/) | 研究先用德尔菲法完善量表，再由两名评分者独立评价 12 名针灸师和 12 名初学者。 先看评分者之间的一致性，再看动作难度、协调性和准确度怎样区分两组。 |
| [学生怎样根据教师动作的录像和波形练习](https://pubmed.ncbi.nlm.nih.gov/19994696/) | 系统记录教师的动作视频、波形和参数。学生参照示范调整动作，完成训练后再由系统评分。 检查示范材料和评分标准是否共用同一参照，另看动作稳定性怎样计算。 |
| [针刺动作参数是怎样采集和分析的](https://pubmed.ncbi.nlm.nih.gov/20458913/) | 综述整理手法差异、动作参数、信号采集设备及分析软件，讨论不同研究间的比较难点。 复核旧研究时先查参数定义、采样方式和单位，再决定哪些结果可以合并。 |
| [怎样把刺激量、动作记录和结果放在同一研究设计中](https://doi.org/10.1186/s13020-026-01492-z) | 作者在来信中提出针刺研究框架，把刺激参数、动作测量和结果反馈串起来，讨论重复实验需要报告什么。 沿参考文献查找原始实验。框架中的设想需要逐项验证。 |
| [用三维打印装置控制提插动作的幅度](https://doi.org/10.3791/66941) | 视频论文介绍一种可调节幅度的机械装置，研究者用它减少实验中手动操作带来的变化。 阅读时区分装置设定值与实测轨迹，比较重复实验时的稳定性。 |
| [怎样从波形区分提插手法的时间特征](https://pubmed.ncbi.nlm.nih.gov/20458910/) | 研究用手法分析系统记录模拟动作，分别测量波形上升段和下降段的时间。 对照不同论文时保留坐标方向和时间定义，以免把方向相反的曲线混在一起。 |
| [按拇指运动曲线为针刺练习分组](https://doi.org/10.5281/zenodo.3566317) | 研究记录 60 名学生和教师的动作，用视频提取拇指尖的速度曲线，再按动作特征分组。 按 Zenodo 论文版本登记，许可栏为 CC BY 4.0。分组方案与原始录像的获取条件需分别核对。 |
| [唐文超](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) | 上海中医药大学中医药人工智能学院教授。研究针刺手法的传感测量和中医大模型评测。校方报道列为 TCM-3CEval 共同通讯作者，TCM-5CEval 预印本也将他列入通讯作者。2027 年目录第 8 页（1005Z5）。方向 03 研究中医药信息的智能分析和应用，属于学术学位。 |
| [刘堂义](https://zt.shutcm.edu.cn/2017/0419/c2558a28689/page.htm) | 上海中医药大学针灸推拿学院副教授、硕士生导师。研发针刺手法电针仪、单穴位电阻检测和手法仿真采集。2026 年目录第 39 页（086000）。这份培养目录在生物与医药专业下列出中医诊疗设备研发，便于区分教学单位和招生专业。 |
| [杨华元](https://www.shutcm.edu.cn/2023/0921/c751a155057/page.htm) | 上海中医药大学教授。用人工智能做推拿机器人，可模仿一指禅并按病灶定位。2027 年目录第 8 页（1005Z5）。人工智能学院方向 04 关注现代中医装备的设计与应用。 |
| [채윤병](https://khglobal.khu.ac.kr/kmc_kor/user/contents/view.do?menuNo=4200079) | 庆熙大学韩医学院教授，研究经穴学。团队从古籍、医案和临床试验中提取穴位组合，比较不同资料呈现的规律。 |
| [针刺提插与捻转的三维动作追踪数据](https://doi.org/10.6084/m9.figshare.28720118.v1) | 研究者在大鼠实验中记录提插、捻转的三维轨迹，并整理行为测量和机器学习结果。这是动物实验。DataCite 列出 CC BY 4.0，Figshare 的许可栏为空，复用前需确认。 |

## 教学系统和专利

| 来源 | 能查到什么 |
| --- | --- |
| [中国医药大学跨校 VR 针灸教室](https://www.cmu.edu.tw/news_detail.php?id=5387) | 学校介绍多个校区的师生如何进同一间虚拟教室，观察组织层次和三维穴位，完成互动教学与测验。 仅核实公开报道，软件授权未确认。 校方 2023 年的演示列出中医 AI 团队和合作单位。软件获取、硬件兼容和课程成绩须另核。 |
| [林昭庚](https://webap.cmu.edu.tw/TchEportfolio/index_1/jglin) | 校方履历列有针刺穴位深度研究、针灸教学著作及针灸研究中心经历。虚拟现实针灸系统的发明人名单中也有林昭庚。 可对照履历所列的穴位深度研究和专利中的三维模型。具体研发分工与招生名额尚未核实。 |
| [孙茂峰](https://webap.cmu.edu.tw/TchEportfolio/index_1/maofeng) | 校方档案以孫茂峰和 Mao-Feng Sun 列名，记录中医学训练和高校教学经历。参与虚拟现实针灸系统发明。 可按中英文姓名对照两地专利记录。共同发明经历不能用来推定师生关系或招生名额。 |
| [黄升腾](https://www.cmu.edu.tw/news_detail.php?id=5387) | 中国医药大学中医学系教授兼系主任、附设医院中医部主任。研发人工智能中医临床教学。 |
| [怎样给模拟病例中的选穴作业评分](https://patents.google.com/patent/CN118429157A/zh) · CN118429157A | 系统给出模拟病例，把学生选穴记录与该病例的参考方案逐项对照，再合并各项得分。 同族 92310147  先看参考方案如何匹配病例，再看评分项的权重。此处记录申请公开。 |
| [如何比较教师和学生的针刺捻转动作](https://patents.google.com/patent/CN109242369B/zh) · CN109242369B | 系统记录师生动作，用互信息衡量两组信号的关联程度，分别比较基础特征和组合特征。 同族 65074699 [CN109242369A](https://patents.google.com/patent/CN109242369A/zh) CN201811353855.7A 查看同一申请的公开稿与授权稿。排名取决于选取了哪些特征和哪位教师作参照。 |
| [用人体模型和手持控制器练习针灸的混合现实系统](https://patents.google.com/patent/KR102444058B1/en) · KR102444058B1 | 学习者用手持控制器在人体模型上定位，画面同时呈现模拟接触位置和压力数值。 同族 81982625 [KR20220074008A](https://patents.google.com/patent/KR20220074008A/ko) KR1020200162031A 按位置追踪和压力反馈两条线阅读。两份文本来自同一申请。 |
| [用相机和屏幕参考线辅助针刺练习](https://patents.google.com/patent/KR102330972B1/en) · KR102330972B1 | 装置把练习垫、支臂和相机组合起来，让使用者在屏幕上对照参考线查看练习针的位置。 同族 78867008  对照装置图和权利要求，区分机械支撑和画面校准各自的用途。 |
| [把仿体练习记录映射到三维人体模型](https://patents.google.com/patent/KR20190067966A/en) · KR20190067966A | 练习工具带有位移传感器。系统处理位置与深度记录，再把练习结果显示给学习者。 同族 67103324  用申请公开稿了解数据如何记录和回放。法律状态另查韩国登记簿。 |
| [用虚拟现实显示三维穴位的针灸系统](https://patents.google.com/patent/TWI910531B/zh) · TWI910531B | 系统把头戴显示器、控制器和穴位资料库连起来，让学习者在虚拟人体模型上观察穴位的空间位置。 同族 91761881 [TW202429248A](https://patents.google.com/patent/TW202429248A/zh) TW113100552A · [US20240233572A1](https://patents.google.com/patent/US20240233572A1/en) US18/404,890 · [US12810744B2](https://patents.google.com/patent/US12810744B2/en) US18/404,890 台湾和美国各有申请公开稿与授权稿，共用同一优先权日。比较发明人时按姓名核对，两地排序不同。 |
| [把经络仿体练习和课堂测验放在一起管理](https://patents.google.com/patent/CN117727213A/en) · CN117727213A | 教师端管理病例、试题和成绩，学生端连接经络模型及定位教具，两端经云端交换课程内容。 同族 90203567  区分教学管理、教具操作和评分三部分。申请文本没有给出独立的学习成效验证。 |
| [WHO 西太平洋区标准针灸穴位定位](https://iris.who.int/handle/10665/353407) | WHO 西太平洋区办事处2008年出版、2009年重印的穴位定位标准。IRIS 记录写明包含体表定位方法和361个穴位，用于教学、科研、临床、出版和学术交流，并提供英文 PDF。中国、日本、韩国专家参与定位协调。记录页公开。 |

## 模型重现了什么，考试测了什么

| 来源 | 能查到什么 |
| --- | --- |
| [怎样让腹诊模型的不同部位软硬有别](https://doi.org/10.1002/tkm2.1015) | 研究用硅胶和泡沫材料调整模型不同区域的按压阻力，让学生能够比较多种腹部触感。 可对照材料、位置和触感三项设计。能重现触感与学生能否辨别是两个问题。 |
| [加入病例讨论和模拟练习后，学生如何评价汉方课](https://doi.org/10.1002/tkm2.1281) | 鹿儿岛大学比较四种课程安排，从单纯讲授逐步加入煎药、问题讨论和模拟训练，用 12 项问卷收集评价。 课程同时改变了多个环节。学生对主动学习和满意度的评分不能单独说明模拟器的作用。 |
| [京都大学怎样用病例和腹诊模型带教](https://kyoto-next.med.kyoto-u.ac.jp/news/976/) | 两届活动都先看教学视频，再根据病例选择腹诊模拟器并动手比较触感。2026 年也有京都府立医科大学人员参加。 两次活动合并记录，保留各自日期。校方报道说明了课堂步骤，未提供独立考试成绩。 |
| [網谷真理恵](https://www3.kufm.kagoshima-u.ac.jp/ecdr/staff.html) | 研究社区医疗、心身医学、汉方与医学教育。她参与比较汉方教学方法，也研究怎样用临床技能考试评价学生表现。 可从课程问卷读到临床考试设计。两份研究分别记录学生感受和考核办法，当前招生以学校公告为准。 |
| [矢久保修嗣](https://kampomed.lab.my-pharm.ac.jp/page/history) | 用腹部模型教学生区分按压时的触感。可沿模拟器制作、学习者反馈、方证教具三项研究了解设计演变。 |
| [日本汉方临床技能考试怎样设计和评分](https://doi.org/10.1186/s12909-022-03264-3) | 研究者为三个情境设计评分表，用录像让三名考官重复评分。考官间一致性系数为 0.973。 |
| [149 名参加者怎样评价汉方腹诊模拟器](https://doi.org/10.11307/mededjapan.40.55) | 研究团队制作了六种腹部模型，收集 149 份匿名问卷，询问讲座参加者对汉方腹诊的理解和模拟器体验。 |
| [明治药科大学汉方腹诊模拟器操作指南](https://kampomed.lab.my-pharm.ac.jp/page/simulator/manual) | 矢久保修嗣演示如何使用实体腹诊模型。借用页另列学校、医院和学会的申请办法。 |
| [脉诊模拟器怎样重现桡动脉波形](https://doi.org/10.1155/2017/6790292) | 研究搭建心血管模拟装置，把脉搏波传递、反射和压力变化纳入设计，再与临床波形对照。 可用于查找波形验证指标。要了解学生能否辨别脉象，还需要教学实验。 |
| [统一诊断标准后，中医师的判断更接近吗](https://doi.org/10.1089/acm.2007.0712) | 美国研究让三名针灸师参与诊断标准培训，考察对 42 名类风湿关节炎患者的判断一致性。 比较前后使用的病例和一致性指标。多人给出同一答案仍需独立的准确性依据。 |
| [针灸从业者怎样分析熟悉和陌生的病例](https://doi.org/10.82308/47226) | 麦吉尔大学博士论文比较四组共 56 名参与者，研究专业背景与经验怎样影响常规和非常规病例的推理。 校库列出两位导师 Tom Eisemon 和 Vimla Patel。可对照病例难度及推理顺序，原作权利按馆藏说明。 |

## 不同院校如何教和考

| 来源 | 能查到什么 |
| --- | --- |
| [日本医学院的汉方课程在八年间有何变化](https://pubmed.ncbi.nlm.nih.gov/34216479/) | 研究比较 2011 年与 2019 年面向日本医学院的问卷，关注课时、课程安排和教学标准。 填表人是学校课程负责人。课时变化要和学生考核结果分开看。 |
| [东海大学医学生上针灸课前后怎么看这门课](https://pubmed.ncbi.nlm.nih.gov/27344997/) | 研究向 117 名四年级学生发放课前和课后问卷，比较他们对针灸的认识。 阅读时区分发放人数和有效回答数。问卷针对看法，操作能力要另行考核。 |
| [用 DREEM 量表调查韩医学生的学习环境](https://doi.org/10.1155/2016/6042967) | 一所韩医学院的 325 名学生填写学习环境量表。研究同时比较总分、各分项和具体题目。 查找课程改进线索时先读分项。跨校比较还需要核对年级和问卷版本。 |
| [把汉方基础概念放进小组体验课](https://pubmed.ncbi.nlm.nih.gov/23564570/) | 东海大学为 117 名四年级学生安排讲授、笔试和每组 12 至 14 人的体验课。 可对照气、血等概念的课堂活动和评价方式，区分学习兴趣与答题成绩。 |
| [药学生在实习前需要学哪些汉方知识](https://doi.org/10.1248/yakushi.15-00232-4) | 这篇教学综述讨论怎样把汉方基础、药物合用和相互作用放进药学实习前课程。 适合梳理课程主题和教材设计。具体药物问题需另查现行专业资料。 |
| [韩国医学院怎样安排补充与替代医学课程](https://doi.org/10.1089/acm.2011.0179) | 研究在 2007 至 2010 年间向韩国 41 所医学院调查课程内容、覆盖范围和教学安排。 受访单位是医学院。与韩医学院调查对照时要保留院校类型和年份。 |
| [韩医师希望执业考试怎样考临床技能](https://doi.org/10.1097/md.0000000000045366) | 全国调查征求韩医师对考核内容、引入时间和实施办法的意见。 把调查建议与正式考试规定分开。查找试题设计依据时可再读文中引用的临床考试研究。 |
| [从全国大学生针灸技能竞赛看教学难点](https://pubmed.ncbi.nlm.nih.gov/22493931/) | 作者一起分析 2010 年大学生针灸技能竞赛的问卷与比赛结果，讨论教学中容易遗漏的细节。 参赛者经过选拔。设计常规课程考核时还要核对普通班级的起点。 |
| [野上達也](https://www.u-tokai.ac.jp/facultyguide/faculty/4480/) | 东海大学医学部教授，研究汉方医学。以第一作者比较日本医学院 2011 年和 2019 年的汉方课时和教学安排。 |
| [小田口浩](https://www.kitasato-u.ac.jp/toui-ken/research/rin_research.html) | 日本北里大学汉方针灸治疗中心临床研究部负责人。参与汉方舌色量化、腹诊教学模型和医学教育研究。 |
| [并木隆雄](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) | 千叶大学特任教授。主持汉方舌诊图像研究，推动舌诊相关国际标准。 |

## 留学生课程反馈与调查问卷

| 来源 | 能查到什么 |
| --- | --- |
| [浙江大学留学生怎样评价线上中医基础课](https://doi.org/10.1016/j.imr.2020.100449) | 研究面向 2020 学年参加线上中医基础课的 84 名医学留学生，调查学习体验和课程效果。 对照以前的课堂调查时保留学年和授课形式。两届学生的差异也可能影响比较。 |
| [浙江大学医学留学生学中医时遇到什么困难](https://doi.org/10.1186/s12906-020-03174-1) | 研究面向 2018 和 2019 学年 157 名医学留学生，收到 133 名学生的回答，内容涉及学习背景、课程体验和后续需求。 可以和Fan Qu 署名的数据登记对读。比较调查对象、年份和题目，单独核对可获取的文件。 |
| [浙江大学医学留学生中医课程问卷（2018–2019）](https://data.mendeley.com/datasets/7rdppkyzy2/1) | 这份问卷有 18 道封闭式问题，涉及学习背景、学习成效和课程需求。登记列出 157 名调查对象。 登记为 CC BY 4.0。 第一版登记人为 Fan Qu。对应研究报告收到 133 人的回答，分析时要明确每道题的分母。 |

## 叶片分类与生药辨识

| 来源 | 能查到什么 |
| --- | --- |
| [越南手机识药应用怎样比较两种卷积网络](https://doi.org/10.22144/ctujos.2025.048) | 越南研究汇集 41 类药用植物和药材图像，比较 EfficientB0 和 MobileNetV2 在手机识别任务中的表现。 论文报告的准确率约为 94% 和 90%。比较其他研究前要核对类别、图像来源和划分方法。 |
| [越南南部药用植物保育园记录了哪些物种](https://doi.org/10.71254/bwseg989) | 研究在迁地保护园登记 221 种药用植物，分属 172 属、76 科，另为 200 份种质制作彩色图像。 种质份数与物种数量口径不同。文中提到拍摄照片，未核实图像下载与训练许可。 |
| [AYUSH 七类药用植物叶片识别](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier) · [4f2fd5f0b](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/tree/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8) | 模型用 Xception 给叶片照片分类。配置指定 299 像素输入，七个标签包含姜、姜黄和印度楝。 发布页标注 Apache 2.0，另核底层模型和数据条件。 类别从零编号，第 2 项写作 Bhrami。核对学名后再合并不同来源的拼写。 |
| [funkepal 药用植物图像分类与非植物标签](https://huggingface.co/funkepal/vit-medicinal-plant-finetune) · [fdefbffed](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/tree/fdefbffedb6798b982684e8a67d55a87957c13e6) | 模型有 41 个输出，第 32 号是 Not_a_plant。统计植物类别时要把这个标签单独列出。 页面未列许可，请先联系发布者。 配置指定 224 像素输入。第 11 号为 Brahmi，训练集来源和评测划分仍待核实。 |
| [越南十种药用植物的手机实拍分类](https://www.ijml.org/index.php?a=show&c=index&catid=85&id=937&m=content) | 研究用手机在自然场景拍摄 10 种药用植物，共 10,000 张。研究者固定深度特征提取方式，比较 7 种分类方法。 |
| [原形、切片和粉末会怎样影响生药辨认练习](https://pubmed.ncbi.nlm.nih.gov/32602103/) | 东海大学把 10 种生药做成三种形态，让 18 个小组在 20 分钟内盲辨。 设计识别任务时保留样品形态。现场练习还有气味等线索，单张照片无法提供。 |

## 核对中医模型与资料的来源

| 来源 | 能查到什么 |
| --- | --- |
| [MedChatZH](https://huggingface.co/tyang816/MedChatZH) | 作者提供 Safetensors 和 PyTorch 两种格式的权重文件，每个约 14 GB。按加载工具选择一种即可。另有第三方提供 12 个 GGUF 文件，量化效果需单独评测。项目限定非商业研究用途。 |
| [MedChatZH 中医问诊数据集](https://github.com/tyang816/MedChatZH) | 项目分别列出约 76.4 万条医学指令对话和 200 万条医学与通用混合对话。两组可能重合。项目声明限非商业研究使用。 |
| [tain198127 发布的 DeepSeek-R1-DeepSeek-R1-MedChatZH](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH) · [d245e58af](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/tree/d245e58af8028d2ca3a6530e92dc04e1242c5b9a) | 第三方发布页列出的基础模型是 DeepSeek-R1-Distill-Llama-8B 的四位版本。目录包括四个 PyTorch 分片和一份微调参数。 发布页标注 Apache 2.0，另核底层模型和数据条件。 模型卡没有说明是否使用 tyang816 发布的 MedChatZH 对话或权重。仅凭名称无法确认训练来源。 |
| [第三方 DeepSeek-R1-MedChatZH 的 GGUF 转换](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF) · [caa90a4cf](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/tree/caa90a4cf961361075affb8ae569c2cde3fd22ac) | mradermacher 列出 12 个 GGUF 文件，来源为 tain198127 发布的模型。文件包含多种量化精度和 F16。 发布页标注 Apache 2.0，另核底层模型和数据条件。 这是独立的第三方转换。原作者 tyang816 的 MedChatZH 有另一套文件，核对时请保留完整仓库名。 |
| [中医药文献本地检索工具 0.7.1](https://huggingface.co/datasets/xohaohe/zhongyiyao-skill) · [b0f29fc30](https://huggingface.co/datasets/xohaohe/zhongyiyao-skill/tree/b0f29fc306def9e6e373a82af13ceae385354958) | 发布页介绍如何在本地检索医书及学习资料，并提供来源说明、版本记录和校验清单。 各来源分别授权，见第三方说明。 来源各有使用条件。发布者列有文字识别与页码问题，引用前需要对照原版。未下载或运行。 |
| [针灸 JSON 资料目录](https://huggingface.co/datasets/dhaivat01/acupuncture_data) · [da70fd8a5](https://huggingface.co/datasets/dhaivat01/acupuncture_data/tree/da70fd8a5eb73b1888ddbe6cc0b85a16251c2f8d) | dhaivat01 发布了一份 84,964 字节的针灸 JSON 文件，资料卡标注 MIT，未说明字段和样本来源。 资料卡标注 MIT，另核内容来源。 仅核对目录和许可栏。字节数不能换算成病例数或问答数，内容与来源仍需查证。 |
| [需申请访问的针灸 JSON 资料目录](https://huggingface.co/datasets/dhaivat01/acupuncture_more_data) · [f6ae28fcd](https://huggingface.co/datasets/dhaivat01/acupuncture_more_data/tree/f6ae28fcd82990eedf6697ca1c7a06570f5f78cb) | 同一发布者的另一份目录列出 97,859 字节的 JSON 文件。平台要求先申请访问。 未确认许可，需按发布方条件申请。 目录中文件名接近，但未核实是否有重复内容。未申请访问。 |

2026 年 12 月 28 日核对。模型和数据只查阅发布说明、配置及文件目录。核实授权范围请查相关登记簿和权利人说明。

# English

## Practice, simulation and clinical skills assessment

[More medicinal plant images](2026-12-28-herbal-labels.md#english)

A movement trace, a learner survey and an examiner’s score answer different questions. Choose the outcome before selecting a source.

| Question | Starting point | Check first |
| --- | --- | --- |
| What does the simulator reproduce? | [Modification of an abdominal diagnosis teaching simulator to reproduce patterns of resistance to pressure](https://doi.org/10.1002/tkm2.1015) | Resistance calibration |
| How consistent are the scores? | [Quantitative research on operation behavior of acupuncture manipulation](https://pubmed.ncbi.nlm.nih.gov/24843965/) | Agreement between raters |
| What did students report? | [The results of questionnaires of Traditional Chinese Medicine Course for international undergraduates](https://data.mendeley.com/datasets/7rdppkyzy2/1) | 157 eligible students and 133 responses |
| Which model was converted? | [GGUF files for the third-party DeepSeek-R1-MedChatZH model](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF) | The base model named by the converter |

## From motion to a score

| Source | What to check |
| --- | --- |
| [Thoughts on and probes into computer simulation of acupuncture manipulation](https://pubmed.ncbi.nlm.nih.gov/21936390/) | This review separates mechanical and virtual simulation and discusses how to record and reproduce expert movements. Check how reference movements are obtained and replayed. Fidelity and clinical outcomes require separate evidence. |
| [Study on force feedback of acupuncture manipulation at Jianliao (TE 14) based on VOXEL-MAN](https://pubmed.ncbi.nlm.nih.gov/19803245/) | The team reconstructed tissue around Jianliao (TE 14) in VOXEL-MAN and linked a mechanical model to a haptic device. Follow image segmentation, tissue modelling and haptic output for this single point. |
| [Quantitative research on operation behavior of acupuncture manipulation](https://pubmed.ncbi.nlm.nih.gov/24843965/) | After Delphi review, two independent raters used a scale to assess 12 acupuncturists and 12 beginners. Check inter-rater agreement before comparing difficulty, coordination and accuracy between groups. |
| [Application of "Acupuncture Manipulation Information Analyzing System" in acupuncture manipulation education](https://pubmed.ncbi.nlm.nih.gov/19994696/) | A system records the teacher’s video, waveforms and movement parameters. Learners compare their practice with the recording and receive a score after training. Check whether the demonstration and score share a reference and how stability is measured. |
| [Progress of researches on acupuncture manipulation and its quantification](https://pubmed.ncbi.nlm.nih.gov/20458913/) | This review covers manipulation differences, parameters, recording devices and software used to analyse motion. Check definitions, sampling and units before pooling older results. |
| [From art to metrics: a closed-loop framework for quantifying dose, manipulation, and feedback](https://doi.org/10.1186/s13020-026-01492-z) | This letter links stimulation parameters, movement measurement and outcome feedback in a proposed framework for reproducible studies. Follow the references to individual experiments. The proposed framework still needs validation. |
| [A Mechanical Construction to Enhance the Stability and Safety of Lifting and Thrusting Manipulation of Acupuncture](https://doi.org/10.3791/66941) | This video article presents a 3D-printed device with adjustable travel designed to reduce variation in experimental movements. Distinguish the device setting from observed motion and check stability over repeated trials. |
| [Classification and characters of physical parameters of lifting-thrusting and twirling manipulations of acupuncture](https://pubmed.ncbi.nlm.nih.gov/20458910/) | A manipulation analysis system records simulated movements and compares durations of the rising and falling parts of each waveform. Preserve axis direction and timing conventions before comparing waveforms from different studies. |
| [Development of a Small-Group Teaching Method for Enhancing the Learning of Basic Acupuncture Manipulation Optimized with the Theory of Motor Learning](https://doi.org/10.5281/zenodo.3566317) | A study of 60 students and their teacher used video to track thumb-tip velocity and organise practice groups by movement patterns. Zenodo lists CC BY 4.0 for this article version. Check access to the underlying videos separately. |
| [Wenchao Tang](https://zt.shutcm.edu.cn/2021/1019/c3352a137223/page.htm) | Professor at Shanghai University of Traditional Chinese Medicine. He studies acupuncture measurement and is a corresponding author on TCM-3CEval and TCM-5CEval. 2027 catalogue, p. 8 (1005Z5). Academic track 03 focuses on intelligent analysis and applications of Chinese medicine information. |
| [Tangyi Liu](https://zt.shutcm.edu.cn/2017/0419/c2558a28689/page.htm) | Associate professor and master's supervisor at Shanghai University of Traditional Chinese Medicine. Developed electroacupuncture devices for needling techniques, single-point resistance detection, and technique-simulation capture. 2026 catalogue, p. 39 (086000). This listing places medical device development under bioengineering. The program and teaching affiliation are separate fields. |
| [Huayuan Yang](https://www.shutcm.edu.cn/2023/0921/c751a155057/page.htm) | Professor at Shanghai University of Traditional Chinese Medicine. Uses artificial intelligence for a tuina robot that imitates one-finger meditation technique and locates lesions. 2027 catalogue, p. 8 (1005Z5). Track 04 at the AI school studies modern equipment for Chinese medicine and its applications. |
| [Younbyoung Chae](https://khglobal.khu.ac.kr/kmc_kor/user/contents/view.do?menuNo=4200079) | Professor at Kyung Hee University studying acupoints. His team uses text mining and network analysis to compare selections across classical texts, cases and trial reports. |
| [Dataset for Quantifying Dose-Effect Relationships of Acupuncture Manipulations in CFA-Induced Arthritis Using Motion Tracking and Machine Learning](https://doi.org/10.6084/m9.figshare.28720118.v1) | The study records three-dimensional needle motion, behavioral measurements and machine learning outputs from a rat experiment. DataCite lists CC BY 4.0, but the Figshare license field is empty. Check terms before reuse. |

## Teaching systems and patent families

| Source | What to check |
| --- | --- |
| [China Medical University’s shared VR acupuncture classroom](https://www.cmu.edu.tw/news_detail.php?id=5387) | The university describes instructors and students joining a shared virtual classroom across campuses to explore tissue layers and points and take interactive tests. Public report only. Software rights unverified. The 2023 demonstration identifies the Chinese medicine AI team and its partners. Software access, hardware compatibility and learning outcomes need separate checks. |
| [Jaung-Geng Lin](https://webap.cmu.edu.tw/TchEportfolio/index_1/jglin) | His university profile lists work on point depth, teaching texts and experience at the acupuncture research centre. He is a named inventor on a VR acupuncture system. Compare the point-depth studies with the three-dimensional patent model. Individual development tasks and student openings remain unverified. |
| [Mao-Feng Sun](https://webap.cmu.edu.tw/TchEportfolio/index_1/maofeng) | The university lists 孫茂峰 as Mao-Feng Sun and documents his Chinese medicine training and teaching posts. He is a co-inventor of a VR acupuncture system. Match the Chinese and English names across patent records. Co-invention alone cannot establish supervision or current openings. |
| [Sheng-Teng Huang](https://www.cmu.edu.tw/news_detail.php?id=5387) | Professor and chair of the School of Chinese Medicine at China Medical University, and director of the Chinese medicine department at its hospital. Develops AI for clinical teaching in Chinese medicine. |
| [Scoring point selection in simulated cases](https://patents.google.com/patent/CN118429157A/zh) · CN118429157A | The system presents a simulated case, compares the learner’s point choices with a reference and combines several scores. Family 92310147  Check case matching before interpreting score weights. This record covers the published application. |
| [Comparing teacher and student rotation signals](https://patents.google.com/patent/CN109242369B/zh) · CN109242369B | The method records movements and uses mutual information to compare teacher and learner signals across basic and combined features. Family 65074699 [CN109242369A](https://patents.google.com/patent/CN109242369A/zh) CN201811353855.7A Read both the application and grant. Ranking depends on the features and reference instructor. |
| [Mixed reality training with a mannequin and a controller](https://patents.google.com/patent/KR102444058B1/en) · KR102444058B1 | A learner moves a controller over a mannequin. The display pairs the contact location with pressure readings. Family 81982625 [KR20220074008A](https://patents.google.com/patent/KR20220074008A/ko) KR1020200162031A Trace position tracking and pressure feedback separately. The two publications cover one application. |
| [Camera and screen guides for needling practice](https://patents.google.com/patent/KR102330972B1/en) · KR102330972B1 | A pad, support arm and camera let learners compare the practice needle with a reference line on screen. Family 78867008  Check the drawings against the claims to separate mechanical support from image alignment. |
| [Mapping practice on a mannequin to a 3D model](https://patents.google.com/patent/KR20190067966A/en) · KR20190067966A | A displacement sensor on the training tool feeds position and depth records into a simulator that displays results to the learner. Family 67103324  Use the published application to trace capture and replay. Check legal status in the Korean register. |
| [Virtual reality for three-dimensional acupuncture points](https://patents.google.com/patent/TWI910531B/zh) · TWI910531B | The system connects a headset and controller to a point database so learners can inspect spatial positions on a virtual body. Family 91761881 [TW202429248A](https://patents.google.com/patent/TW202429248A/zh) TW113100552A · [US20240233572A1](https://patents.google.com/patent/US20240233572A1/en) US18/404,890 · [US12810744B2](https://patents.google.com/patent/US12810744B2/en) US18/404,890 The Taiwan and US applications share a priority date and each has a publication and a grant. Match inventors by name because the order differs. |
| [Managing mannequin practice and classroom tests](https://patents.google.com/patent/CN117727213A/en) · CN117727213A | The instructor manages cases, questions and grades. Students work with a meridian model and a positioning aid connected to the course service. Family 90203567  Separate class management, physical practice and grading. Independent learning outcomes need a separate study. |
| [WHO Standard Acupuncture Point Locations in the Western Pacific Region](https://iris.who.int/handle/10665/353407) | WHO Regional Office for the Western Pacific standard for acupuncture point locations, published in 2008 and reprinted in 2009. The IRIS record states the surface-location method and 361 points for teaching, research, clinical service, publication, and academic exchange, and provides the English PDF. Experts from China, Japan, and Korea joined the location consensus. The record page is public. |

## Simulator fidelity and assessment

| Source | What to check |
| --- | --- |
| [Modification of an abdominal diagnosis teaching simulator to reproduce patterns of resistance to pressure](https://doi.org/10.1002/tkm2.1015) | The authors varied silicone and foam across an abdominal model so students could compare different patterns of resistance. Map material and location to the intended sensation. Reproducing a sensation and teaching learners to distinguish it require separate tests. |
| [Effective learning strategies for Japanese Kampo medicine using problem‐based learning and simulator training for medical students: A questionnaire survey](https://doi.org/10.1002/tkm2.1281) | Kagoshima University compared four course designs that progressively added decoction, problem-based learning and simulation to lectures. Students completed a 12-item survey. Several components changed together. Ratings of active learning and satisfaction cannot isolate the simulator’s contribution. |
| [Case matching with Kampo simulators at Kyoto University](https://kyoto-next.med.kyoto-u.ac.jp/news/976/) | Both workshops combined video, case matching and palpation practice. The 2026 event also included participants from Kyoto Prefectural University of Medicine. The two dated reports share one record. They describe the sequence of activities without independent exam results. |
| [Marie Amitani](https://www3.kufm.kagoshima-u.ac.jp/ecdr/staff.html) | Marie Amitani studies community care, psychosomatic medicine, Kampo and medical education. Her work spans teaching methods and structured clinical examinations. Read the curriculum survey alongside the clinical examination study. They cover learner perceptions and assessment design. Check current university notices for openings. |
| [Shuji Yakubo](https://kampomed.lab.my-pharm.ac.jp/page/history) | His work traces simulator fabrication, learner feedback and models for teaching tactile differences between Kampo formula patterns. |
| [Application of objective structured clinical examination (OSCE) for the evaluation of Kampo medicine training](https://doi.org/10.1186/s12909-022-03264-3) | Three raters scored video recordings from a Kampo clinical exam. The study reported an inter-rater ICC of 0.973. |
| [Learner feedback on a Kampo abdominal examination simulator](https://doi.org/10.11307/mededjapan.40.55) | Six models represented abdominal findings. The researchers analysed 149 anonymous responses about Kampo and participants’ experience with the simulator. |
| [Meiji Pharmaceutical University guide to the Fukushin simulator](https://kampomed.lab.my-pharm.ac.jp/page/simulator/manual) | Shuji Yakubo demonstrates the physical model. A separate loan page lists application procedures for schools, hospitals and academic societies. |
| [Development of a Cardiovascular Simulator for Studying Pulse Diagnosis Mechanisms](https://doi.org/10.1155/2017/6790292) | A cardiovascular simulator models pulse transmission, reflection and pressure variation. Researchers compare its radial waveform with clinical data. Look for waveform validation measures. Learner discrimination would require a separate teaching study. |
| [Improvement of agreement in TCM diagnosis among TCM practitioners for persons with the conventional diagnosis of rheumatoid arthritis: effect of training](https://doi.org/10.1089/acm.2007.0712) | A US study involved three acupuncturists and 42 patients with rheumatoid arthritis to examine diagnostic agreement after consensus training. Check cases and agreement measures across stages. Agreement alone cannot establish diagnostic accuracy. |
| [Acupuncturists' clinical problem-solving strategies](https://doi.org/10.82308/47226) | A McGill doctoral thesis compared 56 participants in four groups to study how background and experience relate to reasoning about routine and unfamiliar cases. The catalogue names Tom Eisemon and Vimla Patel as supervisors. Compare case difficulty and reasoning order. Repository rights apply. |

## Curriculum and testing across institutions

| Source | What to check |
| --- | --- |
| [Comparison of the 2011 and 2019 Kampo Medicine Curricula Across All Japanese Medical Schools](https://pubmed.ncbi.nlm.nih.gov/34216479/) | National questionnaires in 2011 and 2019 compared class duration, curriculum organisation and standards in Japanese Kampo education. Course leads supplied the responses. Changes in contact time do not directly measure learner performance. |
| [Educational Importance of Acupuncture and Moxibustion: A Survey at the Tokai University School of Medicine Japan](https://pubmed.ncbi.nlm.nih.gov/27344997/) | Researchers distributed questionnaires to 117 fourth-year students before and after acupuncture and moxibustion teaching. Distinguish invitations from valid responses. Attitudes and practical skills need different assessments. |
| [Perception Study of Traditional Korean Medical Students on the Medical Education Using the Dundee Ready Educational Environment Measure](https://doi.org/10.1155/2016/6042967) | At one Korean medicine college, 325 respondents rated their educational environment. The study reports item, domain and total scores. Use individual domains to locate concerns. Check cohort and questionnaire version before comparing schools. |
| [Evaluation of Kampo education with a focus on the selected core concepts](https://pubmed.ncbi.nlm.nih.gov/23564570/) | Tokai University combined lectures, written exams and experiential sessions in groups of 12 to 14 for 117 fourth-year students. Compare activities for concepts such as qi and blood with the assessment method. Track interest separately from test scores. |
| [Education Program of Kampo-medicine for Undergraduates in Preparation for Clinical Setting](https://doi.org/10.1248/yakushi.15-00232-4) | This teaching review considers how to introduce Kampo concepts, concurrent medication and interactions before pharmacy placements. Use this to map teaching topics and learning materials. Drug-specific questions require current professional sources. |
| [Complementary and alternative medicine in the undergraduate medical curriculum: a survey of Korean medical schools](https://doi.org/10.1089/acm.2011.0179) | A 2007–2010 survey covered 41 Korean medical schools and examined the scope and content of complementary medicine teaching. Preserve school type and survey year when comparing this sample with Korean medicine programmes. |
| [Nationwide cross-sectional survey on the necessity of including a clinical skills assessment in the national licensure examination for Doctors of Korean Medicine](https://doi.org/10.1097/md.0000000000045366) | A national survey asked Korean medicine doctors what clinical skills a licensing exam should assess and when and how to introduce them. Distinguish proposed designs from official rules. The cited clinical examination studies offer assessment examples. |
| [Review and reflection on 2010' Hwato Cup National University Students' Acupuncture Manipulation Skills Competition](https://pubmed.ncbi.nlm.nih.gov/22493931/) | The authors examine questionnaires and performance at a 2010 student acupuncture competition to identify teaching gaps. Competitors are selected. Check baseline skills in a regular class when adapting the assessment. |
| [Tatsuya Nogami](https://www.u-tokai.ac.jp/facultyguide/faculty/4480/) | Tatsuya Nogami is a professor at Tokai University School of Medicine. He studies Kampo and led a published comparison of medical school curricula in 2011 and 2019. |
| [Hiroshi Odaguchi](https://www.kitasato-u.ac.jp/toui-ken/research/rin_research.html) | Heads clinical research at the Kampo and Acupuncture Center at Kitasato University Kitasato Institute Hospital. His publications include tongue colour measurement, abdominal examination models and medical education. |
| [Takao Namiki](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) | Specially appointed professor at Chiba University. Leads Kampo tongue-image research and work toward tongue-diagnosis standards. |

## Course surveys and data

| Source | What to check |
| --- | --- |
| [The evaluation of online course of Traditional Chinese Medicine for MBBS international students during the COVID-19 epidemic period](https://doi.org/10.1016/j.imr.2020.100449) | The study covered 84 international medical students taking an online introductory TCM course at Zhejiang University in 2020. Keep course year and delivery mode visible. Differences between cohorts can influence the comparison. |
| [An evaluation survey of traditional Chinese medicine learning among international students majoring in conventional medicine: a study from a university in China](https://doi.org/10.1186/s12906-020-03174-1) | Of 157 international medical students enrolled in 2018 and 2019, 133 responded to a survey on prior learning, course experience and further needs. Compare the cohort, years and questions with Fan Qu’s data record and verify file access separately. |
| [The results of questionnaires of Traditional Chinese Medicine Course for international undergraduates](https://data.mendeley.com/datasets/7rdppkyzy2/1) | The 18 closed questions cover prior study, perceived learning and demand for course content. The record describes 157 eligible students. CC BY 4.0 on the data record. Fan Qu deposited version 1. The related paper reports 133 respondents. Confirm the denominator for each question. |

## Leaf classification and specimen recognition

| Source | What to check |
| --- | --- |
| [Comparing two convolutional networks for a Vietnamese medicinal plant app](https://doi.org/10.22144/ctujos.2025.048) | A Vietnamese mobile recognition study compared EfficientB0 and MobileNetV2 on images from 41 medicinal plant and material classes. The paper reports about 94% and 90% accuracy. Check labels, image sources and splits before comparing other studies. |
| [Medicinal plant diversity in a southern Vietnamese conservation garden](https://doi.org/10.71254/bwseg989) | A southern Vietnamese conservation garden recorded 221 medicinal plant species in 172 genera and 76 families and prepared photographs for 200 accessions. Accessions and species use different counting units. The paper mentions photographs but image access and training rights remain unverified. |
| [AYUSH Xception for seven medicinal plant labels](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier) · [4f2fd5f0b](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/tree/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8) | The Xception classifier uses a 299-pixel input. Its seven leaf labels include ginger, turmeric and neem. Apache 2.0 on the release page. Check base model and data rights separately. Zero-based label 2 reads Bhrami. Verify botanical names before reconciling spelling variants. |
| [A medicinal plant ViT with a non-plant label](https://huggingface.co/funkepal/vit-medicinal-plant-finetune) · [fdefbffed](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/tree/fdefbffedb6798b982684e8a67d55a87957c13e6) | The ViT has 41 outputs, including Not_a_plant at zero-based index 32. Keep this label separate when counting plants. No licence confirmed. Ask the publisher before reuse. The configuration specifies a 224-pixel input. Label 11 is Brahmi. Training sources and evaluation splits are unconfirmed. |
| [Vietnamese Herbal Plant Recognition Using Deep Convolutional Features](https://www.ijml.org/index.php?a=show&c=index&catid=85&id=937&m=content) | The authors photographed ten Vietnamese medicinal plant species in natural settings, collecting 10,000 phone images. They compared seven classifiers on a common set of deep features. |
| ["Kampo-sommelier Practice": A Trial for an Active Learning Program in Kampo (Japanese Traditional) Medicine](https://pubmed.ncbi.nlm.nih.gov/32602103/) | At Tokai University, 18 teams worked with ten crude drugs in three forms during a 20-minute blinded exercise. Keep specimen form in the task description. An image alone cannot capture cues such as odour. |

## Check model and data provenance

| Source | What to check |
| --- | --- |
| [medchatzh](https://huggingface.co/tyang816/MedChatZH) | The authors list Safetensors and PyTorch weight files of about 14 GB each. Choose the format supported by your loader. A third party lists 12 GGUF files whose performance needs separate evaluation. Project terms restrict use to non-commercial research. |
| [MedChatZH](https://github.com/tyang816/MedChatZH) | The authors describe 764k medical instruction dialogues and a 2M mixed set. The sets may overlap. The project notice limits use to non-commercial research. |
| [DeepSeek-R1-DeepSeek-R1-MedChatZH by tain198127](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH) · [d245e58af](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/tree/d245e58af8028d2ca3a6530e92dc04e1242c5b9a) | The publisher names a four-bit DeepSeek-R1-Distill-Llama-8B build as the base. The directory lists four PyTorch shards and a separate set of fine-tuning parameters. Apache 2.0 on the release page. Check base model and data rights separately. The card does not establish use of tyang816’s MedChatZH dialogues or weights. A shared name cannot confirm provenance. |
| [GGUF files for the third-party DeepSeek-R1-MedChatZH model](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF) · [caa90a4cf](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/tree/caa90a4cf961361075affb8ae569c2cde3fd22ac) | mradermacher lists 12 GGUF files made from the model published by tain198127. The directory includes multiple quantisation levels and F16. Apache 2.0 on the release page. Check base model and data rights separately. This conversion is separate from the original tyang816 release. Retain the full repository identifier when comparing files. |
| [Local Chinese medicine literature lookup 0.7.1](https://huggingface.co/datasets/xohaohe/zhongyiyao-skill) · [b0f29fc30](https://huggingface.co/datasets/xohaohe/zhongyiyao-skill/tree/b0f29fc306def9e6e373a82af13ceae385354958) | The release describes local lookup across medical texts and teaching materials. It lists provenance notes, a version history and verification files. Mixed terms. Check the third-party notices. Source terms vary. Check citations against original editions because the publisher reports OCR and pagination issues. No files were run. |
| [Acupuncture JSON file listing](https://huggingface.co/datasets/dhaivat01/acupuncture_data) · [da70fd8a5](https://huggingface.co/datasets/dhaivat01/acupuncture_data/tree/da70fd8a5eb73b1888ddbe6cc0b85a16251c2f8d) | The directory lists one 84,964-byte JSON file. The card names MIT but does not explain fields or sample provenance. MIT on the card. Verify underlying content rights. Only the listing and licence field were reviewed. File size cannot establish case or question counts. |
| [Gated acupuncture JSON file listing](https://huggingface.co/datasets/dhaivat01/acupuncture_more_data) · [f6ae28fcd](https://huggingface.co/datasets/dhaivat01/acupuncture_more_data/tree/f6ae28fcd82990eedf6697ca1c7a06570f5f78cb) | A second directory by dhaivat01 lists a 97,859-byte JSON file. Access requires a request through the platform. No licence verified. Access conditions apply. The file names are similar. Overlap remains unknown and no access request was made. |

Checked on 28 December 2026 using public descriptions, configurations and file listings. Consult the relevant registers and rights holders for legal status and permissions.
