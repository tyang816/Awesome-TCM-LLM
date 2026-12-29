# 中西药联用研究，系统提醒能说明什么？

[English](#english) · [上一篇，针灸教学](2026-12-29-acupuncture-training.md) · [主站](https://tcmlm.cn/)

一篇论文报告 256 名患者的 891 张处方触发提醒。另一篇学位论文追踪 5,425 名患者的 27,611 次提示未采纳记录。两个研究的时间和计数单位不同。计算发生率还需要完整的用药人群和观察时间。

从 MedChatZH 开始  ·  [MedChatZH](https://github.com/tyang816/MedChatZH) · [Hugging Face](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) · [镜像](https://huggingface.co/datasets/Awwsomes/MedChatZH/tree/24697b92a73c9fc18c5458dcbdd944ea3b06ba72)

核对两个目录中的训练、验证和混合文件。两个大文件的 SHA-256 相同，验证文件的 Git 对象编号也一致。项目说明与平台标签有差异，复用前请核对作者声明。
问诊记录可用于研究多轮提问，不能据此判定药物间的因果关系。作者声明限非商业研究使用。

## 先看两项统计各自数了什么

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [中西药联用提示系统在医院如何运行](https://doi.org/10.2147/tcrm.s78124) | 2011 至 2013 年，系统在 256 名患者的 891 张中药处方中标出了潜在联用问题。研究还追踪了部分患者的检验结果。 处方数和患者数要分开读。同一患者可以有多次提示，触发规则也不能确认已经发生损害。 |
| [林圣兴的中西药联用提示系统研究](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi/login?o=dnclcdr&s=id%3D%22114CMCH0050009%22.&searchmode=basic) | 林圣兴的博士论文追踪 2011 至 2025 年的医院处方提示。在 5,425 人的记录中有 27,611 次提示未被采纳，论文还讨论药师复核流程。 学位库列出林昭庚、谢庆良、林香汶三位导师。未采纳提示的次数不等于不良事件数，须与早期论文的处方数分开。 |
| [中西药联用警示系统项目 CCMP96-RD-020](https://dhi.cmu.edu.tw/ccmp/ccmp1.php?GrantNumber=CCMP96-RD-020) | 项目登记列出医院如何建设中西药联用提示机制，记录林圣兴、谢庆良等参与者。 以计划编号追溯早期开发人员，再对照后续医院研究报告的处方和人员范围。 |
| [中西药交互作用资讯网](https://dhi.cmu.edu.tw/info/) | 校方介绍了从 2004 年起整理中西药联用文献的历程，记录 2008 年和 2011 年的扩充及专业人员参与的讨论。 年份对应项目沿革，当前记录数和可下载范围需另查。 |
| [中西药联用咨询网站上线公告](https://www.mohw.gov.tw/cp-2704-43040-1.html) | 2018 年的公告说明咨询网站怎样整理中西药联用资料，并提供传统用药禁忌的查询入口。 公告对应网站启用时的收录范围。它与大学维护的资料站分别建档。 |

## 谁做了这项研究

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [林圣兴](https://cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=D3900) | 林圣兴在中国医药大学附设医院从事儿童神经科诊疗，接受过中医学与中西医结合训练，也参与中西药联用提示系统研发。 学位库列出 2026 年博士论文与三位导师。还可以对照 2007 年项目记录和 2015 年论文，看提醒系统怎样进入处方流程。 |
| [谢庆良](https://cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=D7196) | 谢庆良获日本九州大学博士学位，曾在中国医药大学中西医结合及针灸相关研究所任职。院方列出中医神经科等专长。 医院项目和 2015 年论文列有谢庆良。林圣兴的博士论文另有独立的导师登记。 |
| [林香汶](https://webap.cmu.edu.tw/TchEportfolio/index_3/hsiangwl) | 林香汶在中国医药大学药学系任教，获伊利诺伊大学芝加哥分校药事管理博士学位，研究药物流行病学、药物经济和卫生服务。 校方的论文目录可用来核对联用研究署名。博士论文库另列她为林圣兴的导师之一。 |
| [蔡馨慧](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?extralimit=asc%3D%22%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8%22&extralimitunit=%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8&o=dnclcdr&s=id%3D%22101CMCH5551015%22.&searchmode=basic) | 蔡馨慧的博士论文利用医保资料研究中药与高风险西药同时使用的情况，相关期刊研究也整理了抗凝和抗血小板药物的文献。 机构对应学位取得时的学校。论文记录可以核对指导教师，现任单位及招生情况待查。 |
| [蔡邱辚](https://www.cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=M5744) | 附设医院列蔡邱轔为中药科副主任，专长涉及中药鉴别和药房智能化。其研究涉及处方提示和医保处方分析。 用院方论文清单区分蔡邱轔与蔡馨慧。两人在 2025 年的心血管用药研究中分别署名。 |
| [涂庆业](https://www.cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=M3912) | 涂庆业在附设医院从事中药调剂和药物信息服务，参与中西药联用提示系统的临床研究。 院方论文目录和 2015 年期刊记录可交叉核对中英文署名。 |
| [王经笃](https://csie.asia.edu.tw/en/associate_professors_2) | 王经笃任教于亚洲大学资讯工程系，个人作品目录和学位库均可查到中西药交互作用知识管理系统的研究。 赖建龙 2009 年硕士论文将王经笃列为三位指导教师之一。该记录只确认当年的指导关系。 |
| [林昭庚](https://webap.cmu.edu.tw/TchEportfolio/index_1/jglin) | 校方履历列有针刺穴位深度研究、针灸教学著作及针灸研究中心经历。虚拟现实针灸系统的发明人名单中也有林昭庚。 2026 年林圣兴的博士论文列林昭庚为导师之一。另有 2025 年心血管用药研究的共同署名。 |
| [蔡馨慧的高风险西药与中药联用研究](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?extralimit=asc%3D%22%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8%22&extralimitunit=%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8&o=dnclcdr&s=id%3D%22101CMCH5551015%22.&searchmode=basic) | 蔡馨慧分析 2005 至 2009 年医保记录，按用药时间和药品类别考察高风险西药与中药的处方重叠。 药学博士论文列吴介信为导师。另有林香汶共同署名的期刊论文，合著与指导关系分别核对。 |
| [中医门诊怎样追踪华法林与中药联用](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi/login?o=dnclcdr&s=id%3D%22100CGU05396032%22.&searchmode=basic) | 郭永德的硕士论文以门诊为场景，研究如何识别华法林与中药同时使用的记录并进行复核。 学位库列张禾坤为导师。先导研究的资料范围和随访条件需要单独核实。 |
| [用数据挖掘组织中西药联用知识](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?o=dnclcdr&s=id%3D%22097THMU8112002%22.&searchmode=basic) | 赖建龙的生物信息学硕士论文研究怎样把中西药联用资料整理为可检索的知识管理系统。 学位库列三名导师。林聖興在该记录的英文拼写为 Sheng-Sing Lin，与另一所学校的同名研究者尚待核实。 |

## 查原始报告系统和方法指南

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [世界卫生组织草药安全监测指南](https://www.who.int/publications/i/item/9241592214) | 这份 2004 年指南讨论怎样在药物警戒系统中记录草药产品、收集报告并开展调查。 书目列 82 页。查阅报告内容和产品识别方法时要留意年份，并另核现行规定。 ISBN 9241592214. |
| [世界卫生组织草药联用研究技术报告](https://www.who.int/publications/i/item/9789240019140) | 报告梳理研究草药与其他药物联用时的技术问题，适合查阅证据评价和信息收集方法。 电子版和印刷版的书号不同。引用时请按实际阅读版本核对书号与页码。 ISBN 9789240019140. |
| [日本 JADER 不良事件报告库的字段与使用说明](https://www.pmda.go.jp/safety/info-services/drugs/adr-info/suspected-adr/0005.html) | 从官方说明可以核对报告、药品和事件等表之间的关系。分析汉方制剂前，要先确定每一步按什么编号去重。 查阅年份为 2026 年。请按 PMDA 的条件使用资料，不能直接从报告量推算发生率。 |
| [openFDA 用药事件查询接口](https://open.fda.gov/apis/drug/event/) | 接口说明给出报告字段和查询方式。检索草药记录时，需要保留产品原名、报告编号及版本信息。 检索时记下接口、时间范围和数据版本。FDA 的系统名称有调整，早期研究常称 FAERS。 |
| [VigiAccess 网页与接口的查询范围](https://who-umc.org/vigibase-data-access/vigiaccess-api/) | 乌普萨拉监测中心解释了公开网页与接口在药物和事件组合查询上的差别，也说明了服务的申请方式。 公开查询结果为汇总信息。接口须另行申请，不能据此认定获得逐例报告的访问权。 |

## 代码、分类器与数据能否复用

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [草药联用信号筛查代码与分类模型](https://doi.org/10.5281/zenodo.21249900) | 发布包包含分析代码、训练好的酶与转运蛋白抑制分类器，以及美国不良事件报告系统的分析结果。 v1.0.1 列出一个压缩包。分类器判断的是分子机制相关特征，临床结果仍需独立证据。 存档标注 MIT，上游资料另核许可。 |
| [比较美日两套报告库的草药心律失常信号](https://doi.org/10.5281/zenodo.24720370) | 存档提供 R 代码和汇总结果，用于比较美国和日本报告库中与草药相关的心律失常报告。 先核对两库的药品名称、事件编码和时间范围。发布包不含逐例报告。 存档标注 CC BY 4.0，上游资料另核许可。 |
| [泰国 DHFI-C 药物、草药与食物关系查询工具](https://doi.org/10.5281/zenodo.20795205) | 朱拉隆功大学团队利用本体和知识图谱，把药物、草药、食物与健康状况放在一起检索。 题名标明 1.0.0，压缩包名称另带 v2。复现时应记录具体 DOI 和文件名，另核实所用知识库的授权。 存档标注 Apache-2.0，上游资料另核许可。 |
| [越南团队的草药配伍研究证据图谱](https://doi.org/10.5281/zenodo.25236329) | 研究团队筛查 2,284 条题录，纳入 1,679 条，并对其中 387 条进行摘要编码。存档提供筛选记录、编码说明和分析代码。 研究对象是草药之间的相互作用。做中西药联用检索时，可借鉴筛选步骤，需重新定义纳入条件。 存档标注 CC BY 4.0，上游资料另核许可。 |
| [HerbAlly 英法双语植物资料与联用记录](https://doi.org/10.5281/zenodo.25345309) | 3.16.0 版列出 3,103 篇植物专论，其中 3,071 篇已核对英法双语来源。另有 655 对联用资料，涉及 183 种药品或类别。 覆盖多种植物。与中药目录对照时，需逐一核对物种、药用部位、制剂和原始引文。 存档标注 CC BY 4.0，上游资料另核许可。 |
| [日本汉方与其他用药的共同报告分析](https://doi.org/10.5281/zenodo.25513132) | 这套研究资料追踪日本汉方制剂与其他用药共同出现的报告。登记页列出代码、词表和结果表，文件受限。同一项目的版本按 DOI 区分。 此版编号 25513132，与 25521494 同属系列 25218755。统计独立研究时按项目去重。 |
| [日本汉方与常规药物共同报告的分析资料](https://doi.org/10.5281/zenodo.25521494) | 研究列出 1,800 个成分层面组合和 2,448 个方剂层面组合。这是同一日本汉方报告项目的后续存档，文件受限。 存档号 25521494 与 25513132 共用一个系列 DOI。两层数据的统计单位不同，不宜相加或换算发生率。 |

## 检索文献、识别重叠处方与联用组合

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [自动检索草药与药物相互作用文献](https://pubmed.ncbi.nlm.nih.gov/27570662/) | 作者将检索条件分层组合，让使用者输入药名后直接筛选 PubMed 论文。初步测试的灵敏度为 92%，精确率为 93%。 这两个指标评价能否找到相关论文。判断某种药物组合的风险，还要读原始研究。 |
| [草药及膳食补充剂与药物联用的证据综述](https://doi.org/10.1111/j.1742-1241.2012.03008.x) · [评论](https://doi.org/10.1111/ijcp.12007) | 研究从 85 篇原始文献、6 本书及 2 个网站整理出 1,491 对联用记录，涉及 213 种草药或补充剂和 509 种药物。 收录范围包括营养补充剂。按中药统计时应重新筛选，另可查看同期评论。 |
| [把复方拆成单味药后怎样查联用线索](https://doi.org/10.1016/j.cmpb.2015.09.006) | 研究先把中药复方还原为单味药，再逐项检索与西药联用的资料，最后把命中结果映射回复方处方。 核对处方组成、剂量及提取方式，单味药的研究能否用于整张复方还需另行论证。 |
| [怎样把草药联用论文整理成风险等级](https://doi.org/10.1007/s00228-019-02700-6) | 研究团队从 882 篇检索结果中选出 154 项研究，整理 529 组数据，结合专家意见设计算法并分级展示。 先查看每级依据的研究设计。同一项研究可能贡献多组数据，不能把它们当作独立试验。 |
| [从医保处方识别含甘草制剂与糖皮质激素的重叠使用](https://doi.org/10.1089/acm.2009.0267) | 研究利用台湾地区 1997 至 2003 年的医保资料，查找中西医师分别开具、处方日期存在重叠的记录。 开药日期可以帮助估算可能的同时使用，实际服药时间和剂量还需要其他记录。 |
| [用关联规则整理儿童肿瘤研究中的中药使用模式](https://doi.org/10.1016/j.joim.2022.06.003) | 研究汇总 54 项临床研究，结合关联规则分析常见用药组合，并区分随机试验和观察性研究。 分析的是文献中共同出现的用药模式。要了解效果仍应回到各项研究的分组和终点。 |
| [心血管疾病患者的中药处方与潜在联用研究](https://doi.org/10.1186/s12906-025-04945-4) | 在 191,025 名新诊断患者中，39,341 人有中药处方。研究还按既往中药使用情况匹配人群并比较处方模式。 核对匹配前后的样本量，以及既往使用与新开处方的时间界限。 |
| [高风险西药与中药的处方重叠如何统计](https://doi.org/10.1007/s00228-012-1359-6) | 研究筛出 70,698 名符合条件的用药者，其中 13.2% 符合研究的中西药同时使用定义。另按既往用药记录识别新发生的联用。 比较研究时先核对回溯时长和排除条件，避免混用全部联用者与新增联用者的比例。 |
| [抗凝药或抗血小板药与单味中药联用的文献核查](https://doi.org/10.1371/journal.pone.0064255) | 研究综合教材、网站和中英文论文，找到涉及 90 味中药的 306 条相互作用记录，其中 194 条可进一步核对机制和严重程度。 查看证据来自何种研究，再比较不同资料库的分级方法。复方组成和剂量需单独核对。 |

## 怎样筛查和评估信号

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [中药注射剂不良反应自动预警系统](https://doi.org/10.4268/cjcmm20121805) | 系统整合多种信号挖掘算法，从不良反应报告中筛出需要专家查看的组合，并自动生成分析结果。 对照算法时应核对报告来源、重复报告处理和预警阈值，摘要未给出可独立复现的全部参数。 |
| [医院怎样筛查和复核用药事件](https://doi.org/10.1007/s43441-019-00027-z) | 医院把自动筛查、辅助评估、风险特征分析、报告生成和术语词典分成五个模块，记录从触发提醒到提交报告的流程。 可以借鉴它怎样安排人工核查。研究覆盖一般用药事件，不能据此评价某个中药模型。 |
| [含三七成分的中药注射剂不良反应预测](https://doi.org/10.1136/bmjopen-2022-061457) | 五家医疗机构共纳入 530 名患者。研究比较了 1,080 个候选模型，表现最好的模型在文中报告的曲线下面积为 0.9141。 比较大量候选模型后，应另查选模与测试是否分离，以及在其他医院的验证结果。 |
| [黄芪注射液的 441 份不良反应报告](https://doi.org/10.3389/fphar.2026.2007496) | 研究整理黄芪注射液相关报告，比较年龄、发生时间和严重程度。441 份报告中有 89 份被归为严重报告。 分母是收到的报告。若要计算使用者中的发生率，还需同期全部用药人数。 |
| [镇江地区用药事件报告如何筛选风险信号](https://doi.org/10.1080/14740338.2023.2288143) | 研究分析 2012 至 2022 年镇江报告系统的 41,473 起用药事件，筛出 12 个信号，再逐项评估。 研究覆盖多类药品。用于中药研究时，先按产品和给药途径核实具体子集。 |
| [从自发报告中识别心元胶囊相关信号](https://doi.org/10.19540/j.cnki.cjcmm.20200221.501) | 作者用贝叶斯置信传播神经网络筛查心元胶囊的报告，列出需要复核的事件组合，并讨论何首乌相关背景。 分析单元是成药与事件的组合，不能直接把成药报告归因于其中一味药。 |
| [中国中药安全监测与风险管理的早期实践](https://doi.org/10.1016/j.jep.2012.01.058) | 这篇 2012 年的文章回顾当时的报告体系和监管处置，讨论如何从中药制剂的报告中提取风险线索。 文中比例对应当时收到的报告。查现行制度时需另找最新规范。 |
| [沙特如何评估草药与药物的潜在相互作用](https://doi.org/10.1007/s40801-023-00388-w) · [题名更正](https://doi.org/10.1007/s40801-023-00409-8) | 研究筛出 566 条潜在线索，其中 41 条有已发表的依据，进入药物相互作用概率量表评估。 逐步核对筛选条件和评分。出版方更正了题名中重复的机构缩写，引用时请用更正后的题名。 |
| [北京药物过敏报告中的中药相关病例](https://doi.org/10.1007/s11096-018-0699-4) | 在 9,074 例药物过敏报告中，研究者将 1,651 例归到中药相关组，其中 141 例符合研究采用的严重过敏反应定义。 区分全部过敏报告、中药相关报告和其中的严重过敏反应，分母随问题而变。 |
| [用四种算法筛查银杏叶提取物报告](https://doi.org/10.1016/j.jep.2024.119010) | 研究在美国 FAERS 系统中找到 700 份相关报告，按器官系统归类，再用四种算法查找报告比例异常的事件。 四种算法使用同一来源，结果相符也不能计作四次独立验证。 |
| [新加坡补充医学产品的不良事件报告](https://doi.org/10.3109/15563650.2012.700402) | 1998 至 2009 年间，新加坡收到 627 份相关报告。研究按产品类型、使用目的和严重程度整理，其中涉及中成药。 提取中成药相关结果时先核对产品分类，全部报告还包括其他补充医学产品。 |
| [湖北清开灵相关的 1,330 份用药事件报告](https://doi.org/10.1007/s11596-018-1990-2) | 研究回顾湖北 2012 至 2014 年间的报告，整理患者特征、事件发生时间和合并用药情况。 合并用药组的统计只覆盖有相应记录的人群。解释结果时还需考虑缺失信息和用药频率。 |
| [草药安全监测怎样记录产品和联用信息](https://doi.org/10.1016/j.jep.2023.116383) | 综述梳理草药安全监测的发展、报告方式及草药与其他药物联用时的识别难点。 做跨库比较时，先对齐植物名称、药用部位、制剂及报告术语，保留原始写法以便回查。 |
| [药物安全信号应该先复核哪一条](https://doi.org/10.19540/j.cnki.cjcmm.20240905.601) | 文章对照多个国家和国际组织的信号排序原则，讨论怎样结合多来源证据及中药特点安排复核顺序。 适合设计人工复核清单。比较时请保留每项规则对应的机构、年份和使用范围。 |
| [医院强制拦截处方的原因有哪些](https://doi.org/10.3389/fphar.2026.1826012) | 研究回顾医院电子处方系统拦截的记录，按疗程、剂量和药物类别等因素分组，其中包含中药处方。 摘要未列出完整的拦截总数。计算总体拦截率还需要同期全部处方数。 |

## 查询系统专利和相关设备

| 原始来源 | 研究内容与核对方法 |
| --- | --- |
| [用知识库检查中西药联用的潜在问题](https://patents.google.com/patent/CN113161011A/zh) · CN113161011A | 申请把中药、西药及其相互作用组织成可查询的知识，利用药物之间的关系生成预警。 查看系统如何识别药名和组合，再回到知识来源核对每条预警的依据。 同族编号 76883246 |
| [从中药不良反应报告中查找新信号](https://patents.google.com/patent/CN114999673A/en) · CN114999673A | 申请将企业或医院提交的报告分类汇总，再检索新出现的中药安全信号。 复核时应区分报告分类、信号发现和后续人工判定。专利文本没有给出完整监测数据。 同族编号 83030031 |
| [中西药联用禁忌的查询与提示](https://patents.google.com/patent/CN104794341A/en) · CN104794341A | 方案将古籍、现代文献及实验信息汇集到一起，既能查单味药，也能检索多种药物的组合。 2015 年的申请公开和 2018 年的授权公开对应相同申请号。引用时按实际使用的文本选版本。 同族编号 53559132 [CN104794341B](https://patents.google.com/patent/CN104794341B/zh) |
| [中医技能训练的动作判定与考核](https://patents.google.com/patent/CN107369352A/zh) · CN107369352A | 系统把虚拟场景、操作引导和动作判定结合起来，记录学习者的操作过程。 公开文本未披露发明人姓名。另有同机构的实用新型，核对时保留各自申请号。 同族编号 60311171 |
| [利用诊疗经验筛选中药组方](https://patents.google.com/patent/CN115691751A/zh) · CN115691751A | 申请将诊疗经验转成组方筛选的依据，用学习算法对候选方剂进行评分。 同一优先权还可追到南非申请 ZA2023/06070A。南非文本的公布日期仍待核对。 同族编号 85053529 |
| [按回答调整问题的日本汉方问诊系统](https://patents.google.com/patent/JP2026068548A/ja) · JP2026068548A | 这项日本申请按受访者的回答安排后续问题，并展示基于汉方医学的分析结果。 核对权利要求中的提问、回答和输出流程。公开文本未提供可用于比较准确率的统一测试。 同族编号 99515949 |
| [从调剂到清洗的中药自动煎煮设备](https://patents.google.com/patent/CN120305134A/zh) · CN120305134A | 设备以煎药锅的转运为主线，将调剂、煎煮、挤压、包装和清洗连成一个流程。 适合查中药房设备自动化。设备的动作控制与处方审核属于不同任务。 同族编号 96334960 |

2026 年 12 月 29 日核对公开题录。仅供研究方法和来源核查，不能据此调整用药。

# English

## Reading evidence on herb and drug interactions

[Acupuncture education](2026-12-29-acupuncture-training.md#english) · [TCMLM](https://tcmlm.cn/en/)

One paper reports 891 flagged prescriptions in 256 people. A thesis examines 27,611 overrides in 5,425 people. The periods and counting units differ. Incidence requires an exposed population and observation time.

Start with MedChatZH  ·  [MedChatZH](https://github.com/tyang816/MedChatZH) · [Hugging Face](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) · [Mirror](https://huggingface.co/datasets/Awwsomes/MedChatZH/tree/24697b92a73c9fc18c5458dcbdd944ea3b06ba72)

The two large files match by SHA-256 and the validation file by Git object ID. Check the author notice alongside the different platform licence label.
Interview data can support research on dialogue. Causality requires separate evidence. The authors limit reuse to non-commercial research.

## Identify the counting unit

| Source | Study and reading notes |
| --- | --- |
| [Reducing drug-herb interaction risk with a computerized reminder system](https://doi.org/10.2147/tcrm.s78124) | From 2011 to 2013, the system flagged 891 herbal prescriptions in 256 patients. Investigators also reviewed laboratory results in a subgroup. A person may have several flagged prescriptions. A triggered rule alone cannot establish harm. |
| [Development of a Clinical Decision Support System for Concomitant Use of Traditional Chinese and Western Medicines](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi/login?o=dnclcdr&s=id%3D%22114CMCH0050009%22.&searchmode=basic) | Sheng-Shing Lin studied 27,611 overridden alerts in 5,425 patients from 2011 to 2025 and examined pharmacist review. The thesis register names Jaung-Geng Lin, Ching-Liang Hsieh and Hsiang-Wen Lin as supervisors. Count overrides separately from events and earlier prescription totals. |
| [Hospital alert project CCMP96-RD-020](https://dhi.cmu.edu.tw/ccmp/ccmp1.php?GrantNumber=CCMP96-RD-020) | The project register describes a hospital reminder system and lists participants including Sheng-Shing Lin and Ching-Liang Hsieh. Use the project number to identify early contributors. Compare study populations and prescriptions separately in later papers. |
| [China Medical University herb and drug interaction resource](https://dhi.cmu.edu.tw/info/) | The university documents literature review from 2004 onward, updates in 2008 and 2011 and expert involvement. These dates describe the project history. Verify present coverage and download conditions separately. |
| [Launch of a herb and drug consultation service](https://www.mohw.gov.tw/cp-2704-43040-1.html) | The 2018 announcement describes a consultation service covering herb and drug combinations and traditional contraindications. The announcement records coverage at launch. The university resource has a separate record. |

## Trace the researchers and supervisors

| Source | Study and reading notes |
| --- | --- |
| [Sheng-Shing Lin](https://cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=D3900) | Sheng-Shing Lin works in pediatric neurology at China Medical University Hospital. His research combines training in Chinese and integrated medicine with work on prescribing alerts. The thesis register identifies three supervisors in 2026. Compare the 2007 project and the 2015 paper to trace the development of prescribing alerts. |
| [Ching-Liang Hsieh](https://cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=D7196) | Ching-Liang Hsieh holds a doctorate from Kyushu University and has held institute roles in integrated medicine and acupuncture. The hospital lists neurological care among his specialties. The hospital project and 2015 paper list Hsieh. The doctoral register separately confirms his role in supervising Sheng-Shing Lin. |
| [Hsiang-Wen Lin](https://webap.cmu.edu.tw/TchEportfolio/index_3/hsiangwl) | Hsiang-Wen Lin teaches pharmacy at China Medical University. She holds a doctorate in pharmacy administration from the University of Illinois Chicago and studies pharmacoepidemiology, economics and health services. The university bibliography documents coauthorship on concurrent medication studies. A separate register identifies her as a supervisor of Sheng-Shing Lin. |
| [Hsin-Hui Tsai](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?extralimit=asc%3D%22%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8%22&extralimitunit=%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8&o=dnclcdr&s=id%3D%22101CMCH5551015%22.&searchmode=basic) | Hsin-Hui Tsai studied concurrent medication use in insurance data for a pharmacy doctorate and coauthored a review of antithrombotic drugs and herbs. The affiliation records the degree institution. Current employment and admissions have not been established. |
| [Chiu-Lin Tsai](https://www.cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=M5744) | China Medical University Hospital lists Chiu-Lin Tsai as a deputy director in Chinese pharmacy with interests in identification and pharmacy automation. The hospital bibliography distinguishes Chiu-Lin Tsai and Hsin-Hui Tsai. Both appear separately on the 2025 prescribing study. |
| [Ching-Yeh Tu](https://www.cmuh.cmu.edu.tw/Doctor/DoctorInfo?docId=M3912) | Ching-Yeh Tu works in dispensing and medicine information at the hospital and contributed to a clinical study of computerized interaction reminders. The hospital bibliography and 2015 journal record allow cross-checking of the Chinese and English author names. |
| [Jing-Doo Wang](https://csie.asia.edu.tw/en/associate_professors_2) | Jing-Doo Wang teaches computer science at Asia University. His publication list and the thesis catalogue document work on managing herb and drug interaction knowledge. Jian-Long Lai’s 2009 master’s thesis lists Wang among three supervisors. This confirms supervision for that thesis only. |
| [Jaung-Geng Lin](https://webap.cmu.edu.tw/TchEportfolio/index_1/jglin) | His university profile lists work on point depth, teaching texts and experience at the acupuncture research centre. He is a named inventor on a VR acupuncture system. The 2026 dissertation names Jaung-Geng Lin as a supervisor of Sheng-Shing Lin. Both also appear on a 2025 prescribing paper. |
| [Pharmacoepidemiology research on concurrent use of high risk Western medications and Chinese Medications](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?extralimit=asc%3D%22%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8%22&extralimitunit=%E4%B8%AD%E5%9C%8B%E9%86%AB%E8%97%A5%E5%A4%A7%E5%AD%B8&o=dnclcdr&s=id%3D%22101CMCH5551015%22.&searchmode=basic) | Hsin-Hui Tsai examined concurrent use of selected Western and Chinese medicines in 2005–2009 insurance data by drug group and time window. The pharmacy thesis names 吳介信 as supervisor. Hsiang-Wen Lin appears on related journal papers as a coauthor. |
| [Monitoring and Evaluation of Herb-Drug Interactions in Outpatient Service - A Pilot Study of taking Warfarin with Traditional Chinese Medicine](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi/login?o=dnclcdr&s=id%3D%22100CGU05396032%22.&searchmode=basic) | Yung Te Kuo designed a pilot study of monitoring and assessing concurrent prescriptions of warfarin and Chinese medicines in outpatient care. The register lists H. K. Chang as supervisor. Check data coverage and follow-up in this pilot before generalizing. |
| [Construct a Knowledge Management Information System of Chinese Herb and Drug Interaction-Utilizing Data Mining Technique](https://ndltd.ncl.edu.tw/cgi-bin/gs32/gsweb.cgi?o=dnclcdr&s=id%3D%22097THMU8112002%22.&searchmode=basic) | Jian-Long Lai explored how data mining could support a searchable knowledge management system for herb and drug interactions. The register lists three supervisors. The spelling Sheng-Sing Lin differs from another scholar’s record, so their identities remain separate. |

## Reporting systems and methods

| Source | Study and reading notes |
| --- | --- |
| [WHO guidance on monitoring herbal medicines](https://www.who.int/publications/i/item/9241592214) | The 2004 guide explains how monitoring programmes can identify herbal products, collect reports and investigate suspected events. The 82-page record is a historical source on reporting and product identification. Check current requirements separately. ISBN 9241592214. |
| [WHO technical report on herb and drug interactions](https://www.who.int/publications/i/item/9789240019140) | This report discusses methods of collecting and evaluating evidence on herb and drug interactions. Use the ISBN and pagination of the edition consulted. The electronic and print editions have different identifiers. ISBN 9789240019140. |
| [PMDA documentation for JADER reports](https://www.pmda.go.jp/safety/info-services/drugs/adr-info/suspected-adr/0005.html) | The documentation describes links between reports, products and events. Choose the deduplication key before analyzing Kampo products. Reviewed in 2026. Follow PMDA terms. Report counts alone cannot provide incidence. |
| [openFDA drug event API](https://open.fda.gov/apis/drug/event/) | The reference describes report fields and query methods. Preserve product labels, report identifiers and versions in herbal searches. Record the endpoint, period and data version. Earlier studies generally refer to the source as FAERS. |
| [Query options in VigiAccess](https://who-umc.org/vigibase-data-access/vigiaccess-api/) | The monitoring centre compares substance searches on the public site with product and event queries through its service. The public results are aggregates. Separate service arrangements do not imply access to individual case reports. |

## Code, classifiers and data access

| Source | Study and reading notes |
| --- | --- |
| [FAERS herb interaction screening and classifiers](https://doi.org/10.5281/zenodo.21249900) | The release includes analysis code, trained enzyme and transporter inhibition classifiers and summaries derived from FAERS. Version 1.0.1 lists one archive. The classifiers target molecular properties. Clinical outcomes require independent evidence. Zenodo lists MIT. Check rights for underlying sources separately. |
| [Comparing herbal arrhythmia reporting in FAERS and JADER](https://doi.org/10.5281/zenodo.24720370) | R code and aggregate results support a comparison of arrhythmia reporting involving herbal medicines in US and Japanese systems. Check product names, event coding and observation windows. The archive excludes individual reports. Zenodo lists CC BY 4.0. Check rights for underlying sources separately. |
| [DHFI-C drug, herb and food interaction checker](https://doi.org/10.5281/zenodo.20795205) | A Chulalongkorn University team used an ontology and knowledge graph to query relationships across medicines, herbs, foods and health conditions. The title says 1.0.0 while the file name includes v2. Cite the deposit DOI and file name and verify separate knowledge base rights. Zenodo lists Apache-2.0. Check rights for underlying sources separately. |
| [Mapping research on herb combinations, 1991–2025](https://doi.org/10.5281/zenodo.25236329) | The team screened 2,284 records, included 1,679 and coded 387 abstracts. The deposit documents screening decisions, coding rules and analysis code. The study covers herb pairs. Adapt the screening process and redefine eligibility for research on concurrent herb and drug use. Zenodo lists CC BY 4.0. Check rights for underlying sources separately. |
| [HerbAlly bilingual botanical and interaction records](https://doi.org/10.5281/zenodo.25345309) | Version 3.16.0 lists 3,103 monographs, 3,071 with checked English and French sources, and 655 pairs spanning 183 medicines or classes. For Chinese materia medica, reconcile species, parts used, preparations and citations before matching records. Zenodo lists CC BY 4.0. Check rights for underlying sources separately. |
| [Kampo co-reporting analysis in JADER](https://doi.org/10.5281/zenodo.25513132) | This Japanese study covers co-reporting of Kampo products with other medicines. The code, dictionaries and tables are restricted. Each version has its own DOI. Record 25513132 shares concept 25218755 with 25521494. Count the project once in a study inventory. |
| [Kampo and conventional medicine co-reporting in JADER](https://doi.org/10.5281/zenodo.25521494) | This later deposit for the same Japanese Kampo project lists 1,800 ingredient-level and 2,448 formula-level combinations. Files are restricted. Records 25521494 and 25513132 share a concept DOI. The two levels use different units and cannot be added or converted to incidence. |

## Retrieval and concurrent prescribing

| Source | Study and reading notes |
| --- | --- |
| [An automated system for retrieving herb-drug interaction related articles from MEDLINE](https://pubmed.ncbi.nlm.nih.gov/27570662/) | A multilayer query builder retrieved PubMed papers by herb and drug name. Preliminary retrieval sensitivity was 92% and precision 93%. The metrics describe article retrieval. Evaluating a particular combination requires reviewing the underlying studies. |
| [Evaluation of documented drug interactions and contraindications associated with herbs and dietary supplements: a systematic literature review](https://doi.org/10.1111/j.1742-1241.2012.03008.x) · [Commentary](https://doi.org/10.1111/ijcp.12007) | The review identified 1,491 distinct pairs across 85 primary papers, six books and two websites, covering 213 herbs or supplements and 509 drugs. Filter out unrelated supplements when studying Chinese herbs. A linked commentary discusses the paper. |
| [Interactions between traditional Chinese medicine and western drugs in Taiwan: A population-based study](https://doi.org/10.1016/j.cmpb.2015.09.006) | The authors decomposed formulas into individual herbs, looked each one up in an interaction database and mapped the findings back to prescriptions. Check ingredients, dose and preparation before applying evidence about an individual herb to a whole formula. |
| [Herb-drug interactions: a novel algorithm-assisted information system for pharmacokinetic drug interactions with herbal supplements in cancer treatment](https://doi.org/10.1007/s00228-019-02700-6) | Of 882 publications retrieved, 154 studies contributed 529 data sets. Expert consensus informed the categorization algorithm. Check which study designs support each category. Several data sets can come from the same study. |
| [Concurrent use of corticosteroids with licorice-containing TCM preparations in Taiwan: a National Health Insurance Database study](https://doi.org/10.1089/acm.2009.0267) | Taiwan insurance data from 1997 to 2003 were used to identify overlapping prescriptions of licorice-containing preparations and systemic corticosteroids. Dispensing windows suggest possible overlap. Actual use and dose require other records. |
| [Examining patterns of traditional Chinese medicine use in pediatric oncology: A systematic review, meta-analysis and data-mining study](https://doi.org/10.1016/j.joim.2022.06.003) | A synthesis of 54 clinical studies used association rules to examine patterns of Chinese medicine use in pediatric oncology and distinguished trials from observational studies. Co-occurrence describes prescribing patterns in the literature. Examine the original comparison groups and endpoints for outcomes. |
| [Prescription patterns of traditional Chinese medications and potential consequences in patients with new-onset cardiac or vascular-related diseases: a nationwide cohort study](https://doi.org/10.1186/s12906-025-04945-4) | Of 191,025 newly diagnosed patients, 39,341 received Chinese medicine prescriptions. Matched groups were also compared by prior use. Check sample sizes before and after matching and the time window used to define prior use. |
| [Concurrent use of antiplatelets, anticoagulants, or digoxin with Chinese medications: a population-based cohort study](https://doi.org/10.1007/s00228-012-1359-6) | Among 70,698 eligible medication users, 13.2% met the study definition of concurrent use. A separate analysis excluded recent prior users. Check the lookback period and exclusions before comparing measures of prevalent and new concurrent use. |
| [A review of potential harmful interactions between anticoagulant/antiplatelet agents and Chinese herbal medicines](https://doi.org/10.1371/journal.pone.0064255) | Textbooks, websites and bilingual literature yielded 306 interaction records involving 90 individual Chinese herbs. For 194 records the authors examined mechanisms and severity. Check study design before comparing severity ratings across sources. Verify formula composition and dose separately. |

## Signal detection and assessment

| Source | Study and reading notes |
| --- | --- |
| [Research and implementation of adverse reaction automatic warning algorithm on Chinese medicine injection](https://doi.org/10.4268/cjcmm20121805) | Several signal detection algorithms screened reports involving Chinese medicine injections and generated summaries for expert review. Compare report sources, deduplication and alert thresholds. The abstract does not supply every parameter for replication. |
| [Development of a Computer-Assisted Adverse Drug Events Alarm and Assessment System for Hospital Inpatients in China](https://doi.org/10.1007/s43441-019-00027-z) | A hospital platform separated screening, assisted assessment, risk analysis, reporting and dictionary management into five modules. Use the workflow to study human review. The broader medication system does not validate a TCM model. |
| [Develop an ADR prediction system of Chinese herbal injections containing Panax notoginseng saponin: a nested case-control study using machine learning](https://doi.org/10.1136/bmjopen-2022-061457) | Five institutions contributed 530 patients. The best of 1,080 candidate models had a reported area under the curve of 0.9141. Check whether model selection and testing were separated and whether another hospital evaluated the selected model. |
| [Data mining and safety analysis of Astragalus injection: a real-world adverse drug reaction study based on a spontaneous reporting system in Sichuan Province, China, 2019-2024](https://doi.org/10.3389/fphar.2026.2007496) | Investigators examined age, timing and severity in 441 reports involving Astragalus injection. They classified 89 as serious. The denominator is submitted reports. Estimating incidence requires the exposed population over the same period. |
| [New exploration of signal detection of Regional Risks from the perspective of data mining: a pharmacovigilance analysis based on spontaneous reporting data in Zhenjiang, China](https://doi.org/10.1080/14740338.2023.2288143) | A regional analysis of 41,473 events reported in Zhenjiang from 2012 to 2022 selected 12 signals for assessment. The source covers many products. Identify the relevant preparations and administration routes before using a TCM subset. |
| [Analysis of adverse reactions risk signal of Xinyuan Capsules based on national ADR monitoring spontaneous reporting system](https://doi.org/10.19540/j.cnki.cjcmm.20200221.501) | The authors used a Bayesian confidence propagation neural network to screen reports on Xinyuan Capsules and discussed the role of Polygonum multiflorum in the formulation. Reports refer to the product. Attributing an event to a single ingredient requires additional evidence. |
| [Pharmacovigilance practice and risk control of Traditional Chinese Medicine drugs in China: current status and future perspective](https://doi.org/10.1016/j.jep.2012.01.058) | This 2012 paper describes the reporting infrastructure and regulatory responses then used to assess safety signals involving Chinese medicinal products. The reported shares describe that historical reporting system. Check current guidance separately. |
| [Signal Detection and Assessment of Herb-Drug Interactions: Saudi Food and Drug Authority Experience](https://doi.org/10.1007/s40801-023-00388-w) · [Correction](https://doi.org/10.1007/s40801-023-00409-8) | Saudi investigators identified 566 initial signals and assessed 41 with published evidence using the Drug Interaction Probability Scale. Review the screening criteria and scores separately. The publisher removed a repeated agency abbreviation from the title. |
| [Traditional Chinese medicine and drug-induced anaphylaxis: data from the Beijing pharmacovigilance database](https://doi.org/10.1007/s11096-018-0699-4) | Among 9,074 reported allergic reactions, 1,651 involved Chinese medicines and 141 of those met the study definition of anaphylaxis. Keep all allergy reports, the TCM subset and the anaphylaxis subset separate when checking percentages. |
| [Ginkgo biloba extract safety: Insights from a real-world pharmacovigilance study of FDA adverse event reporting system (FAERS) events](https://doi.org/10.1016/j.jep.2024.119010) | Four algorithms screened 700 FAERS reports involving Ginkgo biloba extract for unusually frequent product and event combinations across organ systems. The four algorithms used one source. Agreement does not constitute four independent replications. |
| [Adverse events associated with the use of complementary medicine and health supplements: an analysis of reports in the Singapore Pharmacovigilance database from 1998 to 2009](https://doi.org/10.3109/15563650.2012.700402) | Singapore received 627 reports involving complementary products between 1998 and 2009. The analysis covers product groups, uses and severity, including Chinese proprietary medicines. Check product categories before extracting results for Chinese proprietary medicines. The total also includes other products. |
| [A Retrospective Analysis on 1330 Adverse Event Reports of Qingkailing in China: Further Perception of Its Risks and Rational Use](https://doi.org/10.1007/s11596-018-1990-2) | A review of 1,330 Qingkailing reports from Hubei in 2012–2014 examined patient characteristics, event timing and concomitant medication. Check which reports recorded concomitant medications. Missing information and prescribing frequency affect interpretation. |
| [Pharmacovigilance of herbal medicines: Concerns and future prospects](https://doi.org/10.1016/j.jep.2023.116383) | The review traces the development of herbal pharmacovigilance, reporting methods and challenges in identifying potential interactions. Align botanical names, plant parts, preparations and event terms across sources while retaining original labels. |
| [International risk signal prioritization principles: comparison and implications for scientific regulation of traditional Chinese medicine](https://doi.org/10.19540/j.cnki.cjcmm.20240905.601) | The paper compares international approaches to prioritizing safety signals and considers how multiple sources might inform review of Chinese medicines. Use the comparison to plan manual review. Preserve the agency, year and intended scope of each rule. |
| [Descriptive analysis of prescription interception patterns: characterizing medication safety risks in an outpatient setting](https://doi.org/10.3389/fphar.2026.1826012) | The authors reviewed prescriptions blocked by an electronic hospital system and grouped reasons by duration, dosage and drug category, including Chinese medicines. The abstract omits the total number blocked. An overall interception rate also requires the count of all prescriptions in the same period. |

## Alerts and related technologies

| Source | Study and reading notes |
| --- | --- |
| [Ontology-based alerts for Chinese and Western medicines](https://patents.google.com/patent/CN113161011A/zh) · CN113161011A | The application organizes medicines and their interactions into an ontology that can be queried for alerts. Check name normalization and combination matching, then trace the evidence supporting each warning. Family 76883246 |
| [Detecting new safety signals in Chinese medicine reports](https://patents.google.com/patent/CN114999673A/en) · CN114999673A | The method groups reports from manufacturers or hospitals and searches summaries for emerging signals. Distinguish report classification, signal detection and subsequent review. The monitoring data are not released with the text. Family 83030031 |
| [Looking up potential contraindications across Chinese and Western medicines](https://patents.google.com/patent/CN104794341A/en) · CN104794341A | The design combines historical texts, modern literature and experimental information for single-product and combination searches. The 2015 publication and the 2018 grant share an application number. Cite the document actually consulted. Family 53559132 [CN104794341B](https://patents.google.com/patent/CN104794341B/zh) |
| [Assessing movements during Chinese medicine skills training](https://patents.google.com/patent/CN107369352A/zh) · CN107369352A | The proposed system combines virtual scenarios, guided practice and movement assessment. The record withholds inventor names. A utility model from the same organization has a separate application number. Family 60311171 |
| [Screening herbal formulas with clinical experience and machine learning](https://patents.google.com/patent/CN115691751A/zh) · CN115691751A | The application describes scoring candidate formulas with information derived from clinical experience. The priority table also points to South African application ZA2023/06070A. Its publication date still needs verification. Family 85053529 |
| [Adaptive AI interviews in Japanese Kampo medicine](https://patents.google.com/patent/JP2026068548A/ja) · JP2026068548A | A Japanese application describes adapting follow-up questions to responses and displaying a Kampo analysis. Compare the question, response and output steps in the claims. The application supplies no common accuracy test. Family 99515949 |
| [Automated decoction from dispensing to cleaning](https://patents.google.com/patent/CN120305134A/zh) · CN120305134A | The equipment moves a pot between dispensing, decoction, pressing, packaging and cleaning stations. Use this record for pharmacy automation. Mechanical control and prescription review are separate tasks. Family 96334960 |

Public records checked on 29 December 2026. For research methods and source verification only. Do not use these entries to change medication.
