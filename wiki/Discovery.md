# 怎样检索和核对中医药资料

优先检索中医药 AI 的研究、可用数据和可复现实验。中医经典、教学、标准和行业信息按专题补充。关键词负责找线索，发布方的资料负责核验。以下来源是可继续扩展的检索计划。

| 类别 | 起点 | 可组合的搜索词 |
| --- | --- | --- |
| 模型、智能体、评测 | [arXiv](https://arxiv.org/)、[ACL Anthology](https://aclanthology.org/)、[OpenReview](https://openreview.net/)、[Hugging Face](https://huggingface.co/)、[GitHub](https://github.com/) | 中医大模型、智能审方、病案质控、TCM agent、Chinese medicine LLM、benchmark、retrieval、tool use |
| 四诊、针灸与辨证 | [Europe PMC](https://europepmc.org/)、[PubMed](https://pubmed.ncbi.nlm.nih.gov/)、[Crossref](https://search.crossref.org/) | 舌象分割、脉诊、证候、tongue imaging、pulse diagnosis、acupoint localization、pattern identification |
| 中药知识与数据 | [Zenodo](https://zenodo.org/)、[Figshare](https://figshare.com/)、[ScienceDB](https://www.scidb.cn/)、[DataCite](https://commons.datacite.org/) | 本草、方剂、古籍、知识图谱、herbal formula、materia medica、ontology、corpus、dataset |
| 中国及海外中文研究 | [中国科学院](https://www.cas.cn/)、[中国中医科学院](https://www.cacms.ac.cn/)、高校、医院及期刊官网 | 中医药人工智能、中醫藥、證候、古籍數位化、Chinese herbal medicine |
| 东亚相关研究 | [J-STAGE](https://www.jstage.jst.go.jp/)、[CiNii](https://cir.nii.ac.jp/)、[KoreaMed](https://koreamed.org/) | 漢方、人工知能、機械学習、Kampo、한의학、인공지능、한방、Korean medicine |
| 标准、应用与专利 | [国家卫生健康委](https://www.nhc.gov.cn/)、[国家中医药管理局](https://www.natcm.gov.cn/)、[WHO](https://www.who.int/)、[WIPO](https://patentscope.wipo.int/)、[Google Patents](https://patents.google.com/) | 数据规范、人工智能应用、中医临床决策支持、traditional medicine informatics、智能问诊 |
| 课程与研究者 | 院校主页、课程平台、研究机构、论文通讯单位 | 中医学、Chinese medicine、TCM informatics、研究室、课程与课题组名称 |

## 一轮检索如何收尾

1. 先核对上轮的日期、来源和待查项目。近况检索留出时间重叠，另选一个历史年份或语言回查。用全称排除 TCM 等缩写造成的无关结果。
2. 论文先按 DOI、PMID、arXiv 编号及规范化题名比对，再查预印本、正式版和中英文异名。软件核对所有者与仓库，数据核对版本号、永久标识符和镜像关系，专利看公开号及同族。给已有记录补链时保留原 ID。
3. 用原始出版记录、官方公告、仓库说明或模型卡确认题名、年份、任务和限制。授权不清的内容只列书目信息与来源，不推断商用许可。代码公开、模型权重可取、训练数据可再分发是三件事。
4. 只写本次实际确认的简明中英文说明。遇到撤稿、更正、重复或无法确认的内容，先调查再收录。只标注维护者确实做过的核查。
5. 更新目录与翻译后执行[构建和校验](Contributing.md)。在 [data/research](https://github.com/tyang816/Awesome-TCM-LLM/tree/main/data/research) 记录搜索范围、增补和仍需核查的方向。不要提交接口原始返回、全文、权重、缓存、个人敏感信息或访问凭据。

数据库收录和链接可用性会变化。一次检索的结果数受关键词、语言、分页和开放条件影响，不能当成全球研究总数。
