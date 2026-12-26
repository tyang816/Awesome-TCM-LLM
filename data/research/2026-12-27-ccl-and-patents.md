# 中医辨证评测与相关技术资料 / TCM evaluation and related research

## 1. 同一批病历，四种做法 / Four systems on the same task

[主办方总结](https://aclanthology.org/2025.ccl-2.45/)的[第 382 页表 2](https://aclanthology.org/2025.ccl-2.45.pdf#page=7)列出八支队伍。下表只列在[会议目录](https://cips-cl.org/static/anthology/CCL-2025/CCL2025.html)中找到、且能按单位和分数核对的四篇系统报告。队号沿用原表，不能当作名次。表中保留公布值，未根据已取舍的小数重新计算。

Eight teams appear in the organizers’ table. We matched four public reports by affiliation and scores. Team labels identify rows, not ranks. B scores are reproduced at the precision reported by the organizers.

| 论文 / Paper | 团队 / Team | 主要做法 / Approach | 辨证辨病 / Task 1 | 药名列表 / Task 2 | 总分 / Overall |
| --- | --- | --- | ---: | ---: | ---: |
| [2025.ccl-2.41](https://aclanthology.org/2025.ccl-2.41/) | Team.5 · 新疆大学 | 扩充训练样本 / Augmentation | 0.5530 | 0.4515 | 0.5022 |
| [2025.ccl-2.42](https://aclanthology.org/2025.ccl-2.42/) | Team.3 · 大连理工大学 | 投票与检索 / Voting and retrieval | 0.5710 | 0.4632 | 0.5171 |
| [2025.ccl-2.43](https://aclanthology.org/2025.ccl-2.43/) | Team.1 · 赣西肿瘤医院 | 分任务微调 / Separate fine-tuning | 0.6480 | 0.4259 | 0.5369 |
| [2025.ccl-2.44](https://aclanthology.org/2025.ccl-2.44/) | Team.8 · 云南大学 | 多轮对话 / Staged dialogue | 0.5390 | 0.4189 | 0.4789 |

- 第一项取辨证、辨病准确率的平均值。第二项综合 Jaccard、F1 和药味数量接近程度。比较预测列表时不涉及剂量或疗效。Task 2 measures list similarity and length. Neither dose nor clinical outcomes were assessed.
- [检索论文](https://aclanthology.org/2025.ccl-2.42/)的验证集与 B 榜分数要分开。论文自述第四名，主办方标为 Team.3，两边总分均为 0.5171。The identifier does not resolve ranking.
- [指令微调报告](https://aclanthology.org/2025.ccl-2.43.pdf#page=1)按中文题名、正文、署名和会议目录著录。ACL 条目的作者字段与中文目录有出入，原文首页英文标题也误指另一任务。The PDF byline and CIPS programme agree on Nanshu Li. The English heading is inconsistent with the Chinese title and results.
- [数据申请规则](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)列出保密承诺和非营利研究限制。训练 800、验证 200、测试 500，测试集不公开。未确认赛后申请是否开放。The submission rules do not establish a current download right.

- `ds-tcm-tbosd` [TCM-TBOSD](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md)
- `tcm-tbosd` [TCM-TBOSD 辨证论治评测](https://aclanthology.org/2025.ccl-2.45/)
- `ccl25-tcm-augmentation` [CCL25-Eval任务9系统报告:中医辨证辨病及处方生成中的少样本数据增强方法](https://aclanthology.org/2025.ccl-2.41/)
- `ccl25-tcm-retrieval` [CCL25-Eval任务9系统报告:一种面向中医辨证与处方生成任务的检索增强大模型方法](https://aclanthology.org/2025.ccl-2.42/)
- `ccl25-tcm-instruction` [CCL25-Eval 任务9系统报告:基于大模型及指令微调方法的中医辨证辨病及中药处方生成研究](https://aclanthology.org/2025.ccl-2.43/)
- `ccl25-tcm-multitask` [System Report for CCL25-Eval Task 9: Leveraging Chain-of-Thought and Multi-task Learning for Optimized Traditional Chinese Medicine Diagnosis and Treatment](https://aclanthology.org/2025.ccl-2.44/)

## 2. 从评测追到研究团队与专利 / People and patent families

[论文首页](https://aclanthology.org/2025.ccl-2.45.pdf)与[齐鲁工业大学报道](https://nlp.qlu.edu.cn/2026/0213/c12219a272487/page.htm)可交叉核对合作单位和人员。鹿文鹏、管红娇、王怡斐是任务总结作者。[李运伦](https://kycxtd.sdutcm.edu.cn/lylkycxtd/tdsxkxj.htm)参加扁仓研讨会，未列为这篇论文的作者。公开研讨方向不代表数据已经发布或已经完成临床验证。

The overview identifies task authors. The workshop report documents participation in planning, not authorship, model validation or a dataset release.

- `person-wang-yifei-sdutcm` [王怡斐](https://nlp.qlu.edu.cn/2026/0213/c12219a272487/page.htm)
- `person-li-yunlun-sdutcm` [李运伦](https://kycxtd.sdutcm.edu.cn/lylkycxtd/tdsxkxj.htm)
- `person-lu-wenpeng` [鹿文鹏](https://nlp.qlu.edu.cn/wenpeng_lu/)
- `person-guan-hongjiao` [管红娇](http://jsxb.scsc.cn/introlist_76/794.html)

[团队专利目录](https://nlp.qlu.edu.cn/wenpeng_lu/)第 9 项和 CN121117287B 可交叉核对鹿文鹏、管红娇的发明人身份。该申请与任务共享研究人员，未核实是否使用同一批病例。国际公布 WO2023029500A1 与中国公开、授权文本属于同一组。

Seven new families and two existing families were checked by application number, priority, family identifier and publication dates. The documents are technical descriptions. No clinical or legal conclusion is inferred.

- `patent-cn121117287b` 基于语义驱动和舌象补全的草药推荐方法和系统 · [CN121117287B](https://patents.google.com/patent/CN121117287B/zh) / [CN121117287A](https://patents.google.com/patent/CN121117287A/zh)
- `patent-cn108182967a` 用舌苔图像特征预测药材 · [CN108182967A](https://patents.google.com/patent/CN108182967A/zh)
- `patent-cn116682536a` 改进 Bert4Rec 的中医药方推荐方法 · [CN116682536A](https://patents.google.com/patent/CN116682536A/zh)
- `patent-cn116884567a` 结合舌象特征与处方库检索的中药推荐 · [CN116884567A](https://patents.google.com/patent/CN116884567A/zh)
- `patent-cn117216407b` 中药饮片开立辅助系统 · [CN117216407B](https://patents.google.com/patent/CN117216407B/zh) / [CN117216407A](https://patents.google.com/patent/CN117216407A/zh)
- `patent-cn122177413a` 结合四诊信息、知识图谱和大模型的辅助分析 · [CN122177413A](https://patents.google.com/patent/CN122177413A/zh)
- `patent-wo2023029500a1` 分别分析舌苔与舌质的图像推荐系统 · [WO2023029500A1](https://patents.google.com/patent/WO2023029500A1/en) / [CN113707305A](https://patents.google.com/patent/CN113707305A/zh) / [CN113707305B](https://patents.google.com/patent/CN113707305B/zh)
- `pat-cn120913769` 基于多模态大模型的中医舌诊药饮推荐方法 · [专利](https://patents.google.com/patent/CN120913769B/zh) / [CN120913769A](https://patents.google.com/patent/CN120913769A/zh)
- `pat-cn120913881` 基于多模态中医大语言模型的数据分析方法、系统、终端及介质 · [CN120913881B](https://patents.google.com/patent/CN120913881B/zh) / [CN120913881A](https://patents.google.com/patent/CN120913881A/zh)

待核查 CN121725975B。背景提到中药，现阶段需进一步确认专利核心方案与中医任务的关系。Mention in prior art alone was insufficient for inclusion.

## 3. 日、韩舌象技术与知识服务 / Japanese and Korean publications

日本文献从采集条件、图像分割到齿痕提取分别记录。另列一项涉及东洋医学数据库的移动服务。韩国文献补入分波长采集装置，并为两个已有编号核实申请公开与授权文本。按同族归并，未将设备一律标为 AI 模型。

Nine new Japanese families include capture hardware, image processing and one mobile information service. One new Korean family covers sequential imaging. Two Korean application documents resolve to existing grants. Family links describe the publications checked, not an exhaustive legal search.

| 研究问题 / Topic | 公开和授权文本 / Publications | 同族编号 / Family |
| --- | --- | --- |
| 用舌缘轮廓定位齿痕 `patent-jp6696222b2` | [JP6696222B2](https://patents.google.com/patent/JP6696222B2/ja) · [JP2017148386A](https://patents.google.com/patent/JP2017148386A/ja) | 59739315 |
| 对像素分组以分离舌面和背景 `patent-jp2019180749a` | [JP2019180749A](https://patents.google.com/patent/JP2019180749A/ja) | 68337398 |
| 按寒热虚实筛选舌象参考图 `patent-jp5385948b2` | [JP5385948B2](https://patents.google.com/patent/JP5385948B2/ja) · [JP2013017660A](https://patents.google.com/patent/JP2013017660A/ja) | 47689705 |
| 同步测量舌面颜色与三维形状 `patent-jp6593866b2` | [JP6593866B2](https://patents.google.com/patent/JP6593866B2/ja) · [JP2016221212A](https://patents.google.com/patent/JP2016221212A/ja) | 57746741 |
| 分别对齐嘴部与伸出的舌头 `patent-jp7104913b2` | [JP7104913B2](https://patents.google.com/patent/JP7104913B2/ja) · [JP2019213652A](https://patents.google.com/patent/JP2019213652A/ja) | 68917930 |
| 让舌照实时画面对齐屏幕轮廓 `patent-jp2016209313a` | [JP2016209313A](https://patents.google.com/patent/JP2016209313A/ja) | 57548896 |
| 稳定舌头位置的拍摄支架 `patent-jp6650205b2` | [JP6650205B2](https://patents.google.com/patent/JP6650205B2/ja) · [JP2016185281A](https://patents.google.com/patent/JP2016185281A/ja) | 57202926 |
| 从照片中测量舌色的色度坐标 `patent-jp2005137680a` | [JP2005137680A](https://patents.google.com/patent/JP2005137680A/ja) | 34689034 |
| 结合东洋医学资料的移动健康信息服务 `patent-jp2016018224a` | [JP2016018224A](https://patents.google.com/patent/JP2016018224A/ja) | 55233444 |
| 依次切换三种波长的舌象拍摄装置 `patent-kr101028999b1` | [KR101028999B1](https://patents.google.com/patent/KR101028999B1/ko) | 44050047 |
| 使用反射镜和扩散板的舌象成像装置 `pat-kr100971541b1` | [KR100971541B1](https://patents.google.com/patent/KR100971541B1/ko) · [KR20100027296A](https://patents.google.com/patent/KR20100027296A/ko) | 42178290 |
| 舌照校正与辅助分析系统 `pat-kr101809819b1` | [KR101809819B1](https://patents.google.com/patent/KR101809819B1/ko) · [KR20170099066A](https://patents.google.com/patent/KR20170099066A/en) | 59761313 |


## 4. 为什么同一份研究会有两个年份 / Publication dates

日期按来源区分。预印本提交、期刊网络首发和编入卷期可能相隔数年。表中的年份保留相应日期的含义。DOI 中的年份片段不能代替登记日期。

Dates below distinguish repository submission, online publication and issue assignment. Consult the journal when citing an issue. Two pairs at the end need a separate check before pooling results.

| 编号 / ID | arXiv | 网络首发 / Online | 卷期 / Issue | 期刊 / Journal |
| --- | --- | --- | --- | --- |
| acukg | — | 2025-10-22 | 2026-02-01 | [10.1093/jamia/ocaf179](https://doi.org/10.1093/jamia/ocaf179) |
| tcm-kg-llm | — | 2025-07-02 | 2026-06 | [10.1007/s12539-025-00735-1](https://doi.org/10.1007/s12539-025-00735-1) |
| tcm-ms-tox | — | 2024-12-20 | 2025-01-14 | [10.1021/acs.analchem.4c05311](https://doi.org/10.1021/acs.analchem.4c05311) |
| surv-gu2013 | — | 2013-09-24 | 2014-11-01 | [10.1093/bib/bbt063](https://doi.org/10.1093/bib/bbt063) |
| tcm-decoction-textcnn | — | 2024-01-09 | 2025-04-26 | [10.1080/10255842.2024.2302225](https://doi.org/10.1080/10255842.2024.2302225) |
| face-rx-conv | [2018-12-17](https://arxiv.org/abs/1812.06847) | 2019-10-14 | 2019-12 | [10.1007/s11042-019-08118-7](https://doi.org/10.1007/s11042-019-08118-7) |
| pulse-gamma-index | [2014-02-21](https://arxiv.org/abs/1402.6649) | 2006-08-21 | 2007-09 | [10.1016/j.ctim.2006.06.004](https://doi.org/10.1016/j.ctim.2006.06.004) |
| pulse-ppw-pregnancy | [2019-10-03](https://arxiv.org/abs/1910.01726) | 2019-11-10 | 2020-01 | [10.1002/cnm.3272](https://doi.org/10.1002/cnm.3272) |

[脉图分类文章](https://pubmed.ncbi.nlm.nih.gov/17709064/)于 2006 年网络发表，2007 年见刊，2014 年才上传 arXiv。The late arXiv deposit does not indicate a new experiment.

- [四人预印本](https://arxiv.org/abs/1604.03443)与[五人期刊论文](https://doi.org/10.1016/j.ins.2016.09.031)研究相近任务。作者、题名不同，暂未认定两者为同一作品。The relationship between the cohorts is unknown.
- [2023 年预印本](https://arxiv.org/abs/2304.12828)和[2024 年期刊论文](https://pubmed.ncbi.nlm.nih.gov/39415223/)均使用 PrescDRL 这一名称，题名和部分署名有变化。They are linked reports, not evidence of two independent evaluations.

- `paper-face-joint-2017` [用舌、面与舌下图像研究糖尿病和糖调节受损](https://doi.org/10.1016/j.ins.2016.09.031)
- `paper-prescdrl-2024` [PrescDRL 如何评估多次就诊中的处方规划](https://doi.org/10.1186/s13020-024-01005-w)

按期刊网络首发年列出已确认的期刊记录，分别保留卷期日期和 arXiv 首次上传日。Journal records use online publication year, with separate issue and repository dates.
