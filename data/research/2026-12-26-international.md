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

## 医学文献与综述 · Indexed research and reviews

在 Europe PMC 检索 MED 题录，按 PMID 合并后 724 条。以 DOI、PMID、英文题名和已有别名作初筛。对 54 篇候选查阅核心记录，选入下表 39 篇。中文传统戏曲的多模态评测、与医学无关的同名缩写和只在背景提到中医的研究不能按标题检索量直接计入。

| 检索主题 | 返回位置数 |
| --- | ---: |
| 中医药与 AI、语言模型、深度学习、知识图谱 | 246 |
| 脉诊与舌图 | 119 |
| 针灸、机器学习、视觉和机器人 | 84 |
| 日韩、越南、藏医等传统医学与计算方法 | 135 |
| 数据集、基准、语料、术语本体 | 133 |
| 检索增强与大语言模型 | 56 |

卷期年份与首次发表年份不同时单列。Crossref 本轮请求遇到限流，未完成第二来源的出版变更复核。对照 Europe PMC 的文献类型与可见更正信息，不能据此断言不存在撤稿或更正。对无摘要的学会建议仅作题录提示。MFF-TDF 与同规模队列建立关联，未新增数据集计数。代码标签和原始数据授权分开判断。

PubMed identifiers, DOIs and normalised titles were compared against the bilingual catalogue. Index counts overlap. A second update and retraction audit remains open. No manuscripts or full datasets are archived here.

