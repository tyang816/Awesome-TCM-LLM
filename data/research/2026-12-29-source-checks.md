# 一篇研究该算几次？ · What counts as one study?

[评测导读](https://tcmlm.cn/topics/evaluation-units/) · [English guide](https://tcmlm.cn/en/topics/evaluation-units/) · [回到目录](../../README.md) · [English index](../../README_EN.md)

做文献表时，先给每一列写清单位。同一项研究可以有好几种计数。做综述时要再分清研究方案、正式报告和不同版本。

Record the unit beside every count. When building a review, keep protocols, reports and earlier versions distinguishable.

## 哪些数字可以直接比较？ · What can be compared?

| 研究与原文位置 · Study and location | 读数方法 · How to read the count |
|---|---|
| [禁食前后脉象，方法 2.10 · Pulse recordings, §2.10](https://pmc.ncbi.nlm.nih.gov/articles/PMC13077120/) | 51 名参与者，三个时间点分别有 50、51、50 次合格记录，合计 151 次。每次测双手寸关尺。做两两比较需查看表注中的配对人数。<br>51 participants contributed 151 usable sessions across three visits, each covering six wrist positions. Consult the table notes for paired samples. |
| [吴沁蔚等，摘要方法 · Wu et al., Methods](https://opaj.napstic.cn/periodicalArticle/0120261000824750) | 598 个医案交给 5 个模型，得到 2,990 条输出。两位医师独立评判的是 Qwen3-Next-80B-A3B-Thinking 的 598 条，分歧由第三人裁决。<br>Five models answered the same 598 cases. Only one model’s 598 outputs received independent assessment by two clinicians with adjudication by a third. |
| [标准化考试，摘要方法 · Examination benchmark](https://xb.njucm.edu.cn/cn/article/doi/10.14148/j.issn.1672-0482.2024.1383) | 29,506 道题分布在 13 个学科。按题目汇总时，题量多的学科权重更高。<br>There were 29,506 questions across 13 subjects. Pooling questions gives more weight to the larger subjects. |
| [松果问诊，方法与结果 · Songguo, abstract](http://author.wst.ac.cn/zyyxdh/article/abstract/20260103001) · [站内解读](https://tcmlm.cn/items/songguo-consult-agent/) | 团队用 1,047 份病历建图，另列 500 个测试病例。两组有无重合需要查看研究设计。<br>The graph uses 1,047 records. Evaluation covers 500 complex cases. Check overlap before inferring how many people participated. |
| [日本东洋医学会 EKAT 目录 · Kampo index](https://www.jsom.or.jp/ebm/er/list.html) · [版本说明 · Versions](https://www.jsom.or.jp/ebm/er/about.html) | EKAT 2025 的 2026 年 2 月修订版列出 577 条随机试验摘要和 17 条荟萃分析摘要。荟萃分析可能引用目录中的试验。<br>The 594 abstracts cover 577 randomized trials and 17 meta-analyses. Check for overlap between the trials and the reviews. |

## 三份研究计划 · Three protocols

下列 DOI 标识 OSF 的预注册记录。DataCite 的 `types`、`dates` 和 `relatedIdentifiers` 分别给出文献类型、创建日期和上级项目。许可列仅抄录登记条目本身的标识。汇总研究结果时，还要寻找对应的完成报告。

These DOIs identify registrations. DataCite lists the record type, creation date and parent project. The license labels apply to the registrations. Locate a results report before extracting findings.

| 研究范围 · Scope | 登记与创建日期 · Registration created | 项目 · Parent | 登记许可 · License as recorded |
|---|---|---|---|
| 辨证与分类 · Pattern identification and classification | [2026-04-03](https://doi.org/10.17605/osf.io/2hyeq) | [bph3q](https://osf.io/bph3q) | [EPL-1.0](https://api.datacite.org/dois/10.17605/osf.io/2hyeq) |
| 古籍知识挖掘 · Knowledge mining from classical texts | [2026-04-15](https://doi.org/10.17605/osf.io/5z367) | [ys38r](https://osf.io/ys38r) | [CC-BY-4.0](https://api.datacite.org/dois/10.17605/osf.io/5z367) |
| 智能体与知识增强 · Agents and knowledge-grounded models | [2026-07-30](https://doi.org/10.17605/osf.io/kq8jx) | [u2nbr](https://osf.io/u2nbr) | [CC0-1.0](https://api.datacite.org/dois/10.17605/osf.io/kq8jx) |

## 同一论文的多个入口 · Matching versions

- 叶桦等的综述于 [2025 年 11 月 11 日网络首发](https://zyhs.cbpt.cnki.net/portal/journal/portal/client/paper/3e19461f3fb08c22b2659ea83eb41d5a)，[正式刊载于 2026 年 44 卷 12 期](https://zyhs.cbpt.cnki.net/portal/journal/portal/client/paper/0f09033955895702ddf283d406f60885)，页码 13–18、276。题名和六位作者一致。年表保留两个日期，统计发文只计一篇。
  The online release and issue record for Ye and colleagues share the same title and six authors. Keep both dates and count one publication.
- [TCM-R1 的会议记录](https://apweb2025.sau.edu.cn/Research_Papers.html)与[正式章节](https://doi.org/10.1007/978-981-95-5640-3_21)年份不同。引用章节时，按 [Crossref](https://api.crossref.org/works/10.1007/978-981-95-5640-3_21) 的 2026 年、五位作者和 322–337 页查找。
  TCM-R1 appeared at a 2025 conference. Cite the 2026 chapter using its five authors and page range.
- [胃癌辨证研究](https://pubmed.ncbi.nlm.nih.gov/18990336/)的 DOI 在[另一篇 2009 年文献](https://pubmed.ncbi.nlm.nih.gov/19912735/)中也能查到，且与 [OpenAlex](https://openalex.org/W4243228711) 的著录不同。暂按 PMID 18990336、2008 年 6 卷 11 期、1117–1121 页定位，等待原刊确认。
  The 2008 article and a different 2009 paper share a DOI in PubMed. OpenAlex gives a different identifier for the earlier article. Use PMID 18990336 and the page range while the discrepancy remains open.
- 两篇暂时只核到引文的论文可分别从[参考文献 15](https://qfsf.cbpt.cnki.net/portal/journal/portal/client/paper/faad47c1f89aea4d082e16c8b06b4831)和[参考文献 19](https://zgkc.cbpt.cnki.net/portal/journal/portal/client/paper/62dce40a1dadadd2a16ccfda56109648)追查。它们分别研究 PICO 指南问答和 GPTs 实体关系抽取。图谱大小、测试集和成绩仍待核查。
  The two cited studies on PICO question answering and GPTs extraction have citation-level evidence. Their evaluation details await the original reports.

## 如何核对个人贡献 · Checking contributions

[方剂知识增强论文](https://opaj.napstic.cn/periodicalArticle/0120241002466389)按作者与单位查贾勇哲、庄朋伟。[牛欣的教师资料第 1 页](https://jichu.bucm.edu.cn/docs/2024-10/8f2f1fcf4ddf422e9ad1420106f4353a.pdf#page=1)和[张苏雅拉吐的学位点报告第 7 页](https://physics.imun.edu.cn/upload/files/2024/12/2ad0bbaf4a93e5e6.pdf#page=7)可查指导资格。[CN120630921A](https://patents.google.com/patent/CN120630921A/zh)可查费翼城和钟志坚共同署名。报考前还需查当年招生目录。

The byline establishes authorship, the university documents support supervision roles, and the patent identifies co-inventors. Check the current admissions list for available places.

核查日期为 2026-12-29。后续优先查原刊勘误、两篇引文的原始文章、预注册项目的结果报告和年度招生目录。资料目录与原始材料的下载、训练及再发布权限分开核实。

Checked 2026-12-29. Follow-up work includes publisher corrections, the two original papers, reports linked to registrations and yearly admissions lists. Check access, training and redistribution terms at each source.
