# 术语识别与信息提取

[全部方向](Papers.md) · [English](Papers-extract_EN.md) · [主站案例](https://tcmlm.cn/topics/entity-recognition/)

35 条记录。点年份定位，展开看来源。题名与作者请以论文或项目发布页为准。

[2026 · 9](#year-2026) · [2025 · 11](#year-2025) · [2024 · 11](#year-2024) · [2023 · 4](#year-2023)

<a name="year-2026"></a>

<details>
<summary>2026 · 9</summary>

- [*J Vis Exp*] **Source-Audited Mining and Visualization of Real-World Traditional Chinese Medicine Case Records Using Hegan Jianpi Formula** 作者用 555 次符合条件的处方就诊演示数据清理和可视化流程，保留原文与规范术语的对应关系，并核查统计数字的来源。 [[DOI](https://doi.org/10.3791/73716)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42813671/)] [[Europe PMC](https://europepmc.org/article/MED/42813671)]
- [*中国科学数据*] **TMIP_ED：藏医药古籍实体数据集** 研究从 100 部藏医药文献中抽取候选术语，结合混合自适应分词和人工筛选，形成含 34,601 条术语的 TMIP_ED。论文第 15 页分别列出论文与数据集的引文。 [[DOI](https://doi.org/10.11922/11-6035.csd.2025.0226.zh)] [[原刊](https://www.sciengine.com/doi/10.11922/11-6035.csd.2025.0226.zh)] [[配套数据](https://doi.org/10.57760/sciencedb.36239)]
- [*世界科学技术-中医药现代化*] **面向中医药复杂文本的生成式命名实体识别框架与指令微调机制研究** 夏舒淇等比较结构化指令和带推理的指令，让模型在临床文本中找出指定实体，并引入 TCM-BERT 评估语义相似度。 [中国中医科学院中医药信息研究所] [[论文首页](https://www.sciengine.com/cfs/files/pdfs/view/1674-3849/FD6B29B0BCBA4D56AB5FAAA4D31E3ADD.pdf#page=1)] [[DOI](https://doi.org/10.11842/wst.20250327010)] [[当期目录](https://coaa.istic.ac.cn/openjournal/periodical/sjkxjs-zyxdh?activeIssue=004&activeYear=2026&page=4&prePage=1&titleAuthor=)]
- [*Scientific Reports*] **Knowledge distillation for named entity recognition in traditional chinese medicine** 研究把教师模型学到的术语信息传给较小的模型。在作者构建的 StudentDataset 上，TBTC 的 F1 达到 77.01%，比未蒸馏的同一模型高 6.67 个百分点。 [[DOI](https://doi.org/10.1038/s41598-026-56313-y)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42259864/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13490540/)]
- [*Artificial Intelligence in Medicine*] **A Character-level Convolutional Recurrent Interaction Network for joint traditional Chinese medicine clinical named entity recognition and relation extraction** 模型一边标出四诊记录里的术语，一边判断术语间的关系。论文分别用了 NYT 和 TCM-cases 两套数据，只有后一套对应中医医案。 [[DOI](https://doi.org/10.1016/j.artmed.2026.103372)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41707487/)]
- [*SSRN*] **Research on entity recognition of Chinese medical case text for stroke disease by integrating data enhancement and loss weighting** 预印本比较了 16 种组合。作者报告，扩充样本并提高少数类别权重后，最佳组合的宏平均 F1 为 87.88%。 [[DOI](https://doi.org/10.2139/ssrn.5940882)] [[SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5940882)]
- [*proceedings-article*] **Named Entity Recognition in Traditional Chinese medicine Literature Data for Obesity Based on Large Language Models** 在中医肥胖文献实体识别上，经多轮提示优化的DeepSeek-R1在测试集F1达到0.927。 [Hubei University of Chinese Medicine] [[DOI](https://doi.org/10.1145/3833450.3833478)]
- [*Applied Intelligence*] **KDC-NER** 知识引导数据增强+大模型微调的中医嵌套命名实体识别框架 [江西中医药大学] [[DOI](https://doi.org/10.1007/s10489-026-07095-3)]
- [*Journal of Biomedical Semantics*] **From narrative evidence to computable knowledge: a decision-relevant corpus for medicinal herb-disease relationships** 三名传统医学专家从摘要中筛选直接说明关系的句子，标出 5,119 次药材提及和 6,621 次疾病提及。仅在同一篇摘要中出现的两个名称，还不能据此判断存在关系。 [[DOI](https://doi.org/10.1186/s13326-026-00355-8)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42129926/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13352773/)]

</details>


<a name="year-2025"></a>

<details>
<summary>2025 · 11</summary>

- [*Research Square*] **Application of Pre-trained Models Integrated with Prior Knowledge in Named Entity Recognition of Classical Chinese Medical Texts** 预印本研究《伤寒论》《金匮要略》等古籍中的六类实体。八种方法中，加入领域知识的模型报告 F1 为 88.87%，相同结构去掉这部分知识后为 87.80%。 [[DOI](https://doi.org/10.21203/rs.3.rs-6610976/v1)] [[Europe PMC](https://europepmc.org/article/PPR/PPR1079114)] [[预印本 v1](https://www.researchsquare.com/article/rs-6610976/v1)]
- [*J Evid Based Med*] **Developing the Artificial Intelligence Method and System for "Multiple Diseases Holistic Differentiation" in Traditional Chinese Medicine and Its Interpretability to Clinical Decision** 研究将辨证拆成多个层次，用 TCM-BERT-CNN 从文本识别证素，再用已有规则和疾病、证候之间的关系组织预测。读者可以沿着这些步骤查看系统的判断依据。 [[DOI](https://doi.org/10.1111/jebm.70016)] [[Europe PMC](https://europepmc.org/article/MED/40176367)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40176367/)]
- [*Economics & Business Management*] **Few-Shot Joint Extraction of Entity-Relation Triples in the Domain of Ancient Chinese Medical Texts** 研究从《伤寒论》和《千金翼方》本草部分标注 2,716 条三元组，另加其他医学关系类别，比较少量样例下的实体和关系联合抽取。 [[DOI](https://doi.org/10.63313/ebm.9056)] [[原刊 PDF](https://pdf.erytis.com/ebm/EBM.9056.pdf)]
- [*JMIR Form Res*] **Synthetic Data-Driven Approaches for Chinese Medical Abstract Sentence Classification: Computational Study** 论文比较三种中文医学摘要句子分类训练集，每组 1.5 万句。第一组译自 PubMed，另两组借助 GPT-3.5 和中文摘要构建，可用于研究合成数据的影响。 [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40106267/)] [[Europe PMC](https://europepmc.org/article/MED/40106267)] [[DOI](https://doi.org/10.2196/54803)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11939029/)]
- [*npj Digital Medicine*] **补充替代医学文献抽取语言模型** 用于补充替代医学文献数据抽取与偏倚风险评估的语言模型 [兰州大学] [[DOI](https://doi.org/10.1038/s41746-025-01457-w)]
- [*Scientific Reports*] **双通道知识注意力辨证模型** 双通道知识注意力的中医辨证NLP模型，缓解生僻字与术语抽取难题 [[DOI](https://doi.org/10.1038/s41598-025-96404-w)]
- [*Lecture Notes on Data Engineering and Communications Technologies*] **中医药专利关系抽取** 用大语言模型和多样化语义交互抽取中医药专利中的关系 [湖北工业大学] [[DOI](https://doi.org/10.1007/978-3-032-10344-4_1)]
- [*Scientific Reports*] **Nested named entity recognition in traditional Chinese medicine electronic medical records via dual-granularity feature augmentation and span classification** 一段话里，较长的症状描述可能还包含一个较短的身体部位名称。DG-SpanTCM 让不同长度的片段都能被识别，并专门处理少见的类别。 [[DOI](https://doi.org/10.1038/s41598-025-22283-w)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41184499/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12583629/)]
- [*数据分析与知识发现*] **一种融合语义特征和多层交叉注意力机制的中药专利文本实体关系联合抽取模型** TPSCRE 同时提取专利中的中药实体和它们之间的关系。在作者自建数据集上，两项 F1 分别为 94.71% 和 87.56%。论文和同名数据各有 DOI，实验采用的数据版本待核。 [[DOI](https://doi.org/10.11925/infotech.2096-3467.2024.0679)] [[期刊目录](https://manu44.magtech.com.cn/Jwk_infotech_wk3/CN/Y2025/V9/I7)]
- [*Communications in Computer and Information Science*] **Enhancing Traditional Chinese Medicine Information Extraction Using Instruction-Tuned Large Models** 这篇会议论文章节研究指令微调与中医文本抽取。题录可查，具体基座、训练数据和实验指标仍需核对原文。 [[DOI](https://doi.org/10.1007/978-981-96-1809-5_25)]
- [*Scientific Data*] **Annotated corpus for traditional formula-disease relationships in biomedical articles** 研究用人工标注区分方剂名称、疾病和直接说明两者关系的句子。全文共标出 6,211 次方剂提及和 7,166 次疾病提及，同一个名称可能反复出现。 [[DOI](https://doi.org/10.1038/s41597-025-04377-2)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39774689/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11707285/)]

</details>


<a name="year-2024"></a>

<details>
<summary>2024 · 11</summary>

- [*Cureus*] **Topological Data Analysis of Ninjin'yoeito Effects Unraveling Complex Interconnections in Patients With Frailty: A Pilot Study** 试点研究用自然语言处理把 8 份问卷精简为 28 项，再用拓扑分析和网络聚类处理 15 人的资料。样本很小。 [[DOI](https://doi.org/10.7759/cureus.74855)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39737299/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11684855/)]
- [*2024 9th International Conference on Intelligent Informatics and Biomedical Sciences (ICIIBMS)*] **Research on Named Entity Recognition of Traditional Chinese Medicine Text Based on RoBERTa-BiLSTM-CRF** 研究用 RoBERTa 获取上下文，再结合双向序列模型和条件随机场识别说明书术语，报告 F1 为 86.25%。 [[DOI](https://doi.org/10.1109/iciibms62405.2024.10792716)]
- [*Journal of the American Medical Informatics Association*] **Relation extraction using large language models: a case study on acupuncture point locations** 研究用世界卫生组织标准中的 361 个穴位描述评测关系抽取，微调后的 GPT-3.5 获得 0.92 的微平均 F1。 [中国中医科学院，The University of Texas MD Anderson Cancer Center , Houston, TX 77030] [[DOI](https://doi.org/10.1093/jamia/ocae233)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39208311/)] [[Europe PMC](https://europepmc.org/article/MED/39208311)] [[全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11491641/)] [[预印本](https://arxiv.org/abs/2404.05415v2)]
- [*医学信息学杂志*] **多特征融合的中医古籍医案命名实体识别研究** 研究人工标注 2,384 则新安医案，在 RoBERTa-BiLSTM-CRF 中增加词典与规则线索，帮助判断术语边界和类型。 [[DOI](https://doi.org/10.3969/j.issn.1673-6036.2024.11.008)] [[期刊](https://www.yxxxx.ac.cn/yxxxx/article/abstract/20241108)]
- [*南京中医药大学学报*] **基于相对位置自注意力机制的《伤寒论》实体识别** 模型用相对位置表示字词之间的距离。论文在所用《伤寒论》数据上报告精确率 88.48%、召回率 88.00%、F1 为 88.24%。 [[DOI](https://doi.org/10.14148/j.issn.1672-0482.2024.1357)] [[来源](https://xb.njucm.edu.cn/cn/article/id/324d4aac-fd43-467b-a9b5-febb11602576)] [[期刊](https://xb.njucm.edu.cn/article/doi/10.14148/j.issn.1672-0482.2024.1357)]
- [*Frontiers in Artificial Intelligence*] **Automated information extraction model enhancing traditional Chinese medicine RCT evidence extraction (Evi-BERT): algorithm development and validation** Evi-BERT 从中文中医药随机对照试验文献中提取十类证据信息。结合规则的方法报告精确率 0.926、召回率 0.952 和 F1 0.938。 [北京航空航天大学，北京中医药大学] [[DOI](https://doi.org/10.3389/frai.2024.1454945)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39210937/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11358118/)]
- [*Math Biosci Eng*] **Enhancing traditional Chinese medicine diagnostics: Integrating ontological knowledge for multi-label symptom entity classification** 同一句话可以带有多个症状标签。作者把症状本体和知识图谱接入 BERT、双向长短期记忆网络与条件随机场，研究如何兼顾词语边界和标签之间的联系。 [[DOI](https://doi.org/10.3934/mbe.2024017)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38303427/)] [[Europe PMC](https://europepmc.org/article/MED/38303427)]
- [*PeerJ Computer Science*] **Enhancing traditional Chinese medical named entity recognition with Dyn-Att Net: a dynamic attention approach** Dyn-Att Net 用并行结构结合上下文和序列特征，比较不同模型组合对中医术语识别的影响。作者发现简单堆叠模型也可能降低成绩。 [[DOI](https://doi.org/10.7717/peerj-cs.2022)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/39669466/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11636975/)]
- [*IEEE Access*] **ABL-TCM: An Abductive Framework for Named Entity Recognition in Traditional Chinese Medicine** 研究利用已有知识检查症状标注。主实验和表 6 的数据来源不同，前者向作者申请，后者来自天池。作者在项目第 9 节列出更正依据，期刊更正记录待独立核查。 [[DOI](https://doi.org/10.1109/access.2024.3454278)] [[代码](https://github.com/Zshiner/ABL-TCM)] [[权重](https://huggingface.co/henry1211/ABL-TCM)] [[版本说明](https://github.com/Zshiner/ABL-TCM/tree/4e73dd776f5f716c52026aef84520a51ba8b854d)] [[数据统计](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/results/data_stats.md)] [[另一评测集](https://tianchi.aliyun.com/competition/entrance/532222)] [[作者更正说明](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/README.md#9-evidence-for-the-published-correction)]
- [*Mathematical Biosciences and Engineering*] **A study on pharmaceutical text relationship extraction based on heterogeneous graph neural networks** 把文字与实体间的关系表示成图，再结合 BERT 抽取关系。作者在中医关系抽取数据上报告精确率为 86.99%，F1 为 87.40%。 [[DOI](https://doi.org/10.3934/mbe.2024064)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38303474/)] [[期刊](https://www.aimspress.com/article/doi/10.3934/mbe.2024064)]
- [*Artificial Intelligence in Medicine*] **A joint entity Relation Extraction method for document level Traditional Chinese Medicine texts** TCMERE 在整份医案中同时识别实体与关系。论文报告两项 F1 分别为 90.70% 和 76.14%。训练脚本位于项目子目录，未确认公开的实验语料。 [[DOI](https://doi.org/10.1016/j.artmed.2024.102915)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/38936309/)] [[项目目录](https://github.com/xxxxwx/TCMERE/tree/8d69994a5c7d95789a16af8737257a98a4ab1e26)] [[代码](https://github.com/xxxxwx/TCMERE/tree/8d69994a5c7d95789a16af8737257a98a4ab1e26/TCMERE/TCMERE-main)]

</details>


<a name="year-2023"></a>

<details>
<summary>2023 · 4</summary>

- [*2023 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*] **Research on Named Entity Recognition in Traditional Chinese Medicine Herbal Texts** 团队用 BIO 方式标注本草文献，再用 BERT 识别实体。论文报告精确率 71.49%、召回率 72.33%、F1 为 71.91%。 [[DOI](https://doi.org/10.1109/bibm58861.2023.10385768)]
- [*医学信息学杂志*] **融合汉字部首的BERT-BiLSTM-CRF中医医案命名实体识别模型** 研究把部首信息加入 BERT-BiLSTM-CRF，报告测试集 F1 为 84.81%。可与纯文本特征的模型对照阅读。 [[DOI](https://doi.org/10.3969/j.issn.1673-6036.2023.06.008)] [[期刊](https://www.yxxxx.ac.cn/yxxxx/article/abstract/20230608)]
- [*CCL 2023*] **中医临床切诊信息抽取与词法分析语料构建及联合建模方法(On Corpus Construction and Joint Modeling for Clinical Pulse Feeling and Palpation Information Extraction and Lexical Analysis of Traditional Chinese Medicine)** 研究以一万多条中医临床记录为基础，同时标注切诊信息、分词和词性，并在三个任务间共享编码器。可用来比较不同标注任务怎样相互补充。 [[论文](https://aclanthology.org/2023.ccl-1.31/)]
- [*Computers in Biology and Medicine*] **Research on named entity recognition of Traditional Chinese Medicine chest discomfort cases incorporating domain vocabulary features** 胸痹医案研究区分证候、症状、病因病机、治法、用药和方剂六类实体。模型引入可更新词典后，作者报告测试集 F1 为 92.59%，验证集为 93.23%。 [[DOI](https://doi.org/10.1016/j.compbiomed.2023.107466)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37742417/)]

</details>
