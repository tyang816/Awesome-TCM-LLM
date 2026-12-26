# Getting Started

README 首屏「先看这里」是结论；本页把理由写全。

## 1. 先确认任务

| 你的任务 | 下一步 |
| --- | --- |
| 本地跑一个中医问答 / 辨证模型 | 先看 **MedChatZH**（问诊）或扁仓 / 仲景；[Models](Models.md) 开源权重表里优先 **代码 + 权重 + 数据** 三件套 |
| 做舌诊、面诊、多模态 | 模型标签含 `multimodal`；数据看 TCM-Ladder、舌象集、ZhongJing-OMNI |
| 搭问诊 / 处方 Agent | [论文](Papers.md)中的智能体与知识检索研究，核对工具调用方式 |
| 报数字、做对比实验 | [Benchmarks](Benchmarks.md)，先分清「考试回忆」和「辨证/临床」 |
| 写相关工作 / 开题 | [综述](Surveys.md)，按发表年份选择 |
| 查相关专利 | [专利](Patents.md)（只收模型 / KG-QA / RAG 问诊等相关件） |
| 继续预训练 | 数据集「原始书籍 / 预训练语料」 |
| 找中医药人工智能导师 | [People](People.md)（完整名单；README「导师」栏仅概述和人数），先按地区，再按高校、医院或公司 |
| 找公开课或系列讲座 | README「学习资料」，按平台和高校点开 |

## 2. 开源权重怎么挑（经验规则）

1. **能复现再谈效果。** 只有新闻稿、没有权重的条目在开源模型表下方的折叠区，不适合当实验底座。
2. **看配套数据是否公开。** ChatTCM、ShizhenGPT、神农、白泽、TCMChat 这类「模型+语料」组合，后续微调成本更低。
3. **参数量先对齐硬件。** 7B–14B 适合单卡试验；32B / Omni 先确认推理栈（vLLM / GGUF）。
4. **中医专用 ≠ 一定更强。** 通用中文医疗模型（华佗、孙思邈等）常被用作对照，不要漏掉。
5. **同名可能不同源。** 例如「仲景」存在 ZhongJingGPT 与 AAAI CMtMedQA 两条线，以 catalog 的 `id` 和作者机构为准。

## 3. 推荐阅读顺序

1. 一篇 2025–2026 的 scoping review（README 综述栏前几条）
2. 一个开源模型的论文 + 其评测协议（Qibo / BianCang / ShizhenGPT / 仲景 任选）
3. 一个基准的任务定义（TCM-Ladder 或 LingLanMedBench / MTCMB）
4. 再回到项目页用标签扫 `agent` / `rag` / `multimodal`

## 4. 不建议一上来就做的事

- 把「新闻里的医院大模型」当成可复现基线
- 只用执业考试准确率论证临床能力
- 在 README 里手改一条（下次生成会被覆盖）

接下来：[Models](Models.md) · [Datasets](Datasets.md) · [Contributing](Contributing.md)
