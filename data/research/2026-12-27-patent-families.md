# 怎么判断两份中医 AI 专利是不是同一项申请

[English](#english) · [专利索引](../../wiki/Patents.md) · 2026-12-27 核对

检索“中药推荐”会同时看到选药、方剂排序和处方生成。先看模型输出什么，再查申请号、同族编号和公开日期。下面每行按专利族归并，点公开号看对应文本。

| 研究问题 | 可对照的公开文本 | 核对重点 |
| --- | --- | --- |
| 用两张图汇总症状和证型，再推荐中药 | [CN112820375A](https://patents.google.com/patent/CN112820375A/zh) · [CN112820375B](https://patents.google.com/patent/CN112820375B/zh) | 两个图卷积网络分别汇总症状、证型等信息，分类器再给出候选中药集合。没有给药顺序的输出可用集合指标比较。 |
| 用知识图谱表示一组症状并生成中药处方 | [CN114121212B](https://patents.google.com/patent/CN114121212B/zh) · [CN114121212A](https://patents.google.com/patent/CN114121212A/zh) | 先把药性、功效等属性和症状用药关系连起来，再用一组症状检索候选中药。复查时应区分图谱中已有的关系和留出的测试处方。 |
| 按证候划分症状与用药关系 | [CN115171842A](https://patents.google.com/patent/CN115171842A/zh) · [CN115171842B](https://patents.google.com/patent/CN115171842B/zh) | 先按证候分组，再在每一组内统计症状和用药的联系。比较时应记录预测阶段能否取得证候标签。 |
| 同时预测处方和中药之间的关系 | [CN116665849A](https://patents.google.com/patent/CN116665849A/zh) | 模型在推荐药物的同时学习哪些中药经常配对。比较结果时应检查正例和负例的选取方式。 |
| 把处方共现与中药知识结合起来推荐草药 | [CN116631612B](https://patents.google.com/patent/CN116631612B/zh) · [CN116631612A](https://patents.google.com/patent/CN116631612A/zh) | 症状和药物的共现图记录了既往处方习惯，药物一侧还加入知识图谱。去掉其中一路再比较，可以检查两种信息各自的作用。 |
| 用证型连接症状和方剂 | [CN117854682A](https://patents.google.com/patent/CN117854682A/zh) | 一组关系连接症状和证型，另一组连接证型和方剂。研究者可分别检查证型识别错误和方剂排序错误。 |
| 把体质和症状一起用于方剂排序 | [CN120878091A](https://patents.google.com/patent/CN120878091A/zh) | 把症状、体质和方剂连成图，再结合历史诊疗数据给出候选方剂。可比较加入体质前后的排序变化。 |
| 把常见病用药知识迁移到罕见病处方研究 | [CN115424696A](https://patents.google.com/patent/CN115424696A/zh) · [CN115424696B](https://patents.google.com/patent/CN115424696B/zh) | 方案先生成药名序列，再预测每味药的剂量。评测时可把选药错误和剂量误差分开统计。 |
| 从多种来源整理用药信息，分别分析药效和安全问题 | [CN120199413B](https://patents.google.com/patent/CN120199413B/zh) · [CN120199413A](https://patents.google.com/patent/CN120199413A/zh) | 把多种来源的数据组织成图，再分给不同的智能体。核查时应分别看药效和安全判断用了哪些资料。 |
| 结合分子结构和症状编码推荐中药 | [CN120260795A](https://patents.google.com/patent/CN120260795A/zh) | 系统同时读取草药相关分子结构和症状数据。复查时先确认分子记录怎样对应到具体药材。 |
| 在已知处方较少时推荐方剂并追溯依据 | [CN122677197A](https://patents.google.com/patent/CN122677197A/zh) | 统一症状和中药名称，再对图中不同关系赋予不同权重。可以按常见和少见组合分别检查推荐结果。 |
| 从中医古籍整理问诊模型所用的知识 | [CN120932863A](https://patents.google.com/patent/CN120932863A/zh) | 系统转录古籍，把疾病、药物、方剂与禁忌拆成可检索的条目，再用于问诊。核查时要保留原文版本和拆分位置。 |
| 日本早期通过网络提交汉方问诊表的系统 | [JP2001357131A](https://patents.google.com/patent/JP2001357131A/ja) | 将主诉、问诊和舌诊选项传到服务器，返回相应的汉方处方信息。可用来追溯网络问诊表怎样组织输入。 |
| 用体征对照表记录日本汉方体质判断 | [JP2005267360A](https://patents.google.com/patent/JP2005267360A/ja) | 把体征和体质分类放在同一张矩阵表中，记录各项之间的对应关系。可作为对照表式分类的历史资料。 |
| 查找需要相互鉴别的汉方制剂 | [JP2010198343A](https://patents.google.com/patent/JP2010198343A/ja) · [JP5470647B2](https://patents.google.com/patent/JP5470647B2/ja) | 系统保存汉方制剂资料以及容易混淆的制剂之间的链接，便于逐项比较。申请公开文本和授权公告可对照阅读。 |
| 韩国韩药处方转交与调剂进度通知系统 | [KR20260046653A](https://patents.google.com/patent/KR20260046653A/ko) | 系统按位置查找能接收处方的调剂点，传递预计到访时间和配药完成通知。推荐对象是服务地点。 |
| 多传感器脉象采集与自动调压 | [CN104224138A](https://patents.google.com/patent/CN104224138A/zh) · [CN104224138B](https://patents.google.com/patent/CN104224138B/zh) | 采集装置可以调整施加的压力。重做信号分析时，要把测量压力和传感器位置同脉象信号一起记录。 |

### 三种最容易重复计数的情况

- **同一申请的两次公开**。[脉象采集装置](https://patents.google.com/patent/CN104224138A/zh)在 2014 年 12 月公开，[授权公告](https://patents.google.com/patent/CN104224138B/zh)在 2016 年 5 月发布。两者的申请号均为 CN201410376708.7A。上海中医药大学的[钱鹏](https://zhongyi.shutcm.edu.cn/2023/1213/c7141a157320/page.htm)和[王忆勤](https://zhongyi.shutcm.edu.cn/2023/1213/c7141a157327/page.htm)都在个人资料中列出这项工作。
- **同族中的不同申请**。[中国公开文本](https://patents.google.com/patent/CN122201701A/zh)与[国际公开文本](https://patents.google.com/patent/WO2026124215A1/zh)的同族编号均为 100052371。申请号分别是 CN202411813206.6A 和 PCT/CN2025/137760。研究布局时保留两个申请号，数发明家族时合为一项。
- **同题材、不同方法**。[按证候分图](https://patents.google.com/patent/CN115171842A/zh)与[同时学习配伍关系](https://patents.google.com/patent/CN116665849A/zh)的同族编号分别为 83497841、87718209。即使两项都有王晓玲和岳文静署名，也要分开记录。

专利引文可能由审查员列入。共同署名不能单独证明师生关系。当前权利状态以对应登记簿为准。

## English

[Patent index](../../wiki/Patents_EN.md) · Checked 2026-12-27

When searching for herbal recommendations, separate selection of individual herbs from formula ranking and sequence generation. Each row groups publications by family. Follow a publication number to check the underlying record.

| Research question | Publications | What to check |
| --- | --- | --- |
| Herb selection with two graph networks | [CN112820375A](https://patents.google.com/patent/CN112820375A/zh) · [CN112820375B](https://patents.google.com/patent/CN112820375B/zh) | Two graph networks aggregate symptom and pattern information. A classifier returns a set of herbs that can be evaluated without assuming an order. |
| Generating prescriptions from grouped symptoms and a knowledge graph | [CN114121212B](https://patents.google.com/patent/CN114121212B/zh) · [CN114121212A](https://patents.google.com/patent/CN114121212A/zh) | The graph connects herb properties with symptom and prescription records. Check which relationships were already present when testing held-out prescriptions. |
| Herb recommendation with pattern-specific graphs | [CN115171842A](https://patents.google.com/patent/CN115171842A/zh) · [CN115171842B](https://patents.google.com/patent/CN115171842B/zh) | The method constructs a symptom and herb matrix for each diagnostic pattern. Check whether the pattern label is available at prediction time. |
| Learning prescriptions and herb relationships together | [CN116665849A](https://patents.google.com/patent/CN116665849A/zh) | Joint tasks predict herb sets and relationships between herbs. The way positive and negative examples were constructed matters for interpretation. |
| Combining prescription co-occurrence with herb knowledge | [CN116631612B](https://patents.google.com/patent/CN116631612B/zh) · [CN116631612A](https://patents.google.com/patent/CN116631612A/zh) | The design combines co-occurrence graphs with knowledge about herbs. Testing each input separately helps assess its contribution. |
| Linking symptoms to formulas through diagnostic patterns | [CN117854682A](https://patents.google.com/patent/CN117854682A/zh) | One hypergraph links symptoms to patterns and another links patterns to formulas. Pattern errors can be distinguished from ranking errors. |
| Ranking formulas using symptoms and constitution | [CN120878091A](https://patents.google.com/patent/CN120878091A/zh) | A graph represents symptoms, constitution and formulas alongside past encounter data. Compare rankings with and without constitution features. |
| Transfer learning for rare disease prescription research | [CN115424696A](https://patents.google.com/patent/CN115424696A/zh) · [CN115424696B](https://patents.google.com/patent/CN115424696B/zh) | The system first generates herb names and then estimates the amount for each herb. Selection and dose errors require separate measures. |
| Separate agents for efficacy and safety information | [CN120199413B](https://patents.google.com/patent/CN120199413B/zh) · [CN120199413A](https://patents.google.com/patent/CN120199413A/zh) | A graph combines several types of records. Separate agents examine efficacy and safety. Trace the evidence provided to each agent. |
| Linking molecular features to symptom records | [CN120260795A](https://patents.google.com/patent/CN120260795A/zh) | The system uses molecular structures and encoded symptoms. Reuse requires knowing how each molecular record was mapped to an herb. |
| Interpreting recommendations from sparse prescription data | [CN122677197A](https://patents.google.com/patent/CN122677197A/zh) | Standardized symptoms and herbs are linked by weighted relationships. Compare results separately for common and infrequent combinations. |
| Preparing classical medical texts for a consultation model | [CN120932863A](https://patents.google.com/patent/CN120932863A/zh) | The method transcribes and separates passages on diseases, herbs, formulas and cautions. Retain the source edition and passage boundaries for verification. |
| An early networked Kampo questionnaire | [JP2001357131A](https://patents.google.com/patent/JP2001357131A/ja) | The system sends structured answers on complaints, history and tongue findings to a server that returns Kampo prescription information. |
| A matrix for Kampo constitution assessment | [JP2005267360A](https://patents.google.com/patent/JP2005267360A/ja) | A worksheet relates reported physical features to constitution categories. It documents a historical table-based classification method. |
| Comparing similar Kampo preparations | [JP2010198343A](https://patents.google.com/patent/JP2010198343A/ja) · [JP5470647B2](https://patents.google.com/patent/JP5470647B2/ja) | Linked preparation records let readers compare alternatives that require differentiation. Both the application and grant publication are listed. |
| Routing Korean medicine prescriptions to nearby dispensaries | [KR20260046653A](https://patents.google.com/patent/KR20260046653A/ko) | The system locates nearby dispensaries, transmits arrival times and reports dispensing completion. It ranks service locations. |
| Pressure control in multisensor pulse recording | [CN104224138A](https://patents.google.com/patent/CN104224138A/zh) · [CN104224138B](https://patents.google.com/patent/CN104224138B/zh) | The instrument adjusts pressure during pulse acquisition. For signal comparisons, document pressure and sensor position alongside the waveform. |

### Three ways to avoid counting a result twice

- **Two publications, one application.** The [pulse recorder application](https://patents.google.com/patent/CN104224138A/zh) was published in December 2014 and its [grant](https://patents.google.com/patent/CN104224138B/zh) in May 2016. Both use CN201410376708.7A. Institutional profiles for [Peng Qian](https://zhongyi.shutcm.edu.cn/2023/1213/c7141a157320/page.htm) and [Yiqin Wang](https://zhongyi.shutcm.edu.cn/2023/1213/c7141a157327/page.htm) list the work.
- **Two applications, one family.** The [Chinese publication](https://patents.google.com/patent/CN122201701A/zh) and the [international publication](https://patents.google.com/patent/WO2026124215A1/zh) share family 100052371. Keep CN202411813206.6A and PCT/CN2025/137760 for filing counts, and group them for family counts.
- **Similar topic, different methods.** The [pattern-specific graphs](https://patents.google.com/patent/CN115171842A/zh) and [herb relationship prediction](https://patents.google.com/patent/CN116665849A/zh) have family identifiers 83497841 and 87718209. Keep them separate even though both name Xiaoling Wang and Wenjing Yue.

Examiners can add patent citations. A shared inventor list alone does not establish supervision. Check the relevant register for current rights.
