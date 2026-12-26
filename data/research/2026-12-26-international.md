# 跨来源核对与海外检索 · 2026-12-26

本轮以公开题录、版本和研究说明为依据，不收录病历、图像、题库原件或未公开资料。代码许可、数据授权、数据访问和医学有效性各自独立。工作持续进行中。

## 数据项目与授权 · Dataset projects and terms

从缺获取说明或许可备注的 120 项中，按已收录 GitHub 地址筛出 33 项，涉及 34 个仓库。读取公开目录与说明，核对版本、项目和数据的许可范围。33 个项目仓库取得提交号。MedDialog 原入口返回 404，改用学会题录及另一项目说明，保留旧地址。下表的“文件可见”只说明发布清单中出现文件或数据目录。原始内容、完整性及下载权限并未逐项验证。

- TCM-SO 按 DataCite 对照 v4.8、v4.10、v4.14，保留原有目录 ID。仓库名不能代表当前发布版。
- 对照 TCM-SD 与 TCM-DiagCommit 各自声明。后者的任务许可不自动解决上游病例的使用条件。TCM-Lung 的处理总量与公开子集分开计算。
- The review covered public project documentation and versioned listings. The count of documented terms includes unresolved permissions. No original data are included.

| 目录 ID | 对照来源 | 获取方式 | 许可与限制 |
| --- | --- | --- | --- |
| `awesome-cmed-nlp` | [awesome_Chinese_medical_NLP](https://github.com/GanjinZero/awesome_Chinese_medical_NLP/tree/794326e5d53bcce46032d2b18d2067977957655c) | catalog-public-fulltext-unverified | Each linked resource has its own terms. |
| `tcm-ancient-books` | [TCM-Ancient-Books](https://github.com/xiaopangxia/TCM-Ancient-Books/tree/db0155dc7c42b9c6b3736896661f317c7110038f) | public-files | No transcription licence confirmed. Check the source edition for each title. |
| `ds-tcm-aqa61` | [TCM-AQA61](https://github.com/FrancisXZhang/cme-aqa/tree/47f4015a5cecbb881d0fc5b5e34eca7f075eb45c) | public-source-downloads | The project licence explicitly covers video and CSV annotations under CC BY-NC 4.0. Verify conditions for human-subject materials. |
| `ds-best4sdt` | [TCM-BEST4SDT](https://github.com/DYJG-research/TCM-BEST4SDT/tree/60407f21403b3097a84bc9bb206b4715c296ecc6) | public-files | The repository lists Apache-2.0. It does not establish rights to all source data. |
| `ds-tcmbench` | [TCMBench](https://github.com/ywjawmw/TCMBench/tree/c3168875e299627472085c58a6b312c041ba6494) | sample | No data licence confirmed on the project page. Check original sources separately. |
| `ds-tcmeval-sdt` | [TCMEval-SDT](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef) | public-source-downloads | The Scientific Data article identifies CC BY 4.0 for the Figshare benchmark. Verify individual case provenance. |
| `ds-med-exam` | [Medical-LLMs-Chinese-Exam](https://github.com/jingnant/Medical-LLMs-Chinese-Exam/tree/363d2236dc3eaeaaac2c2a98e042772a8bb3dc5c) | public-files | The repository lists Apache-2.0. It does not establish rights to all source data. |
| `ds-chp-tcm` | [ChP-TCM](https://github.com/QLU-NLP/BianCang/tree/aa6295e24f78aff8165b57e634239db376b9595d) | public-files | Verify Chinese Pharmacopoeia source rights separately. No independent dataset licence confirmed. |
| `ds-opentcm-kg` | [OpenTCM-KG](https://github.com/OpenTCM01/OpenTCM/tree/52cefa4267f7d6ee06d0fefea405894bae015b05) | check-provider | MIT covers the implementation. Corpora, extracted records, indexes and third-party materials have separate terms. |
| `ds-chatmed-kg` | [TCM_KG](https://github.com/ywjawmw/TCM_KG/tree/f6d5401274c16806ec76800fff995cbd920c218f) | public-files | No data licence confirmed on the project page. Check original sources separately. |
| `ds-tcm-sd` | [TCM-SD](https://github.com/Borororo/ZY-BERT/tree/72a89518392ec28f5dc1c8ed252a6c127ca2145b) | public-files | CC BY-NC-SA 4.0 for the dataset. MIT for code. The pretraining corpus excludes some journal sources. |
| `ds-tcm-lung` | [TCM-Lung](https://github.com/2020MEAI/PresRecST/tree/3062364d11976f10ac1a5034746a70f01f9933a2) | sample | Only a coded subset is described as public. No general reuse licence confirmed. |
| `ds-tcm-pd` | [TCM-PD](https://github.com/yao8839836/PTM/tree/597cf09fece58c787093212c4063c3ca9aeea633) | public-files | CKCEST data for research only. Commercial exploitation and sale prohibited by the source. |
| `ds-cmexam` | [CMExam](https://github.com/williamliujl/CMExam/tree/fadb22c89beb1b7115dc36460ba792eb96b7b972) | public-files | The project lists Apache-2.0 but separately limits the questions to academic and research use. |
| `ds-promptcblue` | [PromptCBLUE](https://github.com/michael-wzhu/PromptCBLUE/tree/b0753a61a7c1f4e1ae171109f8a59037ff0a5543) | sample | Examples only in this repository. Consult the task platform for authorised downloads and use. |
| `ds-cmedqa` | [cMedQA](https://github.com/zhangsheng93/cMedQA/tree/9c7c45bdb4a55eef8cc61bfc53b8c159666cc1b1) | public-files | The authors allow non-commercial research. Check upstream content and privacy conditions separately. |
| `ds-cmedqa2` | [cMedQA2](https://github.com/zhangsheng93/cMedQA2/tree/85feb9278c3ae552c591205cbf3e828368c91f8f) | public-files | The authors allow non-commercial research. Check upstream content and privacy conditions separately. |
| `ds-meddialog` | [MedDialog](https://aclanthology.org/2020.emnlp-main.743/) | check-provider | The project credits haodf.com for Chinese dialogues. Verify permissions separately. |
| `ds-cmekg` | [CMeKG](https://github.com/king-yyf/CMeKG_tools/tree/8975d942a74ab49d35829de877411267095422da) | metadata-and-examples | MIT is a repository label. Full graph terms are unverified. |
| `ds-cblue` | [CBLUE](https://github.com/CBLUEbenchmark/CBLUE/tree/6a2c54f6a69265a33181c752a5350277149b8883) | check-provider | The repository lists Apache-2.0. It does not establish rights to all source data. |
| `ds-imcs21` | [IMCS-21](https://github.com/lemuria-wchen/imcs21/tree/836048f491704011dba229a5bd04db5f7f4d2bbe) | public-files | No data licence confirmed on the project page. Check original sources separately. |
| `ds-webmedqa` | [webMedQA](https://github.com/hejunqing/webMedQA/tree/8521bbb5a61eae6021b10806b6f84edafa0bbe18) | public-files | The repository lists Apache-2.0. It does not establish rights to all source data. |
| `ds-tonguedx` | [TongueDx](https://github.com/tonguedx/tonguedx/tree/bb47b1ca7ccc68b49b96963d308c398cd73d953e) | gated | Application required. Academic research only. The authors specify a warning for trained model outputs. |
| `ds-tcmp-300` | [TCMP-300](https://github.com/winycg/TCMP-300/tree/aebe5296fadd51e9ee75cc91dfd826f5146e09f1) | metadata-and-examples | Check rights for each source image. No blanket dataset licence confirmed. |
| `ds-six-meridian` | [六经辨证数据集](https://github.com/JustinWYJ/TCMdataset/tree/12c26088826ead12c3421095e29d511268aea4f3) | public-files | No data licence confirmed on the project page. Check original sources separately. |
| `ds-tcmdi` | [TCMDI](https://github.com/hellowangqian/TCMDI/tree/2658876870d39064e7770c3db819a6284a21fc2a) | check-provider | No data licence confirmed on the project page. Check original sources separately. |
| `ds-vietmedkg` | [VietMedKG](https://github.com/HySonLab/VietMedKG/tree/9fbbd52d2fa22f556f0c8b3a5cc2720b8445812e) | public-files | Project README declares MIT. Check source graph and underlying references separately. |
| `ds-tcm-rx-dose` | [治法–处方与药材剂量表](https://github.com/lin-haust/TCM-prescription-datasets/tree/0bdcb224a0431db4c89037e0c6d5545fe289330d) | public-files | No data licence confirmed on the project page. Check original sources separately. |
| `ds-tcm-diagcommit` | [TCM-DiagCommit](https://github.com/Ethan-ai637/TCM-DiagCommit/tree/5dfea9a6fd5ec826e4ab391548fac88e81a5be46) | public-files | Authors label derived tasks CC BY 4.0 and code MIT. The source TCM-SD separately declares CC BY-NC-SA 4.0. Resolve the scope before reuse. |
| `bench-tcwmsdt-2026` | [TCWMSDT：面向脾胃病中西医辨证论治任务的大模型多维度评测框架](https://github.com/DYJG-research/TCWMSDT/tree/6b0b5763593e4719c4f0ca69f011bbaaf368edc4) | public-files | The repository lists Apache-2.0. It does not establish rights to all source data. |
| `repo-kiang-tcml-2020-cdb6ca77` | [kiang/tcml](https://github.com/kiang/tcml/tree/ed978adbe4213b0125a9fc44e06da93b04e551a7) | public-files | CC BY for data with attribution to the issuing health authority. MIT for code. |
| `repo-pinellia7ternata-tcm-symptom-ontology-v4-10-2026-d92753b6` | [TCM-SO 中医症状本体](https://github.com/Pinellia7ternata/TCM-Symptom-Ontology-v4.10/tree/2f0fea533e9a7d037cd56f078057d6899777c0e1) | public-files | CC BY 4.0 for the ontology deposit. Check third-party terminology terms separately. |
| `ds-tcmphal` | [TCMPHal](https://github.com/hanninaa/TCMP/tree/5fac16bc7c0396107e11113259da47ecce33a882) | public-files | No data licence confirmed on the project page. Check original sources separately. |

## 日韩与美国专利 · Patent families

检索日文舌診、舌画像、脈診，韩文 한의학、맥진、설진、인공지능，以及英文 tongue imaging、pulse sensing 和 Chinese medicine。四组检索返回 59 个结果位置，选出 18 份待核文献。以公开原文页的申请号、公布日期和同族表对照旧库，核实 8 个新增同族，合计 11 个文本入口。对已有文本或仅有搜索摘要的候选不另计。本批未据聚合页判断有效性和权利范围。

Japanese, Korean and English patent searches. Family membership follows the representative publication table. National registers and additional family members need further checks.

| 代表文本 | 目录 ID | 申请号 | 同族号 | 其他阶段或地区 |
| --- | --- | --- | --- | --- |
| [JP2015226154A](https://patents.google.com/patent/JP2015226154A/ja) | `pat-jp2015226154a` | JP2014109299A | 54842651 | — |
| [JP2009028058A](https://patents.google.com/patent/JP2009028058A/ja) | `pat-jp2009028058a` | JP2007191848A | 40399286 | — |
| [JP6450085B2](https://patents.google.com/patent/JP6450085B2/en) | `pat-jp6450085b2` | JP2014083088A | 54596074 | JP2015202208A |
| [US9445732B2](https://patents.google.com/patent/US9445732B2/en) | `pat-us9445732b2` | US13/872,135 | 51789802 | US20140323886A1 |
| [KR20170143047A](https://patents.google.com/patent/KR20170143047A/ko) | `pat-kr20170143047a` | KR1020160075511A | 60939131 | — |
| [KR20250153619A](https://patents.google.com/patent/KR20250153619A/ko) | `pat-kr20250153619a` | KR1020240052383A | 97382535 | US20250325227A1 |
| [KR20200022110A](https://patents.google.com/patent/KR20200022110A/ko) | `pat-kr20200022110a` | KR1020180097824A | 69937945 | — |
| [KR101265849B1](https://patents.google.com/patent/KR101265849B1/en) | `pat-kr101265849b1` | KR1020120073169A | 48666513 | — |

待查公开号（尚无完整同族依据）　JP2025068199A、JP2015016268A、US20170258336A1、KR20200022106A、KR102794450B1、KR20230099938A、KR20190129342A、KR20190001382A、KR20140058806A、KR101033295B1。

## 博士项目与日韩团队 · Doctoral programmes and research teams

- 澳门科技大学中药学、中医学、中西医结合三个博士项目交叉核对。依院校名录列出 21 份新档案，为两位已有人物补院系列名依据。中文姓名配检索用拼音，不能仅按拼音并人。未把名录当作当年招生公告，亦未依据教师简历推测学生去向。
- 韩国韩医学研究院检索 KM Data、Digital Health、KM AI Convergence 等团队，查阅 23 个机构页面。以官方页面姓名及论文题目为据，按人员编号去重，选取 15 份可核对姓名与研究主题的档案。千叶大学和汉诊疗学名录新增 4 人。两组均不按研究生导师统计。
- The Macao faculty lists doctoral supervision separately by programme. KIOM and Chiba entries document research affiliations and published work only. Romanised names support discovery. Confirm current roles and openings with the institution.

| 档案 | 姓名 | 正式来源 |
| --- | --- | --- |
| `person-fan-jing-must` | 范竞 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-li-yu-must` | 李煜 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-zhang-kang-must` | 张康 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) |
| `person-yu-xi-must` | 于希 | [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-liang-qiuyu-must` | 梁秋语 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-yu-lili-must` | 于丽丽 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-wang-jue-must` | 王珏 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-wu-jianlin-must` | 伍建林 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-sun-zhiguang-must` | 孙志广 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-wu-qibiao-must` | 吴其标 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-chen-weiping-must` | 陈卫平 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-yang-guanhu-must` | 杨观虎 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-yan-peiyu-must` | 颜培宇 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) |
| `person-chen-min-must` | 陈敏 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-wu-mishan-must` | 武密山 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-xu-youhua-must` | 徐友华 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-luo-pei-must` | 罗培 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-li-jianwei-must` | 李健维 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-shao-le-must` | 邵乐 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-huang-chen-must` | 黄琛 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-meng-ziqi-must` | 蒙梓棋 | [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-kiom-1387` | 소지호 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1387?d=D00071&mid=a20103020402) |
| `person-kiom-10062` | 손윤희 | [研究院成果页](https://kiom.re.kr/organizationEng/department/10062?d=D00072&mid=a20103020502) |
| `person-kiom-1462` | 김지혜 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1462?d=D00071&mid=a20103020402) |
| `person-kiom-1109` | 성보석 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1109?d=D00072&mid=a20103020502) |
| `person-kiom-10117` | 이명구 | [研究院成果页](https://kiom.re.kr/organizationEng/department/10117?d=D00072&mid=a20103020502) |
| `person-kiom-1918` | 김대혁 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1918?d=D00071&mid=a20103020402) |
| `person-kiom-0851` | 전영주 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0851?d=D00071&mid=a20103020402) |
| `person-kiom-10245` | 안은경 | [研究院成果页](https://kiom.re.kr/organizationEng/department/10245?d=D00072&mid=a20103020502) |
| `person-kiom-0699` | 예상준 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0699?d=D00072&mid=a20103020502) |
| `person-kiom-0873` | 구현희 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0873?d=D00072&mid=a20103020502) |
| `person-kiom-1290` | 서수민 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1290?d=D00072&mid=a20103020502) |
| `person-kiom-0553` | 김근호 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0553?d=D00071&mid=a20103020402) |
| `person-kiom-0698` | 장현철 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0698?d=D00072&mid=a20103020502) |
| `person-kiom-0409` | 김철 | [研究院成果页](https://kiom.re.kr/organizationEng/department/0409?d=D00072&mid=a20103020502) |
| `person-kiom-1237` | 정창진 | [研究院成果页](https://kiom.re.kr/organizationEng/department/1237?d=D00069&mid=a20103020202) |
| `person-chiba-yoshiro-hirasaki` | 平崎能郎 | [团队名录](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) |
| `person-chiba-eriko-saito` | 齋藤江里子 | [团队名录](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) |
| `person-chiba-masahiko-suzuki` | 鈴木昌彦 | [团队名录](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) |
| `person-chiba-masahiko-nezu` | 根津雅彦 | [团队名录](https://www.m.chiba-u.jp/class/wakan/outline/staff.html) |
| `person-han-zitian` | 韩子天 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
| `person-li-ting-must` | 李婷 | [中西医结合博士名录](https://fc.must.edu.mo/page/id-16054.html?locale=zh_CN) · [中医学博士名录](https://fc.must.edu.mo/page/id-16049.html?locale=zh_CN) · [中药学博士名录](https://fc.must.edu.mo/page/id-16053.html?locale=zh_CN) |
