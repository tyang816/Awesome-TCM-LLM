# 针灸 AI 研究怎样选资料

[English](#english) · [数据集目录](../../wiki/Datasets.md) · 2026-12-27 核查

先写下预测目标和统计单位，再选资料。比如同一题让五个模型回答，可以比较五份回答的质量，但测试的问题仍然只有一道。

| 任务 | 资料与版本 | 使用前先核对 |
| --- | --- | --- |
| 比较多种题型 | [TCMAcuEval](https://doi.org/10.6084/m9.figshare.32616153.v3) | 名称中的 0.9.1 和 Figshare 第 3 版要同时记录。15 个文件包含 JSON 和 TXT，同名题目应先查重。 |
| 复查模型评分 | [ScienceDB V1](https://doi.org/10.57760/sciencedb.014xy) | 33 道题、5 个模型、165 份回答、2 位评分者。做配对比较时按题目对齐。 |
| 抽取症状与穴位关系 | [CS-A V1](https://doi.org/10.6084/m9.figshare.c.7030580.v1) | 448 份文本。原文与标注分开下载，另有四份词典和一个树状结构示例。 |
| 定位头颈部穴位 | [AcuSim V6](https://doi.org/10.5061/dryad.zs7h44jkz) | 合成图像。第 6 版为一个约 13.04 GB 的 ZIP 和一份说明。真人照片应独立测试。 |
| 识别体表检测框 | [Acupoint](https://github.com/dchchang/Acupoint/tree/b6c8da7b9808a19ccaff67cb86945f75c176bcb6) | 项目说明列 83,076 张图像和 563,757 个框，仓库提供 20 份样例。完整数据另行申请。 |
| 建立三维坐标映射 | [Acu361 v1.0.2](https://doi.org/10.5281/zenodo.25508274) | 一具解剖模型有 361 个标准穴名，对应 670 个坐标。双侧穴位各有两个位置。 |
| 查历史穴名 | [Science Museum](https://doi.org/10.5281/zenodo.10366166) | 1681 年日本木制模型的数字记录。一个 GLB 和五张缩略图。许可为 CC BY-NC 1.0。 |
| 研究动作评分 | [Figshare 31878754](https://doi.org/10.6084/m9.figshare.31878754.v1) | 清单为四份 CSV，含内外部标注与试验表。未见原始视频文件。 |
| 研究生理信号 | [PC4](https://doi.org/10.6084/m9.figshare.16968352.v1) | 登记为 10 名健康参与者的灌注资料，只有一个 RAR。核对基线和各测量位置。 |
| 预测不同时间点的变化 | [PATE](https://doi.org/10.5281/zenodo.23537175) | 两份工作簿分别放数据和变量字典。第四次治疗与疗程结束的结局分开分析。 |
| 核查影像论文附件 | [Figshare 29972938](https://doi.org/10.6084/m9.figshare.29972938.v1) | 清单只有一份 DOC 和三份 DOCX。重训前还需确认能否获得原始扫描和特征。 |
| 复核图预测 | [Zenodo 1.2](https://doi.org/10.5281/zenodo.23833690) | 79 个穴位的子集与 282 个穴位的完整网络分列。边表示文献共现。 |

## 怎样复查 CS-A 的一致性

[原文](https://doi.org/10.6084/m9.figshare.25016948.v1) · [标注](https://doi.org/10.6084/m9.figshare.25016960.v1) · [树形示例](https://doi.org/10.6084/m9.figshare.25017167.v1) · [综合征词典](https://doi.org/10.6084/m9.figshare.25017002.v1) · [疾病词典](https://doi.org/10.6084/m9.figshare.25016966.v1) · [症状词典](https://doi.org/10.6084/m9.figshare.25016972.v1) · [穴位词典](https://doi.org/10.6084/m9.figshare.25016996.v1) · [统计代码](https://github.com/Xiduoduosci/CS_A_corpus/tree/eb54b44cb7b1490a0fcdbbfdd83f4fdcd95d6a45) · [论文](https://doi.org/10.1038/s41597-024-03321-0)

将同一文本的两种版本按标识配对，核对偏移量、实体嵌套和关系方向。论文报告的 86.05% 是标注者一致性。训练模型需要另外划分测试集并计算预测结果。合集登记 CC BY 4.0，七个分项的第 1 版均标 CC0 1.0。代码许可待核。

## 哪些实验不能放在一起排名

- [YOLOv8-ACU](https://doi.org/10.3389/fnbot.2024.1355857) · [RT-DEMT](https://doi.org/10.1038/s41598-025-23795-1) · [项目版本](https://github.com/Sohyu1/RT-DEMT/tree/439acdcc6f97d3a9d60a81de76a96ff9c4b64f55)  前者在自建面部图像上报告 mAP。后者在私有背部图像上报告平均定位误差 7.792 像素。身体部位、坐标单位和测试对象均不同。
- [常规记录](https://doi.org/10.1007/s13167-022-00271-8) · [脑影像](https://doi.org/10.1093/cercor/bhac288) · [得气](https://doi.org/10.1155/2022/4824575)  三项功能性消化不良研究分别使用 745 人的常规记录、100 人的脑影像和 90 人的得气信息。首次治疗前的预测不能提前使用治疗期间才采集的变量。

**许可与文件**  对照源站版本再申请使用。PC4 和 TCMAcuEval 的 DataCite 登记分别标为 CC0 1.0 和 CC BY 4.0，Figshare 文件接口的许可字段均为空。没有下载影像、解压原始文件或运行模型。

## English

[Dataset directory](../../wiki/Datasets_EN.md) · Checked 2026-12-27

Define the prediction target and counting unit first. Five responses to the same question allow a paired comparison across models while testing only one distinct question.

| Task | Source and version | Check before use |
| --- | --- | --- |
| Compare question formats | [TCMAcuEval](https://doi.org/10.6084/m9.figshare.32616153.v3) | Record 0.9.1 in the name and Figshare release 3. The 15 files include JSON and TXT. Check for repeated questions before pooling them. |
| Audit model ratings | [ScienceDB V1](https://doi.org/10.57760/sciencedb.014xy) | Align the two raters’ scores by question. The 165 responses come from five models on 33 questions. |
| Extract symptom–point relations | [CS-A V1](https://doi.org/10.6084/m9.figshare.c.7030580.v1) | 448 texts. Separate archives hold raw and annotated text. Four dictionaries and one tree example complete the collection. |
| Localize head and neck points | [AcuSim V6](https://doi.org/10.5061/dryad.zs7h44jkz) | Synthetic images. Version 6 lists a 13.04 GB ZIP and a README. Reserve real photographs for separate testing. |
| Detect body landmarks | [Acupoint](https://github.com/dchchang/Acupoint/tree/b6c8da7b9808a19ccaff67cb86945f75c176bcb6) | The project describes 83,076 images and 563,757 boxes. The repository offers 20 samples. Request full access separately. |
| Map a 3D atlas | [Acu361 v1.0.2](https://doi.org/10.5281/zenodo.25508274) | 361 standard names map to 670 coordinates on a single anatomical model. Bilateral points have two locations. |
| Compare historic point names | [Science Museum](https://doi.org/10.5281/zenodo.10366166) | One GLB and five thumbnails document a Japanese wooden figure from 1681. CC BY-NC 1.0. |
| Study skill assessment | [Figshare 31878754](https://doi.org/10.6084/m9.figshare.31878754.v1) | The four CSVs contain internal and external annotations and trial tables. No raw videos appear in the inventory. |
| Study physiological signals | [PC4](https://doi.org/10.6084/m9.figshare.16968352.v1) | The record describes perfusion measurements in ten healthy volunteers. Check baselines and recording sites in the single RAR archive. |
| Predict outcomes over time | [PATE](https://doi.org/10.5281/zenodo.23537175) | Two workbooks separate the data and variable dictionary. Analyse session four and end-of-treatment outcomes separately. |
| Check imaging supplements | [Figshare 29972938](https://doi.org/10.6084/m9.figshare.29972938.v1) | The inventory lists one DOC and three DOCX documents. Check access to scans and features before attempting to retrain. |
| Audit link prediction | [Zenodo 1.2](https://doi.org/10.5281/zenodo.23833690) | Separate the 79-point subset from the 282-point network. Edges record co-occurrence in the literature. |

### Rechecking agreement in CS-A

[Unmarked texts](https://doi.org/10.6084/m9.figshare.25016948.v1) · [Annotations](https://doi.org/10.6084/m9.figshare.25016960.v1) · [Tree example](https://doi.org/10.6084/m9.figshare.25017167.v1) · [Syndrome dictionary](https://doi.org/10.6084/m9.figshare.25017002.v1) · [Disease dictionary](https://doi.org/10.6084/m9.figshare.25016966.v1) · [Symptom dictionary](https://doi.org/10.6084/m9.figshare.25016972.v1) · [Acupoint dictionary](https://doi.org/10.6084/m9.figshare.25016996.v1) · [Analysis code](https://github.com/Xiduoduosci/CS_A_corpus/tree/eb54b44cb7b1490a0fcdbbfdd83f4fdcd95d6a45) · [Paper](https://doi.org/10.1038/s41597-024-03321-0)

Pair the two versions by document ID and check offsets, nesting and relation direction. The paper reports 86.05% inter-annotator agreement. Model evaluation needs a separate test split and predictions. The collection lists CC BY 4.0. Each of the seven version 1 components lists CC0 1.0. The code licence remains unconfirmed.

### When scores cannot be ranked together

- [YOLOv8-ACU](https://doi.org/10.3389/fnbot.2024.1355857) · [RT-DEMT](https://doi.org/10.1038/s41598-025-23795-1) · [Code revision](https://github.com/Sohyu1/RT-DEMT/tree/439acdcc6f97d3a9d60a81de76a96ff9c4b64f55)  The first study reports mAP on facial images. The second reports a mean error of 7.792 pixels on private back images. The body regions, units and test subjects differ.
- [Clinical records](https://doi.org/10.1007/s13167-022-00271-8) · [Brain imaging](https://doi.org/10.1093/cercor/bhac288) · [Deqi](https://doi.org/10.1155/2022/4824575)  The studies address functional dyspepsia using routine records from 745 participants, imaging from 100 and deqi information from 90. Variables collected during treatment are unavailable for a baseline prediction.

**Files and licensing**  Check terms with the provider. DataCite lists CC0 1.0 for PC4 and CC BY 4.0 for TCMAcuEval. Both Figshare file APIs left the licence field empty. Image contents, compressed files and model runs were not tested.
