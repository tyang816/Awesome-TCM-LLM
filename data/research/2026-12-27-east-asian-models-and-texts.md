# 从古籍、问卷到模型，怎样判断数据能否合用？
# Comparing classical texts, questionnaires and model releases

[模型与数据](#模型与数据) · [古籍检索](#古籍检索) · [汉方研究](#汉方研究) · [English](#english) · [检索范围与缺口](#检索范围与缺口)

## 模型与数据

| 要做的事 | 优先看 | 开始前核对 |
| --- | --- | --- |
| 复现仲景 13B | [论文](https://doi.org/10.26599/TST.2025.9010046) · [项目](https://github.com/pariskang/CMLM-ZhongJing) · [增量权重](https://huggingface.co/CMLM/ZhongjingGPT1_13B) | 论文 2026 年 7 月上线，卷期为 2027 年 32 卷 1 期，199–217 页。增量文件 1,665,761 字节，需与 Baichuan2-13B-Chat 配套。先查看申请和使用条件。 |
| 判断两个 13B 是否相同 | [CMLL 发布页](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge) · [CMLM 发布记录](https://doi.org/10.57967/hf/4831) | 合并版列有 15 个分片。两处 tokenizer.model 的文件标识相同，未找到能锁定原始增量版本的合并记录。不可直接互换实验结果。 |
| 清理神农重复数据 | [原始发布页](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset) · [生成方法](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM) | 核对 v0.2 的文件标识后再划分训练集和测试集。7 个目录指向同一份文件，其中[一处](https://huggingface.co/datasets/Walter0915/shennong)的许可标签与原页不同。 |
| 评估《黄帝内经》问答 | [杏核 v1.2](https://huggingface.co/datasets/zsyjsld/neijing-sft-v1.2) · [v3](https://huggingface.co/datasets/zsyjsld/neijing-sft-v3) | v3 统计的 570 条包括 370 条学术情景、50 条定义和 150 条模型身份设定。比较文本理解能力时应分组报告。 |
| 对照韩文与汉字的检索效果 | [三种写法的韩医语义检索集](https://huggingface.co/datasets/cnupo23/korean-medicine-embedding-dataset) | 先按 113,299 个语义样本分组，每种写法的训练集各 90,639 条。合并为 271,917 行，避免同一含义的另一种写法跨入测试集。 |
| 看韩医问答模型训练范围 | [cnupo23 的合并权重](https://huggingface.co/cnupo23/qwen3.8-27b-kiom) | 200,325 条问答分为训练 159,498、验证 20,216、测试 20,611。作者只用文字做微调。模型卡尚未公布分题型生成测试结果。 |

## 古籍检索

查《东医宝鉴》时，可同时用「東醫寶鑑」「동의보감」「Donguibogam」「Dongeuibogam」「Dongui Bogam」检索。[早期版本](https://www.unesco.org/en/memory-world/donguibogam-principles-and-practice-eastern-medicine?hub=1081)与 [2017 年校勘本](https://info.mediclassics.kr/bookshelf/books/dybg_origin)应分别记录。后者参校八种版本。各研究实际使用的版本要查方法章节。[韩医古典数据库条款](https://info.mediclassics.kr/document/guide/license)对研究采集、批量使用和 AI 使用另有书面批准要求。

| 研究问题 | 资料与方法 | 阅读时留意 |
| --- | --- | --- |
| 从穴位查证候，与从证候查穴位，排序相同吗？ | [2014 年研究](https://doi.org/10.1155/2014/329563)按两个方向分别计算词频权重。 | 应保留检索方向和归一化方法。 |
| 如何跨时代比较？ | [2022 年研究](https://doi.org/10.1016/j.imr.2022.100865)对比古籍与 Cochrane 资料中的高频穴位。 | 两类文本的编写目的和抽样方式不同。 |
| 421 项研究指向同一批数据吗？ | [五输穴分析](https://doi.org/10.1016/j.imr.2021.100829)列出 30 类疾病和 60 个穴位。[募穴与背俞穴研究](https://doi.org/10.1089/acu.2024.0048)明确指出来自 Acusynth。 | 数量相同不足以合并，仍需匹配试验编号。 |
| 共同推荐与共同使用有何区别？ | [韩医指南](https://doi.org/10.1177/19336586261496162)统计 45 份指南。[医案问卷](https://doi.org/10.3390/jcm8101663)分析 80 人对 10 份医案的回答。 | 热门组合不代表疗效。两个网络的节点可以同名，边的含义不同。 |

## 汉方研究

日语检索可从「漢方」「寒熱」「虚実」「問診」开始。[六家门诊问卷](https://doi.org/10.1016/j.ctim.2020.102353)分析两组辨证特征的交互。[后续四分类研究](https://doi.org/10.3389/fphar.2024.1412593)筛选了自述症状与医师判断相符的参与者，请同时看[更正](https://doi.org/10.3389/fphar.2026.1789439)。

[日语药品问答分类](https://doi.org/10.1186/s12911-023-02230-3)用 900 道题验证 33 种制剂的信息匹配。[KampoBench](https://github.com/medicalcloud/kampobench)考察多轮问诊，有 74 个情景和 310 条评分标准。两者的分母、任务和评分方法不同。[题库版本记录](https://doi.org/10.5281/zenodo.23129442)标明 1.3.0 文件受限，请遵循作者防止题库泄漏的说明。

## English

| Task | What to compare |
| --- | --- |
| Reproduce ZhongJingGPT | [The project](https://github.com/pariskang/CMLM-ZhongJing) pairs a gated 13B delta with Baichuan2-13B-Chat. The 15-shard CMLL release shares a tokenizer file identifier. The original delta used for that merge is unverified. |
| Avoid duplicate training examples | Seven listings for [ShenNong v0.2](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset) share the data file identifier. One has conflicting licence metadata. In [Xinghe v3](https://huggingface.co/datasets/zsyjsld/neijing-sft-v3), only 370 of 570 items are academic scenarios. |
| Select a Korean benchmark | [Retrieval](https://huggingface.co/datasets/cnupo23/korean-medicine-embedding-dataset) preserves the partition for three forms of each semantic instance. The separate [generative QA model](https://huggingface.co/cnupo23/qwen3.8-27b-kiom) used 159,498 training examples from a 200,325-pair collection. |
| Check historical provenance | Search Korean, Chinese and romanised titles. Record the edition for each study. The [2017 collation](https://info.mediclassics.kr/bookshelf/books/dybg_origin) compares eight editions. Consult the [database terms](https://info.mediclassics.kr/document/guide/license) before collecting texts. |
| Compare Kampo tasks | Distinguish [drug information retrieval](https://doi.org/10.1186/s12911-023-02230-3) from [consultation dialogue assessment](https://github.com/medicalcloud/kampobench). Read the correction to the [cold–heat study](https://doi.org/10.3389/fphar.2026.1789439) when reviewing disclosures. |

## 检索范围与缺口

2026-12-27 · 交叉查阅 Hugging Face 文件清单、项目说明、Europe PMC、Crossref、DataCite、校方资料、古籍书目及使用条款。以 DOI 和 PMID 识别论文，以版本标识及文件清单核验发布记录。[五输穴初稿](https://doi.org/10.21203/rs.3.rs-754198/v1)与正式期刊版合并检索。未读取受限原件，未运行模型。

待补充韩医问答原数据的许可、Acusynth 的独立下载信息、13B 合并来源和研究人员招生公告。中文本地平台、韩语期刊和日语学会资料仍需拓展。

The search covered publisher metadata, institutional profiles, model cards, file inventories and historical catalogues. Open questions include the QA corpus licence, standalone Acusynth access, exact merge provenance and current supervision opportunities. No restricted files were collected or models executed.
