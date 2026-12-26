# MedChatZH 论文与复现实验

[English](#english) · [主站解读（需登录）](https://tcmlm.cn/items/medchatzh/) · [BibTeX](../citations/medchatzh.bib) · [RIS](../citations/medchatzh.ris)

**[MedChatZH: A tuning LLM for traditional Chinese medicine consultations](https://doi.org/10.1016/j.compbiomed.2024.108290)**

Yang Tan et al. · *Computers in Biology and Medicine* 172 (2024), 108290 · [PubMed 38503097](https://pubmed.ncbi.nlm.nih.gov/38503097/)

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

## English

**Research question.** How can a Chinese dialogue model learn to answer questions in traditional Chinese medicine consultations? The team continued pretraining Baichuan-7B on books and then fine-tuned it on medical instructions. The [paper](https://pubmed.ncbi.nlm.nih.gov/38503097/) reports better results than several Chinese dialogue baselines on a real medical dialogue dataset.

| Goal | Source | What to record |
| --- | --- | --- |
| Identify training material | [Author data release](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | The project describes about 764,000 medical instruction dialogues and two million mixed medical and general dialogues. The collections may overlap. Record files and deduplication. |
| Identify the evaluation set | [File list](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | The listing includes train, validation and mixed files. Filenames alone cannot establish the final test set used in the paper. |
| Load original weights | [Author model release](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab) | Choose either `model.safetensors` or `pytorch_model.bin` according to loader support. Each is about 14 GB. They do not require concatenation. |
| Evaluate a quantized version | [Third-party GGUF files](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96) | Specify file, runtime, prompt template, decoding settings and evaluation split. Report results separately for each conversion. |

**Reuse.** The [authors](https://github.com/tyang816/MedChatZH) limit models, data and derivatives to non-commercial research. The Hub lists Apache-2.0. Check with the authors before any other use.

核查日期 2026-12-27 · Checked against publication metadata, project documentation and file listings. No model inference or data download was performed.
