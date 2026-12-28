# 越南药用植物图像与标签核对

[English](#english) · [药用植物和饮片图像指南](2026-12-28-herbal-images.md)

## 为什么同一张照片会读出不同的药名？

先核对模型版本里的 id2label。下表从零开始计数，标签开头的数字属于名称。

| 输出位置 | [77 类](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/config.json) | [78 类](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/config.json) |
| ---: | --- | --- |
| 74 | `7_Can_khuong` | `78_Cam_thao_day` |
| 75 | `8_Ty_Giai` | `7_Can_khuong` |
| 76 | `9_Cot_toai_bo` | `8_Ty_Giai` |
| 77 | — | `9_Cot_toai_bo` |

前 74 个位置相同。四个仓库各有一份权重，文件标识互不相同。两种表与 104 类配置分别有 69 和 70 个完全相同的标签。仅凭这些信息无法判断训练数据是否相同。

**选数据时先数原图。** 例如 11,040 张叶片图中有 1,380 张原始照片。用同一照片生成的增强图应跟原图放在同一组，分组后再划分训练和测试集。

## 先选标签和模型

| 来源 | 能查到什么 |
| --- | --- |
| [LongLe3102000 越南语药材图像分类（77 类）](https://huggingface.co/LongLe3102000/herbal_identification) · [3a00bc5f6](https://huggingface.co/LongLe3102000/herbal_identification/tree/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928) | 模型按 77 个越南语药材标签分类。图像处理器把输入缩放到 224 × 224。编号从零计数时，第 74 号输出对应 7_Can_khuong。 权重标识前 12 位 816369e5ca37. 未查到权重许可或明确的训练集清单。复用前请向发布者核实。 |
| [LongLe3102000 v3 越南语药材图像分类（77 类）](https://huggingface.co/LongLe3102000/herbal_identification_v3) · [9cda562f9](https://huggingface.co/LongLe3102000/herbal_identification_v3/tree/9cda562f92798c6772db41681baaab13cf9f8b4d) | v3 与同一账号的另一份分类器使用相同的 77 项标签顺序，权重文件标识不同。两份均按 224 × 224 输入。 权重标识前 12 位 0bfd131931d3. 未查到权重许可或明确的训练集清单。复用前请向发布者核实。 |
| [Laimaimai 越南语药材图像分类（78 类）](https://huggingface.co/Laimaimai/herbal_identification) · [d96f404b9](https://huggingface.co/Laimaimai/herbal_identification/tree/d96f404b9cedeb227af3eb4215ce5c2a464c4313) | 这份 78 类模型的第 74 号输出为 78_Cam_thao_day。与 77 类表相比，后面三个标签的位置都向后移动了一位。 权重标识前 12 位 c0845a224b25. 未查到权重许可或明确的训练集清单。复用前请向发布者核实。 |
| [catmeomeo 越南语药材图像分类（78 类）](https://huggingface.co/catmeomeo/herbal_identification) · [dbd0cbfeb](https://huggingface.co/catmeomeo/herbal_identification/tree/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d) | 配置列出 78 个越南语标签，次序与 Laimaimai 版本相同。模型文件标识不同，推理结果需要分别验证。 权重标识前 12 位 3619bff7db56. 未查到权重许可或明确的训练集清单。复用前请向发布者核实。 |
| [越南药材图像分类 Duoclieu（104 个标签）](https://huggingface.co/Tunghoangtrung/Duoclieu) | 模型用视觉 Transformer 分类。配置列出 104 个标签，目录有一份 safetensors 权重。图像处理器将图片缩放至 224 × 224，再缩放像素值和归一化。未查到权重许可。 |

## 从照片查到物种和成分

| 来源 | 能查到什么 |
| --- | --- |
| [VietHerb70 怎样用专家复核扩充药用植物照片](https://ssrc.fit.iuh.edu.vn/conf/article/view/324) | 系统给出三个候选物种，经专家审核后再入库。论文报告 70 种植物、23,574 张图，比较 3 种冻结的视觉模型和 5 个分类器。 BioCLIP 2 配逻辑回归在五次分层划分中取得 98.26% 的平均宏 F1。压缩实验换了分类器，拒识阈值只在浮点版复核。未确认图像公开授权。 |
| [越南十种药用植物的手机实拍分类](https://www.ijml.org/index.php?a=show&c=index&catid=85&id=937&m=content) | 研究用手机在自然场景拍摄 10 种药用植物，共 10,000 张。研究者固定深度特征提取方式，比较 7 种分类方法。 以期刊署名为准。Crossref 还把一个院系列作作者。论文未给出可核对的图片复用许可。 |
| [孙德胜大学药学院药用植物园](https://pharmacy.tdtu.edu.vn/duoc-lieu) | 按植物查越南名、学名、别名、形态、显微特征、粉末特征与药用部位，适合练习把实物照片和生药学描述对应起来。 仅核对教学网页。批量下载、转载和训练许可待核。 |
| [越南药用植物名录（2016）](https://www.vienduoclieu.org.vn/tin-tuc/Vien_Duoc_lieu_xuat_ban_cuon_sach_Danh_luc_cay_thuoc_Viet_Nam_358) | 《Danh lục cây thuốc Việt Nam》共 1,191 页。研究院列出 5,117 个种及种下分类单元，涉及 1,823 属、360 科。 |
| [越南与印度尼西亚共同分布的药用开花植物](https://doi.org/10.30574/wjarr.2024.21.2.0516) | 研究整理两地都有分布记录的药用开花植物，共 922 种、600 属、140 科。 按期刊 DOI 引用。Zenodo 收录同题同作者的存档，版本 DOI 与系列 DOI 共用一条论文记录。 |
| [VIETHERB 越南草药物种与代谢物库（论文版本）](https://pubmed.ncbi.nlm.nih.gov/30407009/) | 论文记载 2,881 个物种、10,887 个代谢物和 458 个地理位置，可按学名追踪对应关系。 未确认当前数据库服务或全库再发布许可。 |
| [VIETHERB 如何按学名串起越南草药资料](https://doi.org/10.1021/acs.jcim.8b00399) | 论文介绍一个可按学名查找的越南草药数据库，连接物种、代谢物、形态、地理分布和文献记载的用途。 |
| [用 VIETHERB 成分记录做计算筛选](https://doi.org/10.1007/s00894-022-05051-9) | 研究从 VIETHERB 取出四千多种化合物的记录，用分子对接和模拟比较与 BACE1 结合的预测结果。 |
| [西贡大学越南药用植物叶片识别项目](https://en.sgu.edu.vn/vi/du-an-khoa-hoc-cong-nghe-cua-truong-dai-hoc-sai-gon-duoc-tai-tro-boi-vinif/) | VINIF.2019.DA13 计划建设药用植物叶片图像和物种资料库，研究专业设备与普通相机在不同背景下的识别问题。 学校和基金方记录了项目目标。暂未核实最终发布版本、规模或开放许可，也没有证据关联到同名的其他图片库。 |
| [Phạm Thế Bảo](https://en.sgu.edu.vn/vi/du-an-khoa-hoc-cong-nghe-cua-truong-dai-hoc-sai-gon-duoc-tai-tro-boi-vinif/) | 西贡大学 2019 年公告列其为信息技术学院负责人，主持越南药用植物叶片识别和资料库建设项目。 项目比较专业设备和日常相机的图像条件。校方记录支持当年的项目身份，当前任职、招生和毕业去向仍待核实。 |

## 五份数据和相应论文

| 来源 | 能查到什么 |
| --- | --- |
| [印度南部药用植物实拍图 SIMPD（登记第 2 版）](https://data.mendeley.com/datasets/9d89vjcghv/2) | 登记列有 20 类植物、2,503 张照片。植物包括草本、灌木和乔木，适合比较不同生长形态和拍摄背景。 CC BY-NC 3.0，见本版登记。 |
| [印度南部药用植物的实景图像怎样采集](https://doi.org/10.1016/j.dib.2025.111660) | SIMPD 在真实环境拍摄药用植物，并整理分类信息。论文介绍光照和背景变化，便于评估野外拍摄的识别难度。 |
| [六种药用植物叶片图（第 2 版）](https://data.mendeley.com/datasets/fj93rrfv2y/2) | 同一数据集同时包含实拍和增强图片，1,380 张原图扩展为 11,040 张。 CC BY 4.0，见本版登记。 |
| [六种药用植物的叶片原图与增强图](https://doi.org/10.1016/j.dib.2025.112129) | 手机在自然光下采集 1,380 张原图。七种增强操作生成 9,660 张变体，合计 11,040 张，图像统一到 512 × 512。 |
| [PriBeL 蒌叶图像（第 1 版）](https://data.mendeley.com/datasets/btdym2t6mt/1) | 1,800 张照片中有健康叶 669 张、干叶 622 张和病叶 509 张，包含田间和受控环境。 CC BY 4.0，见本版登记。 |
| [蒌叶的田间照片和受控环境照片](https://doi.org/10.1016/j.dib.2025.111674) | PriBeL 整理 1,800 张蒌叶图像，记录健康、干燥和病害三类状态，可用来研究拍摄环境对分类的影响。 |
| [白花丹叶片图像（第 2 版）](https://data.mendeley.com/datasets/twpv7hhmgb/2) | 登记页说明图像已划分训练和测试部分，数据论文再给出健康、异常、干燥三种状态及数量。 CC BY 4.0，见本版登记。 |
| [白花丹叶片的三种状态](https://doi.org/10.1016/j.dib.2023.109929) | 数据论文列出 10,660 张白花丹叶片图，分为健康 5,288 张、异常 3,343 张、干燥 2,029 张。 |
| [五种草本植物的叶片原图和增强图（第 1 版）](https://data.mendeley.com/datasets/fmpf798zcn/1) | 登记说明列出 2,500 张采集图和 30,000 张增强图，可单独核对图像变换对识别结果的影响。 CC BY 4.0，见本版登记。 |
| [把叶片颜色和叶脉走向分开学](https://doi.org/10.3389/frai.2026.1771431) | 研究把 7 种植物的 14,344 对彩色图和叶脉骨架图交给两个分支处理，再合并特征。论文报告总体准确率为 97%。 |

## 药材来源与鉴定

| 来源 | 能查到什么 |
| --- | --- |
| [冬虫夏草图像里哪些细节能帮助分类](https://doi.org/10.3390/s25227082) | PFL-Net 从不同尺度提取外观差异，逐步学习冬虫夏草图像特征，在论文的 CSD 测试中首选类别准确率为 94.43%。 |
| [区分植物种类和区分红花种质有多大差别](https://doi.org/10.1038/s41598-026-42449-4) | EfficientSwinB 系列在印度和印度尼西亚药用植物数据上的准确率为 99.75% 和 97.70%。细分红花种质时，相应模型为 91.63%。 |
| [用近红外光谱辨别三七产地](https://doi.org/10.1021/acsomega.4c10816) | 研究比较不同维度的傅里叶变换近红外光谱和分类模型，考察哪些特征能区分不同产区的三七样本。 |
| [七处中药材市场的 DNA 条形码调查](https://doi.org/10.1038/srep18723) | 研究抽取 1,436 份样品，其中 1,260 份获得可供比较的 ITS2 序列。在这部分样品中，约 4.2% 被判为掺伪。 |
| [越南三地巴戟天的物种鉴定与遗传差异](https://doi.org/10.3390/genes13111938) | 研究对广平、承天顺化和广南三个群体使用四种 DNA 条形码核对物种，再用微卫星标记研究遗传差异。 |
| [人参属药材的种类、分布和鉴定方法](https://doi.org/10.1080/10408347.2020.1736506) | 综述回看约三十年的 210 多篇文献及相关书籍，梳理人参属植物、药材和中成药的分类、分布与鉴定技术。 |
| [如何核查一包标称草药的越南粉剂成分](https://doi.org/10.1016/j.jpba.2014.04.013) | 研究用核磁共振和液相色谱质谱分析一份粉剂，检出多种标签未体现的药物成分，说明外观鉴别有边界。 |
| [植物化学分类怎样补充外观鉴定](https://doi.org/10.3390/plants14142234) | 综述讨论如何按代谢物特征比较药用植物，并梳理化学分类用于物种鉴别时的依据和限制。 |
| [用微型传感器读取药用植物化学特征](https://doi.org/10.3390/nano15120899) | 综述比较芯片实验室、光学和电化学传感器怎样检测植物代谢物，讨论现场测量的可行性。 |
| [AI 如何衔接药用植物鉴定和成分研究](https://doi.org/10.1111/cbdd.70372) | 综述按研究步骤讨论 AI 的用途，涉及物种名称歧义、复杂提取物、重复发现已知成分和结构鉴定。 |
| [香港浸会大学中药材图像数据库](https://library.hkbu.edu.hk/electronic/libdbs/mmd/) | 从药材形态查来源和性状，分类页可按根及根茎、花、果实与种子等部位浏览。药材与原植物分库收录，检索页可能要求浏览器验证。 支持在线查阅，未核实批量下载、图片转载或训练许可。 |
| [香港浸会大学中药方剂图像数据库](https://library.hkbu.edu.hk/electronic/libdbs/cmfid/) | 浸大中英文查询页均可打开，英文页列出 182 首方剂。可按分类查组成、剂型、功用和方歌。做配伍检索时，可先核对方名，再逐味查看组成，避免把别名算成不同方剂。 支持在线查阅，未核实批量下载、图片转载或训练许可。 |
| [CHM-315](https://doi.org/10.6084/m9.figshare.32745123) | CHM-315 按类别均衡收集 315 类药材图像，每类 400 张，共 126,000 张。第 1 版列出 35 个文件，文件数和类别数须分开看。 登记为 CC BY 4.0，另核各文件来源。 |
| [白泽中医药基原鉴定图像数据集](https://doi.org/10.57760/sciencedb.41638) | 资料将植物生境、原植物及药用部位照片与中文名、拉丁名和分类信息对应起来。V2 为受限访问，影像权利归拍摄者及所属机构，使用前需获得授权。 V2 为受限访问，复用须获权利人同意。 |

## 识别难点与模型评测

| 来源 | 能查到什么 |
| --- | --- |
| [斯里兰卡哪些药用植物最容易被认错](https://doi.org/10.1016/j.compbiomed.2024.109349) | 文献和问卷调查列出 53 种容易与其他植物混淆的药用植物。研究又用其中一个属的 5 个种测试叶片识别。 |
| [怎样单独测试外形相似的药用植物](https://doi.org/10.1016/j.mex.2025.103652) | CISCS 按物种间的相似性分组，组合颜色、纹理和形状特征，再用多个分类器投票，观察不同组的识别难度。 |
| [FloraMediX 如何从照片查到物种资料](https://doi.org/10.3389/fbinf.2026.1864201) | 系统用 Swin Transformer 分类，再按物种查已有资料。75 种印度药用植物的测试集有 20,880 张图，首选类别准确率为 93.70%。 |
| [MediFlora-Net 怎样组合多种植物图像特征](https://doi.org/10.1016/j.compbiolchem.2025.108674) | 论文把深度学习、受量子方法启发的特征提取和集成分类放在同一套植物识别流程里，并给出实现地址。 |
| [阿尔及利亚唇形科植物的叶片分类和文献查证](https://doi.org/10.1016/j.compbiolchem.2026.109617) | 研究汇总三个公开来源的 19,145 张照片，先做叶片分类，再从文献梳理候选成分和待验证的研究假设。 |
| [把叶形知识和 ResNet-50 结合起来](https://doi.org/10.1080/0954898x.2024.2447878) | 研究把叶片可见属性组织成知识规则，再合并回归神经网络和 ResNet-50 的结果，在 15 类叶片上比较单一和组合模型。 |
| [在手机上用轮廓识别药用植物](https://doi.org/10.1007/s11277-023-10476-3) | 研究把封闭轮廓转换为形状描述，再交给移动端模型分类。论文在 64 × 64 像素图像上报告 96% 的准确率。 |
| [给 DenseNet 加入叶片纹理滤波](https://doi.org/10.1155/2022/1189509) | OTAMNet 在 DenseNet201 的过渡层加入 Log-Gabor 滤波，在作者自建数据和四个外部叶片数据集上分别测试。 |

## 韩国腹诊图像与传感器

| 来源 | 能查到什么 |
| --- | --- |
| [腹部热成像如何比较温度分布](https://doi.org/10.5573/ieie.2022.59.7.78) | 韩国韩医学研究院研究者把每幅图的最低温到最高温均分四段，比较腹痛组和对照组各温度区间所占面积和平均温度。 论文报告最低温度区间的面积占比有组间差异。该指标和红外图像边缘强度的定义不同，不能直接换算。 |
| [怎样给腹部测量位置分区](https://patents.google.com/patent/KR102601951B1/en) · KR102601951B1 | 专利提出按身体位置划分腹部区域，便于在相应位置记录腹诊测量和刺激操作。 同族 88420112 · [KR20230149700A](https://patents.google.com/patent/KR20230149700A/ko) KR1020220120598A · [WO2023204596A1](https://patents.google.com/patent/WO2023204596A1/en) PCT/KR2023/005299 韩国申请和 PCT 申请共有优先权日，申请号与申请日各自独立。PCT 申请于 2023 年 4 月 19 日提交，国际公开仅表示文本已公开。 |
| [如何从腹部红外图像提取冷感指标](https://patents.google.com/patent/KR102734993B1/en) · KR102734993B1 | 装置在红外腹部图像中选取区域，计算边缘强度的平均值，再与阈值比较。说明书将它与韩医学的寒热判断联系起来。 同族 74126914 · [KR20210001271A](https://patents.google.com/patent/KR20210001271A/ko) KR1020190077122A 申请公开题名含装置和方法，授权题名只写装置。判断权利范围应另核授权文本。 |
| [用多点腹诊信号研究功能性消化不良](https://patents.google.com/patent/KR102462825B1/en) · KR102462825B1 | 专利描述从腹部多个位置提取压痛特征，由模型计算不同证型的概率。深度学习是说明书列举的实现方式之一。 同族 81584781 · [KR20220056778A](https://patents.google.com/patent/KR20220056778A/ko) KR1020210039139A 与同日提交的另一项腹诊装置有不同的韩国申请号，须按申请号和同族号检索。专利文献没有提供可复用的模型权重。 |
| [김근호](https://kiom.re.kr/organizationEng/department/0553?d=D00071&mid=a20103020402) | 韩国韩医学研究院研究员。参与用语音和面部特征研究四象体质，也研究舌象随拍摄时段的变化、皮肤测量和腹诊量化。 |
| [김지혜](https://kiom.re.kr/organizationEng/department/1462?d=D00071&mid=a20103020402) | 成果涉及舌象特征在一天中的变化与桡动脉脉搏波。适合追踪采集时间对数字化四诊研究的影响。 |

2026 年 12 月 28 日核对。权重标识来自发布清单，未下载原图或权重。专利只核对公开题录，当前权利状态请查相应登记簿。

# English

## Vietnamese medicinal plant images and labels

[Guide to botanical and herbal images](2026-12-28-herbal-images.md#english)

## Why can the same prediction produce two different names?

Use id2label from the exact model revision. Output positions start at zero. Numeric prefixes are part of the label strings.

| Output | [77 labels](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/config.json) | [78 labels](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/config.json) |
| ---: | --- | --- |
| 74 | `7_Can_khuong` | `78_Cam_thao_day` |
| 75 | `8_Ty_Giai` | `7_Can_khuong` |
| 76 | `9_Cot_toai_bo` | `8_Ty_Giai` |
| 77 | — | `9_Cot_toai_bo` |

Indices 0–73 agree. The four weight files have distinct identifiers. The two maps share 69 and 70 exact strings respectively with the 104-label configuration. Overlap in training images is unknown.

**Count original photographs first.** One set expands 1,380 captures to 11,040 images. Keep each photo with all its variants when assigning train and test groups.

## Label maps and checkpoints

| Source | What to check |
| --- | --- |
| [LongLe3102000 ViT for 77 Vietnamese herbal labels](https://huggingface.co/LongLe3102000/herbal_identification) · [3a00bc5f6](https://huggingface.co/LongLe3102000/herbal_identification/tree/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928) | This ViT uses 77 Vietnamese herbal labels and resizes images to 224 × 224. Zero-based output 74 maps to 7_Can_khuong. Weight SHA-256 prefix 816369e5ca37. No explicit weight licence or training inventory was found. Check with the publisher before reuse. |
| [LongLe3102000 v3 ViT for 77 Vietnamese herbal labels](https://huggingface.co/LongLe3102000/herbal_identification_v3) · [9cda562f9](https://huggingface.co/LongLe3102000/herbal_identification_v3/tree/9cda562f92798c6772db41681baaab13cf9f8b4d) | The v3 model preserves the order of all 77 labels from another classifier under the same account. The weight identifiers differ. Both expect 224 × 224 images. Weight SHA-256 prefix 0bfd131931d3. No explicit weight licence or training inventory was found. Check with the publisher before reuse. |
| [Laimaimai ViT for 78 Vietnamese herbal labels](https://huggingface.co/Laimaimai/herbal_identification) · [d96f404b9](https://huggingface.co/Laimaimai/herbal_identification/tree/d96f404b9cedeb227af3eb4215ce5c2a464c4313) | The 78-class configuration puts 78_Cam_thao_day at zero-based index 74. The final three labels from the 77-class table each move one place. Weight SHA-256 prefix c0845a224b25. No explicit weight licence or training inventory was found. Check with the publisher before reuse. |
| [catmeomeo ViT for 78 Vietnamese herbal labels](https://huggingface.co/catmeomeo/herbal_identification) · [dbd0cbfeb](https://huggingface.co/catmeomeo/herbal_identification/tree/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d) | All 78 Vietnamese labels match the Laimaimai listing in order. The weight identifiers differ. Test outputs separately. Weight SHA-256 prefix 3619bff7db56. No explicit weight licence or training inventory was found. Check with the publisher before reuse. |
| [Duoclieu ViT classifier with 104 labels](https://huggingface.co/Tunghoangtrung/Duoclieu) | This vision transformer lists 104 labels and one safetensors weight file. Its processor resizes images to 224 × 224 and applies rescaling and normalisation. Weight licensing is unverified. |

## From images to species and metabolites

| Source | What to check |
| --- | --- |
| [A Vision Foundation Model-Based System for Recognizing and Collecting Data on 70 Vietnamese Medicinal Plant Species
							/ Hội thảo khoa học cấp Khoa - FIT.IUH](https://ssrc.fit.iuh.edu.vn/conf/article/view/324) | The application suggests three species and requires expert review before accepting submissions. The study pairs three frozen vision encoders with five classifiers on 23,574 images of 70 species. BioCLIP 2 with logistic regression averaged 98.26% macro F1 over five stratified splits. Compression used a different classifier. Rejection was evaluated on FP32 only. Image reuse terms remain unverified. |
| [Vietnamese Herbal Plant Recognition Using Deep Convolutional Features](https://www.ijml.org/index.php?a=show&c=index&catid=85&id=937&m=content) | The authors photographed ten Vietnamese medicinal plant species in natural settings, collecting 10,000 phone images. They compared seven classifiers on a common set of deep features. The publisher lists four authors. Crossref also includes a department in its author list. Check image rights separately. |
| [Ton Duc Thang University herbal garden](https://pharmacy.tdtu.edu.vn/duoc-lieu) | The teaching garden pairs photographs with Vietnamese names, scientific names, synonyms, morphology, microscopy and plant parts. Teaching pages only. Bulk download, redistribution and training rights remain unverified. |
| [Checklist of Medicinal Plants in Vietnam (2016)](https://www.vienduoclieu.org.vn/tin-tuc/Vien_Duoc_lieu_xuat_ban_cuon_sach_Danh_luc_cay_thuoc_Viet_Nam_358) | The institute reports 5,117 species and infraspecific taxa across 1,823 genera and 360 families in this 1,191-page checklist. |
| [Medicinal flowering plants distributed in both Vietnam and Indonesia: The diversity and proposing some solutions for development](https://doi.org/10.30574/wjarr.2024.21.2.0516) | The study lists 922 medicinal flowering plant species across 600 genera and 140 families recorded in both Vietnam and Indonesia. Cite the journal DOI. The Zenodo version and concept identifiers point to a matching archive under the same title and authors. |
| [VIETHERB species and metabolites in the published release](https://pubmed.ncbi.nlm.nih.gov/30407009/) | The reported release connects 2,881 species, 10,887 metabolites and 458 locations through scientific names. Current service availability and database redistribution rights remain unverified. |
| [VIETHERB: A Database for Vietnamese Herbal Species](https://doi.org/10.1021/acs.jcim.8b00399) | The VIETHERB paper describes a scientific-name index linking Vietnamese medicinal species to metabolites, morphology, distribution and documented uses. |
| [In silico screening of potential β-secretase (BACE1) inhibitors from VIETHERB database](https://doi.org/10.1007/s00894-022-05051-9) | The study drew over 4,000 compounds from VIETHERB and compared predicted binding to BACE1 through docking and simulation. |
| [Saigon University project on Vietnamese medicinal leaf recognition](https://en.sgu.edu.vn/vi/du-an-khoa-hoc-cong-nghe-cua-truong-dai-hoc-sai-gon-duoc-tai-tro-boi-vinif/) | VINIF.2019.DA13 proposed a medicinal leaf image database and species records, covering professional and ordinary cameras in different settings. The university and funder describe project goals. A final release, size, licence and links to other image collections remain unconfirmed. |
| [Phạm Thế Bảo](https://en.sgu.edu.vn/vi/du-an-khoa-hoc-cong-nghe-cua-truong-dai-hoc-sai-gon-duoc-tai-tro-boi-vinif/) | A 2019 Saigon University notice names Phạm Thế Bảo as head of its information technology faculty and lead of a project on medicinal leaf recognition and records. The project considers controlled images and ordinary cameras. This historical role does not confirm a current post, student openings or graduate destinations. |

## Five deposits and the associated studies

| Source | What to check |
| --- | --- |
| [South Indian Medicinal Plants (SIMPD), deposit 2](https://data.mendeley.com/datasets/9d89vjcghv/2) | The deposit lists 2,503 images across 20 classes, including herbs, shrubs and trees photographed in varied surroundings. CC BY-NC 3.0 per deposit metadata. |
| [Medicinal plants of South India: A comprehensive dataset for species identification](https://doi.org/10.1016/j.dib.2025.111660) | SIMPD documents plants photographed in real settings in South India. Its data paper explains taxonomic metadata and variation in lighting and surroundings. |
| [Medicinal Plant Identification Dataset, release 2](https://data.mendeley.com/datasets/fj93rrfv2y/2) | This collection combines field photographs and transformed copies, expanding 1,380 originals to 11,040 images. CC BY 4.0 per deposit metadata. |
| [An extensive visual data for reliable identification of medicinal plant leaves](https://doi.org/10.1016/j.dib.2025.112129) | A phone captured 1,380 originals in natural light. Seven transformations produced another 9,660 images for 11,040 samples at 512 × 512 pixels. |
| [PriBeL betel leaf photographs, release 1](https://data.mendeley.com/datasets/btdym2t6mt/1) | The deposit lists 669 healthy, 622 dried and 509 diseased betel leaf images from field and controlled settings. CC BY 4.0 per deposit metadata. |
| [PriBeL: A primary betel leaf dataset from field and controlled environment](https://doi.org/10.1016/j.dib.2025.111674) | PriBeL records 1,800 betel leaf images across healthy, dried and diseased states under field and controlled conditions. |
| [Plumbago zeylanica leaf images, release 2](https://data.mendeley.com/datasets/twpv7hhmgb/2) | The release describes training and test partitions. The data paper gives counts for healthy, unhealthy and dried leaves. CC BY 4.0 per deposit metadata. |
| [Plumbago Zeylanica ( Chitrak ) leaf image dataset: A comprehensive collection for botanical studies, herbal medicine research, and environmental analyses](https://doi.org/10.1016/j.dib.2023.109929) | The data paper reports 10,660 Plumbago zeylanica images, comprising 5,288 healthy, 3,343 unhealthy and 2,029 dried leaves. |
| [Five herb species with original and augmented leaf images, release 1](https://data.mendeley.com/datasets/fmpf798zcn/1) | The deposit describes 2,500 captured images and 30,000 augmented copies. Researchers can investigate how transformations affect recognition. CC BY 4.0 per deposit metadata. |
| [Fusing appearance and vein morphology using dual-branch deep networks for accurate medicinal plant identification](https://doi.org/10.3389/frai.2026.1771431) | Two branches process colour and vein skeletons separately before combining features. Across 14,344 pairs from seven species, the paper reports 97% overall accuracy. |

## Identity and provenance

| Source | What to check |
| --- | --- |
| [A Progressive Feature Learning Network for <i>Cordyceps sinensis</i> Image Recognition](https://doi.org/10.3390/s25227082) | PFL-Net learns fine visual differences at multiple scales. Its first prediction was correct on 94.43% of the CSD test images. |
| [A unified EfficientSwinB-based framework for medicinal plant recognition and safflower germplasm classification](https://doi.org/10.1038/s41598-026-42449-4) | EfficientSwinB variants reached 99.75% and 97.70% on Indian and Indonesian medicinal plant sets. A fine-grained variant reached 91.63% on safflower germplasm. |
| [FT-NIR Spectra of Different Dimensions Combined with Machine Learning and Image Recognition for Origin Identification: An Example of Panax notoginseng ](https://doi.org/10.1021/acsomega.4c10816) | The authors compared forms of Fourier transform near-infrared spectra and classification methods for assigning notoginseng samples to growing areas. |
| [An authenticity survey of herbal medicines from markets in China using DNA barcoding](https://doi.org/10.1038/srep18723) | Of 1,436 samples from seven Chinese medicine markets, 1,260 yielded ITS2 sequences for comparison. About 4.2% of that subset were classified as adulterants. |
| [Phylogenetic Analysis Based on DNA Barcoding and Genetic Diversity Assessment of Morinda officinalis How in Vietnam Inferred by Microsatellites](https://doi.org/10.3390/genes13111938) | Four DNA barcodes supported species checks in three Vietnamese populations of Morinda officinalis. Microsatellite markers assessed genetic variation. |
| [Application of Identification and Evaluation Techniques for Ethnobotanical Medicinal Plant of Genus Panax : A Review](https://doi.org/10.1080/10408347.2020.1736506) | The review draws on over 210 articles and related books spanning three decades to compare Panax species, distributions and methods for identifying raw and formulated products. |
| [Identification and quantitation of the ingredients in a counterfeit Vietnamese herbal medicine against rheumatic diseases](https://doi.org/10.1016/j.jpba.2014.04.013) | NMR and liquid chromatography–mass spectrometry detected several pharmaceutical compounds in a powder marketed as a Vietnamese herbal product. |
| [Chemotaxonomy, an Efficient Tool for Medicinal Plant Identification: Current Trends and Limitations](https://doi.org/10.3390/plants14142234) | This review examines how metabolite profiles can distinguish medicinal plants and where chemical classification becomes uncertain. |
| [Micro- and Nanoengineered Devices for Rapid Chemotaxonomic Profiling of Medicinal Plants](https://doi.org/10.3390/nano15120899) | The review compares lab-on-chip, optical and electrochemical sensors for profiling plant metabolites, including options for field measurement. |
| [Integrating Artificial Intelligence Into Drug Discovery From Medicinal Plants: Current Applications and Infrastructural Challenges](https://doi.org/10.1111/cbdd.70372) | The review follows AI applications across plant identification and compound research, including naming ambiguity, complex extracts and rediscovery of known compounds. |
| [Chinese Medicinal Material Images Database](https://library.hkbu.edu.hk/electronic/libdbs/mmd/) | Browse medicinal materials by part, such as root, flower, fruit or seed. Use the separate plant collection for the living plant. The search service may request browser verification. The library provides an online catalogue. We did not verify bulk download rights or a licence to redistribute images or train models. Check the collection and individual item terms. |
| [Chinese Medicine Formulae Images Database](https://library.hkbu.edu.hk/electronic/libdbs/cmfid/) | HKBU lists 182 formulas. Browse by category, then check names, ingredients, dosage forms and traditional mnemonic verses. Resolve name variants before counting combinations. The library provides an online catalogue. We did not verify bulk download rights or a licence to redistribute images or train models. Check the collection and individual item terms. |
| [CHM-315](https://doi.org/10.6084/m9.figshare.32745123) | CHM-315 reports 400 images for each of 315 classes, or 126,000 images. Version 1 lists 35 files. A file can contain multiple classes. cc-by-4.0 per deposit metadata. Check individual components and upstream terms separately. |
| [Baize TCM Botanical Origin Images](https://doi.org/10.57760/sciencedb.41638) | The V2 release links habitat, plant and medicinal-part images to Chinese and Latin names and taxonomy. Access is restricted. The photographers and their institutions retain rights to the images and require authorization for use. Restricted access. Permission required from rights holders. |

## Recognition and evaluation

| Source | What to check |
| --- | --- |
| [Misidentifications in ayurvedic medicinal plants: Convolutional neural network (CNN) to overcome identification confusions](https://doi.org/10.1016/j.compbiomed.2024.109349) | A literature and questionnaire survey flagged 53 medicinal plants prone to confusion. The image experiment focused on five Bauhinia species. |
| [CISCS: Classification of inter-class similarity based medicinal plant species groups with machine learning](https://doi.org/10.1016/j.mex.2025.103652) | CISCS groups medicinal plants by visual similarity and combines colour, texture and shape features in a voting ensemble to examine difficult groups. |
| [FloraMediX: AI-enabled recognition and therapeutic profiling analysis of indian medicinal flora](https://doi.org/10.3389/fbinf.2026.1864201) | FloraMediX uses a Swin Transformer to classify plants and retrieves information by species. Top-1 accuracy was 93.70% on 20,880 test images across 75 Indian species. |
| [MediFlora-Net: Quantum-enhanced deep learning for precision medicinal plant identification](https://doi.org/10.1016/j.compbiolchem.2025.108674) | MediFlora-Net combines deep learning, quantum-inspired feature extraction and an ensemble classifier for plant recognition. The abstract points to an implementation. |
| [Deep learning-assisted leaf classification and literature-informed phytochemical hypothesis generation for multitarget bioactive compound discovery in Algerian Lamiaceae](https://doi.org/10.1016/j.compbiolchem.2026.109617) | A study of Algerian Lamiaceae pooled 19,145 leaf images from three sources, then used literature to prioritise reported constituents for further investigation. |
| [RESNET-50 with ontological visual features based medicinal plants classification](https://doi.org/10.1080/0954898x.2024.2447878) | The study encodes visible leaf traits as an ontology and combines a regression network with ResNet-50 on 15 medicinal leaf categories. |
| [An Efficient Mobile Application for Identification of Immunity Boosting Medicinal Plants using Shape Descriptor Algorithm](https://doi.org/10.1007/s11277-023-10476-3) | The mobile approach turns closed leaf outlines into shape descriptors. The paper reports 96% accuracy for 64 × 64 images. |
| [A Novel Computer Vision Model for Medicinal Plant Identification Using Log-Gabor Filters and Deep Learning Algorithms](https://doi.org/10.1155/2022/1189509) | OTAMNet adds Log-Gabor filtering to DenseNet201 transitions and reports results separately for the authors’ collection and four leaf benchmarks. |

## Korean abdominal measurements

| Source | What to check |
| --- | --- |
| [A Study on the Characteristics of Abdominal Coldness in Thermal Imaging](https://doi.org/10.5573/ieie.2022.59.7.78) | Korea Institute of Oriental Medicine researchers divided each abdominal thermal range into four equal intervals and compared areas and mean temperatures between an abdominal pain group and controls. The study reports a group difference in the area fraction of the lowest temperature interval. This measure is distinct from thermal edge magnitude. |
| [Dividing the abdomen into comparable measurement regions](https://patents.google.com/patent/KR102601951B1/en) · KR102601951B1 | The patent divides the abdomen into location-based regions to align examination measurements and stimulation sites. Family 88420112 · [KR20230149700A](https://patents.google.com/patent/KR20230149700A/ko) KR1020220120598A · [WO2023204596A1](https://patents.google.com/patent/WO2023204596A1/en) PCT/KR2023/005299 The Korean and PCT filings share a priority date. The PCT application was filed on 19 April 2023. International publication does not confer a grant. |
| [An infrared image measure for abdominal cold sensation](https://patents.google.com/patent/KR102734993B1/en) · KR102734993B1 | The device selects an infrared image region and compares its mean edge magnitude with a threshold. The specification relates the measure to cold and heat patterns in Korean medicine. Family 74126914 · [KR20210001271A](https://patents.google.com/patent/KR20210001271A/ko) KR1020190077122A The application title includes a device and method. The grant title names the device. Check the granted claims separately. |
| [Multi-site abdominal measurements for functional dyspepsia](https://patents.google.com/patent/KR102462825B1/en) · KR102462825B1 | This filing describes estimating pattern probabilities from tenderness features at several abdominal sites. Deep learning is one implementation in the specification. Family 81584781 · [KR20220056778A](https://patents.google.com/patent/KR20220056778A/ko) KR1020210039139A A separate abdominal device filed that day has a different Korean application number. Track the family IDs separately. No reusable weights were verified. |
| [Keun Ho Kim](https://kiom.re.kr/organizationEng/department/0553?d=D00071&mid=a20103020402) | A Korea Institute of Oriental Medicine researcher whose work spans voice and face analysis in Sasang research, time-of-day variation in tongue images, skin measurements and quantitative abdominal examination. |
| [Jihye Kim](https://kiom.re.kr/organizationEng/department/1462?d=D00071&mid=a20103020402) | Listed studies examine daily variation in tongue features and radial pulse waves, relevant to the timing of digital measurements. |

Checked on 28 December 2026. Weight identifiers come from repository listings. No images or weights were downloaded. Consult the relevant registers for current patent status.
