# 中医 AI 教学和评测，分数能说明什么？

[English](#english) · [研究任务](../../README.md) · [MedChatZH](2026-12-27-medchatzh.md)

从三维穴位图、医考试题到角色模型，先查清谁接受了测试、每一行数据代表什么，以及谁来评分。

| 研究问题 | 怎样核对 | 原始出处 |
|---|---|---|
| 查得更快，等于学得更好吗？ | Formula-S 让 30 位初学者通过不同界面查方剂。香港另一项研究让 49 名学生把线上材料与实地考察结合。 分别记录查找时间、当场答对多少、过一段时间还能记住多少。没有测到的就标为未知。 | [增强现实查方剂](https://doi.org/10.24920/004462) · [药材实地课](https://doi.org/10.1186/s12906-020-03034-y) · [问题式学习综述](https://doi.org/10.3389/fmed.2026.1755513) |
| 为什么 361 个穴位能有 670 个坐标？ | Acu361 把 309 个双侧穴位分别标在左右两边，再加 52 个中线穴位，得到 670 个位置。 算法找点时还要看参考人体和标注误差。三维位置、照片上的点与检测框需要各自的评分方法。 | [三维数据](https://zenodo.org/records/24448794) · [专家标注](https://doi.org/10.1016/s0254-6272(15)30017-0) · [解剖教学软件](https://doi.org/10.1089/acu.2024.0112) |
| 怎样区分课程满意度和实操能力？ | 韩国一项培训研究中，45 名答卷者的积极反馈比例为 97.8%。这个比例描述学员对课程的反应。 要看学生能否独立完成任务，还得查考官观察了什么、评分标准怎样制定、不同考官给分是否一致。 | [课程反馈](https://doi.org/10.1371/journal.pone.0345289) · [评分标准](https://doi.org/10.1186/s12906-026-05527-8) · [直接观察](https://doi.org/10.1089/acu.2024.0119) |
| 同叫 CMExam，为什么不能把题数相加？ | 一个第三方测试文件列出 6,405 条，另一个训练文件列出 58,062 条。两个项目各自整理数据，不能假设它们互不重叠。 先按原题序号和题干查重，再检查提示里有没有答案或解释。原项目对试题的使用有研究用途限制。 | [原项目](https://github.com/williamliujl/CMExam/blob/fadb22c89beb1b7115dc36460ba792eb96b7b972/README.md) · [测试字段](https://huggingface.co/datasets/HaimingW/ptb-cmexam/tree/573c47c8d4fc9f20a22b8eeb81fd2ba9f19ee6bb) · [训练字段](https://huggingface.co/datasets/feinianyu/medllm-train-CMExam/tree/6e377d1841d480b65892c2e4d74542ed369e911c) |
| 只找到评分代码，去哪里找题表？ | TCMEval 的处方审核目录列出五份测试笔记本，328 道题的工作簿另存于 Figshare 第 3 版。 辨证评测按病例分步骤评分。换一套题要重写样本单位、可见线索和计分方法。 | [测试脚本](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-PA) · [题目存档](https://doi.org/10.6084/m9.figshare.29651261.v3) · [四步评分](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/readme.md) |
| 同一目录有三份权重，算三个模型吗？ | ShangHanLun 项目有一份 LoRA 微调权重和两份不同精度的 GGUF 文件。Zhongjing-ACP 的三份权重分别用于助手、情境生成和评价。 比较前记录基础模型、文件版本和角色。共享底座的评价器可能重复助手的偏好，仍需要人工复核。 | [文件格式](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d) · [角色配置](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff) · [仲景模型研究](https://doi.org/10.1609/aaai.v38i17.29907) |
| 问卷缩短以后，还要测什么？ | 一项研究根据舌苔特征调整体质问卷，报告答题数减少 68.3%，耗时减少 80.3%。 还要查分型结果是否一致。用体检记录训练模型时，把同一个人的多次体检放在同一组，再与简单指标比较。 | [自适应问卷](https://doi.org/10.1155/2020/8834465) · [计分代码](https://doi.org/10.5281/zenodo.4431679) · [按人划分评测](https://doi.org/10.2196/100063) |

### 继续找资料

- **模型与数据文件**
  - [CMExam 题目与解释字段 · HaimingW](https://huggingface.co/datasets/HaimingW/ptb-cmexam/tree/573c47c8d4fc9f20a22b8eeb81fd2ba9f19ee6bb) · 保留原始序号，先查与训练材料有无重合。完整性和原题对应尚未逐题验证。
  - [CMExam 对话训练格式 · feinianyu](https://huggingface.co/datasets/feinianyu/medllm-train-CMExam/tree/6e377d1841d480b65892c2e4d74542ed369e911c) · 评分参考和解释要留在输入之外。训练记录数不能直接当作独立题量。
  - [CMExam 非官方预处理版 · fzkuji](https://huggingface.co/datasets/fzkuji/CMExam/tree/a4aaeb2d9bc021bb358f45803776f5fe6a06ebe9) · 先核对笔记本把哪些列放入提示，再比较与原项目的题号和划分。
  - [Zhongjing-ACP 三组角色微调权重](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff) · 它可用于查仲景模型的衍生用途。评价角色与助手共享基础模型，不能把两者一致直接当作中医能力证据。
  - [ShangHanLun · Llama 3.1 微调与两种 GGUF 文件](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d) · 项目名指向《伤寒论》，发布页未说明采用的底本或提供独立评测。比较结果前先记录所用文件。
- **课程设计与学习反馈**
  - [怎样把岭南正骨的动作记录下来供学生回看？](https://doi.org/10.1080/21655979.2023.2184546) · 动作轨迹相似度能回答哪些问题，还要看系统是否测到力度和操作时机。
  - [Formula-S 怎样帮助初学者查方剂？](https://doi.org/10.24920/004462) · 能更快查到答案是一种学习辅助效果。要判断记得多久，还需延迟测试。
  - [中医院校怎样把行业需求带进智能医学课程？](https://doi.org/10.1186/s12909-024-06110-w) · 受访者对课程的看法还需要与毕业后的实际工作表现对照。
  - [中医课程到了不同国家，哪些能力还需要单独考？](https://doi.org/10.2147/amep.s641147) · 可用这六类能力检查课程覆盖面。评分表本身仍需验证。
  - [中医课堂用问题带动学习，怎样判断有没有帮助？](https://doi.org/10.3389/fmed.2026.1755513) · 把即时考试、后续记忆和新病例推理分开统计。
  - [韩国针灸培训怎样评价学生学会了什么？](https://doi.org/10.1371/journal.pone.0345289) · 97.8% 说的是课程反馈。判断技能保持多久，需要后续实操考核。
  - [南京中医药大学如何安排针灸推拿教学？](https://doi.org/10.1089/acu.2024.0121) · 这是单所高校的课程记录。对照其他学校时先统一培养阶段。
  - [如何把常用穴位整理成一组教学主题？](https://doi.org/10.7759/cureus.106511) · 分组便于组织教材，实际教学效果还需前瞻性研究。
  - [AcupointDG 怎样从三维穴位图跳到研究文献？](https://doi.org/10.1089/acu.2024.0112) · 软件展示了哪些内容，以及学生能否在新情境中认准位置，需分开评估。
  - [医学生选修针灸课后，对这门课怎么看？](https://doi.org/10.1089/acu.2024.0110) · 主动报名选修的学生可能本来就有兴趣，解读反馈时要考虑选课差异。
  - [斯坦福医学生如何把动手练习与论文阅读结合？](https://doi.org/10.1089/acu.2024.0120) · 设计考核时，实际操作、查证文献和讲解结论各需要自己的评分标准。
  - [台湾中国医药大学怎样把课堂教学接到临床训练？](https://doi.org/10.1089/acu.2024.0103) · 先找出技术在哪个阶段使用，再查这一阶段有没有独立的能力考核。
  - [英国非医师针灸教育有哪些培训路径？](https://doi.org/10.1089/acu.2024.0133) · 文章反映发表时的制度。具体课程和当前资质要求需另查官方公告。
  - [马来西亚的针灸教育如何比较不同课程？](https://doi.org/10.1089/acu.2024.0096) · 跨地区比较时，先记录招生对象、课程范围与临床训练要求。
  - [针灸实操考试的评分表怎样制定？](https://doi.org/10.1186/s12906-026-05527-8) · 专家同意一项标准后，还要看不同考官给同一份表现打分是否接近。
  - [美国两种针灸培训路线为何不能直接比学时？](https://doi.org/10.1089/acu.2024.0140) · 跨路线比较成绩时，先考虑既往医学训练和课程目标。
  - [中医学生的免疫学混合课程考查了什么？](https://doi.org/10.2147/amep.s563848) · 教学中的概念类比只用于帮助理解，阅读结果时应回到考试内容。
  - [药用植物实地课怎样搭配线上学习？](https://doi.org/10.1186/s12906-020-03034-y) · 评估图像识别助手时，可另测学生在野外看到新样本后的辨认表现。
- **数据采集、评测与决策支持**
  - [睡眠问卷里的三类人是怎么分出来的？](https://doi.org/10.3389/fmed.2022.950327) · 三类是研究者选定的聚类结果。换一批受访者，还要检验分组是否稳定。
  - [多位专家在脸上标出不同位置，怎样合成参考点？](https://doi.org/10.1016/s0254-6272(15)30017-0) · 评价算法前先看专家之间相差多远，以及参考点如何计算。
  - [体检数据识别痰湿体质时，BMI 能解释多少？](https://doi.org/10.2196/100063) · 比较模型时保留只用 BMI 的结果，并核对同一个人的历年体检是否跨组。
  - [智能中医的研究如何从诊断工具延伸到课堂？](https://doi.org/10.1007/s11596-021-2483-2) · 沿文中案例查原始研究，分别记录有无对照组和实际测试指标。
  - [舌、脉和穴位的测量值如何对应中医判断？](https://doi.org/10.3390/healthcare9020177) · 先问仪器重复测量是否一致，再核对测量值与判断标准的关系。
  - [一张耳部照片怎样划分耳穴区域？](https://doi.org/10.3390/biomimetics8030307) · 区分轮廓是否贴合和具体位置是否准确，两种误差需要不同的参照。
  - [腕部脉搏波的复杂度会随受试者分组变化吗？](https://doi.org/10.1155/2022/7285312) · 评测脉象分类时，先核对各组年龄、性别构成是否均衡。
  - [中医人工智能为什么要先统一记录方式？](https://doi.org/10.1007/s11655-019-3169-5) · 读旧研究时，把采集条件和当年的模型能力分开记录。
  - [怎样在三维头部模型上标记标准穴位？](https://doi.org/10.1155/2015/483805) · 比较不同项目的坐标前，要核对解剖标志、尺度和参考人体。
  - [中医院的智慧药房怎样检查系统有没有漏报？](https://doi.org/10.2147/jmdh.s594106) · 读方案时列出谁接收提醒、谁复核，以及系统如何记录后续处理。
  - [从处方记录发现异常，怎样核对系统的提示？](https://doi.org/10.1002/pds.3976) · 规则反映数据中常见的组合。阅读结果时同时查误报、漏报和专家分歧。
  - [ISMAC 如何让不同医生按自己的习惯整理医案？](https://doi.org/10.1155/2015/473168) · 记录每次检索用了哪些字段、筛选条件和排除规则，方便复查。
  - [访谈里说的定位偏差，能说明多大范围内有效吗？](https://doi.org/10.1177/19336586261487162) · 访谈无法给出算法可以接受的误差距离。这个阈值需要独立实验。
  - [五输穴的顺序能当作等距坐标吗？](https://doi.org/10.1016/j.imr.2026.101382) · 做可视化时，按类别排序和按实际距离作图会呈现不同含义。
  - [针灸师怎样看待电脑给出的穴位提示？](https://doi.org/10.1016/j.jbmt.2026.06.028) · 访谈能说明工具如何被使用。要评价定位精度还需独立的标注和测试。
  - [能否根据舌苔图片调整体质问卷的提问顺序？](https://doi.org/10.1155/2020/8834465) · 问得更少是否仍能得到一致结果，需要同时看分型表现和节省的时间。

### 查原始项目的版本与许可

- [针灸知识图谱 · 426865f4](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/blob/426865f4e4bfb4c00243ba61e918bd2690192027/README) · 图谱按五类整理 1,839 个实体，其中穴位 361 个，解剖位置 404 个。 仓库未确认统一的数据许可，分别核实本体与文献的使用条件。
- [CBLUE 中文生物医学语言理解评测 · 6a2c54f6](https://github.com/CBLUEbenchmark/CBLUE/blob/6a2c54f6a69265a33181c752a5350277149b8883/README.md) · 按子任务查实体识别、关系抽取和诊断归一化的标注与提交要求，数据入口与代码分开。 代码仓库标注 Apache-2.0，原始语料的使用要求另查。
- [CMExam 中文执业医师考试评测集 · fadb22c8](https://github.com/williamliujl/CMExam/blob/fadb22c89beb1b7115dc36460ba792eb96b7b972/README.md) · 原项目学术使用要求与第三方格式转换分列。核对答案字段是否进入模型输入。 题目限学术研究，代码许可不自动覆盖题目。
- [医疗大模型中文考试评估 · 363d2236](https://github.com/jingnant/Medical-LLMs-Chinese-Exam/blob/363d2236dc3eaeaaac2c2a98e042772a8bb3dc5c/README.md) · 先列出每组试题对应的考试、科目和年份，再合并统计。 代码许可和各年度考试材料的授权分别核对。
- [MTCMB 中医多任务评测基准（知识/推理/安全） · faffd813](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · 12 个子集共 7,100 条样本。代码说明和 Zenodo 数据存档可分开核对。 项目许可文件为 Apache-2.0，Zenodo 存档标注 CC BY 4.0，原始材料另核。
- [TCMBench 中医药大模型全面评测基准 · c3168875](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) · 三个层次、13 个子任务。样例、评分资源与完整题目分开核对。 未确认整套题库和全部评分文件的统一许可。
- [VietMedKG · 9fbbd52d](https://github.com/HySonLab/VietMedKG/blob/9fbbd52d2fa22f556f0c8b3a5cc2720b8445812e/README.md) · 核对越南传统医学图谱的实体、关系和评测任务，区分预印本与正式论文。 说明标注 MIT，图谱来源资料的授权要单独确认。
- [中药处方审核评测基准 · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/readme_zh.md) · 代码目录列出五份测试笔记本。328 道题的工作簿另见 Figshare 第 3 版。 数据存档标注 CC BY 4.0，原始题目和脚本另核。
- [TCMEval-CPE 中医考研评测 · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-CPE/readme.md) · 说明列出 165 题。GitHub 目录给出示例，双语工作簿见第 4 版存档。 存档标注 CC BY 4.0，原考试题授权另查。
- [TCMEval-SDT 辨证思维评测（专家标注病案） · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/readme.md) · 300 个案例分四步评测。第 5 版比论文所引的第 4 版多列两份结果文本。 说明和第 5 版存档标注 CC BY 4.0，原始病案条件另核。
- [TCMEval 方剂分类示例 · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-Formula/readme.md) · 项目介绍 2,442 条记录。目录提供的工作簿名为示例，不能据此确认完整样本数。 只核对示例目录，完整数据授权待查。
- [TCM-DiagCommit · 5dfea9a6](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · 1,834 个源病例生成 23,842 条任务。按病例分组查重，避免同一病例跨训练集与测试集。 衍生任务、代码与原始 TCM-SD 分别核对许可。
- [从病机到处方的真实病历推理基准 · a9861606](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) · 公开 2,000 份测试输入。回答包含七部分，答案由项目组评分。 项目说明标注 CC BY-NC 4.0，限非商业研究。
- [中医体质量表计分代码 · 10.5281/zenodo.4431679](https://doi.org/10.5281/zenodo.4431679) · 目录提供量表计分代码。复查缺失回答及反向计分处理后，再对照分类输出。 存档标注 CC BY 4.0，问卷题目的使用要求需另查。

核对日期为 2026-12-28。只查阅文件目录、配置和项目说明，未运行模型或测试数据。

## English

[Research tasks](../../README_EN.md) · [MedChatZH](2026-12-27-medchatzh.md#english)

### Interpreting scores in TCM education and AI evaluation

| Research question | What to check | Primary sources |
|---|---|---|
| Does faster lookup mean better learning? | Formula-S compared lookup interfaces with 30 novices. A separate study in Hong Kong paired online materials with a field trip for 49 students. Track search time, immediate accuracy and later retention separately. Mark unmeasured outcomes as unknown. | [Formula lookup](https://doi.org/10.24920/004462) · [Herb field trip](https://doi.org/10.1186/s12906-020-03034-y) · [Learning review](https://doi.org/10.3389/fmed.2026.1755513) |
| Why do 361 acupoints have 670 coordinates? | Acu361 places 309 paired points on both sides and 52 on the midline, giving 670 positions. Check the reference body and annotation error. A 3D coordinate, a point on a photo and a bounding box need different scoring methods. | [3D reference](https://zenodo.org/records/24448794) · [Expert labels](https://doi.org/10.1016/s0254-6272(15)30017-0) · [Anatomy software](https://doi.org/10.1089/acu.2024.0112) |
| How do course ratings differ from practical skills? | In one Korean training study, 97.8% of 45 respondents reacted positively. The figure describes course reception. For independent performance, check what examiners observed, how the rubric was built and whether graders agreed. | [Course ratings](https://doi.org/10.1371/journal.pone.0345289) · [Assessment rubric](https://doi.org/10.1186/s12906-026-05527-8) · [Direct observation](https://doi.org/10.1089/acu.2024.0119) |
| Why not add up all the CMExam rows? | One third-party test file lists 6,405 rows and a separate training file lists 58,062. Their overlap has not been established. Match original IDs and question text, then check prompts for answers and explanations. Consult the original research-use terms. | [Original project](https://github.com/williamliujl/CMExam/blob/fadb22c89beb1b7115dc36460ba792eb96b7b972/README.md) · [Test schema](https://huggingface.co/datasets/HaimingW/ptb-cmexam/tree/573c47c8d4fc9f20a22b8eeb81fd2ba9f19ee6bb) · [Training schema](https://huggingface.co/datasets/feinianyu/medllm-train-CMExam/tree/6e377d1841d480b65892c2e4d74542ed369e911c) |
| Where are the questions if the repository contains scoring code? | The TCMEval prescription review directory lists five notebooks. The workbook of 328 questions is in version 3 on Figshare. The pattern reasoning task scores steps within cases. Record the unit, visible evidence and scoring rules for each task. | [Test scripts](https://github.com/zhuyan166/TCMEval/tree/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-PA) · [Item archive](https://doi.org/10.6084/m9.figshare.29651261.v3) · [Four-step scoring](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/readme.md) |
| Are three weight files three different models? | ShangHanLun lists a LoRA file and two GGUF formats. Zhongjing-ACP assigns three LoRA sets to an assistant, scenario generation and evaluation. Record the base model, file revision and role. An evaluator sharing the assistant’s base may share its preferences. Keep an independent review. | [File formats](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d) · [Role configurations](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff) · [Zhongjing study](https://doi.org/10.1609/aaai.v38i17.29907) |
| What should be tested after shortening a questionnaire? | One study used tongue coating features to adapt a questionnaire, reporting 68.3% fewer questions and 80.3% less answering time. Check whether labels agree. Keep repeated visits from one person together and compare the model with a simple baseline. | [Adaptive inquiry](https://doi.org/10.1155/2020/8834465) · [Scoring code](https://doi.org/10.5281/zenodo.4431679) · [Participant split](https://doi.org/10.2196/100063) |

### Further reading

- **Model and dataset files**
  - [CMExam test file from HaimingW](https://huggingface.co/datasets/HaimingW/ptb-cmexam/tree/573c47c8d4fc9f20a22b8eeb81fd2ba9f19ee6bb) · Keep the source index to check overlap with training material. Item correspondence remains unverified.
  - [CMExam prompt training file from feinianyu](https://huggingface.co/datasets/feinianyu/medllm-train-CMExam/tree/6e377d1841d480b65892c2e4d74542ed369e911c) · Keep reference answers and explanations out of the input. Training rows may repeat questions.
  - [CMExam unofficial preprocessing by fzkuji](https://huggingface.co/datasets/fzkuji/CMExam/tree/a4aaeb2d9bc021bb358f45803776f5fe6a06ebe9) · Review which fields enter the prompt, then compare IDs and splits with the original project.
  - [Zhongjing-ACP role-specific LoRA weights](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff) · Trace a downstream use of Zhongjing. Agreement between roles sharing a base model cannot establish TCM expertise.
  - [ShangHanLun Llama 3.1 fine-tuning and two GGUF files](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d) · The name refers to Shang Han Lun. The card does not establish a source edition or independent evaluation. Record the file used.
- **Teaching and learning**
  - [Construction of a virtual reality platform for computer-aided navigation Lingnan bone setting technique](https://doi.org/10.1080/21655979.2023.2184546) · Check whether the system captures force and timing as well as motion paths.
  - [Formula-S: Situated Visualization for Traditional Chinese Medicine Formula Learning](https://doi.org/10.24920/004462) · Faster lookup measures immediate assistance. A delayed test would address retention.
  - [The industry demand oriented construction of intelligence medicine specialty in traditional Chinese medicine university: teachers' perspective](https://doi.org/10.1186/s12909-024-06110-w) · Compare respondents’ views with subsequent workplace outcomes.
  - [Internationalizing Chinese Medicine Education Across Selected Settings: A Critical Integrative Review and Six-Domain Framework for Curriculum Negotiation](https://doi.org/10.2147/amep.s641147) · Use the domains to audit curriculum coverage. A scoring instrument still needs validation.
  - [Problem-based learning in traditional Chinese medicine education: current applications and future directions](https://doi.org/10.3389/fmed.2026.1755513) · Report immediate test scores, retention and reasoning on new cases separately.
  - [Implementing a competency-based acupuncture training program in Korean Medicine education](https://doi.org/10.1371/journal.pone.0345289) · The 97.8% figure measures reactions. Retention requires later practical assessment.
  - [Education of Acupuncture-Moxibustion and Tuina in Nanjing University of Chinese Medicine](https://doi.org/10.1089/acu.2024.0121) · Match program stages when comparing this account with other institutions.
  - [Most Useful Acupuncture Points (MUAPs) Teaching Cluster: A Structured Narrative Review of Mechanistic Evidence for Biomedical Acupuncture Training](https://doi.org/10.7759/cureus.106511) · Grouping may help organize a syllabus. Educational outcomes still need prospective study.
  - [3D Visualized Anatomy Model Software for Teaching Acupoints and Related Neurovascular Musculature in Korean Acupoint Practice Classes](https://doi.org/10.1089/acu.2024.0112) · Assess the content displayed and learners’ performance in a new setting separately.
  - [Perspectives on Teaching Acupuncture to Medical Students](https://doi.org/10.1089/acu.2024.0110) · Self-selection can affect interest reported after an elective.
  - [Integrating Medical Acupuncture Education into the Curriculum for Medical Students at Stanford University](https://doi.org/10.1089/acu.2024.0120) · Use distinct criteria for practical work, evidence appraisal and explanation.
  - [The Current Status of Acupuncture Education and Clinical Practices in Taiwan](https://doi.org/10.1089/acu.2024.0103) · Identify where technology is used and how competence is assessed at that stage.
  - [Acupuncture Education for Nonphysician Practitioners in the UK: An Overview](https://doi.org/10.1089/acu.2024.0133) · Use the article for historical context and verify current requirements separately.
  - [Challenges and Issues in Acupuncture Education in Malaysia](https://doi.org/10.1089/acu.2024.0096) · Document admissions, curriculum scope and clinical training requirements for each setting.
  - [Formulating and piloting assessment criteria for filiform needle manipulation techniques in acupuncture education: a sequential e-Delphi and feasibility study](https://doi.org/10.1186/s12906-026-05527-8) · After expert agreement, check whether independent examiners score the same performance consistently.
  - [Integrating Medical and Traditional Acupuncture Education in the United States: Enhancing Patient Care Through Combined Expertise](https://doi.org/10.1089/acu.2024.0140) · Account for prior medical training and program goals before comparing scores.
  - [Impact of Holism Based Blended Learning Model on Medical Immunology Among Traditional Chinese Medicine Students: A Comparative Survey Study](https://doi.org/10.2147/amep.s563848) · Interpret the teaching analogies through the learning objectives and exam content.
  - [Effectiveness of blending E-learning with field trip on Chinese herbal medicine education: quasi-experimental study](https://doi.org/10.1186/s12906-020-03034-y) · For a recognition aid, add a test on unfamiliar specimens in the field.
- **Measurement, evaluation and decision support**
  - [Deep autoencoder-powered pattern identification of sleep disturbance using multi-site cross-sectional survey data](https://doi.org/10.3389/fmed.2022.950327) · The three clusters depend on the study design. Check stability in a new population.
  - [A precise and accurate acupoint location obtained on the face using consistency matrix pointwise fusion method](https://doi.org/10.1016/s0254-6272(15)30017-0) · Inspect disagreement among annotators and how the reference was computed before evaluating a model.
  - [Longitudinal Digital Phenotyping of Traditional Chinese Medicine Constitution From Routine Health Examination Records: Retrospective Clinical Informatics Study](https://doi.org/10.2196/100063) · Keep the BMI baseline and check that repeated visits from one person stay in the same split.
  - [Application and Development of Intelligent Medicine in Traditional Chinese Medicine](https://doi.org/10.1007/s11596-021-2483-2) · Follow individual studies to check comparison groups and measured outcomes.
  - [Can Traditional Chinese Medicine Diagnosis Be Parameterized and Standardized? A Narrative Review](https://doi.org/10.3390/healthcare9020177) · Check repeatability before examining how measurements map to reference judgments.
  - [An AAM-Based Identification Method for Ear Acupoint Area](https://doi.org/10.3390/biomimetics8030307) · Contour fit and location error require different references.
  - [Refined Multiscale Entropy Analysis of Wrist Pulse for Gender Difference in Traditional Chinese Medicine among Young Individuals](https://doi.org/10.1155/2022/7285312) · Check age and sex balance across splits when evaluating pulse classifiers.
  - [Artificial Intelligence Meets Chinese Medicine](https://doi.org/10.1007/s11655-019-3169-5) · Separate measurement constraints from the capabilities of models available at the time.
  - [Partially Automated Method for Localizing Standardized Acupuncture Points on the Heads of Digital Human Models](https://doi.org/10.1155/2015/483805) · Check landmarks, scale and the reference anatomy before comparing coordinates.
  - [Reshaping Smart Pharmacy in TCM Hospitals via High-Reliability Organization Theory](https://doi.org/10.2147/jmdh.s594106) · Identify who receives alerts, who reviews them and how follow-up is documented.
  - [An automated technique to identify potential inappropriate traditional Chinese medicine (TCM) prescriptions](https://doi.org/10.1002/pds.3976) · The rules reflect observed patterns. Check false alarms, missed cases and reviewer disagreement.
  - [ISMAC: An Intelligent System for Customized Clinical Case Management and Analysis](https://doi.org/10.1155/2015/473168) · Save the fields, filters and exclusions used to build each case collection.
  - [When Precision May Not Be Necessary: A Qualitative Challenge to the Acupoint Specificity Assumption in Parent-Delivered Pediatric Tuina ](https://doi.org/10.1177/19336586261487162) · Interviews cannot establish an acceptable localization error for a model. That threshold needs separate testing.
  - [Spatial profiles of acupoint use across the distal-proximal Five-Shu sequence](https://doi.org/10.1016/j.imr.2026.101382) · An ordinal chart and a map scaled by physical distance answer different questions.
  - [Integration of computerized acupoint identification into clinical reasoning in knee osteoarthritis rehabilitation from acupuncturists' perspectives: A qualitative study](https://doi.org/10.1016/j.jbmt.2026.06.028) · Interviews explain use in practice. Accuracy requires a separate annotated evaluation.
  - [Personalized Body Constitution Inquiry Based on Machine Learning](https://doi.org/10.1155/2020/8834465) · Compare agreement on constitution labels alongside the time saved.

### Source revisions and terms

- [AcuKG · 426865f4](https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/blob/426865f4e4bfb4c00243ba61e918bd2690192027/README) · Five types cover 1,839 entities, including 361 acupoints and 404 anatomical locations. A public repository is listed in the paper. No repository-wide data licence was verified. Check the terms of each underlying source.
- [CBLUE · 6a2c54f6](https://github.com/CBLUEbenchmark/CBLUE/blob/6a2c54f6a69265a33181c752a5350277149b8883/README.md) · Check labels and submissions separately for entities, relations and normalization. Data access is separate from code. The repository lists Apache-2.0. It does not establish rights to all source data.
- [CMExam · fadb22c8](https://github.com/williamliujl/CMExam/blob/fadb22c89beb1b7115dc36460ba792eb96b7b972/README.md) · Review academic-use limits and check whether a conversion places the answer in the prompt. The project lists Apache-2.0 but separately limits the questions to academic and research use.
- [Medical-LLMs-Chinese-Exam · 363d2236](https://github.com/jingnant/Medical-LLMs-Chinese-Exam/blob/363d2236dc3eaeaaac2c2a98e042772a8bb3dc5c/README.md) · List exams, subjects and years before pooling scores. The repository lists Apache-2.0. It does not establish rights to all source data.
- [MTCMB · faffd813](https://github.com/Wayyuanyuan/MTCMB/blob/faffd813c67fe012cef74277a23270d5dd6db9b8/ReadMe_cn.md) · The 12 subsets comprise 7,100 examples. Check the code and the Zenodo data archive separately. Zenodo deposit lists CC BY 4.0. Check the original source materials separately.
- [TCMBench · c3168875](https://github.com/ywjawmw/TCMBench/blob/c3168875e299627472085c58a6b312c041ba6494/README.md) · Three levels cover 13 subtasks. Verify examples, scoring resources and the complete question set separately. No data licence confirmed on the project page. Check original sources separately. No separate licence for the scoring files was confirmed.
- [VietMedKG · 9fbbd52d](https://github.com/HySonLab/VietMedKG/blob/9fbbd52d2fa22f556f0c8b3a5cc2720b8445812e/README.md) · Check graph entities, relations and tasks and distinguish the preprint from the published paper. Project README declares MIT. Check source graph and underlying references separately.
- [TCMEval-PA · Prescription audit · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/readme_zh.md) · The code folder lists five notebooks. The workbook with 328 items is in Figshare version 3. cc-by-4.0 per deposit metadata. Check individual components and upstream terms separately.
- [TCMEval-CPE · Graduate entrance questions · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-CPE/readme.md) · The README describes 165 items. GitHub lists an example and version 4 of the archive lists bilingual workbooks. DataCite lists CC BY 4.0 for the deposit. Original examination questions may have separate terms.
- [TCMEval-SDT · Syndrome differentiation · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-SDT/readme.md) · The benchmark evaluates 300 cases in four steps. Version 5 lists two additional results files compared with version 4. DataCite lists CC BY 4.0 for the v5 deposit. Confirm source case permissions separately.
- [TCMEval Formula classification examples · 40f94f4c](https://github.com/zhuyan166/TCMEval/blob/40f94f4c4e80dc37ea6a9ab7e9008bfd3fb7dfef/evaluation/TCMEval-Formula/readme.md) · The project describes 2,442 records but the listed workbook is labeled as an example. Only the example listing was verified. No blanket licence for the full collection was established.
- [TCM-DiagCommit · 5dfea9a6](https://github.com/Ethan-ai637/TCM-DiagCommit/blob/5dfea9a6fd5ec826e4ab391548fac88e81a5be46/README.md) · The 23,842 tasks come from 1,834 source cases. Check overlap by case across splits. Authors label derived tasks CC BY 4.0 and code MIT. The source TCM-SD separately declares CC BY-NC-SA 4.0. Resolve the scope before reuse.
- [TCMClinicalReason-Bench · a9861606](https://github.com/NJUCM-BJUCM-TCM-AI/TCMClinicalReason-Bench/blob/a9861606e41ccb03a1f2f485452016db9fec2253/README.md) · The project lists 2,000 test inputs and seven answer components. The team scores submissions. The dataset README declares CC BY-NC 4.0 for non-commercial research. Reference labels remain private. Verify consent and source rights separately.
- [Scoring code for the Chinese medicine constitution questionnaire · 10.5281/zenodo.4431679](https://doi.org/10.5281/zenodo.4431679) · The deposit supplies questionnaire scoring code. Inspect missing answers and item direction before comparing labels. cc-by-4.0 per deposit metadata. Check individual components and upstream terms separately.

Checked on 28 December 2026 using file listings, configurations and project descriptions. We did not run the models or tests.