| 目录 ID | 出版年 | 研究内容 | 题录 |
| --- | --- | --- | --- |
| `paper-pmid-38573944` | 2024 | ChatGPT 在中医临床医学硕士入学考试中的表现 | [PMID](https://pubmed.ncbi.nlm.nih.gov/38573944/) · [DOI](https://doi.org/10.1371/journal.pone.0301702) |
| `paper-pmid-36321178` | 2022 | 中医领域本体的建设现状与概念分歧 | [PMID](https://pubmed.ncbi.nlm.nih.gov/36321178/) · [DOI](https://doi.org/10.24920/004151) |
| `paper-pmid-39238154` | 2024 | 将中西医结合临床指南组织成可计算的知识 | [PMID](https://pubmed.ncbi.nlm.nih.gov/39238154/) · [DOI](https://doi.org/10.1111/jebm.12639) |
| `paper-pmid-40328309` | 2024 | ISPO 症状表型本体与跨来源术语对齐 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40328309/) · [DOI](https://doi.org/10.1055/a-2576-1847) |
| `paper-pmid-34603473` | 2021 | TCDO 中药本体与语义标注系统 | [PMID](https://pubmed.ncbi.nlm.nih.gov/34603473/) · [DOI](https://doi.org/10.1155/2021/6637810) |
| `paper-pmid-35083328` | 2022 | 中医电子病历中的临床知识编码 | [PMID](https://pubmed.ncbi.nlm.nih.gov/35083328/) · [DOI](https://doi.org/10.1155/2022/2503779) |
| `paper-pmid-34413968` | 2021 | TCMNER 字符级中医实体识别和标注集 | [PMID](https://pubmed.ncbi.nlm.nih.gov/34413968/) · [DOI](https://doi.org/10.1155/2021/3544281) |
| `paper-pmid-23533534` | 2013 | 早期本体推理与中医辅助问答系统 | [PMID](https://pubmed.ncbi.nlm.nih.gov/23533534/) · [DOI](https://doi.org/10.1155/2013/317803) |
| `paper-pmid-29322929` | 2017 | OCMR 如何组织风湿病相关中药研究资料 | [PMID](https://pubmed.ncbi.nlm.nih.gov/29322929/) · [DOI](https://doi.org/10.1186/s12918-017-0510-5) |
| `paper-pmid-18585095` | 2008 | 中医网络本体的局部更新与复用 | [PMID](https://pubmed.ncbi.nlm.nih.gov/18585095/) · [DOI](https://doi.org/10.1016/j.jbi.2008.05.008) |
| `paper-pmid-20647520` | 2010 | 传统韩医药材本体的早期设计 | [PMID](https://pubmed.ncbi.nlm.nih.gov/20647520/) · [DOI](https://doi.org/10.1093/bioinformatics/btq424) |
| `paper-pmid-36142090` | 2022 | 四象体质问卷的机器学习选题研究 | [PMID](https://pubmed.ncbi.nlm.nih.gov/36142090/) · [DOI](https://doi.org/10.3390/ijerph191811820) |
| `paper-pmid-40342857` | 2025 | 用跨模态注意力对齐舌照和文字描述 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40342857/) · [DOI](https://doi.org/10.3389/fphys.2025.1580985) |
| `paper-pmid-40630393` | 2025 | GA-TongueNet 的复杂背景舌体分割 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40630393/) · [DOI](https://doi.org/10.3389/fphys.2025.1617647) |
| `paper-pmid-38560340` | 2024 | 韩医比较脉诊的强度记录方案 | [PMID](https://pubmed.ncbi.nlm.nih.gov/38560340/) · [DOI](https://doi.org/10.3831/kpi.2024.27.1.21) |
| `paper-pmid-39000825` | 2024 | S5Utis 不同拍摄条件下的舌体分割 | [PMID](https://pubmed.ncbi.nlm.nih.gov/39000825/) · [DOI](https://doi.org/10.3390/s24134046) |
| `paper-pmid-41047021` | 2026 | MFF-TDF 舌照与生理指标的多来源融合 | [PMID](https://pubmed.ncbi.nlm.nih.gov/41047021/) · [DOI](https://doi.org/10.1016/j.jare.2025.10.003) |
| `survey-pmid-37724302` | 2021 | 数字舌照分析的颜色、形态与纹理方法 | [PMID](https://pubmed.ncbi.nlm.nih.gov/37724302/) · [DOI](https://doi.org/10.1515/mr-2021-0018) |
| `paper-pmid-36752014` | 2023 | 舌诊设备技术评价应核对哪些信息 | [PMID](https://pubmed.ncbi.nlm.nih.gov/36752014/) · [DOI](https://doi.org/10.3969/j.issn.1671-7104.2023.01.016) |
| `paper-pmid-35124604` | 2022 | 裂纹舌图像的整体与局部特征分类 | [PMID](https://pubmed.ncbi.nlm.nih.gov/35124604/) · [DOI](https://doi.org/10.3233/thc-228026) |
| `paper-pmid-33326391` | 2021 | 用图卷积融合多通道腕脉信号 | [PMID](https://pubmed.ncbi.nlm.nih.gov/33326391/) · [DOI](https://doi.org/10.1109/jbhi.2020.3045274) |
| `paper-pmid-34861617` | 2022 | 从腕部脉搏声学信号提取分类特征 | [PMID](https://pubmed.ncbi.nlm.nih.gov/34861617/) · [DOI](https://doi.org/10.1016/j.cmpb.2021.106550) |
| `paper-pmid-34190451` | 2021 | 用光电容积描记信号辅助脉诊的仪器研究 | [PMID](https://pubmed.ncbi.nlm.nih.gov/34190451/) · [DOI](https://doi.org/10.13702/j.1000-0607.20210126) |
| `survey-pmid-35997110` | 2022 | 自动舌诊图像处理的难点与研究方法 | [PMID](https://pubmed.ncbi.nlm.nih.gov/35997110/) · [DOI](https://doi.org/10.1615/critrevbiomedeng.2022044392) |
| `paper-pmid-41182266` | 2025 | 针灸研究学会人工智能与数字健康小组的建议文章 | [PMID](https://pubmed.ncbi.nlm.nih.gov/41182266/) · [DOI](https://doi.org/10.1177/27683605251389440) |
| `survey-pmid-41558714` | 2026 | 人工智能如何参与针灸基础研究 | [PMID](https://pubmed.ncbi.nlm.nih.gov/41558714/) · [DOI](https://doi.org/10.13703/j.0255-2930.20250131-k0002) |
| `paper-pmid-41074510` | 2025 | 用深度相机和超声记录研究手法差异 | [PMID](https://pubmed.ncbi.nlm.nih.gov/41074510/) · [DOI](https://doi.org/10.13703/j.0255-2930.20250117-0002) |
| `paper-pmid-40229151` | 2025 | 针灸脑影像研究中使用人工智能的注意事项 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40229151/) · [DOI](https://doi.org/10.13703/j.0255-2930.20241124-0001) |
| `survey-pmid-39111799` | 2024 | 中英文数据库中的针灸人工智能研究趋势 | [PMID](https://pubmed.ncbi.nlm.nih.gov/39111799/) · [DOI](https://doi.org/10.13703/j.0255-2930.20231128-k0007) |
| `paper-pmid-37322986` | 2023 | 基于 Web of Science 的针灸人工智能文献计量 | [PMID](https://pubmed.ncbi.nlm.nih.gov/37322986/) · [DOI](https://doi.org/10.3934/mbe.2023504) |
| `paper-pmid-33415886` | 2020 | 针灸研究中的机器学习应用回顾 | [PMID](https://pubmed.ncbi.nlm.nih.gov/33415886/) · [DOI](https://doi.org/10.13703/j.0255-2930.20191026-0002) |
| `paper-pmid-34891785` | 2021 | 结合深度学习和体表比例的机器人穴位定位 | [PMID](https://pubmed.ncbi.nlm.nih.gov/34891785/) · [DOI](https://doi.org/10.1109/embc46164.2021.9629761) |
| `survey-pmid-32908491` | 2020 | 机器学习与针灸神经影像研究综述 | [PMID](https://pubmed.ncbi.nlm.nih.gov/32908491/) · [DOI](https://doi.org/10.1155/2020/8871712) |
| `survey-pmid-40491254` | 2025 | 中医药研究和产业中的人工智能应用 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40491254/) · [DOI](https://doi.org/10.1111/bcpt.70066) |
| `paper-pmid-42982505` | 2026 | 中医护理人员如何看待人工智能 | [PMID](https://pubmed.ncbi.nlm.nih.gov/42982505/) · [DOI](https://doi.org/10.1155/jonm/6814652) |
| `paper-pmid-41626222` | 2026 | 预测老年人体质类别及随时间的变化 | [PMID](https://pubmed.ncbi.nlm.nih.gov/41626222/) · [DOI](https://doi.org/10.3389/fmed.2026.1698576) |
| `survey-pmid-38464717` | 2024 | 人工智能与中医药产业现代化综述 | [PMID](https://pubmed.ncbi.nlm.nih.gov/38464717/) · [DOI](https://doi.org/10.3389/fphar.2024.1181183) |
| `paper-pmid-38274445` | 2023 | 人工智能时代中医师的角色与挑战 | [PMID](https://pubmed.ncbi.nlm.nih.gov/38274445/) · [DOI](https://doi.org/10.3389/fmed.2023.1336175) |
| `paper-pmid-40120454` | 2025 | 用高光谱与质谱数据判别西洋参产地 | [PMID](https://pubmed.ncbi.nlm.nih.gov/40120454/) · [DOI](https://doi.org/10.1016/j.saa.2025.126066) |

## 模型、版本和图像数据 · Model versions and image data

在 [Hugging Face](https://huggingface.co/models) 用 TCM、zhongjing、tongue、zhongyao、shennong、tibetan-medicine、chinese-medicine、korean_medicine、kampo、qihuang、bencao、bianque、zhongyi、herbal-medicine、acupoint、shizhen、lingdan、YiZhen、huangdi、TCMLLM 等 20 个检索词，按下载量查询，TCM 取至多 700 条，其他词各取至多 100 条。命中 500 个不同仓库名，含缩写误匹配和重复发布。从中检查 43 个仓库的公开文件名和可读说明。以下 9 个条目对应 14 个版本或发布目录。版本号存入目录，一条可含多个大小或格式。

Weights were neither downloaded nor tested. Counts below cover relevant files in the root listing only. Shard sequences were checked by name. Alternative formats and experimental files in the same folder do not imply distinct models.

- `hf-nycu-tcm-sd-embedding` [NYCU 中医证型检索 · Qwen3 Embedding](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD)
- `hf-nycu-tcm-sd-reranker` [NYCU 中医证型重排 · Qwen3 Reranker](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD)
- `hf-cmll-zhongjing-3-v2` [仲景 3 · 1.5B V2（CMLL）](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2)
- `hf-cmll-zhongjing-2` [仲景 2 · CMLL 发布版本](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge)
- `hf-vit-384-tongue-features` [ViT-384 舌象特征识别](https://huggingface.co/e1010101/vit-384-tongue-image)
- `hf-attenunet-tongue` [AttenUNet 舌体分割](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet)
- `hf-cptlight-shennong` [SHENNONG 神农 · 传统医药文本模型](https://huggingface.co/cptlight/shennong-1.5b-sft)
- `hf-bazaar-medicinal-plant` [五种中药图像分类示例](https://huggingface.co/Bazaar/cv_chinese_medicine_classification)
- `hf-qihuang-lsan` [岐黄 AI · LSAN 中医分类模型](https://huggingface.co/zw1223/qihuang-ai-model)

| 发布页 · Release | 版本 · Revision | 根目录权重文件数 · Files | 说明 · Notes |
| --- | --- | ---: | --- |
| [NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD/tree/4ed7b94b7fd008138022f665e36cf5aa43761582) | `4ed7b94b7fd0` | 1 | 权重 · Weights · 查项目条款 |
| [NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD/tree/58ac8e56d9f2e47dd203286eb0fdc1d139b46c4d) | `58ac8e56d9f2` | 2 | 权重 · Weights · 查项目条款 |
| [NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD/tree/3764c4b22f5b36316df7fa98701904de54e8c3af) | `3764c4b22f5b` | 1 | 权重 · Weights · 查项目条款 |
| [CMLL/ZhongJing-3-1_5b_V2](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2/tree/fc631fd976b195099905d86ff5707002bf4c1d9c) | `fc631fd976b1` | 2 | 权重 · Weights · 查项目条款 |
| [CMLL/ZhongJing-2-1_8b-merge](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge/tree/e04f3c823353953f7cd3225624dc8d4dba016fd5) | `e04f3c823353` | 2 | 权重 · Weights · other |
| [CMLL/ZhongJing-2-1_8b-4bit](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit/tree/bd470f933958954fcfb8fcc631fd6285171da8ec) | `bd470f933958` | 2 | 权重 · Weights · other |
| [CMLL/ZhongJing-2-0_5b1](https://huggingface.co/CMLL/ZhongJing-2-0_5b1/tree/30c199d4897681c310ae85f94a25567e1a4e6dde) | `30c199d48976` | 1 | 增量 · Adapter · other |
| [e1010101/vit-384-tongue-image](https://huggingface.co/e1010101/vit-384-tongue-image/tree/ec543434385f545b1a22fc89fbad8d4abbd1105a) | `ec543434385f` | 1 | 权重 · Weights · 查项目条款 |
| [Jiahao123/tongue_segmentation_attenunet](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet/tree/c661223d740e702d4d8a7e749e58a48ec2e19a83) | `c661223d740e` | 1 | 权重 · Weights · mit |
| [Jiahao123/tongue_segmentation_attenunet_YC_split](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split/tree/768482cc868c04a9b9acbeed24768835a4294d00) | `768482cc868c` | 1 | 权重 · Weights · mit |
| [cptlight/shennong-1.5b-sft](https://huggingface.co/cptlight/shennong-1.5b-sft/tree/6ace62d7ce633598dbdd49110a9f02daf290cd4e) | `6ace62d7ce63` | 4 | 权重 · Weights · apache-2.0 |
| [cptlight/shennong-0.5b-sft](https://huggingface.co/cptlight/shennong-0.5b-sft/tree/ad18af24b54d314141cd65d0da64a3b486a42074) | `ad18af24b54d` | 1 | 权重 · Weights · apache-2.0 |
| [Bazaar/cv_chinese_medicine_classification](https://huggingface.co/Bazaar/cv_chinese_medicine_classification/tree/435fc3bcef355f141e25d6ee00ef847be8d888b8) | `435fc3bcef35` | 1 | 权重 · Weights · 查项目条款 |
| [zw1223/qihuang-ai-model](https://huggingface.co/zw1223/qihuang-ai-model/tree/0d5c31d17e80324dda58ba83e9d4aa6b6fb5e9a5) | `0d5c31d17e80` | 1 | 权重 · Weights · mit |

- [NYCU 项目](https://github.com/NYCU-CGI-LLM/TCMEmbeddingModel)说明了两种用途。病例先检索候选证型，然后可用重排模型细排。发布者名下查到两种检索模型和 0.6B 重排模型。4B 重排训练示例另待核实。训练状态文件不计入权重数量。
- [YC split](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split) 的示例写 29 号权重，文件清单为 25 号。两个 CMLL 仲景 1.8B 页面及 1.5B V2 页面写有用途限制。CMLL 和 CMLM 按发布账号分开标注，不据此断言不同团队或不同训练数据。
- 已有 `bianque` 补 [1.0 版](https://huggingface.co/scutcyr/BianQue-1.0)。为 `hf-tcmconverse-4b-sft` 关联 [DPO](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-DPO-Alignment) 和 [PPO](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-PPO-MultiReward-Alignment) 说明。后两页未见权重，不计为新模型。ShizhenGPT 的两个第三方同名发布未核对文件一致性，优先保留作者链接。
- [TCMP-300 论文](https://doi.org/10.1038/s41597-025-05522-7) 对应 [Figshare v1](https://doi.org/10.6084/m9.figshare.29432726.v1) 与 [v2](https://doi.org/10.6084/m9.figshare.29432726.v2)，合并到 `ds-tcmp-300`。[DataCite v2](https://api.datacite.org/dois/10.6084/m9.figshare.29432726.v2) 标有 CC BY 4.0，[Figshare 文件清单](https://api.figshare.com/v2/articles/29432726) 许可字段为空。两份同账号模型配置均写 300 类，但没有足够证据逐一对应论文的模型，暂不收为论文权重。
- 继续核对 [TCMP_CLS_MODEL](https://huggingface.co/winycg/TCMP_CLS_MODEL)、[TCM-resnet50d](https://huggingface.co/winycg/TCM-resnet50d)、[TAIDE TCM](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL)、[TCM GRPO](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO)、[TCM RAG](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b) 等候选的任务依据、训练说明和许可。仅有项目名、模板说明或增量文件不足以证明发布了完整系统。

## 从 DOI 查数据和附件 · Finding datasets through DOI records

以 [DataCite](https://commons.datacite.org/) 的标题及 Dataset 类型筛选。下列为每组命中数，含总 DOI、多个版本、论文附件及无关条目。合并得到 942 个不同的 DOI。按总 DOI、版本关系、题名、站点编号及已有论文链接查重。检索结果仍有未逐条核实的候选。

| 方向 · Topic | 标题检索词 · Title alternatives | 命中 · Hits |
| --- | --- | ---: |
| 舌象 | tongue diagnosis, tongue coating, tongue image, tongue segmentation, tongue classification, tongue dataset, 舌诊, 舌象 | 48 |
| 经穴 | acupoint, acupuncture points, acupuncture point, acupoints, acupoint localization, 经络, 穴位 | 148 |
| 中医、汉方与韩医 | traditional Chinese medicine, Kampo medicine, traditional Korean medicine, 中医, 中醫, 汉方, 漢方, 한의학 | 726 |
| 脉象与评测 | pulse diagnosis, wrist pulse, pulse wave classification, radial pulse waveform, pulse pattern, 脉诊, 脈診, 脉象, 中医大模型, TCM-LLM, TCM benchmark | 21 |

单独追查 Meridian Bridge Open Data 和 TCM-YIAN。两次检索分别命中 14 和 3 个 DOI。以下 13 条数据、1 项工具、1 篇研究具有独立入口。工具附带的 6 份表已按主题列出，1,294 是发布方的表内记录数，不能加到目录总数。未读取或发布个人数据。

The four searches returned 942 distinct DOI strings, including versions, supplementary files and false positives. Additional title searches followed two projects. The list below covers selected records after cross-checking. Visibility of a description does not imply file access.

- `ds-tcm-yian-structured` [TCM-YIAN for structured extraction from TCM case histories](https://doi.org/10.5281/zenodo.23096666)
- `ds-who-terminology-80-variants` [English translation choices for 80 WHO TCM terms](https://doi.org/10.5281/zenodo.21783713)
- `ds-sciencedb-pulse-three-patterns` [Chinese pulse patterns in three labelled groups](https://doi.org/10.57760/sciencedb.09756)
- `ds-sciencedb-foot-acupoints` [Foot acupoint dataset](https://doi.org/10.57760/sciencedb.23717)
- `ds-tongue-t2dm-mendeley` [Type 2 Diabetes Mellitus Tongue Dataset](https://doi.org/10.17632/hyb44jf936.2)
- `ds-ftongue-4-faisalabad` [FTongue-4 smartphone tongue images from Faisalabad](https://doi.org/10.5281/zenodo.25425230)
- `ds-sciencedb-diabetic-foot-tongue` [Diabetic Foot Tongue Image Database](https://doi.org/10.57760/sciencedb.17163)
- `paper-pmid-39691096` [Predicting the diabetic foot in the population of type 2 diabetes mellitus from tongue images and clinical information using multi-modal deep learning](https://pubmed.ncbi.nlm.nih.gov/39691096/)
- `ds-meridian-bridge-acupoints` [Meridian Bridge bilingual data · 408 acupoint records](https://doi.org/10.5281/zenodo.24518852)
- `ds-meridian-bridge-meridians` [Meridian Bridge bilingual data · 20 meridian and vessel records](https://doi.org/10.5281/zenodo.24546823)
- `ds-meridian-bridge-glossary` [Meridian Bridge bilingual data · 204 terminology entries](https://doi.org/10.5281/zenodo.24546833)
- `ds-meridian-bridge-theory` [Meridian Bridge bilingual data · 127 theory entries](https://doi.org/10.5281/zenodo.24546827)
- `ds-meridian-bridge-herbs` [Meridian Bridge bilingual data · 322 materia medica records](https://doi.org/10.5281/zenodo.24546812)
- `ds-meridian-bridge-formulas` [Meridian Bridge bilingual data · 213 classical formula records](https://doi.org/10.5281/zenodo.24546818)
- `meridian-bridge-offline` [Meridian Bridge offline acupoint search](https://doi.org/10.5281/zenodo.24554027)

- [TCM-YIAN](https://doi.org/10.5281/zenodo.23096666) 在 Zenodo 标为受限，登记 CC BY-NC 4.0。较早的[同名登记](https://doi.org/10.5281/zenodo.23008094)另有总 DOI，关联版本的 Zenodo 接口返回 410。未沿用早期登记的授权。
- 脉象条目列出的三个类别合计 2,758 条。脚部穴位数据和脉象数据均标为受限。FTongue-4 同时标有非商业许可和文件访问限制。
- [糖尿病足论文](https://pubmed.ncbi.nlm.nih.gov/39691096/)与 [ScienceDB](https://doi.org/10.57760/sciencedb.17163) 互链。[Kaggle 同主题条目](https://doi.org/10.34740/kaggle/dsv/10752720) 也提到 391 例，数据重合情况未核实，暂不重复收录。[Mendeley 版本对照](https://data.mendeley.com/datasets/compare/hyb44jf936) 的设备描述曾变更。
- [英译选择论文](https://www.benjamins.com/catalog/term.00097.yu)与 80 个术语的配套表相连。此前收录的 49 个脉诊术语对照和 18 个术语的多语提示实验是另外两项工作。
- [WHO 英文原书](https://iris.who.int/bitstream/handle/10665/353407/9789290613831-eng.pdf?isAllowed=y&sequence=1#page=11)收录 361 个穴位。[Meridian Bridge 腧穴表](https://doi.org/10.5281/zenodo.24518852)是独立整理的数据，发布者称有 408 条，不以此替代原书的标准条数。六张表各有两个公开文件，工具有一个公开文件。未下载或执行工具。
- 已有 KampoBench、穴位网络、EviTCM、三部千叶大学藏脉学医书及 TCM 术语提示实验等记录，较早版本、总 DOI 与修订版不重复录入。通用问答资料命中“中医”时需排除“中文医疗”等分词误匹配。
- 后续核实 [TCM LLM Clinical Reasoning Evaluation Dataset](https://doi.org/10.34740/kaggle/dsv/15776168) 的可用入口，Kaggle 地址本次 HEAD 请求返回 404，暂不计入。另查[手工舌象样例](https://doi.org/10.13140/RG.2.2.18529.86881)的原数据归属，以及[印度传统脉诊资料](https://doi.org/10.21227/aek3-p080)适用的跨传统医学比较范围。

## 医书目录、医史和版本 · Medical bibliographies and historical editions

补查 DataCite 中出版平台为 Zenodo 且标题含「轉錄」「医书」「漢方」「古醫書」之一的条目。接口报告 294 条，三页合并取得 293 个不同 DOI。改用一次题名检索补齐第 294 个 DOI，[《災難之由》](https://doi.org/10.5281/zenodo.24782915) 仅凭题名无法确认医药主题，暂未收录。另从前述中医主题检索补入牛津和京都两项。以总 DOI、馆藏号、原书地址交叉核对，逐项查阅原馆目录并以 Zenodo 最新版本接口复查以下九项。版本日期指转录发布日。馆藏年份、稿本时间和数字版本分开处理。

These records describe digital transcriptions of historical works. Each links to the holding library and a specific edition. Some use AI-assisted reading and still need independent collation. Check quotations against the source images. Rights in editorial work and library images may differ.

| 来源与版本 · Edition | 馆藏 · Library identifier | 目录 ID | 适合查找 · Focus |
| --- | --- | --- | --- |
| [牛津藏《皮肤新编》与中英医名表转录本 · 0.2.0](https://doi.org/10.5281/zenodo.24147444) | [Sinica 1790](https://digital.bodleian.ox.ac.uk/objects/82eb7f9d-ea3e-4f71-a835-74f2c5164161/) | `ds-bodleian-pifu-xinbian` | Pi fu xin bian and bilingual medical terms |
| [京都藏《大须真福寺所藏故纸中涉医事者抄写》转录本 · 0.2.0](https://doi.org/10.5281/zenodo.24442277) | [RB00001353](https://rmda.kulib.kyoto-u.ac.jp/item/rb00001353) | `ds-kyoto-shinpukuji` | Medical excerpts from papers at Ōsu Shinpukuji |
| [京都藏《医书目录稿本》四册转录本 · 0.1.0](https://doi.org/10.5281/zenodo.24726305) | [RB00013358](https://rmda.kulib.kyoto-u.ac.jp/item/rb00013358) | `ds-kyoto-isho-mokuroku-kohon` | Isho mokuroku kōhon · Medical bibliography in four volumes |
| [京都藏《本朝医书目录》转录本 · 0.1.1](https://doi.org/10.5281/zenodo.24733358) | [RB00005182](https://rmda.kulib.kyoto-u.ac.jp/item/rb00005182) | `ds-kyoto-honcho-isho` | Honchō isho mokuroku · Catalogue of Japanese medical books |
| [京都藏《古今医书目录》四卷转录本 · 0.1.0](https://doi.org/10.5281/zenodo.24729351) | [RB00002493](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002493) | `ds-kyoto-kokon-isho` | Kokon isho mokuroku · Medical books past and present |
| [京都藏《左传医事拔钞》转录本 · 0.3.0](https://doi.org/10.5281/zenodo.24785296) | [RB00002714](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002714) | `ds-kyoto-saden-iji` | Saden iji batsushō · Medical passages from the Zuo Tradition |
| [京都藏《医家七要》附《脉候编》转录本 · 0.1.0](https://doi.org/10.5281/zenodo.24733947) | [RB00000449](https://rmda.kulib.kyoto-u.ac.jp/item/rb00000449) | `ds-kyoto-ika-shichiyo` | Ika shichiyō and Myakukōhen |
| [京都藏《松斋医话》转录本 · 0.1.0](https://doi.org/10.5281/zenodo.24765637) | [RB00003198](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003198) | `ds-kyoto-shosai-iwa` | Shōsai iwa · Medical notes from Edo |
| [京都藏《跻寿馆学规》与《医庠诸生局学规》转录本 · 0.1.0](https://doi.org/10.5281/zenodo.24725954) | [RB00003717](https://rmda.kulib.kyoto-u.ac.jp/item/rb00003717) | `ds-kyoto-seijukan-gakki` | Seijukan gakki and Ishō shoseikyoku gakki |

- 找书名和异本，先查《医书目录稿本》《本朝医书目录》《古今医书目录》，再用馆藏号回查原书。《本朝医书目录》采用 0.1.1 版。三种书目各有底本，分别编目。
- 《左传医事拔钞》同一底本的 0.2.0、0.2.1、0.2.2、0.3.0 合为一项，采用 0.3.0。按[登记说明](https://doi.org/10.5281/zenodo.24785296)，CC BY 4.0 仅涉及该版享有权利的说明与编排。[馆藏影像另查](https://rmda.kulib.kyoto-u.ac.jp/reuse)。
- 《皮肤新编》可查晚清术语翻译与表格位置。《医家七要》合订《脉候编》。《松斋医话》和《跻寿馆学规》可查出诊和医学教育史。转录仅作查找线索，尚未逐字比对原图。
- 后续核对其他馆藏的异题名、合订和卷次差异，继续检索日本国书、韩国古医书及欧美图书馆。保留来源链接，不转存原件。

## 双语数据目录 · English dataset index

[中文](../../wiki/Datasets.md) · [English](../../wiki/Datasets_EN.md)

两种语言使用同一组去重后的资料。补齐 49 个英文展示名和 66 种链接标签。按 12 个分类逐条比较，两页均列 305 条，616 个外部链接的地址和顺序一致。这里的链接数按出现次数计，不代表逐个下载成功。英文标题包括编辑翻译，原题和馆藏号请查题录与来源页。

The two editions share one catalogue and the same external links. Some English names are editorial translations. Check the source for the original title, version and access terms.

## 下一批核查 · Follow-up checks

下列数量用于安排核查，不加入目录计数。不同候选可能指向相同作者、同一部书或相同研究，核实后再合并。

| 方向 | 现有线索 | 如何核实 |
| --- | --- | --- |
| [数据](../../wiki/Coverage.md#catalog-topic-4) | 305 条里有 86 条缺获取条件或许可说明 | 查发布页、具体版本、数据与代码的分别授权 |
| [模型](../../wiki/Models.md) | 38 个 Hugging Face 条目有版本号 | 查模型卡、文件完整性、训练集说明与独立评测。项目名本身无法证实具体能力 |
| [专利](../../wiki/Coverage.md#catalog-topic-2) | 40 条已有文献待查同族号，本轮另留 10 个候选公开号 | 以公布日、申请号与优先权为线索对照不同同族表 |
| [人物](../../wiki/People.md) | 191 人有单列导师依据。另有 196 份简介命中导师关键词，尚待单列证据 | 核校方名录、导师类别及年份。命中关键词可能指向他人，不能由此推断招生 |
| [论文](../../wiki/Papers.md) | 56 篇标题候选 | 复核摘要、研究对象、DOI、预印本和出版变更，再判定是否收录 |
| [医书与转录](../../wiki/Datasets.md#catalog-topic-5) | 29 组转录候选，另有 1 篇汉方预印本 | 核对是否属于医药主题、数字版是否可靠、是否有更新版及对应馆藏 |

另有一项命中属于日文汉方预印本，待核实出版状态及研究范围。

- [不眠における陰氣機能の二層構造——漢方処方の証分類と現代睡眠神経科学を統合するOMN™仮説](https://doi.org/10.5281/zenodo.22824378) · [版本入口](https://doi.org/10.5281/zenodo.22824470)

部分可复核的书目线索列在下方。每行使用总 DOI 查找版本，题名来自公开登记，未经逐书校核。

<details>
<summary>转录候选 · 29 records to check</summary>

- [醫事或問答話](https://doi.org/10.5281/zenodo.24725838) · [版本入口](https://doi.org/10.5281/zenodo.24725839)
- [醫學辨害](https://doi.org/10.5281/zenodo.24652828) · [版本入口](https://doi.org/10.5281/zenodo.24699716)
- [醫家大業要覽](https://doi.org/10.5281/zenodo.24710986) · [版本入口](https://doi.org/10.5281/zenodo.24711476)
- [醫方內外集](https://doi.org/10.5281/zenodo.24531868) · [版本入口](https://doi.org/10.5281/zenodo.24812522)
- [小兒醫案](https://doi.org/10.5281/zenodo.24764460) · [版本入口](https://doi.org/10.5281/zenodo.24764461)
- [本朝方今醫林傳](https://doi.org/10.5281/zenodo.24727528) · [版本入口](https://doi.org/10.5281/zenodo.24727529)
- [庚午醫案會集](https://doi.org/10.5281/zenodo.24531811) · [版本入口](https://doi.org/10.5281/zenodo.24812456)
- [醫學小鑑集](https://doi.org/10.5281/zenodo.24531827) · [版本入口](https://doi.org/10.5281/zenodo.24812477)
- [醫術聞書](https://doi.org/10.5281/zenodo.24765284) · [版本入口](https://doi.org/10.5281/zenodo.24765285)
- [醫家俗談](https://doi.org/10.5281/zenodo.24724413) · [版本入口](https://doi.org/10.5281/zenodo.24724546)
- [醫家名數](https://doi.org/10.5281/zenodo.24728316) · [版本入口](https://doi.org/10.5281/zenodo.24728317)
- [纂修醫學入門](https://doi.org/10.5281/zenodo.24731696) · [版本入口](https://doi.org/10.5281/zenodo.24733381)
- [醫學至要抄](https://doi.org/10.5281/zenodo.24723256) · [版本入口](https://doi.org/10.5281/zenodo.24733546)
- [醫方驗錄](https://doi.org/10.5281/zenodo.24765198) · [版本入口](https://doi.org/10.5281/zenodo.24765199)
- [醫事報簡](https://doi.org/10.5281/zenodo.24765494) · [版本入口](https://doi.org/10.5281/zenodo.24765495)
- [醫家さとし草](https://doi.org/10.5281/zenodo.24733929) · [版本入口](https://doi.org/10.5281/zenodo.24733930)
- [一本堂醫事說約](https://doi.org/10.5281/zenodo.24712330) · [版本入口](https://doi.org/10.5281/zenodo.24712331)
- [醫事略説](https://doi.org/10.5281/zenodo.24765367) · [版本入口](https://doi.org/10.5281/zenodo.24765368)
- [醫學啓蒙彙編](https://doi.org/10.5281/zenodo.24731007) · [版本入口](https://doi.org/10.5281/zenodo.24733372)
- [醫林蒙求](https://doi.org/10.5281/zenodo.24706459) · [版本入口](https://doi.org/10.5281/zenodo.24706460)
- [本朝書籍目錄](https://doi.org/10.5281/zenodo.24727854) · [版本入口](https://doi.org/10.5281/zenodo.24727855)
- [醫話](https://doi.org/10.5281/zenodo.24763849) · [版本入口](https://doi.org/10.5281/zenodo.24763850)
- [醫學蒙求註解](https://doi.org/10.5281/zenodo.24707662) · [版本入口](https://doi.org/10.5281/zenodo.24707663)
- [轉翁醫譚](https://doi.org/10.5281/zenodo.24765921) · [版本入口](https://doi.org/10.5281/zenodo.24765922)
- [懸囊醫案](https://doi.org/10.5281/zenodo.24730873) · [版本入口](https://doi.org/10.5281/zenodo.24730874)
- [醫案學步](https://doi.org/10.5281/zenodo.24763455) · [版本入口](https://doi.org/10.5281/zenodo.24763456)
- [醫案啓蒙](https://doi.org/10.5281/zenodo.24763964) · [版本入口](https://doi.org/10.5281/zenodo.24763965)
- [醫書雜記](https://doi.org/10.5281/zenodo.24774079) · [版本入口](https://doi.org/10.5281/zenodo.24787735)
- [祐之醫話](https://doi.org/10.5281/zenodo.24766115) · [版本入口](https://doi.org/10.5281/zenodo.24766116)

</details>

These are leads, excluded from published totals. The 56 literature candidates come from title screening. The 29 transcription candidates are grouped by parent DOI. Verify the work, edition, library record and subject before inclusion.
