# 论文

[分类总览](Home.md) · [研究方向](Topics.md) · [资料速查](QuickFind.md) · [分类说明](Taxonomy.md) · [检索方法](Discovery.md)

共 823 篇，按研究方向与年份排列。领域大模型请查[模型目录](Models.md)。

[Agent](#catalog-topic-1) · [多模态 / 四诊](#catalog-topic-2) · [RAG / 知识图谱](#catalog-topic-3) · [处方 / 组方](#catalog-topic-4) · [抽取 / 编码器](#catalog-topic-5) · [评测论文](#catalog-topic-6) · [平台 / 工具](#catalog-topic-7) · [其他方法](#catalog-topic-8) · [更早的工作](#catalog-topic-9)

<a name="catalog-topic-1"></a>

## Agent（28）

问诊流程、多智能体

<details>
<summary>2026 · 18</summary>

- [*Chinese Medicine*] **MAGR-TCM：知识图谱驱动的多智能体中医妇科居家问诊与分诊模型（Lv 等）** Lv、Pan、Li、Hu、Xu、Jin、Fang 等提出 MAGR-TCM，在专家监督下从 741 份高质量医案抽取知识图谱（文中称 10,231 个实体、32,051 条关系），并以四个智能体组成的检索增强生成框架，试图从口语化主诉重建中医“病–证–法–方–药”推理链，用于妇科居家健康咨询与分诊。 [安徽中医药大学医药信息工程学院，安徽中医药大学中医学院，安徽中医药大学中西医结合学院] [[DOI](https://doi.org/10.1186/s13020-026-01485-y)] [[论文](https://link.springer.com/article/10.1186/s13020-026-01485-y)]
- [*南京中医药大学学报*] **赵欣雨等 2026: 基于多智能体协作与检索增强的中医诊疗智能体系统研究（TCM-CMagent）** 赵欣雨、李嘉伟、阚红星在《南京中医药大学学报》2026年第42卷第11期“中医药智能化研究”栏目发表《基于多智能体协作与检索增强的中医诊疗智能体系统研究》（1754-1769页，DOI 10.14148/j.issn.1672-0482.2026.1754，收稿日期2026-03-27）。 [安徽中医药大学医药信息工程学院，安徽中医药大学新安医学与中医药现代化研究所] [[论文](https://xb.njucm.edu.cn/cn/article/doi/10.14148/j.issn.1672-0482.2026.1754)] [[DOI](https://doi.org/10.14148/j.issn.1672-0482.2026.1754)] [[PDF](https://xb.njucm.edu.cn/cn/article/pdf/preview/10.14148/j.issn.1672-0482.2026.1754.pdf)]
- **xli-025/SushanAIDD** SushanAIDD 开源复现材料仓库，面向中医药领域的智能体自动化药物发现（Agent-Automated Drug Discovery）工作流。 [xli-025] [[代码](https://github.com/xli-025/SushanAIDD)]
- [*中医杂志*] **周峰等 2026：基于临床实践指南的中西医诊疗智能体构建的方法学思考** 周峰、陈腾飞、张婉迪、李浩源、宗星煜、林甲昊、刘清泉与赵国桢在《中医杂志》发表论文，讨论基于临床实践指南构建中西医诊疗智能体的方法学问题。期刊官方文章页摘要提出：以指南为唯一数据源构建知识库，并梳理全流程五大核心方法学难题及对应方案，包括设计可区分中西医概念的本体框架、采用“算法提取-专家审核”闭环减少提取误差、依托专家共识弥补指南细分场景决策缺失、建立多阶… [中国中医科学院中医临床基础医学研究所，首都医科大学附属北京中医医院] [[论文](https://zzyz.cbpt.cnki.net/portal/journal/portal/client/paper/866cab845ebe6bf994dbec8596283d57)] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.17.009)]
- [*arXiv*] **Evidence-Based TCM Visualization Diagnosis System** 以症状—证候知识图谱、症状匹配和信息增益策略进行主动问诊，配合诊疗可视化；问诊策略展示以案例为主。 [[论文](https://arxiv.org/abs/2606.06869)]
- [*arXiv*] **DeepTCM1.0** 基于DeepSeek V3.2的11专家多智能体，解析中药复方机制（桂枝汤验证）；Research Square后上到arXiv [广州中医药大学，Chinese Medicine Guangdong Laboratory (Hengqin)，Changzhi Medical College] [[论文](https://arxiv.org/abs/2608.18103)] [[预印本](https://doi.org/10.21203/rs.3.rs-9844166/v1)]
- [*arXiv*] **DeepRoot** 多智能体把《神农本草经》建成可核验Neo4j图谱再做治疗推理，代码与评测脚本已开源 [[论文](https://arxiv.org/abs/2606.15931)] [[代码](https://github.com/CarlisleMa/deeprootv1)]
- [*GitHub*] **灵医多智能体协作研究原型** 按问诊、辨证、方剂和本草分工组织多个模块，并加入配伍规则检查。适合分析模块协作与规则触发条件，未作临床验证。 [gstaryu] [[代码](https://github.com/gstaryu/LingYi)]
- **skyfiredao/oh-my-tcmpowers** 面向中医方剂、证候、脉象与穴位分析的开源 AI 技能集与智能体编排框架。 [skyfiredao] [[代码](https://github.com/skyfiredao/oh-my-tcmpowers)]
- [*Studies in Health Technology and Informatics*] **韩医CPX场景自动生成** 用大模型和检索增强，加上多模态临床线索，自动生成韩医标准化病人CPX场景并给出量化反馈；10名专家验证 [韩国韩医学研究院] [[DOI](https://doi.org/10.3233/shti260671)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42175339/)]
- [*arXiv*] **TCMScience** 中医科研发现智能体，把语言模型提案与执行、发布权限分开，避免不同证据类型混推 [[论文](https://arxiv.org/abs/2610.24601)]
- [*Comput Biol Chem*] **TCM-IntelliGraph 如何追踪大模型回答中的数据库依据** 论文讨论如何把语言模型对问题的理解和数据库检索结果分开记录。可重点查看回答能否回溯到证据，以及系统如何评价可靠性。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43240287/)] [[DOI](https://doi.org/10.1016/j.compbiolchem.2026.109656)]
- [*Journal of Pharmaceutical Analysis*] **TCM-Agent** 面向网络药理学与中药发现的 LLM 多智能体系统 [[论文](https://doi.org/10.1016/j.jpha.2026.101581)] [[代码](https://github.com/AITCM/TCM-Agent)]
- [*arXiv*] **MACAT** 多智能体文化感知翻译框架，实验覆盖中医经典与《论语》文化负载词英译 [[论文](https://arxiv.org/abs/2606.01276)]
- [*Applied Sciences*] **KM-Agent** 韩医/东亚传统医学工具增强Agent，检索4780条药材–证候–穴位元数据，并在TCMBench等上评测。MDPI/OpenAlex 署名圆光大学、釜山大学、东国大学等 [圆光大学，釜山大学等] [[论文](https://www.mdpi.com/2076-3417/16/7/3377)] [[代码](https://github.com/wonyung-lee/km-agent)]
- [*arXiv*] **DERM-3R** 资源受限下的中医皮肤病多模态多智能体框架（识别/表征/辨证论治三智能体） [[论文](https://arxiv.org/abs/2604.09596)]
- [*arXiv*] **CORE-Acu** 针灸临床决策：结构化推理轨迹与知识图谱安全否决闭环 [[论文](https://arxiv.org/abs/2603.08321)]
- [*Engineering Applications of Artificial Intelligence*] **AcuModel / AcuAgent** 结合 AcuModel、针灸知识图谱、语义路由与规则约束，进行主动追问和针灸推理；公开项目说明及样例，完整权重与训练数据需向作者申请。 [[DOI](https://doi.org/10.1016/j.engappai.2026.116139)] [[资料](https://github.com/mosheng555/AcuModel-And-AcuAgent)]

</details>

<details>
<summary>2025 · 9</summary>

- [*GitHub*] **APUS 医疗问答 MCP 服务** 项目用 MCP 连接医疗问答服务，包含中医问答入口。可查工具的调用方式，后端使用权限和模型权重需另行确认。 [quafulz] [[代码](https://github.com/quafulz/apus-medical-mcp-server)]
- [*GitHub*] **灵枢智联多模态中医智能体** 以 LangChain 组织多智能体协作，把古籍资料处理与多模态问诊结合起来。可用于研究不同模块怎样传递信息。 GitHub 元数据未标明许可。 [LiangRichard13] [[代码](https://github.com/LiangRichard13/LingshuSmartLink)]
- [*arXiv*] **经方 (Jingfang)** 多智能体中医问诊与辨证论治系统，结合十问歌引导问诊、证候判别模型和双阶段处方检索。 [[论文](https://arxiv.org/abs/2502.04345)]
- [*中医杂志*] **基于雅意大模型的中医智能预问诊** 刘奕清、李迎、杨洪军等用 DeepSpeed ZeRO-3 微调 YAYI 2-30B，并用症状关系带权无向图做智能体辨证。模拟测试里，执业医师题正确率 94.09%，执业中药师 78.00%，症状术语 87.50%，经络 68.80%。临床测试辨证准确率 88.33%，问诊轮次和时间少于主治医师。2025年第 66 卷第 9 期 895–900 页。 [中国中医科学院医学实验中心，中国科学院自动化研究所，天津中科闻歌科技有限公司，中国中医科学院中医基础理论研究所] [[DOI](https://doi.org/10.13288/j.11-2166/r.2025.09.005)] [[论文](https://link.cnki.net/doi/10.13288/j.11-2166/r.2025.09.005)]
- **仁术AI (RenShu-AI)** FastAPI + LangGraph 多智能体中医问诊系统，融合 GraphRAG 与 DeepSeek-TCM [[代码](https://github.com/yanlinPeng-code/RenShu-AI)]
- [*Information*] **中药化合物检索智能体** 中药化合物信息检索AI智能体系统 [郑州大学] [[DOI](https://doi.org/10.3390/info16070543)]
- [*Journal of King Saud University Computer and Information Sciences*] **DiagX-DT** 辨证排除式推理框架，结合思维链与外部中医知识库迭代剔除不合理证候选项 [[DOI](https://doi.org/10.1007/s44443-025-00123-1)]
- [*proceedings-article*] **An Intelligent TCM Diagnosis System with Localized LLMs and Modular Multimodal Reasoning Enhanced by RAG** 该本地部署系统用望、闻、问、切四个智能体，经模块化组件处理和多模态检索增强生成，把舌象、声音、脉象和症状交给中心推理模块生成诊断与健康建议。 [Hosei University，Fuzhou University，Hong Kong Polytechnic University，Beihang University] [[DOI](https://doi.org/10.1109/cyberscitech68397.2025.00061)]
- [*Neurocomputing*] **AcuGPT-Agent** 围绕针灸治疗不孕，结合专科大模型、知识图谱和跨知识库路由，并以 EvalAcu 评估知识与任务能力。 [南京中医药大学] [[DOI](https://doi.org/10.1016/j.neucom.2025.131116)]

</details>

<details>
<summary>2024 · 1</summary>

- [*대한한의학회지*] **Pilot Development of a 'Clinical Performance Examination (CPX) Practicing Chatbot' Utilizing Prompt Engineering** 作者把韩国韩医学研究院的标准化病人情景改写成文本，用角色提示和少样本提示调用GPT-4，做成韩医临床技能考试练习聊天机器人；内部评价中正确性和依从性较高，保密性和自然度仍需改进。 [Gachon University，Pusan National University] [[DOI](https://doi.org/10.13048/jkm.24013)]

</details>


<a name="catalog-topic-2"></a>

## 多模态 / 四诊（100）

舌、面、脉

<details>
<summary>2026 · 43</summary>

- [*Journal of Ethnopharmacology*] **Ruan YQ 等 2026：融合多模态分析与表面等离子体共振精准筛选中药复方活性成分——以心可舒为例（Journal of Ethnopharmacology）** Ruan YQ、Li JR、Bao SM、Zhong MQ 等（中国医学科学院药用植物研究所等）在 Journal of Ethnopharmacology 发表《Integrating Multimodal Analysis and Surface Plasmon Resonance for Precise Screening of Functional… [中国医学科学院药用植物研究所] [[DOI](https://doi.org/10.1016/j.jep.2026.122818)]
- [*Chinese Medicine*] **Zhang B 等 2026：针灸促进脑卒中后非流利性失语康复与语言网络重组的多中心RCT与多模态MRI研究（Chinese Medicine）** Zhang B、Chang J、Li X、Huang X 等（北京中医药大学东直门医院神经内科等）在 Chinese Medicine 2026年第21卷发表《Acupuncture improves the recovery and language network reorganization in post-stroke non-fluent apha… [北京中医药大学东直门医院] [[DOI](https://doi.org/10.1186/s13020-026-01482-1)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13878932/)]
- [*Gastroenterology*] **Yuan L 等 2026：基于舌象成像与舌苔微生物标志物的胃癌无创检测（Gastroenterology）** Li Yuan（袁莉）等在 Gastroenterology 在线发表《Noninvasive detection of gastric cancer using tongue imaging and tongue-coating microbial biomarkers》（DOI 10.1053/j.gastro.2026.11。 [浙江省肿瘤医院，中国科学院杭州医学研究所，华大基因研究院，西湖大学] [[DOI](https://doi.org/10.1053/j.gastro.2026.11.025)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43205724/)]
- [*Phytomedicine*] **Sun J 等 2026：MCG-HGT——用于中药成分—靶点相互作用预测的多模态异质图学习（Phytomedicine）** Jiehui Sun、Jiao Wang 等（福州大学化学学院、吉林医药学院等）在 Phytomedicine 第164卷发表《MCG-HGT: Multimodal heterogeneous graph learning for herbal ingredient–target interaction prediction》（文章号159027，DOI… [福州大学化学学院，吉林医药学院] [[DOI](https://doi.org/10.1016/j.phymed.2026.159027)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43186489/)]
- [*Journal of Traditional Chinese Medicine*] **Zhang Z 等 2026：基于基础模型与真实世界数据的人工智能中医舌诊框架构建（JTCM）** Zhang Z、Jiang C、Qiao L、Yu Z、Wang W（北京大学公共卫生学院、北京大学重庆大数据研究院等）在 Journal of Traditional Chinese Medicine 发表《Construction of an artificial intelligence tongue diagnosis framework based… [北京大学公共卫生学院，北京大学重庆大数据研究院] [[PMC](https://europepmc.org/articles/PMC13878438)]
- [*Cell Reports Medicine*] **Pan L 等 2026：舌苔代谢物用于胃癌诊断——大规模多中心前瞻性研究（Cell Reports Medicine）** Libin Pan、Jing Zhao、Lingbin Du 等在 Cell Reports Medicine 发表《Tongue coating metabolites as a tool for the diagnosis of gastric cancer: A large-scale, multicenter prospective study》（第… [浙江省肿瘤医院，北京中医药大学，南京中医药大学] [[论文](https://www.cell.com/cell-reports-medicine/fulltext/S2666-3791(26)00612-9)] [[DOI](https://doi.org/10.1016/j.xcrm.2026.103195)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43139029/)]
- [*Frontiers in Artificial Intelligence and Applications*] **Kan et al. 2026: Performance Evaluation of Traditional Chinese Medicine Classic Text Generation Model Integrating Knowledge Graph and Multimodal Attention in Collaborative Research of Graduate Students** Kan Junming、Ma Ling、Zheng Lijun 与 Li Kainan 在 IOS Press 丛书 Frontiers in Artificial Intelligence and Applications 第 432 卷（Education, Network and Information Technology）发表研究论文，提出融合知识… [[论文](https://ebooks.iospress.nl/doi/10.3233/FAIA261337)] [[DOI](https://doi.org/10.3233/FAIA261337)]
- [*arXiv*] **Seeing Is Not Enough: Knowledge-Grounded Active Inquiry from Uncertain Visual Evidence** 牛津大学 Yucheng Liu 与中国科学院北京纳米能源与系统研究所 Everett X. Wang（通讯）提出，在中医舌诊中相似舌象可能对应不同证候，而关键症状并不出现在照片里，因此用舌象与脉象预测来引导针对性地问诊，并用获得的回答收窄证候清单后再报告。 [University of Oxford，Beijing Institute of Nanoenergy and Nanosystems, Chinese Academy of Sciences] [[论文](https://arxiv.org/abs/2610.38774)] [[PDF](https://arxiv.org/pdf/2610.38774)]
- [*Frontiers in Digital Health*] **Chen et al. 2026: Machine learning-assisted radial pulse wave analysis as a novel diagnostic tool for menstrual disorders: a cross-sectional study** 广州中医药大学医学信息工程学院陈颖、程爽、林煌博与门少阳（通讯）在 Frontiers in Digital Health 发表横断面研究，将桡动脉脉图分析与机器学习用于月经病筛查。官方全文摘要写明纳入 246 名受试者，分为月经病组与正常组，并采集脉图与中医体质信息。 [Guangzhou University of Chinese Medicine] [[论文](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1964508/full)] [[PDF](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1964508/pdf)] [[DOI](https://doi.org/10.3389/fdgth.2026.1964508)]
- [*arXiv*] **acuSimNet: Multi-View Self-Occlusion-Awared Visibility Learning for Cranio-Cervical Acupuncture Points** 佐治亚理工学院马佳涛与德比大学孙启磊提出面向头颈部穴位多视角、自遮挡可见性预测的多任务网络 acuSimNet。论文称穴位由抽象原则定义而非清晰解剖标志，现有方法多为单视角或依赖相对位置推算，对自身、毛发或衣物遮挡关注不足；该工作在174个头颈部穴位的高维分类设定下训练，作者报告验证集准确率达99。 [Georgia Institute of Technology，University of Derby] [[论文](https://arxiv.org/abs/2611.20025)] [[PDF](https://arxiv.org/pdf/2611.20025)]
- [*arXiv*] **SEAT: Sign-Type Evidence-Audited Transport for Multi-Label Tongue Diagnosis** 东北大学徐柳怡、王青、梁子凯、卢安阳与钱一宁（通讯，东北大学秦皇岛分校）提出面向多标签舌诊的证据审核框架 SEAT。论文称单张舌象常同时出现多种体征，证据类型包括局部形态、全局色度及标签共现，既有方法多用共享表征和统一多标签头，难以核验预测是否来自临床相关证据。 [Northeastern University] [[论文](https://arxiv.org/abs/2611.19748)] [[PDF](https://arxiv.org/pdf/2611.19748)] [[代码](https://github.com/NEU-TCM-Lab/Sign-type-Evidence-Audited-Transport)]
- [*International Journal of General Medicine*] **Liu et al. 2026: An Integrative Medicine Colorectal Screening (IMCS) Model for Predicting Colorectal Neoplasm: A Cross-Sectional Study of 2,047 Participants** 刘畅（Chang Liu）、帅宇星（并列第一）以及叶惠珍、吴崇山、胡福斌、范龙秀、程绍瑜、张北平、张海燕、刘天文与通讯作者陈新林（Xin-Lin Chen，广州中医药大学基础医学院）、钟彩玲（Cailing Zhong，广州中医药大学第二附属医院脾胃病科）在 International Journal of General Medicine 发表横断面研究，… [Guangzhou University of Chinese Medicine，College of Basic Medical Science, Guangzhou University of Chinese Medicine，Shenzhen Longgang Second People's Hospital，The Second Clinical Medical College of Guangzhou University of Chinese Medicine，Department of Gastroenterology, The Second Affiliated Hospital of Guangzhou University of Chinese Medicine] [[论文](https://doi.org/10.2147/IJGM.S640776)] [[DOI](https://doi.org/10.2147/IJGM.S640776)] [[PDF](https://www.dovepress.com/article/download/121889)]
- [*Frontiers in Medicine*] **Cracks-YOLO：结合可切换空洞卷积与 Transformer 的舌裂纹 YOLOv5 检测方法（Ding 等）** Ding、Wu、Shen、Lin、Men 针对舌裂纹形态、尺度和分布多变、既有检测精度与速度不足的问题，在 YOLOv5 骨干中引入可切换空洞卷积以调整感受野，并加入 Transformer 编码器以捕捉长程依赖，用于中医舌裂纹检测。这是目标检测方法论文；本次打开的摘要未在提取范围内给出完整定量结果，故不转写具体准确率。不是临床疗效试验。 [广州中医药大学医药信息工程学院，香港城市大学商学院] [[DOI](https://doi.org/10.3389/fmed.2026.1901533)] [[论文](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1901533/full)]
- [*Expert Systems with Applications*] **AVDD-TCMI 结合面部区域特征和声音的多模态研究** 研究把中医面诊关注的区域与音频、视频特征放在一起分析。读结果时要分开看医院样本和学生样本的来源及划分方法，研究结果不能用于个人诊断。 [[DOI](https://doi.org/10.1016/j.eswa.2026.132655)] [[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S095741742601568X)] [[代码](https://github.com/Mar-rill3/AVDD-TCMI)] [[数据集](https://github.com/Mar-rill3/AVDD-TCMI-dataset)]
- [*Frontiers in Medicine*] **Wang and Ren 2026: Toward dynamic tongue diagnosis: a conceptual framework for temporal phenotyping** 山东中医药大学中医诊断学教研室王天浩与任健在 Frontiers in Medicine 发表 Perspective，认为数字舌诊虽已在图像特征提取和机器学习上取得进展，但主流分析仍依赖静态单帧，丢掉了诊察过程中的时间信息，并据此提出面向时间表型的动态舌诊概念框架。 [Shandong University of Traditional Chinese Medicine] [[论文](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1888509/full)] [[PDF](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1888509/pdf)] [[DOI](https://doi.org/10.3389/fmed.2026.1888509)]
- [*Frontiers in Endocrinology*] **Hu et al. 2026: Integration of tongue image features and tongue coating microbiome for differentiating dampness patterns in MASLD** 上海中医药大学中医学院胡若萌、邓佳琳、屠立平、姜涛（通讯）与许家佗（通讯）在 Frontiers in Endocrinology 发表研究，结合舌象特征与舌苔微生物组，区分代谢相关脂肪性肝病（MASLD）中的湿热与寒湿证。研究纳入 320 人，其中 MASLD 湿证 214 例（湿热 110、寒湿 104）和健康对照 106 例。 [Shanghai University of Traditional Chinese Medicine] [[论文](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2026.1851610/full)] [[PDF](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2026.1851610/pdf)] [[DOI](https://doi.org/10.3389/fendo.2026.1851610)]
- [*Journal of Clinical and Translational Hepatology*] **Lu et al. 2026: Tongue Image Analysis and Clinical Data Fusion: A Novel Approach for Non-invasive Diagnosis of Metabolic Dysfunction-associated Fatty Liver Disease** 陆晨霞（Chen-Xia Lu）、田川溪（并列第一）以及焦一博、朱辉、余海燕、舒子欣、张凌涵、张家、王兰、郝琦、邹文斌、肖明中、刘成海、何秋阳与通讯作者 Khoo Bee Luan（香港城市大学数字医学研究所）、李晓东（Xiao-Dong Li，湖北省中医院）在 Journal of Clinical and Translational Hepatology… [Institute of Liver Diseases, Hubei Provincial Hospital of Traditional Chinese Medicine，Guang’an men Hospital, China Academy of Chinese Medical Sciences，University of Electronic Science and Technology of China，Hubei Provincial Key Laboratory of Traditional Chinese Medicine for Kidney and Liver Diseases，Hubei Shizhen Laboratory，Department of Biomedical Engineering, City University of Hong Kong，Institute of Digital Medicine, City University of Hong Kong，City University of Hong Kong Futian-Shenzhen Research Institute] [[论文](https://www.xiahepublishing.com/2310-8819/JCTH-2025-00631)] [[DOI](https://doi.org/10.14218/JCTH.2025.00631)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42181845/)]
- [*Health Information Science and Systems*] **ConsTCM: aligning fundus images with constitution differentiation in multimodal language model for Traditional Chinese Medicine** 天津大学纪翔宇、饶国政等提出 ConsTCM，用两阶段监督微调把眼底影像与中医体质辨识对齐到多模态语言模型：先在通用眼底检查数据上做基础微调，再以医院真实自标注病例做面向体质任务的特定微调，并混合已有分类任务与医院数据构建微调集。作者报告相对基线提升 5.6%，消融中相对基础模型在客观评估上提升 47%。 [Tianjin University，Tianjin University of Traditional Chinese Medicine，La Trobe University，Institute of Science Tokyo] [[论文](https://link.springer.com/article/10.1007/s13755-026-00442-1)] [[DOI](https://doi.org/10.1007/s13755-026-00442-1)]
- [*GitHub*] **舌图数字表型分析脚本** 按舌面特征整理可视化分析代码与环境依赖。作者说明关联 6,719 张图的研究，目录只将此处作为工具入口。原始数据、训练权重和作者关系要分别核对。 [[代码](https://github.com/diyupeng0723/TCM-Tongue-Digital-Phenotyping)]
- [*BMC Medical Informatics and Decision Making*] **脉波与语音联合筛查冠心病和心衰** 上海中医药大学等把桡动脉脉搏波当作脉诊，把语音当作闻诊，用来筛查冠心病和心力衰竭。同步记了 553 人，包括健康人、冠心病和心衰，另有 194 人做外部验证。 [[DOI](https://doi.org/10.1186/s12911-026-03518-w)]
- [*Sensors*] **红外热像面部穴位两级定位** 按骨度分寸和中医解剖规则整理多姿态红外面部热像，先检测人脸，再回归穴位位置。 [[DOI](https://doi.org/10.3390/s26144498)]
- [*Journal of Traditional Chinese Medicine*] **空腹过程的寸关尺脉图定量** 51 名健康人在空腹前（第 0 天）、空腹中（第 4 天）和空腹后（第 7 天）采集左寸、右寸和右关脉图，比较与胃肠虚实有关的脉象参数。 [[DOI](https://doi.org/10.19852/j.cnki.jtcm.2026.02.019)]
- [*arXiv*] **白睛异常分割（HD-DinoMoE）** 中医目诊看白睛缺少定量。这篇用分层混合专家网络，在复杂拍摄条件下分割巩膜表面异常。 [[论文](https://arxiv.org/abs/2606.04888)]
- [*Medicine in Novel Technology and Devices*] **基于中医脉诊矩阵的客观脉象分析** 用中医脉诊矩阵做客观脉象分析。文章认为现有脉图定义不完整，客观化标准也不统一。 [[DOI](https://doi.org/10.1016/j.medntd.2026.100429)]
- [*IEEE Journal of Biomedical and Health Informatics*] **可控 Transformer 面诊** 用一个可控的 Transformer，同时做多项中医面诊任务。2026 年发表。 [[DOI](https://doi.org/10.1109/jbhi.2026.3706751)]
- [*Frontiers in Nutrition*] **用舌像研究放化疗期间的营养风险评分** 研究使用 470 名受试者的 672 张舌像，考察能否从图像估计营养风险评分。期刊于 2026 年 1 月在线发表，4 月更正部分作者单位。 [[DOI](https://doi.org/10.3389/fnut.2025.1752250)] [[Europe PMC](https://europepmc.org/article/MED/41601873)] [[更正](https://doi.org/10.3389/fnut.2026.1846974)]
- [*JMIR Bioinform Biotechnol*] **DeepSeek 怎样帮助整理中药成分分析结果** 研究以乌蔹莓为例，介绍 DeepSeek 怎样对质谱检出的成分做功能归类。读者可据此了解数据整理流程，模型给出的分类仍需独立核验。 [[DOI](https://doi.org/10.2196/80539)] [[Europe PMC](https://europepmc.org/article/MED/41511402)]
- [*Sensors (Basel)*] **手部穴位定位如何减少对体表标记的依赖** 研究用手部模板和稀疏图像配准估计穴位位置，讨论不同手形和有限标注下的定位问题。 [[DOI](https://doi.org/10.3390/s26175552)] [[Europe PMC](https://europepmc.org/article/MED/42740172)]
- [*iScience*] **手部穴位与反射区的联合图像识别** MIMO-HAR 同时研究手部穴位和反射区的检测。比较方法时要分别查看点位与区域标签的定义。 [[DOI](https://doi.org/10.1016/j.isci.2026.114938)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41797935/)]
- [*Zhongguo Zhen Jiu*] **用计算机视觉比较不同经验组的艾灸动作** 研究纳入 30 名操作者，按经验分为三组。借助动作采集比较组间差异，关注的是操作评价方法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42744631/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20260311-k0003)]
- [*J Pharmacopuncture*] **韩医脉诊与桡动脉信号结合的研究方案** 作者提出把桡动脉脉搏信号与韩医脉诊结合，研究血管年龄指标。论文报告研究方案，尚不能据此判断效果。 [[DOI](https://doi.org/10.3831/kpi.2026.29.2.155)] [[Europe PMC](https://europepmc.org/article/MED/42368505)]
- [*Front Physiol*] **舌照和临床指标如何用于透析队列研究** 多中心前瞻性研究纳入 506 人，比较舌照中的人工提取特征、深度学习特征和临床变量，研究它们对心血管事件预测的贡献。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41859737/)] [[DOI](https://doi.org/10.3389/fphys.2026.1782190)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12995611/)]
- [*proceedings-article*] **Multimodal TCM Seven-Emotion Recognition: A Three-Modality Joint Consultation Framework Based on LLMs and Cross-Attention Fusion** 该七情识别框架在IEMOCAP的10593个样本上宏观F1为87.6%，再用冻结的大语言模型把神经预测写成中医辨证报告。 [Zhejiang University of Technology] [[DOI](https://doi.org/10.1145/3829441.3829486)]
- [*Comput Biol Chem*] **用标签含义帮助模型同时识别多种舌象** 同一张舌像可能对应多个标签。研究把标签语义与局部图像特征对齐，考察这些信息怎样帮助模型同时识别多种特征。 [[DOI](https://doi.org/10.1016/j.compbiolchem.2025.108735)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41205239/)]
- [*Lecture Notes in Computer Science Medical Image Computing and Computer Assisted Interventi*] **MLLM-Enhanced Region-Aware Bidirectional Evidence-Based Model for Tongue Diagnosis** CycleTCM 将舌体图像拆成七个视角，结合区域特征与多模态模型给出的证据。项目页说明预处理和训练步骤，复现需要自行准备图像和标签。 [[DOI](https://doi.org/10.1007/978-3-032-38098-2_44)] [[代码](https://github.com/NJU-MedAI-Lab/CycleTCM)]
- [*arXiv*] **LingLan多模态辨证大模型** 面向望闻问切多模态数据的中医诊断大模型。与灵兰秘典评测基准（arXiv 2602.01779）不是同一篇 [清华大学深圳国际研究生院] [[论文](https://arxiv.org/abs/2609.25715)]
- [*Integr Med Res*] **卷积神经网络如何在耳部照片中定位穴位** 研究用 39 人的耳部图像评估三个耳穴的定位，并与韩医从业者的标注对照。 [[DOI](https://doi.org/10.1016/j.imr.2025.101226)] [[Europe PMC](https://europepmc.org/article/MED/40988766)]
- [*Chinese Medicine*] **GNN-BERT 的症状–穴位推荐** 用异构图和图神经网络，再配合微调的 BERT，建模症状和穴位的配伍，用来推荐穴位。 [[DOI](https://doi.org/10.1186/s13020-026-01458-1)]
- [*J Tradit Chin Med*] **利用面部关键点研究穴位图像定位** 论文用 MediaPipe 获取 478 个面部关键点，再研究这些点的几何关系如何帮助图像定位。关键点总数与要预测的穴位数不同。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42365420/)] [[DOI](https://doi.org/10.19852/j.cnki.jtcm.2026.03.013)]
- [*arXiv*] **Alpha-TCM: A Nine-Layer Framework for TCM-Guided Multimodal Inference and Structured-Prior Auditing** 提出将语义、多模态采集、质量、知识先验、概率推断、时序更新、决策、语言交互与人工治理分开的九层中医系统架构，并在合成数据上对第1–5层的知识–证据接口做了可复核实验。作者明确这是系统设计与合成原型，不能用于验证中医理论，也不支持临床诊断或治疗主张。 [牛津大学，中国科学院北京纳米能源与系统研究所] [[论文](https://arxiv.org/abs/2610.38754)]
- [*J Adv Res*] **MFF-TDF 舌照与生理指标的多来源融合** 研究把 5,717 个样本的舌照和生理指标一起用于分类。论文列出 MFF-TDF 仓库，数据目录另有同规模的 Tongue-FLD 项目。不同发布包的文件版本仍需核对。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41047021/)] [[DOI](https://doi.org/10.1016/j.jare.2025.10.003)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13316548/)] [[代码](https://github.com/MLDMXM2017/MFF-TDF)]
- [*Studies in Rhythm Engineering Cognitive Neuroscience and Artificial Intelligence*] **AI Tongue Diagnosis: Expert System with LLMs for Abdominal Disease Detection Through Mobile App** 用大语言模型做移动端舌诊专家系统，面向腹部疾病检测。 [[DOI](https://doi.org/10.1007/978-3-032-19966-9_2)]
- [*Comb Chem High Throughput Screen*] **舌像、面像和热成像加入专家经验后，分类结果怎样变化** 研究收集 1,389 人的三种图像，先训练图像分类模型，再通过结构化提示让 Qwen2.5 引入专家经验。论文分别报告不同类别的表现，适合比较哪些类别仍容易误判。 [[DOI](https://doi.org/10.2174/0113862073484389260528213445)] [[Europe PMC](https://europepmc.org/article/MED/42253198)]

</details>

<details>
<summary>2025 · 30</summary>

- [*arXiv*] **TOM: An Open-Source Tongue Segmentation Method with Multi-Teacher Distillation and Task-Specific Data Augmentation** Xie Jiacheng、Zhang Ziyang、Poudel Biplab、Guo Congyu、Yu Yang、An Guanghui、Tang Xiaoting、Zhao Lening、Xu Chunhui 与 Xu Dong 在 arXiv 发布预印本，提出基于多教师知识蒸馏的舌象分割模型 TOM，并引入扩散数据增强。 [[论文](https://arxiv.org/abs/2508.14932)] [[PDF](https://arxiv.org/pdf/2508.14932)]
- [*Biomedical and Environmental Sciences*] **贫血女性舌面图像特征分析与风险筛查模型构建** Hongyuan Fu、Yi Chun、Yahan Zhang 同等贡献，Yongzhi Li 与许家佗通讯。发表于 Biomedical and Environmental Sciences 2025 年 38 卷第 8 期的方法论文，在曙光医院纳入 533 名 20–49 岁女性，用面舌图像颜色与纹理特征筛查贫血。 [上海中医药大学中医学院，上海中医药大学教务处，上海中医药大学中医健康服务协同创新中心，中国航天员科研训练中心航天员健康实验室] [[DOI](https://doi.org/10.3967/bes2025.047)] [[论文](https://www.besjournal.com/en/article/doi/10.3967/bes2025.047)]
- [*Chinese Medicine*] **Liu 等：双中心舌象深度学习中医体质识别模型** Liu、Fan 共同第一、Zhang 通讯在东直门医院与广安门医院前瞻采集 1374 例舌象，融合传统特征与深度特征识别五种体质。摘要与表 5 的准确率印刷不一致，AUC 两处均为 0.948／0.898，须并记。正文未见代码仓库。须与本站 tonguenet、chen2025-tongue-analysis 及其他体质条目区分。 [北京中医药大学生命科学学院，清华大学天津高端装备研究院] [[DOI](https://doi.org/10.1186/s13020-025-01126-w)] [[论文](https://cmjournal.biomedcentral.com/articles/10.1186/s13020-025-01126-w)]
- [*Frontiers in Physiology*] **Chen 等：面向中医辅助诊断的深度学习自动化舌象分析系统** Chen、Chen、Zhou、Zhu、He、Zhang 通讯提出采集硬件、半监督分割、颜色校正和特征分类一体的舌诊系统。临床样本 2,738 例。作者自报 U2net-MT 舌体分割 Dice 0.967；正文未见代码仓库，训练／测试张数未清楚给出。须与本站 tonguenet、TongueDx／TongueDx2 区分。 [四川大学生物医学工程学院，四川省第二中医医院] [[DOI](https://doi.org/10.3389/fphys.2025.1559389)] [[论文](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1559389/full)]
- [*Frontiers in Physiology*] **TongueNet：面向中医舌诊的多模态融合与多标签分类模型（Yang 等）** Yang、Dong、Lin、Lü 通讯提出 TongueNet，融合舌象与文本并对病性、病位做多标签分类。训练使用 Roboflow 汇总的 4,815 张舌象。作者自报病性准确率 89.12%、F1 48.07%；正文未见代码仓库。须区分内蒙古自治区中医医院、内蒙古医科大学与内蒙古大学。 [内蒙古自治区中医医院风湿科，内蒙古医科大学中医学院，内蒙古大学数学科学学院] [[DOI](https://doi.org/10.3389/fphys.2025.1527751)] [[论文](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1527751/full)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40352152/)]
- [*Scientific Reports*] **脉诊机器学习识别妊娠与冠心病** 用 MEMS/CMOS 便携脉诊仪采集健康女性、冠心病女性和孕早期女性的脉图，再用机器学习区分妊娠和冠心病。 [[DOI](https://doi.org/10.1038/s41598-025-19780-3)]
- [*IEEE BIBM 2025*] **用大模型构建中医舌诊本体** 用大语言模型辅助构建中医舌诊本体 [[DOI](https://doi.org/10.1109/bibm66473.2025.11356313)]
- [*Lecture Notes in Electrical Engineering*] **智能脉诊：信号处理与深度学习** 用信号处理和深度学习对中医脉诊信号做健康状态分类。 [[DOI](https://doi.org/10.1007/978-981-95-1999-6_19)]
- [*ICASSP 2025*] **少样本舌诊上下文多任务微调** 舌象到体质直接判别的少样本上下文多任务LLM微调方法 [东北大学] [[DOI](https://doi.org/10.1109/ICASSP49660.2025.10887764)]
- [*International Conference on Digital Transformation and Management*] **多通道桡动脉信号的脉象识别** 用多通道设备采集桡动脉搏动，去噪并提取特征后，用卷积神经网络识别常见脉象。样本量和记录都没有公开。 [[DOI](https://doi.org/10.1145/3795546.3795575)]
- [*Zhongguo Zhen Jiu*] **用深度相机和超声记录研究手法差异** 深度相机记录操作者手部动作，超声记录相应组织运动。研究把两路数据转成可解释特征，适合查阅多设备数据如何配对。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41074510/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20250117-0002)]
- [*Health Inf Sci Syst*] **用对比学习提取舌像特征** 研究比较对比学习和有监督训练得到的图像特征，再把特征用于下游任务，考察人工标签对表征学习的影响。 [[DOI](https://doi.org/10.1007/s13755-025-00365-3)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40821894/)]
- [*Medical Engineering & Physics*] **TPC-GCN：中医脉象分类** 先用改进的 SMOTE 扩充脉象样本，再提取多域特征，用图卷积网络做中医脉象分类。 [[DOI](https://doi.org/10.1016/j.medengphy.2025.104401)]
- [*arXiv*] **TCDiff** 三联级联扩散模型生成高保真多模态中医EHR，并构建**TCM-SZ1**基准数据集 [[论文](https://arxiv.org/abs/2508.01615)]
- [*Front Physiol*] **把骨度分寸约束用于背部穴位定位** 模型引入骨度分寸提供的相对位置约束，研究传统测量方法与视觉网络如何配合。 [[DOI](https://doi.org/10.3389/fphys.2025.1662104)] [[Europe PMC](https://europepmc.org/article/MED/40933308)]
- [*Digit Health*] **SSC-Net 同时分割舌体和识别舌象标签** 研究在自建的 BUCM 图像集上联合训练舌体分割和多标签分类。两项任务分别回答舌体在哪里、图中有哪些特征。 [[DOI](https://doi.org/10.1177/20552076251343696)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40416075/)]
- [*Spectrochim Acta A Mol Biomol Spectrosc*] **用高光谱与质谱数据判别西洋参产地** 研究融合两种测量数据，并分析哪些波长影响分类结果。适合比较单一来源和多来源特征在药材溯源中的作用。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40120454/)] [[DOI](https://doi.org/10.1016/j.saa.2025.126066)]
- [*J Clin Med*] **用脑活动、脉搏和心电信号研究功能性消化不良辨证** 研究方案拟将脑活动、脉搏波、皮肤电反应和心电图与韩医师辨证结果配对，用于开发预测算法。文章说明计划如何采集和比较信号，未报告模型准确率。 [[DOI](https://doi.org/10.3390/jcm14041072)] [[Europe PMC](https://europepmc.org/article/MED/40004602)] [[期刊](https://www.mdpi.com/2077-0383/14/4/1072)]
- [*Integr Med Res*] **神经信号和脉搏信号怎样帮助研究韩医辨证** 这篇讨论文章关注不同医生对同一证候判断不一致的问题，讨论神经和脉搏信号能否提供可重复测量的信息。阅读时应区分作者提出的方向与引用研究的结果。 [[DOI](https://doi.org/10.1016/j.imr.2025.101257)] [[Europe PMC](https://europepmc.org/article/MED/41103915)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41103915/)]
- [*IEEE J Biomed Health Inform*] **HPA-UNet 如何细化舌体边缘** 研究先用改进的 U 形网络定位舌体，随后修正边缘。复现时可分别检查网络输出和后处理的贡献。 [[DOI](https://doi.org/10.1109/jbhi.2024.3446623)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39163187/)]
- [*Front Physiol*] **GA-TongueNet 的复杂背景舌体分割** 研究如何从带有嘴唇、面部和环境背景的图像中分出舌体，比较多种卷积与 Transformer 分割网络。应按分割指标理解结果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40630393/)] [[DOI](https://doi.org/10.3389/fphys.2025.1617647)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12234555/)]
- [*IEEE J Biomed Health Inform*] **背部图像特征不明显时如何评估定位** 作者用自注意力网络提取整体图像特征，研究背部可见标志较少时的定位问题。 [[DOI](https://doi.org/10.1109/jbhi.2024.3511128)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40030421/)]
- [*J Imaging*] **如何对齐红外和可见光图像中的穴位标注** 研究比较双摄像头图像的配准流程，关注跨视角对齐及不同标注者的差异。 [[DOI](https://doi.org/10.3390/jimaging11110388)] [[Europe PMC](https://europepmc.org/article/MED/41295105)]
- [*Zhongguo Zhen Jiu*] **腹部图像中的多任务定位研究** 论文用多任务卷积网络研究腹部图像的标志点与定位任务。适合与手部、耳部等不同图像场景对读。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40097227/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20240207-0003)]
- [*BMC Complement Med Ther*] **用深度学习监测针具图像的研究** 论文使用 192 张商业图库图像和 73 张临床图像研究自动监测。评估时要分开考虑两类图像的来源和画面差异。 [[DOI](https://doi.org/10.1186/s12906-025-04853-7)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40102810/)]
- [*J Multidiscip Healthc*] **怎样比较脉搏波形分组和医师判断** 研究用无监督聚类把相似的腕部脉搏波形分到一起，再与医师的判断对照，并分别报告左右手的结果。 [[DOI](https://doi.org/10.2147/jmdh.s551150)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41368438/)]
- [*ILIVER*] **舌照与临床资料的多模态分组研究** 横断面研究在 1,073 名代谢相关脂肪肝患者中比较两个冠心病分组，其中一组仅 131 人。解读模型结果时需考虑样本不均衡。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41054419/)] [[DOI](https://doi.org/10.1016/j.iliver.2025.100181)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12496237/)]
- [*Digit Health*] **结合面部与舌像特征研究失眠程度** 作者记录 594 名慢性失眠患者的面部和舌像特征，用六种监督学习方法研究严重程度分级。比较时要看特征如何筛选和合并。 [[DOI](https://doi.org/10.1177/20552076251393331)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41312144/)]
- [*Front Physiol*] **比较五种 YOLOv11 模型的耳部关键点检测** 研究比较从小到大的五种 YOLOv11 模型，考察耳部照片上的关键点定位。可从同一任务比较模型规模与定位误差。 [[DOI](https://doi.org/10.3389/fphys.2025.1629238)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40708787/)]
- [*Journal of Imaging*] **TococoNet 用卷积网络校正舌像偏色** 同一舌像在不同拍摄条件下颜色会变。研究模拟五种常见偏色，用编码器和解码器融合不同尺度的图像特征，再比较校正前后的色差。 [[DOI](https://doi.org/10.3390/jimaging11110381)] [[Europe PMC](https://europepmc.org/article/MED/41295098)]

</details>

<details>
<summary>2024 · 18</summary>

- [*IEEE ECBIOS*] **高血压的中医面色分类** 建立用于高血压的中医面色分类模型。 [[DOI](https://doi.org/10.1109/ecbios61468.2024.10885481)]
- [*Digital Chinese Medicine*] **面色与体型的中医体质图像辨识** 给健康人拍全身站立照，按中医体质量表标上体质。面色和体型用颜色空间和局部二值模式提取，全身图像再用双分支网络提取深度特征，合在一起用随机森林辨认体质。准确率 0.842，精确率 0.868，F1 0.790。 [[DOI](https://doi.org/10.1016/j.dcmed.2024.09.002)]
- [*Bioengineering*] **面向糖尿病的中医脉诊卷积神经网络** 整理脉诊信号供卷积神经网络使用，以提高中医脉诊判断糖尿病的一致性。脉诊长期依赖指下感觉，重复性差。 [[DOI](https://doi.org/10.3390/bioengineering11060561)]
- [*IEEE ITNEC*] **统计特征与 MobileViT 的中医面色分类** 用统计特征和 MobileViT 做中医面色自动分类。 [[DOI](https://doi.org/10.1109/itnec60942.2024.10733073)]
- [*IEEE J Biomed Health Inform*] **皮肤电导信号能否区分穴位与非穴位** 研究使用机器学习比较两类采样位置的皮肤电导信号，考察分类表现及其适用范围。 [[DOI](https://doi.org/10.1109/jbhi.2024.3378211)] [[Europe PMC](https://europepmc.org/article/MED/38498747)]
- [*Sensors (Basel)*] **S5Utis 不同拍摄条件下的舌体分割** 研究同时利用浅层纹理和深层语义信息，在患者与医务人员拍摄的不同来源图像上检查分割效果。适合查找真实场景的图像质量问题。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39000825/)] [[DOI](https://doi.org/10.3390/s24134046)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244372/)]
- [*HKBU doctoral thesis*] **Research and Development of Smartphone Tongue Imaging Technologies for Traditional Chinese Medicine Telehealth** 王之纯的博士论文研究如何用智能手机采集舌象，用于远程中医服务。校方记载导师为张世平，授予学位日期为 2024 年 8 月 28 日。 [香港浸会大学] [[HKBU](https://scholars.hkbu.edu.hk/en/studentTheses/research-and-development-of-smartphone-tongue-imaging-technologie/)]
- [*Front Neurorobot*] **比较解剖标志与姿态估计两种图像定位方法** 论文比较两类图像定位思路，其中一种使用针对姿态估计优化的卷积网络，在手臂和手部图像上研究五个目标点。 [[DOI](https://doi.org/10.3389/fnbot.2024.1484038)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39624458/)]
- [*Digit Health*] **RTC_TongueNet 在两套图像上的舌体分割对比** 论文在两套数据上比较改进的 DeepLabV3 和 FCN、U-Net、LRASPP 等方法。核对结果时可以分开看两个数据集。 [[DOI](https://doi.org/10.1177/20552076241242773)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38550262/)]
- [*Front Physiol*] **舌照与临床信息联合分析糖尿病足的研究** 研究纳入 391 人，其中 267 人为糖尿病足患者。论文比较舌照、临床信息和两者结合的分类表现，配套数据页列出可用的数值特征。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39691096/)] [[DOI](https://doi.org/10.3389/fphys.2024.1473659)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11649646/)] [[数据](https://doi.org/10.57760/sciencedb.17163)]
- [*Chin J Integr Med*] **舌图像特征与超声分组的对照研究** 研究以超声检查分组，标注者在不了解其他临床信息的情况下记录舌图特征。阅读时可查样本纳入、清洗和盲法标注的区别。2023 年在线，按 2024 年卷期收录。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38051474/)] [[DOI](https://doi.org/10.1007/s11655-023-3616-1)]
- [*Data Brief*] **NB-TCM-CHM 中药果实图像与分类实验** 数据论文介绍中药果实图像的收集和专家标注。其中一组含 20 类、3,384 张网络图片，复用前需核查图像来源和许可。 [[DOI](https://doi.org/10.1016/j.dib.2024.110405)] [[Europe PMC](https://europepmc.org/article/MED/38698802)]
- [*Technol Health Care*] **拍摄后如何自动检查舌像质量** 研究把伸舌是否充分等采集问题纳入质量判断，使用迁移学习训练 ResNet34。它检查照片是否适于后续分析。 [[DOI](https://doi.org/10.3233/thc-248018)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38759050/)]
- [*Sheng Wu Yi Xue Gong Cheng Xue Za Zhi*] **耳部图像如何自动划分区域** 研究把耳廓检测、解剖结构分割和区域划分分别处理。适合与仅预测关键点的方法比较标注需求。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38403611/)] [[DOI](https://doi.org/10.7507/1001-5515.202309010)]
- [*Chin J Integr Med*] **舌、面、脉和问卷信息在哪一步合并更合适** 研究采集 540 人的舌像、面像、脉搏波和健康信息。先融合特征再分类，在这项研究中比先各自分类再合并结果表现更好。文章于 2022 年在线发表，2024 年刊出。 [[DOI](https://doi.org/10.1007/s11655-022-3541-8)] [[Europe PMC](https://europepmc.org/article/MED/36374441)]
- **Chinese-LLaVA-Med** 基于 LLaVA 架构的中文医学多模态大模型，支持中文医学影像问答，配套 llava-med-zh-eval 评测集与开源 7B 权重 [[代码](https://github.com/BUAADreamer/Chinese-LLaVA-Med)]
- [*Curr Med Imaging*] **在二维手部照片中比较两种穴位定位网络** 论文比较 HRNet 和 ResNet 在手部图像中的定位表现，为韩医视觉标注研究提供对照。 [[DOI](https://doi.org/10.2174/0115734056315235240820080406)] [[Europe PMC](https://europepmc.org/article/MED/39592902)]
- [*Technol Health Care*] **从 1,149 张舌像提取特征研究中医体质分类** 研究从舌像提取 45 项特征，比较五种机器学习方法后，将部分模型组合起来。适合和直接使用原始图像的研究对照，比较数据准备方式。 [[DOI](https://doi.org/10.3233/thc-240128)] [[Europe PMC](https://europepmc.org/article/MED/38875060)]

</details>

<details>
<summary>2023 · 9</summary>

- [*Frontiers in Physiology*] **Shi 等：基于舌象的肺癌风险预警模型** Shi、Guo（共同第一）、Chun、Liu、Liu、Tu、Xu 通讯用 TFDA-1 舌象对 862 名参与者建立肺癌风险预警模型。仅用舌象时随机森林准确率 0.679±0.048、AUC 0.752±0.051，为作者自报；数据因项目保密不公开。须与本站其他舌诊条目区分，不修改人物页 person-xu-jiatuo。 [上海中医药大学实验教学中心，上海中医药大学基础医学院，上海中医药大学附属龙华医院] [[DOI](https://doi.org/10.3389/fphys.2023.1154294)] [[论文](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2023.1154294/full)]
- [*BMC Complementary Medicine and Therapies*] **桡动脉脉搏波识别多囊卵巢综合征** 用桡动脉脉搏波参数和机器学习区分多囊卵巢综合征与健康人，共 459 名受试者，用来把中医脉诊客观化。 [[DOI](https://doi.org/10.1186/s12906-023-04249-5)]
- [*Phenomics*] **仿生设备采集中医脉象的规程** 给出用仿生脉诊设备把中医脉象信息数字化采集的规程。 [[DOI](https://doi.org/10.1007/s43657-023-00104-2)]
- **XrayGLM** 会看胸部X光片的中文多模态医学大模型 [澳门理工大学] [[代码](https://github.com/WangRongsheng/XrayGLM)]
- [*Front Med Technol*] **日本汉方舌诊教学中的颜色判断测试** 研究使用 20 道共同考题，分析 107 名医疗专业人员与 56 名学生的作答，比较他们判断舌色的情况。 [[DOI](https://doi.org/10.3389/fmedt.2023.1050909)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36993786/)]
- [*Front Bioeng Biotechnol*] **中药材图像识别怎样结合卷积与注意力机制** 研究把 ACMix 模块接入 ConvNeXt，对图像做数据增强，并比较不同深度的网络在中药材分类中的表现。论文关注的是照片分类，实物质量还需另行检验。 [[DOI](https://doi.org/10.3389/fbioe.2023.1199803)] [[Europe PMC](https://europepmc.org/article/MED/37545883)]
- [*Biomed Opt Express*] **用双注意力网络研究手部图像定位** 论文将手部检测与热图定位结合。比较模型时可以分别考察手部区域检测和区域内点位识别的误差。 [[DOI](https://doi.org/10.1364/boe.501663)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38021119/)]
- [*Int J Numer Method Biomed Eng*] **背部定位怎样结合先验信息和图像特征** 研究以 Keypoint R-CNN 为基础，引入通道与空间注意力，考察先验信息对定位结果的影响。 [[DOI](https://doi.org/10.1002/cnm.3776)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37776042/)]
- [*Zhen Ci Yan Jiu*] **结合视频与姿态传感器识别针刺动作** 研究比较两名资深人员和三名青年人员的操作记录，融合视频动作特征与传感器信号。评估时要留意操作者人数。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38146251/)] [[DOI](https://doi.org/10.13702/j.1000-0607.20221145)]

</details>


<a name="catalog-topic-3"></a>

## RAG / 知识图谱（98）

检索和医案、方剂图谱

<details>
<summary>2026 · 36</summary>

- **Lowryyyy/Guizhi-Tang-Heterogeneous-Graph-Learning** 面向桂枝汤等精选归类中医知识图谱的异构图学习基准研究数据与分析代码仓库。 [Lowryyyy] [[代码](https://github.com/Lowryyyy/Guizhi-Tang-Heterogeneous-Graph-Learning)]
- [*Research Square（预印本）*] **Ma N 等：基于大语言模型技术的蒙医用药知识图谱构建与评估（Research Square 预印本）** Ma Ning、Liu Liang、Wang Tong、Ao Yunlong、Lv Fenglong、Li Jiaqi 在预印本平台 Research Square 发布的研究（DOI 10.21203/rs.3.rs-10931425/v1，发布日期2026-12-14，CC BY 4.0），作者单位为包头医学院及包头医学院第一附属医院。 [包头医学院，包头医学院第一附属医院] [[预印本](https://www.researchsquare.com/article/rs-10931425/v1)] [[DOI](https://doi.org/10.21203/rs.3.rs-10931425/v1)] [[PDF](https://www.researchsquare.com/article/rs-10931425/latest.pdf)]
- **zskyai/RLHGT** 基于强化学习引导异构图 Transformer（RLHGT）的中药成分-药材-靶点关联预测开源代码仓库。 [zskyai] [[代码](https://github.com/zskyai/RLHGT)]
- [*Chinese Journal of Integrative Medicine*] **Xu et al. 2026: Dual-Model Collaboration with Consistency Calibration for Intelligent Acupuncture Prescription Recommendation** 徐毅初（Yi-chu Xu）、彭晓倩、文静、王欣瑜、夏有兵、徐天成、杨涛与通讯作者胡孔法（Kong-fa Hu）在 Chinese Journal of Integrative Medicine 发表研究，提出用于智能针灸处方推荐的双模型协同与一致性校准方法 DM3C。 [School of Artificial Intelligence and Information Technology, Nanjing University of Chinese Medicine，Key Laboratory of Acupuncture and Medicine Research of Ministry of Education, Nanjing University of Chinese Medicine，Jiangsu Provincial Research Institute of Chinese Medicine Schools，Jiangsu Collaborative Innovation Centre for TCM Oncology Prevention and Treatment，Jiangsu Engineering Research Centre for Development and Application of External TCM，Tang Zhongying Centre for TCM Epidemic Disease Research, Nanjing University of Chinese Medicine] [[论文](https://link.springer.com/article/10.1007/s11655-026-4182-0)] [[DOI](https://doi.org/10.1007/s11655-026-4182-0)]
- [*中医杂志*] **吴文俊等 2026：冠心病中西医结合智能辅助诊疗系统的构建框架与实施路径** 吴文俊、王新陆、于瑞、李一卓、卫靖靖、李彬、许玉龙与朱明军（邮箱 zhumingjun317@163.com）在《中医杂志》发表论文，提出冠心病中西医结合智能辅助诊疗系统的构建框架与实施路径。 [河南中医药大学第一附属医院心脏中心，河南省中医药科学院心血管疾病研究所，中西医防治重大疾病河南省协同创新中心，河南中医药大学第一临床医学院，河南中医药大学信息技术学院] [[论文](https://zzyz.cbpt.cnki.net/portal/journal/portal/client/paper/b6131b5bfe459f39449dd2a6c174ac68)] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.22.005)]
- [*JMIR AI*] **儿童流感中成药知识图谱增强问答系统（KG+LLM）** 中国中医科学院中医临床基础医学研究所 Haoyuan Li、Guozhen Zhao 等与北京中医药大学针灸推拿学院合作，提出面向儿童流感中成药推荐的知识图谱增强问答系统，通讯作者为 Nannan Shi。页面作者名单为英文，未擅自音译中文名。该工作已于2026年11月13日正式发表于 JMIR AI 第5卷，DOI 为 10.2196/101648。 [China Academy of Chinese Medical Sciences，Beijing University of Chinese Medicine] [[论文](https://ai.jmir.org/2026/1/e101648)] [[DOI](https://doi.org/10.2196/101648)] [[预印本](https://doi.org/10.2196/preprints.101648)]
- [*AI Evidence-Based Medicine*] **Yaobao: An evidence-based Chinese patent medicine assistant based on large language models and multi-source datasets** Yingqiao Zhang、Zeming Li、Hiufung Yip、Bo Han、Zhenfeng Wu、Aiping Lyu（通讯）与 Lu Zhang（通讯）在 AI Evidence-Based Medicine 发表 Original Article，介绍中成药知识助手 Yaobao。 [Hong Kong Baptist University，Jiangxi University of Chinese Medicine] [[论文](https://www.ovid.com/jnls/aiebm/fulltext/10.1097/ai9.0000000000000030~yaobao-an-evidence-based-chinese-patent-medicine-assistant)] [[DOI](https://doi.org/10.1097/ai9.0000000000000030)]
- [*计算机工程与应用*] **ReTCM：融合反思机制与检索增强生成的中医问诊模型（向洋等）** 西南科技大学向洋、李理、韩东轩、苑中旭在《计算机工程与应用》发表ReTCM。论文提出融合中医知识图谱、对齐理论–证候–治疗过程的三层外部知识库、检索增强生成与证据驱动反思机制，用于中医问诊，以减少幻觉与推理偏差。作者报告其在ROUGE-L、METEOR、FactScore和CMB上优于多种基线，并称在CMB上较HuangDI和GPT-4o分别提高5.8和6。 [西南科技大学，四川省工业自主可控人工智能工程技术研究中心，中国科学技术大学] [[论文](http://cea.ceaj.org/CN/10.3778/j.issn.1002-8331.2601-0109)] [[DOI](https://doi.org/10.3778/j.issn.1002-8331.2601-0109)]
- [*世界科学技术-中医药现代化*] **基于 Agent 前后处理技术中医问诊模型幻觉的研究（松果问诊）** 《世界科学技术-中医药现代化》刊发研究，以团队自研“松果问诊”模型为对象，构建基于 Agent 的前后双阶段方法，试图降低中医智能问诊大模型的幻觉并提高糖尿病领域的辨证准确性与可解释性。官方摘要页写明：前处理用知识蒸馏（教师模型 LLaMA2-70B、学生模型 DeepSeek-LLM-7B）结合中医十问歌采集症状。 [[论文](http://author.wst.ac.cn/zyyxdh/article/abstract/20260103001)]
- [*BMC Bioinformatics*] **LLM-H2G：融合大模型语义的超图对比学习草药–疾病关联预测（Zhang 等）** Zhang、Yin、Wu、Yao、Yang、Cui、Li、Hu Pengwei、Hu Lun 提出 LLM-H2G，把草药、化合物、蛋白质和疾病放入增强异构超图，用大模型对实体名做语义编码，再以 InfoNCE 目标与结构表示对齐。 [中国科学院新疆理化技术研究所，中国科学院大学，新疆师范大学计算机科学技术学院] [[DOI](https://doi.org/10.1186/s12859-026-06652-4)] [[论文](https://link.springer.com/article/10.1186/s12859-026-06652-4)]
- **DataClinicTCM/ZhongyaoChat** ZhongyaoChat 开源可溯源 GraphRAG 平台，面向中医药文献挖掘与循证问答。 [DataClinicTCM] [[代码](https://github.com/DataClinicTCM/ZhongyaoChat)] [[主页](https://dataclinictcm-zhongyaochat.share.connect.posit.cloud/)]
- [*GitHub*] **中医药知识图谱问答与科普生成工具** 用图数据库组织中医药知识，再通过检索为回答和科普草稿提供材料。可用于检查生成内容与检索材料的一致性。 GitHub 元数据未标明许可。 [Wbbbbjikjgo] [[代码](https://github.com/Wbbbbjikjgo/TCM-Knowledge-Graph)]
- [*Communications in Computer and Information Science (Springer)*] **Hybrid Retrieval + Re-ranking TCM Prescription Generation** 混合检索+重排序增强LLM的中医处方生成（Springer CCIS会议论文） [齐鲁工业大学，Shandong University，Shandong Academy of Sciences，山东中医药大学] [[论文](https://doi.org/10.1007/978-981-92-3563-6_21)]
- **Able034/TCMSeek-Web-Frontend** TCMSeek 中医药数据平台前端开源仓库，支持中医知识图谱检索与 AI 辅助分析。 [Able034] [[代码](https://github.com/Able034/TCMSeek-Web-Frontend)]
- [*中医杂志*] **李新龙等 2026：从疾病“模糊性与精确性”再议病证结合模式下中医智能辨证的思路** 李新龙、王速临、闫东宁、赵欣然与张根明（邮箱 zhanggenming@163.com）在《中医杂志》发表论文，讨论病证结合模式下中医智能辨证的思路。期刊官方文章页摘要提出：症状信息的模糊性在缺乏约束的症证直接推理中易被放大，传统中医疾病概念难以作为高稳定性先验。 [北京中医药大学东直门医院，国家中医药管理局中医师资格认证中心，北京中医药大学东方医院] [[论文](https://zzyz.cbpt.cnki.net/portal/journal/portal/client/paper/8ec65e47df61cdcdb030992d9e33bbfe)] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.07.001)]
- [*BMC Medical Informatics and Decision Making*] **将韩医院电子病历转换到 OMOP CDM：方法与意义** Park、Lee 通讯等把圆光大学光州韩医院电子病历转到 OMOP CDM 5.3，建成含 88,449 名患者的 WKTKM 库，并为韩医药特有概念扩展 KIOM 术语。患者数据不能公开；ETL 代码在 GitHub，映射规则在补充材料。这是方法学概念验证，不是疗效试验。许可为 CC BY 4.0。 [韩国韩医学研究院，韩国韩医药振兴院韩医药大数据中心，庆熙大学姜东医院，圆光大学韩医学院] [[DOI](https://doi.org/10.1186/s12911-026-03418-z)] [[论文](https://bmcmedinformdecismak.biomedcentral.com/articles/10.1186/s12911-026-03418-z)] [[代码](https://github.com/ManYoungPark/KCDM_OMOP)]
- [*GitHub*] **中药处方推荐研究原型** 项目说明如何连接药材、方剂、症状和证型信息，并用语言模型生成候选建议。这里只收录研究方法，未验证临床适用性。 GitHub 元数据未标明许可。 [xiamhshuamg] [[代码](https://github.com/xiamhshuamg/Traditional-Chinese-Medicine-Q-A-System)]
- [*Health Information Science and Systems*] **LDComKG: an LLM-powered dual-enhanced framework for community-aware knowledge graph completion in traditional Chinese medicine** 南京中医药大学曾星、王紫妍、柴静娴等提出 LDComKG，用大语言模型从中医古籍非结构化文本中自动抽取实体与关系以构建知识图谱，再结合 Leiden 社区发现和 GraphSAGE 节点表示，用于链接预测与图谱补全。作者报告在标注的古代医籍数据集上，GPT-4o-mini 配置下准确率 93.33%、F1 93.69%、AUC 95。 [Nanjing University of Chinese Medicine，Nanjing Hospital of Chinese Medicine affiliated to Nanjing University of Chinese Medicine] [[论文](https://link.springer.com/article/10.1007/s13755-026-00429-y)] [[DOI](https://doi.org/10.1007/s13755-026-00429-y)]
- [*Frontiers in Medicine*] **靳三针知识图谱问答 (Jin San Zhen KG-QA)** 靳三针针灸流派知识图谱+大模型问答工具 [广州中医药大学] [[DOI](https://doi.org/10.3389/fmed.2026.1755583)]
- [*兰州大学学报(医学版)*] **融合知识图谱与大语言模型的中医证据构建方法** 张雪芹、文天才等从数智循证视角提出融合知识图谱与大语言模型的中医多源证据结构化、分级整合与动态更新方法，并在既有证据生态系统平台上作可行性说明。 [中国中医科学院] [[DOI](https://doi.org/10.13885/j.issn.2097-681X.T20260017)] [[论文](https://cjournal.hep.com.cn/1000-2812/CN/10.13885/j.issn.2097-681X.T20260017)]
- [*IEEE BigComp 2026*] **知识图谱增强的中医问答大模型** 用知识图谱增强大模型的中医问答，补辨证推理并降低多源数据带来的幻觉 [燕山大学，福建中医药大学，暨南大学] [[DOI](https://doi.org/10.1109/bigcomp68355.2026.00029)]
- [*Frontiers in Medicine*] **树状自反思检索中医问答** 树状组织语料+自反思检索的中医 QA 方法（Frontiers in Medicine 2026） [澳门科技大学] [[DOI](https://doi.org/10.3389/fmed.2026.1752778)]
- [*arXiv*] **TCMaster: Confidence-Aware Querying and Workload-Guided Physical Design for Multi-Source Traditional Chinese Medicine Knowledge Graphs** 清华大学、北京中医药大学与广东省中医药省实验室陈峥等提出面向多源中医药知识图谱的置信查询与物理设计方法 TCMaster，整合药典、方剂、分子数据和大模型抽取的微语义，构建约22.1万实体、72.3万条基础边的属性图，并在边上来源置信度约束下重写 Cypher 查询。作者报告在 Neo4j 上的检索加速，以及图谱检索使 TCMbench 问答准确率提高20。 [清华大学，北京中医药大学，广东省中医药省实验室] [[论文](https://arxiv.org/abs/2609.25712)]
- [*Journal of King Saud University - Computer and Information Sciences*] **TCMKG: Knowledge-Grounded question answering in Traditional Chinese Medicine via dynamic prompt evolution framework** TCMKG在新安医案上用专家引导提示抽取实体，建成含37192个实体、130030条关系的中医知识图谱，信息抽取精确率0.89、召回率0.88、F1为0.88。 [Anhui University of Traditional Chinese Medicine，Hefei University] [[DOI](https://doi.org/10.1007/s44443-026-00743-1)]
- [*Digital Chinese Medicine*] **TCM-HyperRAG** 用高阶知识超图增强中医疾病诊断和处方推荐，并把可追溯证据交给骨干大模型 [[DOI](https://doi.org/10.1016/j.dcmed.2026.08.004)]
- [*Frontiers in Medicine*] **TCM-DiffRAG** 通用知识图谱 + 个性化知识图谱 + CoT 的辨证推理 RAG 框架 [Guangdong Institute of Intelligence Science and Technology, Zhuhai，Hangzhou Ganzhicao Technology Co., Ltd，BoardWare Information System Limited] [[正式发表](https://doi.org/10.3389/fmed.2026.1804478)] [[论文](https://arxiv.org/abs/2602.22828)] [[代码](https://github.com/LiJianmin6706/Tcm_Diff_RAG)]
- [*Frontiers in Pharmacology*] **TCM-CoT-RAG** 面向中医风湿病临床决策的检索增强系统，用思维链约束专家式推理，降低大模型幻觉 [[DOI](https://doi.org/10.3389/fphar.2026.1884526)]
- [*Chin Med*] **神农膳食 ShenNongDiet 如何检索药膳依据** 研究将药膳书籍整理成知识图谱，用图谱推理和语义检索寻找候选依据，同时记录食材搭配限制。 [[DOI](https://doi.org/10.1186/s13020-026-01505-x)] [[Europe PMC](https://europepmc.org/article/MED/42649519)]
- [*GitHub*] **SC-DHG** 用超图方法研究中药和疾病之间的关联。代码与复现实验数据分开发布，评测前请核对固定负样本和所用数据版本。 [[代码](https://github.com/wudachui3215-glitch/SC-DHG)] [[数据集](https://doi.org/10.5281/zenodo.21438148)]
- [*Int J Biol Macromol*] **LLM-HTI 如何把中药知识图谱用于关联预测** 研究把中西医知识图谱与大模型表示结合，预测药材和生物大分子之间的候选关联。图谱预测仍需实验验证。 [[DOI](https://doi.org/10.1016/j.ijbiomac.2026.154371)] [[Europe PMC](https://europepmc.org/article/MED/42705563)]
- [*Neural Networks*] **LLM-SDaT** 把知识注入大模型，用于中医辨证 [浙江大学] [[DOI](https://doi.org/10.1016/j.neunet.2026.108812)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41830874/)]
- [*世界科学技术-中医药现代化*] **KG-IMHRE（赵炳南流派可解释多跳检索增强问答）** 以赵炳南皮肤科流派知识图谱为库，用子图挖掘和动态检索语句引导大模型做可解释多跳问答。流派测试基准上选择题 85.2、问答题 45.78、总分 73.38，问答题专家评分 4.2。 [中国中医科学院中医药信息研究所] [[DOI](https://doi.org/10.11842/wst.20250706001)]
- [*ISBCB 2026*] **GraphRAG-TCM: A Hybrid Retrieval-Augmented Generation System for Traditional Chinese Medicine Clinical Decision Support** Wang、Ren 等在 ISBCB 2026 提出面向中医临床决策支持的混合检索增强系统，结合向量检索、词法检索与知识图谱遍历。篇目与作者信息核验自 Crossref 与 DOI 登记。 [河南工学院，中医药广东省实验室] [[DOI](https://doi.org/10.1145/3820664.3820702)] [[论文](https://dl.acm.org/doi/10.1145/3820664.3820702)]
- [*proceedings-article*] **Construction of a Knowledge Graph for Functional Specification Standards of Traditional Chinese Medicine Information Systems Based on Large Language Models** 作者以中医药信息学会22份中医信息系统功能规范团体标准为语料，用CRISPE框架约束提示，让DeepSeek抽取实体和关系并加规则约束来建知识图谱。 [Hubei University of Chinese Medicine] [[DOI](https://doi.org/10.1145/3833450.3833480)]
- [*International Conference on Optics, Electronics, and Communication Engineering (*] **A knowledge-enhanced prescription generation model for TCM syndrome differentiation via multilevel memory retrieval** 该处方生成模型用加权BM25检索相似病例，并接入《本草纲目》药物知识图谱以及十八反、十八畏，再把检索结果交给大语言模型，实验在CCL2025中医基准上进行。 [Chengdu Medical College，First Affiliated Hospital of Chengdu Medical College] [[DOI](https://doi.org/10.1117/12.3123588)]
- [*Journal of Visualized Experiments*] **A Study on An Intelligent Diagnosis and Treatment Assistant System For Acupuncture in Diminished Ovarian Reserve Based on A Knowledge Graph** 作者用大语言模型加人工标注，从82部针灸文献和临床数据中建成含16558个实体、80084条关系的图谱；在90例卵巢储备功能减退患者中，系统辨证与专家的一致率为86.7%。 [Nanjing University of Chinese Medicine，Xuzhou Medical College，Nanjing General Hospital of Nanjing Military Command，Nanjing University] [[DOI](https://doi.org/10.3791/71182)]

</details>

<details>
<summary>2025 · 36</summary>

- [*Journal of Translational Medicine*] **DHerbKB：面向慢性肾脏病饮食管理与毒性中药控制的知识库** Wang、Yuan 通讯、Chen 通讯等构建 DHerbKB，整合慢性肾脏病饮食原则与毒性中药信息，并提供在线推荐系统。纳入 8,725 种食物营养数据和多类毒性中药条目。128 次非专业用户评估为作者自报的可用性检查。系统地址为 https://dherbkb.hywanglab.org.cn/。许可为 CC BY-NC-ND 4.0。 [北京中医药大学王琦书院、国家中医体质与治未病研究院，北京中医药大学中医学院，南京中医药大学人工智能与信息技术学院，河海大学计算机与软件学院，中国中医科学院中药研究所，北京大学第一医院肾内科，浙江中医药大学附属宁波市中医院，香港大学玛丽医院肾脏科] [[DOI](https://doi.org/10.1186/s12967-025-07178-8)] [[论文](https://translational-medicine.biomedcentral.com/articles/10.1186/s12967-025-07178-8)] [[系统](https://dherbkb.hywanglab.org.cn/)]
- [*arXiv*] **TCM-HEDPR: A Hierarchical Structure-Enhanced Personalized Recommendation Model for Traditional Chinese Medicine Formulas Based on KG Diffusion Guidance** Zhang ChaoBo 与 Tan Long 在 arXiv 发布预印本，提出基于知识图谱扩散引导的层级结构增强中医方剂个性化推荐模型 TCM-HEDPR。官方摘要写明：作者用患者个性化提示序列预训练症状表示，并采用面向提示的对比学习做数据增强；用知识图谱引导的同构图扩散方法结合自注意力，以全局捕捉症状与药物的非线性关系。 [[论文](https://arxiv.org/abs/2509.23560)] [[PDF](https://arxiv.org/pdf/2509.23560)]
- [*上海中医药杂志*] **融合大语言模型与知识图谱的抑郁症中西医结合智能问答系统** 谭平、刘惠娜通讯、韦昌法通讯。发表于《上海中医药杂志》2025 年 59 卷第 7 期的方法论文，把《抑郁症中西医结合诊疗指南》做成 303 个实体、436 条关系的 Neo4j 知识图谱，再用模板匹配与 ChatGLM4 生成可溯源回答。20 道问题的 5 位专家总体评分为模板匹配 64.25、单独 ChatGLM4 80.25、融合系统 83.63。 [湖南中医药大学信息科学与工程学院，湖南中医药大学医学院，湖南省智慧中医工程技术研究中心] [[DOI](https://doi.org/10.16305/j.1007-1334.2025.z20240925004)] [[论文](https://shzyyzz.shzyyzz.com/zh/article/doi/10.16305/j.1007-1334.2025.z20240925004/)]
- [*世界科学技术-中医药现代化*] **阿尔茨海默病指南知识库问答（ChatGLM3）** 用 LangChain 把 ChatGLM3-6B 接到本地库，库含中国中西医结合学会、中华医学会认证的阿尔茨海默病诊疗指南、规范和教科书。相对裸 ChatGLM3-6B，事实准确性 Win 88.09%、完整性 Win 85.71%。 [湖南中医药大学信息科学与工程学院] [[DOI](https://doi.org/10.11842/wst.20240329007)]
- [*世界科学技术-中医药现代化*] **监督微调结合检索增强的中医知识问答** 以 ChatGLM3 为基座，用 PissA 做监督微调并接 RAG。文中模型 BLEU 14.5830、ROUGE-1 34.6730；接入 RAG 后中医题库推理 F 值 0.6398，高于 ChatGLM3 基线 0.2654。 [南京中医药大学人工智能与信息技术学院，南京大学信息管理学院，江苏省中医流派研究院] [[DOI](https://doi.org/10.11842/wst.20241121002)]
- [*Journal of Pharmaceutical Analysis*] **可解释图神经网络量化中药配伍** 在中医药多维知识图谱上，用可解释图神经网络量化配伍。图谱把术语和饮片连起来，药性作为虚拟节点；在 6080 首方上评估饮片在方中的作用，并用 215 首新冠相关方做验证。 [[DOI](https://doi.org/10.1016/j.jpha.2025.101342)] [[arXiv](https://arxiv.org/abs/2411.11474)]
- [*IEEE ICCBDAI 2025*] **动态知识图谱与大模型的中医生理建模** 把动态知识图谱接进大模型，补中医生理知识覆盖不足和更新成本高的问题 [北京科技大学] [[DOI](https://doi.org/10.1109/iccbdai66607.2025.11388184)]
- [*IEEE BIBM 2025*] **中成药知识体系构建** LLM+知识图谱构建中成药知识体系 [[DOI](https://doi.org/10.1109/BIBM66473.2025.11356149)]
- [*CCIS*] **中医问诊中的大模型与知识图谱** 以中医问诊为例，把大语言模型和知识图谱结合起来 [天津大学，天津中医药大学] [[DOI](https://doi.org/10.1007/978-981-96-1809-5_28)]
- [*CCIS*] **中医药知识图谱问答系统** 把中医药知识图谱和大语言模型接成智能问答系统 [[DOI](https://doi.org/10.1007/978-981-96-1809-5_26)]
- [*数据分析与知识发现*] **中医药标准知识问答系统** 检索增强技术构建中医药标准知识问答系统的探索与实践 [中国中医科学院等] [[DOI](https://doi.org/10.11925/infotech.2096-3467.2024.0747)]
- [*Frontiers in Medicine*] **中医医案问答系统** 融合大语言模型与知识图谱的中医医案问答系统，提升医案检索与分析效率（Frontiers in Medicine 2025） [安徽中医药大学] [[DOI](https://doi.org/10.3389/fmed.2024.1512329)]
- [*JMIR Medical Informatics*] **Yaoshi-RAG（药食同源RAG）** 基于不确定知识图谱的药食同源膳食推荐RAG，提升LLM个性化与可解释性 [[DOI](https://doi.org/10.2196/75279)]
- [*Frontiers in Pharmacology*] **TCMRD-KG** 基于古籍文献的风湿病中医知识图谱创新设计 [北京中医药大学] [[DOI](https://doi.org/10.3389/fphar.2025.1535596)]
- [*Digital Chinese Medicine*] **TCMLCM** 基于KG2TRAG的中医肺癌智能问答模型 [南京中医药大学] [[DOI](https://doi.org/10.1016/j.dcmed.2025.03.011)]
- [*Journal of Pharmaceutical Analysis*] **TCMKD 中医药知识发现平台** 手工校对后汇集证候、方剂、中成药、药材、成分、靶点和疾病。平台提供挖掘、富集和网络定位分析。 [[DOI](https://doi.org/10.1016/j.jpha.2025.101297)] [[网站](https://cbcb.cdutcm.edu.cn/TCMKD/)]
- **TCM-Sage** 面向中医师的证据合成RAG助手（混合向量+知识图谱） [[代码](https://github.com/AndyZHENG0715/TCM-Sage)]
- [*proceedings-article*] **Smart Virtual Patients for TCM: Combining Knowledge Graphs and Language Models** 该中医虚拟病人把大语言模型和知识图谱与束搜索、Sentence-BERT剪枝结合，症状一致性53.2%、召回率62.5%，均高于提示加知识图谱的基线。 [Universiti Sains Malaysia，Sultan Qaboos University] [[DOI](https://doi.org/10.1109/icitda68167.2025.11332301)]
- [*IEEE International Conference on Electrical, Automation and Computer Engineering*] **Research on the Organization and Application of Traditional Chinese Medicine Processing Knowledge in Lingnan Herbal Medicine Ancient Texts by Integrating Large Models and Knowledge Graph Technology** 作者用大语言模型和知识图谱整理岭南本草古籍中的药材、炮制方法、辅料和功效，在Neo4j中建图，并结合BERT-CAN-NER与大模型生成做自然语言问答。 [Guangzhou University of Chinese Medicine] [[DOI](https://doi.org/10.1109/iceace67491.2025.11439512)]
- [*proceedings-article*] **Research on the Construction of a Traditional Chinese Medicine Coronary Heart Disease Question-Answering System Integrating Large Language Models and Knowledge Graphs** 作者用提示引导大语言模型从近十年8部冠心病中医或中西医结合指南中抽取实体和关系，建成含452个节点、690条关系的知识图谱，并以BERT+CNN做最优意图识别。 [China Academy of Chinese Medical Sciences，Tongji University] [[DOI](https://doi.org/10.1145/3777577.3777709)]
- [*Pharmacological Research*] **RAG-CPMF** 多LLM校验+RAG的中成药智能推荐框架，并发布持续更新的大规模中成药公开数据集 [[DOI](https://doi.org/10.1016/j.phrs.2025.107883)] [[数据](https://gitee.com/tcmdoc/cpm)]
- [*arXiv*] **OpenTCM** 基于 GraphRAG 的中医知识检索与诊断系统，含妇科古籍知识图谱 [[论文](https://arxiv.org/abs/2504.20118)] [[代码](https://github.com/OpenTCM01/OpenTCM)]
- [*proceedings-article*] **Method for Constructing TCM Syndrome Differentiation Q&A System with LLM-RAG** 该中医辨证问答框架把整理过的中医知识库通过结构化检索接到大语言模型上，以提高回答的事实准确性、语境精度和专业性。 [Baoshan University] [[DOI](https://doi.org/10.1145/3784013.3784061)]
- [*IEEE BIBM*] **MRD-RAG** 模拟临床推理的多轮诊断RAG框架，并构建覆盖中西医的**DiagnosGraph**（876病/7997节点/37201三元组） [香港科技大学] [[正式发表](https://doi.org/10.1109/bibm66473.2025.11357107)] [[论文](https://arxiv.org/abs/2504.07724)]
- [*Interdisciplinary Sciences*] **LLM驱动中医知识图谱构建** LLM驱动的中医知识图谱构建与应用 [河南工业大学] [[DOI](https://doi.org/10.1007/s12539-025-00735-1)]
- [*Journal of Medical and Biological Engineering*] **LLM+RAG中医推理** LLM与RAG结合的中医推理方法 [台北市立联合医院] [[DOI](https://doi.org/10.1007/s40846-025-00988-7)]
- [*Int J Ophthalmol*] **糖尿病视网膜病变中医诊疗知识图谱** 研究将文献和病历中的诊疗信息映射到同一套实体与关系，展示专病知识图谱的设计与应用。 [[DOI](https://doi.org/10.18240/ijo.2025.11.01)] [[Europe PMC](https://europepmc.org/article/MED/41158176)]
- [*International Conference on e-Education, e-Business, e-Management and e-Learning*] **Knowledge Graphs Combined with ChatGPT in the Field of Acupuncture: A Case Study on the Treatment of Depression** 该研究把针灸原理做成抑郁症知识图谱，并用大语言模型优化知识整合，供研究者和临床医生使用。 [Nanjing University，Nanjing University of Chinese Medicine] [[DOI](https://doi.org/10.1109/ic4e65071.2025.11075342)]
- [*Front Med (Lausanne)*] **KGSD-Net 怎样从病历和知识图谱识别证候** 研究用大模型整理中医知识，再把图谱中的关联编码为特征，用于电子病历的证候分类。 [[DOI](https://doi.org/10.3389/fmed.2025.1555781)] [[Europe PMC](https://europepmc.org/article/MED/40470052)]
- [*International Conference on Biomedical and Intelligent Systems*] **Jiezhai Gong 妇产科医案知识图谱** 用 Neo4j 构建 Jiezhai Gong 妇产科医案知识图谱。 [[DOI](https://doi.org/10.1145/3745034.3745089)]
- [*Proceedings of the 2nd International Conference on Machine Learning and Automation, CONF-M*] **Chinese Medicine Question Answering Robot Based on RAG and Self-Built Dataset** 用检索增强生成和自建数据集构建中医问答机器人。 [大连理工大学，西安电子科技大学] [[DOI](https://doi.org/10.4108/eai.21-11-2024.2354617)]
- [*计算机工程与应用*] **ChatTCM（苑中旭等）：融合思维链与知识图谱的中医问答模型** 苑中旭等提出将大模型微调与中医书籍三元组知识图谱、思维链动态交互结合的中医问答方法 ChatTCM；与目录既有的 SylvanL/ChatTCM 权重不是同一条目。文中 BLEU/ROUGE 与准确率为作者自报。 [西南科技大学，中国科学技术大学] [[DOI](https://doi.org/10.3778/j.issn.1002-8331.2408-0101)] [[论文](http://cea.ceaj.org/CN/10.3778/j.issn.1002-8331.2408-0101)]
- [*CCL 2025 Eval*] **三个模型投票和相似病例检索各能解决什么问题** 大连理工大学用三种模型投票判断疾病和证型，再为药名列表检索相似病例。表 4 的 0.4705 来自验证集。对照其他队伍时，应使用 B 榜第二项的 0.4632。 [大连理工大学] [[论文](https://aclanthology.org/2025.ccl-2.42/)] [[任务说明](https://aclanthology.org/2025.ccl-2.45/)] [[PDF](https://aclanthology.org/2025.ccl-2.42.pdf)] [[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)]
- [*JAMIA*] **AcuKG** 针灸知识图谱将指南、论文和临床试验中的信息关联起来。论文报告 1,839 个实体、11,527 条关系，映射至三个本体中的 1,836 个标准概念。实体条数和标准概念数应分开看。 [中国中医科学院] [[DOI](https://doi.org/10.1093/jamia/ocaf179)] [[数据集](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12844574/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41124298/)]
- [*Communications in Computer and Information Science Health Information Processing. Evaluati*] **A TCM Syndrome Differentiation Thinking Method Based on Chain of Thought and Knowledge Retrieval Augmentation** CotKE-TCM 用思维链提示，并检索相似医案、模型生成的中医知识和临床经验，辅助大模型做辨证；在 CHIP 2024 评测集上测试。 [之江实验室，上海理工大学，ANTA Group] [[DOI](https://doi.org/10.1007/978-981-96-4298-4_3)]
- [*Methods Inf Med*] **怎样用知识图谱表示古方的多层功效** 作者将病、证与方药等信息连接起来，用超几何富集分析推断古方的主要功效标签。标签预测无法说明患者疗效。 [[DOI](https://doi.org/10.1055/a-2841-4549)] [[Europe PMC](https://europepmc.org/article/MED/41895302)] [[功效数据](https://doi.org/10.5281/zenodo.22168291)] [[图谱](https://doi.org/10.5281/zenodo.20061549)]

</details>

<details>
<summary>2024 · 20</summary>

- [*上海中医药杂志*] **基于 GPTs 的中医知识图谱实体和关系抽取研究** 何宇浩、李明通讯等。发表于《上海中医药杂志》2024 年 58 卷第 8 期的方法论文，用 ChatGPT 4.0 的自定义 GPTs 从《中华医方》351 首方剂抽取实体与关系并导入 neo4j，再与基于 bert-Chinese 的 CasRel、GPLinker 比较。GPTs 总计 P、R、F1 为 97.44%、98.09%、97.48%。 [上海中医药大学，佩珀代因大学] [[DOI](https://doi.org/10.16305/j.1007-1334.2024.2401070)] [[论文](https://shzyyzz.shzyyzz.com/zh/article/doi/10.16305/j.1007-1334.2024.2401070/)]
- [*中国数字医学*] **循证中医指南 PICO 知识图谱问答** 崔唐明、孙美玲、孙华君、李海燕以多囊卵巢综合征指南为例，用文心一言抽取 PICO 知识，Neo4j 存成 13 类、248 节点、337 条关系的指南图谱，并预设 12 类临床问题、24 个问句模板。2024 年第 19 卷第 5 期 20–27 页。 [中国中医科学院中医药信息研究所] [[论文](https://www.zgszyx.org.cn/CN/Y2024/V19/I5/20)]
- [*IEEE BIBM 2024*] **名老中医针灸医案知识图谱** 用大模型做信息抽取，构建名老中医针灸医案知识图谱 [中国中医科学院] [[DOI](https://doi.org/10.1109/bibm62325.2024.10821904)]
- [*JMIR Medical Informatics*] **中医领域知识图谱补全** 中医领域知识图谱补全与质量评估研究 [Zhejiang Chinese Medical University，Guangdong Provincial Hospital of Traditional Chinese Medicine] [[DOI](https://doi.org/10.2196/55090)]
- [*南京中医药大学学报*] **中医药问答大语言模型** RAG 结合 P-Tuning v2 微调的中医药问答大模型（ChatGLM2-6B） [南京中医药大学] [[DOI](https://doi.org/10.14148/j.issn.1672-0482.2024.1375)]
- [*计算机科学与探索*] **中医药大模型知识增强方法** 面向中医药大模型的知识增强方法，基于约十万首经典方剂构建图谱并保持方剂结构性 [天津大学] [[DOI](https://doi.org/10.3778/j.issn.1673-9418.2407082)]
- [*BMC Complementary Medicine and Therapies*] **TM-MC 2.0: an enhanced chemical database of medicinal materials in Northeast Asian traditional medicine** 新版论文列出 635 种药材、34,107 条化合物记录，其中 21,306 个完成识别和去重。5,075 条处方按名称去重后为 2,393 个。比较不同数据库前要先确认统计口径。 [[DOI](https://doi.org/10.1186/s12906-023-04331-y)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10790428/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38229051/)] [[网站](https://tm-mc.kr/)] [[下载](https://tm-mc.kr/download.jsp)]
- [*Methods of Information in Medicine*] **TCMSF** 中医证候古籍知识图谱构建框架 TCMSF，将古籍中的证候知识系统化组织并语义关联，为中医信息化提供基础（Methods of Information in Medicine 2024） [中国中医科学院] [[DOI](https://doi.org/10.1055/a-2590-6348)]
- [*IEEE International Conference on Medical Artificial Intelligence (MedAI)*] **TCMRD-KG: Design and Development of a Rheumatism Knowledge Graph Based on Ancient Chinese Literature** TCMRD-KG是首个基于中医古籍痹证内容的知识图谱，实体标注结合了主流大语言模型自动标注和人工复核。 [Beijing University of Chinese Medicine，China Academy of Chinese Medical Sciences，Guang’anmen Hospital，Institute of Basic Theory for Chinese Medicine] [[DOI](https://doi.org/10.1109/medai62885.2024.00083)]
- [*Computational and Structural Biotechnology Journal*] **TCMM 中药现代化统一数据库** 提出一个面向中药现代化和治疗创新的统一数据库。 [[DOI](https://doi.org/10.1016/j.csbj.2024.04.016)]
- [*EIECC*] **TCM MLKG-RAG** 多层知识图谱检索增强生成的中医智能诊断 [University of Science and Technology of China] [[DOI](https://doi.org/10.1109/EIECC64539.2024.10929529)]
- [*OSF Preprints（预印本）*] **RAG 增强中医问答置信度** 检索增强生成提升大模型中医问答置信度（预印本） [[DOI](https://doi.org/10.31219/osf.io/ns2v3)]
- [*arXiv*] **Prompt-RAG: Pioneering Vector Embedding-Free Retrieval-Augmented Generation in Niche Domains, Exemplified by Korean Medicine** Prompt-RAG不使用向量嵌入，在韩医问答聊天机器人上，其相关性和信息量优于ChatGPT以及基于向量嵌入的检索增强生成。 [Gachon University，Stanford Medicine，Stanford University] [[论文](https://arxiv.org/abs/2401.11246)]
- [*Phytomedicine*] **PresRecRF** 把分子知识图谱与大模型抽出的中医语义表示融合，同时预测草药和剂量。代码与数据在 GitHub。 [北京交通大学] [[DOI](https://doi.org/10.1016/j.phymed.2024.156116)] [[代码](https://github.com/2020MEAI/PresRecRF)]
- [*J Evid Based Med*] **将中西医结合临床指南组织成可计算的知识** 作者把指南拆成可复用的概念和关系，报告 152 个类、90 个对象属性和 114 个数据属性。可用来研究怎样将文档中的条件和建议分别表示。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39238154/)] [[DOI](https://doi.org/10.1111/jebm.12639)]
- [*Electronics*] **LLM 构建中医知识图谱** 基于大语言模型的中医知识图谱构建 [同济大学] [[DOI](https://doi.org/10.3390/electronics13071395)]
- [*Chin J Integr Med*] **用知识图谱增强 Transformer 生成中医诊断文本** 作者把诊断标签选择改写为文本生成任务，考察引入图谱知识后模型怎样表达诊断。 [[DOI](https://doi.org/10.1007/s11655-023-3612-5)] [[Europe PMC](https://europepmc.org/article/MED/38221564)]
- [*Methods Inf Med*] **ISPO 症状表型本体与跨来源术语对齐** 团队从 21 本中医经典教材和 78,696 份住院病历提取症状用语，再与其他医学术语对齐。收录的是本体研究论文，原始病历访问另核。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40328309/)] [[DOI](https://doi.org/10.1055/a-2576-1847)]
- [*JMIR Med Inform*] **中医耳鸣研究如何解释知识图谱模型的判断** 作者借助邻居信息扩展知识图谱，研究如何为耳鸣辅助判断提供可追溯的关联依据。 [[DOI](https://doi.org/10.2196/57678)] [[Europe PMC](https://europepmc.org/article/MED/38857077)]
- [*Database (Oxford)*] **ACUBERT** 针灸适应证知识库的经络实体识别与分类模型 [南京中医药大学，Nanjing KG Data Technology] [[DOI](https://doi.org/10.1093/database/baae083)]

</details>

<details>
<summary>2023 · 6</summary>

- [*Frontiers of Information Technology & Electronic Engineering*] **知识引导的中医荐药（FITEE）** 用典籍和处方抽出的症状–草药知识图谱做图注意力表示，并在预测层加入方剂学信息。 [[DOI](https://doi.org/10.1631/FITEE.2200662)]
- [*IEEE ICIEA*] **温病文献的 BERT 命名实体识别** 用 BERT 识别中医温病文献中的命名实体。 [[DOI](https://doi.org/10.1109/iciea58696.2023.10241595)]
- [*计算机科学与探索*] **大模型融合知识图谱问答系统** LLM 与知识图谱深度融合的中医药方剂垂直领域问答系统 [天津大学] [[DOI](https://doi.org/10.3778/j.issn.1673-9418.2308070)]
- [*Computers in Biology and Medicine*] **《伤寒论》问题意图分类（TinyBERT-CNN）** 研究用 TinyBERT 和卷积网络判断读者对《伤寒论》提出的问题属于哪一类。期刊于 2026 年 12 月发布勘误，引用时请一并核对。 [[DOI](https://doi.org/10.1016/j.compbiomed.2023.107075)] [[更正](https://doi.org/10.1016/j.compbiomed.2026.112150)]
- [*Front Pharmacol*] **糖尿病肾病中医知识图谱如何对照指南与临床记录** 研究合并诊疗指南和真实世界临床资料，从图谱中查找已有知识与临床记录之间的联系。 [[DOI](https://doi.org/10.3389/fphar.2023.1147677)] [[Europe PMC](https://europepmc.org/article/MED/37324451)]
- [*世界科学技术-中医药现代化*] **MMKGQA（海洋中药知识图谱问答）** 以细粒度海洋中药图谱 MMKG 为库，用 Aho-Corasick 与 Word2Vec 做实体识别和问题分类，建成 MMKGQA。问卷调查语料上平均精确率 97.93%、召回率 83.41%、F1 89.10%。不是大语言模型系统。 [南京中医药大学人工智能与信息技术学院] [[DOI](https://doi.org/10.11842/wst.20220514002)]

</details>


<a name="catalog-topic-4"></a>

## 处方 / 组方（65）

荐药、组方、药对

<details>
<summary>2026 · 27</summary>

- [*Journal of Pain Research*] **Li H 等 2026：基于君臣佐使启发的网络药理学框架解析胃肠癌术后多模式镇痛与逆向筛选中药成分（Journal of Pain Research）** Li H、Wang G、Ge M、Jiang Z 等（南京中医药大学附属医院药学部）在 Journal of Pain Research 2026年第19卷发表《A Jun-Chen-Zuo-Shi-Inspired Network Pharmacology Framework for Interpreting Multimodal Analgesia an… [南京中医药大学附属医院] [[DOI](https://doi.org/10.2147/jpr.s659305)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13863318/)]
- [*Pharmaceuticals*] **Han F 等 2026：CPMADR-Net——融合处方剂量与多跳路径的中成药不良反应预测（Pharmaceuticals）** 韩芳芳（Fangfang Han）、刘景新（Jingxin Liu）、吴嘉瑞（Jiarui Wu）、蔡永铭（Yongming Cai）在 Pharmaceuticals 2026年第19卷第12期发表《CPMADR-Net: Predicting Adverse Drug Reactions of Chinese Patent Medicines by In… [广东药科大学，北京中医药大学] [[论文](https://www.mdpi.com/1424-8247/19/12/1954)] [[PDF](https://www.mdpi.com/1424-8247/19/12/1954/pdf)] [[DOI](https://doi.org/10.3390/ph19121954)]
- [*BMC Medicine*] **The SOLID-TCM statement: reporting guideline for real-world observational studies of traditional Chinese medicine formulas** Qi Yana、Li Ling、Tan Jing 等与通讯作者 Yu Jiajie、Sun Xin 在 BMC Medicine 发表报告规范（Guideline），提出 SOLID-TCM Statement，用于规范中药方剂真实世界观察性研究的报告。 [West China Hospital, Sichuan University] [[论文](https://link.springer.com/article/10.1186/s12916-026-05443-1)] [[DOI](https://doi.org/10.1186/s12916-026-05443-1)]
- [*Frontiers in Pharmacology*] **Cui Y 等 2026：辅助中药注射剂与缺血性卒中后90天再入院及死亡率关联——结合机器学习的真实世界研究（Frontiers in Pharmacology）** Cui Y、Zhi P、Xue G、Yuan K 等（山西中医药大学等）在 Frontiers in Pharmacology 2026年第17卷发表《Association of adjunctive traditional Chinese medicine injections with 90-day readmission and mortality… [山西中医药大学] [[DOI](https://doi.org/10.3389/fphar.2026.1825999)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13852703/)]
- [*arXiv*] **Development of an HPLC Analytical Method Based on Large Language Models: A Case Study of the Eczema External Wash Formula** 浙江大学龚行楚等以湿疹外洗方为例，提出用人机协同、由大语言模型推荐色谱方案并经实验验证与迭代优化的中药复方HPLC方法开发流程。论文称在五种提示策略中，专家角色设定加结构化推理表现最好；最终方法采用SunShell C18柱和0.1%甲酸水–乙腈梯度，在55分钟内分离7个指标成分，并用LC-MS表征20个成分。 [Zhejiang University，Tianjin University of Traditional Chinese Medicine，Hangzhou Third People's Hospital，Jinhua Institute of Zhejiang University] [[论文](https://arxiv.org/abs/2611.20994)] [[PDF](https://arxiv.org/pdf/2611.20994)]
- [*Current Bioinformatics*] **Song, Li and Yang 2026: Leveraging Graph Attention Networks for Identification of Disease-related Active Compounds in Traditional Chinese Medicine** 枣庄学院信息科学与工程学院宋丹、李亚东与杨斌（通讯）在 Current Bioinformatics 发表论文，提出基于图注意力网络的分子识别模块 GATMI，用图结构表示化合物并提取空间结构深层特征，以筛选与疾病相关的中药活性成分，并构建了新冠肺炎、糖尿病和荨麻疹三个疾病相关数据集。 [Zaozhuang University] [[论文](https://www.eurekaselect.com/article/157056)] [[DOI](https://doi.org/10.2174/0115748936435970260116114600)]
- [*arXiv*] **Patient-Conditioned Dual Hypergraph Reasoning** 患者条件化双超图推理实现可审计的中医处方支持，将症状/舌/脉证据围绕证型与治则组织（天津大学） [[论文](https://arxiv.org/abs/2607.04025)]
- [*Chinese Medicine*] **Li Z 等 2026：基于电子舌图谱与 SHAP 分析的中药五味分类集成机器学习框架（Chinese Medicine）** Ziang Li、Xianglong Meng（孟祥龙）等（山西中医药大学）在 Chinese Medicine 2026年第21卷发表《An integrated machine learning framework for TCM five-flavor classification based on E-tongue profiling and SHA… [山西中医药大学] [[DOI](https://doi.org/10.1186/s13020-026-01399-9)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13235049/)]
- [*KSII Transactions on Internet and Information Systems*] **GAT+LLM TCM Prescription Generation** 图注意力网络与LLM结合的中医处方智能生成模型（KSII TIIS正式发表） [[DOI](https://doi.org/10.3837/tiis.2026.05.006)]
- [*Aging and Disease*] **Precious3GPT 用于中药来源抗衰老配方的筛选与设计** Galkin、Ren、Zhavoronkov 通讯。发表于 Aging and Disease 的计算概念验证，用 Precious3GPT 生成的衰老组学签名与 BATMAN-TCM2 交叉，筛选或设计中药抗衰老配方，并公开多智能体流程与数据集。跨物种分析得到 13 个基因和 34 个多组织化合物，华山五子丹含其中 20 个。 [Insilico Medicine AI Limited（阿布扎比），Insilico Medicine Hong Kong Ltd.（香港科学园），Insilico Medicine Shanghai Ltd.（上海）] [[DOI](https://doi.org/10.14336/AD.2024.1697)] [[论文](https://www.aginganddisease.org/EN/10.14336/AD.2024.1697)] [[代码](https://github.com/Insilico-org/TCMxPlore)]
- [*世界科学技术-中医药现代化*] **知识蒸馏中医辨证论治模型** 以 GPT-4o 为教师，从中医医案蒸馏辨证论治指令，再对 Qwen2.5-7B 做 LoRA 监督微调。论文报告推理过程更可读，同时保住处方推荐精度。未给独立品牌名，也未见公开权重。 [南京中医药大学人工智能与信息技术学院，南京大学信息管理学院，江苏省中医流派研究院] [[DOI](https://doi.org/10.11842/wst.20250422007)]
- [*arXiv*] **理法方药对齐的中医处方生成** 论文把处方生成拆成可检查的推理步骤，分别考查随访时如何调整方案和模型能否识别配伍冲突。文中的模型测试不能替代临床验证。 [清华大学] [[论文](https://arxiv.org/abs/2609.25755)] [[DOI](https://doi.org/10.48550/arXiv.2609.25755)]
- [*Expert Systems with Applications*] **异构网络预测中药毒性** 用异构网络预测中药毒性。 [[DOI](https://doi.org/10.1016/j.eswa.2025.129969)]
- [*CCIS*] **多阶段学习的中医处方推荐大模型** 用多阶段学习训练面向中医处方推荐的大语言模型 [厦门大学] [[DOI](https://doi.org/10.1007/978-981-92-0291-1_11)]
- [*Evidence-Based Chinese Medicine and Technology Assessment*] **中西药相互作用专论库** 为临床决策支持库整理有证据的中西药相互作用专论。2026 年发表。 [[DOI](https://doi.org/10.26599/ecmta.2026.9570040)] [[网站](https://www.imgateway.net)]
- [*Frontiers in Pharmacology*] **中药复方剂量调整方法** 讨论怎样把经验用药收成可调整的复方剂量，往更精细的用法走。2026 年发表在 Frontiers in Pharmacology。 [[DOI](https://doi.org/10.3389/fphar.2026.1815285)]
- [*Pharmacological Research - Modern Chinese Medicine*] **中药化合物的多监管安全评价机器学习框架** 从 TCMSP、TCMID、PubChem 和 ChEMBL 汇集 24 种药材的 127 个活性成分，用随机森林，并按 FDA、EMA 和 CFDA 的不同侧重点做安全评分。 [[DOI](https://doi.org/10.1016/j.prmcm.2026.100772)]
- [*Zenodo*] **UniTCM** 把方剂和疾病对应到分子层面的反向药理学平台，包含标准化、临床发现、分子分析、系统核对和分析工具五层。 [[代码](https://doi.org/10.5281/zenodo.21711675)] [[网站](https://unitcm.qfxulab.com/)]
- [*Chinese Medicine*] **TCMNet** LLM辅助疾病知识挖掘+PPI网络与结合预测的方剂优化策略 [浙江省中医药研究院] [[DOI](https://doi.org/10.1186/s13020-026-01360-w)]
- [*Current Molecular Pharmacology*] **TCMDATA** 面向靶点的中医网络药理分析和人工智能解读的 R 包。2026 年发表在 Current Molecular Pharmacology。 [[代码](https://github.com/YuLab-SMU/TCMDATA)] [[DOI](https://doi.org/10.1016/j.cmp.2026.09.003)]
- [*Zenodo*] **TCM-QM data processing tools** 用于整理计算输出、核对表格和重现论文中的分析。Zenodo 条目版本为 1.0.0，说明提到的研究脚本为 1.1.2。条目标注 MIT，文件当前受限。 [[版本记录](https://doi.org/10.5281/zenodo.25030799)] [[配套数据](https://doi.org/10.5281/zenodo.25010167)]
- [*Front Med (Lausanne)*] **用机器学习预测消化不良患者对方药的反应能否经受临床检验** 试验方案计划在两家韩医医院招募 100 人，检验模型在三种方剂之间预测个体反应的能力。文章介绍随机分组和评估者设盲方法，尚无试验结果。 [[DOI](https://doi.org/10.3389/fmed.2026.1716891)] [[Europe PMC](https://europepmc.org/article/MED/41756384)]
- [*Frontiers in Pharmacology*] **MSAT：中药物不良反应预测** 用 FAERS 自发报告训练异构图神经网络，预测中药相关的不良反应。2026 年发表在 Frontiers in Pharmacology。 [[DOI](https://doi.org/10.3389/fphar.2026.1774128)]
- [*Mathematics*] **LLM-Driven Unsupervised Discovery of Semantic Decision Dimensions for Dynamic Scheduling and Intelligent Systems: A Traditional Chinese Medicine Case Study** DeepSeek-V3.2从12163条中药记录、64107个短句中归纳出458个原始标签并合并为22个语义类；Qwen3-Embedding-8B测得19个概念的内部一致性平均超过60%，专家合理性均分4.64（1到5分）。 [Changchun University of Chinese Medicine，Shandong University of Arts，Tsinghua University] [[DOI](https://doi.org/10.3390/math14152681)]
- [*Chin Herb Med*] **用机器学习筛选中药复方的质量标志物** 以逍遥散衍生复方为例，作者整合多种筛选策略和化合物信息，对候选质量标志物排序。 [[DOI](https://doi.org/10.1016/j.chmed.2026.08.020)] [[Europe PMC](https://europepmc.org/article/MED/42948416)]
- [*Digital Chinese Medicine*] **CMM-EmbedCluster** 基于LLM与药性理论的中药聚类框架，构建567味药性知识库 [南京中医药大学] [[DOI](https://doi.org/10.1016/j.dcmed.2026.05.010)]
- [*Chin Herb Med*] **GPS-MAP 怎样从病历文字学习证候与表型的关系** 研究先用较多的疾病与表型资料训练模型，再用较少的中医证候资料调整。大模型负责生成个体化文字描述。论文以银翘清热片为例探索关联，预测结果仍需另行验证。 [[DOI](https://doi.org/10.1016/j.chmed.2026.08.021)] [[Europe PMC](https://europepmc.org/article/MED/42948398)]

</details>

<details>
<summary>2025 · 17</summary>

- [*IEEE Journal of Biomedical and Health Informatics*] **草药-药物相互作用预测** LLM增强的草药-药物相互作用预测 [深圳大学] [[DOI](https://doi.org/10.1109/jbhi.2025.3558667)]
- [*IEEE BIBM*] **方剂推荐中的剂量预测** 在推荐中药方剂的同时预测剂量，用了扩散模型和异构层次网络。2025 年 IEEE BIBM。 [[DOI](https://doi.org/10.1109/bibm66473.2025.11357222)]
- [*Chinese Medicine*] **强化学习的可解释中医处方推荐** 用强化学习做可解释的中医处方推荐，并把较小语言模型里的隐含偏好用上。2025 年发表在 Chinese Medicine。 [[DOI](https://doi.org/10.1186/s13020-025-01250-7)]
- [*Scientific Reports*] **图注意力网络预测中药相互作用** 用图注意力网络预测中药之间的相互作用，用来提前发现配伍风险。 [[DOI](https://doi.org/10.1038/s41598-025-00725-9)]
- [*arXiv*] **可解释框架量化中医症状–方药对应** 用古代和经典方剂记录训练模型，把症状模式对应到个体化方药这条原则量化，以便和现代生物医学对照。 [[论文](https://arxiv.org/abs/2507.11176)]
- [*IEEE BIBM 2025*] **医学知识增强的双层对齐中药处方推荐** 用医学知识增强的双层对齐网络做中药处方推荐，避免只依赖结构化输入或多阶段流水线 [南京信息工程大学] [[DOI](https://doi.org/10.1109/bibm66473.2025.11356282)]
- [*JMIR Medical Informatics*] **中医方剂分类加权投票** LLM加权投票中医方剂分类方法 [中国医学科学院/北京协和医学院] [[DOI](https://doi.org/10.2196/69286)]
- [*IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*] **Two-Stage Chain-of-Thought Fine-Tuning for TCM Medication Decision-Making in Nsclc** 针对非小细胞肺癌，两阶段思维链微调在处方生成和中成药推荐上分别比基线提高1.2%和6.1%。 [China Academy of Chinese Medical Sciences，Qinghai Normal University，Chinese Academy of Social Sciences，Institute of Ethnology and Anthropology] [[DOI](https://doi.org/10.1109/bibm66473.2025.11356901)]
- [*IEEE JBHI*] **TEmbed-DDI：中西药相互作用标注** 用大语言模型和双向神经网络做跨域药物相互作用标注，并把中药相互作用纳入评测 [[DOI](https://doi.org/10.1109/jbhi.2025.3563289)]
- [*J Mol Biol*] **TCM-ADIP 如何连接古方资料与脑区研究** 数据库论文介绍阿尔茨海默病相关的古籍方药资料、成分信息与脑区研究关联。可用于查询假设的来源。 [[DOI](https://doi.org/10.1016/j.jmb.2024.168874)] [[Europe PMC](https://europepmc.org/article/MED/39577557)]
- [*CCL 2025 Eval*] **把辨证、辨病和处方生成串成多轮对话** 云南大学将辨证、辨病、生成药名列表串成多轮对话，用同一个 Qwen2.5-7B-Instruct 处理。论文按前两步的对错分组，检查早期判断失误时，最后一步会受到什么影响。 [云南大学] [[论文](https://aclanthology.org/2025.ccl-2.44/)] [[任务说明](https://aclanthology.org/2025.ccl-2.45/)] [[PDF](https://aclanthology.org/2025.ccl-2.44.pdf)] [[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)]
- [*J Chromatogr B Analyt Technol Biomed Life Sci*] **用光谱与机器学习鉴别 53 种根及根茎类中药** 研究比较外形近似的药材如何借助红外光谱区分。看结果时要区分药材种类数与实际送检样本数。 [[DOI](https://doi.org/10.1016/j.jchromb.2025.124630)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40328017/)]
- [*Phytochem Anal*] **HerbMet 如何利用代谢组数据鉴别中药材** 面对样本少、特征多的代谢组数据，研究考察用于药材鉴别的数据处理和建模方法。 [[DOI](https://doi.org/10.1002/pca.3437)] [[Europe PMC](https://europepmc.org/article/MED/39165116)]
- [*proceedings-article*] **Dynamic Disease Tracking and Personalized Prescription Recommendation Using Large Language Model in Traditional Chinese Medicine** 该系统把多轮问诊和时间序列分析接进大语言模型以推荐个体化中药处方，并在1000例失眠病例上提高了初诊推断、诊断准确性和系统适应性。 [National Central University，National Taiwan University of Science and Technology，Research Center for Humanities and Social Sciences, Academia Sinica] [[DOI](https://doi.org/10.1109/iccbe65177.2025.11255949)]
- [*CCL 2025 Eval*] **少量已标注病历怎样扩展成训练样本** 新疆大学以 800 份训练记录为起点，分别增强疾病、证型和处方样本，再微调 HuatuoGPT2-7B。表 5 比较去掉数据增强或部分增强方法后，两项分数怎样变化。 [新疆大学] [[论文](https://aclanthology.org/2025.ccl-2.41/)] [[任务说明](https://aclanthology.org/2025.ccl-2.45/)] [[PDF](https://aclanthology.org/2025.ccl-2.41.pdf)] [[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)]
- [*CCL 2025 Eval*] **将辨证辨病与处方生成分开微调** 赣西肿瘤医院分别训练两种模型。辨证辨病对 Qwen2.5-7B-Instruct 做全参数微调，预测药名则用 Qwen3-4B 做 LoRA 微调。作者按中文会议目录及原文首页核对。 [赣西肿瘤医院] [[论文](https://aclanthology.org/2025.ccl-2.43/)] [[任务说明](https://aclanthology.org/2025.ccl-2.45/)] [[PDF](https://aclanthology.org/2025.ccl-2.43.pdf)] [[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)]
- [*IEEE Transactions on Computational Biology and Bioinformatics*] **AN-IHP：注意力网络预测配伍禁忌药对** 用注意力网络预测中药里配伍禁忌的药对。 [[DOI](https://doi.org/10.1109/tcbbio.2024.3498094)]

</details>

<details>
<summary>2024 · 10</summary>

- [*Digital Chinese Medicine*] **TCMLLM-PR: evaluation of large language models for prescription recommendation in traditional Chinese medicine** TCMLLM-PR 用 P-Tuning v2 微调 ChatGLM-6B。论文比较了八类来源的 68,654 条样本，分别报告同来源测试和跨来源迁移结果。示例限研究使用。 [北京交通大学，中国中医科学院] [[论文](https://doi.org/10.1016/j.dcmed.2025.01.007)] [[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2589377725000072)] [[代码](https://github.com/2020MEAI/TCMLLM)] [[项目说明](https://huggingface.co/TCMAI/TCMLLM)]
- [*GitHub*] **用 InternLM2 微调中药问答模型的示例** 以常用中药资料为例说明如何准备训练环境并微调问答模型。这里收录代码示例，未验证独立成品权重。 [kofancy2023] [[代码](https://github.com/kofancy2023/internlm2-chat-cmed)]
- [*Analytical Chemistry*] **质谱机器学习预测中药毒性** 用质谱和机器学习预测中药毒性。 [[DOI](https://doi.org/10.1021/acs.analchem.4c05311)]
- [*Computer Methods in Biomechanics and Biomedical Engineering*] **复方煎煮时长分类** 按多维特征给中药复方的煎煮时长做分类。2024 年发表。 [[DOI](https://doi.org/10.1080/10255842.2024.2302225)]
- [*PACLIC 2024*] **ViHerbQA 越南传统草药问答模型** 作者从 745 篇草药文章生成逾 20 万组问答，用 ViT5 比较提供参考资料和仅凭模型回答两种场景。项目代码标注 MIT，获取数据需要联系作者。 [[论文](https://aclanthology.org/2024.paclic-1.45/)] [[代码](https://github.com/queenley/ViHerbQA)]
- [*IEEE BIBM*] **TCM-FTP** 面向中药处方预测的大模型微调方法 [香港科技大学，北京交通大学，中国中医科学院，河南中医药大学] [[DOI](https://doi.org/10.1109/BIBM62325.2024.10822451)]
- [*JAMIA*] **PresRecST** 按「辨证—立法—荐药」递进推荐中药处方（JAMIA 2024）；配套公开 TCM-Lung 编码子集与 TCM-PD 复现表，代码在 GitHub [北京交通大学，中国中医科学院，河南中医药大学] [[DOI](https://doi.org/10.1093/jamia/ocae066)] [[代码](https://github.com/2020MEAI/PresRecST)]
- [*Mol Inform*] **汉方复方预测研究中的数据表示** 这项计算研究讨论如何表示多味药组成的复方，并比较模型输出与已有资料。阅读时需区分预测结果和临床观察。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39404192/)] [[DOI](https://doi.org/10.1002/minf.202400108)]
- [*J Epidemiol*] **用日本医保数据研究汉方门诊处方模式** 研究按年份分开训练与测试数据，分析与十种常用汉方制剂处方相关的因素。 [[DOI](https://doi.org/10.2188/jea.je20220089)] [[Europe PMC](https://europepmc.org/article/MED/36642513)]
- [*IEEE International Conference on Computer and Communication Engineering Technolo*] **A Study of Automated Data Mining of Medication Rules in Traditional Chinese Medicine Prescriptions Based on Large Language Model** 作者用大语言模型通过人机问答，对治疗骨质疏松的中药处方做频次、聚类和Apriori关联分析，结果与SPSS人工统计高度相似。 [Jinan University] [[DOI](https://doi.org/10.1109/ccet62233.2024.10837914)]

</details>

<details>
<summary>2023 · 11</summary>

- [*中国药房*] **生成式人工智能 GPT-4 驱动的中药处方生成研究** 陈祺焘、夏丽珍通讯等。发表于《中国药房》2023 年 34 卷第 23 期的短篇方法论文，把药典和《中药学》文本发送给 GPT-4 及联网模型并生成 30 张中药处方，由同院 3 名专家盲评。表 2 平均分为专家共识 3.756、GPT-4 3.622、联网模型 3.501，两两比较均 P＞0.05；图灵测试按 138/270 记为 51.11%。 [三明市中西医结合医院药学部] [[DOI](https://doi.org/10.6039/j.issn.1001-0408.2023.23.02)] [[论文](https://journal.china-pharmacy.com/zh/article/doi/10.6039/j.issn.1001-0408.2023.23.02/)]
- [*中国实验方剂学杂志*] **改良 Transformer 的冠心病证候要素诊断与处方模型** 李洪峥、王阶通讯等。发表于《中国实验方剂学杂志》2023 年 29 卷第 1 期的方法论文，以证候要素为中介，用多头注意力、复合词向量和随机失活构建改良 Transformer，在 8030 例王阶医案上训练，并对 100 例真实开方做定性比较。摘要未给出这 100 例的数值准确率；正文引用的 93% 和 96.46% 属于前期工作。 [中国中医科学院广安门医院，清华大学信息科学技术学院，清华大学深圳国际研究生院，帝国理工学院] [[DOI](https://doi.org/10.13422/j.cnki.syfjx.20221347)] [[论文](https://www.syfjxzz.com/cn/article/doi/10.13422/j.cnki.syfjx.20221347)] [[程序](https://aipresc.xiaobaishiji.com/)]
- [*arXiv*] **深度强化学习的序贯中药治疗规划** 把慢性病的中药治疗看成多次就诊上的序贯决策，用深度强化学习规划后续处方，而不是只给一次方。 [[论文](https://arxiv.org/abs/2304.12828)]
- [*Chinese Medicine*] **喜炎平严重不良事件的投影重要性** 用变量投影重要性分析年龄和中西药联用，对喜炎平注射液不良事件严重程度的影响。2023 年发表在 Chinese Medicine。 [[DOI](https://doi.org/10.1186/s13020-023-00718-8)]
- [*IEEE BIBM*] **中医方剂 LLM 分类** 微调大语言模型并结合提示模板进行中医方剂分类，数据源自中成药国家医保目录等（IEEE BIBM 2023） [Leipzig University，Changchun University of Chinese Medicine，Liaoning Technical University，Sichuan Academy of Traditional Chinese Medicine] [[DOI](https://doi.org/10.1109/BIBM58861.2023.10385776)]
- [*IEEE Access*] **PreGenerator** 检索与生成方法结合的中医处方推荐模型 [College of Physics, Taiyuan University of Technology, Taiyuan, China，North Automatic Control Technology Institute, Taiyuan, China] [[DOI](https://doi.org/10.1109/ACCESS.2023.3316219)]
- [*Ecotoxicol Environ Saf*] **MRTCM 中药材金属与类金属风险研究数据** 文章介绍用于评估中药材中金属和类金属暴露风险的数据组织方法与计算平台。 [[DOI](https://doi.org/10.1016/j.ecoenv.2022.114395)] [[Europe PMC](https://europepmc.org/article/MED/36508783)]
- [*IEEE BIBM*] **LLM+GNN 中医处方推荐** 大语言模型与图神经网络结合的中医处方推荐模型 [南京中医药大学] [[DOI](https://doi.org/10.1109/BIBM58861.2023.10385489)]
- [*Plant Genome*] **IGTCM 药用植物基因组与成分资料** 论文介绍怎样把植物、药材和成分信息关联起来。原版收集了 83 份带注释的基因组，另有 68 味药材的成分记录，两个数字的统计对象不同。 [[DOI](https://doi.org/10.1002/tpg2.20317)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36896476/)]
- [*Heliyon*] **方药的成分信息能否反映韩医四象分类** 论文比较五种分类器，研究方药的成分信息能否区分四象类别，并用聚类检查哪些成分常一起出现。研究对象是方药记录中的分类关系。 [[DOI](https://doi.org/10.1016/j.heliyon.2023.e13692)] [[Europe PMC](https://europepmc.org/article/MED/36852049)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36852049/)]
- [*J Pharm Biomed Anal*] **从复方质谱里辨认药材的检索方法** 作者先用 61 味常见中药建立特征离子库，再让程序检索复方质谱。论文可以帮助读者区分建库样本和待识别样本。 [[DOI](https://doi.org/10.1016/j.jpba.2023.115482)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37290179/)]

</details>


<a name="catalog-topic-5"></a>

## 抽取 / 编码器（13）

NER、关系抽取、BERT 类编码器

<details>
<summary>2026 · 5</summary>

- [*世界科学技术-中医药现代化*] **杏林-NER (XingLin-NER)** 面向中医临床文本术语多变的问题，用结构化指令和推理式指令做生成式命名实体识别，得到杏林-NER 系列，并用 TCM-BERT 语义相似度作评估。属抽取方法，不是通用领域对话大模型。 [中国中医科学院中医药信息研究所] [[DOI](https://doi.org/10.11842/wst.20250327010)]
- [*Scientific Reports*] **中医命名实体识别的知识蒸馏** 用知识蒸馏做中医命名实体识别，把大模型的识别能力收进更小的模型。2026 年发表在 Scientific Reports。 [[DOI](https://doi.org/10.1038/s41598-026-56313-y)]
- [*Artificial Intelligence in Medicine*] **中医临床命名实体与关系联合识别** 用字符级卷积循环交互网络，同时做中医临床命名实体识别和关系抽取。2026 年发表在 Artificial Intelligence in Medicine。 [[DOI](https://doi.org/10.1016/j.artmed.2026.103372)]
- [*proceedings-article*] **Named Entity Recognition in Traditional Chinese medicine Literature Data for Obesity Based on Large Language Models** 在中医肥胖文献实体识别上，经多轮提示优化的DeepSeek-R1在测试集F1达到0.927。 [Hubei University of Chinese Medicine] [[DOI](https://doi.org/10.1145/3833450.3833478)]
- [*Applied Intelligence*] **KDC-NER** 知识引导数据增强+大模型微调的中医嵌套命名实体识别框架 [江西中医药大学] [[DOI](https://doi.org/10.1007/s10489-026-07095-3)]

</details>

<details>
<summary>2025 · 5</summary>

- [*npj Digital Medicine*] **补充替代医学文献抽取语言模型** 用于补充替代医学文献数据抽取与偏倚风险评估的语言模型 [兰州大学] [[DOI](https://doi.org/10.1038/s41746-025-01457-w)]
- [*Scientific Reports*] **双通道知识注意力辨证模型** 双通道知识注意力的中医辨证NLP模型，缓解生僻字与术语抽取难题 [[DOI](https://doi.org/10.1038/s41598-025-96404-w)]
- [*Lecture Notes on Data Engineering and Communications Technologies*] **中医药专利关系抽取** 用大语言模型和多样化语义交互抽取中医药专利中的关系 [湖北工业大学] [[DOI](https://doi.org/10.1007/978-3-032-10344-4_1)]
- [*Scientific Reports*] **中医病历嵌套实体识别** 识别中医电子病历里套在一起的实体，比如症状和它所在的部位。2025 年发表在 Scientific Reports。 [[DOI](https://doi.org/10.1038/s41598-025-22283-w)]
- [*J Evid Based Med*] **怎样把辨证规则和神经网络放在同一套系统里** 研究将辨证拆成多个层次，用 TCM-BERT-CNN 从文本识别证素，再用已有规则和疾病、证候之间的关系组织预测。读者可以沿着这些步骤查看系统的判断依据。 [[DOI](https://doi.org/10.1111/jebm.70016)] [[Europe PMC](https://europepmc.org/article/MED/40176367)]

</details>

<details>
<summary>2024 · 2</summary>

- [*Journal of the American Medical Informatics Association*] **LLM 腧穴定位关系抽取** 大语言模型关系抽取案例研究：腧穴定位知识 [中国中医科学院，The University of Texas MD Anderson Cancer Center , Houston, TX 77030] [[DOI](https://doi.org/10.1093/jamia/ocae233)]
- [*Frontiers in Artificial Intelligence*] **Evi-BERT** 中医RCT证据自动抽取的信息抽取模型开发与验证 [北京航空航天大学，北京中医药大学] [[DOI](https://doi.org/10.3389/frai.2024.1454945)]

</details>

<details>
<summary>2023 · 1</summary>

- [*CCL 2023*] **中医病历的切诊描述怎样标注和抽取** 研究以一万多条中医临床记录为基础，同时标注切诊信息、分词和词性，并在三个任务间共享编码器。可用来比较不同标注任务怎样相互补充。 [[论文](https://aclanthology.org/2023.ccl-1.31/)]

</details>


<a name="catalog-topic-6"></a>

## 评测论文（101）

基准和考试；要下载评测集走「数据集」

<details>
<summary>2026 · 57</summary>

- [*arXiv*] **Chen C 等 2026：脉象能预测年龄吗？公开中医脉诊数据集的受试者级协变量控制重分析（arXiv）** Chi-Sheng Chen、Yi-Wei Liao、Kang-Lin Hsieh、Wei-An Hou、Sheng-Chieh Huang 在 arXiv 提交《Does the Pulse Know Your Age? A Subject-Level, Covariate-Controlled Re-analysis of a Public TCM Pu… [Chi-Sheng Chen 等] [[arXiv](https://arxiv.org/abs/2612.27769)] [[PDF](https://arxiv.org/pdf/2612.27769.pdf)]
- [*JMIR Medical Informatics*] **Wu Q 等 2026：面向中医临床医案相似病例检索的结构感知临床证据检索框架（JMIR Med Inform）** Wu Q、Lu Y、Tong X、Tang Z、Xu S（中国中医科学院中医基础理论研究所等）在 JMIR Medical Informatics 发表《A Structure-Aware Clinical Evidence Retrieval Framework for Similar-Case Search in Traditional Chinese… [中国中医科学院中医基础理论研究所，中国中医科学院中医药信息研究所] [[DOI](https://doi.org/10.2196/99934)] [[PMC](https://europepmc.org/articles/PMC13876305)]
- **ONANAONA/provenance-tcm-graphrag** 可溯源多源 GraphRAG 中医透明问诊研究的官方代码、评测基准与实验产物仓库。 [ONANAONA] [[代码](https://github.com/ONANAONA/provenance-tcm-graphrag)]
- [*arXiv*] **OmniTongue: A Comprehensive MLLM Benchmark for Automated Tongue Diagnosis in Traditional Chinese Medicine** 东北大学徐柳怡、郭云、李树生、张学文、钱一宁、卢安阳等提出面向中医舌诊的多模态大模型评测基准 OmniTongue。论文称其整合1351张经专家核验的舌象与21616条指令对，覆盖16个临床维度、分区标注和66个细粒度标签，用于考察多模态大模型对舌象全局与局部病理特征的理解。作者报告现有多模态大模型仍有明显差距，医学专用模型也未显示稳定的领域优势。 [Northeastern University] [[论文](https://arxiv.org/abs/2611.22652)] [[PDF](https://arxiv.org/pdf/2611.22652)]
- [*Frontiers in Digital Health*] **Zhou et al. 2026: Clinically grounded evaluation of large language models for traditional Chinese medicine** Chongyun Zhou（周崇云）、Yifan Wang、Chuchu Zhang、Yichen Bai、Huajun Sun、Yang Liu 与 Haiyan Li 在 Frontiers in Digital Health 发表观点文章，讨论如何对中医大模型做有临床依据的评价。 [Institute of Information on Traditional Chinese Medicine, China Academy of Chinese Medical Sciences，Dongfang Hospital, Beijing University of Chinese Medicine，Monitoring and Statistical Research Center, National Administration of Traditional Chinese Medicine] [[官方全文](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.2009170/full)] [[官方PDF](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.2009170/pdf)] [[DOI](https://doi.org/10.3389/fdgth.2026.2009170)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13774122/)]
- [*Frontiers in Medicine*] **LEAF：大模型抽取症状后的多目标进化特征选择与可解释中医呼吸系证候辨证基准（Luo 等）** Luo、Ding、Zhang、Miao、Shi 提出 LEAF 两阶段框架，在公开 TCM-SD 基准的 3,253 条记录、14 种呼吸系证候上，先用大模型抽取 35 项来自公开中医来源的症状本体，再比较 NSGA-II、SPEA2、CMOPSO、NSDE 等四种多目标进化算法做可解释特征选择。文中在三种可替换大模型里将 Qwen2。 [长春中医药大学，长春中医药大学附属医院肺病科] [[DOI](https://doi.org/10.3389/fmed.2026.1990580)] [[论文](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1990580/full)]
- [*Medical Review*] **Wang等：Rethinking large language model evaluation in traditional Chinese medicine: toward quality-grounded standards and fine-grained assessment** Huaiyu Wang、Ji Wang、Qi Wang在Medical Review（2021）2026年第6卷第5期发表的评述（DOI 10.1515/mr-2026-0006，PMCID PMC13690056，页码435—438，电子出版日期2026-09-10）。 [北京中医药大学] [[DOI](https://doi.org/10.1515/mr-2026-0006)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13690056/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42923809/)]
- **liulun0826-oss/TCM-Chain** TCM-Chain 论文官方开源实现，提供面向可解释中医推理的大规模评测基准与神经符号基线方法。 [liulun0826-oss] [[代码](https://github.com/liulun0826-oss/TCM-Chain)]
- [*Future Internet (MDPI)*] **RAG+LoRA 中医执照考试推理架构** RAG+LoRA生成式架构，构建台湾中医师执照考试11,476题（2005–2025）数据集，准确率61.0%→89.0%+（Future Internet） [Chung Shan Medical University Hospital，Chung Shan Medical University] [[DOI](https://doi.org/10.3390/fi18060280)]
- [*arXiv*] **证伪导向的可审计辨证协议** 在公开TCMEval-SDT的200例辨证上，用与具体模型无关的证伪协议约束可审计决策，强调输出纪律而不只是换更大的模型 [[论文](https://arxiv.org/abs/2610.18298)]
- [*Frontiers in Plant Science*] **药用植物多模态大模型评测** 多模态LLM药用植物识别系统评测 [绍兴文理学院] [[DOI](https://doi.org/10.3389/fpls.2026.1765281)]
- [*Frontiers in Medical Technology*] **胸痹/冠心病的中西医数据治理** 以胸痹（冠心病）为例，按 HL7 FHIR 和 SNOMED CT 建了 9 个子集、352 个数据元，其中 42.6% 是中医专用。触发引擎有 128 条规则。前瞻对照纳入 972 人。 [[DOI](https://doi.org/10.3389/fmedt.2026.1759773)]
- [*Digital Chinese Medicine*] **知识图谱增强的长尾证候辨证** 用知识图谱增强长尾学习，做中医证候辨证。 [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.005)]
- [*Journal of Evidence-Based Medicine*] **中医证候诊断标准适用性评价指南** 用德尔菲法给出证候诊断标准的适用性评价指南，共 5 个域、25 条：可获得性、可读性、可实施性、可接受性和总评。每条按 5 点量表打分。 [[DOI](https://doi.org/10.1111/jebm.70153)]
- [*Journal of Evidence-Based Medicine*] **中医考题大/轻量模型对比** 大规模与轻量级LLM中医考题系统对比 [河南大学第一附属医院] [[DOI](https://doi.org/10.1111/jebm.70118)]
- [*Journal of Traditional Chinese Medical Sciences*] **中医智能预问诊临床评估** LLM智能预问诊系统三甲医院临床评估，采用医-AI-患三元模式 [北京中医医院] [[DOI](https://doi.org/10.1016/j.jtcms.2026.06.002)]
- [*Frontiers in Medicine*] **中医教育AI导师评估** 跨认知层级的多模态LLM中医教育评估 [北京中医药大学] [[DOI](https://doi.org/10.3389/fmed.2026.1893231)]
- [*Scientific Reports*] **中医执业考试三模型评估** Gemini等3个LLM在中医国家执业医师考试上的系统评估 [上海交通大学] [[DOI](https://doi.org/10.1038/s41598-026-49200-z)]
- [*Guidelines and Standards of Chinese Medicine*] **中医大模型临床实践评测方法** 针对现有医学大模型评测以西医范式为主、缺少中医专用标准的问题，构建面向临床实践的中医大模型评测方法 [中国中医科学院] [[DOI](https://doi.org/10.1097/gscm.0000000000000123)]
- [*npj Digital Medicine*] **中医场景中医疗大模型的提示词效应** 在中医任务上评估16个大模型，说明提示词效应随模型而变，制约医疗大模型在中医场景的稳定部署 [长庚纪念医院，阳明交通大学，长庚大学] [[DOI](https://doi.org/10.1038/s41746-026-03397-5)]
- [*JMIR Formative Research*] **中医临床决策5-LLM对比** 5个LLM中医临床决策能力对比研究 [南京中医药大学] [[DOI](https://doi.org/10.2196/80167)]
- [*arXiv*] **TongueDx2** 舌诊深度学习设计空间系统消融研究（20+模型版本），含5109图像/976专家标注 [[论文](https://arxiv.org/abs/2607.28148)]
- [*arXiv*] **TCMQA** 论文报告38,279题和101名执业医师；当前HF数据卡为qa 33,872题、医师标注5,250题（102名医师、15,151次作答）。两个配置不可直接相加为独立题数，使用时需固定公开版本。CC BY-NC-SA 4.0。 [[论文](https://arxiv.org/abs/2609.33014)] [[数据集](https://huggingface.co/datasets/TechTCM/TCMQA)]
- [*Frontiers in Artificial Intelligence*] **TCMI-F-6D** 中医信息学跨学科基础能力六维基准 [安徽中医药大学] [[DOI](https://doi.org/10.3389/frai.2026.1780967)] [[代码](https://github.com/123adf-dev/TCMI-F-6D-Benchmark)]
- [*arXiv*] **TCMClinicalReason-Bench** 这篇预印本分别考查回答是否有病例依据、各步推理是否一致。作者比较七个模型，报告的跨步骤逻辑一致性为 60.8% 至 66.8%。这一分数不能当作诊疗准确率。 [南京中医药大学] [[论文](https://arxiv.org/abs/2610.04215)] [[代码](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench)] [[版本说明](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md)]
- [*ICIC 2026*] **TCMBenchEval** 基于真实临床医案的LLM中医评测基准 [汕头大学] [[DOI](https://doi.org/10.1007/978-981-92-3498-1_1)]
- [*WISE 2025*] **TCM-Eval (WISE 2025)** 天津大学、天津大学福州国际联合学院、天津中医药大学及其第一附属医院、天津大学国际工程师学院合作的多维中医评测框架；与智明堂TCM-Eval（arXiv 2511.07148）同名但为不同工作 [天津大学，天津大学福州国际联合学院，天津中医药大学，天津中医药大学第一附属医院，天津大学国际工程师学院] [[DOI](https://doi.org/10.1007/978-981-95-7251-9_15)]
- [*Scientific Data*] **TCM-BEST4SDT** TCM-BEST4SDT 把 300 份辨证论治案例与知识、伦理、安全三类各 100 道题放在同一基准中。论文、评测代码和数据版本分别列出。 [中国中医科学院，中国科学院，天津大学] [[DOI](https://doi.org/10.1038/s41597-026-07587-4)] [[预印本](https://arxiv.org/abs/2512.02816)] [[代码](https://github.com/DYJG-research/TCM-BEST4SDT)] [[数据集](https://doi.org/10.6084/m9.figshare.30615956.v8)]
- [*Communications Medicine*] **TCM-3CEval** 研究用 450 个评测项目比较 8 种模型，并邀请中医药研究生参与对照。分别检查基础知识、经典理解和临床决策，也测试改变选项顺序后的回答是否一致。 [[论文](https://arxiv.org/abs/2503.07041)] [[正式发表](https://doi.org/10.1038/s43856-026-01631-5)] [[校方报道](https://www.shutcm.edu.cn/2026/0519/c6665a173384/page.htm)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13392112/)] [[评测](https://medbench.opencompass.org.cn/track)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42120739/)]
- [*Frontiers in Medicine*] **Supporting postgraduate exam preparation with large language models: implications for traditional Chinese medicine education** 在2023年中医考研题上，文心一言准确率50.30%、ChatGLM为46.67%，两者都超过及格线，医学人文模块得分最高。 [Beijing University of Chinese Medicine，Dongzhimen Hospital Affiliated to Beijing University of Chinese Medicine，Changchun University of Chinese Medicine，Leipzig University] [[DOI](https://doi.org/10.3389/fmed.2025.1667104)]
- [*JMIR*] **STC-NF：中医症状术语两段式规范化** 针对一条原文对应多个症状、缺少行业标准术语的问题，先把症状拆成 12 类细粒度语义，再用三个命名实体识别模型做两段式规范化，拼回标准术语。数据来自电子病历。 [[DOI](https://doi.org/10.2196/85825)]
- [*Explore (NY)*] **韩医肾虚问卷给抑郁筛查模型增加了哪些信息** 研究使用 1,000 人的基线资料，结合肾虚问卷、社会支持和身体质量指数，预测受试者是否达到抑郁量表阈值。预测目标是量表分组，临床诊断还需单独评估。 [[DOI](https://doi.org/10.1016/j.explore.2026.103449)] [[Europe PMC](https://europepmc.org/article/MED/42134197)]
- [*Int J Clin Pharm*] **七个大模型怎样回答围产期用药咨询中的中药问题** 研究团队从 15,280 条咨询记录中整理出 64 道题，由专业人员评价七个模型的回答。中药咨询是其中一个分组，阅读结果时需区分分组表现和总体表现。 [[DOI](https://doi.org/10.1007/s11096-026-02138-8)] [[Europe PMC](https://europepmc.org/article/MED/42043690)]
- **Med-Bench-Arena** 面向医学与中医药LLM/Agent的开源评测平台，支持HF/vLLM/LiteLLM、多模态与中医特色指标（ZhongJing团队） [[代码](https://github.com/pariskang/Med-Bench-Arena)]
- [*Scientific Data*] **MTCMB** 中医多任务评测基准，12 个数据集、7,100 个样本，覆盖知识、推理、方剂与安全任务（Scientific Data 2026）。 [[论文](https://arxiv.org/abs/2506.01252)] [[代码](https://github.com/Wayyuanyuan/MTCMB)] [[正式发表](https://doi.org/10.1038/s41597-026-07967-w)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43052320/)]
- [*arXiv*] **MMIR-TCM** 先定位舌体，再用视觉语言模型结合检索到的信息完成分析。项目页列出 MedTCM 和 TDEU 的设计，核查时仍标注代码待发布。 [[论文](https://arxiv.org/abs/2607.01814)] [[项目说明](https://github.com/jw-chae/MMIR-TCM)]
- [*arXiv*] **LingLanMedBench（灵兰）** LingLanMedBench（原 LingLanMiDian）：5 大域、13 个子任务，共 25,620 条专家核验样本；每个子任务从完整集内选取 400 条构成 Hard 子集。 [北京交通大学等] [[论文](https://arxiv.org/abs/2602.01779v2)] [[代码](https://github.com/TCMAI-BJTU/LingLan)] [[网站](http://tcmnlp.com)]
- [*arXiv*] **Learning from Expert-Corrected Misdiagnoses: A Self-Evolving Consultation Agent for Traditional Chinese Medicine after Failed Treatment** 提出误治后再诊互动基准 TCM-MisDx（820例）与自我演化问诊智能体 TCM-SEA；作者报告在封闭测试集上综合分由61.8提升至65.5，治疗惯性率有所下降。文中指标均为作者自报，未见独立数据集下载入口。 [中国中医科学院实验研究中心，北京科技大学] [[论文](https://arxiv.org/abs/2610.40663)]
- [*J Nurs Manag*] **中医护理人员如何看待人工智能** 华南地区 3 家医院和 30 家社区卫生服务中心的 590 名中医护理人员参与问卷调查。分析按态度特征分组，研究的是使用者看法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42982505/)] [[DOI](https://doi.org/10.1155/jonm/6814652)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13735534/)]
- [*Brain Behavior and Immunity Integrative*] **Large language models vs traditional Chinese medicine clinical reasoning: Analysis of a single migraine case study** 在一份标准化偏头痛病例上，9个大语言模型与两名中医师及已发表病例对照作答，32名专家盲评；GPT o3、Qwen 3和Gemini 2.5 Pro在部分维度上不低于对照，Aya Expanse 32B得分更低。 [Harvard University，Massachusetts General Hospital] [[DOI](https://doi.org/10.1016/j.bbii.2026.100192)]
- [*arXiv*] **Large Language Models Versus Physicians in Traditional Chinese Medicine: A Real-World Clinical Case Evaluation** 作者收集62家医院349例脱敏门诊病例，用其中60例比较16个大语言模型和60名执业中医师，并由5名资深中医专家按9个诊疗维度盲评。 [University of Missouri，Seventh People's Hospital of Shanghai，Yunnan University of Traditional Chinese Medicine，Northwestern University] [[论文](https://arxiv.org/abs/2609.17544)]
- [*JMIR Formative Research*] **Korean Medical Consultation With Open-Weight Large Language Models: Pilot Comparative Evaluation of Retrieval-Augmented Generation With Metadata Filtering** 用开源权重大模型和检索增强做韩医问诊聊天机器人，并比较带元数据过滤的检索增强效果。 [[DOI](https://doi.org/10.2196/72604)]
- [*Frontiers in Medicine*] **Knowledge-guided adaptive educational support for traditional Chinese medicine using large language models and knowledge graphs: integrating Confucian educational principles** 该智能中医辅导系统把大语言模型接到由《医宗金鉴》构建的知识图谱上；125名学生志愿者中102份问卷纳入分析，集成系统的即时后测成绩高于纯大语言模型组和自学组。 [Anhui University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.3389/fmed.2026.1943401)]
- [*AI Engineering*] **Knowledge of Chatbots on Oriental Medicine-Based Theory and Practice of Acupuncture Is Inferior to That on Western Medicine-Based Acupuncture-Transmitted Infections** 用 2528 道东方医学针灸理论与操作题、100 道针灸相关感染题，比较五个免费聊天机器人（ChatGPT、Claude、Copilot、Gemini、Perplexity）和三个订阅版（ChatGPT、Claude、Perplexity）。针灸理论中位分 75%，低于感染题的 86%。 [National Chung Hsing University，Tung Wah College，The University of Hong Kong，Fuke Fengze Chinese Medicine Clinic] [[DOI](https://doi.org/10.53941/aieng.2026.100004)]
- [*medRxiv*] **KampoBench** 医师修订的汉方问诊基准：74个问诊场景、310条对话级评分标准，评的是问诊应用而不是考试得分 [[DOI](https://doi.org/10.64898/2026.10.07.26365005)]
- [*ICIC 2026*] **GraphRAG or Fine-Tuning? Evaluating Knowledge Integration via Manually Extracted Graphs in Traditional Chinese Medicine** Tong、Lin、Cai 在 ICIC 2026（LNCS）比较基于人工抽取中医知识图谱的 GraphRAG 与微调，评估知识注入效果。篇目、作者与 2026年7月15日在线出版信息核验自 Crossref。 [[DOI](https://doi.org/10.1007/978-981-92-3495-0_22)] [[论文](https://link.springer.com/10.1007/978-981-92-3495-0_22)]
- [*arXiv*] **Fu-TCM: a multimodal large language model that learns traditional Chinese medicine diagnostic reasoning** 介绍 Fu-TCM 的多模态辨证推理框架与 Bianzheng-Grounded Policy Optimization；作者报告 27B 模型在六个中医文本、视觉与辨证基准上取得最高宏平均准确率。文中自建的 Fu-bianzheng 等评测集未见独立公开下载入口。 [复旦大学，福建中医药大学附属人民医院] [[论文](https://arxiv.org/abs/2610.38333)]
- [*Terminology*] **From readable to executable** 研究用 80 个中医术语测试 ChatGPT-4o。每个术语先选一种英译，再解释理由，最后切换到标准编写场景，观察选择是否改变。附表可逐项查看模型回答。 [University of Malaya] [[DOI](https://doi.org/10.1075/term.00097.yu)] [[数据](https://doi.org/10.5281/zenodo.21783713)]
- [*proceedings-article*] **Evaluating Semantic Fidelity and Cohesion in NMT and LLM-based Translation of Traditional Chinese Medicine Classics** 在中医经典英译上，以BERTScore对照人工参考译文，DeepSeek的语义保真高于Google Translate和ChatGPT-5，而ChatGPT-5的句间语义连贯更好。 [Northwestern Polytechnical University，Air Force Engineering University] [[DOI](https://doi.org/10.1109/icnlp69856.2026.11528039)]
- [*Current Bioinformatics*] **Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine** 作者用GPT-4o、GPT-5、DeepSeek-V3和DeepSeek-R1、六种提示，在知网、万方、PubMed和Embase上检索银屑病、新冠肺炎和2型糖尿病文献；去重后的金标准集有182条记录（分别为50、74和58条）。 [China Academy of Chinese Medical Sciences，Hunan University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.2174/0115748936492177260915061800)]
- [*Expert Systems with Applications*] **DCB（中医动态临床基准）** 从 205 个临床病例构建医患对话，加入误导性症状或诊断信息，评测问诊、辨证、处方与分析任务。 [华东师范大学] [[DOI](https://doi.org/10.1016/j.eswa.2026.132267)]
- [*JMIR Formative Research*] **ChatGPT、DeepSeek与医师针灸方案对照** 比较ChatGPT、DeepSeek和医师生成的针灸治疗方案 [[DOI](https://doi.org/10.2196/95851)]
- [*Front Med (Lausanne)*] **预测老年人体质类别及随时间的变化** 模型开发使用 54,990 条记录，外部验证使用 2,181 条。研究同时考查当前分类和后续变化，记录数与独立人数需要区分。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41626222/)] [[DOI](https://doi.org/10.3389/fmed.2026.1698576)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12852432/)]
- [*arXiv*] **AcupunctureBench** 东北大学谭文军等提出面向针灸领域的多模态大模型评测基准，覆盖文本、图像和视频，含58,526道题目与1,216条视频样本，并评测14个大语言模型、14个多模态大模型和4个视频基础模型。论文称另有专用评测网站。文中规模与结果均为作者自报；匿名Hugging Face仓库为手动门禁且无数据卡，本次未作为独立公开数据集收录。 [东北大学，天津中医药大学，广东工业大学，哈尔滨工业大学（深圳）] [[论文](https://arxiv.org/abs/2611.05399)] [[评测](https://acupunctureeval.daytime001.xin)]
- [*Tokai J Exp Clin Med*] **KAMPO365 的判断与汉方专科医生有多一致** 两家医院共 20 人参加研究。系统与医生在虚实、寒热及方剂选择上的一致率不同，适合查阅不同任务如何分别评分。小样本结果不宜外推。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42366780/)]
- [*Pattern Recognition*] **ATCMD-Bench** 首个Agentic中医诊断基准，通过多智能体模拟问诊评估LLM诊疗能力 [华南理工大学] [[DOI](https://doi.org/10.1016/j.patcog.2026.113679)]
- [*Technol Health Care*] **背部穴位定位的视觉投影系统如何验证** 系统先定位背部区域，再通过视觉投影和激光引导显示位置。研究区分模型定位误差和设备整体误差。 [[DOI](https://doi.org/10.1177/09287329261515559)] [[Europe PMC](https://europepmc.org/article/MED/43208884)]

</details>

<details>
<summary>2025 · 22</summary>

- [*Expert Systems with Applications*] **针灸大模型驯化与生成评估 (Taming LLMs for Acupuncture)** 面向针灸推拿诊断的大模型驯化方法，并在语义相似度层面评估生成质量 [[DOI](https://doi.org/10.1016/j.eswa.2024.125920)]
- [*JMIR Medical Informatics*] **辨证思维评测 (Syndrome Differentiation Thinking)** 评估并提升大语言模型中医辨证思维能力的方法开发研究 [[DOI](https://doi.org/10.2196/75103)]
- [*Bulletin of the World Health Organization*] **国际疾病分类与传统医学数据缺口** 讨论国际疾病分类体系里传统医学数据仍然缺失的问题。 [[DOI](https://doi.org/10.2471/blt.25.293540)]
- [*BMC Medical Informatics and Decision Making*] **中医症状的细粒度实体与关系抽取** 针对病历里半结构化、会嵌套的症状描述，做细粒度症状实体和关系抽取，避免粗标注把信息丢掉。 [[DOI](https://doi.org/10.1186/s12911-025-03257-4)]
- [*UbiComp Companion 2025*] **中医大模型误导信息检测评测** 评估大语言模型的中医知识表现与误导信息检测能力。 [清华大学] [[DOI](https://doi.org/10.1145/3714394.3756275)]
- [*JMIR Formative Research*] **中医卒中LLM评测** 中医卒中领域LLM定量基准研究 [成都中医药大学] [[DOI](https://doi.org/10.2196/81545)]
- [*Frontiers in Pharmacology*] **中医临床指南遵循评估** LLM遵循中医临床实践指南的内容分析评估 [兰州大学] [[DOI](https://doi.org/10.3389/fphar.2025.1649041)]
- [*CCL 2025*] **TCM-TBOSD 辨证论治评测** 怎样比较四篇参赛方法？先看辨证与辨病的平均准确率，再看药名列表的重合度和长度。评测有 10 种证型、4 种疾病、381 味药。它没有评估剂量或疗效。表 2 列出八队的 B 榜分数。 [齐鲁工业大学（山东省科学院），山东中医药大学附属医院] [[论文](https://aclanthology.org/2025.ccl-2.45/)] [[PDF](https://aclanthology.org/2025.ccl-2.45.pdf)] [[代码](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation)] [[申请说明](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)] [[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)]
- [*NeurIPS 2025*] **TCM-Ladder** 中医多模态问答基准，含 52,169 个问答对，并包含图像、音频和视频数据（NeurIPS 2025）。 [[论文](https://arxiv.org/abs/2505.24063)] [[代码](https://github.com/orangeshushu/TCM-Ladder)] [[HF](https://huggingface.co/datasets/timzzyus/TCM-Ladder)] [[榜单](https://tcmladder.com)] [[正式发表](https://proceedings.neurips.cc/paper_files/paper/2025/file/cbdd26a4490f5a8dad0d732508714029-Paper-Datasets_and_Benchmarks_Track.pdf)]
- [*arXiv*] **TCM-5CEval** 在 TCM-3CEval 的三个维度上增加中药与方剂、针灸推拿等非药物疗法。研究者把每道单选题的五个选项轮换位置，看模型能否在同一道题上保持答案一致。 [[论文](https://arxiv.org/abs/2511.13169)] [[全文](https://arxiv.org/html/2511.13169v1)] [[评测](https://medbench.opencompass.org.cn/home)]
- [*npj Digital Medicine*] **TCM LLM针灸诊疗能力评估** 7个通用LLM与执业针灸师对照的真实病例评估（辨证/选穴/针法/方药），高影响力临床测评研究 [[DOI](https://doi.org/10.1038/s41746-025-01845-2)]
- [*JMIR Formative Research*] **Performance Assessment of ChatGPT-4.0 and ChatGLM Series in Traditional Chinese Medicine for Metabolic Associated Fatty Liver Disease: Comparative Study** 作者把87例经中医治疗的代谢相关脂肪性肝病病历交给ChatGPT-4.0、ChatGLM4、带知识库的ChatGLM4和ChatGLM3-6B，比较辨证论治、中西医概念混淆和治疗方案文本。 [Second Military Medical University，Chinese People's Liberation Army] [[DOI](https://doi.org/10.2196/66503)]
- [*arXiv*] **New Snow Tablets（新雪片）** 揭示通用与中医专用LLM依赖药名猜测成分的系统缺陷 [[论文](https://arxiv.org/abs/2504.03786)]
- [*JMIR Medical Education*] **GPT-4 作答台湾中医师执照考试** 用 GPT-4 回答 2022 年台湾中医师执照考试 480 题，并与两名持证中医师对照。直接选答和先解释再选答两种方式合在一起，模型准确率 43.9%，两名医师分别是 70% 和 78.4%。错误里约 55.3% 来自对中医概念的误解。这是执照考试和持证医师的对照，不是把证候、处方合理性和安全拦截分开测。 [[DOI](https://doi.org/10.2196/58897)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11939018/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40106227/)]
- [*Preprints.org（预印本）*] **GPT 台湾中医执业考试评估** GPT-3.5/GPT-4/GPT-4o 在台湾中医执业考试中的表现与可靠性分析（预印本） [[DOI](https://doi.org/10.20944/preprints202501.1787.v1)]
- [*J Integr Complement Med*] **GPT vs ERNIE 中医文化背景对比研究** 拿文化背景当线索，看 GPT 和 ERNIE 做中医执业医师考试时差在哪里。2025 年发表在 Journal of Integrative and Complementary Medicine。 [北京大学，College of Engineering, Boston University, Boston, MA, USA.] [[DOI](https://doi.org/10.1089/jicm.2024.0902)]
- [*IJCNN 2025*] **From Metaphor to Mechanism** LLM解码中医隐喻/取象语言并映射现代医学概念 [Shandong Normal University,Jinan,China，China Pharmaceutical University,Nanjing,China，The University of Tokyo,Tokyo,Japan，Universiti Tunku Abdul Rahman,Perak,Malaysia] [[论文](https://arxiv.org/abs/2503.02760)] [[正式发表](https://doi.org/10.1109/ijcnn64981.2025.11228098)]
- [*Integr Med Res*] **韩医师和随机森林在辨证时看重的症状是否一致** 研究把 21 名功能性消化不良患者的资料交给三名医生，再将医师指出的关键症状与随机森林的特征排序对照。样本较小，适合了解如何比较两套判断依据。 [[DOI](https://doi.org/10.1016/j.imr.2024.101115)] [[Europe PMC](https://europepmc.org/article/MED/39897574)]
- [*Front Physiol*] **用跨模态注意力对齐舌照和文字描述** 把同一案例的舌照和文字分别编码，再由注意力模块建立关联。读者可重点核对文字描述是否已经包含分类线索，以及模型如何拆分训练和测试样本。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40342857/)] [[DOI](https://doi.org/10.3389/fphys.2025.1580985)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12059375/)]
- [*arXiv*] **Conveying Imagistic Thinking in Traditional Chinese Medicine Translation: A Prompt Engineering and LLM-Based Evaluation Framework** 作者从《黄帝内经》选了四段基础条文，用提示引导DeepSeek V3.1传达隐喻和转喻，再让ChatGPT 5 Pro和Gemini 2.5 Pro模拟三类读者，在五个认知维度上给人工译文、基线译文和提示调整译文打分，提示调整译文全面最好。 [[论文](https://arxiv.org/abs/2512.01198)]
- [*The Electronic Library*] **Contemporary technological value of ancient Chinese medical books: an empirical patent citation analysis using large language models** 该文用大语言模型识别专利引文中的中医实体并分类引用意图；72.9%的专利引用知识融合程度低，《温病条辨》的技术影响排在所评古籍首位。 [Wuhan University，China Academy of Chinese Medical Sciences，Nanjing University] [[DOI](https://doi.org/10.1108/el-06-2025-0221)]
- [*J Integr Complement Med*] **针灸研究学会人工智能与数字健康小组的建议文章** 期刊题录确认了发布小组、年份和 DOI。本次数据库记录未附摘要，仅列研究建议文章入口，具体建议需查原文。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41182266/)] [[DOI](https://doi.org/10.1177/27683605251389440)]

</details>

<details>
<summary>2024 · 15</summary>

- [*Big Data Mining and Analytics*] **MedBench：中文医学大语言模型综合评测基准（相邻工作）** Liu 与 Hu 共同第一，Zhang 通讯。2024 年发表于 Big Data Mining and Analytics 的中文医学大模型评测基准与云平台，含 300,901 题、43 个临床专科，并采用题答隔离和循环洗牌。这不是中医或中药专评。正确 DOI 为 10.26599/BDMA.2024。 [上海人工智能实验室，上海交通大学医学院附属瑞金医院，香港中文大学（深圳），四川大学华西医院] [[DOI](https://doi.org/10.26599/BDMA.2024.9020044)] [[论文](https://www.sciopen.com/article/10.26599/BDMA.2024.9020044)] [[评测](https://medbench.opencompass.org.cn)]
- [*arXiv*] **用《伤寒论》检验八纲表里辨证** 用《伤寒论》的经验数据，把八纲里的表里看成降维，检验表里是否包含最多的症状信息、是否更抽象，以及是否有助于选方。 [[论文](https://arxiv.org/abs/2409.19531)]
- [*SCIS-ISIS*] **汉方问诊虚拟病人** 构建汉方问诊的虚拟病人，用来加强对汉方病机概念的理解和共情。 [[DOI](https://doi.org/10.1109/scisisis61014.2024.10759962)]
- [*南京中医药大学学报*] **中医标准化评估基准** 覆盖13个学科共29506道题的中医测评基准，系统评测3个通用模型与5个中文医疗模型 [成都中医药大学] [[DOI](https://doi.org/10.14148/j.issn.1672-0482.2024.1383)]
- [*arXiv*] **Utilizing Large Language Models for Named Entity Recognition in Traditional Chinese Medicine against COVID-19 Literature: Comparative Study** 作者整理389篇中医药抗新冠文献，人工标注其中48篇的6类实体；模糊匹配下ChatGPT在6项任务中的5项超过BERT问答模型，精确匹配则相反，且GPT-4在药材、靶点和研究方法上的F1都未超过0.5。 [Institute of Basic Theory for Chinese Medicine，GESIS - Leibniz Institute for the Social Sciences，University of Bonn] [[论文](https://arxiv.org/abs/2408.13501)]
- [*arXiv*] **TCMD** 面向大模型评测的中医执业考试选择题集（论文报告约 2851 训 / 600 测）；独立打开论文页未见官方 GitHub 或 Hugging Face 下载 [[论文](https://arxiv.org/abs/2406.04941)]
- [*Integrative Medicine Research*] **TCM-BERT-CNN 整体证候分类** 从公开指南和教材整理专家知识，用 BERT 和卷积神经网络，由症状直接预测多个证候，并用十折交叉验证。 [[DOI](https://doi.org/10.1016/j.imr.2023.101019)]
- [*IEEE International Conference on Medical Artificial Intelligence (MedAI)*] **Reunderstanding of the Classification of Syndromes in the Traditional Chinese Medicine Classic “Shang Han Lun” Based on Large Language Models** 作者从《伤寒论》三阳病条文中选取10条，用中英文ChatGLM4.0和ChatGPT-4.0按现代医学共识重新归类；四个结果里中文ChatGLM4.0最接近原书三阳分类，英文ChatGLM4.0偏离最大。 [Beijing University of Chinese Medicine，China Academy of Chinese Medical Sciences，Wangjing Hospital of China Academy of Chinese Medical Sciences，Institute of Basic Theory for Chinese Medicine] [[DOI](https://doi.org/10.1109/medai62885.2024.00052)]
- [*PLoS One*] **ChatGPT 在中医临床医学硕士入学考试中的表现** 从 2021、2022 年试题选出 330 道单选和多选题，排除含图表的题目。结果适合比较文本考试表现，不能外推到图像理解或临床能力。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38573944/)] [[DOI](https://doi.org/10.1371/journal.pone.0301702)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10994287/)]
- [*Journal of Translational Medicine*] **LLM 中医语言文化偏差研究** 比较不同国家大模型的中医表现，论证本土化模型的必要性 [Zhujiang Hospital，Southern Medical University，Shanghai Jiao Tong University，Shanghai First People's Hospital] [[DOI](https://doi.org/10.1186/s12967-024-05128-4)]
- [*Research Square（预印本）*] **GPT-4 中医研究生考试评估** GPT-4 与国产主流大模型在中医研究生考试数据集上的表现评估（预印本） [China Academy of Chinese Medical Science，中国中医科学院，北京中医药大学，Changchun University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.21203/rs.3.rs-4392855/v1)]
- [*대한한의학회지*] **Development of an LLM-based CPX Practicing Chatbot for Korean Medicine Education: Implementation of Automated Scoring and Feedback Generation Framework** 韩医临床技能考试练习聊天机器人中，Claude-3.5-Sonnet在全部样例上定量评分完全正确，平均耗时43.2秒，快于GPT-4。 [Gachon University，Pusan National University] [[DOI](https://doi.org/10.13048/jkm.24067)]
- [*Diagnostics (Basel)*] **机器学习如何帮助缩短韩国火病症状量表** 研究用 500 名韩国成年人的问卷比较不同题目组合，从原来的 15 项中筛出心理和躯体症状各一项。该研究的结论适用于这份问卷的精简任务。 [[DOI](https://doi.org/10.3390/diagnostics14212419)] [[Europe PMC](https://europepmc.org/article/MED/39518385)]
- [*arXiv*] **ChatGPT 中医知识理解探究** ChatGPT 对中医知识理解能力的评测 [[论文](https://arxiv.org/abs/2403.09164)]
- [*Chinese Medicine and Culture*] **ChatGPT 中医交互可行性研究** 以 ChatGPT 为例探讨交互式AI应用于中医的可行性与挑战 [上海中医药大学] [[DOI](https://doi.org/10.1097/MC9.0000000000000103)]

</details>

<details>
<summary>2023 · 7</summary>

- [*World Journal of Traditional Chinese Medicine*] **中医脉诊重测信度与评分者一致性** 两名印度中医执业者对300名受试者做双侧脉诊，评估重测信度和评分者之间是否一致。 [[DOI](https://doi.org/10.4103/2311-8571.388728)]
- **中医新冠文献 LLM 命名实体识别** 大语言模型用于中医新冠文献命名实体识别的比较研究（预印本） [[DOI](https://doi.org/10.2196/preprints.54346)]
- [*Zhongguo Yi Liao Qi Xie Za Zhi*] **舌诊设备技术评价应核对哪些信息** 文章讨论设备名称、性能参数、图像处理功能、使用方式和临床评价。适合区分图像算法的性能指标与整机评价材料。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36752014/)] [[DOI](https://doi.org/10.3969/j.issn.1671-7104.2023.01.016)]
- [*J Vis Exp*] **舌体分割模型的比较与操作演示** 比较多种图像分割模型。可对照像素准确率、召回率和平均交并比的不同含义，并关注复杂拍摄环境下的限制。PubMed 将这项工作列为视频资料。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37125807/)] [[DOI](https://doi.org/10.3791/65140)]
- [*Studies in Health Technology and Informatics*] **ICD-11 传统医学章与 SNOMED CT 的本体对照** 把 ICD-11 第26章的传统医学条目和 SNOMED CT 对照，用来建传统医学本体。 [[DOI](https://doi.org/10.3233/shti230249)]
- [*PLOS Digit Health*] **GPT-4 在韩国韩医师资格考试中的表现** 研究比较多种提示方式下的考试成绩。论文于 2025 年更正作者姓名和研究者标识，引用时应采用更正后的署名。考试表现不能代替临床评价。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38100393/)] [[DOI](https://doi.org/10.1371/journal.pdig.0000416)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10723673/)] [[更正](https://doi.org/10.1371/journal.pdig.0001000)]
- [*JMIR Medical Education*] **ChatGPT 针灸教育研究** ChatGPT 作为针灸学习工具的对照研究 [Seoul National University Hospital] [[DOI](https://doi.org/10.2196/47427)]

</details>


<a name="catalog-topic-7"></a>

## 平台 / 工具（13）

编目、门户、可运行工具

<details>
<summary>2026 · 6</summary>

- [*Fuyunxiong Beijing Health Technology Co., Ltd.*] **Meridian Bridge 离线穴位检索工具** 按编号、中文、拼音或英文找穴位。工具包附六张中英表，共 1,294 条记录。相同表格已按主题分别编目。 [[DOI](https://doi.org/10.5281/zenodo.24554027)] [[项目说明](https://lieke-ai.com/mb/data/)]
- **11010tianyi/awesome-Traditional_Chinese_medicine** 开源中医药知识检索、方剂分析、网络药理学与可视化原型工具仓库。 [11010tianyi] [[代码](https://github.com/11010tianyi/awesome-Traditional_Chinese_medicine)]
- [*arXiv*] **TCMIIES** 浏览器端零安装的LLM学术文献结构化信息抽取系统，面向中医等专科领域研究者 [[论文](https://arxiv.org/abs/2605.07507)]
- [*GitHub*] **tcm-cli** 在终端里用自然语言查中医。可以问方剂组成、从症状看证候，也可以核配伍。需要 Python 3.10 以上和一个大模型接口密钥。本地数据可以用命令拉下来，包括药材、方剂，以及 TCMSP、TCMID 等。许可是 MIT。仓库建于 2026 年 2 月。 [[代码](https://github.com/tigerneil/tcm-cli)]
- [*Science of Traditional Chinese Medicine*] **TCM Data Hub（谊元）** 谊元 (YiYuan) LLM驱动的中医数据平台 [中国医学科学院/北京协和医学院] [[DOI](https://doi.org/10.1097/st9.0000000000000118)]
- [*Front Public Health*] **深圳市中医院如何把大模型接入免陪照护病房** 深圳市中医院光明院区把本地运行的 DeepSeek 与病房设备连接，用于入出院管理、中医宣教、安全监测和延续护理等场景。文章记录单院建设过程，难以单独判断模型带来的效果。 [[DOI](https://doi.org/10.3389/fpubh.2026.1799247)] [[Europe PMC](https://europepmc.org/article/MED/42311993)]

</details>

<details>
<summary>2025 · 4</summary>

- [*Cell Discovery*] **神农Alpha** 西湖大学神农 Alpha：AI 驱动的天然药物知识智能编目、获取与翻译共享协作平台（Cell Discovery 2025） [西湖大学] [[DOI](https://doi.org/10.1038/s41421-025-00776-2)] [[网站](https://shennongalpha.westlake.edu.cn/)] [[论文](https://www.nature.com/articles/s41421-025-00776-2)] [[代码](https://github.com/shennong-program/shennongname)]
- [*GitHub*] **pro_TCMLLM** 一份把神农指令数据接到 ChatGLM-6B 上的 P-Tuning 脚本。正在启用的命令把前缀长度设为 128、学习率 2e-2，训练和验证文件放在 ShenNong_TCM_Dataset 目录，最长 3000 步，单卡 batch 为 4，梯度累积为 2，并打开 fp16。仓库建于 2025 年 11 月。 [[代码](https://github.com/GT-Kai/TCMLLM)] [[脚本](https://github.com/GT-Kai/TCMLLM/blob/main/BaseModels/ChatGLM-6B/ptuning/train.sh)]
- [*Integr Med Res*] **如何用 AI 持续更新韩医药针研究证据图** 论文介绍如何把文献筛选和整理工作接入持续更新的证据图，供追踪韩医药针研究。 [[DOI](https://doi.org/10.1016/j.imr.2025.101217)] [[Europe PMC](https://europepmc.org/article/MED/40896349)]
- [*IEEE BIBM 2025*] **DMease** 辅助中医师诊断和治疗糖尿病的人工智能工具 [北京邮电大学，北京中医药大学] [[DOI](https://doi.org/10.1109/bibm66473.2025.11356320)]

</details>

<details>
<summary>2024 · 1</summary>

- [*IEEE International Conference on Computational Intelligence and Applications (IC*] **IC-BERT: An Instruction Classifier Model Alleviates the Hallucination of Large Language Models in Traditional Chinese Medicine** IC-BERT用BERT文本过滤器限制中医大模型可回答的问题范围，以减少超出能力范围时生成虚假事实。 [Hainan University] [[DOI](https://doi.org/10.1109/iccia62557.2024.10719061)]

</details>

<details>
<summary>2023 · 2</summary>

- [*IJACSA*] **草药智能配送聊天机器人** AI 聊天机器人驱动的智能草药配送系统 [University of the Cordilleras，Naresuan University Hospital，Catanduanes State University] [[DOI](https://doi.org/10.14569/ijacsa.2023.0140358)]
- [*BMC Med Inform Decis Mak*] **用日语自然语言处理查询汉方用药信息** 研究以日本药局方收载的 33 个汉方制剂为对象，利用自然语言分类器把日语问题匹配到药品信息。 [[DOI](https://doi.org/10.1186/s12911-023-02230-3)] [[Europe PMC](https://europepmc.org/article/MED/37442993)]

</details>


<a name="catalog-topic-8"></a>

## 其他方法（129）

对齐、提示、专科任务

<details>
<summary>2027 · 1</summary>

- [*Biophysical chemistry*] **Investigation of supramolecular self-assembly in traditional Chinese medicine by computer simulations** Mengke S、Weishuo R、Xingxing D、Qing Z、Mingyue J、Xinhui P等 等于 2026.09.26 发表在 Biophysical chemistry 的中医药研究论文，围绕“Investigation of supramolecular self-assembly in traditional Chinese me… [[DOI](https://doi.org/10.1016/j.bpc.2026.107714)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42815324/)]

</details>

<details>
<summary>2026 · 74</summary>

- [*BMJ Open*] **Du L 等 2026：心力衰竭患者疾病自我管理与中医药辅助治疗知信行（KAP）中国横断面研究（BMJ Open）** Du L、Ren Y、Shang H、Wang S 等发表于 BMJ Open 的中国横断面临床研究（PMC13879404），系统评估心力衰竭患者在疾病自我管理及中医药作为辅助治疗融合应用中的知识、态度与实践（KAP）现状及影响因素。 [BMJ Open] [[论文](https://doi.org/10.1136/bmjopen-2025-114428)] [[PMC](https://europepmc.org/article/PMC/PMC13879404)]
- [*Complementary Therapies in Medicine*] **Lee H 等 2026：基于网络科学与可解释机器学习解析原发性痛经腧穴配伍与镇痛疗效（Complementary Therapies in Medicine）** Lee H、Park SH、Lee IS、Park SY 等（韩国圆光大学韩医学院）在 Complementary Therapies in Medicine 2026年第104卷发表《Beyond frequency: Disentangling acupoint usage and analgesic efficacy in primary dysmen… [圆光大学韩医学院] [[DOI](https://doi.org/10.1016/j.ctim.2026.103520)]
- [*Nursing ethics*] **Ethical challenges of Traditional Chinese Medicine nursing in general hospitals** Bian J、Cao L、Jia Y 等于 2026.12.15 发表在 Nursing ethics 的中医药研究论文，围绕“Ethical challenges of Traditional Chinese Medicine nursing in general hospitals”展开系统研究与分析。 [[DOI](https://doi.org/10.1177/09697330261517359)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43194332/)]
- [*Chinese Medicine*] **Tan J 等 2026：肺心汤通过 p53/HIF-1α 通路抑制肺动脉平滑肌细胞糖酵解缓解低氧性肺动脉高压（Chinese Medicine）** Tan J、Cao X、Dai A 等发表于 Chinese Medicine 的开放获取研究论文（PMC13866317），揭示中药复方肺心汤（Feixin decoction）通过调控 p53/HIF-1α 信号通路抑制肺动脉平滑肌细胞糖酵解、改善肺血管重构及缓解低氧性肺动脉高压的作用机制。 [Chinese Medicine] [[论文](https://doi.org/10.1186/s13020-026-01530-w)] [[PMC](https://europepmc.org/article/PMC/PMC13866317)]
- [*Frontiers in public health*] **Evidence and equity in implementing China’s traditional Chinese medicine plan for 2026–2030** Zhou C、Wang Y、Zhang C、Bai Y、Liu Y、Li H 等于 2026.12.12 发表在 Frontiers in public health 的中医药研究论文（开放获取），围绕“Evidence and equity in implementing China’s traditional Chinese medicine plan… [[论文](https://europepmc.org/article/PMC/PMC13856305)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13856305/)] [[PDF](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13856305/pdf/?tool=EBI)]
- [*Journal of Traditional Chinese Medicine*] **Xiong W 等 2026：基于三链三融框架的古代经典名方新药研发智能筛选模型研究（JTCM）** Xiong W、Chen S、Cheng X、Yang M、Zhou X（江西中医药大学计算机学院等）在 Journal of Traditional Chinese Medicine 发表《Research on an intelligent screening model for new drug development from classical f… [江西中医药大学计算机学院，江西服装学院] [[PMC](https://europepmc.org/articles/PMC13878434)]
- [*Journal of traditional Chinese medicine = Chung i tsa chih ying wen pan*] **Relationship between annual gnomon shadow variation and the Yin-Yang model in Traditional Chinese Medicine** MA Y、GAO W、LI R、HUANG D、XIE Q 等于 2026.12.05 发表在 Journal of traditional Chinese medicine = Chung i tsa chih ying wen pan 的中医药研究论文（开放获取），围绕“Relationship between annual gnomon shadow… [[论文](https://europepmc.org/article/PMC/PMC13878433)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13878433/)] [[PDF](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13878433/pdf/?tool=EBI)]
- [*Journal of traditional Chinese medicine = Chung i tsa chih ying wen pan*] **Genome-wide methylation study on subtypes of depressive disorder based on Traditional Chinese Medicine syndrome differentiation** BI X、ZHANG X、YU T、HU L、LIU F、JIANG X等 等于 2026.12.05 发表在 Journal of traditional Chinese medicine = Chung i tsa chih ying wen pan 的中医药研究论文（开放获取），围绕“Genome-wide methylation study on s… [[论文](https://europepmc.org/article/PMC/PMC13878430)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13878430/)] [[PDF](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13878430/pdf/?tool=EBI)]
- **exrff/host-targets-for-six-traditional-Chinese-medicine-formulas** 六种中药方剂宿主靶点功能注释与相似性检验论文的公开代码仓库。 [exrff] [[代码](https://github.com/exrff/host-targets-for-six-traditional-Chinese-medicine-formulas)]
- [*JAMA network open*] **Traditional Chinese Medicine for Insomnia, Depressive, and Anxiety Symptoms Within Primary Care: A Randomized Clinical Trial** Yu DJ、Tang HT、Fang H、Zhou K、Chan NY、Yu AP等 等于 2026.12.01 发表在 JAMA network open 的中医药研究论文（开放获取），围绕“Traditional Chinese Medicine for Insomnia, Depressive, and Anxiety Symptoms Within… [[DOI](https://doi.org/10.1001/jamanetworkopen.2026.49482)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43203478/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13883116/)] [[PDF](https://europepmc.org/articles/PMC13883116?pdf=render)]
- [*JMIR Medical Informatics*] **Su等：Traditional Chinese Medicine Knowledge Graph for Hypertension With Emotional Comorbidity: Development and Blinded Question-Answering Evaluation Study** 苏翔宇、赵晓霞、姚桂香、王玉在 JMIR Medical Informatics 2026 年第 14 卷发表的研究（JMIR Med Inform 2026;14:e101606，DOI 10.2196/101606），通讯作者为姚桂香和王玉。作者从 419 条中文文献的题名、关键词和摘要出发，用 Qwen2。 [山东中医药大学，山东中医药大学附属医院，山东大学齐鲁医院] [[DOI](https://doi.org/10.2196/101606)] [[论文](https://medinform.jmir.org/2026/1/e101606/)]
- [*Frontiers in Public Health*] **Zhou et al. 2026: Evidence and equity in implementing China’s traditional Chinese medicine plan for 2026–2030** 周崇云（Chongyun Zhou）、王一凡、张楚楚、白一晨、刘洋与李海燕在 Frontiers in Public Health 发表政策简报，讨论中国中医药发展“十五五”规划（2026—2030 年）落地中的证据与公平问题。官方全文页摘要写明：扩大供给本身不足以确立健康获益。 [Institute of Information on Traditional Chinese Medicine, China Academy of Chinese Medical Sciences，Dongfang Hospital, Beijing University of Chinese Medicine，Monitoring and Statistical Research Center, National Administration of Traditional Chinese Medicine] [[论文](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.2008413/full)] [[DOI](https://doi.org/10.3389/fpubh.2026.2008413)]
- [*Frontiers in Public Health*] **Wu 2026: Community TCM AI health services for older adults: a public source analysis of three cases and a proposed adherence support framework** 吴思彤（Sitong Wu）在 Frontiers in Public Health 发表政策与实践综述（Policy and Practice Reviews），分析社区面向老年人的中医人工智能健康服务，并提出依从性支持框架。 [The Fifth Clinical Medical College, Guangzhou University of Chinese Medicine] [[论文](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1994698/full)] [[DOI](https://doi.org/10.3389/fpubh.2026.1994698)] [[PDF](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1994698/pdf)]
- [*arXiv*] **Scent for Vent: Exploring Traditional Chinese Medicine Scents on Driving Fatigue in Autonomous Vehicles** Liang Luo、Nengyue Su、Yu Gu、Jiuyi Wang、Fuji Ren 等于 2026.11.26 发表在 arXiv 的中医药研究论文（开放获取），围绕“Scent for Vent: Exploring Traditional Chinese Medicine Scents on Driving Fatigue in Autonom… [[论文](https://arxiv.org/abs/2611.35887)] [[arXiv](https://arxiv.org/abs/2611.35887)] [[PDF](https://arxiv.org/pdf/2611.35887v1)]
- **l114514sh-cmyk/THz-TCM-DualView-Manifold** 面向中药材太赫兹时域光谱（THz-TDS）鉴别与跨基质验证的 Dual-View SW-MCUVE-Manifold 开源实现。 [l114514sh-cmyk] [[代码](https://github.com/l114514sh-cmyk/THz-TCM-DualView-Manifold)]
- [*Technology and Health Care*] **Yang N 等 2026：基于机器学习与神经网络的中医舌诊肝硬化风险预测探索性研究（Technology and Health Care）** Yang N、Cheng W、Fa L、Yu J 等（山东中医药大学中医学院）在 Technology and Health Care 发表《Application of artificial intelligence in traditional Chinese medicine: An exploratory study of a tongue diag… [山东中医药大学] [[DOI](https://doi.org/10.1177/09287329261505389)]
- [*Journal of ethnopharmacology*] **Shaoyao gancao decoction alleviates renal fibrosis by disrupting the NETs-EMT positive feedback loop through glycyrrhizic acid and paeoniflorin** Liu X、Zhao Y、Gao X、Guo Y、Huang Y、Li Y等 等于 2026.11.19 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Shaoyao gancao decoction alleviates renal fibrosis by disrupting the NETs-EMT posi… [[DOI](https://doi.org/10.1016/j.jep.2026.122680)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43057498/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43057498/)]
- [*Frontiers in Public Health*] **Huang et al. 2026: Effectiveness of an ICT-based Traditional Chinese Medicine Nursing and Health Management Platform for community-dwelling older adults with chronic diseases: a real-world study** 黄欣蕊（Xin-Rui Huang）、倪飞林、黄璐伊、赵鹏坡与通讯作者徐敏（Min Xu）在 Frontiers in Public Health 报告信息化中医护理与健康管理平台（ICT-TCM）用于社区慢性病老年人的真实世界前瞻性队列研究。 [Zhejiang Provincial Hospital of Chinese Medicine] [[论文](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1983786/full)] [[DOI](https://doi.org/10.3389/fpubh.2026.1983786)] [[PDF](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1983786/pdf)]
- [*Patient preference and adherence*] **Exploring Factors Influencing Patient Selection of Traditional Chinese Medicine in China** Zhao L、Yu J、Taghvatalab S、Qin L 等于 2026.11.19 发表在 Patient preference and adherence 的中医药研究论文（开放获取），围绕“Exploring Factors Influencing Patient Selection of Traditional Chinese Medicine… [[DOI](https://doi.org/10.2147/ppa.s617707)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43075481/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13792257/)] [[PDF](https://europepmc.org/articles/PMC13792257?pdf=render)]
- [*Journal of ethnopharmacology*] **Danggui Buxue decoction is associated with reduced diabetic kidney injury and tubulointerstitial fibrosis alongside modulation of GSK--3β/CCND1 signaling** Huo J、Wang X、Fang C、Ding C、Li Z、Wang T等 等于 2026.11.19 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Danggui Buxue decoction is associated with reduced diabetic kidney injury and tub… [[DOI](https://doi.org/10.1016/j.jep.2026.122677)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43057495/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43057495/)]
- [*Journal of ethnopharmacology*] **Gancao xiexin decoction ameliorates experimental colitis and reduces colonic CD4(+) tissue-resident memory T-cell accumulation** Wu J、Hu Y、He J、Wu J、Zhang Z、Ren G等 等于 2026.11.16 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Gancao xiexin decoction ameliorates experimental colitis and reduces colonic CD4(+) ti… [[DOI](https://doi.org/10.1016/j.jep.2026.122671)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43039302/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43039302/)]
- [*Frontiers in Pharmacology*] **Liang et al. 2026: An interpretable machine-learning model for Traditional Chinese Medicine syndrome differentiation in ischemic stroke using integrated disease–syndrome features** 梁任龙（Renlong Liang）、丁恒、简睿、贾迎欣与林敏在 Frontiers in Pharmacology 发表研究，构建并内部验证用于缺血性中风中医辨证的可解释机器学习模型，融合现代临床特征与中医四诊相关特征。 [Department of Neurology, Deyang Hospital Affiliated Hospital of Chengdu University of Traditional Chinese Medicine，Department of Oncology, Deyang Hospital Affiliated Hospital of Chengdu University of Traditional Chinese Medicine] [[论文](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2026.1983993/full)] [[DOI](https://doi.org/10.3389/fphar.2026.1983993)] [[PDF](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2026.1983993/pdf)]
- [*Journal of ethnopharmacology*] **Zhenwu decoction improves myocardial energy metabolism and mitochondrial integrity in pressure overload-induced heart failure partly through AMP-activated protein kinase signaling** Liu C、Zhang Z、Wang Y、Sun S、Meng T、Li C等 等于 2026.11.11 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Zhenwu decoction improves myocardial energy metabolism and mitochondrial integrit… [[DOI](https://doi.org/10.1016/j.jep.2026.122605)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43008873/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43008873/)]
- [*International Conference on Smart Healthcare and Digital Health (SHDH 2026)*] **Zhao：Research on fine-tuning and application of domain-specific large language model for traditional Chinese medicine consultation** Zhao Jingru 在 SPIE 会议论文集 International Conference on Smart Healthcare and Digital Health (SHDH 2026) 发表的论文（DOI 10.1117/12.3134739，页码 27；Crossref 记录的发表日期为 2026-11-11）。 [[DOI](https://doi.org/10.1117/12.3134739)] [[论文](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/14389/3134739/Research-on-fine-tuning-and-application-of-domain-specific-large/10.1117/12.3134739.full)]
- [*Journal of ethnopharmacology*] **Mechanism of Sini Decoction and its self-assembled component in improving doxorubicin-induced cardiomyopathy** Liu Y、Pu Z、Chen X、Peng Y、Peng C、Li X 等于 2026.11.10 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Mechanism of Sini Decoction and its self-assembled component in improving doxorubici… [[DOI](https://doi.org/10.1016/j.jep.2026.122576)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43008876/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43008876/)]
- [*Journal of ethnopharmacology*] **Integrative multi-omics reveals differential mechanisms of four TCM formulations in treating insomnia via syndrome-compound-metabolite association networks** Sun P、Yan S、Li S、Zhou Y、Liu Z、Cai J等 等于 2026.11.06 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Integrative multi-omics reveals differential mechanisms of four TCM formulations in… [[DOI](https://doi.org/10.1016/j.jep.2026.122598)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42994575/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42994575/)]
- [*Frontiers in Digital Health*] **Zhou et al. 2026: Machine learning-based prediction model of MASLD severity combined with tongue pulse objectification data** 周丽娜（页面显示为丽娜 周 / citation_author“周, 丽娜”）、Chen Xiaoyun、Li Huiying、Zhao Xu 与 Teng Qing 在 Frontiers in Digital Health 发表原创研究，结合舌象、脉象客观化数据建立代谢相关脂肪性肝病（MASLD）严重程度的机器学习预测模型。 [Longhua Hospital, Shanghai University of Traditional Chinese Medicine，Fudan University，Shanghai University of Traditional Chinese Medicine] [[官方摘要](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1754706/abstract)] [[DOI](https://doi.org/10.3389/fdgth.2026.1754706)]
- [*Research Square*] **Zhao等：Large language models for automated scoring of subjective examination questions in a traditional Chinese medicine curriculum: a four-model comparative evaluation across three disciplines** 赵宇欣、向巴卓玛、吴婷玉、赵岩松、常洪生、倪磊、马兴光在预印本平台 Research Square 发布的研究（DOI 10.21203/rs.3.rs-11316127/v1），比较 ChatGPT-4.0、DeepSeek-V3、文心一言 4.0 和通义千问 2.5 对中医药课程主观题的自动评分表现。 [北京中医药大学] [[DOI](https://doi.org/10.21203/rs.3.rs-11316127/v1)] [[预印本](https://www.researchsquare.com/article/rs-11316127/v1)] [[PDF](https://www.researchsquare.com/article/rs-11316127/v1.pdf)]
- [*Journal of ethnopharmacology*] **Gegen qinlian decoction alleviates DSS-induced colitis through modulation of intestinal stem cell homeostasis and M1 macrophage polarization** Wang M、Yang X、Ji N、Wang X、Cheng Y、Liu Z等 等于 2026.11.03 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Gegen qinlian decoction alleviates DSS-induced colitis through modulation of int… [[DOI](https://doi.org/10.1016/j.jep.2026.122594)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42977005/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42977005/)]
- [*Biomedicines*] **Gao C 等 2026：转录组学、血清代谢组-脂质组整合与机器学习识别慢性失眠中医证候关键基因与分子特征（Biomedicines）** Gao C、Jiao Y、Zhao X 等（中国中医科学院医学实验中心）在 Biomedicines 2026年第14卷第11期发表《Transcriptomic Analysis, Serum Metabolomic-Lipidomic Integration and Machine Learning Identify Key Genes and Dist… [中国中医科学院医学实验中心] [[DOI](https://doi.org/10.3390/biomedicines14112513)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13800184/)]
- [*Journal of ethnopharmacology*] **Integrated UPLC-Q-TOF and serum pharmacological analysis: Yinchenhao decoction alleviates alcoholic steatohepatitis via inhibition of COX-2/PI3K/Akt and suppression of M1 macrophage polarization** Wen J、Zeng Q、Wang Y、Chen T、Xie S、Kuang S等 等于 2026.10.30 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Integrated UPLC-Q-TOF and serum pharmacological analysis: Yinchenhao decoction… [[DOI](https://doi.org/10.1016/j.jep.2026.122545)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42957106/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42957106/)]
- [*Journal of ethnopharmacology*] **EWM-CRITIC-VIKOR framework reveals mechanistic insights of Buyang Huanwu Decoction in ischemic stroke with experimental validation** Qiao R、Liu C、Pan X、Tian Q、He F 等于 2026.10.30 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“EWM-CRITIC-VIKOR framework reveals mechanistic insights of Buyang Huanwu Decoction in isch… [[DOI](https://doi.org/10.1016/j.jep.2026.122471)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42962944/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42962944/)]
- [*Journal of ethnopharmacology*] **Integrative network pharmacology, machine learning, and experimental validation identify the TLR4/NF-κB/NLRP3 axis as a potential mechanism underlying the therapeutic effects of Lingguizhugan decoction in Alzheimer's disease** Hu D、Li D、He L、Mao S、Zhu YA、Chen X等 等于 2026.10.29 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Integrative network pharmacology, machine learning, and experimental validation ident… [[DOI](https://doi.org/10.1016/j.jep.2026.122517)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42957107/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42957107/)]
- [*Journal of ethnopharmacology*] **Banxia Xiexin decoction attenuates ethanol-induced acute gastric mucosal injury and gastric dysmotility: an integrated pharmacological and transcriptomic study** Zhang F、Gu J、Li Y、Zhang Y、Ge F、Zhang D等 等于 2026.10.29 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Banxia Xiexin decoction attenuates ethanol-induced acute gastric mucosal injury a… [[DOI](https://doi.org/10.1016/j.jep.2026.122581)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42957109/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42957109/)]
- [*Nephrology, dialysis, transplantation : official publication of the European Dialysis and Transplant Association - European Renal Association*] **Traditional Chinese medicine in CKD: myths, facts, and evidence** Chen Q、Liang Y、Bai J、Chen Z、Zhou J 等于 2026.10.26 发表在 Nephrology, dialysis, transplantation : official publication of the European Dialysis and Transplant Association - European Ren… [[DOI](https://doi.org/10.1093/ndt/gfag247)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42931903/)]
- [*Frontiers in Digital Health*] **Xu et al. 2026: Digitalized “preventive treatment” in chronic disease control and proactive health: a perspective on integrating TCM wisdom with digital intelligence** 徐慧、罗斌宇（并列第一作者）、胡芬芬、顾坚、沈桂林、徐金钗与通讯作者方芳、邱惠萍在 Frontiers in Digital Health 发表观点文章，讨论将中医“治未病”智慧与数智技术结合、用于慢性病防控与主动健康的数字化框架。官方全文页与开放获取 PDF 摘要写明：该观点提出一个可检验的概念框架，整合多维数据采集、双引擎分析、精准健康画像和个性化干预。 [Quzhou Hospital of Traditional Chinese Medicine，School of Medicine, Quzhou College of Technology] [[论文](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1883420/full)] [[DOI](https://doi.org/10.3389/fdgth.2026.1883420)] [[PDF](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1883420/pdf)]
- [*Journal of ethnopharmacology*] **Tao-He-Cheng-Qi decoction protects against sepsis-associated acute lung injury by modulating gut microbiota and succinate-associated pulmonary macrophage polarization** Huo W、Hou X、Huang Y、Li Z、Chen X、Feng J等 等于 2026.10.21 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Tao-He-Cheng-Qi decoction protects against sepsis-associated acute lung injury by… [[DOI](https://doi.org/10.1016/j.jep.2026.122520)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42906799/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42906799/)]
- [*iMeta*] **Li et al. 2026: Artificial intelligence models Traditional Chinese Medicine principles to integrate with biomedicine** Li Haoran、Cheng Xingye、Huang Ziyang、Luo Jingyuan、Xu Qianqian、Zhao Qiguang、Guo Tianchen、Zhang Yumeng、Zhong Linda L. D。 [Department of Physics, Hong Kong Baptist University，School of Chinese Medicine, Hong Kong Baptist University，Vincent V.C. Woo Chinese Medicine Clinical Research Institute, Hong Kong Baptist University，Centre for Chinese Herbal Medicine Drug Development, Hong Kong Baptist University，School of Biological Sciences, Nanyang Technological University，The Chinese Medicine Hospital of Hong Kong，Center for Interdisciplinary Studies and School of Science, Westlake University，State Key Laboratory for the Modernization of Classical and Famous Prescriptions of Chinese Medicine, Jiangxi University of Chinese Medicine，Institute of Systems Medicine and Health Sciences, Hong Kong Baptist University，Institute of Computational and Theoretical Studies, Hong Kong Baptist University] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13683242/)] [[DOI](https://doi.org/10.1002/imt2.70185)]
- [*Journal of ethnopharmacology*] **Integrated serum pharmacochemistry , network pharmacology, untargeted metabolomics and experimental validation to explore the mechanism of Wenjian Qigong Decoction in the treatment of polycystic ovary syndrome** Wang X、Liu C、Zhang Z、Huang Y、Liu Z、Song Y等 等于 2026.10.20 发表在 Journal of ethnopharmacology 的中医药研究论文，围绕“Integrated serum pharmacochemistry , network pharmacology, untargeted metabolo… [[DOI](https://doi.org/10.1016/j.jep.2026.122542)] [[论文](https://pubmed.ncbi.nlm.nih.gov/42901065/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42901065/)]
- [*Bioengineering*] **Gou et al. 2026: Research and Application of Tongue Image Segmentation Method Based on Lightweight Deep Learning** Gou Yulin、Zhang Ziyang、Song Haibei 与 Wang Alan 在 MDPI Bioengineering 发表原创研究，比较轻量深度学习模型用于移动端舌象分割。 [School of Intelligent Medicine, Chengdu University of Traditional Chinese Medicine，Auckland Bioengineering Institute, The University of Auckland，Medical Imaging Research Center, Faculty of Medical and Health Sciences, The University of Auckland] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13701977/)] [[DOI](https://doi.org/10.3390/bioengineering13101201)]
- [*中医杂志*] **张颢龄等：《中医药临床研究质量控制规范》解读与实施路径探讨** 张颢龄、王乐平、高蕊、高艳玲、任冠华、邱攀博、王一名、李庆娜、钱真真、张国瑗、代欣玥在《中医杂志》2026年第67卷第20期发表的解读文章（DOI 10.13288/j.11-2166/r.2026.20.005，页码2173—2178）。 [中国中医科学院，中国中医科学院西苑医院，国家标准技术评审中心，中国标准化研究院] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.20.005)] [[论文](https://opaj.napstic.cn/periodicalArticle/0120261101843768)] [[DOI解析](https://www.chndoi.org/Resolution/Handler?doi=10.13288/j.11-2166/r.2026.20.005)]
- [*中医杂志*] **张瀛仁等 2026：基于认知主体性的人工智能中医诊断系统辨证能力阈值阐释与人机协同路径构建** 张瀛仁、南楠、郝闻致与陈家旭（邮箱 chenjiaxu@hotmail.com）在《中医杂志》发表论文，讨论人工智能中医诊断系统的辨证能力阈值与人机协同路径。期刊官方文章页摘要提出：中医诊断的主体性与经验性决定 AI 中医诊断系统的辨证能力存在阈值，包括技术阈值和理论阈值，即系统因无法复刻医者主体认知、临证感知与人文关怀而形成的临界能力点。 [暨南大学中医学院，北京中医药大学] [[论文](https://zzyz.cbpt.cnki.net/portal/journal/portal/client/paper/b48bd0ddad3a85e5983c44cb07e79658)] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.20.002)]
- [*中医杂志*] **崔鸿雁等：大数据与多学科技术融合驱动下中医药疗效评价路径的构建** 崔鸿雁、冯雨菡、栗蕊、刘亚楠、赵瑞霞、邵明义在《中医杂志》2026年第67卷第20期发表的方法学论文（DOI 10.13288/j.11-2166/r.2026.20.001，页码2149—2154）。作者单位为河南中医药大学第一附属医院和河南中医药大学，基金项目包括国家自然科学基金（82474681）等。 [河南中医药大学第一附属医院，河南中医药大学] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.20.001)] [[论文](https://opaj.napstic.cn/periodicalArticle/0120261101843722)] [[DOI解析](https://www.chndoi.org/Resolution/Handler?doi=10.13288/j.11-2166/r.2026.20.001)]
- [*Journal of pharmaceutical and biomedical analysis*] **Screening of quality markers of Chinese medicine preparation by combining biomimetic extracted substances and peak-cutting strategy: Jingu Tongxiao Pills as a case** Yang Z、Qiao X、Li X、Xu X、Sun S、Liu X等 等于 2026.10.07 发表在 Journal of pharmaceutical and biomedical analysis 的中医药研究论文，围绕“Screening of quality markers of Chinese medicine preparation by… [[DOI](https://doi.org/10.1016/j.jpba.2026.117756)] [[论文](https://pubmed.ncbi.nlm.nih.gov/43072047/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43072047/)]
- [*Scientific Reports*] **Jiang、Liu、Han：用无监督聚类识别兼夹体质中的症状亚组** Jiang、Liu、Han 针对中医兼夹体质组合复杂（文中称 248 种可能组合）的问题，在《中医体质分类与判定》问卷（CCMQ）大规模问卷数据上比较 Likert 原始分与二值化编码，以及 UMAP、t-SNE、PCA 与 K-means、DBSCAN、高斯混合模型等组合。 [北京中医药大学生命科学学院，北京中医药大学管理学院] [[DOI](https://doi.org/10.1038/s41598-026-74121-2)] [[论文](https://www.nature.com/articles/s41598-026-74121-2)]
- [*中国骨伤*] **韩昶晓等：颈椎病中医诊疗深度学习模型与大语言模型的对比分析** 韩昶晓、伏敏睿、邹金桥、彭博辰、杨光奕、李红桃、刘广伟、卜宪峥、朱立国、冯敏山在《中国骨伤》2026年第39卷第10期发表的研究（DOI 10.12200/j.issn.1003-0034.20251040，页码1005—1011）。通讯作者为冯敏山。 [中国中医科学院望京医院，数智中医防治骨与关节退行性疾病北京市重点实验室，北京布雨科技有限公司] [[DOI](https://doi.org/10.12200/j.issn.1003-0034.20251040)] [[论文](http://www.zggszz.com/zggszzcn/ch/reader/view_abstract.aspx?file_no=20261007)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42988397/)]
- [*中医杂志*] **梁锦晓等 2026：人工智能应用与中医学术思想传承的冲突及策略研究** 梁锦晓、栗蕊、赵瑞霞、崔鸿雁、杨星、王雪寒、任蕤、姜中旗与邵明义（邮箱 shmy1016@163.com）在《中医杂志》发表论文，讨论人工智能应用与中医学术思想传承的冲突及策略。期刊官方文章页摘要提出：现有 AI 模型基于形式逻辑与统计概率的“经典推理”模式，难以适配中医学以象思维、辨证论治为核心的非线性、整体性认知逻辑，可能导致数字化传承中核心精髓被误读。 [河南中医药大学，河南中医药大学第一附属医院] [[论文](https://zzyz.cbpt.cnki.net/portal/journal/portal/client/paper/d36ef091dbf01c59fb077fe6ce4817c0)] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.19.001)]
- [*Philosophy, Ethics, and Humanities in Medicine*] **Yu、Yap、Amirdabbaghian：世界卫生组织中医标准中脉诊术语的标准化与英译修订** Yu、Yap、Amirdabbaghian 比较世界卫生组织 2007 年西太平洋地区传统医学术语国际标准与 2022 年《WHO 中医药国际标准术语》中共有的 49 个中文脉诊术语的英译，将跨版本变化分为保留、扩展和替换三类，并做描述性计数：17 个术语（34.7%）无词汇改动，8 个（16.3%）通过增加英语变体而扩展，24 个被替换。 [马来亚大学语言与语言学学院] [[DOI](https://doi.org/10.1186/s13010-026-00236-z)] [[论文](https://link.springer.com/article/10.1186/s13010-026-00236-z)]
- [*Zenodo*] **汉方方剂分类与睡眠研究的两层假说（日英预印本）** 作者比较七个汉方方剂，提出一种解释失眠相关证候的假说。日英两版合并列出。预印本没有提供临床疗效验证，不作诊疗依据。 [[English DOI](https://doi.org/10.5281/zenodo.22824378)] [[日本語 DOI](https://doi.org/10.5281/zenodo.22824470)]
- [*Frontiers in Digital Health*] **Zhang et al. 2026: CDTD-Agent: a retrieval-augmented multi-agent digital health framework for integrated diabetes care: a single-case expert-rated pilot study** Zhang Jieyi、Wu Luqing、Wu Jielong、Han Xiaoming、Lin Lijin、Zhao Nengjiang、Zhang Zhihai、Cai Miaona、Chen Meiqi、Yang Shuyu 与 Li Bo 在 Frontiers in Digital Health 发表原创研究，报告面向中西医结合糖尿病管理的检索增… [Center of Integrated Chinese and Western Medicine, The First Affiliated Hospital of Xiamen University，Xiamen ITG Health Technology Co., Ltd.，Department of Artificial Intelligence, School of Electrical Engineering and Automation, Xiamen University of Technology] [[官方全文](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1923975/full)] [[官方PDF](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1923975/pdf)] [[DOI](https://doi.org/10.3389/fdgth.2026.1923975)]
- [*中华中医药学刊*] **中国临床肿瘤学会中西医结合专家委员会：《恶性胸腔积液中西医结合诊治专家共识》** 中国临床肿瘤学会（CSCO）中西医结合专家委员会在《中华中医药学刊》2026年第44卷第9期（251—258页）发布《恶性胸腔积液中西医结合诊治专家共识》（DOI 10.13193/j.issn.1673-7717.2026.09.047）。 [中国临床肿瘤学会中西医结合专家委员会] [[DOI](https://doi.org/10.13193/j.issn.1673-7717.2026.09.047)] [[论文](https://castjournals.cast.org.cn/joweb/zhzyyxk/CN/10.13193/j.issn.1673-7717.2026.09.047)] [[英文页](https://castjournals.cast.org.cn/joweb/zhzyyxk/EN/10.13193/j.issn.1673-7717.2026.09.047)]
- [*arXiv*] **Wang等：Evidence-Based Intelligent Diagnostic and Therapeutic Visualization System with Large Language Models** Wang Yunhan、Wang Yuda、Tu Zhiying、Song Mingqiang、Song Li、Li Kun、Chu Dianhui、Zhang Bolin的arXiv预印本（arXiv:2606.06869，v1于2026-06-05提交，本版本v2于2026-08-28修订）。 [[arXiv](https://arxiv.org/abs/2606.06869)] [[PDF](https://arxiv.org/pdf/2606.06869)]
- [*Chinese herbal medicines*] **Artificial intelligence empowering innovation in traditional Chinese medicine** Chen W、Chen S 等于 2026.08.18 发表在 Chinese herbal medicines 的中医药研究论文（开放获取），围绕“Artificial intelligence empowering innovation in traditional Chinese medicine”展开系统研究与分析。 [[DOI](https://doi.org/10.1016/j.chmed.2026.08.003)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42948749/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13712340/)] [[PDF](https://europepmc.org/articles/PMC13712340?pdf=render)]
- [*Translation Review*] **Beyond the Poetic Bard（中医AI翻译评论）** 讨论生成式AI翻译中医文本的精确性、认识论与医学语境局限（Translation Review） [[DOI](https://doi.org/10.1080/07374836.2026.2679929)]
- [*Science of Traditional Chinese Medicine*] **Top 10 academic advances in traditional Chinese medicine in 2025** China Association of Chinese Medicine 等于 2026.06.17 发表在 Science of Traditional Chinese Medicine 的中医药研究论文，围绕“Top 10 academic advances in traditional Chinese medicine in 2025”展开系统研究与… [[DOI](https://doi.org/10.1097/st9.0000000000000133)]
- [*Health Information Science and Systems*] **Wang et al. 2026: Construction and application of a traditional Chinese medicine syndrome differentiation and treatment model grounded in knowledge distillation and reinforcement learning** 王鑫宇（Xinyu Wang）、孙晓和（Xiaohe Sun）（并列）以及沈吉龙、谢佳栋、徐毅初、杨涛、程海波与胡孔法在 Health Information Science and Systems 发表研究，构建基于知识蒸馏与强化学习的中医辨证论治模型。官方摘要写明：以 GPT-4o 为教师模型对中医临床医案做知识蒸馏，生成辨证论治指令数据。 [School of Artificial Intelligence and Information Technology, Nanjing University of Chinese Medicine，Jiangsu Engineering Research Center for Smart Traditional Chinese Medicine Health Services，Tang Zhongying Research Center for Traditional Chinese Medicine Epidemic Diseases, Nanjing University of Chinese Medicine，The First Clinical Medical College, Nanjing University of Chinese Medicine，Jiangsu Provincial Research Institute of Chinese Medicine Schools] [[论文](https://link.springer.com/article/10.1007/s13755-026-00451-0)] [[DOI](https://doi.org/10.1007/s13755-026-00451-0)]
- [*生物化学与生物物理进展*] **病机推理CoT监督（脾胃病）** 以病机推理思维链监督替代固定标签分类，做脾胃病症候表现识别与多维评估（《生物化学与生物物理进展》） [[论文](https://www.pibb.ac.cn/pibbcn/article/abstract/20260141)]
- [*arXiv*] **MRATTS: An MR-Based Acupoint Therapy Training System with Real-Time Acupoint Detection and Evaluation Standards** Jiacheng Liu、Bohan Chen、Qian Wang、Weichao Song、Fangfei Ye、Liang Zhou等 等于 2026.03.24 发表在 arXiv 的中医药研究论文（开放获取），围绕“MRATTS: An MR-Based Acupoint Therapy Training System with Real-Time… [[论文](https://arxiv.org/abs/2603.23445)] [[arXiv](https://arxiv.org/abs/2603.23445)] [[PDF](https://arxiv.org/pdf/2603.23445v1)]
- [*Expert Systems with Applications*] **针灸临床决策中的大模型补偿机制** 分析大语言模型在针灸临床决策中的补偿机制 [[DOI](https://doi.org/10.1016/j.eswa.2025.130870)]
- [*Journal of Integrative Medicine*] **肺磨玻璃结节的中医症状风险模型** 把中医临床症状和影像进展合在一起，评估肺磨玻璃结节往后发展的风险。2026 年发表在 Journal of Integrative Medicine。 [[DOI](https://doi.org/10.1016/j.joim.2026.01.002)]
- [*计算机科学与探索*] **王兵等：面向大模型的中医药知识增强微调研究** 王兵、李一、张兴鹏在《计算机科学与探索》发表的论文（DOI 10.3778/j.issn.1673-9418.2604012），针对中医药问答生成中通用大模型关键知识覆盖不足、语义表达不稳定的问题，提出基于知识覆盖约束（Knowledge Coverage, KC）的参数高效微调方法。 [西南石油大学，重庆市涪陵区人民政府李渡街道办事处] [[DOI](https://doi.org/10.3778/j.issn.1673-9418.2604012)] [[论文](http://fcst.ceaj.org/CN/10.3778/j.issn.1673-9418.2604012)] [[英文页](http://fcst.ceaj.org/EN/10.3778/j.issn.1673-9418.2604012)]
- [*GitHub*] **吴鞠通温病技能** 把《温病条辨》《医医病书》《吴鞠通医案》和《温热经纬》整理成温病派技能，方便和六经方证对照。仓库简介写有医案 359 案、温病方 22 首，辨证用三焦和卫气营血。 [[代码](https://github.com/jangviktor-web/wujutong)]
- [*中医杂志*] **吴沁蔚等：面向中医辨证任务的大语言模型证型幻觉自动评测方法比较研究** 吴沁蔚、高雨竹、苟兴悦、姚俊宇、周川淦、薛正淳、徐志荣、陈新林、曹东在《中医杂志》2026年第67卷第17期（1845—1852页）发表的研究（DOI 10.13288/j.11-2166/r.2026.17.008），比较不同自动评测方法判定大语言模型中医证型幻觉的效能。 [广州中医药大学] [[DOI](https://doi.org/10.13288/j.11-2166/r.2026.17.008)] [[国家科技期刊平台](https://coaa.istic.ac.cn/openjournal/periodicalArticle/0120261000824750)]
- [*Curr Med Sci*] **AI 进入中医诊疗后，医生的专业角色会怎样改变** 这篇来信讨论中医与 AI 结合时的伦理问题和医生的职业认同。可作为讨论临床分工与责任的阅读材料。 [[DOI](https://doi.org/10.1007/s11596-026-00259-9)] [[Europe PMC](https://europepmc.org/article/MED/42909782)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42909782/)]
- [*J Med Humanit*] **大语言模型翻译中医术语时会丢失哪些含义** 论文以气、神、风等术语说明，直接换成现代医学词汇可能丢失原文的关系和语境。适合设计古籍翻译评价问题。 [[DOI](https://doi.org/10.1007/s10912-026-10019-4)] [[Europe PMC](https://europepmc.org/article/MED/41826748)]
- [*Complement Ther Med*] **韩医师怎样使用大模型，又遇到过哪些错误回答** 横断面调查记录韩医师使用大模型及遇到虚构内容的自述。读者要区分使用者报告和独立测得的模型错误率。 [[DOI](https://doi.org/10.1016/j.ctim.2026.103510)] [[Europe PMC](https://europepmc.org/article/MED/43126290)]
- [*J Integr Med*] **面向 65 岁及以上人群的中医体质预测** 研究比较随机森林、支持向量机等六种方法对老年人偏颇体质的预测。复用时要核对训练年龄范围与目标人群是否一致。 [[DOI](https://doi.org/10.1016/j.joim.2025.11.003)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41242888/)]
- [*Biomedical Signal Processing and Control*] **Generating interpretable clinical reasoning chains in TCM via group relative policy optimization and multi-dimensional rewards** 以组相对策略优化和多维奖励，生成可解释的中医临床推理链。 [安徽中医药大学] [[DOI](https://doi.org/10.1016/j.bspc.2026.111275)]
- [*Digital Chinese Medicine*] **Fine-Med-Mental-T&P: a dual-track approach for high-quality instructional datasets of mental disorders in traditional Chinese medicine** Fine-Med-Mental-T&P用DeepSeek-V3生成、Qwen3-32B改写，从教材指南筛出16000条理论指令，并从600多个真实病例种子筛出4000条实践指令，合成20000条中医神志病指令数据。 [Hunan University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.004)]
- [*Zhongguo Gu Shang*] **大语言模型在中医骨伤科的应用探索与展望** 《中国骨伤》从经验传承和诊疗规范化切入，讨论大模型在骨伤专科中可承担的工作。适合了解专科需求，不能据此判断模型的临床准确率。 [[DOI](https://doi.org/10.12200/j.issn.1003-0034.20251037)] [[Europe PMC](https://europepmc.org/article/MED/41663252)] [[国家科技期刊平台](https://opaj.napstic.cn/periodicalArticle/0120260302454140)]
- [*Zhongguo Zhen Jiu*] **从 91 篇研究回查针灸数据库的记录缺口** 作者沿文献追溯数据来源，比较观察性与干预性研究使用的数据库，讨论专门的针灸数据库应保留哪些信息。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43039829/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20251225-k0003)]
- [*Sci Rep*] **为中医研究生推荐个性化学习路径** 研究用深度学习安排学习内容，在安徽医科大学 120 名中医研究生中开展非随机对照研究。比较教学效果时要考虑不同入学年份的影响。 [[DOI](https://doi.org/10.1038/s41598-026-48811-w)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41998246/)]
- [*J Pharmacopuncture*] **韩医学院如何规划 AI 教学与质量改进** 研究访谈了 12 家机构的相关人员，把教学管理分为满足认证要求、发展师资与质控、引入 AI 三个阶段。文章提供组织建设方案，未检验某个教学模型的效果。 [[DOI](https://doi.org/10.3831/kpi.2026.29.1.106)] [[Europe PMC](https://europepmc.org/article/MED/41953554)]
- [*J Integr Med*] **从症状文本到选穴记录的分层分类** 作者把针灸文本整理为选穴记录，比较原始 5,000 个样本和增强样本的分类结果。阅读时请区分模型复现既有选择与实际疗效。 [[DOI](https://doi.org/10.1016/j.joim.2026.01.003)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41620365/)]

</details>

<details>
<summary>2025 · 28</summary>

- [*Journal of Global Health*] **Ahn 等：世卫组织传统、补充与整合医学全球研究优先领域及与大语言模型的对照** Ahn、Zhou、Jiang、Kerr、Zhu、Song 与 Rudan 共同资深，用 CHNRI 方法邀请专家为传统、补充与整合医学研究设想打分，并与 ChatGPT-4o、Claude 3.5、Grok 3 的清单对照。53 人回应、34 人打分、157 条设想。这是优先领域共识，不是试验疗效。 [韩国韩医学振兴院，浙江大学医学院附属第二医院公共卫生学院，浙江大学国际医学院，爱丁堡大学 Usher Institute，杭州师范大学信息科学与技术学院，牛津大学] [[DOI](https://doi.org/10.7189/jogh.15.04336)] [[论文](https://jogh.org/2025/jogh-15-04336)]
- [*Frontiers in Pharmacology*] **CNN 预测急性缺血性卒中中医热证类型（预试验）** Yu、Zhu 通讯、Song 通讯等在宣武医院 193 例大动脉粥样硬化型急性缺血性卒中队列中，用卷积神经网络整合中医证候特征与实验室指标，预测热证或非热证。缺失删除后保留 123 条。综合特征测试集准确率和 F1 为 0.95，AUC 正文为 0.91、图 3C 为 0.90。作者自定位为预试验。数据不公开，未见代码。许可为 CC BY。 [首都医科大学宣武医院神经内科，北京大学未来技术学院，约翰霍普金斯大学惠廷工程学院] [[DOI](https://doi.org/10.3389/fphar.2025.1601601)] [[论文](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2025.1601601/full)]
- [*Digital Chinese Medicine*] **DeepSeek empowering traditional Chinese medicine: driving the intelligent innovation of traditional medicine** Junfeng YAN 等于 2025.03 发表在 Digital Chinese Medicine 的中医药研究论文，围绕“DeepSeek empowering traditional Chinese medicine: driving the intelligent innovation of traditional medicine”展开系统研究与… [[DOI](https://doi.org/10.1016/j.dcmed.2025.03.001)]
- [*PLoS ONE*] **Li 等：计算机与手法选穴辅助膝骨关节炎物理治疗的随机对照试验方案** Li、Ahmad 通讯等发表的 STUDY PROTOCOL，比较 Acugraph 计算机选穴与手法选穴作为轻度至中度膝骨关节炎物理治疗辅助手段。计划纳入 50 例、12 次疗程。这是方案而不是试验结果，正文没有报告任何实测结局。本站综述 surv-acupoint-cad 已提示勿把该文献当成已完成试验。 [马来西亚国民大学健康科学学院康复与特殊需要研究中心物理治疗项目，Grand Care Rehab Seremban（物理治疗与针灸）] [[DOI](https://doi.org/10.1371/journal.pone.0313761)] [[论文](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0313761)]
- [*CCIS*] **面向辨证的大模型微调** 微调大语言模型做中医辨证 [河海大学，北京中医药大学] [[DOI](https://doi.org/10.1007/978-981-96-4298-4_4)]
- [*世界科学技术-中医药现代化*] **轻量化中医药古籍大语言模型（LoRA）** 用 GPT-4 生成历代《伤寒论》问答，并入神农与 cMedQA2，对 Baichuan、ChatGLM3、Xverse、Qwen 等五个基座做 LoRA，再比较 Qwen-7B-Chat 的全量 LoRA 与 8bit/4bit QLoRA。微调后 Qwen-7B-Chat 的 BLEU、ROUGE-1、ROUGE-2、ROUGE-L 较基座提高 17。 [南京中医药大学人工智能与信息技术学院，辽宁中医药大学中医药创新工程技术中心] [[DOI](https://doi.org/10.11842/wst.20241014001)]
- [*情报科学*] **融合证素知识的中医证候术语映射** 用证素知识，把临床里的证候说法映射到标准证候名。刊在《情报科学》2025 年第 43 卷第 7 期。 [[论文](https://journal12.magtechjournal.com/jwk3_qbkx/CN/Y2025/V43/I7/48)]
- [*JMIR Formative Research*] **胰腺癌病历的证型识别** 从胰腺癌电子病历的自由文本里识别中医证型。2025 年发表在 JMIR Formative Research。 [[DOI](https://doi.org/10.2196/70602)] [[代码](https://github.com/wangzaimieyoutou/PCSD_Bert)]
- [*Combinatorial Chemistry & High Throughput Screening*] **痛经辨证的机器学习模型** 用机器学习给痛经做中医辨证。2025 年发表。 [[DOI](https://doi.org/10.2174/0113862073293191240212091028)]
- [*IEEE JBHI*] **用大模型理解中医：机制探索与创新应用** 提出面向中医理解的大模型方法，覆盖机制探索与创新应用 [[DOI](https://doi.org/10.1109/jbhi.2025.3631841)]
- [*北京中医药大学学报*] **基于大语言模型与文本嵌入计算的中医证素辨证自动化方法** 先训练指令调优嵌入模型 Instr-MT-TCM，再与大模型协同做证素辨证。1793 例、34 病 66 证上协同方法平均 F1 0.927，高于人工标注 0.512；并在 48 例前列腺癌上核算证素。作者孙肇阳、汪洋、马铭泽、陈妍文、吕镇秀、江甜甜、温慧玲、陈波、关静。 [北京中医药大学中医学院，天津中医药大学针灸推拿学院，天津中医药大学第一附属医院，天津中医药大学中医学院] [[论文](https://xb.bucm.edu.cn/zh/article/doi/10.3969/j.issn.1006-2157.2025.08.018/)]
- [*IET*] **基于Llama3的中医大模型** 在中医数据上微调Llama 3、Phi-3.5和Mistral，补通用模型对中文中医语料的不足 [暨南大学] [[DOI](https://doi.org/10.1049/icp.2025.1017)]
- [*Bioengineering*] **儿童多动症推拿的特征选择** 用机器学习挑选特征，并预测注意缺陷多动障碍儿童的中医推拿方案。2025 年发表在 Bioengineering。 [[DOI](https://doi.org/10.3390/bioengineering12101012)]
- [*CCIS*] **中医大模型指令微调** 面向中医药任务对大语言模型做指令微调 [大连理工大学] [[DOI](https://doi.org/10.1007/978-981-96-1809-5_34)]
- [*Zhongguo Zhen Jiu*] **针灸脑影像研究中使用人工智能的注意事项** 讨论如何分析脑结构、功能及代谢等不同影像信息。阅读时可区分不同模态的输入数据和各自研究问题。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40229151/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20241124-0001)]
- [*Integr Med Res*] **韩医学生怎样把生成式 AI 用到专业学习中** 对比学生平时使用生成式 AI 与专门学习韩医时的使用情况和满意度，样本来自单一院校。 [[DOI](https://doi.org/10.1016/j.imr.2025.101216)] [[Europe PMC](https://europepmc.org/article/MED/40896350)]
- [*JMIR Med Inform*] **急性呼吸道感染研究中的舌照分类** 研究用 280 张舌照提取图像特征，比较机器学习分类结果并绘制二维分布图。该研究的分组任务不代表日常筛查效果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40854033/)] [[DOI](https://doi.org/10.2196/74102)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12377515/)]
- [*SPIE*] **TCMHP** 面向中医养生（治未病）的大语言模型，用专业数据补理论体系难以直接智能化的问题 [郑州大学，国家超算郑州中心] [[DOI](https://doi.org/10.1117/12.3068496)]
- [*Zhongguo Zhen Jiu*] **基于三维动作采集的量化评估** 研究将三维轨迹与机器学习结合，比较逻辑回归、随机森林等五种算法，用于动作评价。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40954048/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20241209-0002)]
- [*Annals of Medicine*] **用治疗前脑功能连接研究颈痛针灸反应** 研究以 80 名颈痛受试者的脑功能连接特征训练支持向量机，考察针灸后的反应差异。Figshare 列出四份补充文档，未列出原始影像文件。 [[DOI](https://doi.org/10.1080/07853890.2025.2548388)] [[Europe PMC](https://europepmc.org/article/MED/40847552)] [[补充材料](https://doi.org/10.6084/m9.figshare.29972938.v1)]
- [*BMC Med Educ*] **艾灸机器人教学中的学生参与度调查** 研究调查 250 名高校学生，按课前准备、课堂参与和课后巩固三个阶段分析学习投入与教学评价的关系。 [[DOI](https://doi.org/10.1186/s12909-025-06669-y)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39806354/)]
- [*Fundam Res*] **远程脉诊中的触觉重现** 研究怎样把记录到的脉搏变化转换成指端可感知的信号。评价对象是远程触觉重现技术，临床判断仍需另行验证。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41467000/)] [[DOI](https://doi.org/10.1016/j.fmre.2025.09.002)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12744653/)]
- [*BMC Med Educ*] **韩医学生用对话机器人练习临床技能考试** 试点随机研究将 19 名毕业年级韩医学生分组，比较聊天模拟和同伴角色扮演两种备考方式。 [[DOI](https://doi.org/10.1186/s12909-025-08308-y)] [[Europe PMC](https://europepmc.org/article/MED/41286823)]
- [*ACAIB 2025*] **BioBERT-HDI：草药与化学药相互作用预测** 用 BioBERT 从文献文本预测草药和化学药的相互作用，并与其他机器学习模型比较。 [[DOI](https://doi.org/10.1145/3760269.3760325)]
- [*Zhongguo Zhen Jiu*] **针灸临床决策支持系统怎样评估** 文章梳理 AI 在针灸决策支持中的应用，并讨论数据安全等问题。供查阅系统设计与评价思路。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40670162/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20241128-0007)]
- [*Integr Med Res*] **就诊者和体检人群如何看待中医 AI** 研究向 2,587 名有健康服务需求的人发放问卷，涵盖中西医就诊者和体检人群。调查反映使用态度，不能据此判断模型准确率。 [[DOI](https://doi.org/10.1016/j.imr.2025.101219)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40896351/)]
- [*Integr Med Res*] **医务人员希望中医 AI 用在哪些环节** 调查面向 1,100 名医务人员，以六部分、14 道题了解他们期待的应用场景和推广条件。可以与同类患者调查对读。 [[DOI](https://doi.org/10.1016/j.imr.2025.101214)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40896354/)]
- [*Zhongguo Zhen Jiu*] **用时间序列模型研究针刺动作轨迹** 论文把四类动作视为连续的轨迹数据，用机器学习研究动作的时间变化。轨迹预测和动作类别识别是两个任务。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40954051/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20250117-0001)]

</details>

<details>
<summary>2024 · 17</summary>

- [*BMC Health Services Research*] **Analysis of factors influencing hospitalization cost of patients with distal radius fractures: an empirical study based on public traditional Chinese medicine hospitals in two cities, China** Mengen Chen、Jingyu Yang、Haojia Hou、Baozhu Zheng、Shiji Xia、Yuhan Wang等 等于 2024.05.09 发表在 BMC Health Services Research 的中医药研究论文（开放获取），围绕“Analysis of factors influencing hospitalizati… [[DOI](https://doi.org/10.1186/s12913-024-10953-w)] [[PDF](https://link.springer.com/content/pdf/10.1186/s12913-024-10953-w.pdf)]
- [*BMC Complementary Medicine and Therapies*] **Efficacy of acupuncture as an adjunctive treatment to patients with stable COPD: a multicenter, randomized, sham-controlled trial protocol** Liuyang Huang、Sha Yang、Guixing Xu、Qin Luo、Chunyan Yang、Hao Tian等 等于 2024.03.07 发表在 BMC Complementary Medicine and Therapies 的中医药研究论文（开放获取），围绕“Efficacy of acupuncture as an adjuncti… [[DOI](https://doi.org/10.1186/s12906-024-04412-6)] [[PDF](https://link.springer.com/content/pdf/10.1186/s12906-024-04412-6.pdf)]
- [*Studies in Health Technology and Informatics*] **将 OMOP 通用数据模型应用于传统东亚医学数据集的可行性** Jiyun Cha、Eun Kyoung Ahn、Young-Heum Yoon、Man Young Park。发表于 Studies in Health Technology and Informatics 2024 年、MEDINFO 2023 论文集第 1349–1351 页的 3 页会议短文，从面瘫、痛经和中风的韩医临床指南抽取条目并映射到 OMOP… [韩国韩医学研究院，韩国韩医药振兴院] [[DOI](https://doi.org/10.3233/SHTI231189)] [[论文](https://ebooks.iospress.nl/doi/10.3233/SHTI231189)]
- [*JAMIA*] **灵丹 JAMIA：面向临床推理的中医知识编码** 灵丹在 Baichuan2-13B-Base 上继续训练。研究把结构化中医知识改写成语句，并比较训练时药名顺序对处方推荐结果的影响。可查论文全文和两种权重。 [北京交通大学，天士力] [[DOI](https://doi.org/10.1093/jamia/ocae087)] [[代码](https://github.com/TCMAI-BJTU/LingdanLLM)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39038795/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11339528/)]
- [*Heliyon*] **多囊卵巢证型的多标签预测** 比较不同特征选择和多标签模型，预测多囊卵巢综合征患者的中医证型。2024 年发表在 Heliyon。 [[DOI](https://doi.org/10.1016/j.heliyon.2024.e35283)]
- [*Chinese Journal of Pharmacovigilance*] **中药肝损伤不良反应的风险信号** 用不良反应监测数据，探索中药所致肝损伤的新风险信号和易感因素。期刊页给出论文，没有放出个例表。 [[论文](https://zgywjj.magtechjournal.com/EN/10.19803/j.1672-8629.20230779)] [[PDF](https://zgywjj.magtechjournal.com/EN/article/downloadArticleFile.do?attachType=PDF&id=3442)]
- [*arXiv*] **中医提示工程框架** 基于提示工程框架的大语言模型中医智能理解方法 [[论文](https://arxiv.org/abs/2410.19451)]
- [*Front Artif Intell*] **五脏辨识研究如何划分舌面区域** 研究者整理舌照并按区域建模，考察图像与五脏相关辨识标签的关系。阅读时可先核对标签来源及其定义。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39834879/)] [[DOI](https://doi.org/10.3389/frai.2024.1501184)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11743429/)]
- [*J Pharmacopuncture*] **韩医比较脉诊的强度记录方案** 为便于教学和比较，作者提出将脉力大小标记在记录表上。可据此区分观察者记录和传感器连续测量这两类输入。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38560340/)] [[DOI](https://doi.org/10.3831/kpi.2024.27.1.21)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978443/)]
- [*arXiv*] **RLAIF 中医对齐** 通过AI反馈强化学习增强大语言模型的中医能力 [[论文](https://arxiv.org/abs/2411.00897)]
- [*Heliyon*] **腕部六路脉搏信号的差异** 研究同时记录双腕寸、关、尺的压力波，比较不同部位的波形指标，可用于了解为什么同一个人的测量位置也需要记录。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39281508/)] [[DOI](https://doi.org/10.1016/j.heliyon.2024.e36785)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11402126/)]
- [*Chin Med*] **缩短中医体质量表会怎样影响分类** 研究以中医体质量表为起点，比较不同题目组合和算法对体质类型与程度判断的影响。适合研究问卷长度和信息保留之间的取舍。 [[DOI](https://doi.org/10.1186/s13020-024-00992-0)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39278905/)]
- [*Front Pharmacol*] **日本汉方寒热模式预测的多中心前瞻研究** 六家机构参与的观察研究以汉方初诊资料考察寒热模式识别。阅读时请同时查看期刊在 2026 年发布的更正。 [[DOI](https://doi.org/10.3389/fphar.2024.1412593)] [[Europe PMC](https://europepmc.org/article/MED/39525633)] [[更正](https://doi.org/10.3389/fphar.2026.1789439)]
- [*Front Big Data*] **肾功能分组研究中的舌象指标** 研究按肾功能分组，比较苔厚、舌色、瘀点和津液等指标。结果来自横断面观察，不能直接解释为同一个人的病程变化。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39831189/)] [[DOI](https://doi.org/10.3389/fdata.2024.1443646)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11739136/)]
- [*J Tradit Complement Med*] **1,083 张舌照来自多少人** 研究使用 741 人的 1,083 张舌照训练和测试 DenseNet-201，研究肝纤维化分组。复核结果时应区分照片数和人数，并检查同一人是否跨集合。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39262664/)] [[DOI](https://doi.org/10.1016/j.jtcme.2024.03.010)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11384071/)]
- [*Digital Chinese Medicine*] **BSG 中医智能问答** 基于 BSG 深度学习模型的中医智能问答系统（方剂与中药实例） [Hunan University of Traditional Chinese Medicine，Central South University] [[DOI](https://doi.org/10.1016/j.dcmed.2024.04.006)]
- [*IEEE Access*] **ABL-TCM: An Abductive Framework for Named Entity Recognition in Traditional Chinese Medicine** 研究怎样从中医文本识别实体，并用已有知识检查训练标签。作者分别公开了复现脚本和模型参数，训练与测试数据要另行申请。复现前请查仓库第九节关于论文更正的说明。 [[DOI](https://doi.org/10.1109/access.2024.3454278)] [[代码](https://github.com/Zshiner/ABL-TCM)] [[权重](https://huggingface.co/henry1211/ABL-TCM)] [[版本说明](https://github.com/Zshiner/ABL-TCM/tree/4e73dd776f5f716c52026aef84520a51ba8b854d)]

</details>

<details>
<summary>2023 · 9</summary>

- [*BMC Complementary Medicine and Therapies*] **Effect of transcutaneous electrical acupoint stimulation on remifentanil dosage during craniotomy aneurysm clipping: a prospective, randomized controlled study** Bingyu Wang、Guanfa Peng、Li Chen、Mingling Guo、Jianshun Zhou、Yingying Liu等 等于 2023.12.13 发表在 BMC Complementary Medicine and Therapies 的中医药研究论文（开放获取），围绕“Effect of transcutaneous elect… [[DOI](https://doi.org/10.1186/s12906-023-04297-x)] [[PDF](https://link.springer.com/content/pdf/10.1186/s12906-023-04297-x.pdf)]
- [*中国工程科学*] **新时代中医药发展现状与思考（战略述评）** 薛晓娟等，张伯礼通讯。发表于《中国工程科学》2023 年 25 卷第 5 期的战略述评与对策建议，出自工程院咨询项目“新时代中医药发展战略研究”。从理论、临床评价、资源、智能制造和国际推广五个方面梳理现状与问题，并提出六条对策。这不是系统评价，也不是新的算法或临床试验。许可据 Unpaywall 为 CC BY-NC-ND。 [天津中医药大学文化与健康传播学院，天津中医药大学管理学院，天津中医药大学中医药研究院，中国医学科学院北京协和医学院药用植物研究所，浙江大学药学院，中国中医药科技发展中心，北京中医药大学东直门医院，北京中医药大学] [[DOI](https://doi.org/10.15302/J-SSCAE-2023.05.007)] [[论文](https://www.engineering.org.cn/sscae/CN/10.15302/J-SSCAE-2023.05.007)]
- [*Guidelines and Standards of Chinese Medicine*] **From evidence-based traditional Chinese medicine to digital-intelligent traditional Chinese medicine: a focus on standards evaluating the clinical efficacy of traditional Chinese medicine** Xiaowei Zhang、Hongcai Shang 等于 2023.10 发表在 Guidelines and Standards of Chinese Medicine 的中医药研究论文，围绕“From evidence-based traditional Chinese medicine to digital-intelligent traditio… [School of the Integrated Traditional Chinese and Western Medicine, Hunan University of Chinese Medicine, Changsha, Hunan, China，Key Laboratory of Chinese Internal Medicine of Ministry of Education, Dongzhimen Hospital, Beijing University of Chinese Medicine, Beijing, China] [[DOI](https://doi.org/10.1097/gscm.0000000000000006)]
- [*Military Medical Research*] **中西医有机结合临床实践指南编制方法（立场与指南）** Jin 等，Zeng 与 Shang 通讯。2023 年发表于 Military Medical Research 的立场文章兼指南方法标准，提出中西医“有机结合”临床实践指南的编制程序。对 54 份已发表中西医结合指南的盘点显示，仅 5.6% 按结合思路明确提出临床问题。这不是系统评价，也不是临床试验。许可为 CC BY 4.0。 [武汉大学中南医院循证与转化医学中心，中国中医科学院中医临床基础医学研究所，北京中医药大学东直门医院] [[DOI](https://doi.org/10.1186/s40779-023-00481-9)] [[论文](https://mmrjournal.biomedcentral.com/articles/10.1186/s40779-023-00481-9)]
- [*IEEE BIBM*] **中医疫病防治问答模型** 基于大语言模型的中医疫病防治问答模型 [南京中医药大学] [[DOI](https://doi.org/10.1109/BIBM58861.2023.10385748)]
- [*Front Med (Lausanne)*] **人工智能时代中医师的角色与挑战** 讨论人工智能辅助信息处理和跨学科协作时中医师的角色。文章属于观点分析，适合作为人机协作的讨论材料。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38274445/)] [[DOI](https://doi.org/10.3389/fmed.2023.1336175)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10808796/)]
- [*Math Biosci Eng*] **基于 Web of Science 的针灸人工智能文献计量** 整理国家、机构、合作作者、共被引关系及主题变化。来源限于 Web of Science，合作图谱不能直接用作师生关系证明。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37322986/)] [[DOI](https://doi.org/10.3934/mbe.2023504)]
- [*Heliyon*] **从问卷信息辨识 2 型糖尿病湿热证** 研究汇集十家医疗机构的 1,021 份有效样本，比较六种机器学习方法与医师辨证结果的一致程度。数据和代码另见同名 Zenodo 记录。 [[DOI](https://doi.org/10.1016/j.heliyon.2023.e13289)] [[Europe PMC](https://europepmc.org/article/MED/36873141)] [[数据集](https://doi.org/10.5281/zenodo.7053152)]
- [*Medicine (Baltimore)*] **如何记录韩医门诊辨证与选穴的关系** 作者计划在 15 家韩医诊所建立观察登记，分析功能性胃肠病不同证型与选穴记录之间的关系。此文是研究方案，未给出穴位优劣的结论。 [[DOI](https://doi.org/10.1097/md.0000000000034316)] [[Europe PMC](https://europepmc.org/article/MED/37443508)]

</details>


<a name="catalog-topic-9"></a>

## 更早的工作（276）

专家系统、舌脉、本体、早期编码器

<details>
<summary>2020–2022 · 123</summary>

- [*Discover Applied Sciences*] **Mathematical modeling of Chinese medicine by complex-valued five-agent network** 复值五智能体网络统一阴阳互补与五行反馈的线性代数表述。 [National Cheng Kung University] [[DOI](https://doi.org/10.1007/s42452-025-06602-4)]
- [*Lv Q et al., *Signal Transduct Target Ther* 8(1):127*] **TCMBank** TCMBank（platform阶段历史锚点） [中山大学，澳门科技大学] [[DOI](https://doi.org/10.1038/s41392-023-01339-1)]
- [*Interdisciplinary*] **Historical Analysis of Medical Artificial Intelligence Development in China: Research Cent** 以中医专家系统为中心的中国医学 AI 发展史梳理（二次文献锚点；作者以 DOI 页为准）。 [Okayama University of Science，Okayama University] [[DOI](https://doi.org/10.18926/interdisciplinary/65464)]
- [*Zhang Y et al., *Acta Pharm Sin B* 13(6):2559-2571*] **ETCM v2.0** ETCM v2.0（platform阶段历史锚点） [中国医学科学院，中国科学院，Shanghai Institute of Materia Medica，Guiyang Medical University] [[DOI](https://doi.org/10.1016/j.apsb.2023.03.012)]
- [*Scientific Reports*] **Discovering golden ratio in the world’s first five-agent network in ancient China** 用多智能体网络理论量化五行和谐稳态，并给出电路/编队实验验证。 [National Cheng Kung University] [[DOI](https://doi.org/10.1038/s41598-023-46071-6)]
- [*Frontiers in Psychology*] **Lai 等：基于语音与 ResNet 识别气虚质与平和质** Lai、Guan、Men、Shang、Zhang 通讯用 48 名受试者的 720 条语音语谱图和 ResNet34 区分气虚质与平和质。作者自报准确率 81.5%、AUC 0.85；代码声明见 GitHub GYT0704/Voice_Classification。 [广州中医药大学医学信息工程学院，北京中医药大学东直门医院教育部和北京市中医内科学重点实验室] [[DOI](https://doi.org/10.3389/fpsyg.2022.1043955)] [[论文](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2022.1043955/full)]
- [*Frontiers in Oncology*] **机器学习预后模型：中药对Ⅰ–Ⅲ期结直肠癌复发转移的影响** Tang、Gao 共同第一，Yang 通讯。回顾性纳入 558 例根治术后Ⅰ–Ⅲ期结直肠癌患者，比较四种机器学习方法对 3 年和 5 年复发转移的内部验证表现，并加入中药干预和证型。代码印在 Gitee。5 年干预模型的正文与表 3 数字不一致。许可为 CC BY。 [中国中医科学院西苑医院肿瘤科，百度智能城市事业部] [[DOI](https://doi.org/10.3389/fonc.2022.1044344)] [[论文](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2022.1044344/full)] [[代码](https://gitee.com/doctortangmo/TCM-CRC-prognostic-model)]
- [*Frontiers in Pharmacology*] **双路径体外试验评价中药注射剂线粒体毒性** Shen、Feng 通讯、Ma 通讯等用 HepG2 葡萄糖／半乳糖三磷酸腺苷试验和 HCT116 呼吸缺陷细胞增殖试验，筛查 35 种中药注射剂。喜炎平、灯盏花素、双黄连和茵栀黄达到作者设定的线粒体毒性标准，并提示芦丁、黄芩苷、野黄芩苷和连翘苷为候选成分。这是体外筛查，不是临床试验。许可为 CC BY。 [澳门科技大学中药质量研究国家重点实验室，五邑大学生物科技与健康学院，中国药科大学生命科学与技术学院] [[DOI](https://doi.org/10.3389/fphar.2022.1039235)] [[论文](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2022.1039235/full)]
- [*Frontiers in Pharmacology*] **结构–活性与机器学习识别潜在保肝中药** He、Xie 通讯、Wang 通讯等用机器学习预测中药成分的保肝活性，并结合功效类别和药性聚类提出 12 味潜在保肝中药。投票模型在 178 个化合物的测试集上准确率为 0.871。12 味中有 9 味已有动物或细胞实验文献支持。这是计算预测和文献核对，不是新的临床试验。许可为 CC BY。 [湖州师范学院医学院，湖州市中心医院，湖州学院理工学部，新疆维吾尔自治区中药民族药研究所，浙江药科职业大学中医学院] [[DOI](https://doi.org/10.3389/fphar.2022.969979)] [[论文](https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2022.969979/full)]
- [*Chinese Medicine*] **用人工智能筛选中西药联用中的肝毒性化合物** Chen、Zhao 通讯、Shang 通讯等收集 2035 个化合物，比较九种机器学习和深度信念网络，用于筛选中西药联用中单个化合物的肝毒性。随机森林训练集准确率 0.838，测试集为 0.767；深度信念网络测试集准确率 82.2%。数据需向作者索取，未见代码。许可为 CC BY 4.0。 [北京中医药大学东直门医院，复旦大学计算机科学技术学院，中国中医科学院临床基础医学研究所] [[DOI](https://doi.org/10.1186/s13020-022-00617-4)] [[论文](https://cmjournal.biomedcentral.com/articles/10.1186/s13020-022-00617-4)]
- [*Evidence-Based Complementary and Alternative Medicine*] **Mining Important Herb Combinations of Traditional Chinese Medicine against Hypertension Based on the Symptom-Herb Network Combined with Network Pharmacology** Zhenhai Sun、Yunsheng Xu、Wenrong An、Siling Bi、Sai Xu、Rui Zhang等 等于 2022.03.22 发表在 Evidence-Based Complementary and Alternative Medicine 的中医药研究论文（开放获取），围绕“Mining Important Herb Combi… [Shandong University of Traditional Chinese Medicine, Jinan, China，The Second Hospital, Shandong University of Traditional Chinese Medicine, Jinan, China] [[DOI](https://doi.org/10.1155/2022/5850899)] [[PDF](http://downloads.hindawi.com/journals/ecam/2022/5850899.pdf)]
- [*Engineering*] **利用证候要素架构中医人工智能诊疗模型（观点评论）** 王阶、段练、李洪峥、刘金垒、陈恒文。发表于 Engineering 2022 年 8 卷第 1 期的 Views & Comments 短文，主张以证候要素为枢纽，用规则集成、指南症状积分、图卷积知识图谱和小样本数据构建中医人工智能诊疗模型，并以冠心病八大证候要素为例。这不是系统评价，也没有报告训练集例数或测试准确率。许可为 CC BY-NC-ND 4.0。 [中国中医科学院广安门医院] [[DOI](https://doi.org/10.1016/j.eng.2021.06.014)] [[论文](https://www.engineering.org.cn/engi/CN/10.1016/j.eng.2021.06.014)]
- [*ICMLC*] **神经网络判别经方方名** 从《伤寒论》和《金匮要略》原文抽出 261 首方、173 味药，训练神经网络：只给出药物组成、不给方名时，判断这是哪一首经方，并用代表不同经的加减方做检验。 [广州中医药大学，广州中医药大学第一附属医院] [[DOI](https://doi.org/10.1145/3529836.3529897)]
- [*Journal of Healthcare Engineering*] **按中医问诊思路做的证候辨证** 按中医问诊的思路做个性化证候辨证，针对计算问诊里追问不足、缺少问诊原则的问题。 [[DOI](https://doi.org/10.1155/2022/6553017)]
- [*AAAI*] **多模态中医体质端到端评估** 端到端评估中医体质。输入包括面象、舌象、脉和声音，以及问诊文本。 [[DOI](https://doi.org/10.1609/aaai.v36i11.21727)]
- [*CCL 2022*] **怎样减少模型漏掉少见的四诊描述** 研究先用未标注病历让模型熟悉中医用语，再让少见类别更频繁地出现在训练批次里。实验分别检查了少见类别和整体的抽取表现。 [[论文](https://aclanthology.org/2022.ccl-1.55/)]
- [*Frontiers in Pharmacology*] **喜炎平联用药物与疑似过敏** 用国家医保抽样做巢式病例对照，看喜炎平注射液和其他药一起用时，疑似过敏的风险怎么变。2022 年发表在 Frontiers in Pharmacology。 [[DOI](https://doi.org/10.3389/fphar.2022.883407)]
- [*BioMed Research International*] **乙肝中医 KG 问答系统** 基于知识图谱的中医诊治病毒性乙型肝炎问答系统 [中国中医科学院，First Affiliated Hospital of Henan University] [[DOI](https://doi.org/10.1155/2022/7139904)]
- [*Evidence-Based Complementary and Alternative Medicine*] **上海 2 型糖尿病问诊证候识别** 用上海的中医问诊信息，识别 2 型糖尿病的证候。2022 年发表。 [[DOI](https://doi.org/10.1155/2022/2843218)]
- [*Digital Chinese Medicine*] **《伤寒论》知识图谱** 构建《伤寒论》知识图谱，并给出应用。 [[DOI](https://doi.org/10.1016/j.dcmed.2022.12.006)]
- [*Digital Chinese Medicine*] **《伤寒论》异构图与图卷积表示** 为《伤寒论》构建异构图，并用图卷积网络学习节点表示。 [[DOI](https://doi.org/10.1016/j.dcmed.2022.12.007)]
- [*Hugging Face*] **中文药名识别模型** 模型从中文句子中找出药品名称。模型卡写明在中文 BERT 上微调。用于中药名提取前，建议另测别名、炮制品名和复方名的识别情况。 [[模型](https://huggingface.co/9pinus/macbert-base-chinese-medicine-recognition)]
- [*CCL*] **ZY-BERT** TCM-SD 同文提出的中医领域预训练编码器（约 0.4B token 语料）；权重在网盘，仓库另含辨证微调代码。与 2411.00897 RLAIF 文不是同一工作 [[论文](https://arxiv.org/abs/2203.10839)] [[正式发表](https://aclanthology.org/2022.ccl-1.80/)] [[代码](https://github.com/Borororo/ZY-BERT)]
- [*Comput Methods Programs Biomed*] **从腕部脉搏声学信号提取分类特征** 比较稳定型冠心病研究组和健康对照的声学信号。研究涉及不同测量位置、压力层次、时频特征及熵指标，解读时应区分各组条件。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34861617/)] [[DOI](https://doi.org/10.1016/j.cmpb.2021.106550)]
- [*World Health Organization*] **WHO 中医药国际标准术语** 世界卫生组织 2022 年公布的中医药术语标准，给临床、政策和病历使用同一套概念。出版物页面提供 PDF，用来对照证、证候和四诊的中英文说法。 [[网站](https://www.who.int/publications/i/item/9789240042322)] [[PDF](https://iris.who.int/bitstream/handle/10665/352306/9789240042322-eng.pdf)]
- [*Chin Med Sci J*] **中医领域本体的建设现状与概念分歧** 作者讨论为什么通用生物医学概念体系难以直接覆盖中医知识，并提出让多个专科共同维护术语定义、逻辑关系和版本。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36321178/)] [[DOI](https://doi.org/10.24920/004151)]
- [*Diagnostics (Basel)*] **TongueCaps 用胶囊网络区分舌色** 作者用 1,371 张舌像研究多类别舌色识别。比较不同方法前应核对色彩处理、标签划分和拍摄条件。 [[DOI](https://doi.org/10.3390/diagnostics12030653)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35328206/)]
- [*Comput Math Methods Med*] **图像修复怎样影响舌质老嫩分类** 作者先修复图像再进行纹理分类，用 ResNet101 区分舌质老嫩。复现时要注明是否应用了同样的图像修复步骤。 [[DOI](https://doi.org/10.1155/2022/6066640)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36570335/)]
- [*Biomed Res Int*] **中医电子病历中的临床知识编码** 从病历信息抽取开始，分别组织诊断、诊疗过程和临床评价字段。研究重点是如何建库，可用来比较不同病历系统的字段设计。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35083328/)] [[DOI](https://doi.org/10.1155/2022/2503779)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8786531/)]
- [*Hugging Face*] **TcmYiAnBERT 中医医案文本编码器** 作者在中文 BERT 上使用中医医案继续预训练，示例任务是补全被遮住的词。页面没有明确列出复用许可。 [[模型](https://huggingface.co/lucashu/TcmYiAnBERT)]
- [*J Cheminform*] **TCMSID 中药、成分与靶点数据库** 初版整理 499 味药、20,015 个成分和 3,270 个靶点。论文解释如何挑出代表性成分，适合比较不同数据库对同一药材的收录差异。 [[DOI](https://doi.org/10.1186/s13321-022-00670-z)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36587232/)] [[网站](https://tcm.scbdd.com/)]
- [*BioMed Research International*] **TCMPR 子网术语映射处方推荐** 草药-症状知识图谱（1.8 万实体 / 10 万关系）+ 子网术语映射，用 CNN 做处方推荐 [北京交通大学，清华大学] [[DOI](https://doi.org/10.1155/2022/4845726)]
- [*Evid Based Complement Alternat Med*] **SpurNet 如何处理模糊的舌体边缘** 研究在 367 张人工标注的舌照上比较 SpurNet、FCN 与 DeepLab，重点看舌体与周围组织颜色相近时的边界。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35300068/)] [[DOI](https://doi.org/10.1155/2022/3943920)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8923782/)]
- [*ROCLING 2022*] **从中文文章中识别中药名和疾病名** 团队整理 1,097 篇文章，标注药名和疾病名的起止位置，再比较多种语言模型。论文可用于了解药名词表怎样与实体识别任务结合。 [[论文](https://aclanthology.org/2022.rocling-1.8/)]
- [*J Healthc Eng*] **舌像和当天的血压记录怎样用于同一项预测任务** 作者用 U-Net 分割舌体、用 ResNet 提取图像特征，再比较只用舌像、只用血压和合并两者时的回归误差。合并方案仍使用实测血压作为输入。 [[DOI](https://doi.org/10.1155/2022/9372807)] [[Europe PMC](https://europepmc.org/article/MED/35392154)]
- [*Digital Health*] **Research and application of tongue and face diagnosis based on deep learning** 舌面诊深度学习预处理/分割/分类技术路线综述与验证。 [成都中医药大学] [[DOI](https://doi.org/10.1177/20552076221124436)]
- [*Int J Environ Res Public Health*] **四象体质问卷的机器学习选题研究** 研究用相似度比较筛选出的 47 个问卷条目，并将它们分成六组。重点是减少题目重复、改进问卷设计。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36142090/)] [[DOI](https://doi.org/10.3390/ijerph191811820)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9517306/)]
- [*Journal of Ethnopharmacology*] **MGCN** 面向《伤寒论》方的多图卷积处方推荐：用证素图和证型图做症状特征聚合，再由多层感知机预测草药。 [[DOI](https://doi.org/10.1016/j.jep.2022.115109)]
- [*JMIR Med Inform*] **从中医诊疗记录构建知识图谱和学习实体表示** 研究探索如何把医师记录中的诊疗关系转为可供计算的向量，便于回查相关记录。 [[DOI](https://doi.org/10.2196/38414)] [[Europe PMC](https://europepmc.org/article/MED/36053574)]
- [*Neural Networks*] **KDHR** 知识驱动的多层图卷积荐药：把中医药知识图谱里的症状–草药关系做多层信息融合后再推荐。代码公开。 [[DOI](https://doi.org/10.1016/j.neunet.2021.11.010)] [[代码](https://github.com/Rao-Yulong/KDHR)]
- [*Gene*] **KAMPOmics 如何组织跨学科汉方证据** 介绍如何把来源和尺度不同的汉方研究资料放在同一框架下讨论。可用于梳理资料类型和研究问题之间的对应关系。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35569769/)] [[DOI](https://doi.org/10.1016/j.gene.2022.146555)]
- [*Comput Methods Programs Biomed*] **ResNet34 舌图分类与人机问答** 把标准化拍摄、图像分类和视觉问答连在一起。阅读时可分开看图像模型预测了什么，以及交互问题提供了哪些额外信息。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36191350/)] [[DOI](https://doi.org/10.1016/j.cmpb.2022.107096)]
- [*Chinese Acupuncture & Moxibustion*] **GB/T 12346-2021 经穴名称与定位解读** 解释国家标准《经穴名称与定位》（GB/T 12346-2021）相对 2006 版的变化，包括标准名称、术语、定义、部位表述，以及部分穴位骨度分寸和定位。 [[DOI](https://doi.org/10.13703/j.0255-2930.20220117-k0001)]
- [*J Nat Med*] **汉方虚实分类与方剂特征的相关性分析** 研究比较方剂特征与传统虚实分类之间的关系。论文在 2021 年在线发表，期刊卷期为 2022 年。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34661849/)] [[DOI](https://doi.org/10.1007/s11418-021-01577-z)]
- [*J Tradit Complement Med*] **脑卒中组与对照组的舌照特征** 研究比较 99 名急性缺血性卒中患者与 286 名健康对照的舌象特征，并用回归分析检查各指标和分组的关系。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36081819/)] [[DOI](https://doi.org/10.1016/j.jtcme.2022.04.001)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9446173/)]
- [*Healthcare (Basel)*] **用网络和信息熵分析四象体质** 研究分别构建特征关系网与人群关系网，再比较体质类别和临床特征的关联，适合查找探索性分析方法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36360589/)] [[DOI](https://doi.org/10.3390/healthcare10112248)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9690606/)]
- [*Evid Based Complement Alternat Med*] **中医 AI 监管评价框架如何研究** 论文提出制定监管评价指南的方法框架，便于梳理评估对象和需要的证据。这是一项研究建议，引用时应与正式发布的监管文件区分。 [[DOI](https://doi.org/10.1155/2022/9680203)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35692572/)]
- [*Evid. Based Complement. Alternat. Med.*] **Deep Learning Multi-label Tongue Image Analysis and Its Application in a Population Underg** Faster R-CNN 多标签舌象（裂纹/齿痕/腻苔等）及体检人群关联分析。 [上海中医药大学，复旦大学] [[DOI](https://doi.org/10.1155/2022/3384209)]
- [*Evid Based Complement Alternat Med*] **怎样在舌像上定位点刺并区分所在区域** 研究先分割舌体，再区分舌根、舌中、舌尖和舌边。团队在 224 张舌像上标注点刺，训练检测模型定位小目标。研究任务是图像定位。 [[DOI](https://doi.org/10.1155/2022/5899975)] [[Europe PMC](https://europepmc.org/article/MED/36185091)]
- [*Evid Based Complement Alternat Med*] **怎样从病历症状沿知识图谱寻找候选证候** DSDS 先把病历拆成若干症状，再预测知识图谱中症状与证候的关联。最后用打分和投票排出候选顺序，可从中查看每一步怎样影响结果。 [[DOI](https://doi.org/10.1155/2022/8693937)] [[Europe PMC](https://europepmc.org/article/MED/35186106)]
- [*Digital Chinese Medicine*] **Data-driven based four examinations in TCM: a survey** 数据驱动四诊（含深度学习）设备—算法—数据集全景。 [Beijing University of Civil Engineering and Architecture，University of Maryland, Baltimore，Shandong University] [[DOI](https://doi.org/10.1016/j.dcmed.2022.12.004)]
- [*Evid Based Complement Alternat Med*] **中医脾胃病试验怎样整理成可汇总的证据** 研究把 405 项随机试验的资料整理成结构化记录，并测试能否用这些记录自动生成荟萃分析。适合了解文献抽取后还需哪些质量检查。 [[DOI](https://doi.org/10.1155/2022/6933523)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35873634/)]
- [*Diagnostics (Basel)*] **韩医推拿评估中触诊、读片与 AI 辅助读片的一致性** 这项 100 人的横断面研究比较腰椎触诊、专家和非专家读片，以及非专家使用 AI 辅助读片时的判断一致性。研究评估的是观察者之间的判断差异。 [[DOI](https://doi.org/10.3390/diagnostics12112732)] [[Europe PMC](https://europepmc.org/article/MED/36359575)] [[同题方案](https://doi.org/10.1097/md.0000000000028177)]
- [*Technol Health Care*] **裂纹舌图像的整体与局部特征分类** 模型同时使用整张舌图和裂纹局部区域的信息。可核对局部区域如何获得、提取了什么特征，以及两路信息如何合并。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35124604/)] [[DOI](https://doi.org/10.3233/thc-228026)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9028628/)]
- [*Front Physiol*] **用多任务学习评估舌像采集质量** 论文把采集质量当作单独的学习任务，考虑相机参数与伸舌情况。可与单项质量分类的研究对照。 [[DOI](https://doi.org/10.3389/fphys.2022.966214)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36203936/)]
- [*Biomed Res Int*] **舌照、胸部 CT 与 X 光的分类对照** 同一研究整理三种影像资料并设计分类实验，可查不同影像来源、类别和研究条件如何影响对照。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35782081/)] [[DOI](https://doi.org/10.1155/2022/6825576)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9246631/)]
- [*Ann Palliat Med*] **研究方案 · 四象体质与代谢风险的系统综述** 作者列出英文及韩国数据库、研究类型和筛选条件。文中介绍的是预定综述方法，尚无合并结果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35400163/)] [[DOI](https://doi.org/10.21037/apm-21-2929)]
- [*Diagnostics (Basel)*] **在安卓设备上识别舌体与提取特征** 系统把舌体检测、分割和特征识别拆开，分别使用 YOLOv5s6、U-Net 和 MobileNetV3，展示移动端各环节如何衔接。 [[DOI](https://doi.org/10.3390/diagnostics12102451)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/36292140/)]
- [*Comput Biol Med*] **汉方气滞判断的参考标准与预测模型** 前瞻性观察纳入 1,194 人。研究者以医生判断与两种既有评分一致的样本为参照，比较随机森林与原有评分。筛选一致样本会影响结果适用范围。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35598353/)] [[DOI](https://doi.org/10.1016/j.compbiomed.2022.105619)]
- [*Comput Biol Med*] **糖尿病人群舌照的聚类与可视化** 先提取图像特征，再将舌照聚为四组，最后用视觉模型查看分类时关注的区域。四组是算法划分的结果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35986968/)] [[DOI](https://doi.org/10.1016/j.compbiomed.2022.105935)]
- [*Biomolecules*] **韩医方剂推荐模型怎样解释候选排序** 研究结合多中心数据与既往病例，用 LIME 解释哪些症状影响排序。在症状记录不完整的病例中，首选命中率为 35%，前三候选包含原处方的比例为 89%。命中原处方与疗效是两个不同问题。 [[DOI](https://doi.org/10.3390/biom12111604)] [[Europe PMC](https://europepmc.org/article/MED/36358954)] [[期刊](https://www.mdpi.com/2218-273X/12/11/1604)]
- [*Front Plant Sci*] **药用植物与菌根关系数据库** 资料按植物物种记录是否形成菌根以及菌根类型。做物种统计时，要把“没有查到记录”和“明确没有共生关系”分开。 [[DOI](https://doi.org/10.3389/fpls.2022.840343)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35300014/)]
- [*Frontiers in Physiology*] **用舌象和脉象区分疾病性与非疾病性疲劳** Shi、Xu 通讯等在上海中医药大学附属曙光医院采集舌象和脉象，用四种分类器区分疾病性疲劳与非疾病性疲劳。摘要中约 85% 的准确率来自舌脉加上年龄和体重指数；仅舌脉联合时逻辑回归准确率约为 67%。数据不能公开，未见代码。许可为 CC BY。 [上海中医药大学基础医学院，上海中医药大学中医健康服务协同创新中心] [[DOI](https://doi.org/10.3389/fphys.2021.708742)] [[论文](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2021.708742/full)]
- [*Journal of Traditional Chinese Medical Sciences*] **The development of traditional Chinese medicine** Danning Ma、Shanshan Wang、Yu Shi、Shenglou Ni、Minke Tang、Anlong Xu 等于 2021.11.01 发表在 Journal of Traditional Chinese Medical Sciences 的中医药研究论文（开放获取），围绕“The development of traditional… [Beijing University of Chinese Medicine] [[DOI](https://doi.org/10.1016/j.jtcms.2021.11.002)] [[PDF](https://www.sciencedirect.com/science/article/pii/S2095754821000909/pdf)]
- [*Alzheimer's & Dementia*] **Traditional Chinese medicine for dementia** Song Li、Zhengzhi Wu、Weidong Le 等于 2021.03.07 发表在 Alzheimer's & Dementia 的中医药研究论文，围绕“Traditional Chinese medicine for dementia”展开系统研究与分析。 [Dalian Medical University，First Affiliated Hospital of Dalian Medical University，Shenzhen Second People's Hospital，University of Electronic Science and Technology of China，Sichuan Academy of Medical Sciences & Sichuan Provincial People's Hospital] [[DOI](https://doi.org/10.1002/alz.12258)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33682261/)]
- [*BMC Medical Informatics and Decision Making*] **层次注意力网络检测中药处方中的功效特异药组** Chen、Liu 共同第一。用层次注意力网络蒸馏中药处方，再以 Apriori 挖掘功效特异药组。13 种测试功效上，蒸馏后整体平均准确率约 15.57%–23.83%，高于未蒸馏对照。金标准来自互联网并经一位专家确认。表 1 和表 2 下有无关脚注。许可为 CC BY 4.0。 [四川大学计算机系，成都中医药大学基础医学院] [[DOI](https://doi.org/10.1186/s12911-021-01411-2)] [[论文](https://bmcmedinformdecismak.biomedcentral.com/articles/10.1186/s12911-021-01411-2)]
- [*JMIR Medical Informatics*] **远程监督的中医跨度实体抽取** 用远程监督做跨度一级的中医实体抽取，从文本里直接抽出一段实体，而不是逐字标注。2021 年发表在 JMIR Medical Informatics。 [[DOI](https://doi.org/10.2196/28219)]
- [*Biomedical Signal Processing and Control*] **自适应神经模糊推理的中医睡眠障碍诊断** 用自适应神经模糊推理系统做中医睡眠障碍诊断。 [[DOI](https://doi.org/10.1016/j.bspc.2021.102942)]
- [*Zenodo*] **经方按症状排序（平人）** 把《伤寒杂病论》里某一方对应的证当作应有证，把病人当下的证当作现有证，两边匹配后给出 0% 到 100% 的适用性，并做成在线程序《平人》。输入用的是书里描述症状和病程的词。2021 年 12 月发布，许可 CC BY 4.0。 [[DOI](https://doi.org/10.5281/zenodo.5804283)] [[数据](https://zenodo.org/records/5804283)]
- [*Scientific Reports*] **湖北中药注射剂自发报告** 分析湖北省 2014 到 2019 年中药注射剂不良反应自发报告，看哪些品种和表现更值得留意。2021 年发表在 Scientific Reports。 [[DOI](https://doi.org/10.1038/s41598-021-88339-9)]
- [*Evidence-Based Complementary and Alternative Medicine*] **基于知识图谱的中成药处方监测** 用知识图谱做中成药处方监测，用来发现联用和剂量上的问题。2021 年发表。 [[DOI](https://doi.org/10.1155/2021/9970063)]
- [*Scientific Reports*] **台湾草药不良反应报告系统（1998–2016）** 介绍台湾 1998 年至 2016 年用于报告和评估草药不良反应的系统。 [[DOI](https://doi.org/10.1038/s41598-021-00704-w)]
- [*IEEE ICSGEA*] **中药处方剂量分配的模糊分析** 用模糊分析讨论中药处方里的剂量分配。 [[DOI](https://doi.org/10.1109/icsgea53208.2021.00138)]
- [*Communications in Computer and Information Science*] **中医病历症状规范化的自动方法** 讨论如何自动把中医病历中的症状名规范化。 [[DOI](https://doi.org/10.1007/978-3-030-78615-1_42)]
- [*Journal of Pharmacopuncture*] **《温热经纬》与《伤寒论》方剂网络** 对《温热经纬》和《伤寒论》中的方剂做网络分析。 [[DOI](https://doi.org/10.3831/kpi.2021.24.3.138)]
- [*Zhen Ci Yan Jiu*] **用光电容积描记信号辅助脉诊的仪器研究** 论文介绍如何用光学信号记录脉搏变化。对照压力传感器研究时，应先区分信号来源、采集条件和仪器所测物理量。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34190451/)] [[DOI](https://doi.org/10.13702/j.1000-0607.20210126)]
- [*ISAIMS*] **Wasserstein GAN 扩充腕部脉象** 用 Wasserstein GAN 为中医腕部脉象信号做数据增强。 [[DOI](https://doi.org/10.1145/3500931.3501003)]
- [*BMC Med Inform Decis Mak*] **先判断舌照是否合格** 研究比较传统机器学习和深度网络筛查图像质量的表现。输入照片是否合格与疾病分类属于不同任务，另附早期预印本。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33952228/)] [[DOI](https://doi.org/10.1186/s12911-021-01508-8)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8097848/)] [[预印本](https://doi.org/10.21203/rs.3.rs-91687/v1)]
- [*Pharmacoepidemiol Drug Saf*] **长庚研究数据库能代表哪些中医就诊人群** 研究比较长庚多院区病历与台湾健保资料中的中医就诊人群，按年龄、性别和 15 类健康状况检查差异，讨论选择偏差。这里只列研究论文。 [[DOI](https://doi.org/10.1002/pds.5208)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33611792/)]
- [*J Healthc Eng*] **TCMNER 字符级中医实体识别和标注集** 研究团队与中医专家定义五类实体，标注文献和临床记录。比较实体识别效果时应区分文献文本和病历文本，另查数据获取方式。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34413968/)] [[DOI](https://doi.org/10.1155/2021/3544281)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8369169/)]
- [*Evid Based Complement Alternat Med*] **TCDO 中药本体与语义标注系统** 研究如何统一不同来源对中药的描述，并将本体用于网页标注。可先看术语关系如何定义，再查标注系统怎样引用这些定义。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34603473/)] [[DOI](https://doi.org/10.1155/2021/6637810)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8483929/)]
- [*Evid Based Complement Alternat Med*] **同一种症状有多种写法，怎样归到同一术语** 论文把症状同义表达的归一化分别做成文本生成与分类任务，比较四种模型。在作者使用的数据上，BERT 分类方法表现较好。 [[DOI](https://doi.org/10.1155/2021/6676607)] [[Europe PMC](https://europepmc.org/article/MED/34671408)]
- [*Evid Based Complement Alternat Med*] **将四象体质信息加入机器学习模型** 研究比较六类机器学习方法，检查加入韩医四象体质信息后，代谢综合征分组的预测表现如何变化。样本共 2,871 人。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33628316/)] [[DOI](https://doi.org/10.1155/2021/8315047)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7886522/)]
- [*Integr Med Res*] **哪些特征影响韩医四象体质分类** 研究用多中心资料比较四种分类方法。身体测量、性格和寒热信息对分类影响较大，表现最好的模型平均 F1 约为 0.60，表明该任务仍有较大的误差。 [[DOI](https://doi.org/10.1016/j.imr.2020.100668)] [[Europe PMC](https://europepmc.org/article/MED/33665087)]
- [*Comput Intell Neurosci*] **LSM-SEC 用对称性和轮廓约束分割舌体** 该方法在水平集模型中引入几何对称性和边缘约束，可用作比较传统分割方法与神经网络的早期研究。 [[DOI](https://doi.org/10.1155/2021/6370526)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34367271/)]
- [*Journal of Biomedical Informatics*] **KeMRE：中药说明书的知识增强关系抽取** 用知识增强的关系抽取，从中药说明书文本中抽出医学关系。 [[DOI](https://doi.org/10.1016/j.jbi.2021.103834)]
- [*Frontiers in Pharmacology*] **ICD-10 疾病与汉方寒热虚实的对应** 在一家大型汉方门诊，把 2014 年 10 月至 2019 年 6 月、20 岁及以上患者的 ICD-10 诊断，对照到 ICD-11 传统医学里的寒热、虚实等模块。 [[DOI](https://doi.org/10.3389/fphar.2021.751403)]
- [*IEEE J Biomed Health Inform*] **用图卷积融合多通道腕脉信号** 不同位置的脉搏信号先转成特征，再组成每位参与者的图结构。研究比较多通道特征的组织方式，并用图卷积做分类。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33326391/)] [[DOI](https://doi.org/10.1109/jbhi.2020.3045274)]
- [*JMIR Medical Informatics*] **Ensemble Learning-Based Pulse Signal Recognition: Classification Model Development Study** SVM（时/频域结构特征）与 DCNN 决策级融合的脉象识别。 [华东理工大学，上海中医药大学] [[DOI](https://doi.org/10.2196/28039)]
- [*Zhen Ci Yan Jiu*] **针灸设备与人工智能的交叉研究方向** 作者梳理已有针灸设备和智能化研究方向。该文侧重研究设想，不能直接用作某一设备已经过验证的依据。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34190462/)] [[DOI](https://doi.org/10.13702/j.1000-0607.20210017)]
- [*Zhen Ci Yan Jiu*] **用视频时序特征研究动作识别** 研究结合三维卷积网络与长短期记忆网络，从视频中提取空间和时间信息，用于识别动作。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34190449/)] [[DOI](https://doi.org/10.13702/j.1000-0607.20210154)]
- [*Front Med Technol*] **日本舌诊教学图像库与在线练习系统** 论文介绍怎样搭建采集设备、收集舌像、组织评价和标注，再把图像库用于在线教学。论文没有代替图像的使用授权。 [[DOI](https://doi.org/10.3389/fmedt.2021.760542)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35047962/)]
- [*Medicine (Baltimore)*] **韩医推拿评估中触诊、读片与 AI 辅助读片的研究方案** 2021 年发表的方案，预先列出观察者、检查方式和一致性比较计划。注册号 KCT0006707。另附 2022 年同主题研究的结果论文。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34941072/)] [[DOI](https://doi.org/10.1097/md.0000000000028177)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8701932/)] [[同题结果](https://doi.org/10.3390/diagnostics12112732)]
- [*IEEE Trans. Cybernetics*] **Automatic Construction of Chinese Herbal Prescriptions From Tongue Images Using CNNs and A** 舌象→方剂端到端生成，引入治法主题辅助损失。 [South China University of Technology，Guangdong General Hospital] [[DOI](https://doi.org/10.1109/tcyb.2019.2909925)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/31059462/)]
- [*J Healthc Eng*] **舌裂纹图像的分割研究** 研究在 U-Net 中加入全局卷积模块，比较不同模型在裂纹舌图像上的分割效果，适合查细小特征的处理方法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34840700/)] [[DOI](https://doi.org/10.1155/2021/5853128)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8616653/)]
- [*Front Genet*] **S-TextBLCNN 如何给中医方剂分类** 研究使用文献中的 2,664 首卒中相关方剂，参照《医方集解》的 19 个功效类别构建文本分类任务。比较结果前先核对类别定义。 [[DOI](https://doi.org/10.3389/fgene.2021.807825)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35003231/)]
- [*Annu Int Conf IEEE Eng Med Biol Soc*] **舌面瘀点的自动定位与识别** 先用 OpenCV 的斑点检测方法找出候选区域，再用支持向量机区分候选。作者在 128 张临床舌照上测试，任务是定位局部特征。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34891960/)] [[DOI](https://doi.org/10.1109/embc46164.2021.9630066)]
- [*Annu Int Conf IEEE Eng Med Biol Soc*] **结合深度学习和体表比例的机器人穴位定位** 论文研究图像识别结果与身体比例测量如何配合定位多个参考点。关注的是定位及重复性，阅读时应与治疗效果研究分开。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34891785/)] [[DOI](https://doi.org/10.1109/embc46164.2021.9629761)]
- [*Mathematical Biosciences and Engineering*] **基于高维特征的高精度脉诊分类** Ching-Han Huang、Yu-Min Wang、Shana Smith 通讯。发表于 Mathematical Biosciences and Engineering 2020 年 17 卷第 6 期的方法论文，从 ANSWatch 脉搏信号抽取 71 维特征，用主成分分析和人工神经网络区分 10 种脉型。 [台湾大学机械工程学系] [[DOI](https://doi.org/10.3934/mbe.2020353)] [[论文](https://www.aimspress.com/article/doi/10.3934/mbe.2020353)]
- [*Frontiers in Neuroscience*] **静息态功能连接预测原发性痛经针刺疗效** Yu、Xie 同等贡献，Liang 与 Yang 通讯。54 例原发性痛经随机真、假针刺，最终分析 35 例。真针刺显著止痛，假针刺不显著。用 8 条基线功能连接做留一回归预测。正文与图 5 对疼痛变化值和变化率的对应不一致。许可为 CC BY。 [成都中医药大学针灸推拿学院脑研究中心，成都中医药大学附属医院放射科] [[DOI](https://doi.org/10.3389/fnins.2020.559191)] [[论文](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2020.559191/full)] [[代码](https://github.com/cdutcmysy/ROIwise_FC_mancova)]
- [*JMIR mHealth and uHealth*] **Intra-Rater and Inter-Rater Reliability of Tongue Coating Diagnosis in Traditional Chinese Medicine Using Smartphones: Quasi-Delphi Study** 同一张舌照，不同医生看法一致吗？研究用 24 张代表性图片检验一致性。舌苔特征的评定者间一致性为中等，舌体颜色等特征较低。标注数据时应分项报告。 [香港浸会大学] [[DOI](https://doi.org/10.2196/16018)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/32459647/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7380897/)] [[JMIR](https://mhealth.jmir.org/2020/7/e16018/)]
- [*ICCIA*] **计算机视觉的中医面色识别** 用深度学习定位 68 个面部关键点，分割庭、颊、明堂等区域，再按多颜色空间的直方图识别中医面色。 [[DOI](https://doi.org/10.1109/iccia49625.2020.00029)]
- [*Sensors*] **穴位皮肤阻抗的手机脉诊** 用指尖按压动脉处皮肤的方式，在穴位上测皮肤阻抗，检验手机做中医脉诊是否可行。 [[DOI](https://doi.org/10.3390/s20164618)]
- [*World Journal of Traditional Chinese Medicine*] **用自然语言处理挖掘《伤寒论》** 用自然语言处理对《伤寒论》做文本挖掘和分析。 [[DOI](https://doi.org/10.4103/wjtcm.wjtcm_28_19)]
- [*JMIR Medical Informatics*] **模仿肺癌中医辨证的端到端模型** 训练端到端模型，模仿中医在肺癌诊断中的证候辨证。 [[DOI](https://doi.org/10.2196/17821)]
- [*Integrative Cancer Therapies*] **对 ICD-11 第26章传统医学条目的增补建议** ICD-11 第26章来自 WHO 西太区传统医学术语标准，是中日韩分类的并集。文章建议在保留已收录证候的同时补充仍缺的证候。 [[DOI](https://doi.org/10.1177/1534735420908334)]
- [*BMC Bioinformatics*] **从文献为抗抑郁药不良反应寻找中药替代** 先从文献找出不良反应明显的西药，再寻找可能减轻这些不良反应的中药。案例是抑郁症用药。 [[DOI](https://doi.org/10.1186/s12859-020-03735-8)]
- [*JMIR Medical Informatics*] **人工智能中医辅助诊断系统验证** 验证一套基于人工智能的中医辅助诊断系统。2020 年发表在 JMIR Medical Informatics。 [[DOI](https://doi.org/10.2196/17608)]
- [*Frontiers in Pharmacology*] **乳腺癌中医证型的神经网络区分** 用神经网络和聚类，区分乳腺癌患者的中医证型。2020 年发表在 Frontiers in Pharmacology。 [[DOI](https://doi.org/10.3389/fphar.2020.00670)]
- [*Journal of Ethnopharmacology*] **中药心脏不良反应的文献计量与关联规则** 用文献计量和关联规则归纳中药引起的心脏不良反应有哪些规律。 [[DOI](https://doi.org/10.1016/j.jep.2020.112582)]
- [*BMC Medical Informatics and Decision Making*] **中医临床细粒度 NER 语料** 基于中医临床病历构建细粒度实体识别语料 [成都中医药大学，Chengdu University of Information Technology] [[DOI](https://doi.org/10.1186/s12911-020-1079-2)]
- [*Zhongguo Zhen Jiu*] **针灸研究中的机器学习应用回顾** 从穴位特异性到手法研究，文章回顾 2020 年前后常见的机器学习问题与局限，可用于追踪后续研究怎样改变数据和方法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/33415886/)] [[DOI](https://doi.org/10.13703/j.0255-2930.20191026-0002)]
- [*BMC Med Res Methodol*] **中医药临床试验注册字段如何扩展** 论文说明中医药试验如何补充注册信息，并给出字段解释。适合设计研究数据字典和检查资料完整度。 [[DOI](https://doi.org/10.1186/s12874-020-01077-w)] [[Europe PMC](https://europepmc.org/article/MED/32680474)]
- [*Medicine (Baltimore)*] **胃食管反流研究的九项舌象指标** 这项横断面病例对照研究用自动舌诊系统记录九项舌象特征。可与同主题研究方案对照，区分计划分析与正式结果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/32702810/)] [[DOI](https://doi.org/10.1097/md.0000000000020471)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7373596/)]
- [*Comput Math Methods Med*] **TISNet 的舌体分割与边缘误差评估** 研究在 SIPL 数据集的 300 张舌像上评估分割结果，使用距离指标衡量模型画出的边界和参考边界相差多远。 [[DOI](https://doi.org/10.1155/2020/6029258)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/32831901/)]
- [*Applied Sciences*] **TDCCN 分两步校正中医舌像颜色** 研究把色偏分成两部分。第一步让照片接近标准照明条件下的颜色，第二步再调整人眼感受到的色差。 [[DOI](https://doi.org/10.3390/app10051784)] [[论文](https://www.mdpi.com/2076-3417/10/5/1784)]
- [*IEEE ICKG*] **TCMKG** 基于深度学习的中医知识图谱平台 [University of Electronic Science and Technology of China，成都中医药大学] [[DOI](https://doi.org/10.1109/ICBK50248.2020.00084)]
- [*Chinese Medicine*] **SiPA：同时预测中药相互作用** 因为成分、靶点和疾病之间的相互作用记录不够，提出 SiPA，用来同时预测并扩展中药相互作用网络。 [[DOI](https://doi.org/10.1186/s13020-020-00369-z)]
- [*arXiv*] **SMGCN** 证候感知的多图卷积荐药模型：在症状–草药图之外再建症状共现图和草药共现图，先融成隐式证候表示再推荐草药。 [华东师范大学，中国科学技术大学，同济大学] [[论文](https://arxiv.org/abs/2002.08575)]
- [*Journal of Integrative Medicine*] **PIPE-11：落地 ICD-11 传统医学章的临床决策支持** 介绍 Pattern Identification and Prescription Expert-11，用辨证和处方文献把 ICD-11 传统医学章做成可计算的临床决策支持。 [[DOI](https://doi.org/10.1016/j.joim.2020.08.003)]
- [*IEEE J Biomed Health Inform*] **同时分割舌体与分类舌照** 研究将舌体分割和图像分类放进同一个多任务模型，结合 U-Net 与判别滤波网络，便于比较联合学习与分步处理。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/32310809/)] [[DOI](https://doi.org/10.1109/jbhi.2020.2986376)]
- [*Artif Intell Med*] **用属性分组识别样本不足的体质类别** 针对样本少和类别不均衡，把中医领域的属性知识引入零样本学习。可查属性如何分组，以及模型如何关联图像和类别。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/34756217/)] [[DOI](https://doi.org/10.1016/j.artmed.2020.101951)]
- [*Comput. Struct. Biotechnol. J.*] **Artificial intelligence in tongue diagnosis: Using deep convolutional neural network for r** ResNet34 齿痕舌识别，强调跨设备泛化。 [Being University of Chinese Medicine, Beijing 100029, China，Beijing University of Posts and Telecommunications, Beijing 100876, China，Beijing Normal University, Beijing 100875, China，中国科学院] [[DOI](https://doi.org/10.1016/j.csbj.2020.04.002)]

</details>

<details>
<summary>2010s · 116</summary>

- [*PLOS Computational Biology*] **用机器学习预测中药归经** Wang、Tang 通讯等从 TCMID 收集 646 味中药及其成分的分子指纹和 ADME 特征，分别在中药水平和化合物水平预测归经。摘要最高准确率为 0.83；表 2 中化合物水平随机森林的最高平衡准确率为 0.67。代码印在 GitHub。许可为 CC BY。 [赫尔辛基大学医学院，华东理工大学药学院，赫尔辛基大学生命科学研究所] [[DOI](https://doi.org/10.1371/journal.pcbi.1007249)] [[论文](https://doi.org/10.1371/journal.pcbi.1007249)] [[代码](https://github.com/herb-medicne/meridian-prediction)]
- [*Evidence-Based Complementary and Alternative Medicine*] **A Randomized, Controlled Clinical Trial of Combining Therapy with Traditional Chinese Medicine-Based Psychotherapy and Chinese Herbal Medicine for Menopausal Women with Moderate to Serious Mood Disorder** Yuyan Zeng、Xuchun Huang、Changqian Chen、Guangning Nie、Xiaojing Cao、Jiju Wang等 等于 2019.01.06 发表在 Evidence-Based Complementary and Alternative Medicine 的中医药研究论文（开放获取），围绕“A Randomized,… [Department of Gynecology, The Second Affiliated Hospital of Guangzhou University of Traditional Chinese Medicine, Guangzhou 510120, China，Guangzhou University of Traditional Chinese Medicine of Postdoctoral Scientific Research, Guangzhou 510120, China，China Integrated Chinese and Western Medicine Hospital of Zhuhai, Zhuhai 510120, China，The Second Clinical Medicine School of Guangzhou University of Chinese, Guangzhou 510120, China] [[DOI](https://doi.org/10.1155/2019/9581087)] [[PDF](http://downloads.hindawi.com/journals/ecam/2019/9581087.pdf)]
- [*European Journal of Integrative Medicine*] **舌、声、脉联合的中医体质辨识** 把舌象、声音和脉象指标合在一起做中医体质辨识。 [[DOI](https://doi.org/10.1016/j.eujim.2019.04.001)] [[研究数据](https://data.mendeley.com/datasets/cxtph3tjsg/1)]
- [*arXiv*] **脉搏压力波与妊娠的机器学习对应** 用深度学习把脉搏压力波和是否妊娠对应起来。文中妊娠识别准确率 84%，AUC 91%。用的是压力波，不是中医脉象的位、数、形、势。 [[论文](https://arxiv.org/abs/1910.01726)]
- [*IEEE Trans. Cybernetics*] **Tooth-Marked Tongue Recognition Using Multiple Instance Learning and CNN Features** CNN 特征+多示例学习识别齿痕舌，标志舌诊进入深度学习。 [Shanghai University，Shanghai University of Engineering Science] [[DOI](https://doi.org/10.1109/tcyb.2017.2772289)]
- [*J Chin Med Assoc*] **脉搏波时域分析中的测量位置** 研究比较不同位置的脉搏波时域特征。另附讨论腕部设备临床应用边界的期刊评论，供对照阅读。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/30839409/)] [[DOI](https://doi.org/10.1016/j.jcma.2018.07.002)] [[同行评论](https://doi.org/10.1097/jcma.0000000000000154)]
- [*JAMIA*] **TCM-BERT** 用领域语料继续预训练 BERT，把中医临床记录分成五类病（JAMIA 2019）。CKCEST 版权，全量 46205 条不公开，仓库只有划分样例和网盘微调权重 [美国西北大学，浙江大学] [[DOI](https://doi.org/10.1093/jamia/ocz164)] [[代码](https://github.com/yao8839836/tcm_bert)]
- [*Complement Ther Med*] **六家日本汉方门诊的虚实判断研究** 研究用问卷和体征建立随机森林，比较六家门诊各自最重要的输入，再分析不同中心共有的特征。适合查阅多中心特征筛选设计。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/31331566/)] [[DOI](https://doi.org/10.1016/j.ctim.2019.07.003)]
- [*Neurocomputing*] **IHPreten：配伍禁忌药对预测** 用带属性正则的监督学习框架，预测中药里的配伍禁忌药对。 [[DOI](https://doi.org/10.1016/j.neucom.2019.02.017)]
- [*Xu HY et al., *Nucleic Acids Res* 47(D1):D976-D982*] **ETCM** ETCM（platform阶段历史锚点） [中国中医科学院，北京大学，中国科学院] [[DOI](https://doi.org/10.1093/nar/gky987)]
- [*Front Med*] **从历史记录中学习症状与选穴的关系** 研究用人工神经网络拟合症状记录与已有选穴记录之间的关系。预测的是历史选择，不能直接当作治疗建议。 [[DOI](https://doi.org/10.1007/s11684-017-0582-z)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/29651775/)]
- [*Comput Methods Programs Biomed*] **手机舌像在不同光源下如何校色** 论文用色卡为荧光灯、卤素灯和白炽灯建立颜色校正矩阵，讨论如何处理拍摄光源变化。 [[DOI](https://doi.org/10.1016/j.cmpb.2017.12.029)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/29307471/)]
- [*BMC Medical Informatics and Decision Making*] **An ontological framework for the formalization, organization and usage of TCM-Knowledge** 基于 GFO 的 GFO-TCM 中层本体，修正 TCMLS-SN 语义问题。 [Leipzig University，中国医学科学院，中国中医科学院] [[DOI](https://doi.org/10.1186/s12911-019-0760-9)]
- [*Comput Math Methods Med*] **用本体组织中药不良反应预测信息** 研究把药物、治疗信息和预测模型分开表示，讨论怎样用本体连接它们。适合比较知识库的结构和模型实际接收的输入。 [[DOI](https://doi.org/10.1155/2019/8617503)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/31662790/)]
- [*IEEE Access*] **ANDERATION：反社区发现用于中药配伍禁忌** 按节点的度以及组内度与组外度之比做反社区发现，用来在中药网络里找配伍禁忌。配伍禁忌是组内几乎没有连边、连边多在组外。 [[DOI](https://doi.org/10.1109/access.2019.2934227)]
- [*Journal of Traditional Chinese Medicine*] **Classification of interventions in Traditional Chinese Medicine** Deng Hongyong、Clive E Adams、Farhad Shokraneh、Liang Shanghua 等于 2018.04 发表在 Journal of Traditional Chinese Medicine 的中医药研究论文，围绕“Classification of interventions in Traditional Chines… [[DOI](https://doi.org/10.1016/j.jtcm.2018.04.003)]
- [*ACM CIKM*] **配伍禁忌药对的监督学习框架** 用监督学习预测中药配伍禁忌药对。与后来的 IHPreten 是同一方向的另一篇会议论文。 [[DOI](https://doi.org/10.1145/3269206.3269241)]
- [*IEEE IAEAC*] **语义中医方剂知识图谱 (Miao et al. 2018)** 自顶向下建本体、从方剂文本抽实体关系，构建语义方剂知识图谱 [Communication University of China，Academy of Broadcasting Science] [[DOI](https://doi.org/10.1109/IAEAC.2018.8577236)]
- [*arXiv*] **糖尿病证候的多实例多任务卷积网络** 把糖尿病患者的病历当成一维图像、症状当成像素，用多实例多任务卷积网络先找出相关症状，再对应到证候。 [[论文](https://arxiv.org/abs/1812.07764)]
- [*arXiv*] **由多尺度面容生成中药处方** 用卷积网络从多尺度面部特征生成中药处方。此前处方生成多只看症状，这篇挖掘面容和处方的关系。 [[论文](https://arxiv.org/abs/1812.06847)]
- [*BioMed Research International*] **桡动脉脉搏波的高血压机器学习分类** 用机器学习比较 450 名高血压患者和 479 名健康人的桡动脉脉搏波，为中医脉诊提供客观参照。 [[DOI](https://doi.org/10.1155/2018/2964816)]
- [*BMC Medical Informatics and Decision Making*] **中药不良反应信号的决策树分类** 用决策树给中药药物警戒里的信号检测做分类。2018 年发表在 BMC Medical Informatics and Decision Making。 [[DOI](https://doi.org/10.1186/s12911-018-0599-5)]
- [*Medicine (Baltimore)*] **研究方案 · 上消化道疾病的自动舌象分析** 文章说明拟纳入的人群、拍摄方式和准备记录的九项舌象特征。引用时要区分计划样本和实际入组。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/29480863/)] [[DOI](https://doi.org/10.1097/md.0000000000009607)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5943858/)]
- [*Evid Based Complement Alternat Med*] **50 名专家怎样标注 300 张舌照** 研究邀请 50 名专家评读 300 张随机抽取的舌照，比较不同评读者筛选方法对一致性的影响。论文未据此证明原图已开放。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/30369958/)] [[DOI](https://doi.org/10.1155/2018/8491057)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6189655/)]
- [*COLING 2018*] **T-Know 中医知识图谱问答与检索系统** 研究把医籍、教材和指南中的关系整理成图谱。用户可提问或继续追问，检索时系统还会将日常说法转换为医学术语。论文介绍系统设计，未核实在线演示是否仍可使用。 [[论文](https://aclanthology.org/C18-2004/)]
- [*Scientific Reports*] **KampoDB, database of predicted targets and functional annotations of natural medicines** 论文介绍 2018 年的 KampoDB，当时有 42 首汉方、54 种生药及 1,230 个成分。论文将已知靶点与模型预测结果分开报告。当前网站的数量已变化。 [[DOI](https://doi.org/10.1038/s41598-018-29516-1)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6060122/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/30046160/)] [[网站](https://wakanmoview.inm.u-toyama.ac.jp/kampo/)] [[关于](https://wakanmoview.inm.u-toyama.ac.jp/kampo/about/)]
- [*Evid Based Complement Alternat Med*] **同一脉搏在不同位置的谐波特征** 研究比较多个测量位置的谐波指标，讨论采集位置对频域结果的影响。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/30105076/)] [[DOI](https://doi.org/10.1155/2018/9018271)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6076951/)]
- [*CISP-BMEI*] **Constitution Identification of Tongue Image Based on CNN** CNN 舌象体质辨识，对比传统手工特征 ML。 [Beijing University of Technology] [[DOI](https://doi.org/10.1109/cisp-bmei.2018.8633075)]
- [*Tokai J Exp Clin Med*] **如何向初学者讲授汉方临床推理** 作者在团队学习课堂中试用一种分步讲授汉方推理的方法。适合查教学流程和学习者反馈，学习信心与实际能力应分别评价。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/29961935/)]
- [*Journal of Biomedical Semantics*] **自动构建中文症状知识库** Ruan 通讯等从八个医疗网站、三个中文百科站点和上海曙光医院 25 万份电子病历自动构建中文症状知识库，并链接到 UMLS。结果部分报告 135,485 个实体和 26,821 个症状（含 3,968 个中医症状）；结论写成 135,484。电子病历条件随机场只给出精确率。知识库以关联开放数据发布。许可为 CC BY 4.0。 [华东理工大学，上海曙光医院] [[DOI](https://doi.org/10.1186/s13326-017-0145-x)] [[论文](https://jbiomedsem.biomedcentral.com/articles/10.1186/s13326-017-0145-x)]
- [*Combinatorial Chemistry & High Throughput Screening*] **Anticancer Properties of Traditional Chinese Medicine** Zhaokun Yan、Zijun Lai、Jiumao Lin 等于 2017.09.07 发表在 Combinatorial Chemistry & High Throughput Screening 的中医药研究论文，围绕“Anticancer Properties of Traditional Chinese Medicine”展开系统研究与分析。 [Fujian University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.2174/1386207320666170116141818)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/28093974/)]
- [*GitHub*] **OpenCV 舌像与视频处理早期示例** 早期 C++ 和 OpenCV 示例，记录舌像研究的环境及编译步骤。依赖版本较旧，适合查阅传统视觉处理方法。 [acharzuo] [[代码](https://github.com/acharzuo/opencv_tongue)]
- [*InTech*] **妊娠禁忌中药概述** 书中一章，概述妊娠期间禁用的中药。 [[DOI](https://doi.org/10.5772/67066)]
- [*Artificial Intelligence in Medicine*] **中医养生知识图谱 (Yu et al. 2017)** 整合术语、文献与数据库的大规模中医养生知识图谱，支持检索、可视化与推荐 [北京中医药大学，中国中医科学院] [[DOI](https://doi.org/10.1016/j.artmed.2017.04.001)]
- [*Evid Based Complement Alternat Med*] **舌照分类中的整体特征提取** 文章提出带约束的神经网络，从整幅舌照学习特征，并与依赖局部或低层特征的方法比较。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/28465706/)] [[DOI](https://doi.org/10.1155/2017/7452427)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5390589/)]
- [*Complement Ther Med*] **脉搏波指标与体质分组研究及勘误** 原研究分析脉搏波参数与中医体质分组的关系。期刊随后刊出勘误，引用研究数据前需一并核对。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/28137520/)] [[DOI](https://doi.org/10.1016/j.ctim.2016.12.005)] [[更正](https://doi.org/10.1016/j.ctim.2017.09.004)]
- [*Comput Math Methods Med*] **用颜色和纹理查找相似舌照** 研究将颜色和纹理两类特征按不同权重组合，比较它们对相似图像检索的影响。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/28465714/)] [[DOI](https://doi.org/10.1155/2017/8064743)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5390548/)]
- [*Nucleic Acids Research*] **PharmMapper** 上传一个分子的三维结构，反查它可能落到哪些蛋白上。2017 年这一版扩到 23236 个蛋白，含 16159 个可成药药效团模型和 51431 个可配体药效团模型，序列聚类用的是 2016 年 1 月 1 日的 PDB 快照。中药成分只有结构、还没有实验靶点时可以用。 [[网站](https://www.lilab-ecust.cn/pharmmapper/)] [[说明](https://www.lilab-ecust.cn/pharmmapper/help.php)] [[DOI](https://doi.org/10.1093/nar/gkx374)]
- [*BMC Syst Biol*] **OCMR 如何组织风湿病相关中药研究资料** 以 26 种中药为例，研究如何把药材、相关研究和不良事件信息组织成可关联查询的概念。图谱关系仍需追溯各自的证据来源。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/29322929/)] [[DOI](https://doi.org/10.1186/s12918-017-0510-5)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5763303/)]
- [*China Journal of Chinese Materia Medica*] **GB/T 31774 与 ISO 18668 中药编码对照** 对照中国国家标准 GB/T 31774-2015 和国际标准 ISO 18668 第 1 至第 4 部分的中药编码，说明相同和不同之处。 [[DOI](https://doi.org/10.19540/j.cnki.cjcmm.20170426.003)]
- [*BioMed Research International*] **Diagnostic Method of Diabetes Based on Support Vector Machine and Tongue Images** 标准化舌象+SVM/PCA/GA 的糖尿病筛查模型。 [上海中医药大学] [[DOI](https://doi.org/10.1155/2017/7961494)]
- [*CISP-BMEI*] **Development of a mobile phone based tongue image acquisition system** 这篇会议论文介绍用手机采集舌象的系统。读完可以接着看团队 2020 年的研究，了解不同医生看同一张照片时，哪些特征容易达成一致。 [香港浸会大学] [[DOI](https://doi.org/10.1109/cisp-bmei.2017.8302299)] [[HKBU](https://scholars.hkbu.edu.hk/en/publications/development-of-a-mobile-phone-based-tongue-image-acquisition-syst-2/)]
- [*Molecular BioSystems*] **用机器学习梳理稳心颗粒的候选靶点** 研究把机器学习预测的成分与靶点关系和通路信息放在一起，分析哪些关联值得进一步研究。引用时请同时核对期刊更正。 [[DOI](https://doi.org/10.1039/c7mb00003k)] [[Europe PMC](https://europepmc.org/article/MED/28418441)] [[更正](https://doi.org/10.1039/c7mb90035j)]
- [*Journal of Integrative Medicine*] **高血压患者的寸口脉与脉搏波** 在高血压患者中，把中医寸口脉诊和脉搏波、血流动力学放在一起看二者是否相关。 [[DOI](https://doi.org/10.1016/s2095-4964(16)60233-9)]
- [*Frontiers in Pharmacology*] **附子毒性成分指数** 用乌头碱、新乌头碱和次乌头碱的最小致死量做加权，提出附子的毒性成分指数，避免把三种双酯型生物碱的含量直接相加。2016 年发表在 Frontiers in Pharmacology。 [[DOI](https://doi.org/10.3389/fphar.2016.00164)]
- [*arXiv*] **舌、面与舌下融合识别糖尿病** 融合舌象、面容和舌下图像，识别糖尿病及其早期的糖调节受损。中医望诊把这几处当作无创依据，此前工作多只看单一模态。 [[论文](https://arxiv.org/abs/1604.03443)]
- [*Chinese Journal of Electronics*] **模糊支持向量机的中医面色识别** 分割面颊后，用基于颜色建模的模糊支持向量机识别中医面色，以降低离群点的影响。 [[DOI](https://doi.org/10.1049/cje.2016.05.013)]
- [*Journal of Traditional Chinese Medical Sciences*] **彩色人脸特征的中医体质分类** 采集 5150 人的彩色人脸图像，检测人脸并定位关键点，用面部特征做中医体质分类。 [[DOI](https://doi.org/10.1016/j.jtcms.2016.12.001)]
- [*International Symposium on Computer, Consumer and Control*] **九层卷积网络的腕部脉象分类** 用 9 层卷积网络直接对中医腕部脉象信号分类，不再手工选择特征。脉图没有公开。 [[DOI](https://doi.org/10.1109/is3c.2016.101)]
- [*IEEE BIBM*] **中医期刊关系抽取 (Wang & Poon 2016)** 从中医期刊全文做关系抽取，为后续知识图谱构建提供方法 [The University of Sydney] [[DOI](https://doi.org/10.1109/BIBM.2016.7822725)]
- [*Physica A*] **《伤寒论》的复杂网络模型** 用复杂网络描述《伤寒论》的结构。 [[DOI](https://doi.org/10.1016/j.physa.2016.03.115)]
- [*Evid Based Complement Alternat Med*] **代谢综合征研究中的舌苔分组** 论文将舌苔、食欲与心率变异性放在同一项观察研究中比较，可查舌苔分组与其他指标如何记录。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/27313640/)] [[DOI](https://doi.org/10.1155/2016/1971295)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4897669/)]
- [*J Nat Med*] **用因子分析梳理汉方处方与证候关系** 研究将方剂及相关证候描述转为可以比较的数据，借助多变量分析观察资料中的结构，适合与后来的机器学习研究对照。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/26499965/)] [[DOI](https://doi.org/10.1007/s11418-015-0946-0)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4662717/)]
- [*Scientific Reports*] **从中药数据库筛选候选化合物** 研究按化学结构和已有筛选记录对中药数据库里的化合物排序。引用表 1 前需查看勘误，原表的化合物一列有误。计算筛选仅提供候选线索。 [[DOI](https://doi.org/10.1038/srep25462)] [[Europe PMC](https://europepmc.org/article/MED/27145869)] [[更正](https://doi.org/10.1038/srep34972)]
- [*BMC Complementary and Alternative Medicine*] **腕部关脉物理量与高血压关联的预试验** Lee、Kim 通讯等在 393 名 46 至 73 岁韩国女性中分析关部脉波物理量与高血压的关联和预测。这是预试验：高血压仅 52 例，类别不均衡，高血压类别灵敏度很低。不能与本站其他脉搏高血压条目合并。许可为 CC BY 4.0。 [韩国韩医学研究院基础研究部] [[DOI](https://doi.org/10.1186/s12906-015-0756-7)] [[论文](https://bmccomplementalternmed.biomedcentral.com/articles/10.1186/s12906-015-0756-7)]
- [*Evidence-Based Complementary and Alternative Medicine*] **希尔伯特–黄变换与随机森林的冠心病脉象识别** 用希尔伯特–黄变换提取中医脉象的能量和样本熵，再用随机森林区分冠心病患者和健康人。 [[DOI](https://doi.org/10.1155/2015/895749)]
- [*China Journal of Chinese Materia Medica*] **含反药的附子处方关联规则** 用关联规则分析不同地区含配伍禁忌药的附子处方，并归纳这些配伍的特点。 [[DOI](https://doi.org/10.4268/cjcmm20150639)]
- [*BMC Complementary and Alternative Medicine*] **TM-MC: a database of medicinal materials and chemical compounds in Northeast Asian traditional medicine** 研究者人工阅读色谱分析文献，整理 536 种药材与约 1.4 万个化合物的关系。查旧研究用到哪批记录时，可将初版规模与 2.0 版分开比较。 [[DOI](https://doi.org/10.1186/s12906-015-0758-5)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4495939/)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/26156871/)] [[网站](https://tm-mc.kr/)]
- [*Evid Based Complement Alternat Med*] **用几何特征定义五种舌形** 研究将外轮廓转成几何特征，按矩形、锐角三角形、钝角三角形、正方形和圆形五类描述舌形。 [[DOI](https://doi.org/10.1155/2015/897580)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/26246842/)]
- [*Comput Math Methods Med*] **用 ROC-Boosting 选择舌照特征** 作者先提取 27 个特征，再比较不同人群组合下入选的特征，说明特征选择会随分类任务改变。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/26543494/)] [[DOI](https://doi.org/10.1155/2015/362806)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4620425/)]
- [*ScientificWorldJournal*] **用机器学习比较不同人群的脉搏波形** 研究采集脂肪肝、肝硬化与健康对照组的脉搏波形，提取谐波相关特征进行比较。可用于了解早期脉诊信号处理流程。 [[DOI](https://doi.org/10.1155/2015/859192)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/27088124/)]
- [*Evidence-Based Complementary and Alternative Medicine*] **Effect of Acupuncture on Functional Connectivity of Anterior Cingulate Cortex for Bell’s Palsy Patients with Different Clinical Duration** Hongli Wu、Hongxing Kan、Chuanfu Li、Kyungmo Park、Yifang Zhu、Abdalla Z. Mohamed等 等于 2015 发表在 Evidence-Based Complementary and Alternative Medicine 的中医药研究论文（开放获取），围绕“Effect of Acupunct… [Medical Information Engineering, Anhui University of Chinese Medicine, Hefei, Anhui 230012, China，Laboratory of Digital Medical Imaging, Medical Imaging Center, The First Affiliated Hospital of Anhui University of Chinese Medicine, Hefei, Anhui 230031, China，Department of Biomedical Engineering, Kyung Hee University, Yongin 446701, Republic of Korea] [[DOI](https://doi.org/10.1155/2015/646872)] [[PDF](http://downloads.hindawi.com/journals/ecam/2015/646872.pdf)]
- [*Chin J Integr Med*] **自动舌诊系统能否帮助教学** 研究让初学者接受一个月训练，对照训练前后的一致性，并与有经验的医师及自动系统比较。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/25967605/)] [[DOI](https://doi.org/10.1007/s11655-015-2135-0)]
- [*Zhongguo Zhong Yao Za Zhi*] **中药资源普查如何建立空间数据库** 作者用第三次全国中药资源普查中的甘草记录，说明药材记录怎样与地理位置关联，以及怎样用空间数据库开展区域分析。 [[DOI](https://doi.org/10.4268/cjcmm20150643)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/26226774/)]
- [*Journal of Traditional Chinese Medicine*] **Similarities between “Big Data” and Traditional Chinese Medicine information** Meng Cui、Haiyan Li、Xueqin Hu 等于 2014.08 发表在 Journal of Traditional Chinese Medicine 的中医药研究论文，围绕“Similarities between “Big Data” and Traditional Chinese Medicine information”展开系统研究与… [[DOI](https://doi.org/10.1016/s0254-6272(15)30056-x)]
- [*PLOS ONE*] **共形预测与随机森林用于慢性疲劳中医证素多标签学习** Wang、Yang 通讯等在 736 例慢性疲劳数据上，用共形预测和随机森林做四个证素的多标签分类，并与共形朴素贝叶斯、共形 k 近邻和 ML-KNN 比较。最高子集准确率为 0.9959，但只做了留一交叉验证。补充材料提供数据。许可为 CC BY。 [华侨大学计算机科学与技术学院，厦门大学信息科学与工程学院，厦门大学中医系] [[DOI](https://doi.org/10.1371/journal.pone.0099565)] [[论文](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0099565)]
- [*IEEE BIBM*] **视频面部特征的中医望神分类** 用视频里的面部特征做中医望神的自动分类。视频没有公开。 [[DOI](https://doi.org/10.1109/bibm.2014.6999314)]
- [*arXiv*] **用伽马密度拟合中医脉图** 把中医脉图当作波形，用多维变量分析，以伽马密度函数拟合脉图，用来形成可计算的脉象分类指标。 [[论文](https://arxiv.org/abs/1402.6649)]
- [*IEEE CIBCB*] **深度卷积网络分析腕部脉波** 用香农能量包络和希尔伯特变换抽出腕部脉波，再用深度卷积网络做中医脉诊识别。 [[DOI](https://doi.org/10.1109/cibcb.2014.6845525)]
- [*Evidence-Based Complementary and Alternative Medicine*] **小波包分形维的闻诊** 用小波包分形维和支持向量机，把中医闻诊里的声音做成可计算的证候判断。2014 年发表。 [[DOI](https://doi.org/10.1155/2014/502348)]
- [*International Journal of Pattern Recognition and Artificial Intelligence*] **均匀色空间的中医面色识别** 在均匀 Lab 色空间里识别中医面色。面像没有公开。 [[DOI](https://doi.org/10.1142/s0218001414500086)]
- [*IEEE ICCA*] **冠心病、其他心血管病与健康人的脉象参数** 用压力传感器采集 251 人的脉图：冠心病 102 人、非冠心病的心血管病 94 人、健康人 55 人，比较三组脉象参数。脉图没有公开。 [[DOI](https://doi.org/10.1109/icca.2014.6871077)]
- [*Evidence-Based Complementary and Alternative Medicine*] **中风患者韩医四诊的观察者一致性** 两名医师独立检查 168 名中风住院患者。脉诊体征的 AC1 为 0.66–0.89，望诊 0.66–0.95，闻诊 0.67–0.88，问诊 0.62–0.94。这是一致性研究，不是公开标注集。 [Korea Institute of Oriental Medicine] [[DOI](https://doi.org/10.1155/2014/465471)]
- [*BioMed Research International*] **中医面色的定性与定量分析** 用计算机对面色的颜色和光泽做定性和定量识别，以减少只靠经验望诊的主观性。 [[DOI](https://doi.org/10.1155/2014/207589)]
- [*Journal of Biomedical Informatics*] **中医症状名识别** 自由文本中医临床记录中症状名识别的监督方法 [四川大学，成都中医药大学，Sichuan Agricultural University，Beihua University] [[DOI](https://doi.org/10.1016/j.jbi.2013.09.008)]
- [*Ru J et al., *J Cheminform* 6(1):13*] **TCMSP** TCMSP（platform阶段历史锚点） [North West Agriculture and Forestry University，Northwest A&F University，Dalian University of Technology，Dalian University] [[DOI](https://doi.org/10.1186/1758-2946-6-13)]
- [*Comput. Math. Methods Med.*] **Pulse Waveform Classification Using Support Vector Machine with Gaussian Time Warp Edit Di** GTWED-SVM 在 2470 条五类脉波上的弹性核分类。 [Harbin Ice Flower Hospital, Harbin 150086, China，哈尔滨工业大学] [[DOI](https://doi.org/10.1155/2014/947254)]
- [*Forsch Komplementmed*] **数字舌照设备如何验证颜色还原** 研究让判读者分别评价舌体和舌苔颜色，用一致性指标检验数字图像对原始颜色的还原程度。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/25060159/)] [[DOI](https://doi.org/10.1159/000365019)]
- [*Chin Med*] **分区提取舌体轮廓** 算法分别处理舌体上下部的边界，在 100 张图像上评估。适合与后来的神经网络分割方法对照。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/24507094/)] [[DOI](https://doi.org/10.1186/1749-8546-9-7)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3922256/)]
- [*Evid. Based Complement. Alternat. Med.*] **A disturbance rejection framework for the study of traditional Chinese medicine** 用工程控制论“抗扰”隐喻解释五行调控与治法逻辑。 [Cleveland State University，北京中医药大学] [[DOI](https://doi.org/10.1155/2014/787529)]
- [*Evidence-based Complementary and Alternative Medicine*] **The Relationship between Traditional Chinese Medicine and Modern Medicine** Jingcheng Dong 等于 2013.01.01 发表在 Evidence-based Complementary and Alternative Medicine 的中医药研究论文（开放获取），围绕“The Relationship between Traditional Chinese Medicine and Modern Medicine”展… [Fudan University，Huashan Hospital] [[DOI](https://doi.org/10.1155/2013/153148)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/23983772/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745867/)] [[PDF](https://downloads.hindawi.com/journals/ecam/2013/153148.pdf)]
- [*Journal of Alternative and Complementary Medicine*] **用声学特征辨体质** 从语音的声学特征辨认中医体质。2013 年发表。 [[DOI](https://doi.org/10.1089/acm.2012.0478)]
- [*Evidence-Based Complementary and Alternative Medicine*] **方剂网络中的十八反与十九畏** 用 362 首方剂建成方剂网络，并从化学空间和代谢空间考察十八反、十九畏药对。 [[DOI](https://doi.org/10.1155/2013/352145)]
- [*Afr J Tradit Complement Altern Med*] **舌体与舌下络脉如何配对采集** 类风湿关节炎研究在相同照明条件下拍摄舌体和舌下络脉，并提取图像特征，可用于查找配对图像的测量设计。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/24311851/)] [[DOI](https://doi.org/10.4314/ajtcam.v10i5.24)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3847431/)]
- [*Afr J Tradit Complement Altern Med*] **脉诊研究中的桡动脉三维运动** 研究区分桡动脉的管径变化、轴向运动和位置移动，便于理解用单一方向传感器描述搏动时遗漏了什么。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/24146488/)] [[DOI](https://doi.org/10.4314/ajtcam.v10i3.25)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3777600/)]
- [*Xue R et al., *Nucleic Acids Res* 41(D1):D1089-D1095*] **TCMID** TCMID（platform阶段历史锚点） [Shanghai Jiao Tong University，四川大学，Shanghai Mental Health Center，华东师范大学] [[DOI](https://doi.org/10.1093/nar/gks1100)]
- [*Comput Math Methods Med*] **早期本体推理与中医辅助问答系统** 研究用模糊关系把症状信息与知识库连接，支持用户交互。论文只报告 12 个常见案例的测试，样本范围是理解结果的关键。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/23533534/)] [[DOI](https://doi.org/10.1155/2013/317803)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3590613/)]
- [*J Altern Complement Med*] **韩医脉诊标注用什么指标衡量一致性** 研究同时报告简单一致率、κ 和 AC1。同一组脉象判断用不同指标评价，得出的结论可能不同。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/22954463/)] [[DOI](https://doi.org/10.1089/acm.2011.0612)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3546413/)]
- [*Comput Biol Med*] **脉诊测量标准化中的按压差异** 研究比较不同按压条件下的波形和压力指标，为理解设备采集结果的可比性提供参考。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/23384544/)] [[DOI](https://doi.org/10.1016/j.compbiomed.2012.12.010)]
- [*Evid Based Complement Alternat Med*] **研究方案 · 重复测量舌苔厚度** 拟纳入 60 名参与者，两次采集间隔 30 分钟，对照设备与人工分级。文中给出试验设计，未报告完整结果。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/24159343/)] [[DOI](https://doi.org/10.1155/2013/348272)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3789501/)]
- [*Evid Based Complement Alternat Med*] **韩医卒中研究怎样联合分析舌象和脉象** 研究纳入 1,879 名卒中患者，用数量化理论分析辨证分型与舌脉指标的关系。可与同领域的一致性研究对照。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/23662140/)] [[DOI](https://doi.org/10.1155/2013/508918)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3638600/)]
- [*BMC Complementary and Alternative Medicine*] **面像、体型、声音和问卷融合的四象体质辨识** 韩国韩医学研究院在 23 家韩医诊所收集 2973 名患者的面像、体型、声音和问卷，分别建四象体质模型后再融合。测试集男性准确率 64.0%，女性 55.2%。图像和问卷没有公开下载。 [Korea Institute of Oriental Medicine] [[DOI](https://doi.org/10.1186/1472-6882-12-85)]
- [*Bioinformation*] **基于结构相似的中药心血管毒性预测软件** 按化学结构相似性做软件，预测中药的心血管毒性。 [[DOI](https://doi.org/10.6026/973206300080110)]
- [*BMC Complementary and Alternative Medicine*] **唇色的中医望诊分类** 用多类支持向量机，按唇色做中医望诊。2012 年发表。 [[DOI](https://doi.org/10.1186/1472-6882-12-127)]
- [*Evid Based Complement Alternat Med*] **自动舌诊系统与医师判读的一致性** 20 名参与者间隔一小时拍摄两组舌照。研究分别考察系统重复分析、同一医师复读和不同判读者之间的一致性。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/22924055/)] [[DOI](https://doi.org/10.1155/2012/505063)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3424603/)]
- [*Plant and Cell Physiology*] **KNApSAcK Family Databases: Integrated Metabolite–Plant Species Databases for Multifaceted Plant Research** 这篇论文介绍 KNApSAcK 系列如何关联物种与代谢物。查日本汉方处方和生药关系时，请另查 KAMPO 分库与数据库 DOI。整套数据库的规模不等同于一个分库的记录数。 [[DOI](https://doi.org/10.1093/pcp/pcr165)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/22123792/)] [[数据 DOI](https://doi.org/10.18908/lsdba.nbdc01343-000)]
- [*Evid Based Complement Alternat Med*] **九家韩医医院如何评价舌象判读一致性** 658 名卒中患者分别由两位专家独立评读。研究比较不同舌象指标的一致程度，适合参考多中心标注设计。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/22474492/)] [[DOI](https://doi.org/10.1155/2012/209345)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3303557/)]
- [*Telemed J E Health*] **早期人工神经网络如何将中医脉诊数字化** 这项早期研究开发并考察了利用人工神经网络处理脉诊信号的系统，适合与后来的时序模型对照。 [[DOI](https://doi.org/10.1089/tmj.2011.0204)] [[Europe PMC](https://europepmc.org/article/MED/22732024)]
- [*Evid. Based Complement. Alternat. Med.*] **Automated Tongue Feature Extraction for ZHENG Classification in Traditional Chinese Medici** 舌象颜色特征学习映射寒热证（ZHENG）的代表性工作。 [清华大学] [[DOI](https://doi.org/10.1155/2012/912852)]
- [*BioNLP 2012*] **早期中医病历研究如何识别症状名称** 研究用条件随机场从自由书写的病历中找出症状名称，比较字词和位置等特征对识别结果的影响。可作为今天评估病历信息抽取方法的早期对照。 [[论文](https://aclanthology.org/W12-2428/)]
- [*Current Drug Metabolism*] **Toxicities by Herbal Medicines with Emphasis to Traditional Chinese Medicine** Thomas Efferth、Bernd Kaina 等于 2011.11.21 发表在 Current Drug Metabolism 的中医药研究论文，围绕“Toxicities by Herbal Medicines with Emphasis to Traditional Chinese Medicine”展开系统研究与分析。 [Johannes Gutenberg University Mainz] [[DOI](https://doi.org/10.2174/138920011798062328)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/21892916/)]
- [*China Journal of Chinese Materia Medica*] **胸痹处方中的十八反关联规则** 用关联规则查看胸痹处方里十八反药对的出现规律。 [[DOI](https://doi.org/10.4268/cjcmm20112434)]
- [*BioNLP 2011*] **ThaiHerbMiner 泰国草药文献关系可视化** 系统以泰国草药名称检索 PubMed 文献，再从文字中提取关系并可视化。它展示了一种跨语言传统医药资料整理方法，文献关联仍需回到原文核查。 [[论文](https://aclanthology.org/W11-0225/)]
- [*Chinese Medicine*] **用关联开放数据整合传统医药与现代药学研究（评论）** Samwald 通讯等。2010 年发表于 Chinese Medicine 的评论，用寻找潜在抗抑郁中药植物的用例，讨论关联开放数据。作者手工编码 76 条断言，并与 TCMGeneDIT 的 RDF 版互链。这是评论兼小型原型，不是已完成的药物发现。许可为 CC BY 2.0。 [爱尔兰国立大学戈尔韦分校数字企业研究所，耶鲁大学医学院医学信息学中心] [[DOI](https://doi.org/10.1186/1749-8546-5-43)] [[论文](https://cmjournal.biomedcentral.com/articles/10.1186/1749-8546-5-43)]
- [*BMC Bioinformatics*] **DMIM 药物网络与共模块分析（李梢等）：揭示中医方剂组合规则** 李梢通讯、Zhang、Jiang、Wei、Zhang 提出 DMIM，从 3865 首络病相关方剂构建药物网络，并以六味地黄方为例讨论多层网络共模块。体外实验报告蔓荆子黄素 IC50 3.2 μM、知母皂苷 A-III IC50 3.4 μM，为作者自报。不能与同年 drugCIPHER、TCMSP、HERB 或本站 2026 年 DeepTCM 合并。 [清华大学自动化系，教育部生物信息学重点实验室，清华大学信息科学与技术国家实验室（TNLIST）] [[DOI](https://doi.org/10.1186/1471-2105-11-S11-S6)] [[论文](https://bmcbioinformatics.biomedcentral.com/articles/10.1186/1471-2105-11-S11-S6)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/21172056/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3024874/)]
- [*PLoS ONE*] **drugCIPHER（Zhao、李梢）：关联药理空间与基因组空间的药物靶点推断框架** Zhao、李梢提出 drugCIPHER，用线性回归把药物治疗／化学相似性与蛋白质相互作用网络上的接近度关联起来，以在全基因组尺度推断药物靶点。这是 2010 年一般药理学方法，被后续中医药综述引用，不能与本站 TCMSP 或 2026 年 DeepTCM 合并。 [清华大学自动化系，教育部生物信息学重点实验室，清华大学信息科学与技术国家实验室（TNLIST）] [[DOI](https://doi.org/10.1371/journal.pone.0011764)] [[论文](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0011764)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/20668676/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2909904/)]
- [*Chinese Medicine*] **语义网用于中医药数据协调（社论）** Cheung 通讯、Chen。2010 年发表于 Chinese Medicine 的社论，主张用语义网表示并协调中西医数据。文中引用 DartGrid，并写中国中医科学院本体有 8,000 余类、50,000 余实例，与本站已有 2007 年系统论文自报数字不同。这是短篇社论，没有新数据或评测。许可为 CC BY 2.0。 [耶鲁大学医学院医学信息学中心，浙江大学计算机学院] [[DOI](https://doi.org/10.1186/1749-8546-5-2)] [[论文](https://cmjournal.biomedcentral.com/articles/10.1186/1749-8546-5-2)]
- [*BMC Complementary and Alternative Medicine*] **冠心病问诊的多标签学习** 用多标签学习给冠心病的中医问诊诊断建模。2010 年发表。 [[DOI](https://doi.org/10.1186/1472-6882-10-37)]
- [*BMC Bioinformatics*] **中医病历症状名自动规范化** 把中医电子病历里的症状名自动规范到统一术语，以便从病历而不是只从手工整理的方剂里做挖掘。 [[DOI](https://doi.org/10.1186/1471-2105-11-40)]
- [*Guang Pu Xue Yu Guang Pu Fen Xi*] **舌尖反射光谱与神经网络分类** 2010 年的中文研究从舌尖采集反射光谱，做归一化后交给三层神经网络分类。可与使用普通彩色照片的研究比较输入信号和样本划分。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/21137413/)]
- [*Journal of Biomedical Informatics*] **Text mining for traditional Chinese medical knowledge discovery: a survey** 中医文本挖掘方法与语料资源的早期系统综述。 [北京交通大学，University of Bradford，中国医学科学院] [[DOI](https://doi.org/10.1016/j.jbi.2010.01.002)]
- [*Bioinformatics*] **传统韩医药材本体的早期设计** 论文介绍药材学名、使用部位和传统术语之间的关联。可作为跨语言药材名称映射的早期案例，文中旧版下载地址待核。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/20647520/)] [[DOI](https://doi.org/10.1093/bioinformatics/btq424)]
- [*Journal of Chinese Integrative Medicine*] **Feature extraction and recognition of traditional Chinese medicine pulse based on hemodyna** 以波速与反射系数作脉象特征并用 SVM 识别弦/滑/平脉。 [[链接](http://www.jcimjournal.com/EN/10.3736/jcim20100802)]
- [*Artificial Intelligence in Medicine*] **Development of traditional Chinese medicine clinical data warehouse for medical knowledge ** 临床数据仓库支撑知识发现与决策支持的系统论文。 [北京交通大学，中国中医科学院，北京中医药大学，Guang’anmen Hospital] [[DOI](https://doi.org/10.1016/j.artmed.2009.07.012)]
- [*EURASIP J. Adv. Signal Process.*] **Classification of Pulse Waveforms Using Edit Distance with Real Penalty** ERP 编辑距离应对脉波局部时移的经典波形分类。 [哈尔滨工业大学] [[DOI](https://doi.org/10.1155/2010/303140)]
- [*IEEE Trans Inf Technol Biomed*] **不同相机拍出的舌像如何统一颜色** 研究比较多项式回归、岭回归、支持向量回归和神经网络等方法，再用色卡和舌像检查不同相机的颜色偏差。 [[DOI](https://doi.org/10.1109/titb.2010.2076378)] [[Europe PMC](https://europepmc.org/article/MED/20840903)]

</details>

<details>
<summary>2000s · 31</summary>

- [*Evidence-Based Complementary and Alternative Medicine*] **用面部几何特征区分四象体质** 从面部照片提取距离、角度和距离比，用来区分四象体质。摘要给出的特征规模是距离 1225 项、角度 61250 项、距离比 749700 项。面像没有公开。 [Korea Institute of Oriental Medicine] [[DOI](https://doi.org/10.1093/ecam/nep065)]
- [*IEEE CSIE*] **Syndrome Differentiation in Intelligent TCM Diagnosis System** 区间值直觉模糊集用于智能中医辨证决策。 [Xiamen University] [[DOI](https://doi.org/10.1109/csie.2009.782)]
- [*Int. J. Information Technology & Decision Making*] **Equilibrium and nonequilibrium modeling of YinYang WuXing for diagnostic decision support ** 双极线性代数刻画阴阳五行均衡/非均衡并原型化诊断 DSS。 [中国科学院] [[DOI](https://doi.org/10.1142/s0219622009003521)]
- [*Health Policy*] **Traditional Chinese medicine in the Chinese health care system** Judy Xu、Yang Yue 等于 2008.10.28 发表在 Health Policy 的中医药研究论文（开放获取），围绕“Traditional Chinese medicine in the Chinese health care system”展开系统研究与分析。 [New York Institute of Technology] [[DOI](https://doi.org/10.1016/j.healthpol.2008.09.003)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/18947898/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7114631/)] [[PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC7114631/pdf/)]
- [*The Lancet*] **Traditional Chinese medicine** Jin-Ling Tang、Baoyan Liu、Kan-Wen Ma 等于 2008.10.18 发表在 The Lancet 的中医药研究论文，围绕“Traditional Chinese medicine”展开系统研究与分析。 [Chinese University of Hong Kong，China Academy of Chinese Medical Sciences，Wellcome Trust Centre for the History of Medicine，University College London] [[DOI](https://doi.org/10.1016/s0140-6736(08)61354-9)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/18930523/)]
- [*Endocrine Metabolic & Immune Disorders - Drug Targets*] **Traditional Chinese Medicine in Treatment of Metabolic Syndrome** Jun Yin、Hanjie Zhang、Jianping Ye 等于 2008.06.01 发表在 Endocrine Metabolic & Immune Disorders - Drug Targets 的中医药研究论文（开放获取），围绕“Traditional Chinese Medicine in Treatment of Metabolic Sy… [Pennington Biomedical Research Center，Louisiana State University System] [[DOI](https://doi.org/10.2174/187153008784534330)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/18537696/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2467395/)] [[PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC2467395/pdf/nihms50544.pdf)]
- [*IEEE ITME*] **Traditional Chinese medical diagnosis based on fuzzy and certainty reasoning** 多层模糊筛选+多智能体协作诊断（MADHS）原型。 [Memorial University of Newfoundland] [[DOI](https://doi.org/10.1109/itme.2008.4743874)]
- [*WWW* (demo/industrial)*] **Information retrieval and knowledge discovery on the semantic web of traditional Chinese m** 大规模中医语义网与草药—药物相互作用图谱挖掘。 [浙江大学] [[DOI](https://doi.org/10.1145/1367497.1367668)]
- [*Journal of Chinese Integrative Medicine*] **Establishment of a fuzzy mathematical model for syndrome differentiation of gastric cancer** 基于临床大样本的胃癌证候模糊数学模型，服务辨证客观化。 [[链接](http://www.jcimjournal.com/EN/10.3736/jcim20081104)]
- [*J Biomed Inform*] **中医网络本体的局部更新与复用** 2008 年的研究讨论如何从大型知识库取出任务需要的部分，并随使用情况更新局部概念结构。适合与现代检索中的上下文选择问题对照。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/18585095/)] [[DOI](https://doi.org/10.1016/j.jbi.2008.05.008)]
- [*IEEE BMEI*] **Building Clinical Data Warehouse for Traditional Chinese Medicine Knowledge Discovery** 结构化病历驱动的中医临床数据仓库与 OLAP/挖掘平台。 [北京交通大学，中国医学科学院，Guang’anmen Hospital，北京中医药大学] [[DOI](https://doi.org/10.1109/bmei.2008.83)]
- [*BMC Bioinformatics*] **面向中医药的语义电子科研** Chen 通讯等报告基于本体、语义视图和网格服务的中医药电子科研系统，工具包括 DartMapping、DartSearch、DartQuery 和 DartFlow。作者自报本体有两万余类、十万实例，系统接入 50 余个数据库和 800 个服务。这是系统描述，没有独立定量评测。许可为 CC BY 2.0。 [浙江大学计算机学院，中国中医科学院] [[DOI](https://doi.org/10.1186/1471-2105-8-S3-S6)] [[论文](https://bmcbioinformatics.biomedcentral.com/articles/10.1186/1471-2105-8-S3-S6)]
- [*BMC Health Services Research*] **Use frequency of traditional Chinese medicine in Taiwan** Fang-Pey Chen、Tzeng‐Ji Chen、Yen‐Ying Kung、Yu‐Chun Chen、Li‐Fang Chou、Fan-Jou Chen等 等于 2007.02。 [Taipei Veterans General Hospital，National Yang Ming University，National Chengchi University，China Medical University] [[DOI](https://doi.org/10.1186/1472-6963-7-26)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17319950/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1810531/)] [[PDF](https://bmchealthservres.biomedcentral.com/counter/pdf/10.1186/1472-6963-7-26)]
- [*World Health Organization*] **WHO 西太区传统医学术语** 世界卫生组织西太平洋区 2007 年的传统医学国际标准术语，是 2022 年中医药术语之前的一版。PDF 可以从 IRIS 打开。 [[网站](https://iris.who.int/handle/10665/206952)] [[PDF](https://iris.who.int/server/api/core/bitstreams/24400634-2d52-4dde-bbb1-d28ee2c6fd42/content)]
- [*Comput Med Imaging Graph*] **高光谱舌图与支持向量机分类** 关注光照和拍摄姿态对普通彩色照片的影响。研究引入高光谱成像与支持向量机，在两组受试者中进行比较。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17920813/)] [[DOI](https://doi.org/10.1016/j.compmedimag.2007.07.008)]
- [*J Ethnopharmacol*] **计算机能否识别传统药对** 研究用 394 组传统药对和 2,470 组对照组合检验分类方法。复现这类研究时，应先看对照组合是如何定义的。 [[DOI](https://doi.org/10.1016/j.jep.2006.11.037)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17267151/)]
- [*Addiction*] **中医药戒毒研究的早期文献数据库** 作者结合电子检索与手工查找，把研究文献整理成可以按年份和研究特点查询的数据库。这篇论文记录早期文献整理方法。 [[DOI](https://doi.org/10.1111/j.1360-0443.2006.01660.x)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17222283/)]
- [*IEEE SITIS*] **A Novel Computerized Method Based on Support Vector Machine for Tongue Diagnosis** 色纹理特征+SVM/贝叶斯网络的早期计算机舌诊。 [南京大学，City University of Hong Kong] [[DOI](https://doi.org/10.1109/sitis.2007.115)]
- [*Artificial Intelligence in Medicine*] **Knowledge discovery in traditional Chinese medicine: State of the art and perspectives** 方剂/本草/证候/诊断四子域的早期 KDD 综述。 [浙江大学] [[DOI](https://doi.org/10.1016/j.artmed.2006.07.005)]
- [*Conf Proc IEEE Eng Med Biol Soc*] **用分水岭与活动轮廓提取舌体** 文章把两种图像分割方法结合起来，研究舌体边缘弱、表面细节多时怎样找出轮廓。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17281356/)] [[DOI](https://doi.org/10.1109/iembs.2005.1615586)]
- [*IEEE Trans Med Imaging*] **用双椭圆可变轮廓自动分割舌体** 研究用双椭圆轮廓表示不同舌体形状，适合作为深度学习普及前的舌像分割方法参考。 [[DOI](https://doi.org/10.1109/tmi.2005.850552)] [[Europe PMC](https://europepmc.org/article/MED/16092327)]
- [*Am J Chin Med*] **从舌照颜色和纹理中筛选分类特征** 2005 年的研究用三组舌照提取颜色和纹理指标，再筛选与分组有关的特征。适合了解深度学习普及前的舌图量化方法。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/16355442/)] [[DOI](https://doi.org/10.1142/s0192415x05003466)]
- [*Conf Proc IEEE Eng Med Biol Soc*] **早期脉象分类中的贝叶斯网络** 研究用贝叶斯网络把脉搏波特征映射到脉象类型，可用于追溯深度学习之前的自动脉诊研究。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/17281544/)] [[DOI](https://doi.org/10.1109/iembs.2005.1615774)]
- [*Information Sciences*] **YinYang bipolar logic and bipolar fuzzy logic** 阴阳双极逻辑/模糊逻辑，为后续 YYWX 代数模型奠基。 [Georgia Southern University，The University of Texas at Austin] [[DOI](https://doi.org/10.1016/j.ins.2003.05.010)]
- [*Artificial Intelligence in Medicine*] **Ontology development for unified traditional Chinese medical language system** UTCMLS/TCMLS 本体工程奠基作，对标 UMLS 思路。 [浙江大学，Sichuan Academy of Traditional Chinese Medicine] [[DOI](https://doi.org/10.1016/j.artmed.2004.01.014)]
- [*IEEE Trans Biomed Eng*] **用贝叶斯网络研究计算机舌诊** 这篇早期研究用贝叶斯网络组织舌象特征与分类结果之间的概率关系。 [[DOI](https://doi.org/10.1109/tbme.2004.831534)] [[Europe PMC](https://europepmc.org/article/MED/15490827)]
- [*Zhong Xi Yi Jie He Xue Bao*] **舌象模式识别中的质量控制与分割** 文章讨论舌照质量、分割方法和判断标准，便于了解早期研究为何关注图像采集的一致性。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/15383248/)] [[DOI](https://doi.org/10.3736/jcim20040503)]
- [*European Review*] **The integration of traditional Chinese medicine and Western medicine** C Keji、Hao Xu 等于 2003.05.01 发表在 European Review 的中医药研究论文，围绕“The integration of traditional Chinese medicine and Western medicine”展开系统研究与分析。 [Xiyuan Hospital] [[DOI](https://doi.org/10.1017/s106279870300022x)]
- [*Science*] **The New Face of Traditional Chinese Medicine** Dennis Normile 等于 2003.01.09 发表在 Science 的中医药研究论文，围绕“The New Face of Traditional Chinese Medicine”展开系统研究与分析。 [[DOI](https://doi.org/10.1126/science.299.5604.188)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/12522228/)]
- [*Diabetes Spectrum*] **Traditional Chinese Medicine in the Treatment of Diabetes** Maggie B. Covington 等于 2001.08.01 发表在 Diabetes Spectrum 的中医药研究论文（开放获取），围绕“Traditional Chinese Medicine in the Treatment of Diabetes”展开系统研究与分析。 [[DOI](https://doi.org/10.2337/diaspect.14.3.154)] [[PDF](https://diabetesjournals.org/spectrum/article-pdf/14/3/154/557531/0154.pdf)]
- [*J Chem Inf Comput Sci*] **中医药数据库早期网页检索系统** 2001 年的论文介绍了网页端如何检索中医药记录、展示查询结果，并用三个例子说明系统怎样工作。可用于追溯中医药数字资源的发展。 [[DOI](https://doi.org/10.1021/ci0003101)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/11277710/)]

</details>

<details>
<summary>1970s–1990s · 6</summary>

- [*Complementary Therapies in Medicine*] **A computer model of the “five elements” theory of traditional Chinese medicine** 布尔网络模拟五行吸引子及扰动对稳态的影响。 [University of Verona，University of Perugia] [[DOI](https://doi.org/10.1016/S0965-2299(98)80005-8)]
- [*Physica Scripta*] **Functional structure model of human body and Yinyang-Wuxing equations** 早期以微分方程刻画人体五行功能子系统与经络自组织。 [University of Science and Technology of China] [[DOI](https://doi.org/10.1088/0031-8949/36/6/015)]
- [*Fuzzy Sets and Systems*] **Fuzzy match and floating threshold strategy for expert system in traditional Chinese medicine** 模糊匹配+浮动阈值，把不确定性引入中医辨证专家系统。 [Beijing Hospital of Traditional Chinese Medicine] [[DOI](https://doi.org/10.1016/0165-0114(85)90052-1)]
- [*The British Journal of Psychiatry*] **Psychiatry in Traditional Chinese Medicine** Xiehe Liu 等于 1981.05.01 发表在 The British Journal of Psychiatry 的中医药研究论文，围绕“Psychiatry in Traditional Chinese Medicine”展开系统研究与分析。 [[DOI](https://doi.org/10.1192/bjp.138.5.429)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/7025950/)]
- [*医院史料：*] **关幼波肝病诊疗程序（肝病专家系统）** 国内公认最早投入使用的中医名老中医经验计算机诊疗程序（1979.1）。 [[链接](https://www.bjzhongyi.com/gzb_mygs_detail/4656.html)]
- [*Computers and Biomedical Research*] **An artificial intelligence program to advise physicians regarding antimicrobial therapy** MYCIN 前身，规则型医学专家系统范式（中医专家系统的方法学参照）。 [Stanford University] [[DOI](https://doi.org/10.1016/0010-4809(73)90029-3)]

</details>

[分类总览](Home.md) · [研究方向](Topics.md) · [资料速查](QuickFind.md) · [分类说明](Taxonomy.md) · [检索方法](Discovery.md)
