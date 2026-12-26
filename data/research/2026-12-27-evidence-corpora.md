# 从中医文献提取关系 · Extracting relations from traditional medicine literature

先看你要识别的对象。文中提到整首方剂时选 TFDR，提到单味药材时选 MHDR。两套语料都把实体、明确陈述关系的句子和关系标签分开记录。

Choose TFDR for whole formulas and MHDR for individual herbs. Both corpora distinguish mentions, sentences that provide evidence and labelled relations.

| 数据 · Data | 对象 · Unit | 摘要 · Abstracts | 证据句 · Key sentences | 关系 · Relations | 来源 · Sources |
| --- | --- | ---: | ---: | ---: | --- |
| [TFDR v1](https://doi.org/10.6084/m9.figshare.27073672.v1) | 整首方剂 · Formula | 740 | 744 | 1,109 | [论文 · Paper](https://doi.org/10.1038/s41597-025-04377-2) · [代码 · Code](https://github.com/KIOM-AIDoc/TFDR/tree/037bc55672e6245c6ba999f65e61a764781b7f37) |
| [MHDR v2](https://doi.org/10.6084/m9.figshare.29555549.v2) | 单味药材 · Herb | 800 | 832 | 1,314 | [论文 · Paper](https://doi.org/10.1186/s13326-026-00355-8) · [代码 · Code](https://github.com/KIOM-AIDoc/MHDR/tree/b38c16d9c9aeba691a632b5a99626d43448aa4fc) |

## 怎样读这些数字 · Interpreting the counts

- 同一篇摘要可以有多个证据句，一句话也可能支持多条关系。训练和测试时，先查同一篇论文有没有跨组。
- 找对名称、找对原句和判对关系是三个问题，建议分别报分。文献中出现一条关系，不能据此判断临床效果。
- 一版和二版 MHDR 的 13 个文件在 Figshare 登记的文件名、字节数和校验值相同。引用时保留版本号。两套语料的 [TFDR](https://api.datacite.org/dois/10.6084/m9.figshare.27073672.v1) 和 [MHDR](https://api.datacite.org/dois/10.6084/m9.figshare.29555549.v2) 版本登记均标注 CC BY 4.0。原始摘要和代码的使用条件需分别核对。

One abstract may contain several evidence sentences. A single sentence may support multiple relations. Check for publication overlap between splits and report entity, evidence and relation scores separately. An annotated relation does not establish clinical benefit. The 13 MHDR files have matching registry names, sizes and checksums across v1 and v2. Cite the version used. Check rights for source abstracts and code separately from the CC BY 4.0 deposit records.

## 相邻任务 · Related tasks

| 研究问题 · Task | 先读什么 · Starting point | 注意事项 · What to check |
| --- | --- | --- |
| 缩写与全称对应 · Normalise formula names | [Jang 2024](https://journal.kci.go.kr/jksci/archive/articleView?artiId=ART003130952) | 先对齐名称，再比较关系。Resolve mentions before comparing relations. |
| 研究证据分级 · Classify evidence levels | [Yea 2024](https://www.earticle.net/Article/A458813) | 分别查看宏平均和微平均 F1。Compare macro and micro F1 separately. |
| 跨句联合抽取 · Extract across a document | [TCMERE](https://doi.org/10.1016/j.artmed.2024.102915) · [训练脚本 · Training code](https://github.com/xxxxwx/TCMERE/tree/8d69994a5c7d95789a16af8737257a98a4ab1e26/TCMERE/TCMERE-main) | 代码位于子目录，训练数据待核。The nested code directory does not confirm data availability. |
| 三套语料比较 · Compare three corpora | [BERT-CNN](https://doi.org/10.1093/database/baz116) · [代码 · Code](https://github.com/chentao1999/MedicalRelationExtraction/tree/f91d4bd8821982fb1afb9f51dfe2122fca88cb99) | 项目中医语料目录只有占位文件。旧数据域名已转向无关内容。The TCM folder contains a placeholder. The old data domain now serves unrelated content. |

## 研究团队 · Research team

[예상준 · Sangjun Yea](https://kiom.re.kr/organization/department/0699?d=D00072&mid=a10604020502) · [장호 · Ho Jang](https://kiom.re.kr/organization/department/10069?d=D00088&mid=a10604020202) · [김재욱 · Jaeuk U. Kim](https://kiom.re.kr/organization/department/0804?d=D00088&mid=a10604020202)

以两篇论文的署名和研究院成果页核对合作记录。研究生指导关系和招生情况未确认。

Co-authorship was checked against the papers and institutional publication lists. Supervision and openings are unconfirmed.

[返回数据目录](../../wiki/Datasets.md) · [Datasets](../../wiki/Datasets_EN.md) · [获取条件 · Access checks](../../wiki/Coverage.md)

2026-12-27 · 仅核对公开题录、文件清单和项目说明，未运行模型。Reviewed public metadata, file listings and project notes. No models were run.
