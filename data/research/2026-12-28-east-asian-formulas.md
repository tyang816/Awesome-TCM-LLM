# 一个方名，怎样查到原文、数据和研究团队？

[English](#english) · [推荐指标](2026-12-28-prescription-ranking.md) · [主站](https://tcmlm.cn/)

遇到一个方名，先核对书名、版本和组成。方名相同不代表药材相同，药材相同也可能有不同的炮制方法。再看研究把什么当成一个样本。目录里的方剂、论文中的病例和知识图谱中的一条关系需要分别计数。

韩国公共数据门户 2026 年 12 月 10 日修订的五份说明都要求申请密钥。开发阶段自动审批，生产使用需要审核。门户列有 10,000 的开发额度，请在申请时确认计量周期。本次查的是接口文档，没有请求个人记录。

## 处方、药材和出处怎么查

| 来源 | 读者可以核对什么 |
| --- | --- |
| [韩医处方检索接口](https://www.data.go.kr/data/15179472/openapi.do) · 15179472 | 用方名查处方列表，再凭处方代码查组成药材和文献出处。支持韩文与汉字名称。 先核对出处再合并同名方。分页条数只描述查询结果。 `getPrescriptionList` · `getPrescriptionInfo` 门户标注免费、利用范围不限。具体内容仍要核对上游权利。 |
| [韩医药材多语名称与图像接口](https://www.data.go.kr/data/15179466/openapi.do) · 15179466 | 同一条记录提供韩文、汉字、拉丁文和英文名，还列出药用部位、分类信息和图片。 先对照物种与药用部位。图片复用条件需要单独查看。 门户标注免费、利用范围不限。具体内容仍要核对上游权利。 |
| [从药材查成分、靶点和疾病的三组接口](https://www.data.go.kr/data/15179482/openapi.do) · 15179482 | 按药材查成分，按成分查靶点，再查靶点关联的疾病。记录提供 PubChem CID 等标识和证据来源。 三段关系各自记录来源。拼成的路径只能用于提出待验证的问题。 `getHerbCompoundList` · `getCompoundTargetList` · `getTargetDiseaseList` 门户标注免费、利用范围不限。具体内容仍要核对上游权利。 |
| [韩医研究的英文论文检索接口](https://www.data.go.kr/data/15179486/openapi.do) · 15179486 | 查询针刺和韩药相关英文题录与摘要。读者可以凭 PMC 编号返回档案，继续核对版本和原文许可。 区分 PMID、PMCID 和 DOI。公布摘要的入口并不决定文章的转载权限。 `getPaperList` · `getPaperInfo` 门户标注免费、利用范围不限。具体内容仍要核对上游权利。 |
| [韩医古籍原文、韩译与问答接口](https://www.data.go.kr/data/15179584/openapi.do) · 15179584 | 古籍服务分别提供汉文与韩译对照、内容摘要和问答。适合查同一段文字在不同任务中怎样表达。 按书和章节划分训练集与测试集，再检查译文和问答是否来自同一段落。 `getCltrTrslInfo` · `getCltrSmryInfo` · `getQAOldDcmnt` 门户标注免费、利用范围不限。具体内容仍要核对上游权利。 |

## 从教材到知识图谱

| 来源 | 读者可以核对什么 |
| --- | --- |
| [韩医诊断原型怎样比较症状、舌象和脉象](https://kci.go.kr/kciportal/landing/article.kci?arti_id=ART001502587) | 研究将症状、舌象和脉象作为输入，通过基础本体推理和相似度计算产生候选结果。 记录输入是结构化特征还是原始图像，两类任务所需的识别步骤不同。 |
| [怎样把韩医教材里的概念用在处方检索中](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002617152) | 作者把教材中整理的 OWL 本体转换成关系表，方便系统按症状检索方剂，并与其他软件交换信息。 先看哪些概念和关系被保留下来。实现检索功能之后，仍需单独验证检索结果。 |
| [五本韩医内科学教材怎样统一药材名称](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002769681) | 作者处理异体编码和同义词，把药材名与炮制方法分开，再统计五本教材中的配方用药。 同一味药的不同写法可以对照，炮制差异要保留。教材中出现的频次只能说明书内分布。 |
| [RippleNet 怎样在韩医知识图谱中筛选方剂](https://www.jkom.org/journal/view.php?doi=10.13048/jkm.25017) | 作者用 TM-MC 资料建立含 16,977 个节点、142,924 条边的图谱，让模型沿图中的多条路径为方剂排序。 研究用 2,101 个正例、3,413 个负例进行建模，报告最佳 AUC 为 0.919。先看负例怎样构造，再解释分数。 |
| [김상균](https://kiom.re.kr/organization/department/0635?d=D00072&mid=a10604020502) | 김상균研究怎样把韩医概念组织成计算机能查询的关系。从教材术语规范、处方检索到 RippleNet 推荐，可以沿四篇论文追踪方法变化。 机构学位论文栏列有 TL-OWL 时间知识表示研究。研究室信息与论文作者表分开核对。 [研究院成果表](https://kiom.re.kr/organizationEng/department/0635?d=D00085&mid=a20103020302) |
| [김안나](https://kiom.re.kr/organization/department/1300?d=D00085&mid=a10604020302) | 김안나研究韩医知识表示和信息标准化。她参与 TM-MC、基于本体的处方系统和 RippleNet 推荐研究。 机构主页列出的学位论文从过敏性疾病方剂分析药材组合网络。研究室职务不能推断当前招生。 [研究院成果表](https://kiom.re.kr/organizationEng/department/1300?d=D00085&mid=a20103020302) |
| [TM-MC 东北亚传统药物成分库](https://tm-mc.kr) | 韩国韩医学研究院 TM-MC 2.0 整理中日韩药典所载药材的化学成分。2026 年 6 月 15 日的下载页分列药材、成分、蛋白、疾病和方剂关系，可按研究问题选表。 |

## 从论文找到导师与学位论文

| 来源 | 读者可以核对什么 |
| --- | --- |
| [周武爱博士论文中的 FordNet 与名医处方经验](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=277798) | 论文把病历表型与生物网络放在一起，说明 FordNet 怎样把诊断记录联系到候选方剂，再选取具体方剂讨论作用机制。 清华大学自动化系，李梢指导，2022 年 5 月 19 日答辩。和期刊论文对读时按数据来源查重。 |
| [龚广宇硕士论文怎样把舌图、脉象和文字用于处方推荐](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=302028) | 研究用图像模型提取舌象特征，再与诊断描述、脉象标签和药材关系图结合，研究脾胃病的多标签推荐。 清华大学自动化系，李梢指导，2025 年 5 月 7 日答辩。摘要报告宏平均 AUC 0.89，需先看标签与测试集再比较。 |
| [李梢](https://www.tcm-x.tsinghua.edu.cn/info/1512/2662.htm) | 清华大学教授、博士生导师，北京市中医药交叉研究所所长。从 drugCIPHER 的药物靶点推断到 DMIM 的中药配伍分析，近年还参与了消化内科问诊模型 GastroTCM。招生安排请查研究所公告。团队从生物网络研究方药与疾病之间的联系，结合生物信息学与人工智能。可对读网络药理学论文和四诊信息匹配专利。 清华学位论文库列明，李梢指导了周武爱 2022 年的博士论文和龚广宇 2025 年的硕士论文，研究分别涉及 FordNet 和多模态处方推荐。 |
| [杨扩](https://faculty.bjtu.edu.cn/9815/) | 北京交通大学助理研究员，研究中药处方推荐、药物与靶点预测及中医知识组织。参与 PrescDRL、HTINet2 和 TCMLLM-PR。校方列有硕士招生专业与联合指导博士生经历，具体名额请查当年目录。 北京交通大学履历记载，杨扩在清华大学自动化系做博士后，合作导师为李梢，时间为 2020 年 1 月至 2022 年 1 月。清华报道还列出他与周武爱的共同第一作者分工。 |
| [FordNet 同时利用诊断表述与药物分子信息推荐方剂](https://doi.org/10.1016/j.phrs.2021.105752) | 论文使用李济仁的两万多份病历，考查把诊断表述和药物分子信息一起输入模型，能否提高处方匹配程度。结果应结合病历来源理解。 |
| [一种基于深度神经网络的融合表型和分子信息的中药处方人工智能评价方法](https://patents.google.com/patent/CN115376658B/zh) | 把诊断表述与药物的分子信息分别编码，再结合两类特征评价处方。此处按授权文本所列申请号著录。 |
| [从四诊记录匹配相关中药信息](https://patents.google.com/patent/CN110929511B/zh) | 方案从病历中提取症状、舌脉与证候，按语义相似程度查找相关资料。 |

## 古籍、标本和实验记录

| 来源 | 读者可以核对什么 |
| --- | --- |
| [富山大学《证类本草》日译数据库](https://ethmed.toyama-wakan.net/honzou) | 馆方说明原书共 31 卷，约含 1,700 种药物和相关条目。项目将汉文古籍译成日文，适合追踪药材名称的历史变化。 这是原书规模。译文已上线多少需要登录核对。引用时写明卷次和译本。 馆藏图像需获许可，译文使用条件另查。 |
| [富山大学和汉药 Wiki 与《本草通串》](https://www.inm.u-toyama.ac.jp/wiki/) | 把综述、天然化合物、研究样品的液相色谱质谱分析结果和江户时期《本草通串》扫描资料放在同一入口。 古籍影像与现代样品是两类来源。分别记录版次、样品编号和分析条件。 不同页面和扫描件的使用条件请逐项核对。 |
| [熊本大学药用植物园的汉方植物图鉴](https://www.pharm.kumamoto-u.ac.jp/yakusodb/cat1/) | 从日本汉方用植物名录进入物种页，可以对照日文名、拉丁学名、科属和图像。半夏条目还提供语音导览。 植物图鉴可辅助核对基原。用作识别数据时另查照片授权和样本来源。 未确认允许批量使用图片或音频。 |
| [ETHMEDmmm](https://ethmed.toyama-wakan.net/) | 富山大学民族药物资料馆按药材种类和标本件数分别统计。和汉药栏有 461 种、8,942 件，另列泰药、尤纳尼等分库。使用标本图像要向馆方申请，改变用途须再次申请。 馆方介绍约三万件标本，涵盖多个医学传统。区分实物总数、分库条数和可见图像数。 |
| [KampoDB](https://wakanmoview.inm.u-toyama.ac.jp/kampo/) | KampoDB 列出 298 首汉方、180 种生药和 3,002 个天然化合物。查询关联时应区分已有文献记录与计算预测。CC BY-SA 4.0 仅适用于该库原创数据。 |
| [中医证候本体与疾病–证候–方剂关联平台](https://pmc.ncbi.nlm.nih.gov/articles/PMC10989962/) | SoFDA 按证候组织疾病与方剂资料。论文报告收录 319 个证候、8,045 种疾病和 1,359 首方剂，适合查术语的对应范围。论文介绍了公开查询和分析结果导出。原站本轮未返回可读结果，导出范围仍需核实。 研究所介绍了 2,650 对证候与症状、1,600 对证候与方剂的关系。未验证在线导出。 |

## 不同机构怎样教传统医学

| 来源 | 读者可以核对什么 |
| --- | --- |
| [武库川女子大学 2026 年汉方治疗学课程大纲](https://www.mukogawa-u.ac.jp/~kyoumuka/syllabus/2026/html/111010890.html) | 这门一学分的日语课采用点播教学。15 次课从基础理论和辨证入手，逐步转入分系统的案例和药师考试题。 公开内容是课纲。观看课程、选课和学分须另查校方条件。 |
| [如何给韩医临床技能考试设计评分表](https://doi.org/10.3352/jeehp.2026.23.10) | 研究者为针刺、推拿等操作试做了四个考核模块，再通过访谈找出评分标准和考场布置里的问题。 适合设计操作考题。正式考试还要核对不同考官打分是否一致。 |
| [日本药学实践课怎样安排汉方药房见习](https://doi.org/10.1016/j.ajpe.2025.101888) | 文章介绍跨国药学实践课程，把城市汉方药房跟诊观察和乡村居家照护见习安排在同一个项目中。 可参考课程活动的安排。开课资格、名额和本年度时间请另查校方信息。 |
| [日本牙科教学怎样引入汉方药](https://doi.org/10.1016/j.jdsr.2018.03.004) | 综述从日本牙科教育和口腔用药的背景出发，梳理汉方知识怎样进入课程与专业资料。 把文中引用的课程草案与后来正式采用的版本分开。 |
| [日本汉方怎样进入常规医疗服务](https://doi.org/10.1089/jicm.2022.0643) | 叙述性综述从人口老龄化、医师培养和药房服务几个角度，介绍日本汉方与现代医疗的衔接。 制度描述有时间和地区边界，比较其他国家时要先核对职业分工。 |

## 谁接受了调查，谁接受了评估

| 来源 | 读者可以核对什么 |
| --- | --- |
| [韩国研究者准备怎样测试火病管理应用](https://doi.org/10.3831/kpi.2026.29.1.118) | 这项研究方案计划让 30 人在原有照护基础上使用手机应用四周，记录日记、呼吸练习和使用体验。 论文写的是单组试验计划，不能把计划人数当成完成人数。 |
| [韩医师知道怎样报告药物不良事件吗](https://doi.org/10.3390/healthcare13131620) | 1,021 名韩医师完成问卷，只有约 5% 表示自己曾提交不良事件报告。研究还调查了报告流程中的困难。 5% 的分母是问卷参与者。要计算不良事件发生率，还需要用药人数和观察期限。 |
| [韩国诊所怎样使用舍岩针法](https://doi.org/10.1016/j.joim.2024.07.005) | 作者分析了 572 份回复，了解舍岩针法在诊所的使用情境和常见搭配。 问卷记录从业者的做法和看法。查患者结局需要另一组数据。 |
| [韩医研究常用哪些现代检查设备](https://doi.org/10.1155/2018/3987019) | 综述检索了 2012 至 2016 年发表的研究，按设备种类整理诊断与评价方法，包括磁共振和 X 线检查。 计数单位为论文，不能换算为诊所设备覆盖率。 |
| [韩国公众使用韩医服务的习惯怎样变化](https://doi.org/10.1186/1472-6882-14-436) | 研究用不同时期的调查比较公众对韩医的态度、就诊频次和就诊目的。 比较比例时先看抽样地区、受访者构成和回忆期限。 |
| [同时持有两类执照的韩国医生怎样安排诊疗](https://doi.org/10.1155/2013/183643) | 问卷调查了解双执照医生怎样在诊断、患者沟通和治疗环节选择不同的医学方法。 这是特定执业群体的自述。比较结果时保留执照条件和招募范围。 |

## 专利覆盖的是哪一步

| 来源 | 读者可以核对什么 |
| --- | --- |
| [怎样合并复方与单方里的同一种药材](https://patents.google.com/patent/TWM617562U/en) · TWM617562U | 台湾地区的实用新型把方剂组成和原始用量保存在资料库中，输入多张方剂后，可以按药材对照重复项。 申请号 TW109212034U。与同日申请的系统方法对照时，分别看装置和处理步骤。 同族编号 79602828 |
| [日本生药筛选装置与程序](https://patents.google.com/patent/JP2021096687A/en) · JP2021096687A | 日本申请把生药选择写成装置和程序。公开文本与授权文本可按同一个申请号核对。 从 JP2021096687A 查到 JP7418795B2。先看筛选对象是单味生药还是整张处方，再选比较方法。 同族编号 76431441 [JP7418795B2](https://patents.google.com/patent/JP7418795B2/ja) |
| [韩药处方怎样传递到下一个环节](https://patents.google.com/patent/KR20030013694A/en) · KR20030013694A | 这份韩国早期申请记录了韩药处方的传递流程，可用于追溯处方信息怎样从开方端进入后续环节。 申请于 2001 年，2003 年公开。传递已有处方与预测处方需要分开看。 同族编号 27718424 |
| [按已有处方自动调配韩药](https://patents.google.com/patent/KR20110107918A/en) · KR20110107918A | 这份申请从已经开出的方剂出发，说明如何用设备完成后续调配。 读流程图时标出机器从哪一步接收处方。调配设备的性能要和处方推荐算法分开评价。 同族编号 45218024 |
| [中药配方的总量检查与信息传递](https://patents.google.com/patent/CN119905209A/zh) · CN119905209A | 系统管理用户及配方信息，在传递前对处方总量等项目做检查。 需对照说明书分清检查规则和通信流程。该方案的设计说明不能代替外部验证。 同族编号 95465966 |
| [一张处方里多张复方的组成怎样核对](https://patents.google.com/patent/CN114187993A/zh) · CN114187993A | 申请描述如何通过数据库展开复方和单方的组成，再用服务器处理同一处方中的多项输入。 申请号和所列同族与台湾地区近似记录不同。申请方沿用检索页原始标注，中文法定名称需再查登记簿。 同族编号 80600758 |
| [中医智能处方系统如何合并复方和单味药](https://patents.google.com/patent/TW202211249A/en) | 系统把复方还原为组成药材，把重复出现的单味药合并统计，便于核对原料量。 |

2026 年 12 月 28 日核对。专利法律状态需查主管机构，历史指导记录不能推断当年招生名额。

# English

## Tracing a formula to source texts, data and research teams

[Scoring guide](2026-12-28-prescription-ranking.md#english) · [TCMLM](https://tcmlm.cn/en/)

Check the book, edition and ingredients before merging namesakes. Keep preparation details even when names match. A formula in a catalogue, a case in a study and a graph edge are different units.

Five data.go.kr descriptions revised on 10 December 2026 require an access key. Development approval is automatic and production access requires review. Check the time window for the listed development quota of 10,000 when applying. This guide uses documentation only.

## Tracing formulas, materials and provenance

| Source | What to check |
| --- | --- |
| [KIOM prescription lookup API](https://www.data.go.kr/data/15179472/openapi.do) · 15179472 | Search a Korean or Hanja name and use a prescription code to retrieve ingredients and source texts. Compare source texts before merging namesakes. Page counts describe a query result. `getPrescriptionList` · `getPrescriptionInfo` The portal lists free use with no stated scope restriction. Check third-party content separately. |
| [KIOM multilingual medicinal material API](https://www.data.go.kr/data/15179466/openapi.do) · 15179466 | A record can list Korean, Hanja, Latin and English names, parts used, classifications and images. Match species and the part used. Check image terms separately. The portal lists free use with no stated scope restriction. Check third-party content separately. |
| [KIOM compounds, targets and diseases API](https://www.data.go.kr/data/15179482/openapi.do) · 15179482 | Follow three queries from a medicinal material to compounds, targets and diseases. The records include identifiers such as PubChem CID and source information. Record evidence for each step. A joined path supports hypothesis generation. `getHerbCompoundList` · `getCompoundTargetList` · `getTargetDiseaseList` The portal lists free use with no stated scope restriction. Check third-party content separately. |
| [KIOM bibliographic and abstract API](https://www.data.go.kr/data/15179486/openapi.do) · 15179486 | Retrieve English records on acupuncture and herbal research. Follow a PMC identifier to check versions and article licences. Keep PMID, PMCID and DOI distinct. Check article permissions at the source. `getPaperList` · `getPaperInfo` The portal lists free use with no stated scope restriction. Check third-party content separately. |
| [KIOM historical texts, translations and QA API](https://www.data.go.kr/data/15179584/openapi.do) · 15179584 | The service separates Classical Chinese and Korean translations, summaries, and question–answer pairs for historical works. Split by book and chapter first. Check whether translations and questions share passages. `getCltrTrslInfo` · `getCltrSmryInfo` · `getQAOldDcmnt` The portal lists free use with no stated scope restriction. Check third-party content separately. |

## From textbooks to graph ranking

| Source | What to check |
| --- | --- |
| [Traditional Korean Medicine Diagnosis System Based on Basic Ontology](https://kci.go.kr/kciportal/landing/article.kci?arti_id=ART001502587) | The prototype takes symptoms, tongue signs and pulse features as input. Ontology reasoning and similarity measures generate candidates. Document whether inputs are coded observations or raw images. The tasks require different recognition steps. |
| [Construction of Prescription Support System Based on Korean Medicine Ontology](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002617152) | The team converted an OWL ontology drawn from textbooks into relational tables for symptom-based lookup and exchange with other software. Check which relationships survive the conversion. Search functionality and retrieval quality need separate tests. |
| [Status Analysis of Medicinal Materials Constituting Prescriptions in Internal Medicine Textbooks of Korean Medicine University](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002769681) | The author reconciled variant character codes and synonyms and separated preparation methods from ingredient names before counting use across five textbooks. Keep preparation details when matching synonymous names. Counts describe the textbooks sampled. |
| [Construction of Korean Medicine Knowledge Graph and Development of Prescription Recommendation System based on RippleNet](https://www.jkom.org/journal/view.php?doi=10.13048/jkm.25017) | The team built a graph of 16,977 nodes and 142,924 edges from TM-MC and ranked formulas along multiple paths. The study reports 2,101 positives, 3,413 negatives and a best AUC of 0.919. Check how negatives were defined before interpreting the score. |
| [Sang-Kyun Kim](https://kiom.re.kr/organization/department/0635?d=D00072&mid=a10604020502) | Sang-Kyun Kim studies how to represent Korean medicine knowledge for computation. Four papers trace a path from ontology design and terminology work to RippleNet ranking. The institute lists a thesis on representing temporal knowledge with TL-OWL. Compare the staff record and paper bylines separately. [Publication list](https://kiom.re.kr/organizationEng/department/0635?d=D00085&mid=a20103020302) |
| [Anna Kim](https://kiom.re.kr/organization/department/1300?d=D00085&mid=a10604020302) | Anna Kim works on information standards and knowledge representation. Her publications include TM-MC, ontology-based prescription support and RippleNet. Her listed thesis explores herb networks in formulas for allergic conditions. The staff role does not establish admissions availability. [Publication list](https://kiom.re.kr/organizationEng/department/1300?d=D00085&mid=a20103020302) |
| [TM-MC](https://tm-mc.kr) | TM-MC 2.0 covers materials in Korean, Chinese and Japanese pharmacopoeias. The 15 June 2026 listing separates material, compound, protein, disease and prescription tables. |

## From journal bylines to supervision records

| Source | What to check |
| --- | --- |
| [Research on the Experience of Famous Doctors’s Prescription and Mechanism of Action of Traditional Chinese Medicine Based on Biological Network](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=277798) | The dissertation links clinical features to biological networks, describes how FordNet selects formulas and examines mechanisms for an example formula. Supervised by Shao Li in Automation at Tsinghua and defended on 19 May 2022. Check data overlap with the journal paper. |
| [Research on an Intelligent Prescription Recommendation System for Spleen and Stomach Diseases Integrating Multimodal and Multilevel Information](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=302028) | The study combines image features with text, pulse labels and a herb network for multilabel recommendation in a digestive disease setting. Supervised by Shao Li at Tsinghua and defended on 7 May 2025. Read the labels and test set before comparing its reported macro AUC of 0.89. |
| [Shao Li](https://www.tcm-x.tsinghua.edu.cn/info/1512/2662.htm) | Professor and doctoral supervisor directing the Institute for TCM-X at Tsinghua. His work spans drug target prediction, herb combinations and the GastroTCM consultation model. See the institute for current admissions. The group uses bioinformatics and AI to study links between formulas and diseases in biological networks. Compare the network pharmacology papers with the diagnostic record matching patent. Tsinghua lists Shao Li as supervisor of Wuai Zhou’s doctoral work on FordNet in 2022 and Guangyu Gong’s master’s research on multimodal recommendation in 2025. |
| [Kuo Yang](https://faculty.bjtu.edu.cn/9815/) | Assistant research fellow at Beijing Jiaotong University working on prescription recommendation, target prediction and TCM knowledge representation. The university lists master’s programmes and joint doctoral supervision. Confirm openings in the current catalogue. The Beijing Jiaotong profile lists a Tsinghua postdoctoral appointment with Shao Li from January 2020 to January 2022. Tsinghua also reports shared first authorship with Wuai Zhou. |
| [FordNet combines clinical descriptions and molecular information](https://doi.org/10.1016/j.phrs.2021.105752) | FordNet combines diagnostic descriptions and molecular information to recommend formulas. The study uses over 20,000 records from the practice of Li Jiren. Check this source population when interpreting matching scores. |
| [一种基于深度神经网络的融合表型和分子信息的中药处方人工智能评价方法](https://patents.google.com/patent/CN115376658B/zh) | The method encodes diagnostic descriptions and drug features, then combines them to assess prescriptions. The application number follows the grant record. |
| [Semantic matching between observations and herbal records](https://patents.google.com/patent/CN110929511B/zh) | The method extracts symptoms, signs and syndrome mentions to retrieve related herbal records by meaning. |

## Texts, specimens and analytical records

| Source | What to check |
| --- | --- |
| [Toyama Japanese translation of Zhenglei Bencao](https://ethmed.toyama-wakan.net/honzou) | Toyama describes a 31-volume work with about 1,700 entries. Its Japanese translation supports research on historical changes in drug names. These counts describe the original work. Check translation coverage after signing in and cite the volume and edition. Permission is required for museum images. Translation rights require a separate check. |
| [Toyama Wakan Wiki and Honzo Tsugan](https://www.inm.u-toyama.ac.jp/wiki/) | The portal links reviews, isolated compounds, LC–MS results from research samples and scans of the Edo-period Honzo Tsugan. Record the book edition separately from sample identifiers and analytical conditions. Check terms for each scan, linked repository and analytical record. |
| [Kumamoto botanical directory of Kampo plants](https://www.pharm.kumamoto-u.ac.jp/yakusodb/cat1/) | The Kampo list leads to species pages with Japanese names, scientific names, families and photographs. The Pinellia entry includes audio. Use the directory to check botanical names. For image recognition verify permissions and specimen provenance. Bulk reuse of images or audio has not been verified. |
| [ETHMEDmmm](https://ethmed.toyama-wakan.net/) | Toyama lists 461 kinds and 8,942 specimens in the Japanese and Chinese collection. Museum permission is required for image reuse and changes of purpose. The museum describes about 30,000 specimens across traditions. Distinguish collection size, catalogue records and visible images. |
| [KampoDB](https://wakanmoview.inm.u-toyama.ac.jp/kampo/) | KampoDB lists 298 formulas, 180 crude drugs and 3,002 compounds. Separate published observations from predictions. CC BY-SA 4.0 covers original data only. |
| [SoFDA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10989962/) | SoFDA organises disease and formula records by pattern. The paper reports 319 patterns, 8,045 diseases and 1,359 formulas. The article describes queries and result exports. A live export could not be verified during this check. The institute describes 2,650 syndrome–symptom and 1,600 syndrome–formula pairs. Live export remains unverified. |

## Comparing educational settings

| Source | What to check |
| --- | --- |
| [Mukogawa Women’s University Kampo therapeutics syllabus, 2026](https://www.mukogawa-u.ac.jp/~kyoumuka/syllabus/2026/html/111010890.html) | The one-credit Japanese course has 15 on-demand sessions. It moves from pattern recognition to cases organised by body system and pharmacy examination questions. The syllabus is public. Check enrolment, video access and credit rules separately. |
| [Developing clinical skills assessment modules for traditional, complementary, and integrative medicine in Korea: a participatory action research study](https://doi.org/10.3352/jeehp.2026.23.10) | Researchers piloted four clinical skills modules including acupuncture and Chuna, using interviews to identify problems with scoring and the physical setting. The pilot informs task design. Agreement between examiners needs separate testing. |
| [Cross-Cultural Exchange in Pharmacy Practice: An International APPE Experience in Japan](https://doi.org/10.1016/j.ajpe.2025.101888) | An international pharmacy placement combines observation at an urban Kampo pharmacy with exposure to rural home care in Japan. Use the report to compare placements. Check current dates and eligibility with the teaching institution. |
| [Introduction to Kampo medicine for dental treatment - Oral pharmacotherapy that utilizes the advantages of Western and Kampo medicines](https://doi.org/10.1016/j.jdsr.2018.03.004) | The review traces how Kampo entered dental education and professional references in Japan. Separate draft curricula cited by the authors from the editions subsequently adopted. |
| [The Integration of Traditional Medicine with Conventional Biomedicine: A Narrative Review of the Japanese Perspective](https://doi.org/10.1089/jicm.2022.0643) | A narrative review examines how Kampo fits into Japanese healthcare, with attention to ageing, professional training and pharmacy services. Compare professional roles and time periods before generalising across health systems. |

## Survey populations and study designs

| Source | What to check |
| --- | --- |
| [User Experience and Clinical Utility of a Smartphone-Based Application for Hwa-Byung Treatment: a protocol for a single-arm prospective pilot study](https://doi.org/10.3831/kpi.2026.29.1.118) | A protocol plans four weeks of app use alongside usual care for 30 participants, combining journaling, breathing exercises and user feedback. This is a single-arm protocol. Planned enrolment is distinct from completed follow-up. |
| [The Knowledge, Attitudes, and Experiences of Traditional Korean Medicine Doctors in the Spontaneous Reporting of Adverse Drug Events: A Cross-Sectional Survey](https://doi.org/10.3390/healthcare13131620) | Among 1,021 Korean medicine doctors surveyed, about 5% said they had filed an adverse event report. The study examined reporting barriers. The denominator is survey respondents. Event rates require exposure counts and observation time. |
| [A survey on the real-world clinical utilization of a traditional acupuncture in Republic of Korea: Sa-am acupuncture](https://doi.org/10.1016/j.joim.2024.07.005) | The authors analysed 572 responses about how clinics use Sa-am acupuncture and which techniques commonly accompany it. The questionnaire captures practitioners’ reports. Patient outcomes require separate data. |
| [The Utilization of Medical Devices by Traditional Korean Medicine Doctors Investigated through Traditional Korean Medicine Clinical Studies](https://doi.org/10.1155/2018/3987019) | This review groups devices such as MRI and X-ray by their roles in Korean medicine studies published from 2012 to 2016. Counts refer to papers. Clinic-level availability requires a facility survey. |
| [Changes in attitudes toward and patterns in traditional Korean medicine among the general population in South Korea: a comparison between 2008 and 2011](https://doi.org/10.1186/1472-6882-14-436) | Surveys from different periods were compared to track attitudes, visit frequency and reasons for seeking Korean medicine care. Check sampling, respondent mix and recall periods before comparing percentages. |
| [Medical practices and attitudes of dual-licensed medical doctors in Korea](https://doi.org/10.1155/2013/183643) | A questionnaire examined how dual-licensed physicians in Korea chose approaches to diagnosis, communication and treatment. Retain licence criteria and recruitment scope when comparing this specialised group with other clinicians. |

## Patent records by task

| Source | What to check |
| --- | --- |
| [Combining repeated ingredients across formulas and single herbs](https://patents.google.com/patent/TWM617562U/en) · TWM617562U | A utility model describes storing formula composition and original amounts so that overlapping ingredients can be traced across inputs. Record TW109212034U separately from the same-day filing on the system and method. Family 79602828 |
| [A Japanese device and program for selecting crude drugs](https://patents.google.com/patent/JP2021096687A/en) · JP2021096687A | The Japanese filing describes a selection device and its program. The application and grant can be matched by their application number. Follow JP2021096687A to JP7418795B2. Check whether the selection unit is an ingredient or a complete formula before comparing methods. Family 76431441 [JP7418795B2](https://patents.google.com/patent/JP7418795B2/ja) |
| [Transmitting a Korean herbal prescription](https://patents.google.com/patent/KR20030013694A/en) · KR20030013694A | This early Korean application documents a process for transmitting herbal prescriptions from one stage to the next. Filed in 2001 and published in 2003. Routing an existing prescription is distinct from predicting one. Family 27718424 |
| [Automated preparation from an existing herbal prescription](https://patents.google.com/patent/KR20110107918A/en) · KR20110107918A | The application takes an existing prescription as input and describes automated preparation downstream. Mark where the machine receives the order. Evaluate preparation separately from the algorithm that selected a formula. Family 45218024 |
| [Formula quantity checks and information transfer](https://patents.google.com/patent/CN119905209A/zh) · CN119905209A | The filing describes managing user and formula records and checking quantities before passing information on. Separate checking rules from the communication workflow. Review independent validation before judging performance. Family 95465966 |
| [Reconciling overlapping ingredients in a prescription](https://patents.google.com/patent/CN114187993A/zh) · CN114187993A | A database represents the components of compound and single preparations. A server then processes multiple entries on an order. The application and indexed family differ from the related Taiwan filings. The applicant labels follow the index. Confirm official Chinese names in the register. Family 80600758 |
| [Combining formula and single-herb records in an intelligent prescription system](https://patents.google.com/patent/TW202211249A/en) | The system expands formulas into ingredients and aggregates repeated herbs to review total raw material amounts. |

Checked 28 December 2026. Confirm legal status with the relevant register and current admissions with the institution.
