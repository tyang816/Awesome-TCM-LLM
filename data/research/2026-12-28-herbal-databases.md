# 中药数据库怎么选，靶点预测怎么验证

[English](#english) · [食药问答](2026-12-28-food-evidence.md) · [主站](https://tcmlm.cn/)

假设模型说某味药与一个靶点有关。先查药材基原、部位和成分编号，再找支持这条关系的文献。用同一数据库训练和验证模型时，尤其要检查测试关系是否早已出现在训练图里。

| 研究问题 | 起点 | 复核方法 |
| --- | --- | --- |
| TCMID 与 TCM-ID 能否合并？ | [TCMID 2.0 的规模和新增资料](https://doi.org/10.1093/nar/gkx1028) | [TCM-ID 中医药信息数据库（NUS BIDD）](https://www.bidd.group/TCMID/) · 分别核对华东师大与新加坡团队的论文。 |
| 模型能处理陌生药材吗？ | [MAMGN-HTI 如何从图里预测药材靶点](https://doi.org/10.3390/bioengineering12101085) | [NovelHTI 如何为资料稀少的药材找靶点](https://doi.org/10.3390/ph19030413) · 对照测试集和训练时移除的关系。 |
| 药材是否有检测记录？ | [ITCM 整合中医药与药效转录组平台](https://doi.org/10.1093/bib/bbad027) | [DCABM-TCM 中药入血成分与代谢物库](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428213/) · 对照入血检测、文献与预测。 |
| 谁参与了汉方数据库？ | [KampoDB, database of predicted targets and functional annotations of natural medicines](https://doi.org/10.1038/s41598-018-29516-1) | [山西芳裕](https://tamatebako.i.nagoya-u.ac.jp/10069/) · 署名单位按论文当年记录。 |

**引用提醒**　台湾数据库的[原始论文](https://pubmed.ncbi.nlm.nih.gov/21253603/)与一篇应用研究应分开。后者已有 [PLOS 撤稿公告](https://doi.org/10.1371/journal.pcbi.1014363)。

HerbKG 同名论文与本体存档分列。存档可对照[第三版](https://doi.org/10.5281/zenodo.19358396)和[第四版](https://doi.org/10.5281/zenodo.22027691)。

## 先认清数据库和版本

| 来源 | 能查到什么 |
| --- | --- |
| [TCMID 2.0 中医药整合数据库](https://zenodo.org/records/8066910) | 华东师范大学团队建设的方剂、中药、成分与靶点数据库。Zenodo 存档沿用论文 DOI，不能据此确认整个数据库可下载或许可范围。与新加坡的 TCM-ID 区分。 华东师范大学团队的 TCMID 有两版论文，存档页面不能替代全库授权。 有公开资料，文件需向提供方核实 |
| [TCM-ID 中医药信息数据库（NUS BIDD）](https://www.bidd.group/TCMID/) | 新加坡团队的 TCM-ID 提供方剂、药材、成分、靶点和药代信息检索。请与 TCMID 2.0 分开引用。阅读 2006 年原文时一并核对 2020 年更正。 请连同 2020 年更正一起读。这是新加坡的 TCM-ID。 可查公开入口，批量获取另核 |
| [TCMSP 中药系统药理学数据库](https://www.tcmsp-e.com/tcmsp.php) | TCMSP 同时列出旧版 2.3 和新平台。引用药材、成分、靶点或疾病关系时应说明使用哪个版本。旧版数据表的许可不能直接套用于新平台全部功能。 使用旧版 2.3 或新平台时注明入口和查询日期。 可查公开入口，批量获取另核 |
| [ETCM 2.0 中医药百科全书](https://pmc.ncbi.nlm.nih.gov/articles/PMC10326295/) | ETCM 2.0 把古方、中成药、药材和成分连在一起。查询时先确认处方或成分的具体版本，再看哪些靶点属于预测。已核对入口，尚未确认整库下载条件。 旧方名、上市制剂与成分不能共用一个编号，另记 2.0 的来源。 可查公开入口，批量获取另核 |
| [HERB 2.0 本草组鉴](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701625/) | HERB 2.0 增加临床试验和荟萃分析资料。比较药材与靶点之间的联系时，先看证据来自文献、实验还是临床研究。已核对新版入口，尚未确认整库下载条件。 把试验登记、荟萃分析和靶点研究分成三类，避免重复计算受试者。 可查公开入口，批量获取另核 |
| [SymMap 2.0 症状映射中医药数据库](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323958/) | 2.0 下载页分别列出 698 味药、2,285 个中医症状和 1,148 个现代医学症状。数据表与检索词表分开，核对两个术语是否对应时请保留原始编号。 保留中医和现代医学两套症状编号，单独存对应关系。 发布方列出文件，未下载原件 |
| [BATMAN-TCM 2.0 中药成分–靶点注释库](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767940/) | 从成分找靶点，或由靶点反查成分。2.0 论文说明可按已知和预测关系批量下载。旧网址目前转到新的查询入口，实际下载条件仍需确认。 分别导出文献已知和算法预测的靶点，保留评分阈值。 可查公开入口，批量获取另核 |
| [TM-MC 东北亚传统药物成分库](https://tm-mc.kr) | 韩国韩医学研究院 TM-MC 2.0 整理中日韩药典所载药材的化学成分。2026 年 6 月 15 日的下载页分列药材、成分、蛋白、疾病和方剂关系，可按研究问题选表。 按药典、物种和化合物区分记录，注明表格日期。 此前列有公开文件，本次复查超时 |
| [TradMPD](https://dentomed.toyama-wakan.net/en/) | 富山大学的 TradMPD 可查生药来源、汉方组成及参考文献。另有独立的测定结果栏目，访问条件与首页有别。数据库首页可以浏览。生物测定结果下载页要求会员登录，页面注明可免费注册。 汉方组成和测定结果分开查，先确认会员权限。 部分内容需会员登录 |
| [KampoDB](https://wakanmoview.inm.u-toyama.ac.jp/kampo/) | KampoDB 列出 298 首汉方、180 种生药和 3,002 个天然化合物。查询关联时应区分已有文献记录与计算预测。CC BY-SA 4.0 仅适用于该库原创数据。 |

## 药材靶点怎样预测

| 来源 | 能查到什么 |
| --- | --- |
| [MAMGN-HTI 如何从图里预测药材靶点](https://doi.org/10.3390/bioengineering12101085) | 模型沿不同关系路径传递信息，再用注意力给路径分配权重。作者用文献和数据库复查候选靶点。 先看测试药材是否出现在训练图中，再比较模型分数。 |
| [rweChemScreener 如何从真实世界研究中筛选成分](https://doi.org/10.1016/j.phymed.2025.157225) | 研究把药材映射到知识图谱中的成分，用梯度提升树构造中介变量，再估计各成分对模型输出的贡献。 回看成分映射的来源。特征贡献不能证明药理因果关系。 |
| [NovelHTI 如何为资料稀少的药材找靶点](https://doi.org/10.3390/ph19030413) | 研究将通路信息纳入靶点预测，在新药材和部分已知关系被移除的条件下检验模型。 要复现冷启动结果，先列出训练时移除了哪些关系。 |
| [TarKG 如何评估疾病与靶点之间的缺失关系](https://doi.org/10.1093/bioinformatics/btae598) | 作者把化学结构、蛋白序列与文字说明接到实体上，比较几种图表示方法补全关系的表现。 这是通用生物医学图谱。迁移到中药任务需另建成分映射。 |
| [数据库筛选为何可能夸大中药候选作用](https://doi.org/10.1016/j.phrs.2020.105046) | 这封读者来信质疑只靠数据库推断中药对新冠的潜在作用。可与计算筛选论文一起读。 引用时注明文献类型，避免把讨论意见计为实验。 |
| [iSMART 中药虚拟筛选与分子设计服务](https://doi.org/10.1080/073911011010524988) | 早期论文把在线筛选、分子演化与药物设计放入一个云端服务。书目另列一篇后续评论。 论文可用于追溯方法。当前服务状态还需另查。 |
| [HerbKG 如何学习药材到分子的关系](https://doi.org/10.3389/fgene.2022.799349) | 2022 年论文介绍自动构建图谱的方法，沿药材、化合物、基因和疾病追踪关系。 同名本体存档另有版本号和 DOI，不能凭名称认定为原代码。 |
| [CancerHSP 怎样记录体外活性和靶点](https://doi.org/10.1038/srep11481) | 系统记录分子结构、药代特征与 492 种癌细胞系的活性资料，靶点部分混合了预测和文献记录。 检查每个靶点的出处，不能把细胞系结果外推到患者。 |
| [HerbComb 如何查找成分组合](https://doi.org/10.1016/j.csbj.2025.10.065) | 平台把组合分析与基因表达特征、成分性质结合，论文用通心络示例展示候选组合的筛选过程。 按正式论文引用，预印本不重复统计。筛选分数不能证明协同作用。 |
| [人工智能如何参与中医研究](https://doi.org/10.2196/58491) | 文章用舌象等例子说明模式识别的用途，也讨论数据质量和伦理问题。 可用来整理研究问题，具体准确率应回查原始实验。 |
| [HerbKG 跨语言多模态本体与图谱子集](https://doi.org/10.5281/zenodo.19358396) | 第三版提供本体结构、CSV 与 Turtle 两种格式的衍生图谱子集，以及部分预处理和评测脚本。 |
| [代谢相关脂肪性肝病的中成药与文献挖掘资料](https://doi.org/10.5281/zenodo.23202043) | 存档列出 67 个文件，包括药名归一规则、衍生词表、汇总结果和分析代码。可核对同一种药的不同写法如何影响统计。 先比对原名、合并规则和统计单位。汇总表不能还原逐人的用药记录。 |

## 怎样追溯成分出处

| 来源 | 能查到什么 |
| --- | --- |
| [CEMTDD 中国少数民族传统药物数据库](https://pmc.ncbi.nlm.nih.gov/articles/PMC4627337/) | 以维吾尔药、哈萨克药等民族药为主的草药、化合物、靶点和疾病库，论文写约 621 味草药。民族药资料可从 2015 年论文和补充材料查起。本轮未确认仍可检索的完整数据库。 2014 年和 2015 年有两篇同名记录，先核对作者名单和表格范围。 可查论文，现行服务待核 |
| [CMAUP 有用植物集体分子活性库](https://www.bidd.group/CMAUP/) | CMAUP 2.0 的下载页把植物分类、全部成分、活性成分和靶点分表列出。比较研究规模时，要分清全部成分和筛出的活性成分，且该库覆盖的植物不限于中药。 给全部成分表和活性筛选表分配不同的版本标识。 发布方列出文件，未下载原件 |
| [CVDHD 心血管病本草数据库](https://doi.org/10.1186/1758-2946-5-51) | CVDHD 论文收录 35,230 个天然产物的三维结构，并将其与 2,395 个靶蛋白和相关文献连接。原站本轮返回网关错误，可从论文查收录范围。本轮未核实可下载的全库。 把三维结构文件与文献中的活性记录分别编号。 可查论文，现行服务待核 |
| [DCABM-TCM 中药入血成分与代谢物库](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428213/) | 原站公告已暂停在线查询，保留中药入血成分、药材等文件清单。发布方允许非商业使用，并要求引用原论文。比较不同研究时应区分样本来源和检测条件。 先看样本来源和检测方法，核对文件是否仍由原站提供。 发布方列出文件，未下载原件 |
| [HIT 2.0 草药成分靶点库](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728248/) | HIT 2.0 人工整理 2000 至 2020 年文献中的草药成分和靶点资料。论文列出 1,237 种成分和 2,208 个靶点。论文列明文献筛选和人工审核方法。原入口本轮只显示跳转提示，完整数据访问待核。 用论文的筛选年限解释哪些研究没有纳入。 可查论文，现行服务待核 |
| [ITCM 整合中医药与药效转录组平台](https://doi.org/10.1093/bib/bbad027) | 下载页把方剂、药材、成分、靶点和疾病分开列出，另有人工整理的关系和参考来源。追踪一条关系时，可以先查两端的名称和编号，再对照原始文献。 关联表要和参考文献表一起保存，防止丢掉出处。 发布方列出文件，未下载原件 |
| [NPASS](https://bidd.group/NPASS/) | NPASS 下载页分列 2026 版和两个旧版。可按研究需要选择天然产物、物种来源、活性记录和文献索引。复现实验时应写明版本，外部数据库字段的权利另核。 把数据表的发布年份和原文的发表年份分开填写。 发布方列出文件，未下载原件 |
| [SuperTCM 中药生物文化数据库](https://europepmc.org/article/MED/34656056) | SuperTCM 论文区分 6,516 种药材和 5,372 个植物物种，还收录 55,772 个成分。可按植物来源和药材名称分别查重。原入口本轮返回网关错误。可由论文追溯药典和数据库来源，各来源需分别核查许可。 同一植物可能对应多种药材，按物种和药用部位核对。 可查论文，现行服务待核 |
| [TCM-Mesh 中药网络药理学分析库](https://pmc.ncbi.nlm.nih.gov/articles/PMC5460194/) | TCM-Mesh 连接药材、成分、基因和疾病。论文给出 6,235 味药、383,840 个化合物、14,298 个基因和 6,204 种疾病。原入口本轮拒绝访问。论文仍可查收录范围、字段和分析功能。 分开记录化合物与基因的出处，不从网络距离推断药效。 可查论文，现行服务待核 |
| [TCM Database@Taiwan 中药三维结构库](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0015939) | 数据库论文报告 453 味药材中的两万多种化合物。每个化合物可用二维或三维结构表示，统计时按化合物去重。论文给出早期数据库范围。原站本轮连接超时，未确认当前文件版本。 2026 年撤稿公告针对一篇筛选 EGFR 抑制剂的应用研究，数据库原始论文应单列。 可查论文，现行服务待核 |
| [TCMAnalyzer 中药化学信息学分析平台](https://pubmed.ncbi.nlm.nih.gov/29420025/) | 中山大学团队的 TCMAnalyzer 以成分结构和网络关系组织资料，可查药材、分子、靶点与通路之间的关系。原站本轮返回网关错误，论文可查功能范围。未核实当前有可运行服务或代码包。 从论文核对结构检索输入，注明当前服务尚未确认。 可查论文，现行服务待核 |
| [TCMIO 中医药免疫肿瘤学数据库](https://doi.org/10.3389/fphar.2020.00439) | 可按方剂、药材或成分查找肿瘤免疫研究中的靶点和通路。下载页还列出返回 JSON 的查询接口。查到方法说明，未实测接口是否仍可用。 区分下载说明、接口文档和实际返回的数据。 可查公开入口，批量获取另核 |
| [中药植物基因组数据库 2.0](https://cbcb.cdutcm.edu.cn/TCMPG2/) | 初版论文报告 160 种植物和 195 份基因组。2.0 版范围扩大，使用时要区分植物种数、基因组份数和药材条目数。初版和 2.0 版各有独立论文。2.0 入口本轮证书校验未通过，未核实当前下载功能。 按物种、基因组和药材分别给出数量，保留版本。 有公开资料，文件需向提供方核实 |
| [YaTCM 中药方剂–成分–靶点库](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280608/) | 南开大学团队的 YaTCM 论文报告 1,813 首方剂、6,220 味药和 47,696 个天然产物，可按来源比较方剂与药物条目。原站本轮拒绝访问。文章可查数据整理方法，当前下载范围尚未确认。 方剂、药材和天然产物的数量不直接相加。 可查论文，现行服务待核 |

## 跨语言药名与植物鉴别

| 来源 | 能查到什么 |
| --- | --- |
| [西非传统医药知识图谱 WATRIMed 的设计](https://doi.org/10.3233/978-1-61499-961-4-59) | 项目将西非传统医药中的概念与外部知识库对照，用上层本体统一不同来源的表达。 跨语言比对时记录当地名称、概念编号和对应依据。 |
| [用维基协作整理生药与日本汉方](https://pubmed.ncbi.nlm.nih.gov/22230935/) | 论文介绍一个协作资料库，整理 158 种生药和 348 个处方，并检查录入的术语是否符合词表。 保留论文年代和系统名称，勿把数量算进后来的 KampoDB。 |
| [HMOD 药用植物组学数据库介绍](https://doi.org/10.1016/j.molp.2018.03.002) | 这封短文介绍以药用植物为对象的组学数据库，可作为查找早期植物组学资源的起点。 尚未核实当前可下载的文件和物种范围。 |
| [加勒比地区草药与药物相互作用资料库](https://pubmed.ncbi.nlm.nih.gov/21473396/) | 作者整理当地常用植物的制备、成分和毒性资料，并选择其中 30 种考察与药物相互作用的记录。 跨地区对照要保留制备方式和植物学名。 |
| [传统与补充医学数据库还有多少可以查到](https://doi.org/10.1177/27683605261441386) | 作者复查较早的资源并检索新论文，找到 37 个新增数据库和 16 个仍可用的旧库，涉及 18 个国家。 按检查日期使用这份清单，今天的访问条件可能已有变化。 |
| [印度药用植物的条形码与代谢物数据库 CDMMM](https://doi.org/10.1038/s41598-026-37812-4) | 资料把印度药用植物、分子标记、代谢物和潜在靶点放在一起，便于从不同层面核对来源。 鉴别物种和预测作用是两个任务，评测时各用一套参照。 |
| [埃塞俄比亚传统草药与成分库 ETM-DB](https://doi.org/10.1186/s12906-019-2634-1) | 资料将处方、草药、化合物和表型分层连接，另提供计算得到的成分性质。 统计前区分实体数、关系数和计算属性。 |
| [全球药典基因组数据库如何统一序列资料](https://doi.org/10.1007/s11427-021-1968-7) | 项目按物种整理基因组、细胞器序列、转录组和 DNA 条形码，统一输入格式以便检索。 同一物种可以有多份测序数据，按样本和物种分别计数。 |
| [OSADHI 如何整理印度药用植物及其成分](https://doi.org/10.1016/j.compbiolchem.2022.107799) | 项目记录植物分布与成分结构，用 NPClassifier 给天然产物分类，并计算理化和药代相关性质。 保留分类工具版本，区分预测值与实测值。 |
| [中国民族药数据库 CEMTDD 的早期论文](https://doi.org/10.1007/s10495-014-1011-2) | 2014 年已有以 CEMTDD 为题的民族药数据库论文。它为核对后续同名论文的研究沿革提供了较早的书目记录。 两篇论文分别保留，不能直接把后文报告的规模填入早期条目。 |
| [动物药鉴别的 DNA 条形码资料库](https://doi.org/10.4268/cjcmm20141201) | 研究把标本、序列和文献对应起来，收录动物药及其混伪品、近缘种，提供未知序列比对入口。 留出测试集时按物种和标本去重，检查近缘种混淆。 |
| [TM-CTS 怎样追踪药用植物样品](https://doi.org/10.1016/j.jep.2011.03.029) | 项目把采集、加工、质检和提取记录串在一起，支持多语言描述，便于核对药材样品从野外到实验室的变化。 样品、提取物和植物物种分别编号，避免混合统计。 |
| [伊朗传统医学双语本体 IrGO](https://doi.org/10.1186/s13326-021-00237-1) | 作者为概念整理波斯语和英语名称、别称及定义，说明本体建设和评价过程。 跨语言词表要单列概念标识，保留不能确定的译法。 |
| [伊朗传统药物资料库 UNaProd](https://doi.org/10.1155/2020/3690781) | 该库用来源、学名等属性整理植物、动物和矿物材料，为查找同一药物的多种称谓提供依据。 同名异物时从来源分类和学名重新核对。 |
| [芍药转录组共表达网络 HpeNet](https://doi.org/10.3389/fgene.2020.570138) | 作者从芍药转录组构建共表达网络，辅助注释序列，并以不同品种的脂质代谢为例展示分析流程。 共表达说明变化相关，若要确认调控方向还需其他实验。 |

## 试验、风险与真实世界记录

| 来源 | 能查到什么 |
| --- | --- |
| [AcuTrials 如何给针灸试验编制索引](https://doi.org/10.1186/1472-6882-13-181) | 资料库用 14 类信息描述针灸试验，既沿用医学主题词，也补入针刺流派和操作方案等专门词汇。 检索前分别列出针法和研究设计，检查漏检。 |
| [中药肝损伤研究需要哪些记录](https://doi.org/10.2174/1389200219666180813144114) | 论文讨论因果评估所需信息和现有数据缺口，提出结合代谢酶与活性代谢物资料考察风险的思路。 将研究设想与已经验证的风险模型分开。 |
| [中医心血管真实世界研究库 CTC Bank](https://doi.org/10.1016/j.scib.2024.11.013) | 这篇论文介绍中国中医心血管研究数据库，可由正式题录继续查找人群范围、采集口径及后续研究。 当前仅核实出版记录。未确认个体数据的访问方式。 |
| [如何整理中医失眠研究的推荐与证据](https://doi.org/10.1016/j.jep.2023.117601) | 作者按中药、针灸、推拿等类别梳理推荐意见，分别讨论证据确定性和推荐强度。 评测问答系统时要核对适用人群、原条文和证据分级。 |
| [中药配方颗粒与日本汉方制剂有哪些差别](https://doi.org/10.5582/ddt.2026.01012) | 这篇叙述性综述比较生产工艺、质量标准和研究路线，解释个体化调配与固定处方的差异。 核对制剂工艺和处方组成后再决定是否能合并数据。 |
| [怎样用韩国医保数据定义中西医同时就诊](https://doi.org/10.1016/j.imr.2020.100485) | 这篇简报讨论在韩国医保数据库中如何界定现代医学与韩医服务的同期使用。 从原文核对时间窗和服务编码，不能凭同时就诊推断同时服药。 |
| [日本胃切除术后早期的汉方处方分布](https://doi.org/10.1007/s12029-026-01570-3) | 全国数据分析按术式和医院特点比较术后早期汉方处方的使用情况。 处方频率反映使用习惯，无法单独说明疗效。 |
| [日本孕前至产后汉方处方的变化](https://doi.org/10.3389/fnut.2021.762895) | 研究分别统计妊娠前 180 天、妊娠期间和产后 180 天的处方分布。 记录显示开方情况，不能据此判断实际用量或孕期安全性。 |
| [不同数据库会给出相同的草药相互作用提示吗](https://doi.org/10.1371/journal.pone.0355046) | 研究比较受访者报告的草药使用情况和多套查询工具的提示，用一致性指标检查工具之间的差异。 数据库警示、患者报告和实际发生的不良事件应分开统计。 |

## 中日研究团队及论文署名

| 来源 | 能查到什么 |
| --- | --- |
| [石铁流](https://siwe.ecnu.edu.cn/5b/57/c48059a678743/page.htm) | 石铁流的研究涉及生物信息学和计算系统生物学。他参与了 TCMID 初版和 2.0 版论文。 可从两版论文对照方剂、成分与靶点关系如何扩充。校方档案可核实导师资格，招生年份另查。 |
| [温成平](https://zhezhonglab.zcmu.edu.cn/gywm/yjyld.htm) | 温成平参与两版 TCMID 论文。校方还介绍了他负责的中药制剂平台，以及工艺模拟和质量控制的研究工作。 读数据库论文时可对照制剂平台介绍，分别了解处方记录和生产环节的数据需求。 |
| [TCMID](https://doi.org/10.1093/nar/gks1100) | TCMID（platform阶段历史锚点） |
| [TCMID 2.0 的规模和新增资料](https://doi.org/10.1093/nar/gkx1028) | TCMID 2.0 在早期版本上增加 18,203 条成分记录，同时扩充方剂、靶点和疾病资料。 |
| [山西芳裕](https://tamatebako.i.nagoya-u.ac.jp/10069/) | 山西芳裕研究生物信息学和化学信息学。参与开发 KampoDB 时在九州工业大学，后续研究方向可查名古屋大学介绍。 请分开记录论文发表时的署名单位和后来的实验室。 |
| [岩田通夫](https://www.iizuka.kyutech.ac.jp/bio/m-iwata) | 岩田通夫参与 KampoDB 论文。实验室用基因和药物反应数据建立模型，研究如何筛选候选分子。 可结合论文中的靶点预测与实验室的模拟研究，追踪输入数据和验证步骤。 |
| [KampoDB, database of predicted targets and functional annotations of natural medicines](https://doi.org/10.1038/s41598-018-29516-1) | 论文介绍 2018 年的 KampoDB，当时有 42 首汉方、54 种生药及 1,230 个成分。论文将已知靶点与模型预测结果分开报告。当前网站的数量已变化。 |
| [陈建新](https://shengming.bucm.edu.cn/jyjx/yjs/dsfc/584c26a2af124c56841daf796c2d24c4.htm) | 北京中医药大学生命科学学院教授、博士生导师。做中医药数据挖掘和中西医结合人工智能，建设 SymMap。2026 年招收中医信息学、中医药大数据方向博士。2027 年目录第 8 页（1006Z8）。统考目录将中医信息学和中医药大数据列在中西医结合药理学下。 |
| [吴杨](https://www.ict.ac.cn/sourcedb/cn/jssrck/202211/t20221101_6543064.html) | 中国科学院计算技术研究所副研究员、课题负责人。建设 HERB、SymMap、POINT 等中药大数据平台。 |
| [SymMap 如何用症状连接中药和现代医学术语](https://doi.org/10.1093/nar/gky1021) | 论文介绍怎样把中医症状与现代医学症状对应起来，并连接到中药、成分、疾病和靶点。核对论文中的数字时，请把首次发表的版本和后来的 2.0 数据分开。 |
| [张彦琼](https://zhongyao.bucm.edu.cn/szdw/bssds/lczyxbsds_20220622170829152708/a055bcd9f9a04c558a83f4a9c8c28ede.htm) | 中国中医科学院中药研究所研究员、博士生导师，中药药性理论研究中心主任。用组学大数据和生物网络解析中药作用与合理用药。个人页介绍如何把组学数据与生物网络结合，研究中医药理论和中成药使用。资料由高校导师栏目发布，任职单位见研究所署名。 |
| [许海玉](https://www.icmm.ac.cn/zjjj/sxyjyd/content_128.html) | 中国中医科学院首席研究员，中药研究所整合中药学研究中心主任。做整合药理学与中医药大数据，建设 ETCM、SoFDA。2026 年在辽宁中医药大学招收中医人工智能科学与技术方向博士。2026 年目录第 1 页（1005Z2）、第 2 页（100800）。辽宁中医药大学基础医学院和药学院均列出这一研究方向，涉及复方药理和生物信息学。 |
| [ETCM v2.0](https://doi.org/10.1016/j.apsb.2023.03.012) | ETCM v2.0（platform阶段历史锚点） |

2026 年 12 月 28 日核对。页面列出文件不代表获准再分发。导师资格、当年名额及师生关系分别核查。

# English

## Choosing a herbal database and testing target predictions

[Food and medicine AI](2026-12-28-food-evidence.md#english) · [TCMLM](https://tcmlm.cn/en/)

When a model links a herb to a target, trace the species, part and compound ID first. Find the paper behind the link. If training and validation use the same database, check whether test edges leaked into the training graph.

| Research question | Start with | Cross-check |
| --- | --- | --- |
| Can these names be merged? | [TCMID 2.0: a comprehensive resource for TCM](https://doi.org/10.1093/nar/gkx1028) | [TCM-ID](https://www.bidd.group/TCMID/) · Check the ECNU and Singapore papers separately. |
| How do unseen herbs fare? | [MAMGN-HTI: A Graph Neural Network Model with Metapath and Attention Mechanisms for Hyperthyroidism Herb-Target Interaction Prediction](https://doi.org/10.3390/bioengineering12101085) | [NovelHTI: An Interpretable Pathway-Enhanced Framework for De Novo Target Prediction of Medicinal Herbs via Cross-Scale Heterogeneous Information Fusion](https://doi.org/10.3390/ph19030413) · Compare splits and withheld links. |
| Was a compound measured? | [ITCM](https://doi.org/10.1093/bib/bbad027) | [DCABM-TCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428213/) · Check specimen, assay and provenance. |
| Who contributed to KampoDB? | [KampoDB, database of predicted targets and functional annotations of natural medicines](https://doi.org/10.1038/s41598-018-29516-1) | [Yoshihiro Yamanishi](https://tamatebako.i.nagoya-u.ac.jp/10069/) · Use the affiliation at publication. |

**Citation check**　Distinguish the [Taiwan database paper](https://pubmed.ncbi.nlm.nih.gov/21253603/) from the EGFR screening study covered by the [PLOS retraction](https://doi.org/10.1371/journal.pcbi.1014363).

Distinguish the HerbKG paper from the similarly named ontology deposits [v3](https://doi.org/10.5281/zenodo.19358396) and [v4](https://doi.org/10.5281/zenodo.22027691).

## Identify databases and releases

| Source | What to check |
| --- | --- |
| [TCMID 2.0](https://zenodo.org/records/8066910) | The ECNU database links formulas, herbs, compounds and targets. Its Zenodo record uses the paper DOI. Full database access and reuse terms require separate checks. Distinguish this from TCM-ID. Trace the ECNU project through both articles and check database rights separately. Public information, check files with provider |
| [TCM-ID](https://www.bidd.group/TCMID/) | TCM-ID from Singapore offers searches for prescriptions, herbs, constituents, targets and pharmacokinetics. Distinguish it from TCMID 2.0. Read the 2006 article alongside its 2020 correction. Read the 2020 correction alongside the Singapore TCM-ID paper. Public portal, check bulk access |
| [TCMSP](https://www.tcmsp-e.com/tcmsp.php) | TCMSP lists the legacy 2.3 service and a newer platform. Record the version used for ingredient, target and disease links. Check release-specific permissions. Record the query date and whether you used 2.3 or the new portal. Public portal, check bulk access |
| [ETCM 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC10326295/) | ETCM 2.0 links formulas, patent medicines, herbs and constituents. Check the formulation and distinguish predicted targets. Current bulk download terms remain unverified. Separate classical prescriptions, products and constituents and record the 2.0 source. Public portal, check bulk access |
| [HERB 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701625/) | HERB 2.0 adds clinical trial and meta-analysis records. Identify whether an association comes from experimental, literature or clinical evidence. The portal was verified but bulk access remains unclear. Separate trial registrations, meta-analyses and target studies to avoid double counting. Public portal, check bulk access |
| [SymMap 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323958/) | The v2 download page lists 698 herbs, 2,285 TCM symptoms and 1,148 modern medical symptoms. Data tables and search keys are separate. Retain the source IDs when mapping terms. Keep both symptom vocabularies and a separate mapping table. Provider lists files. Contents not downloaded. |
| [BATMAN-TCM 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767940/) | BATMAN-TCM supports ingredient and target lookup. The version 2 paper describes bulk downloads of documented and predicted associations. The former site now redirects. Current file access remains unverified. Export reported and predicted targets separately and retain the threshold. Public portal, check bulk access |
| [TM-MC](https://tm-mc.kr) | TM-MC 2.0 covers materials in Korean, Chinese and Japanese pharmacopoeias. The 15 June 2026 listing separates material, compound, protein, disease and prescription tables. Track pharmacopoeia, species, compound and table date. Files previously listed. Latest check timed out. |
| [TradMPD](https://dentomed.toyama-wakan.net/en/) | The University of Toyama catalogue covers crude drug sources, Kampo formulas and literature. Its assay results section has separate access conditions. The landing page is public. Downloading assay results requires sign-in with a free membership. Check formula and assay access separately and confirm membership requirements. Membership for selected functions |
| [KampoDB](https://wakanmoview.inm.u-toyama.ac.jp/kampo/) | KampoDB lists 298 formulas, 180 crude drugs and 3,002 compounds. Separate published observations from predictions. CC BY-SA 4.0 covers original data only. |

## Predicting targets

| Source | What to check |
| --- | --- |
| [MAMGN-HTI: A Graph Neural Network Model with Metapath and Attention Mechanisms for Hyperthyroidism Herb-Target Interaction Prediction](https://doi.org/10.3390/bioengineering12101085) | MAMGN-HTI combines typed paths and attention to score herb–target pairs. The authors check candidates against papers and databases. Check whether test herbs appear in the training graph before comparing scores. |
| [rweChemScreener: high-dimension mediation analysis detects potential effective chemical ingredients of traditional Chinese medicine from real-world clinical data](https://doi.org/10.1016/j.phymed.2025.157225) | The workflow maps herbs to ingredients, fits a proxy mediator with boosted trees and uses SHAP to rank contributions. Check the mapping source. Feature importance alone cannot establish a pharmacological cause. |
| [NovelHTI: An Interpretable Pathway-Enhanced Framework for De Novo Target Prediction of Medicinal Herbs via Cross-Scale Heterogeneous Information Fusion](https://doi.org/10.3390/ph19030413) | NovelHTI adds pathway features and tests predictions with unseen herbs and deliberately reduced knowledge. Reproduction requires a list of edges withheld during training. |
| [TarKG: a comprehensive biomedical knowledge graph for target discovery](https://doi.org/10.1093/bioinformatics/btae598) | TarKG combines structures, protein sequences and text. Its authors compare embeddings on missing links between diseases and targets. This general biomedical graph requires a separate ingredient mapping for herb studies. |
| [The database-based strategy may overstate the potential effects of traditional Chinese medicine against COVID-19](https://doi.org/10.1016/j.phrs.2020.105046) | A letter questions claims made from database screening of Chinese medicines for COVID-19. Label this as correspondence when counting experimental studies. |
| [iSMART: an integrated cloud computing web server for traditional Chinese medicine for online virtual screening, de novo evolution and drug design](https://doi.org/10.1080/073911011010524988) | This early article describes a cloud service for screening and molecular design. PubMed also links a subsequent comment. Use the paper for the method. Current service availability remains unverified. |
| [HerbKG: Constructing a Herbal-Molecular Medicine Knowledge Graph Using a Two-Stage Framework Based on Deep Transfer Learning](https://doi.org/10.3389/fgene.2022.799349) | The 2022 HerbKG paper describes learning links across herbs, chemicals, genes and diseases. A similarly named ontology has separate version DOIs. Its name alone does not establish code provenance. |
| [CancerHSP: anticancer herbs database of systems pharmacology](https://doi.org/10.1038/srep11481) | CancerHSP records structures, pharmacokinetic descriptors and activity across 492 cancer cell lines. Targets include predictions and literature reports. Trace each target to its source. Cell-line results cannot establish patient outcomes. |
| [HerbComb: An integrated database for the discovery of novel combinational therapies from herbal medicines](https://doi.org/10.1016/j.csbj.2025.10.065) | HerbComb combines gene expression signatures and molecular properties with combination analysis and illustrates the search with Tongxinluo. Cite the journal article once. A score alone cannot establish synergy. |
| [AI: Bridging Ancient Wisdom and Modern Innovation in Traditional Chinese Medicine](https://doi.org/10.2196/58491) | The article uses tongue imaging to illustrate pattern recognition and discusses data quality and ethics in TCM research. Use it for research questions and trace accuracy claims to original studies. |
| [HerbKG cross-lingual multimodal ontology and graph subset](https://doi.org/10.5281/zenodo.19358396) | Version 3 supplies the ontology, a derived graph subset in CSV and Turtle formats and selected preprocessing and evaluation scripts. |
| [Herb vocabulary and aggregate tables for MASLD prescription mining](https://doi.org/10.5281/zenodo.23202043) | The 67 listed files include normalization rules, a derived herb vocabulary, aggregate results and analysis scripts. They support checking how name variants affect counts. Check names, merge rules and units before interpreting counts. Aggregates cannot reconstruct individual records. |

## Tracing compounds

| Source | What to check |
| --- | --- |
| [CEMTDD](https://pmc.ncbi.nlm.nih.gov/articles/PMC4627337/) | An herbal–compound–target–disease resource centered on Uygur and Kazakh medicines. The paper reports about 621 herbs. Start with the 2015 article on ethnic medicines. Current access to the complete database remains unconfirmed. Compare authors and table coverage in the 2014 and 2015 papers. Publication available, current service unverified |
| [CMAUP](https://www.bidd.group/CMAUP/) | CMAUP 2.0 lists separate files for plant taxonomy, all ingredients, active ingredients and targets. Distinguish the two ingredient tables and note that coverage extends beyond Chinese medicine. Version the full ingredient table separately from the activity subset. Provider lists files. Contents not downloaded. |
| [CVDHD](https://doi.org/10.1186/1758-2946-5-51) | The CVDHD paper reports 35,230 natural product structures and links to 2,395 target proteins. The original site returned a gateway error on this check. The paper describes coverage. A current full export remains unverified. Keep structure identifiers separate from activity records. Publication available, current service unverified |
| [DCABM-TCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428213/) | The live query service is suspended. The notice still lists files for constituents detected in blood and other records. The provider permits non-commercial use and asks users to cite the original paper. Check specimen type, assay and current file availability. Provider lists files. Contents not downloaded. |
| [HIT 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728248/) | HIT 2.0 curates publications from 2000 to 2020. The authors report 1,237 constituents and 2,208 targets. The article describes literature selection and curation. The landing page only showed a redirect prompt during review. Use the literature cutoff to explain gaps. Publication available, current service unverified |
| [ITCM](https://doi.org/10.1093/bib/bbad027) | The download page separates formulas, herbs, ingredients, targets and diseases from curated relationships and references. Trace a link using the entity identifiers and its source paper. Retain the source table alongside the links. Provider lists files. Contents not downloaded. |
| [NPASS](https://bidd.group/NPASS/) | NPASS lists the 2026 release and two earlier editions. Select product, species and activity records by version. Check third-party fields separately. Track table release years separately from publication years. Provider lists files. Contents not downloaded. |
| [SuperTCM](https://europepmc.org/article/MED/34656056) | SuperTCM distinguishes 6,516 drugs from 5,372 botanical species and reports 55,772 constituents. Use separate identifiers for species and medicinal materials. The original portal returned a gateway error. Trace the pharmacopoeia and source databases through the article and check each licence. Match plant species and parts before deduplication. Publication available, current service unverified |
| [TCM-Mesh](https://pmc.ncbi.nlm.nih.gov/articles/PMC5460194/) | TCM-Mesh links herbs, compounds, genes and diseases. The paper reports 6,235 herbs, 383,840 compounds, 14,298 genes and 6,204 diseases. The site denied access during review. The article describes coverage, fields and analyses. Trace compound and gene evidence separately. Network distance cannot establish efficacy. Publication available, current service unverified |
| [TCM Database@Taiwan](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0015939) | The paper covers more than 20,000 compounds from 453 medicinal ingredients. Count a compound once across its 2D and 3D representations. The article describes the original release. The portal timed out, so current files remain unverified. The 2026 retraction concerns an EGFR screening study. Cite the database article separately. Publication available, current service unverified |
| [TCMAnalyzer](https://pubmed.ncbi.nlm.nih.gov/29420025/) | TCMAnalyzer organises records around molecular structures and network links between herbs, compounds, targets and pathways. The original tool returned a gateway error. Its article remains available. A working service or code release is unconfirmed. Use the paper to check structure inputs. Service availability remains unconfirmed. Publication available, current service unverified |
| [TCMIO](https://doi.org/10.3389/fphar.2020.00439) | The database covers formulas, ingredients, targets and pathways in immuno-oncology. Its download page documents a JSON API. Live API responses were not tested. Distinguish download instructions, API documentation and retrieved records. Public portal, check bulk access |
| [TCMPG 2.0](https://cbcb.cdutcm.edu.cn/TCMPG2/) | The first TCMPG paper reports 160 plants and 195 genomes. When comparing with the expanded 2.0 release, keep plant species, genome assemblies and medicinal entries separate. The two releases have separate articles. Certificate validation failed for the 2.0 service. Current downloads remain unconfirmed. Report species, assemblies and medicinal materials by release. Public information, check files with provider |
| [YaTCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280608/) | The YaTCM article reports 1,813 formulas, 6,220 herbs and 47,696 natural products. Count formulas separately from constituent herbs. The article describes curation. The original service denied access during this check. Current exports are unconfirmed. Do not add counts of formulas, herbs and natural products. Publication available, current service unverified |

## Names and identification across languages

| Source | What to check |
| --- | --- |
| [Design Considerations for a Knowledge Graph: The WATRIMed Use Case](https://doi.org/10.3233/978-1-61499-961-4-59) | The WATRIMed team aligns West African traditional medicine entities with public resources and the BioTopLite ontology. Keep local labels, concept IDs and evidence for each mapping. |
| [Database for crude drugs and Kampo medicine](https://pubmed.ncbi.nlm.nih.gov/22230935/) | A wiki checks terminology during entry and links taxonomic and chemical records for 158 crude drugs and 348 prescriptions. Keep its name and publication year separate from the later KampoDB counts. |
| [HMOD: An Omics Database for Herbal Medicine Plants](https://doi.org/10.1016/j.molp.2018.03.002) | This letter introduces an omics resource for medicinal plants and provides an early bibliographic lead. Current files and species coverage require separate verification. |
| [Drug-herb interaction: database of medicinal plants of the Caribbean, their indications, toxicities and possible interactions with conventional medication](https://pubmed.ncbi.nlm.nih.gov/21473396/) | The authors describe preparation, constituents and toxicity in a Caribbean resource and examine interactions for 30 frequently used herbs. Retain preparation methods and botanical names across regions. |
| [Published Database Resources for Traditional, Complementary, and Integrative Medicine: Update of a Systematic Review](https://doi.org/10.1177/27683605261441386) | The review identifies 37 additional databases and 16 older resources still accessible at the time of review across 18 countries. Use the review date as a reference point and recheck access. |
| [CDMMM: a comprehensive platform of traditional Indian medicinal plant DNA barcodes and metabolite fingerprints database](https://doi.org/10.1038/s41598-026-37812-4) | CDMMM brings DNA barcode sequences, metabolites and target information together for Indian medicinal plants. Evaluate species identification and target prediction against separate references. |
| [ETM-DB: integrated Ethiopian traditional herbal medicine and phytochemicals database](https://doi.org/10.1186/s12906-019-2634-1) | ETM-DB links Ethiopian prescriptions, herbs, compounds and phenotypes and includes predicted chemical properties. Count entities, relationships and predicted attributes separately. |
| [Global Pharmacopoeia Genome Database is an integrated and mineable genomic database for traditional medicines derived from eight international pharmacopoeias](https://doi.org/10.1007/s11427-021-1968-7) | The project standardizes genomes, organellar sequences, transcriptomes and DNA barcodes and groups them by species. Report sequencing samples and unique species separately. |
| [OSADHI - An online structural and analytics based database for herbs of India](https://doi.org/10.1016/j.compbiolchem.2022.107799) | OSADHI maps Indian medicinal plants and compounds, classifies products with NPClassifier and computes property estimates. Record the classifier version and distinguish predictions from measurements. |
| [CEMTDD: Chinese Ethnic Minority Traditional Drug Database](https://doi.org/10.1007/s10495-014-1011-2) | A 2014 paper documents the CEMTDD name before the later database article and provides a starting point for tracing its history. Keep the two papers separate and avoid backdating later counts. |
| [Integrated DNA barcoding database for identifying Chinese animal medicine](https://doi.org/10.4268/cjcmm20141201) | The database connects animal medicine specimens, sequences and papers and includes substitutes and closely related species. Split by species and specimen and inspect confusion among close relatives. |
| [Traditional Medicine Collection Tracking System (TM-CTS): a database for ethnobotanically driven drug-discovery programs](https://doi.org/10.1016/j.jep.2011.03.029) | TM-CTS tracks collection, processing, quality checks and extraction across languages in ethnobotanical projects. Keep separate identifiers for samples, extracts and species. |
| [IrGO: Iranian traditional medicine General Ontology and knowledge base](https://doi.org/10.1186/s13326-021-00237-1) | IrGO records Persian and English labels, synonyms and definitions and documents ontology construction and evaluation. Align by concept identifier and flag ambiguous translations. |
| [UNaProd: A Universal Natural Product Database for Materia Medica of Iranian Traditional Medicine](https://doi.org/10.1155/2020/3690781) | UNaProd records origin, scientific names and other attributes for plant, animal and mineral materials in Iranian medicine. Use origin and scientific name to resolve ambiguous names. |
| [HpeNet: Co-expression Network Database for de novo Transcriptome Assembly of Paeonia lactiflora Pall](https://doi.org/10.3389/fgene.2020.570138) | HpeNet uses co-expression to help annotate peony transcripts and illustrates lipid metabolism analysis across cultivars. Co-expression alone does not establish direction of regulation. |

## Trials, alerts and practice

| Source | What to check |
| --- | --- |
| [AcuTrials®: an online database of randomized controlled trials and systematic reviews of acupuncture](https://doi.org/10.1186/1472-6882-13-181) | AcuTrials indexes acupuncture research in 14 domains, adding specialist terms when MeSH lacks a suitable heading. Search techniques and trial design separately to check for missed records. |
| [Chinese Herbal Medicine Hepatotoxicity: The Evaluation and Recognization Based on Large-scale Evidence Database](https://doi.org/10.2174/1389200219666180813144114) | The authors discuss data gaps in causality assessment and explore how enzyme and reactive metabolite information could contribute. Distinguish the proposal from a validated risk model. |
| [China TCM Cardio Bank (CTC Bank): a high-quality, large-sample and real-world research database](https://doi.org/10.1016/j.scib.2024.11.013) | The article introduces China TCM Cardio Bank as a real-world cardiovascular research database. The publication is verified. Individual-level data access is unconfirmed. |
| [Traditional Chinese medicine for insomnia: Recommendation mapping of the global clinical guidelines](https://doi.org/10.1016/j.jep.2023.117601) | The study maps recommendations for insomnia by intervention and distinguishes evidence certainty from recommendation strength. Check the population, source wording and evidence grade when evaluating generated answers. |
| [Modern research on formulated granules of traditional Chinese medicines and Japanese Kampo medicines: A narrative review](https://doi.org/10.5582/ddt.2026.01012) | This narrative review compares production, standards and research for Chinese granules and Japanese Kampo preparations. Check formulation and processing before pooling records. |
| [How can the concurrent use of conventional medicine and Korean medicine be defined in the National Health Insurance Service database?](https://doi.org/10.1016/j.imr.2020.100485) | This brief report addresses how concurrent conventional and Korean medicine use can be defined in insurance records. Check time windows and codes. Visits alone cannot establish concurrent dosing. |
| [Nationwide Practice Patterns of Early Postoperative Kampo Medicine after Gastrectomy for Gastric Cancer: A Japanese Administrative Database Study](https://doi.org/10.1007/s12029-026-01570-3) | A nationwide Japanese analysis examines early postoperative Kampo prescriptions by gastrectomy procedure and hospital characteristics. Prescribing rates describe practice and cannot establish benefit. |
| [Prescription of Kampo Formulations for Pre-natal and Post-partum Women in Japan: Data From an Administrative Health Database](https://doi.org/10.3389/fnut.2021.762895) | The study compares Kampo prescribing during pregnancy and in the 180 days before and after it. Prescriptions do not establish actual intake or pregnancy safety. |
| [Herbal medicine use disclosure, database-flagged potential herb-drug interactions, and inter - interaction database concordance among patients with non-communicable diseases in Vietnam: A multicenter cross-sectional study](https://doi.org/10.1371/journal.pone.0355046) | The study combines reported herbal use with interaction checks and measures agreement across databases using Fleiss’ kappa. Count alerts, reported use and observed events separately. |

## Authors and institutional profiles

| Source | What to check |
| --- | --- |
| [Tieliu Shi](https://siwe.ecnu.edu.cn/5b/57/c48059a678743/page.htm) | Shi works on bioinformatics and computational systems biology and co-authored both TCMID papers. Compare how formula, ingredient and target links evolved between releases. Check admissions for the relevant year. |
| [Chengping Wen](https://zhezhonglab.zcmu.edu.cn/gywm/yjyld.htm) | Wen co-authored both TCMID papers. University pages also document his work on a preparation platform with process simulation and quality control. Compare formula records with the data required for preparation and quality control. |
| [TCMID](https://doi.org/10.1093/nar/gks1100) | Historical anchor: TCMID. |
| [TCMID 2.0: a comprehensive resource for TCM](https://doi.org/10.1093/nar/gkx1028) | TCMID 2.0 added 18,203 ingredient entries and extended its prescription, target and disease records. |
| [Yoshihiro Yamanishi](https://tamatebako.i.nagoya-u.ac.jp/10069/) | Yamanishi works in bioinformatics and cheminformatics. The KampoDB announcement documents his Kyushu Institute of Technology affiliation at the time. Record the publication affiliation separately from the later laboratory. |
| [Michio Iwata](https://www.iizuka.kyutech.ac.jp/bio/m-iwata) | Iwata co-authored the KampoDB article. His lab models gene activity and drug response to screen candidates. Trace model inputs and validation steps from the KampoDB paper and the laboratory description. |
| [KampoDB, database of predicted targets and functional annotations of natural medicines](https://doi.org/10.1038/s41598-018-29516-1) | The 2018 release covered 42 Kampo formulas, 54 crude drugs and 1,230 constituents. Known and predicted targets were reported separately. The current portal has expanded. |
| [Jianxin Chen](https://shengming.bucm.edu.cn/jyjx/yjs/dsfc/584c26a2af124c56841daf796c2d24c4.htm) | Professor and doctoral supervisor in the School of Life Sciences, Beijing University of Chinese Medicine. Works on TCM data mining and integrative AI, including SymMap, and recruits 2026 doctoral students in TCM informatics and big data. 2027 catalogue, p. 8 (1006Z8). The examination route places Chinese medicine informatics and data research under integrative pharmacology. |
| [Yang Wu](https://www.ict.ac.cn/sourcedb/cn/jssrck/202211/t20221101_6543064.html) | Associate researcher and project lead at the Institute of Computing Technology. Builds Chinese-medicine data platforms including HERB, SymMap, and POINT. |
| [SymMap connects herbs with symptom vocabularies](https://doi.org/10.1093/nar/gky1021) | The paper links TCM and modern medical symptom vocabularies with herbs, ingredients, targets and diseases. Compare the original release and the later 2.0 tables separately. |
| [Yanqiong Zhang](https://zhongyao.bucm.edu.cn/szdw/bssds/lczyxbsds_20220622170829152708/a055bcd9f9a04c558a83f4a9c8c28ede.htm) | Researcher, doctoral supervisor, and director of the Research Center for TCM Property Theory. Uses omics data and biological networks to study Chinese-medicine actions and rational use. The profile connects omics data and biological networks to theory and medicine use. The hosting university and the research institute affiliation are listed separately. |
| [Haiyu Xu](https://www.icmm.ac.cn/zjjj/sxyjyd/content_128.html) | Chief researcher at the China Academy of Chinese Medical Sciences and director of the Integrative Chinese Medicine Research Center. Works on integrative pharmacology and TCM big data, including ETCM and SoFDA, and recruits 2026 doctoral students in TCM AI at Liaoning University of Traditional Chinese Medicine. 2026 catalogue, p. 1 (1005Z2), p. 2 (100800). Both the basic medicine school and pharmacy school at Liaoning University of Traditional Chinese Medicine list formula pharmacology and bioinformatics. |
| [ETCM v2.0](https://doi.org/10.1016/j.apsb.2023.03.012) | Historical anchor: ETCM v2.0. |

Checked 28 December 2026. Verify rights before reusing listed files. Supervision credentials, current intake and mentoring relationships require separate evidence.
