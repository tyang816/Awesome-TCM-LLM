# 贡献指南

感谢关注 [Awesome-TCM-LLM](https://github.com/tyang816/Awesome-TCM-LLM)！

[分类总览](wiki/Home.md) · [全球检索与核验方法](wiki/Discovery.md) · [历史检索记录](data/research/)

## 如何添加资源

**单一数据源**：请修改 [`data/catalog.yml`](data/catalog.yml)，不要只改 `README.md`。

1. 在 `data/catalog.yml` 的 `items` 中新增条目（参考已有字段）。
2. 本地运行：

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_readme.py
python3 scripts/validate_catalog.py
```

构建会更新中英文 README、机器可读的 [catalog.json](data/catalog.json)，以及模型、数据集、评测、导师、专家资料、新闻、综述、专利、论文、课程十个[分类页](wiki/Home.md)。另会生成[资料速查](wiki/QuickFind.md)和[研究方向](wiki/Topics.md)，按现有链接及标签筛选，不会增加条目总数。校验会核对结构、日期、翻译覆盖与生成内容。

英文摘要维护在 [`data/i18n_en.yml`](data/i18n_en.yml)（按条目 `id`），新增资源时请一并补上。**不要手改 README**，下次生成会被覆盖。

3. 提交 PR，包含 `catalog.yml`、`i18n_en.yml`、生成的 `catalog.json`、`README.md`、`README_EN.md`，以及有变动的 `wiki/*.md`。

Wiki 手写页（导航、选型、分类法）在 [`wiki/`](wiki/)；如何发布到 GitHub Wiki 见 [`wiki/PUBLISH.md`](wiki/PUBLISH.md)。

[TCMLM 主站](https://tcmlm.cn/) 另行核对资料、建立关联并发布。仓库的公开索引更新后，请分开记录主站的入库和发布进度。作者站点：[中文主页](https://tyang816.github.io/zh/) · [English](https://tyang816.github.io/)。

## 条目字段

| 字段 | 说明 |
|------|------|
| `id` | 稳定唯一 ID（kebab-case） |
| `name` | 显示名 |
| `type` | `news` / `resource` / `survey` / `dataset` / `model_hf` / `patent` / `person` / `expert`。`resource` 若 `tags` 含 `course` 则进入 **学习资料**；仅当 `tags` 含 `model` 且不含 `plm` 时进入 **开源模型**（有核验权重进表，否则进折叠栏）。方法论文、NER/BERT、平台不要标 `model`，按 `agent` / `multimodal` / `rag`/`kg` / `prescription` / `extract` / `benchmark` / `tool` 分到「论文」。公开课不要写成论文。`patent` 进入 **专利**。`expert` 进入 Wiki [专家资料](wiki/Expert.md)（README 专家资料栏只保留概述和各类数量），`section` 为临床规范 / 标准 / 药典与质量规范 / 医保与药品目录 / 经典名方与制剂 / 古籍与医案 / 传承与人才 / 科研与项目 / 民族医药与国际化 / 药材与产业之一。`person` 进入 Wiki [导师](wiki/People.md)（README 导师栏只保留概述和人数），`section` 只能是 `高校`、`产业`、`医院` |
| `section` | 数据集分栏见下。导师用 `高校` / `产业` / `医院`。门户型方剂/成分库用 `中药组方 / 提取物`；症状–处方研究集用 `临床结构化 / 处方`；CMB / Huatuo-26M 等用 `通用中文医疗`；汉方/韩医用 `东亚传统医学`，都不要和中医大模型语料混栏 |
| `year` | 年份 |
| `summary_zh` | 一句话中文摘要 |
| `links` | 论文/代码/模型/数据集等 URL。导师至少给一个本人主页、招生目录或通讯作者论文 |
| `tags` | 如 `multimodal`, `benchmark`, `open-weights`, `agent`, `general-medical`, `product`, `east-asian-tm`, `course`。公开课、系列讲座加 `course`，进入「学习资料」。官网不可达加 `dead-site`（标「官网已挂」）；门户在但核心功能不通加 `site-issue`（标「服务异常」）。有问题也要收、也要标 |
| `verified_at` | 链接核验日期 `YYYY-MM-DD` |
| `status` | 默认 `published` |

通用医疗（非中医主线）请加标签 `general-medical`；闭源产品加 `product`（不要标 `open-weights`）；汉方/韩医加 `east-asian-tm`。门户默认可隐藏 `general-medical`。

### 保留原题与出处

两种语言的索引保留同一篇论文或同一份专利的原文题名，导读分别用中文和英文撰写。论文用 `paper_title` 存原题，专利用 `original_title` 存主公报题名。外文题录有翻译而原刊另有原题时，用 DOI、卷期、页码与作者交叉核对，将索引题名另存到 `indexed_title`，在 `title_source` 及链接栏列出原刊。模型名称、课程名称和论文题名分开维护。

专利族号不一致时先查申请号、PCT 及优先权链。确认来自同一申请链的公报合列，保留主件族号。用 `family_identifiers` 分列来源、族号、公报号及核验链接，以 `family_note` 和 `family_note_en` 解释依据。仅凭发明人、题名或申请日相似，暂不合并。

## 论文去重

新论文请填写 `doi` 并保留出版方链接。已有相同 DOI 时，向原条目补充链接或摘要，避免另建条目。校验器会比对论文和综述中的 DOI，也兼容只在链接中填写 DOI 的历史记录。课程、模型、数据集和勘误链接不参与此项比对。

历史记录确需保留两个 ID 时，在旧条目上用 `same_publication_as` 指向另一条已发布且 DOI 相同的主记录。分类页只列主记录，JSON 保留两个 ID。按论文统计时请排除带有该字段的记录。没有 DOI 的稿件仍需按题名、作者和版本人工核对。

核查出版状态时，先对照期刊或文献库里的原文和通知，确认两边的 DOI 或 PMID 指向同一篇论文。已更正的论文保留原 ID，在 `links.更正` 列出通知，说明读者应一并查看。已经撤稿的论文保留原 DOI，设置 `status` 为 `archived`，用 `retraction_doi` 和 `links.撤稿通知` 记录正式通知，去掉全文下载链接。构建时会排除归档项目，校验时会拦截同一 DOI 的重复收录。

## 链接要求

- 优先 DOI / 官方仓库 / Hugging Face 规范 URL。官网挂了仍应收：`tags` 加 `dead-site`，历史入口用 `原网站`；门户在但核心功能不通加 `site-issue`。核验链用论文 / DOI / 镜像。专利用 Google Patents（CN / US / EP / WO / JP / KR 等），`venue` 写公开号（授权件优先 `…B`）。全球补漏可用 `python3 scripts/search_patents_bq.py`（需 `gcloud auth login`，查 `patents-public-data`）。
- 提交前可用 `python3 scripts/check_links.py` 抽检。
- 标题与链接内容须对齐（避免挂错论文）。

## Issue

也可用 [Issue 模板](https://github.com/tyang816/Awesome-TCM-LLM/issues/new/choose) 建议新资源，维护者会核验后写入 catalog。
