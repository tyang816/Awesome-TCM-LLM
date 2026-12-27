# 中医古籍与处方挖掘，先看统计单位

[English](#english) · [回到研究任务](../../README.md)

**一则医案、一次就诊、一张方、一味药要分别计数。** 同一医案可能有几次就诊，同一首方里也可能有多味药。先给每层记录留编号，再决定按哪一层去重。

### 先核对专题中的 N

在 [TCM Index 总目录](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) 下逐项核对了 11 份专题的中文方法说明。表中 N 来自发布方。不同专题可能重叠，不能相加推算病例数。平台标注 CC BY 4.0，使用原始文献还需核实各自授权。

| 专题与来源 | 报告中的 N | 统计单位 | 版本与方法 |
|---|---:|---|---|
| [中药与 CYP2D6、非甾体抗炎药的相关文献](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e) | 1,500 | 药材条目 | [0fffcccfc](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e/blob/0fffcccfc9c6f7ba075e530c8ec7dc4084fb3cb3/03_review_paper_zh.md) |
| [产后病与脾相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849) | 1,499 | 证候条目 | [28082cbda](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849/blob/28082cbda6d1a93a7d9dbd460f121cb717971c57/03_review_paper_zh.md) |
| [外感热病与肺相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c) | 1,487 | 证候条目 | [0bbaf36b4](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c/blob/0bbaf36b469a949f2f9c411748ebc12453adea90/03_review_paper_zh.md) |
| [归大肠经的寒性药物](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531) | 1,476 | 药材条目 | [9efe81d80](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531/blob/9efe81d806a17123e074c461f74bb8d2d7b13454/03_review_paper_zh.md) |
| [经络病证与药物配对](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f) | 1,474 | 证候条目 | [2ae9df989](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f/blob/2ae9df989506b39a700efc2f0fc0494a805f0247/03_review_paper_zh.md) |
| [虚实夹杂证与肝相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc) | 1,465 | 证候条目 | [8f966f121](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc/blob/8f966f121c64bbcfbd9bf938f00448ed89cc4628/03_review_paper_zh.md) |
| [中药与 CYP3A4、口服降糖药](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0002-cyp-oral-antidiabetic-herb-n1461-ecfc6e) | 1,461 | 药材条目 | [488b39815](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0002-cyp-oral-antidiabetic-herb-n1461-ecfc6e/blob/488b398158b94f08289c38f5047520c3ae4bd1e5/03_review_paper_zh.md) |
| [肺系病证与气阴两虚证](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn2-0001-lung-yin-deficiency-case-n1446-ee35cd) | 1,446 | 证候条目 | [149cd76ce](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn2-0001-lung-yin-deficiency-case-n1446-ee35cd/blob/149cd76ce6de55546a930e0b4d0308865a93b906/03_review_paper_zh.md) |
| [脏腑病证与胃相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0005-stomach-involved-zang-syndromes-n1442-22bdc3) | 1,442 | 证候条目 | [5cccab077](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0005-stomach-involved-zang-syndromes-n1442-22bdc3/blob/5cccab077c09e8587f46f4aea146775c48d121b9/03_review_paper_zh.md) |
| [心系病证与心相关证候](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0006-heart-involved-cardiac-tcm-n1440-b6252e) | 1,440 | 证候条目 | [722ef9906](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0006-heart-involved-cardiac-tcm-n1440-b6252e/blob/722ef99062308094197c387e23d0b193c3f3734c/03_review_paper_zh.md) |
| [清热、活血、解表方剂](https://huggingface.co/datasets/TCMINDEX/tcm-index-f5-0001-qingre-huoxue-jiebiao-formulas-n1437-f68327) | 1,437 | 方剂 | [bc84a3ddc](https://huggingface.co/datasets/TCMINDEX/tcm-index-f5-0001-qingre-huoxue-jiebiao-formulas-n1437-f68327/blob/bc84a3ddc0eb84f0136567efc1efa9f1c629141d/03_review_paper_zh.md) |

### 19 篇研究如何选

#### 先识别文本、书目与异名

| 研究与题录 | 阅读时核对什么 |
|---|---|
| [古医书的鳌头版式与上下栏关系](https://doi.org/10.3760/cma.j.cn112155-20250614-00093) · [PMID 41644463](https://pubmed.ncbi.nlm.nih.gov/41644463/) | 做古籍识别时先标记上下栏，再按书页还原阅读顺序，以免把批注拼进正文。 |
| [《黄帝内经》成书年代与版本辨析](https://doi.org/10.3760/cma.j.issn.0255-7053.2017.03.009) · [PMID 28810350](https://pubmed.ncbi.nlm.nih.gov/28810350/) | 整理语料时把目录著录、实存底本和作者推定的年代分栏。成书说法应标明出处。 |
| [从《本草图经》追索佚失医书](https://doi.org/10.3760/cma.j.cn112155-20201229-00204) · [PMID 33794580](https://pubmed.ncbi.nlm.nih.gov/33794580/) | 引用网络中应区分现存引文、作者考证的书名和仍未找到的原书。 |
| [黄柏在本草和古方中的名称与来源](https://doi.org/10.19540/j.cnki.cjcmm.20190909.101) · [PMID 31872676](https://pubmed.ncbi.nlm.nih.gov/31872676/) | 归并药名时应保留原称与文献年代。先检查基原，再决定能否共用一个标识。 |
| [蒙古医药经典方的文献源流](https://doi.org/10.19540/j.cnki.cjcmm.20210427.501) · [PMID 34738412](https://pubmed.ncbi.nlm.nih.gov/34738412/) | 用于跨传统检索时，应保留原书所属医学传统、方名原文和译名，避免仅按汉译词合并。 |
| [从地方志考证木瓜历史产区](https://doi.org/10.19540/j.cnki.cjcmm.20240716.101) · [PMID 39701777](https://pubmed.ncbi.nlm.nih.gov/39701777/) | 做地名识别时同时记录原地名、方志版本和现代地名的匹配依据。 |
| [古籍中银屑病相关术语如何检索](https://doi.org/10.1016/j.ctim.2015.12.014) · [PMID 27062949](https://pubmed.ncbi.nlm.nih.gov/27062949/) | 做古今病名对照时，保留候选词和核读后纳入的条文，便于检查误检和漏检。 |

#### 把条文转成可比较的记录

| 研究与题录 | 阅读时核对什么 |
|---|---|
| [先秦至晚清吞咽障碍针灸选穴的文献挖掘](https://doi.org/10.13703/j.0255-2930.20190708-k0001) · [PMID 32869602](https://pubmed.ncbi.nlm.nih.gov/32869602/) | 复核时按处方保留来源书名。同一段文字被后世转引，会改变组合出现次数。 |
| [心痛与胸痹等古籍词条的选穴整理](https://doi.org/10.13702/j.1000-0607.170940) · [PMID 30585460](https://pubmed.ncbi.nlm.nih.gov/30585460/) | 保存原始检索词和研究采用的现代疾病分类，便于复查哪些条文被纳入。 |
| [后溪穴配伍的隐结构模型](https://doi.org/10.13702/j.1000-0607.20210134) · [PMID 35616422](https://pubmed.ncbi.nlm.nih.gov/35616422/) | 若要对照普通共现网络，先让两种方法使用同一批条文和同一套穴名。 |
| [古籍中的承山穴记载与分类](https://doi.org/10.13702/j.1000-0607.20210777) · [PMID 36301172](https://pubmed.ncbi.nlm.nih.gov/36301172/) | 抽取实体时应保留禁忌所在的句子，单看穴名和病名的同现很容易丢掉否定语义。 |
| [《针灸甲乙经》和《针灸大成》的腰痛条文对读](https://doi.org/10.13702/j.1000-0607.1803016) · [PMID 32144913](https://pubmed.ncbi.nlm.nih.gov/32144913/) | 比较两部书时应把书名留在数据里。分书统计，才能看出同一症状的记录有何不同。 |
| [古代经典名方功效与主治的考证原则](https://doi.org/10.19540/j.cnki.cjcmm.20201216.501) · [PMID 33982490](https://pubmed.ncbi.nlm.nih.gov/33982490/) | 做标注集时把原句、释义和判断依据同时保存，让复核者能够逐条回看。 |
| [大建中汤的异名和版本考证](https://doi.org/10.19540/j.cnki.cjcmm.20210804.301) · [PMID 36046891](https://pubmed.ncbi.nlm.nih.gov/36046891/) | 同名处方跨书出现时应保留卷页与文字差异，避免把多次转引误当成多个独立来源。 |

#### 分析处方与证候

| 研究与题录 | 阅读时核对什么 |
|---|---|
| [CHDSC 如何从文献识别方剂中的核心药物](https://doi.org/10.1155/2020/1862168) · [PMID 32952598](https://pubmed.ncbi.nlm.nih.gov/32952598/) | 复现实验可分别去掉字形、拼音或网络特征，观察候选排序怎样变化。网络位置不能单独证明疗效。 |
| [经典方组成药物的频繁项集分析](https://doi.org/10.1007/s11655-012-1090-2) · [PMID 22610955](https://pubmed.ncbi.nlm.nih.gov/22610955/) | 复现时写清一条交易记录如何对应一张方，以及同名异方如何区分。 |
| [痴呆相关古医案的处方整理与关联挖掘](https://doi.org/10.19540/j.cnki.cjcmm.20180419.004) · [PMID 30200744](https://pubmed.ncbi.nlm.nih.gov/30200744/) | 医案和处方要分开编号。一则医案可能记录多次用药，按病例和按处方汇总会得到不同分母。 |
| [糖尿病研究中的证候分类与主题建模](https://doi.org/10.3389/fendo.2021.728032) · [PMID 35002950](https://pubmed.ncbi.nlm.nih.gov/35002950/) | 文献中一个证候被提及的次数，和试验中符合该证候的人数要分开报告。 |
| [冠心病相关中医处方的文献挖掘流程](https://doi.org/10.1097/md.0000000000047570) · [PMID 41686613](https://pubmed.ncbi.nlm.nih.gov/41686613/) | 跨库汇总前先按文献和医案两层去重，记录同一病例是否经多篇论文报道。 |

只整理公开题录和阅读方法。表中统计和关联不构成用药依据。核对日期 2026-12-27。

## English

[Research tasks](../../README_EN.md)

**Count cases, visits, prescriptions and ingredients separately.** One case can include several visits. Several ingredients can occur in one prescription. Keep an identifier at each level before deduplication.

### What the reports count

The table follows the methods in 11 [TCM Index](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) reports. Publisher counts may overlap and cannot be summed as patients. The host lists CC BY 4.0. Verify underlying source rights separately.

| Topic and source | Reported N | Unit | Revision and methods |
|---|---:|---|---|
| [Literature on herbs, CYP2D6 and NSAIDs](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e) | 1,500 | herb entries | [0fffcccfc](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e/blob/0fffcccfc9c6f7ba075e530c8ec7dc4084fb3cb3/03_review_paper_zh.md) |
| [Postpartum conditions and spleen-related patterns](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849) | 1,499 | pattern entries | [28082cbda](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849/blob/28082cbda6d1a93a7d9dbd460f121cb717971c57/03_review_paper_zh.md) |
| [External heat disorders and lung-related patterns](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c) | 1,487 | pattern entries | [0bbaf36b4](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c/blob/0bbaf36b469a949f2f9c411748ebc12453adea90/03_review_paper_zh.md) |
| [Cold-natured herbs associated with the large intestine channel](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531) | 1,476 | herb entries | [9efe81d80](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531/blob/9efe81d806a17123e074c461f74bb8d2d7b13454/03_review_paper_zh.md) |
| [Meridian patterns and herb pairing](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f) | 1,474 | pattern entries | [2ae9df989](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f/blob/2ae9df989506b39a700efc2f0fc0494a805f0247/03_review_paper_zh.md) |
| [Mixed deficiency and excess patterns with liver involvement](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc) | 1,465 | pattern entries | [8f966f121](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc/blob/8f966f121c64bbcfbd9bf938f00448ed89cc4628/03_review_paper_zh.md) |
| [Herb entries indexed by CYP3A4 and oral antidiabetics](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0002-cyp-oral-antidiabetic-herb-n1461-ecfc6e) | 1,461 | herb entries | [488b39815](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb3-0002-cyp-oral-antidiabetic-herb-n1461-ecfc6e/blob/488b398158b94f08289c38f5047520c3ae4bd1e5/03_review_paper_zh.md) |
| [Lung patterns and dual qi and yin deficiency](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn2-0001-lung-yin-deficiency-case-n1446-ee35cd) | 1,446 | pattern entries | [149cd76ce](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn2-0001-lung-yin-deficiency-case-n1446-ee35cd/blob/149cd76ce6de55546a930e0b4d0308865a93b906/03_review_paper_zh.md) |
| [Organ patterns involving the stomach](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0005-stomach-involved-zang-syndromes-n1442-22bdc3) | 1,442 | pattern entries | [5cccab077](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0005-stomach-involved-zang-syndromes-n1442-22bdc3/blob/5cccab077c09e8587f46f4aea146775c48d121b9/03_review_paper_zh.md) |
| [Heart-related patterns](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0006-heart-involved-cardiac-tcm-n1440-b6252e) | 1,440 | pattern entries | [722ef9906](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0006-heart-involved-cardiac-tcm-n1440-b6252e/blob/722ef99062308094197c387e23d0b193c3f3734c/03_review_paper_zh.md) |
| [Formulas indexed by heat clearing, blood activation and exterior release](https://huggingface.co/datasets/TCMINDEX/tcm-index-f5-0001-qingre-huoxue-jiebiao-formulas-n1437-f68327) | 1,437 | formulas | [bc84a3ddc](https://huggingface.co/datasets/TCMINDEX/tcm-index-f5-0001-qingre-huoxue-jiebiao-formulas-n1437-f68327/blob/bc84a3ddc0eb84f0136567efc1efa9f1c629141d/03_review_paper_zh.md) |

### Nineteen studies by research question

#### Text layout, provenance and names

| Study and record | Reading check |
|---|---|
| [Examining 'Ao Tou' format in ancient traditional Chinese medical texts](https://doi.org/10.3760/cma.j.cn112155-20250614-00093) · [PMID 41644463](https://pubmed.ncbi.nlm.nih.gov/41644463/) | Mark the two sections before OCR and preserve page order so commentary stays separate from the main text. |
| [Analysis of compiling date of Huang di nei jing ( Huangdi ' s Internal Classic )](https://doi.org/10.3760/cma.j.issn.0255-7053.2017.03.009) · [PMID 28810350](https://pubmed.ncbi.nlm.nih.gov/28810350/) | Track catalogue records, surviving editions and proposed dates independently. Attribute dating hypotheses to the paper. |
| [Textual research on lost ancient Chinese medical books in Bencao Tujing ](https://doi.org/10.3760/cma.j.cn112155-20201229-00204) · [PMID 33794580](https://pubmed.ncbi.nlm.nih.gov/33794580/) | A citation graph can distinguish the surviving excerpt, the inferred title and the unavailable source work. |
| [Textual research of "Huangbo" in classical prescriptions](https://doi.org/10.19540/j.cnki.cjcmm.20190909.101) · [PMID 31872676](https://pubmed.ncbi.nlm.nih.gov/31872676/) | Keep the historical spelling and date. Resolve the botanical source before merging identifiers. |
| [Textual research on classical prescriptions in Mongolian medicine](https://doi.org/10.19540/j.cnki.cjcmm.20210427.501) · [PMID 34738412](https://pubmed.ncbi.nlm.nih.gov/34738412/) | Preserve the medical tradition, original formula name and translation when indexing across languages. |
| [Textual research on ancient geo-authentic producing areas of Chaenomeles speciosa based on literature and historical records from materia medica and local chronicles](https://doi.org/10.19540/j.cnki.cjcmm.20240716.101) · [PMID 39701777](https://pubmed.ncbi.nlm.nih.gov/39701777/) | Record the historical place name, gazetteer edition and evidence for any mapping to a current locality. |
| [Terms referring to psoriasis vulgaris in the classical Chinese medicine literature: a systematic analysis](https://doi.org/10.1016/j.ctim.2015.12.014) · [PMID 27062949](https://pubmed.ncbi.nlm.nih.gov/27062949/) | Keep both candidate terms and accepted descriptions to audit false matches and omissions. |

#### Turning passages into comparable records

| Study and record | Reading check |
|---|---|
| [Acupoint selection rules of neurogenic dysphagia treated with acupuncture and moxibustion in ancient times](https://doi.org/10.13703/j.0255-2930.20190708-k0001) · [PMID 32869602](https://pubmed.ncbi.nlm.nih.gov/32869602/) | Keep the book of origin for each prescription and check whether later quotations repeat earlier passages. |
| [Data-mining-revealed Regularities of Application of Meridian Acupoints for Coronary Heart Disease in Ancient Chinese Medical Literature](https://doi.org/10.13702/j.1000-0607.170940) · [PMID 30585460](https://pubmed.ncbi.nlm.nih.gov/30585460/) | Retain the search terms and the study's modern disease category as separate fields for inclusion checks. |
| [Analysis on combination regularities of Houxi (SI3) in ancient times of China based on latent structure model](https://doi.org/10.13702/j.1000-0607.20210134) · [PMID 35616422](https://pubmed.ncbi.nlm.nih.gov/35616422/) | Use the same excerpts and point vocabulary when comparing the latent model with a co-occurrence network. |
| [Biblio-metrology analysis on clinical application of Chengshan (BL57) in ancient Chinese medical literature](https://doi.org/10.13702/j.1000-0607.20210777) · [PMID 36301172](https://pubmed.ncbi.nlm.nih.gov/36301172/) | Carry the original sentence into extraction so a caution is distinguishable from a positive association. |
| [Knowledge structure of lumbago's symptoms and employed acupoints in book A-B Classic of Acupuncture and Moxibustion and Compendium of Acupuncture and Moxibustion based on Weka preprocessing association rules](https://doi.org/10.13702/j.1000-0607.1803016) · [PMID 32144913](https://pubmed.ncbi.nlm.nih.gov/32144913/) | Keep a separate source field and compare associations within each book before pooling the passages. |
| [Textual research principles and suggestions on function and indication of ancient classical formulas](https://doi.org/10.19540/j.cnki.cjcmm.20201216.501) · [PMID 33982490](https://pubmed.ncbi.nlm.nih.gov/33982490/) | Store the passage, interpretation and evidence together so annotators can review disagreements. |
| [Textual research on classical famous prescription Dajianzhong Decoction](https://doi.org/10.19540/j.cnki.cjcmm.20210804.301) · [PMID 36046891](https://pubmed.ncbi.nlm.nih.gov/36046891/) | Keep page references and textual variants so a copied passage can be identified across editions. |

#### Mining formulas and patterns

| Study and record | Reading check |
|---|---|
| [A Semantic Analysis and Community Detection-Based Artificial Intelligence Model for Core Herb Discovery from the Literature: Taking Chronic Glomerulonephritis Treatment as a Case Study](https://doi.org/10.1155/2020/1862168) · [PMID 32952598](https://pubmed.ncbi.nlm.nih.gov/32952598/) | Compare rankings with and without character, pinyin or graph features. Network centrality alone cannot establish efficacy. |
| [Study of the distribution patterns of the constituent herbs in classical Chinese medicine prescriptions treating respiratory disease by data mining methods](https://doi.org/10.1007/s11655-012-1090-2) · [PMID 22610955](https://pubmed.ncbi.nlm.nih.gov/22610955/) | Specify how one prescription becomes a transaction and how different formulas sharing a name are identified. |
| [Analysis on medication rules for treatment of dementia by ancient physicians based on data mining methods](https://doi.org/10.19540/j.cnki.cjcmm.20180419.004) · [PMID 30200744](https://pubmed.ncbi.nlm.nih.gov/30200744/) | Assign case and formula identifiers separately so successive prescriptions can be counted at either level. |
| [Syndrome Differentiation and Treatment Regularity in Traditional Chinese Medicine for Type 2 Diabetes: A Text Mining Analysis](https://doi.org/10.3389/fendo.2021.728032) · [PMID 35002950](https://pubmed.ncbi.nlm.nih.gov/35002950/) | Count textual mentions independently from trial participants assigned to a pattern. |
| [Medication patterns and therapeutic strategies in Traditional Chinese Medicine for coronary heart disease: A text mining analysis of clinical literature](https://doi.org/10.1097/md.0000000000047570) · [PMID 41686613](https://pubmed.ncbi.nlm.nih.gov/41686613/) | Deduplicate publications and cases separately and check whether the same case appears in multiple papers. |

Public bibliography and reading notes only. Frequencies and associations do not support treatment decisions. Checked 2026-12-27.
