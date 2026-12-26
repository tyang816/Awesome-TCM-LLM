# Taxonomy

分类只认 catalog 里的 `type` 和 `tags`。机构名误写进 `tags` 的，生成器会忽略，不当作语义标签。

## type

| type | README 去向 | 说明 |
| --- | --- | --- |
| `news` | 新闻 | 产品发布、备案、政策 |
| `resource` | 开源模型 **或** 论文 **或** 学习资料 | 默认论文/系统；`tags` 含 `course` 则进学习资料栏；`tags` 含 `model` 则进开源模型栏 |
| `survey` | 综述 | 综述 / scoping review / 评论 |
| `dataset` | 数据集 | 用 `section` 再分栏 |
| `model_hf` | 开源模型 · HF 折叠 | 精选 Hugging Face 权重，可与 resource 模型互补 |
| `patent` | 专利 | 中医大模型、知识图谱问答、RAG 问诊等公开专利，不限中国；`venue` 写公开号 |
| `expert` | 专家资料（README 概述；完整列表见 Wiki [Expert](Expert.md)） | 诊疗指南/共识、标准、药典与质量、医保目录、经典名方与制剂、古籍医案、传承人才、科研项目、民族医药与国际化、药材产业。用 `section` 分十类，不进论文栏 |
| `person` | 导师（README 概述；完整名单见 Wiki [People](People.md)） | 中医药与人工智能交叉的高校、科研机构、产业、医院导师或研发负责人。`section` 只用 `高校` / `产业` / `医院`。完整名单在 Wiki 里先按地区，再按高校、医院或公司排列 |

## 决定 resource 落点的顺序

1. 含 `course` → **学习资料**（公开课、系列讲座等，不进论文栏）
2. `history` 或 `year < 2023`，且不是命名大模型（无 `model`，或带 `plm`）→ **历史锚点**
3. 含 `model`（且不含 `plm`）+ `east-asian-tm` → **日韩汉方 / 韩医**
4. 含 `model` + `product` → **闭源中文医疗产品**
5. 含 `model` + `general-medical` → **通用中文医疗模型**
6. 含 `model`（且不含 `plm`）→ **中医专用模型**（有核验权重进表，否则进论文/产品折叠）
7. 否则按第一个命中的方法标签：`agent` → `multimodal` → `rag`/`kg` → `prescription`/`herbal` → `extract`/`plm` → `benchmark`/`evaluation` → `tool` → **其他方法**

`model` 只给**发布了命名领域大模型**的条目（权重可有可无）。任务论文、BERT 编码器、平台工具不要标 `model`。一条只进一个论文子栏。模型不再重复出现在「论文」里。

## 常用 tags

| 标签 | 含义 |
| --- | --- |
| `model` | 发布了命名领域大模型（权重可有可无）；不要给方法论文或 BERT 编码器 |
| `plm` | BERT / 编码器时代的预训练模型，进「抽取 / 编码器」或历史锚点 |
| `extract` | 命名实体、关系、证据等抽取任务 |
| `open-weights` | 权重可下载（HF / 网盘等已核验） |
| `multimodal` | 舌/面/脉/影像等非纯文本 |
| `agent` | 多智能体或工具工作流 |
| `rag` / `kg` | 检索增强或知识图谱 |
| `benchmark` / `evaluation` | 基准或评估研究 |
| `dataset` / `sft` / `corpus` | 数据资产 |
| `general-medical` | 中文医疗但非中医主线 |
| `east-asian-tm` | 日韩汉方 / 韩医等东亚传统医学 |
| `history` | LLM 之前的计算中医锚点 |
| `product` / `policy` | 产业或政策新闻；模型条目加 `product` 进闭源产品栏 |
| `tool` | 平台、系统、可运行工具 |
| `patent` | 发明专利 / 发明公布 |
| `ancient-books` / `herbal` | 古籍或本草专项 |
| `dead-site` | 成果已发表，但官网不可达或已改作他用；README 标「官网已挂」，仍收论文/镜像 |
| `site-issue` | 官网还能打开，但检索/下载等核心功能不通；README 标「服务异常」 |
| `course` | 公开课、系列讲座等教学资料，进「学习资料」，不进论文栏 |
| `mentor` | 研究生导师，或企业、医院的研发负责人 |
| `university` / `industry` / `hospital` | 导师所在的高校或科研机构、产业、医院。须与 `section` 一致 |

## dataset.section

| section | 栏名 |
| --- | --- |
| `公开资料整理` | 索引类列表 |
| `中药组方 / 提取物` | 方剂组成、中药提取物/成分–靶点等**公开库**（TCMSP / ETCM 等；不收制剂专利全集） |
| `临床结构化 / 处方` | 症状–证候–处方等结构化研究集（如 TCM-PD、TCM-Lung），不是门户数据库 |
| `通用中文医疗` | CMB / CMExam / Huatuo-26M / CMeKG / CBLUE 等常被中医实验当对照的开源中文医疗数据与评测（加 `general-medical`） |
| `东亚传统医学` | 汉方 / 韩医公开库与门户（加 `east-asian-tm`） |
| `原始书籍 / 预训练语料` | 古籍与 CPT 语料 |
| `评测基准` | 可下载或可引用的 bench |
| `考试数据集` | 执业 / 考研等 |
| `指令/对话数据集` | SFT / 多轮问诊 / 指令微调 |
| `知识图谱` | 实体关系数据 |
| `Hugging Face 开源模型（精选）` | **不再进数据集栏**，生成时并入开源模型折叠栏 |

## person.section

| section | 栏名 |
| --- | --- |
| `高校` | 高校与科研机构。含大学导师和中国中医科学院、实验室负责人 |
| `产业` | 企业里的中医药人工智能负责人 |
| `医院` | 医院临床或管理岗位上公开负责中医药人工智能工作的人 |

## 新增条目时最少字段

```yaml
- id: example-model
  name: 示例 (Example)
  type: resource
  year: 2026
  summary_zh: 一句话说明它解决什么问题
  tags: [model, open-weights]
  links:
    论文: https://arxiv.org/abs/xxxx.xxxxx
    模型: https://huggingface.co/org/name
    代码: https://github.com/org/repo
  status: published
  verified_at: '2026-08-16'
```

英文摘要写到 `data/i18n_en.yml`，键为同一 `id`。完整流程见 [Contributing](Contributing.md)。


## expert.section

| section | 说明 |
| --- | --- |
| `临床规范` | 诊疗指南、专家共识、临床路径、优势病种诊疗方案、季节性防治方案 |
| `标准` | 国家标准、行业标准、团体标准、ISO 中医药国际标准 |
| `药典与质量规范` | 中国药典、饮片炮制规范、配方颗粒标准、品种保护、说明书变更等 |
| `医保与药品目录` | 医保目录、基药目录、按病种付费、集采、饮片/配方颗粒支付 |
| `经典名方与制剂` | 古代经典名方目录、医疗机构制剂遴选与备案 |
| `古籍与医案` | 古籍整理与点校、名老中医医案、学术流派文献 |
| `传承与人才` | 师承教育、名医工作室、继续教育、执业与职称 |
| `科研与项目` | 基金指南、重点专项、临床试验注册、真实世界研究、学会征文 |
| `民族医药与国际化` | 藏/蒙/维/壮等民族医药，WHO 传统医学与国际合作 |
| `药材与产业` | 道地药材、种植规范、溯源与质量追溯 |
