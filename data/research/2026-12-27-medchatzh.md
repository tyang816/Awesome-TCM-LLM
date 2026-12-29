# MedChatZH 论文与复现实验

[English](#english) · [免登录论文导读](https://tcmlm.cn/topics/medchatzh/) · [模型档案（需登录）](https://tcmlm.cn/items/medchatzh/) · [BibTeX](../citations/medchatzh.bib) · [RIS](../citations/medchatzh.ris)

**[MedChatZH: A tuning LLM for traditional Chinese medicine consultations](https://doi.org/10.1016/j.compbiomed.2024.108290)**

Yang Tan et al. · *Computers in Biology and Medicine* 172 (2024), 108290 · [PubMed 38503097](https://pubmed.ncbi.nlm.nih.gov/38503097/)

## 引用哪个版本？

| 版本 | 题名与署名 |
| --- | --- |
| [2024 年期刊论文](https://pubmed.ncbi.nlm.nih.gov/38503097/) | MedChatZH: A tuning LLM for traditional Chinese medicine consultations · Yang Tan 等 17 位作者。首页的 BibTeX 和 RIS 引用这一版。 |
| [2023 年 9 月 3 日的预印本](https://arxiv.org/abs/2309.01114v1) | MedChatZH: a Better Medical Adviser Learns from Better Instructions · Yang Tan、Mingchen Li、Zijie Huang、Huiqun Yu、Guisheng Fan。适合追溯项目早期做法。 |

## 论文回答了什么问题？

通用中文对话模型怎样学会回答中医问诊中的问题？团队先用中医书籍继续训练 Baichuan-7B，再用医疗指令对话微调。论文在真实医疗对话数据集上与多款中文模型比较，报告了更好的回答表现。[论文摘要](https://pubmed.ncbi.nlm.nih.gov/38503097/) · [作者项目](https://github.com/tyang816/MedChatZH)

## 从论文走到实验

| 目的 | 去哪里找 | 记录什么 |
| --- | --- | --- |
| 核对训练材料 | [作者数据目录](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | 作者列出约 76.4 万条医学指令对话和 200 万条医学与通用混合对话。两组可能重叠，请记录实际使用的文件和去重方式。 |
| 区分训练和评测 | [训练与验证文件](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | 目录列出 `MedChatZH_train.json`、`MedChatZH_valid.json` 和 `MedChatZH_mix_2M.json`。仅凭文件名无法确认论文最终测试集。 |
| 加载原版 | [作者权重目录](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab) | `model.safetensors` 与 `pytorch_model.bin` 每个约 14 GB，按加载工具选择一种，无须拼接。 |
| 对比量化版 | [第三方 GGUF 目录](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96) | 记录具体文件、推理环境、输入模板、生成参数及测试集。每个量化版本需单独报告结果。 |

**使用范围**  [作者说明](https://github.com/tyang816/MedChatZH)将模型、数据和衍生物限定在非商业研究用途。发布平台标注 Apache-2.0，其他用途请先与作者确认。

## 后续研究怎样引用 MedChatZH？

| 想了解什么 | 在原文里看哪里 |
| --- | --- |
| 为什么要把读医书和学问答分成两步？ | [Xu 等的中医问答综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC13091288/)讨论了古籍文风与现代对话的差别。搜索 MedChatZH 可定位到微调方法。 |
| 古籍怎样进入模型训练？ | [Xiang 等的古籍与知识图谱综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC12502320/)把 MedChatZH 列入古籍处理方法对照表，可对照其他团队如何处理文言材料。 |
| 怎样对照训练方法与评测指标？ | [Guo 等的综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC12833950/)在表 9 列出基础模型、训练阶段和对话指标。[Li 等的综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC13647801/)分别列出数据集与模型，可按参考文献 54 找到作者发布页。 |
| 后来的模型怎样讨论这条路线？ | [DFGLM-TCM 论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13523272/)在参考文献 19 对应的段落回顾了 MedChatZH 的继续预训练和指令微调。 |

这些段落介绍或归纳了 MedChatZH。若要比较性能，还需核实测试集、模型版本、提示词和评分办法是否一致。

### 按方向找引用这篇论文的研究

下表选取本站收录且在参考文献中查到 MedChatZH 的 24 篇研究，核对日期为 2026 年 12 月 27 日。收录数会随检索范围变化，引用也不能证明作者运行或复测过模型。

| 研究方向 | 引用论文 |
| --- | --- |
| 中医大模型的生成任务 | [Chen 等的系统综述](https://journal.hep.com.cn/ahm/EN/1160125150270120878)检索至 2024 年 6 月，纳入 10 项研究。第 6 条参考文献列出 MedChatZH。 |
| 医学问答的训练方法 | [MedicalGLM](https://pubmed.ncbi.nlm.nih.gov/40058479/) 在儿科问答训练中引入质量评分，第 40 条参考文献列出 MedChatZH。[MedKA](https://pubmed.ncbi.nlm.nih.gov/40639554/) 从知识图谱构造问答材料，第 22 条参考文献列出 MedChatZH。 |
| 问诊与模型训练 | [DFGLM-TCM](https://pubmed.ncbi.nlm.nih.gov/42665833/) · [问答系统](https://pubmed.ncbi.nlm.nih.gov/42006621/) · [调优方法](https://pubmed.ncbi.nlm.nih.gov/41715125/) · [范围综述](https://pubmed.ncbi.nlm.nih.gov/39651543/) |
| 知识组织与应用 | [古籍](https://pubmed.ncbi.nlm.nih.gov/41057976/) · [靳三针](https://pubmed.ncbi.nlm.nih.gov/42040550/) · [TCM-KLLaMA](https://pubmed.ncbi.nlm.nih.gov/40056842/) · [临床知识](https://pubmed.ncbi.nlm.nih.gov/42850622/) |
| 辨证与评测 | [思维评测](https://pubmed.ncbi.nlm.nih.gov/40540614/) · [规则与神经网络](https://pubmed.ncbi.nlm.nih.gov/40176367/) · [韩医病例](https://pubmed.ncbi.nlm.nih.gov/41070078/) · [医学模型路线图](https://pubmed.ncbi.nlm.nih.gov/42388248/) |
| 多模态与诊断 | [多模态整合](https://pubmed.ncbi.nlm.nih.gov/41588523/) · [四诊](https://pubmed.ncbi.nlm.nih.gov/40374369/) · [机器学习](https://pubmed.ncbi.nlm.nih.gov/40823261/) · [传统医学 AI](https://pubmed.ncbi.nlm.nih.gov/40486280/) |
| 中药研究与应用综述 | [中药研发](https://pubmed.ncbi.nlm.nih.gov/41508020/) · [中风研究](https://pubmed.ncbi.nlm.nih.gov/40953761/) · [应用场景](https://pubmed.ncbi.nlm.nih.gov/40582721/) · [研究与教学](https://pubmed.ncbi.nlm.nih.gov/40099393/) · [研发展望](https://pubmed.ncbi.nlm.nih.gov/38974044/) |

## English

[Read the bilingual guide on TCMLM](https://tcmlm.cn/en/topics/medchatzh/) · [Model record (sign-in)](https://tcmlm.cn/items/medchatzh/)

### Which version should I cite?

| Version | Title and authorship |
| --- | --- |
| [2024 journal article](https://pubmed.ncbi.nlm.nih.gov/38503097/) | MedChatZH: A tuning LLM for traditional Chinese medicine consultations · Yang Tan and 16 co-authors. The BibTeX and RIS files cite this version. |
| [Preprint of 3 September 2023](https://arxiv.org/abs/2309.01114v1) | MedChatZH: a Better Medical Adviser Learns from Better Instructions · Yang Tan, Mingchen Li, Zijie Huang, Huiqun Yu and Guisheng Fan. Use this version to trace the early project. |

**Research question.** How can a Chinese dialogue model learn to answer questions in traditional Chinese medicine consultations? The team continued pretraining Baichuan-7B on books and then fine-tuned it on medical instructions. The [paper](https://pubmed.ncbi.nlm.nih.gov/38503097/) reports better results than several Chinese dialogue baselines on a real medical dialogue dataset.

| Goal | Source | What to record |
| --- | --- | --- |
| Identify training material | [Author data release](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | The project describes about 764,000 medical instruction dialogues and two million mixed medical and general dialogues. The collections may overlap. Record files and deduplication. |
| Identify the evaluation set | [File list](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | The listing includes train, validation and mixed files. Filenames alone cannot establish the final test set used in the paper. |
| Load original weights | [Author model release](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab) | Choose either `model.safetensors` or `pytorch_model.bin` according to loader support. Each is about 14 GB. They do not require concatenation. |
| Evaluate a quantized version | [Third-party GGUF files](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96) | Specify file, runtime, prompt template, decoding settings and evaluation split. Report results separately for each conversion. |

**Reuse.** The [authors](https://github.com/tyang816/MedChatZH) limit models, data and derivatives to non-commercial research. The Hub lists Apache-2.0. Check with the authors before any other use.

### How later studies cite MedChatZH

| Question | Where to look |
| --- | --- |
| Why separate book pretraining from dialogue training? | [Xu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13091288/) discuss how the style of medical texts differs from modern dialogue. Search for MedChatZH in the discussion of fine-tuning. |
| How do teams prepare classical texts? | [Xiang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12502320/) include MedChatZH in a table comparing approaches to processing classical medical texts. |
| Which training stages and metrics are reported? | Table 9 in [Guo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12833950/) lists the base model, training stages and dialogue metrics. [Li et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13647801/) list datasets and models separately. Look for reference 54 and the project links. |
| How do later model builders describe this approach? | The [DFGLM-TCM paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13523272/) describes MedChatZH’s continued pretraining and instruction tuning in the paragraph citing reference 19. |

These passages describe the project. Before comparing scores, check the evaluation split, model revision, prompts and scoring protocol.

### Find citing papers by topic

The 24 links below are an indexed selection checked against reference lists on 27 December 2026. A citation alone establishes neither model use nor independent evaluation.

| Topic | Citing papers |
| --- | --- |
| Generative tasks in TCM | [Chen and colleagues](https://journal.hep.com.cn/ahm/EN/1160125150270120878) searched through June 2024 and included ten studies. Reference 6 lists MedChatZH. |
| Training medical QA systems | [MedicalGLM](https://pubmed.ncbi.nlm.nih.gov/40058479/) feeds quality scores into pediatric QA training and cites MedChatZH in reference 40. [MedKA](https://pubmed.ncbi.nlm.nih.gov/40639554/) builds questions from a medical knowledge graph and cites MedChatZH in reference 22. |
| Consultation and model training | [DFGLM-TCM](https://pubmed.ncbi.nlm.nih.gov/42665833/) · [Question answering](https://pubmed.ncbi.nlm.nih.gov/42006621/) · [Tuning](https://pubmed.ncbi.nlm.nih.gov/41715125/) · [Scoping review](https://pubmed.ncbi.nlm.nih.gov/39651543/) |
| Knowledge and applications | [Classical texts](https://pubmed.ncbi.nlm.nih.gov/41057976/) · [Jin San Zhen](https://pubmed.ncbi.nlm.nih.gov/42040550/) · [TCM-KLLaMA](https://pubmed.ncbi.nlm.nih.gov/40056842/) · [Clinical knowledge](https://pubmed.ncbi.nlm.nih.gov/42850622/) |
| Pattern reasoning and evaluation | [Reasoning assessment](https://pubmed.ncbi.nlm.nih.gov/40540614/) · [Hybrid methods](https://pubmed.ncbi.nlm.nih.gov/40176367/) · [Korean medicine cases](https://pubmed.ncbi.nlm.nih.gov/41070078/) · [Medical LLM roadmap](https://pubmed.ncbi.nlm.nih.gov/42388248/) |
| Multimodal research and diagnosis | [Multimodal fusion](https://pubmed.ncbi.nlm.nih.gov/41588523/) · [Four examinations](https://pubmed.ncbi.nlm.nih.gov/40374369/) · [Machine learning](https://pubmed.ncbi.nlm.nih.gov/40823261/) · [Traditional medicine AI](https://pubmed.ncbi.nlm.nih.gov/40486280/) |
| Research and development | [Herbal research](https://pubmed.ncbi.nlm.nih.gov/41508020/) · [Stroke research](https://pubmed.ncbi.nlm.nih.gov/40953761/) · [Applications](https://pubmed.ncbi.nlm.nih.gov/40582721/) · [Research and education](https://pubmed.ncbi.nlm.nih.gov/40099393/) · [R&D outlook](https://pubmed.ncbi.nlm.nih.gov/38974044/) |

核查日期 2026-12-27 · Checked against publication metadata, project documentation and file listings. No model inference or data download was performed.
