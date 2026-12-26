# 2026-12-27 • 模型与数据版本、浸大研究 / Releases and HKBU research

## 1. 按文件核对版本 / File-level comparisons

对上一批 Hugging Face 待筛和优先核实的 160 个目录检查公开项目元数据。阅读其中 77 份公开 README，按需核对配置、文件大小及平台返回的对象标识。没有运行模型或读取样本。

We checked public metadata for 160 previously flagged repositories and read 77 public README files. Only selected configuration and file manifests were examined. A shared file object at one revision does not establish ownership, licensing or future equivalence.

- `hf-zhongyi315` [zhongyi315](https://huggingface.co/yyxa9/zhongyi315)
- `paper-avdd-tcmi-2026` [AVDD-TCMI 结合面部区域特征和声音的多模态研究](https://doi.org/10.1016/j.eswa.2026.132655)
- `ds-avdd-tcmi` [AVDD-TCMI](https://github.com/Mar-rill3/AVDD-TCMI-dataset)

- [AVDD-TCMI 论文](https://doi.org/10.1016/j.eswa.2026.132655)、[项目说明](https://github.com/Mar-rill3/AVDD-TCMI-dataset)与[方法代码](https://github.com/Mar-rill3/AVDD-TCMI)分开标注。仅链接公开研究说明，不提供个人资料、特征文件或镜像入口。A second archive with the same object ID was excluded. The stated licence does not by itself resolve consent for secondary use.
- [zhongyi315](https://huggingface.co/yyxa9/zhongyi315) 有增量权重和配置。同名 GGUF 页面只列说明文件，不作为下载入口。The GGUF page contained no GGUF file at review time.

下表按文件路径、字节数及对象标识对照两端修订。比较不含说明文件和 Git 属性。每组计为同一条，保留两端版本号。

The pairs below match on path, size and object ID for every listed data file. README and Git attributes were excluded. The catalogue keeps the compared revisions in the same dataset record.

| 目录 / ID | 既有版本 / Existing deposit | 另一目录 / Matching copy | 文件 / Files |
| --- | --- | --- | --- |
| ds-tcm-ladder | [timzzyus/TCM-Ladder](https://huggingface.co/datasets/timzzyus/TCM-Ladder/tree/4e875657f9ff650df432427221bb4f957e30b6f0) | [Xuqiang2026/TCM-Ladder](https://huggingface.co/datasets/Xuqiang2026/TCM-Ladder/tree/02676393365108c2d5af80524c3f03533dea29df) | 5 |
| ds-tcm-vision | [FreedomIntelligence/TCM-Vision-Benchmark](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark/tree/86871c8fb48f0a678efe839cebe1936ed4dcf495) | [aunaun/TCM-Vision](https://huggingface.co/datasets/aunaun/TCM-Vision/tree/d12c5d7f243b442761c8836c9c86c26b88ef1422) | 2 |
| ds-openmodels-herbal-sentiment | [OpenModels/Chinese-Herbal-Medicine-Sentiment](https://huggingface.co/datasets/OpenModels/Chinese-Herbal-Medicine-Sentiment/tree/6b2b55d97dd3b99b917aa637da501357f7b8adc0) | [oo124/Chinese-Herbal-Medicine-Sentiment](https://huggingface.co/datasets/oo124/Chinese-Herbal-Medicine-Sentiment/tree/ed31cab5e93155e7e1455a96e99579e2c0b29736) | 3 |
| ds-baize-corpus | [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/ba442936494d1fc680e20f63940928089d7a5ce5) | [Awwsomes/Baize-TCM-Corpus-for-Large-Language-Models-V3](https://huggingface.co/datasets/Awwsomes/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/a61b32657601e924e3d2d0eae483e89cc0337664) | 2 |

### 待查 / Open checks

- TCM-MKG 的归档说明没有赋予新的再分发权限。以原始项目登记为准。A separate archival copy is excluded.
- 只有项目说明的文献实体识别目录不算作可获得的数据。IEEE 的 [TCMNER2026](https://doi.org/10.21227/s6sh-nc79) 尚未与同名分区文件建立可靠对应。A name match alone does not identify a release.
- 韩医处方与针灸评测候选需要申请。[AcupunctureBench](https://arxiv.org/abs/2611.05399) 中出现同名子任务，未确认候选由论文团队发布。TCMD-Eval 的数据页还缺任务出处，暂缓计入。Publisher identities and redistribution terms remain open.

## 2. 浸大舌象研究与药用植物馆藏 / HKBU research and collections

- `person-yuen-pong-chi-hkbu` [阮邦志](https://interdisciplinary-research.hkbu.edu.hk/people/pong-chi-yuen)
- `ds-hkbu-mpid` [香港浸会大学药用植物图像数据库](https://library.hkbu.edu.hk/electronic/libdbs/mpd/)
- `ds-hkbu-cmsd` [香港浸会大学中药标本资料库](https://library.hkbu.edu.hk/electronic/libdbs/scm_specimen.html)

- [研究项目](https://research.hkbu.edu.hk/tc/page/detail/517)列出张世平为负责人，涉及舌体分割、特征量化和多模态分析。项目计划提到的临床图像未见开放下载说明。No clinical image release is inferred from the research plan.
- [JMIR 原文](https://mhealth.jmir.org/2020/7/e16018/)列出阮邦志为第三作者，第 17 条参考文献指向 2017 年的手机采集系统。The citation establishes the bibliographic link. It does not establish reuse of the same photographs.
- [中医药学院校讯第 12 页](https://scm.hkbu.edu.hk/content/ito/en/_jcr_content.ssocheck.json?pathPdf=%2Fcontent%2Fdam%2Fscm-assets%2Fscm%2Fnews-and-resource%2Fnewsletters%2FSCM_Newsletter_13.pdf#page=12)和[图书馆介绍](https://library.hkbu.edu.hk/announcement/20120601_ALA_InnovativeAward_backup.html)区分药用植物图像、中药标本和药材。另核[方剂查询页](https://sys01.lib.hkbu.edu.hk/cmed/cmfid/index.php?lang=eng)共 182 条。The formula catalogue was readable in Chinese and English. The plant, specimen and material search systems returned browser verification pages. Collection sizes were not inferred from the verification screens.
- 下一步核实各库图像使用条款、当前标本记录量和研究项目后续发表。Image reuse terms, current specimen counts and subsequent project outputs remain open.

## 3. 药材和网络药理数据库 / Herbal and network pharmacology databases

核对 17 个入口和 6 个下载或记录页。把静态入口、文件清单、网页查询和数据许可分开记录。未下载数据库或测试在线分析任务。

Ten entries were revised. Listing a file does not verify that its download completes. An article licence does not establish permission to redistribute database content.

- `ds-dcabm-tcm` [DCABM-TCM](http://bionet.ncpsb.org.cn/dcabm-tcm/)
- `ds-cmaup` [CMAUP](https://www.bidd.group/CMAUP/)
- `ds-symmap` [SymMap 2.0](http://www.symmap.org/)
- `ds-itcm` [ITCM](http://itcm.biotcm.net/)
- `ds-tcmio` [TCMIO](http://tcmio.xielab.net/)
- `ds-batman-tcm` [BATMAN-TCM 2.0](http://bionet.ncpsb.org.cn/batman-tcm/)
- `ds-herb` [HERB 2.0](http://herb.ac.cn/v2)
- `ds-etcm` [ETCM 2.0](http://www.tcmip.cn/ETCM2/front/)
- `ds-tcmbank` [TCMBank](http://tcmbank.cn/)
- `ds-tcm-id` [TCM-ID](https://www.bidd.group/TCMID/)

- [DCABM-TCM](http://bionet.ncpsb.org.cn/dcabm-tcm/) 公告暂停在线服务，仍列文件并声明非商业用途和引用要求。Online queries were suspended at review time.
- [CMAUP](https://www.bidd.group/CMAUP/download.html)、[SymMap](http://www.symmap.org/download/) 和 [ITCM](http://itcm.biotcm.net/download.html) 已核对文件目录。[TCMIO](http://tcmio.xielab.net/download) 提供接口说明。No API availability or service level is inferred.
- [BATMAN-TCM](https://batman.app.bio-it.tech/batman-tcm/) 已重定向。HERB、ETCM、TCMBank 和 TCM-ID 入口可查。Downloading and redistribution conditions remain open where the site did not specify them.
- 待复查 HIT 2.0 与 TCMKB 的动态界面、SuperTCM 与 TCMGeneDIT 的网关异常、TCM-Mesh 和 YaTCM 的拒绝访问，以及台湾中医药数据库的超时。These outcomes are point-in-time observations. None is treated as proof that a database has closed.
