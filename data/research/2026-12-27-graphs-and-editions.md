# 中医知识图谱与古籍版本怎么选

[English](#english) · [回到研究任务](../../README.md)

### 处方推荐的输入文件一样吗？

| 资料和出处 | 阅读时先查 |
|---|---|
| [SMGCN 的 Set2Set 处方基准入口](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | 用症状集与处方中的药物集合做推荐研究。下游研究可能重新划分样本、补充药性特征或引入证候弱标签。比较结果前要查输入是否相同。 目录可查。没有据此推定可以重新分发数据。引用时保留作者仓库、使用的划分和附加特征来源。 |
| [SMGCN](https://arxiv.org/abs/2002.08575) · [ICDE 2020](https://doi.org/10.1109/icde48307.2020.00020) | SMGCN 通过症状与药物的连接、症状共现和药物共现三种关系学习证候表示。已补 ICDE 2020 论文和作者提供的 Set2Set 入口。 arXiv 是预印本入口。引用会议论文可查 ICDE 2020，作者代码库还提供 Set2Set 文件目录。 |
| [HSynGCN 分层证候图卷积研究代码](https://doi.org/10.5281/zenodo.23941736) | HSynGCN 按层次归纳证候并调整常见特征的权重。发布说明区分 Set2Set 的原始划分、项目重分的数据和附加药性矩阵。 作者将样本合并后按 8∶1∶1 重分，随机种子为 42。TCMCase 的完整研究子集需要另行申请。 |
| [MSyn-GCN 语言模型弱标注与多图学习代码](https://doi.org/10.5281/zenodo.22710750) · [v1.1.0](https://doi.org/10.5281/zenodo.22700753) | MSyn-GCN 把大模型产生的证候标签用于多图学习。论文配套仓库存有固定的输入说明、弱标签和配置，另有通用代码仓库。 论文配套包 v1.0.0 与通用仓库 v1.1.0 各有系列 DOI。复现时应记下所选仓库和标签版本，另查训练资料许可。 |
| [SCEIKG 如何表示多次就诊间的变化](https://doi.org/10.1145/3815178) · [GitHub](https://github.com/jzephyrl/SCEIKG-TCM) | 模型按就诊顺序追踪状态变化，并通过图谱表示药物与患者状态之间的联系。作者仓库提供示例和格式说明，未随附完整的 ZzzTCM 临床数据。 引文按 2026 年 ACM 在线题录。两份早期稿件也使用 SCEIKG 名称，第一作者或作者人数有变化。复核实验时请按版本分别查表。 |

软件授权与数据许可分开查。研究中的推荐任务衡量预测或排序表现，不能据此判断临床适用性。

### TCM-MKG 的五份文件目录

同一天可以有多个版本。注意 [原始系列](https://doi.org/10.5281/zenodo.13763952) 与 [第三方转换说明](https://huggingface.co/datasets/JX-Lab/TCM-MKG/blob/fd0be5fdb7418484781d7e678edc5ffcc5410a06/README.md)。原系列标注 CC BY-NC 4.0。

| 登记日 | 版本 | 目录文件数 |
|---|---|---:|
| 2024-09-15 | [10.5281/zenodo.13763953](https://doi.org/10.5281/zenodo.13763953) | 26 |
| 2025-05-13 | [10.5281/zenodo.15395588](https://doi.org/10.5281/zenodo.15395588) | 26 |
| 2026-04-27 | [10.5281/zenodo.19804367](https://doi.org/10.5281/zenodo.19804367) | 30 |
| 2026-10-07 | [10.5281/zenodo.23202804](https://doi.org/10.5281/zenodo.23202804) | 29 |
| 2026-10-07 | [10.5281/zenodo.23202835](https://doi.org/10.5281/zenodo.23202835) | 26 |

先核版本 DOI，再查表名。23202804 列有 D10_Natural_products.tsv，23202835 的清单中没有这个文件名。仅凭清单无法判断信息是否移到其他表。

### 日本馆藏与 AI 转录怎样对应

按[千叶大学图书馆](https://alc.chiba-u.jp/c-arc/koisho/)馆藏定位，书名保留转录题名，第二列来自国书数据库。书影数取自 IIIF 目录。这 33 项只是已核的一部分。AI 辅助转录需要对照原图。转录发布方与原藏书机构分开署名，书影另查[馆藏规则](https://kokusho.nijl.ac.jp/page/list-cbul.html)。

| 转录本及版本 | 国书目录题名 | 书影 | 可查什么 |
|---|---|---:|---|
| [《文政版江戶醫家人名錄》 · 0.2.0](https://doi.org/10.5281/zenodo.25684063) | [文政版／江戸医家人名録](https://kokusho.nijl.ac.jp/biblio/300055488) | [49](https://kokusho.nijl.ac.jp/biblio/300055488/manifest) | 1819 年江户医家名录按音序编排，同一栏里能找到姓名和科别。可用来测试竖排表格的字段识别。 |
| [《傷寒名數解》 · 0.2.0](https://doi.org/10.5281/zenodo.25674242) | [傷寒名数解](https://kokusho.nijl.ac.jp/biblio/300055268) | [182](https://kokusho.nijl.ac.jp/biblio/300055268/manifest) | 中西惟忠用问答和引文辨析《伤寒论》的术语。可用原句和释义检验古籍问答的证据定位。 |
| [《傷寒論方法瑣辨》 · 0.2.0](https://doi.org/10.5281/zenodo.25670092) | [傷寒論方法瑣弁](https://kokusho.nijl.ac.jp/biblio/300055227) | [111](https://kokusho.nijl.ac.jp/biblio/300055227/manifest) | 冈田省吾的三册注本把原文引句与日文解说编在一起。适合练习分辨引文和解释。 |
| [《醫則發揮》 · 0.2.0](https://doi.org/10.5281/zenodo.25664672) | [医則発揮](https://kokusho.nijl.ac.jp/biblio/300054932) | [136](https://kokusho.nijl.ac.jp/biblio/300054932/manifest) | 河津省庵按自己的分类讨论人体和感知，也谈到西洋译书。可比较同一概念在不同书中的译法。 |
| [《醫宗仲景考》 · 0.2.0](https://doi.org/10.5281/zenodo.25656227) | [医宗仲景考](https://kokusho.nijl.ac.jp/biblio/300054539) | [59](https://kokusho.nijl.ac.jp/biblio/300054539/manifest) | 平田笃胤从著述关系讨论张仲景。可抽取书名与引证关系，保留作者推断的依据。 |
| [《傷寒六經志》 · 0.2.0](https://doi.org/10.5281/zenodo.25653627) | [傷寒六経志](https://kokusho.nijl.ac.jp/biblio/300054888) | [72](https://kokusho.nijl.ac.jp/biblio/300054888/manifest) | 加藤仲实按六经分列条文，卷首讨论古今度量差别。可比较篇名分组和正文检索的结果。 |
| [《青洲先生醫談拔萃》 · 0.2.0](https://doi.org/10.5281/zenodo.25651917) | [青洲先生医談抜萃](https://kokusho.nijl.ac.jp/biblio/300055392) | [50](https://kokusho.nijl.ac.jp/biblio/300055392/manifest) | 这份写本把医谈、后附文字与问答放在一起。可逐段标记提问人和回答人，核对每段话的归属。 |
| [《斥醫斷》 · 0.2.0](https://doi.org/10.5281/zenodo.25649831) | [斥医断](https://kokusho.nijl.ac.jp/biblio/300055444) | [47](https://kokusho.nijl.ac.jp/biblio/300055444/manifest) | 畑惟和先引用《医断》再回应，版面保留了引文与答辩的区别。适合做观点归属标注。 |
| [《生生堂醫譚》 · 0.2.0](https://doi.org/10.5281/zenodo.25649679) | [生々堂医譚](https://kokusho.nijl.ac.jp/biblio/300054586) | [65](https://kokusho.nijl.ac.jp/biblio/300054586/manifest) | 中神琴溪口述，门人伊藤逑记录。问答与医案交替出现，可用来区分说话人、记录人和故事中的人物。 |
| [《醫書春風消息》 · 0.2.0](https://doi.org/10.5281/zenodo.25649097) | [医書／春風消息](https://kokusho.nijl.ac.jp/biblio/300055446) | [29](https://kokusho.nijl.ac.jp/biblio/300055446/manifest) | 日文正文前有汉文序，内容从医者修养转到家庭照护。可观察语言和主题边界是否一致。 |
| [《革谿醫砭》 · 0.2.0](https://doi.org/10.5281/zenodo.25646319) | [革谿医砭](https://kokusho.nijl.ac.jp/biblio/300054989) | [26](https://kokusho.nijl.ac.jp/biblio/300054989/manifest) | 平野元良讨论行医责任和读书取舍，涉及日本、中国与西洋医籍。可查不同来源的论述如何并列。 |
| [《傷寒考》 · 0.2.0](https://doi.org/10.5281/zenodo.25465274) | [傷寒考](https://kokusho.nijl.ac.jp/biblio/300055275) | [53](https://kokusho.nijl.ac.jp/biblio/300055275/manifest) | 山田图南逐条讨论《伤寒论》的文义与篇次。眉注、正文和附录要分层检索。 |
| [《桑韓鏘鏗錄醫譚》 · 0.2.1](https://doi.org/10.5281/zenodo.25465202) | [桑韓鏘鏗録医譚](https://kokusho.nijl.ac.jp/biblio/300055465) | [72](https://kokusho.nijl.ac.jp/biblio/300055465/manifest) | 记录 1748 年朝鲜通信使访日期间的书信和笔谈。沿署名可追查一个问题在多位答者之间如何流转。 |
| [《醫略抄》 · 0.2.0](https://doi.org/10.5281/zenodo.25432549) | [医略抄](https://kokusho.nijl.ac.jp/biblio/300054992) | [40](https://kokusho.nijl.ac.jp/biblio/300054992/manifest) | 该本以题目组织前人引文，另有双行校语与片假名旁训。适合核对正文和校注的阅读顺序。 |
| [《傷寒辨術》 · 0.2.0](https://doi.org/10.5281/zenodo.25432402) | [傷寒弁術](https://kokusho.nijl.ac.jp/biblio/300055543) | [42](https://kokusho.nijl.ac.jp/biblio/300055543/manifest) | 浅田宗伯讨论重编和注释怎样影响张仲景著作的流传。可用朱笔句读检查断句模型的分歧。 |
| [《房總醫家人名錄》 · 0.2.0](https://doi.org/10.5281/zenodo.25431467) | [房総医家人名録](https://kokusho.nijl.ac.jp/biblio/300055641) | [29](https://kokusho.nijl.ac.jp/biblio/300055641/manifest) | 房总医家名录按地域排列，科别、地名与人名分布在不同位置。适合比较字段对齐和人名识别。 |
| [《天保醫鑑》 · 0.2.0](https://doi.org/10.5281/zenodo.25430960) | [天保医鑑](https://kokusho.nijl.ac.jp/biblio/300055495) | [40](https://kokusho.nijl.ac.jp/biblio/300055495/manifest) | 《天保医鉴》将医家姓名与职衔分栏，藏本另附手写《伤寒金匮备验册》。建库时应把附册单独标记。 |
| [《傷寒論文字攷》 · 0.2.0](https://doi.org/10.5281/zenodo.25430626) | [傷寒論文字攷／傷寒論文字考続](https://kokusho.nijl.ac.jp/biblio/300054849) | [165](https://kokusho.nijl.ac.jp/biblio/300054849/manifest) | 伊藤凤山用正文和续篇讨论字义与旧注，包括书题中的异文。可将原字、异体和校改理由分开标注。 |
| [《北山醫話》 · 0.2.0](https://doi.org/10.5281/zenodo.25429864) | [北山医話](https://kokusho.nijl.ac.jp/biblio/300054994) | [99](https://kokusho.nijl.ac.jp/biblio/300054994/manifest) | 前集三卷收短篇医论，目录、正文和手写页码可以交叉定位。可测试题目检索能否找到正确书页。 |
| [《孫真人大醫習業講義》 · 0.2.0](https://doi.org/10.5281/zenodo.25428645) | [孫真人大医習業講義](https://kokusho.nijl.ac.jp/biblio/300055458) | [18](https://kokusho.nijl.ac.jp/biblio/300055458/manifest) | 喜多村直宽以医者读书和修养为主题，逐项解释书名与《千金方》异文。适合查讲义与原典的对应。 |
| [《醫事啓源》 · 0.2.0](https://doi.org/10.5281/zenodo.25427234) | [医事啓源](https://kokusho.nijl.ac.jp/biblio/300055276) | [38](https://kokusho.nijl.ac.jp/biblio/300055276/manifest) | 作者比较汉医与西洋医学的用语和论述。可对照序跋和正文，分清译词出现在哪里。 |
| [《骨度正誤圖説》 · 0.2.0](https://doi.org/10.5281/zenodo.25425062) | [骨度正誤（図説）](https://kokusho.nijl.ac.jp/biblio/300055350) | [40](https://kokusho.nijl.ac.jp/biblio/300055350/manifest) | 人体度量的不同说法以图、表和文字并列呈现。图中的斜书和横排文字可用于测试版面识别。 |
| [《食醫要編》 · 0.2.0](https://doi.org/10.5281/zenodo.25424760) | [食医要論](https://kokusho.nijl.ac.jp/biblio/300055148) | [57](https://kokusho.nijl.ac.jp/biblio/300055148/manifest) | 食物按类别排列，汉字品名旁有日语读音。可将目录、正文和读音配对，核对跨语言检索。 |
| [《辨斥醫斷》 · 0.2.0](https://doi.org/10.5281/zenodo.25422548) | [辨斥医断](https://kokusho.nijl.ac.jp/biblio/300054556) | [58](https://kokusho.nijl.ac.jp/biblio/300054556/manifest) | 田中荣信用问答回应围绕《医断》的争论。和《斥医断》对读时，可区分问题、引文与作者自己的回答。 |
| [《醫事古言》 · 0.2.0](https://doi.org/10.5281/zenodo.25421599) | [医事古言](https://kokusho.nijl.ac.jp/biblio/300055011) | [53](https://kokusho.nijl.ac.jp/biblio/300055011/manifest) | 本书从《周礼》等古书摘录医者职责和疾病记载。可沿书名追查引文，并核对目录署名与序文。 |
| [《丹溪朱先生醫案》 · 0.2.0](https://doi.org/10.5281/zenodo.25420783) | [丹溪朱先生医案序](https://kokusho.nijl.ac.jp/biblio/300054506) | [56](https://kokusho.nijl.ac.jp/biblio/300054506/manifest) | 上下卷按病类编排医案。适合研究一条医案从哪里开始、怎样描述经过，以及哪一句交代转归。 |
| [《医学玄旨》数字 · 0.2.0](https://doi.org/10.5281/zenodo.25432088) | [医学玄旨](https://kokusho.nijl.ac.jp/biblio/300055451) | [69](https://kokusho.nijl.ac.jp/biblio/300055451/manifest) | 1728 年刊本分上下两册，包含脉诊和医学图式。转录者把文字定位到 69 幅原图，另标存疑字和作者名异文。AI 辅助转录尚未完成全文人工校订，原图请查馆藏。 |
| [《脉学辑要》数字 · 0.2.0](https://doi.org/10.5281/zenodo.25465224) | [脈学輯要](https://kokusho.nijl.ac.jp/biblio/300054564) | [72](https://kokusho.nijl.ac.jp/biblio/300054564/manifest) | 三卷合订，序署 1795 年。转录本把脉名、历代医家引文及编者按语与原图位置对应，便于核查引文出处。AI 辅助转录仍有疑读，馆藏影像没有随附。 |
| [《脉诀简略》数字 · 0.2.0](https://doi.org/10.5281/zenodo.25646808) | [脈訣簡略](https://kokusho.nijl.ac.jp/biblio/300055146) | [22](https://kokusho.nijl.ac.jp/biblio/300055146/manifest) | 1680 年刊本以汉字和片假名解释脉诊术语，目录题名与卷首题名不同。转录者保留异名并记录夹页正反面的位置。AI 辅助转录未完成人工通校，原图需另查馆藏。 |
| [《仲景十二法考》 · 0.2.0](https://doi.org/10.5281/zenodo.25419493) | [仲景十二法考](https://kokusho.nijl.ac.jp/biblio/300055425) | [23](https://kokusho.nijl.ac.jp/biblio/300055425/manifest) | 权田直助怎样把张仲景的治法分为十二类？可从方名、双栏小注和卷末附方入手，按 23 幅原图核对。两份 AI 读稿经过对照，仍需人工校读。 |
| [《伤寒金匮药方分量考》 · 0.2.0](https://doi.org/10.5281/zenodo.25426538) | [傷寒／金匱薬方分量考](https://kokusho.nijl.ac.jp/biblio/300055052) | [69](https://kokusho.nijl.ac.jp/biblio/300055052/manifest) | 这部 1812 年的日本医籍从钱币图、尺度和引文考察古代量制。69 幅原图可与保留旁训的转录本对读。AI 读稿尚未完成人工通校，仅供文献研究。 |
| [《天文醫案》1773 年刊本逐栏转录 · 0.2.0](https://doi.org/10.5281/zenodo.25650477) | [天文医案](https://kokusho.nijl.ac.jp/biblio/300055487) | [70](https://kokusho.nijl.ac.jp/biblio/300055487/manifest) | 转录者把 70 幅馆藏图的逐栏文本、阅读本和校订记录对应起来，便于比对片假名正文、旁注与改写痕迹。 |
| [《知足齋毉辯》黑底白字摹刻本转录 · 0.2.0](https://doi.org/10.5281/zenodo.25646435) | [知足斎医弁](https://kokusho.nijl.ac.jp/biblio/300054999) | [16](https://kokusho.nijl.ac.jp/biblio/300054999/manifest) | 可逐栏核对 16 幅图中的医论、题记和异体字。目录、见返与正文使用的书名有差别，检索时宜保留异名。 |

### 30 篇方法与医史研究

#### 知识图谱、排序与预测

| 题录 | 值得复查的问题 |
|---|---|
| [脑瘫辨证中的知识图谱和循环神经网络](https://doi.org/10.1155/2022/7708376) · [PMID](https://pubmed.ncbi.nlm.nih.gov/36276852/) | 比较去掉图谱后的结果，查看模型是否依赖特定术语之间的联系。 |
| [道地药材的文献知识库怎样建成](https://doi.org/10.19540/j.cnki.cjcmm.20190727.101) · [PMID](https://pubmed.ncbi.nlm.nih.gov/33350258/) | 性状、显微观察与生态资料分别记录来源，便于追查同名药材的描述差异。 |
| [把症状权重引入多图荐药模型](https://doi.org/10.1109/tcbb.2021.3115489) · [PMID](https://pubmed.ncbi.nlm.nih.gov/34570706/) | 在固定候选药物和数据划分的前提下，比较等权与加权两种设置。 |
| [慢性肾病文献中的方剂组合挖掘](https://doi.org/10.1155/2020/9719872) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32047530/) | 先按处方核对药名与同义词，再比较单味药的出现频次和两味药的共现次数。 |
| [用中医研究案例绘制专家知识地图](https://doi.org/10.1016/s0254-6272(14)60045-5) · [PMID](https://pubmed.ncbi.nlm.nih.gov/24660599/) | 用于整理导师档案时，要单独核实任职时间和指导关系。研究主题相似只能作为检索线索。 |
| [从申报记录抽取中药与疾病关联](https://doi.org/10.3233/978-1-61499-852-5-661) · [PMID](https://pubmed.ncbi.nlm.nih.gov/29678043/) | 区分申报记录中的同现、参考文本的记载和实际患者结局。 |
| [早期中医专家系统如何组织推理](https://doi.org/10.3109/14639239409044719) · [PMID](https://pubmed.ncbi.nlm.nih.gov/7934303/) | 读旧系统时可按概念、规则和推理步骤三层重建一条解释链。 |
| [PRDAGE 怎样表示症状和中药](https://doi.org/10.7717/peerj-cs.2974) · [PMID](https://pubmed.ncbi.nlm.nih.gov/40989309/) | 核对增强数据来自哪个划分，避免同一医案的改写同时出现在训练和测试中。 |
| [CL-MHAD 如何学习多个证候的关联](https://doi.org/10.1016/j.artmed.2026.103388) · [PMID](https://pubmed.ncbi.nlm.nih.gov/41734640/) | 复核是否按患者分组，再看每一种损失函数对多证候样本的影响。 |
| [多任务匹配模型与中医医案推荐](https://doi.org/10.1155/2022/4072563) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35529541/) | 分别记录每个任务的候选集合与相关性标注，避免用一个总分概括不同排序任务。 |
| [支持向量机如何分类糖尿病视网膜病变的证候](https://doi.org/10.18240/ijo.2024.06.02) · [PMID](https://pubmed.ncbi.nlm.nih.gov/38895691/) | 核对特征筛选是否在每个训练折内进行，再看各类别的召回率。 |
| [按时间排列的住院记录与处方预测](https://doi.org/10.2196/35239) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35639469/) | 把输入时间截在待预测处方之前。处方之后的检查与记录不应成为模型线索。 |
| [四诊稀疏特征如何交叉组合](https://doi.org/10.2196/29290) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35384854/) | 应区分没有记录和已明确否认的症状，检查二者在输入矩阵中怎样编码。 |

#### 东亚医籍流传

| 题录 | 值得复查的问题 |
|---|---|
| [从《东医宝鉴》看东亚医学知识如何组织](https://doi.org/10.13081/kjmh.2019.28.591) · [PMID](https://pubmed.ncbi.nlm.nih.gov/31495823/) | 建立主题索引时把原书目录与研究者的分类分别保存。 |
| [北宋本《伤寒论》影抄本的来源争议](https://doi.org/10.3760/cma.j.issn.0255-7053.2011.01.008) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21569698/) | 把藏书人、命名者和抄写者分开登记，保留存疑意见。 |
| [《东医宝鉴》的医学史价值](https://doi.org/10.3831/kpi.2016.19.002) · [PMID](https://pubmed.ncbi.nlm.nih.gov/27280045/) | 对读时先比较目录层级，再核对现代译名是否保留原文的上下位关系。 |
| [清代一部《伤寒论》注本的版本与注释方式](https://doi.org/10.3760/cma.j.cn112155-20240604-00080) · [PMID](https://pubmed.ncbi.nlm.nih.gov/40661001/) | 把原文与注文按片段对齐，允许一个条文对应多段解释。 |
| [民国藏书家的《伤寒论》注本手抄本](https://doi.org/10.3760/cma.j.cn112155-20220915-00125) · [PMID](https://pubmed.ncbi.nlm.nih.gov/39069509/) | 把抄手、原作者、藏书者分别标注，遇到增补文字时记录所在位置。 |
| [寻找宋本《伤寒论》的访书记录](https://doi.org/10.3760/cma.j.issn.0255-7053.2010.01.011) · [PMID](https://pubmed.ncbi.nlm.nih.gov/20403262/) | 同一版本名可能被多次沿用，做目录匹配时需回查收藏地与装帧。 |
| [《伤寒论本旨》的版本考辨](https://doi.org/10.3760/cma.j.issn.0255-7053.2019.01.006) · [PMID](https://pubmed.ncbi.nlm.nih.gov/30970422/) | 丛书刊年和所据底本的年代分别记录，避免误排先后。 |
| [从引文追踪《金匮玉函经》的流传](https://doi.org/10.3760/cma.j.issn.0255-7053.2020.01.005) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32564534/) | 建立引文图时区分直接引述和经其他书转引的文字。 |
| [日本内阁所藏《伤寒论》的版本辨认](https://doi.org/10.3760/cma.j.issn.0255-7053.2010.06.006) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21223704/) | 保留书叶上的异文及作者判断，便于复核版本归属。 |
| [从《伤寒百问》到《活人书》](https://doi.org/10.3760/cma.j.issn.0255-7053.2011.03.010) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21781547/) | 不仅记录新出现的句子，也要保存删除和移动过的段落。 |

#### 证候分类与时间变化

| 题录 | 值得复查的问题 |
|---|---|
| [四诊资料和临床指标如何合并分类](https://doi.org/10.1038/srep09395) · [PMID](https://pubmed.ncbi.nlm.nih.gov/25797918/) | 对照只用四诊和加入其他指标的设置，记录两组样本是否相同。 |
| [血管性轻度认知障碍的证候分类研究](https://doi.org/10.1016/s2095-4964(17)60335-2) · [PMID](https://pubmed.ncbi.nlm.nih.gov/28494849/) | 比较不同标注者的一致性，并保留原始判断和合并后的类别。 |
| [不同年龄组的代谢综合征证候聚类](https://doi.org/10.1155/2020/7854325) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32724328/) | 对照各组人数、变量和聚类数，检查同一名称在不同组中是否有相近含义。 |
| [证素辨识与集合间的映射](https://doi.org/10.1186/s13020-017-0141-1) · [PMID](https://pubmed.ncbi.nlm.nih.gov/28702077/) | 将作者提出的表示方法和已经实测的预测任务区分开。 |
| [以血清蛋白谱研究证候分类](https://doi.org/10.1155/2012/626320) · [PMID](https://pubmed.ncbi.nlm.nih.gov/22693531/) | 核对样本处理批次与标签来源，检查是否另有独立验证集合。 |
| [用聚类和对应分析整理证素组合](https://doi.org/10.3736/jcim20080706) · [PMID](https://pubmed.ncbi.nlm.nih.gov/18601849/) | 分别标出观察特征与研究者给聚类命名的依据。 |
| [缺血性卒中的证候记录如何随时间变化](https://doi.org/10.3736/jcim20090407) · [PMID](https://pubmed.ncbi.nlm.nih.gov/19361363/) | 同一患者的多次观察应共用编号，记录时间与事件时间要分开。 |

核查于 2026-12-27。仅整理公开题录、说明和文件目录。

## English

[Research tasks](../../README_EN.md)

### Do these projects use the same inputs?

| Project and source | What to check |
|---|---|
| [SMGCN Set2Set prescription benchmark](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | A symptom-set to herb-set benchmark. Later projects may change the split, add herb features or use weak labels. Check input equivalence before comparing results. A visible directory does not establish redistribution rights. Record the repository, split and sources of additional features. |
| [SMGCN](https://arxiv.org/abs/2002.08575) · [ICDE 2020](https://doi.org/10.1109/icde48307.2020.00020) | SMGCN models symptom–herb links and co-occurrence within symptoms and herbs. The ICDE 2020 paper and the authors’ Set2Set directory are linked. Use the ICDE 2020 record for the conference citation. The authors also link a Set2Set directory. |
| [HSynGCN · research software](https://doi.org/10.5281/zenodo.23941736) | HSynGCN combines a syndrome hierarchy with IDF weighting. Its documentation distinguishes the original Set2Set files from the study split and added herb features. The authors pool the data and split 80/10/10 with seed 42. Access to the full TCMCase study subset requires a separate request. |
| [MSyn-GCN · research software](https://doi.org/10.5281/zenodo.22710750) · [v1.1.0](https://doi.org/10.5281/zenodo.22700753) | MSyn-GCN uses model-generated pattern labels for multi-graph learning. The submission package describes fixed inputs, weak labels and settings separately from the general repository. The submission package v1.0.0 and general repository v1.1.0 have separate concept DOIs. Cite the chosen tag and check input rights separately. |
| [A Sequential Condition Evolution and Interaction Knowledge Graph Framework for Traditional Chinese Medicine Recommendation](https://doi.org/10.1145/3815178) · [GitHub](https://github.com/jzephyrl/SCEIKG-TCM) | SCEIKG follows changes between visits and uses an interaction graph to represent patient states and herbs. The repository provides examples and a schema without the full ZzzTCM records. Use the ACM online record for the citation. Earlier SCEIKG manuscripts differ in first author or author count. Check results by version. |

Check data rights separately from software licenses. Predictive ranking results do not establish suitability for clinical use.

### Five file inventories for TCM-MKG

Two versions can share a date. Compare the [original series](https://doi.org/10.5281/zenodo.13763952) with the [converted export](https://huggingface.co/datasets/JX-Lab/TCM-MKG/blob/fd0be5fdb7418484781d7e678edc5ffcc5410a06/README.md). The original series lists CC BY-NC 4.0.

| Date | Release | Files listed |
|---|---|---:|
| 2024-09-15 | [10.5281/zenodo.13763953](https://doi.org/10.5281/zenodo.13763953) | 26 |
| 2025-05-13 | [10.5281/zenodo.15395588](https://doi.org/10.5281/zenodo.15395588) | 26 |
| 2026-04-27 | [10.5281/zenodo.19804367](https://doi.org/10.5281/zenodo.19804367) | 30 |
| 2026-10-07 | [10.5281/zenodo.23202804](https://doi.org/10.5281/zenodo.23202804) | 29 |
| 2026-10-07 | [10.5281/zenodo.23202835](https://doi.org/10.5281/zenodo.23202835) | 26 |

Compare DOI-specific file listings. D10_Natural_products.tsv appears in 23202804 but is absent by name in 23202835. A listing alone cannot establish where the contents went.

### Match a transcription to its library copy

Use the catalogue number to find the [Chiba University Library](https://alc.chiba-u.jp/c-arc/koisho/) copy. The second column preserves the Japanese catalogue label. Image counts refer to IIIF canvases for 33 checked records. Verify AI-assisted text against the page. Credit the transcription and library separately and check [image terms](https://kokusho.nijl.ac.jp/page/list-cbul.html).

| Transcription and version | Library label | Images | Reading task |
|---|---|---:|---|
| [Edo ika jinmeiroku · 0.2.0](https://doi.org/10.5281/zenodo.25684063) | [文政版／江戸医家人名録](https://kokusho.nijl.ac.jp/biblio/300055488) | [49](https://kokusho.nijl.ac.jp/biblio/300055488/manifest) | An 1819 Edo directory groups physicians by sound. Test whether vertical columns keep names aligned with specialties. |
| [Shōkan meisūge · 0.2.0](https://doi.org/10.5281/zenodo.25674242) | [傷寒名数解](https://kokusho.nijl.ac.jp/biblio/300055268) | [182](https://kokusho.nijl.ac.jp/biblio/300055268/manifest) | Nakanishi explains terms in the Shanghan Lun through questions and quotations. Pair each gloss with its cited wording. |
| [Shōkanron hōhō saben · 0.2.0](https://doi.org/10.5281/zenodo.25670092) | [傷寒論方法瑣弁](https://kokusho.nijl.ac.jp/biblio/300055227) | [111](https://kokusho.nijl.ac.jp/biblio/300055227/manifest) | Okada combines quoted passages with Japanese explanations across three volumes. Check where each quotation ends. |
| [Isoku hakki · 0.2.0](https://doi.org/10.5281/zenodo.25664672) | [医則発揮](https://kokusho.nijl.ac.jp/biblio/300054932) | [136](https://kokusho.nijl.ac.jp/biblio/300054932/manifest) | Kawazu discusses anatomy, perception and translated works. Compare the terms used in different accounts. |
| [Isō chūkeikō · 0.2.0](https://doi.org/10.5281/zenodo.25656227) | [医宗仲景考](https://kokusho.nijl.ac.jp/biblio/300054539) | [59](https://kokusho.nijl.ac.jp/biblio/300054539/manifest) | Hirata examines writings attributed to Zhang Zhongjing. Keep proposed authorship separate from explicit citations. |
| [Shōkan rokkyōshi · 0.2.0](https://doi.org/10.5281/zenodo.25653627) | [傷寒六経志](https://kokusho.nijl.ac.jp/biblio/300054888) | [72](https://kokusho.nijl.ac.jp/biblio/300054888/manifest) | Kato arranges passages by six channels and discusses historical measures. Compare heading-based retrieval with text search. |
| [Seishū sensei idan bassui · 0.2.0](https://doi.org/10.5281/zenodo.25651917) | [青洲先生医談抜萃](https://kokusho.nijl.ac.jp/biblio/300055392) | [50](https://kokusho.nijl.ac.jp/biblio/300055392/manifest) | The manuscript combines excerpts, appended texts and questions. Attribute each exchange to its speaker. |
| [Seki idan · 0.2.0](https://doi.org/10.5281/zenodo.25649831) | [斥医断](https://kokusho.nijl.ac.jp/biblio/300055444) | [47](https://kokusho.nijl.ac.jp/biblio/300055444/manifest) | Hata quotes Idan before responding. Layout helps distinguish the cited position from the critic's own argument. |
| [Seiseidō itan · 0.2.0](https://doi.org/10.5281/zenodo.25649679) | [生々堂医譚](https://kokusho.nijl.ac.jp/biblio/300054586) | [65](https://kokusho.nijl.ac.jp/biblio/300054586/manifest) | The text records Nakagami's oral teaching and cases as written down by a pupil. Separate speaker, recorder and subject. |
| [Isho Shunpū shōsoku · 0.2.0](https://doi.org/10.5281/zenodo.25649097) | [医書／春風消息](https://kokusho.nijl.ac.jp/biblio/300055446) | [29](https://kokusho.nijl.ac.jp/biblio/300055446/manifest) | A preface in literary Chinese precedes Japanese discussion of medical ethics and family care. Compare language and topic boundaries. |
| [Kakkei ihen · 0.2.0](https://doi.org/10.5281/zenodo.25646319) | [革谿医砭](https://kokusho.nijl.ac.jp/biblio/300054989) | [26](https://kokusho.nijl.ac.jp/biblio/300054989/manifest) | Hirano discusses professional judgement and reading across Japanese, Chinese and Western works. Trace the origin of each view. |
| [Shōkan kō · 0.2.0](https://doi.org/10.5281/zenodo.25465274) | [傷寒考](https://kokusho.nijl.ac.jp/biblio/300055275) | [53](https://kokusho.nijl.ac.jp/biblio/300055275/manifest) | Yamada discusses wording and order in the Shanghan Lun. Index marginal notes, main text and appendix separately. |
| [Sōkan shōkenroku idan · 0.2.1](https://doi.org/10.5281/zenodo.25465202) | [桑韓鏘鏗録医譚](https://kokusho.nijl.ac.jp/biblio/300055465) | [72](https://kokusho.nijl.ac.jp/biblio/300055465/manifest) | Letters and written exchanges document a Korean mission to Japan in 1748. Follow signatures to trace questions across respondents. |
| [Iryakushō · 0.2.0](https://doi.org/10.5281/zenodo.25432549) | [医略抄](https://kokusho.nijl.ac.jp/biblio/300054992) | [40](https://kokusho.nijl.ac.jp/biblio/300054992/manifest) | The work groups quotations by topic and includes parallel notes and kana glosses. Check reading order across the different layers. |
| [Shōkan benjutsu · 0.2.0](https://doi.org/10.5281/zenodo.25432402) | [傷寒弁術](https://kokusho.nijl.ac.jp/biblio/300055543) | [42](https://kokusho.nijl.ac.jp/biblio/300055543/manifest) | Asada discusses revisions to works attributed to Zhang Zhongjing. Compare sentence segmentation with the marks in red ink. |
| [Bōsō ika jinmeiroku · 0.2.0](https://doi.org/10.5281/zenodo.25431467) | [房総医家人名録](https://kokusho.nijl.ac.jp/biblio/300055641) | [29](https://kokusho.nijl.ac.jp/biblio/300055641/manifest) | This regional directory places specialties, locations and names at different positions in each column. Test alignment before extracting people. |
| [Tenpō ikan · 0.2.0](https://doi.org/10.5281/zenodo.25430960) | [天保医鑑](https://kokusho.nijl.ac.jp/biblio/300055495) | [40](https://kokusho.nijl.ac.jp/biblio/300055495/manifest) | This directory includes a handwritten appendix on the Shanghan and Jingui texts. Mark the appendix separately from the roster. |
| [Shōkanron mojikō and Supplement · 0.2.0](https://doi.org/10.5281/zenodo.25430626) | [傷寒論文字攷／傷寒論文字考続](https://kokusho.nijl.ac.jp/biblio/300054849) | [165](https://kokusho.nijl.ac.jp/biblio/300054849/manifest) | Ito examines variant wording and earlier notes in a main text and supplement. Distinguish the printed character from proposed readings. |
| [Kitayama iwa · 0.2.0](https://doi.org/10.5281/zenodo.25429864) | [北山医話](https://kokusho.nijl.ac.jp/biblio/300054994) | [99](https://kokusho.nijl.ac.jp/biblio/300054994/manifest) | Three volumes of essays retain headings and handwritten numbering. Test whether a title query retrieves the right page. |
| [Sonshinjin daii shūgyō kōgi · 0.2.0](https://doi.org/10.5281/zenodo.25428645) | [孫真人大医習業講義](https://kokusho.nijl.ac.jp/biblio/300055458) | [18](https://kokusho.nijl.ac.jp/biblio/300055458/manifest) | Kitamura discusses medical education and variants in the Qianjin Fang. Align lecture passages to the works they cite. |
| [Iji keigen · 0.2.0](https://doi.org/10.5281/zenodo.25427234) | [医事啓源](https://kokusho.nijl.ac.jp/biblio/300055276) | [38](https://kokusho.nijl.ac.jp/biblio/300055276/manifest) | The work compares Chinese and Western medical terminology. Locate translated terms separately in prefaces and main text. |
| [Kotsudo seigo zusetsu · 0.2.0](https://doi.org/10.5281/zenodo.25425062) | [骨度正誤（図説）](https://kokusho.nijl.ac.jp/biblio/300055350) | [40](https://kokusho.nijl.ac.jp/biblio/300055350/manifest) | Diagrams, tables and prose present historical body measurements. Slanting and horizontal labels provide layout tests. |
| [Shokui yōhen (Shokui yōron) · 0.2.0](https://doi.org/10.5281/zenodo.25424760) | [食医要論](https://kokusho.nijl.ac.jp/biblio/300055148) | [57](https://kokusho.nijl.ac.jp/biblio/300055148/manifest) | Food terms are grouped by category and accompanied by Japanese readings. Match headings, names and glosses for multilingual retrieval. |
| [Benseki idan · 0.2.0](https://doi.org/10.5281/zenodo.25422548) | [辨斥医断](https://kokusho.nijl.ac.jp/biblio/300054556) | [58](https://kokusho.nijl.ac.jp/biblio/300054556/manifest) | Tanaka responds to the debate over Idan. Compare the questions, quotations and replies with Seki idan. |
| [Iji kogen · 0.2.0](https://doi.org/10.5281/zenodo.25421599) | [医事古言](https://kokusho.nijl.ac.jp/biblio/300055011) | [53](https://kokusho.nijl.ac.jp/biblio/300055011/manifest) | Excerpts describe medical duties and illness in Chinese classics. Compare catalogue attribution with introductory notes. |
| [Danxi Zhu xiansheng yi'an · 0.2.0](https://doi.org/10.5281/zenodo.25420783) | [丹溪朱先生医案序](https://kokusho.nijl.ac.jp/biblio/300054506) | [56](https://kokusho.nijl.ac.jp/biblio/300054506/manifest) | Cases are grouped by topic across two volumes. Locate case boundaries, descriptions of events and statements of outcome. |
| [Igaku genshi — Pulse Diagnosis and Medical Diagrams in Edo Japan (1728) · 0.2.0](https://doi.org/10.5281/zenodo.25432088) | [医学玄旨](https://kokusho.nijl.ac.jp/biblio/300055451) | [69](https://kokusho.nijl.ac.jp/biblio/300055451/manifest) | The two-volume 1728 work includes pulse terminology and medical diagrams. The edition links text to 69 source images and flags uncertain readings and name variants. Human review of the AI-assisted transcription is incomplete. Scans remain with the library. |
| [Myakugaku shūyō — A Compendium of Pulse Diagnosis by Taki Motoyasu (Preface dated 1795) · 0.2.0](https://doi.org/10.5281/zenodo.25465224) | [脈学輯要](https://kokusho.nijl.ac.jp/biblio/300054564) | [72](https://kokusho.nijl.ac.jp/biblio/300054564/manifest) | This three-part work has a preface dated 1795. The transcription links pulse terms, quotations and editorial notes to source positions. The AI-assisted text retains uncertain readings and does not include the library scans. |
| [Myakuketsu kanryaku (Myakuyaku kanryaku) — A Japanese Guide to Pulse Diagnosis, 1680 · 0.2.0](https://doi.org/10.5281/zenodo.25646808) | [脈訣簡略](https://kokusho.nijl.ac.jp/biblio/300055146) | [22](https://kokusho.nijl.ac.jp/biblio/300055146/manifest) | The 1680 guide combines Chinese characters and katakana. The edition preserves the catalog and opening titles and locates both sides of an inserted slip. The AI-assisted transcription has not been fully proofread. Scans are separate. |
| [Chūkei jūnihō kō · 0.2.0](https://doi.org/10.5281/zenodo.25419493) | [仲景十二法考](https://kokusho.nijl.ac.jp/biblio/300055425) | [23](https://kokusho.nijl.ac.jp/biblio/300055425/manifest) | Study Gonda Naosuke’s twelve categories of Zhang Zhongjing’s methods. The AI-assisted transcription needs human proofreading against 23 source frames. |
| [Shōkan Kinki yakuhō bunryōkō · 0.2.0](https://doi.org/10.5281/zenodo.25426538) | [傷寒／金匱薬方分量考](https://kokusho.nijl.ac.jp/biblio/300055052) | [69](https://kokusho.nijl.ac.jp/biblio/300055052/manifest) | This 1812 work explores historical measures through illustrations and Japanese reading marks. The AI-assisted text needs human proofreading against 69 source frames. |
| [Tenbun ian, 1773 edition, column-aligned transcription · 0.2.0](https://doi.org/10.5281/zenodo.25650477) | [天文医案](https://kokusho.nijl.ac.jp/biblio/300055487) | [70](https://kokusho.nijl.ac.jp/biblio/300055487/manifest) | The transcription aligns 70 views of the 1773 casebook with column readings and corrections for comparison of kana, marginal glosses and editorial changes. |
| [Chisokusai iben, transcription of a white-on-black facsimile · 0.2.0](https://doi.org/10.5281/zenodo.25646435) | [知足斎医弁](https://kokusho.nijl.ac.jp/biblio/300054999) | [16](https://kokusho.nijl.ac.jp/biblio/300054999/manifest) | The transcription aligns 16 views of a medical essay with inscriptions and variant forms. The catalogue, title leaf and main text use different titles. |

### Thirty methodological and historical studies

#### Graphs, ranking and prediction

| Study | Reading check |
|---|---|
| [Knowledge-Based Recurrent Neural Network for TCM Cerebral Palsy Diagnosis](https://doi.org/10.1155/2022/7708376) · [PMID](https://pubmed.ncbi.nlm.nih.gov/36276852/) | Compare performance without the graph to isolate the contribution of terminology links. |
| [Knowledge discovery of Dao-di herbs based on traditional experience and literature data](https://doi.org/10.19540/j.cnki.cjcmm.20190727.101) · [PMID](https://pubmed.ncbi.nlm.nih.gov/33350258/) | Track the source of each morphological, microscopic and ecological observation separately. |
| [A KG-Enhanced Multi-Graph Neural Network for Attentive Herb Recommendation](https://doi.org/10.1109/tcbb.2021.3115489) · [PMID](https://pubmed.ncbi.nlm.nih.gov/34570706/) | Fix the candidate vocabulary and split when comparing uniform weights with learned attention. |
| [Data Mining-Based Analysis of Chinese Medicinal Herb Formulae in Chronic Kidney Disease Treatment](https://doi.org/10.1155/2020/9719872) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32047530/) | Resolve synonyms per formula before comparing individual frequencies with pair counts. |
| [Expert knowledge maps for knowledge management: a case study in Traditional Chinese Medicine research](https://doi.org/10.1016/s0254-6272(14)60045-5) · [PMID](https://pubmed.ncbi.nlm.nih.gov/24660599/) | Verify appointments and supervision independently of topic similarity in an expert map. |
| [An Automated Technique to Construct a Knowledge Base of Traditional Chinese Herbal Medicine for Cancers: An Exploratory Study for Breast Cancer](https://doi.org/10.3233/978-1-61499-852-5-661) · [PMID](https://pubmed.ncbi.nlm.nih.gov/29678043/) | Keep co-occurrence in claims separate from textual mentions and patient outcomes. |
| [Design and development of an expert system to assist diagnosis and treatment of chronic hepatitis using traditional Chinese medicine](https://doi.org/10.3109/14639239409044719) · [PMID](https://pubmed.ncbi.nlm.nih.gov/7934303/) | Trace a worked example across the concepts, rules and inference steps described in the paper. |
| [PRDAGE: a prescription recommendation framework for traditional Chinese medicine based on data augmentation and multi-graph embedding](https://doi.org/10.7717/peerj-cs.2974) · [PMID](https://pubmed.ncbi.nlm.nih.gov/40989309/) | Check that augmented versions of a case remain within its original training split. |
| [CL-MHAD: Contrastive Learning-based Multi-Hypergraph Aggregation and Diffusion model for prescription recommendation](https://doi.org/10.1016/j.artmed.2026.103388) · [PMID](https://pubmed.ncbi.nlm.nih.gov/41734640/) | Check patient grouping before assessing the loss components on cases with multiple patterns. |
| [An Improved Multitask Learning Model with Matching Network and Its Application in Traditional Chinese Medicine Syndrome Recommendation](https://doi.org/10.1155/2022/4072563) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35529541/) | Record the candidate set and relevance labels separately for each ranking task. |
| [HHO optimized support vector machine classifier for traditional Chinese medicine syndrome differentiation of diabetic retinopathy](https://doi.org/10.18240/ijo.2024.06.02) · [PMID](https://pubmed.ncbi.nlm.nih.gov/38895691/) | Check whether feature selection occurred inside training folds and examine recall by class. |
| [Transformer- and Generative Adversarial Network-Based Inpatient Traditional Chinese Medicine Prescription Recommendation: Development Study](https://doi.org/10.2196/35239) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35639469/) | Audit the prediction cutoff to exclude observations recorded after the prescription. |
| [A Traditional Chinese Medicine Syndrome Classification Model Based on Cross-Feature Generation by Convolution Neural Network: Model Development and Validation](https://doi.org/10.2196/29290) · [PMID](https://pubmed.ncbi.nlm.nih.gov/35384854/) | Check the encoding of missing observations against explicit negative findings. |

#### East Asian medical texts

| Study | Reading check |
|---|---|
| [Text and Practice in East Asian Medicine: The Structure of East Asian Medical Knowledge Examined by Donguibogam Currents in Contemporary South Korea](https://doi.org/10.13081/kjmh.2019.28.591) · [PMID](https://pubmed.ncbi.nlm.nih.gov/31495823/) | Preserve the historical contents list alongside the researcher's topic classification. |
| [Differential textural research on fabricator of the facsimile handwritten copy of Northern Song edition of Shang han lun](https://doi.org/10.3760/cma.j.issn.0255-7053.2011.01.008) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21569698/) | Distinguish the collector, the person naming a copy and the copyist, recording uncertain attributions. |
| [Historical Medical Value of Donguibogam](https://doi.org/10.3831/kpi.2016.19.002) · [PMID](https://pubmed.ncbi.nlm.nih.gov/27280045/) | Compare the hierarchy of headings before aligning translated terms with historical categories. |
| [Examining Shang Han Zheng Jie using the method of philology](https://doi.org/10.3760/cma.j.cn112155-20240604-00080) · [PMID](https://pubmed.ncbi.nlm.nih.gov/40661001/) | Allow a passage to align with several fragments of commentary. |
| [A Bibliophile in Shandong Province in the Republic of China Zhuang Enze and His Handwritten Copy of Shang Han Lun Xuan Zhu ( Annotation of Treatise on Febrile Diseases )](https://doi.org/10.3760/cma.j.cn112155-20220915-00125) · [PMID](https://pubmed.ncbi.nlm.nih.gov/39069509/) | Label the author, copyist and collector separately and locate any additions on the page. |
| [The activity of searching for books of Shang Han Lun (Treatise on Cold Pathogenic Diseases) of the Song edition](https://doi.org/10.3760/cma.j.issn.0255-7053.2010.01.011) · [PMID](https://pubmed.ncbi.nlm.nih.gov/20403262/) | Check holdings and physical descriptions before treating a recurring edition label as a match. |
| [The evidential research on the versions of Shanghan Lun Ben Zhi ](https://doi.org/10.3760/cma.j.issn.0255-7053.2019.01.006) · [PMID](https://pubmed.ncbi.nlm.nih.gov/30970422/) | Keep the date of a collection distinct from the date of its source edition. |
| [A textual research on the spreading of Jin Gui Yu Han Jing ](https://doi.org/10.3760/cma.j.issn.0255-7053.2020.01.005) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32564534/) | Identify direct quotations separately from passages copied through an intermediate source. |
| [The Shanghan Lun held by the cabinet of Japan is not Zhao Kaimei's original edition](https://doi.org/10.3760/cma.j.issn.0255-7053.2010.06.006) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21223704/) | Store the variant readings separately from the author's proposed attribution. |
| [Development of Zhu Gong' thought on cold pathogenic diseases from Shanghan Baiwen to Huorenshu](https://doi.org/10.3760/cma.j.issn.0255-7053.2011.03.010) · [PMID](https://pubmed.ncbi.nlm.nih.gov/21781547/) | Track removed and relocated passages as well as additions. |

#### Pattern classification over time

| Study | Reading check |
|---|---|
| [Integrating clinical indexes into four-diagnostic information contributes to the Traditional Chinese Medicine (TCM) syndrome diagnosis of chronic hepatitis B](https://doi.org/10.1038/srep09395) · [PMID](https://pubmed.ncbi.nlm.nih.gov/25797918/) | Check that both input settings use the same participants before comparing classifiers. |
| [Identification and classification of traditional Chinese medicine syndrome types among senior patients with vascular mild cognitive impairment using latent tree analysis](https://doi.org/10.1016/s2095-4964(17)60335-2) · [PMID](https://pubmed.ncbi.nlm.nih.gov/28494849/) | Retain individual labels and merged classes to assess agreement between annotators. |
| [Factor and Cluster Analysis for TCM Syndromes of Real-World Metabolic Syndrome at Different Age Stage](https://doi.org/10.1155/2020/7854325) · [PMID](https://pubmed.ncbi.nlm.nih.gov/32724328/) | Compare group sizes, variables and cluster counts before matching category names across age groups. |
| [A research on syndrome element differentiation based on phenomenology and mathematical method](https://doi.org/10.1186/s13020-017-0141-1) · [PMID](https://pubmed.ncbi.nlm.nih.gov/28702077/) | Separate the proposed representation from tasks with empirical validation. |
| [Classification of Traditional Chinese Medicine Syndromes in Patients with Chronic Hepatitis B by SELDI-Based ProteinChip Analysis](https://doi.org/10.1155/2012/626320) · [PMID](https://pubmed.ncbi.nlm.nih.gov/22693531/) | Review batch effects and the source of labels and look for a separate validation cohort. |
| [Laws of syndrome element combination in stable angina pectoris: a study based on cluster analysis and corresponding-correlation analysis](https://doi.org/10.3736/jcim20080706) · [PMID](https://pubmed.ncbi.nlm.nih.gov/18601849/) | Distinguish observed variables from the rationale for naming each cluster. |
| [Dynamic changes in traditional Chinese medicine syndromes in patients with ischemic stroke treated by acupuncture](https://doi.org/10.3736/jcim20090407) · [PMID](https://pubmed.ncbi.nlm.nih.gov/19361363/) | Link repeated observations by person and keep documentation time separate from event time. |

Checked 2026-12-27 against public bibliographic records, descriptions and file inventories.
