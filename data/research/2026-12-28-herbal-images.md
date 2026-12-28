# 药用植物和饮片图像怎么选？

[English](#english) · [返回研究任务](../../README.md)

辨认物种、查药用部位、定位一堆饮片、测产地和分等级，各需要不同标签。以下按任务查出处，文件授权和论文许可分别核对。

**三个容易混淆的数字**

- 315 类有两组数量。[预印本](https://doi.org/10.21203/rs.3.rs-132203/v1)报告 31,460 张。[CHM-315](https://doi.org/10.6084/m9.figshare.32745123) 列出 126,000 张，尚未证实图像重合。
- 4,799 种包含 4,667 种植物。按登记总数算，每种约 64.7 张，发布页另列均值 87，口径待核。
- 104 个类别须按配置读取，输出位置 0 对应标签 [100_Dinh_huong](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/config.json).

## 先定任务，再选图像

| 资料与出处 | 要看什么 |
| --- | --- |
| [越南药用生物图像库 Viet Medi Species 2026](https://doi.org/10.57760/sciencedb.013q9) | 第 1 版列出 310,647 张图像、4,799 个物种。其中植物 4,667 种，另有真菌、色藻界和细菌。4,031 种有越南语名。 按总图数除以物种数，平均每种约 64.7 张。登记页另写 87 张，统计口径待查。做植物识别时应先筛选分类群。 登记标注 CC BY 4.0。图片需逐条复核上游授权。 |
| [HerbLens-VN 药用植物增量与未知类别评测](https://doi.org/10.5281/zenodo.25017102) | 研究者从越南图像库构建了 100、200、500 种三个层级，分别测试增加新类别和拒绝未知物种。最大层级末轮有 5,000 个已知类查询和 600 个未知类查询。 五组固定样例共用评测安排。原图、模型权重和缓存未随包分发，同一植株或观测是否跨组仍需核对。 代码为 MIT，适用的自制资料为 CC BY 4.0，上游另计。 |
| [HerbLens-VN 评分程序](https://github.com/Huy-Nakata/HerbLens-VN) · [定版](https://github.com/Huy-Nakata/HerbLens-VN/tree/6e68ba1de9e6a0a4ec07a968ab3e8476b8e11c43) | 程序可以用原有预测复算分数，也能核对与清单匹配的新提交。发布包把评分工具、评测清单和研究补充分开提供。 在 T500 S33 的十样本实验里，五组平均 AUOSCR 从 0.43461 增至 0.45874，未知类误接收率也由 6.33% 升至 7.60%。两个指标应一起读。 评分代码 MIT，数据另查。 |
| [越南药材图像分类 Duoclieu（104 个标签）](https://huggingface.co/Tunghoangtrung/Duoclieu) · [定版](https://huggingface.co/Tunghoangtrung/Duoclieu/tree/f1d1be60b9295023c7e50e99398c7d905c125c12) | 模型用视觉 Transformer 分类。配置列出 104 个标签，目录有一份 safetensors 权重。图像处理器将图片缩放至 224 × 224，再缩放像素值和归一化。未查到权重许可。 按 id2label 读取类别。序号 0 对应 100_Dinh_huong，数字前缀并非输出位置。未核实训练集、测试分数及授权。 未发现许可声明，复用前须向作者核实。 |
| [越南药用生物多语种图像库的论文](https://doi.org/10.1145/3774905.3795608) | 论文介绍 Viet Medi Species 2026，读者可从越南语名称追到分类记录和图像来源。 |
| [手机端识别药用植物，模型要多久更新一次](https://doi.org/10.3390/iot7030057) | 研究从越南图像库中选出每种至少 25 张照片的 2,719 种生物，比较定期更新分类器的方法。 |
| [新疆阿勒泰野生药用植物生态图像（2000—2025）](https://doi.org/10.57760/sciencedb.agriculture.0000b) | 资料来自多次野外调查，登记了 510 种植物的 6,198 张照片，记录不同光线、背景、姿态及物候。 少数类别只有一张或几张图。登记称已有训练、验证和测试划分，需取得文件后核对单株和采集地点是否独立。 登记为受限访问，另行申请文件和授权。 |
| [FewMedical-XJAU 新疆药用植物识别集](https://doi.org/10.3390/s25175499) | 论文介绍了新疆少见药用植物的细粒度识别数据，照片包含复杂背景和不同光照。作者以此测试 BDCC。 先读数据可用性声明。联系作者前可列出需要的原图、专家标注、划分文件及对应版本。 论文许可与数据授权需分开核实。 |
| [TCM-Vision-Benchmark-Augmented 独立登记](https://huggingface.co/datasets/huangyixin447/TCM-Vision-Benchmark-Augmented) · [定版](https://huggingface.co/datasets/huangyixin447/TCM-Vision-Benchmark-Augmented/tree/97d4dbedf2067a851ec0623b9c2297158f725058) | 这份用户发布的资料列出一个 data.zip 文件，说明页只标注 MIT，未解释如何生成增强图像。 不能根据仓库名推定与时珍评测集使用同一批图像。复用前应核对原图、划分和增强步骤。 资料页标注 MIT，上游图像权利待核。 |
| [香港浸会大学中草药化学图像数据库](https://library.hkbu.edu.hk/electronic/libdbs/pid/) | 香港浸会大学于 2015 年介绍该库。可以从植物或药材资料延伸到化合物，查看核磁、质谱和红外谱图等信息。 先用原植物名找植物，再核对药用部位和化合物。图书馆入口和校方介绍可访问，未核清逐条图谱数量。 公开浏览，图谱再利用条件另查。 |

## 代码、权重与资料入口

| 资料与出处 | 要看什么 |
| --- | --- |
| [中草药原植物形态图像集（18 类）](https://github.com/secanter/Plant-morphology-of-Chinese-herbal-medicine) · [定版](https://github.com/secanter/Plant-morphology-of-Chinese-herbal-medicine/tree/f128c059ea812b0a12c421a394febf0eb82c4d23) | 仓库把生长状态下的 18 类植物图像按类别整理，增强前有 2 个分卷，增强后有 12 个分卷。 增强图可能来自同一原图。先按原图或植株分组，再生成训练样本，单独保留未经增强的测试图。 未核实独立许可，复用前联系发布者。 |
| [原植物形态分类的六组代码](https://github.com/secanter/Classification-models-of-Chinese-herbal-medicine) · [定版](https://github.com/secanter/Classification-models-of-Chinese-herbal-medicine/tree/d351bb6f27dcbb3918ce891548703b05ff136bbd) | 项目分别列出 SVM、KNN、AlexNet、VGG16、ResNet 和 ViT 的压缩包，说明页链接到配套的 18 类图像。 核对的是项目清单。是否含训练后的参数、完整环境及一致的样本划分仍需核实。 未核实独立许可，复用前联系发布者。 |
| [百类中药材 YOLO 标注资料说明](https://github.com/popxoq/chinese-herb-dataset) · [定版](https://github.com/popxoq/chinese-herb-dataset/tree/96336b12aa0d3803ed58950b31e24ef8e7b89d63) | 发布者说明有 9,200 张图片，其中训练 8,000 张、验证 1,200 张。GitHub 目录只有说明文件，数据另置。 尚未核实外部文件可用性、标注质量或独立测试集。未收录外部存储提取信息。 未核实独立许可，复用前联系发布者。 |
| [五类中药材图像分类练习](https://github.com/tudoufanqiedigua/work_med) · [定版](https://github.com/tudoufanqiedigua/work_med/tree/c73433699c655d797ca8efae94f3786d49c13eb7) | 项目介绍的竞赛任务有五类，每类训练图 150 张、测试图 30 张，目录分别列出划分、训练、测试和界面程序。 按说明应有 750 张训练图和 150 张测试图。这个数量来自任务说明，文件内容和去重仍需核对。 未核实独立许可，复用前联系发布者。 |
| [用 PaddleX 和 ResNet-50 识别 163 类中药材](https://github.com/mengze666/Image-recognition-of-Chinese-herbal-medicine) · [定版](https://github.com/mengze666/Image-recognition-of-Chinese-herbal-medicine/tree/a1cd34754ab6e7441a4343e82daae3ae71b27c12) | 项目以 ResNet-50 做图片分类，配有 Flask 前端服务。说明称使用 256,767 张训练图片和 10,000 张测试图片。 复现时要分别核对分类标签、权重和预处理。作者的测试结果未在本站复跑。 仓库代码标注 Apache-2.0，训练图与权重另查。 |
| [淫羊藿饮片的目标检测脚本与模型配置](https://doi.org/10.57760/sciencedb.01eow) | YOLOv11n-WBE 用小波卷积提取不同尺度的特征，再融合多层信息，帮助定位较小的饮片目标。 登记题名指向实验脚本及配置。能否获得训练图片、训练完成的权重和标签文件，需要向提供方核实。 登记为受限访问，另行申请文件和授权。 |
| [用自动建模平台识别 315 类常用中药](https://doi.org/10.1016/j.imu.2021.100607) | 研究比较自动建模平台对药材照片的分类表现。Crossref 双向标注了 2020 年预印本与 2021 年期刊稿的关系。 |
| [多尺度网络怎样识别外形相近的中药](https://doi.org/10.3390/app15084271) | MSPyraNet 在 20 类中药的 4,485 张图像上提取多种尺度的特征，研究细微外形差别对分类的影响。 |
| [怎样为 DenseNet201 选择中药图像分类参数](https://doi.org/10.4108/airo.9563) | 研究用 ED-HLOA 搜索 DenseNet201 的参数组合，并与其他优化方法比较。 |
| [怎样在图像里找到 201 种中药饮片](https://doi.org/10.1097/st9.0000000000000096) | 研究在 RT-DETR 中加入特征传递模块，处理饮片在图像中大小不同的问题。作者报告 RT-DETR-FDN 的 mAP50–95 为 0.851。 |
| [用灰度共生矩阵提取药材纹理](https://doi.org/10.4028/www.scientific.net/amr.605-607.2240) | 研究将彩色药材图转换为灰度图，再用角二阶矩、惯性矩、熵和相关性描述纹理。 |
| [CHM-315](https://doi.org/10.6084/m9.figshare.32745123) | CHM-315 按类别均衡收集 315 类药材图像，每类 400 张，共 126,000 张。第 1 版列出 35 个文件，文件数和类别数须分开看。 |

## 形态、分级与产地

| 资料与出处 | 要看什么 |
| --- | --- |
| [小模型怎样区分藁本饮片](https://doi.org/10.3389/fphar.2026.1923842) | 研究把多个图像模型的分类经验教给更小的网络。学生模型含约 223 万个参数，研究报告的品种识别准确率为 99.73%。 |
| [在白芍饮片上找缺陷并测尺寸](https://doi.org/10.1002/fsn3.70947) | 研究以 YOLOv8 为参照，改动检测头和特征融合方式，既定位白芍表面的缺陷，也估计切片面积与长短径。 |
| [显微图像增强怎样保留药材组织结构](https://doi.org/10.3934/mbe.2023813) | 研究用模型重点关注的区域指导图像拼接，把显微特征放到新的背景中，比较两种检测器增强前后的表现。 |
| [中药资源普查怎样用图像识别](https://doi.org/10.19540/j.cnki.cjcmm.2017.0166) | 文章梳理了资源普查的多个尺度，从划定调查范围、估计种植面积，到识别单份药材样本。 |
| [牛肝菌分类怎样选择光谱图表示](https://doi.org/10.3389/fmicb.2022.1036527) | 研究用 8 种牛肝菌的 1,707 个样本比较多种光谱图表示，生成的 11,949 张图像来自同一批样本。 |
| [用近红外光谱辨别黄芪产地](https://doi.org/10.1016/j.saa.2025.126851) | 研究在五个地区的 588 份黄芪样本上测试双分支模型 Dual-TCNet，并与支持向量机、随机森林和一维卷积网络比较。 |
| [用高光谱成像判断艾绒存放时间](https://doi.org/10.1016/j.heliyon.2024.e37650) | 研究从高光谱数据中挑选信息量较大的波段，再用机器学习区分艾绒的存放时长。 |
| [黄芪种子外形和光谱各能区分什么](https://doi.org/10.3389/fpls.2022.1031849) | 研究把种子形态与光谱分别建模，比较机器视觉和高光谱成像区分不同植物种子的能力。 |
| [用颜色、纹理和光谱估计栀子中西红花苷 I 含量](https://doi.org/10.1002/pca.3490) | 研究以栀子果实中的西红花苷 I 为目标，比较仅用光谱与加入颜色、纹理特征后的含量预测效果。 |
| [甘草切面分区怎样影响产地识别](https://doi.org/10.1039/d3an02064a) | 研究先用 U-Net 把甘草样本图像划成三个区域，再比较各区高光谱信息对产地分类的贡献。 |
| [从颗粒高光谱图同时估计水分与粒径](https://doi.org/10.1016/j.saa.2022.122083) | 研究采集 132 份冠心宁片生产颗粒样本的高光谱图，用深度残差网络分析水分和粒径分布。 |
| [高光谱如何区分苍术混伪样并估计比例](https://doi.org/10.1016/j.saa.2024.125426) | 研究把是否掺杂和掺杂比例分成分类与回归两项任务，用高光谱和化学计量方法分别评估。 |
| [人参种子的外形与光谱怎样合用](https://doi.org/10.3389/fpls.2025.1743311) | 研究筛选种子形态指标和光谱波段，再把两类特征交给随机森林分类。 |
| [用高光谱区分葛根和葛藤](https://doi.org/10.19540/j.cnki.cjcmm.20230515.103) | 研究比较可见近红外与短波红外图像，检验部分波长能否保留区分同种植物根和茎的能力。 |
| [电子眼能否分辨川贝母真伪和规格](https://doi.org/10.19540/j.cnki.cjcmm.20200601.301) | 研究收集 80 批样本，把电子眼分类结果与传统经验鉴别和其他检测结果对照。 |
| [把浙贝母两种成分的预测结果画在图上](https://doi.org/10.3390/molecules22091402) | 研究用近红外高光谱数据分别估计贝母素甲、贝母素乙含量，并把模型预测映射到图像。 |
| [选哪些波长来区分麦冬产地](https://doi.org/10.1155/2017/6018769) | 研究比较十种波长选择方法，分析减少输入波段后麦冬产地识别的变化。 |
| [从药材描述中提取质地信息](https://doi.org/10.19540/j.cnki.cjcmm.20231220.301) | 研究整理描述药材质地的词语和分词规则，再把文本信息用于中药物料分类。 |
| [依据粉末物理性质给饮片分类](https://doi.org/10.19540/j.cnki.cjcmm.20210310.303) | 研究选择 55 种代表性药物，测量粉末的物理性质，用来比较饮片的物料特征。 |
| [在药房照片里定位一百种常见中药](https://doi.org/10.1155/2022/9220443) | 研究用药房采集的图像对照 Faster R-CNN、SSD 和 YOLOv5，考察一张图中药材的位置和类别。 |
| [用太赫兹光谱和神经网络区分三七产地](https://doi.org/10.1016/j.talanta.2024.125968) | 研究结合参照分析与太赫兹光谱，比较识别三七产地的方法。 |
| [在野外照片中辨认新疆药用植物](https://doi.org/10.3390/s25175499) | FewMedical-XJAU 保留不同背景、光照与角度的图像，作者提出 BDCC 方法，研究外观相近的药用植物如何区分。 |
| [类别不均衡时怎样检测人参等级](https://doi.org/10.1186/s12870-026-09946-0) | MP-CBA-YOLO 在 679 张高分辨率图像上区分四个等级。研究比较了分辨率、增强强度和模型结构。 |
| [用少量光谱波段辨认党参和枳壳相关样本](https://doi.org/10.3390/molecules31142444) | 研究以 31 个波段的灰度均值作为输入，在局部区域和整份样本两个层面检验模型。 |
| [无人机影像怎样定位高海拔独一味植株](https://doi.org/10.1186/s13007-023-01015-z) | 研究用 Mask R-CNN 在无人机图像中定位单株独一味，并比较两种残差网络作为特征提取器的表现。 |
| [复杂田间背景下的药菊检测](https://doi.org/10.3390/plants11070838) | 研究用轻量模型 MC-LCNN 从田间图像定位药菊，报告了指定显卡和图像尺寸下的速度。 |

## 平台版本与鉴定资料

| 资料与出处 | 要看什么 |
| --- | --- |
| [当归研究平台 ASAP 收录了什么](https://doi.org/10.1186/s12864-024-09971-z) | ASAP 把当归研究中分散的公开数据整理为可检索的基因功能资料。贵州中医药大学的报道记录了本科生及指导教师的分工。 |
| [当归资料更新到 ASAPv2 后多了哪些来源](https://doi.org/10.1186/s12864-025-12362-7) | 第二版汇集两套参考基因组、97 份转录组数据及既有研究中的代谢资料，扩充了当归研究的检索范围。 |
| [天麻资料平台 GelFAP 初版](https://doi.org/10.3389/fpls.2020.563237) | 研究整理 39 份天麻转录组资料，将分散的功能注释和基因关系放到同一平台。 |
| [天麻资料平台 GelFAP 第二版](https://doi.org/10.1186/s12864-023-09260-1) | 新版引入染色体级参考基因组和新增的转录组资料，更新天麻基因关系及功能注释。 |
| [霍山石斛资料平台 DhuFAP](https://doi.org/10.1186/s12864-024-10220-6) | 论文介绍霍山石斛功能资料库，收录由 69 份测序样本整理而来的基因表达关联及注释。 |
| [忍冬功能资料库 LjaFGD](https://doi.org/10.1111/jipb.13112) | LjaFGD 汇集忍冬的基因注释和表达资料，论文说明其中的关系信息来自 77 份测序样本。 |
| [LoniComp 怎样比较两种忍冬属植物](https://doi.org/10.1186/s12864-025-11507-y) | 平台并列整理忍冬和灰毡毛忍冬的参考资料，便于查同一类注释在两种植物中的对应记录。 |
| [前胡资料库 PeuDB 如何对应两个参考版本](https://doi.org/10.1186/s12864-026-13302-9) | PeuDB 同时收录前胡的两套参考组装和多个项目的表达资料，并提供跨版本编号对应信息。 |
| [药典所列基原植物的鉴定标记资料库](https://doi.org/10.19540/j.cnki.cjcmm.20240827.102) | 文章按药典基原植物整理鉴定标记，报告了 203 个标记的汇编结果。 |
| [天麻商品规格和鉴别术语怎样变化](https://doi.org/10.19540/j.cnki.cjcmm.20200329.102) | 文章回顾天麻商品规格、传统性状描述和鉴别术语的历史变化，讨论从野生来源到栽培后的差异。 |
| [从实物与档案查清宫茯苓的来源和加工](https://doi.org/10.19540/j.cnki.cjcmm.20230215.101) | 研究结合清宫遗存实物和文献，核对茯苓的性状、来源及加工记录。 |
| [五种蒿属药材的显微特征对照](https://doi.org/10.1002/jemt.24098) | 研究用光学和扫描电子显微图像比较五种蒿属药材，记录可用于区分它们的微观特征。 |
| [从颜色判断药材品质有哪些依据](https://doi.org/10.19540/j.cnki.cjcmm.20200726.102) | 文章梳理中药辨状论质中的颜色描述，讨论色泽和品质评价间的关系。 |

## 教师与学生项目

| 资料与出处 | 要看什么 |
| --- | --- |
| [杨教童](https://yaoxue.gzy.edu.cn/info/1458/3700.htm) | 在中国农业大学取得博士学位，后到贵州中医药大学工作。学院报道他与肖巧巧共同指导本科生吴思兰完成当归平台研究。 |
| [肖巧巧](https://yaoxue.gzy.edu.cn/info/1458/3695.htm) · [项目](https://yaoxue.gzy.edu.cn/info/1407/2753.htm) | 学院 2024 年报道明确列出肖巧巧和杨教童共同指导本科生吴思兰。吴思兰在首版 ASAP 论文中为第一作者，在第二版中为第二作者。 |
| [徐宝军](https://bnbu.edu.cn/info/1506/17348.htm) | 2005 年在韩国忠南国立大学获博士学位，后在美国北达科他州立大学和普渡大学从事博士后研究。2009 年入校，2022 年晋升讲座教授。 |
| [朱褔荣](https://research.hkbu.edu.hk/sc/1-1-1-scheme/projects) | 两人的山药切片研究已有 DOI。Crossref 于 2026 年 9 月登记，印刷卷期标为 2027 年 3 月。 |
| [钱子刚](https://dym.ynucm.edu.cn/info/1011/1049.htm) · [项目](https://dym.ynucm.edu.cn/info/1013/1167.htm) | 实验室 2021 年的介绍说，他从 1999 年开始指导硕士生，已培养 20 余名硕士，当时在读 8 名。人数按公告年份理解。 |
| [朱华](https://www.gxtcmu.edu.cn/yjsy/dsdw1/sssds/1056zyxss/content_45370) · [项目](https://www.gxtcmu.edu.cn/zyyxt/xwzx/content_78979) | 实验室公告明确写到朱华指导研究生陈德栋撰写项目申报指南。校方 2019 年简介另列此前培养博士生 16 名，未给出这名学生的学位或去向。 |

## 四诊设备补遗

| 资料与出处 | 要看什么 |
| --- | --- |
| [用高光谱与结构光记录舌面](https://patents.google.com/patent/CN224206817U/en) | 装置把高光谱和结构光两种采集方式放在同一套设备中，可分别记录光谱特征和表面形态。 · CN224206817U · 同族 99657898 |
| [用漫反射照明采集静态和动态舌象](https://patents.google.com/patent/CN114903436A/zh) | 装置使用球形内壁、LED 和漫反射涂层控制照明，兼顾静态照片与连续拍摄。 · CN114903436A · 同族 82765261 |
| [手环怎样合并心电、光电和压力信号](https://patents.google.com/patent/CN117297564A/zh) | 申请提出用可穿戴设备采集心电、光电和压力脉搏信号，便于对照不同通道记录的脉动。 · CN117297564A · 同族 89249704 |
| [远程诊脉机械手如何改变按压角度和力度](https://patents.google.com/patent/CN115781686A/zh) | 申请提出在机械手指端设置压力传感器，通过手指弯曲和横向移动改变按压角度、力度与位置。 · CN115781686A · 同族 85426747 |
| [舌象和头面部信息怎样一起采集](https://patents.google.com/patent/CN200994769Y/zh) | 这份早期实用新型把舌象与头面部的望诊信息放入同一采集装置，发明人列为许家佗、张志枫。 · CN200994769Y · 同族 38993182 |
| [舌诊辅助系统如何管理图像与检查记录](https://patents.google.com/patent/CN115965607A/zh) | 申请描述将受检者信息、舌像记录及辅助分析放在同一系统中，支持历史记录查询。 · CN115965607A · 同族 87354630 |

2026 年 12 月 28 日核对。未分发原图、模型和专利原件。法律状态另查登记簿。

# English

[All research tasks](../../README_EN.md)

Species, plant part, bounding box, provenance and grade each require different labels. Check file permissions separately from article rights.

**Three checks before comparing results**

- Two sources describe 315 classes. [The preprint](https://doi.org/10.21203/rs.3.rs-132203/v1) reports 31,460 images. [CHM-315](https://doi.org/10.6084/m9.figshare.32745123) lists 126,000. Overlap is unverified.
- The 4,799 species include 4,667 plants. The totals imply 64.7 images per species, while the record reports 87. The denominator requires clarification.
- Use the 104-class configuration. Output index 0 maps to [100_Dinh_huong](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/config.json).

## Start with the task

| Record and source | What to check |
| --- | --- |
| [Viet Medi Species 2026](https://doi.org/10.57760/sciencedb.013q9) | Version 1 lists 310,647 images covering 4,799 species. These include 4,667 plants plus fungi, chromists and bacteria. Vietnamese names are recorded for 4,031 species. The totals imply about 64.7 images per species. The listed average of 87 needs clarification. Filter by kingdom before building a plant-only subset. The record lists CC BY 4.0. Check upstream image terms individually. |
| [HerbLens-VN](https://doi.org/10.5281/zenodo.25017102) | Three nested tiers of 100, 200 and 500 species test incremental learning and rejection of unknown plants. The largest endpoint has 5,000 known and 600 unknown queries. Five fixed support episodes use predefined cohorts. Photos, weights and feature caches are excluded. Independence by plant or observation remains unverified. MIT for code and CC BY 4.0 for eligible original project material. Upstream rights remain separate. |
| [HerbLens-VN score evaluator](https://github.com/Huy-Nakata/HerbLens-VN) · [Revision](https://github.com/Huy-Nakata/HerbLens-VN/tree/6e68ba1de9e6a0a4ec07a968ab3e8476b8e11c43) | The evaluator replays supplied predictions and scores submissions aligned to the manifest. Tools, benchmark material and research supplements are packaged separately. At T500 S33 with ten shots, mean AUOSCR across five episodes rose from 0.43461 to 0.45874 while UFAR rose from 6.33% to 7.60%. Read these measures together. MIT for scoring code. Separate data terms apply. |
| [Duoclieu ViT classifier with 104 labels](https://huggingface.co/Tunghoangtrung/Duoclieu) · [Revision](https://huggingface.co/Tunghoangtrung/Duoclieu/tree/f1d1be60b9295023c7e50e99398c7d905c125c12) | This vision transformer lists 104 labels and one safetensors weight file. Its processor resizes images to 224 × 224 and applies rescaling and normalisation. Weight licensing is unverified. Use id2label. Index 0 maps to 100_Dinh_huong, so the numeric prefix does not give the output position. Training data, performance and licensing are unverified. No licence was found in the repository metadata. Confirm terms with the author. |
| [Viet Medi Species 2026: A Web-Accessible Multilingual Dataset for Vietnamese Medicinal Biodiversity](https://doi.org/10.1145/3774905.3795608) | The paper introduces Viet Medi Species 2026, linking Vietnamese names to taxonomic and image records. |
| [Resource-Efficient Continual Learning for Medicinal Plant Identification: A Periodic Retraining Approach for Edge-Deployed Agricultural IoT Applications](https://doi.org/10.3390/iot7030057) | The study compares periodic retraining on 2,719 species with at least 25 images each from Viet Medi Species 2026. |
| [Altay wild medicinal plant photographs, 2000–2025](https://doi.org/10.57760/sciencedb.agriculture.0000b) | The record describes 6,198 field images of 510 species across lighting conditions, backgrounds, viewpoints and seasons. Some classes have only one or a few observations. The deposit describes predefined splits. Independence by plant and location requires file-level review. Restricted deposit. Request files and reuse terms from the provider. |
| [FewMedical-XJAU](https://doi.org/10.3390/s25175499) | Field photographs of uncommon medicinal plants in Xinjiang support fine-grained recognition with BDCC under varied conditions. Read the data availability statement first. An application can specify original images, expert labels, partitions and edition. Request separate terms for the image collection. |
| [TCM-Vision-Benchmark-Augmented](https://huggingface.co/datasets/huangyixin447/TCM-Vision-Benchmark-Augmented) · [Revision](https://huggingface.co/datasets/huangyixin447/TCM-Vision-Benchmark-Augmented/tree/97d4dbedf2067a851ec0623b9c2297158f725058) | The user deposit lists one data.zip archive. Its card states MIT and gives no augmentation protocol. A similar name does not establish shared images with the Shizhen benchmark. Check original images, partitions and transformations. The card states MIT. Upstream image rights remain unverified. |
| [HKBU Phytochemical Images Database](https://library.hkbu.edu.hk/electronic/libdbs/pid/) | HKBU introduced the database in 2015. It connects plant and medicinal material records with compounds and spectra including NMR, MS and IR. Start with the botanical name and plant part before checking a compound. The library entry and institutional description were verified. Spectrum counts remain unverified. Check reuse terms separately for each spectrum. |

## Code, weights and access

| Record and source | What to check |
| --- | --- |
| [Plant Morphology of Chinese Herbal Medicine](https://github.com/secanter/Plant-morphology-of-Chinese-herbal-medicine) · [Revision](https://github.com/secanter/Plant-morphology-of-Chinese-herbal-medicine/tree/f128c059ea812b0a12c421a394febf0eb82c4d23) | The collection covers 18 classes in natural growth settings, with two archive parts before augmentation and twelve afterwards. Group originals by image or plant before augmentation. Reserve unmodified test images to avoid overlap. No separate reuse licence verified. Contact the publisher before reuse. |
| [Six classifiers for Chinese herbal plant morphology](https://github.com/secanter/Classification-models-of-Chinese-herbal-medicine) · [Revision](https://github.com/secanter/Classification-models-of-Chinese-herbal-medicine/tree/d351bb6f27dcbb3918ce891548703b05ff136bbd) | Six archives cover SVM, KNN, AlexNet, VGG16, ResNet and ViT. The README points to a companion 18-class dataset. The listing was checked. Availability of trained parameters, a full environment and matching data partitions remains unverified. No separate reuse licence verified. Contact the publisher before reuse. |
| [One hundred herbal categories with YOLO annotations](https://github.com/popxoq/chinese-herb-dataset) · [Revision](https://github.com/popxoq/chinese-herb-dataset/tree/96336b12aa0d3803ed58950b31e24ef8e7b89d63) | The README describes 9,200 images, split into 8,000 for training and 1,200 for validation. The GitHub tree contains only the README. External file availability, annotation quality and a separate test set remain unverified. No separate reuse licence verified. Contact the publisher before reuse. |
| [Five-class Chinese herbal image exercise](https://github.com/tudoufanqiedigua/work_med) · [Revision](https://github.com/tudoufanqiedigua/work_med/tree/c73433699c655d797ca8efae94f3786d49c13eb7) | The exercise describes five classes with 150 training and 30 test pictures each. Separate scripts cover partitioning, training, testing and the interface. The specification implies 750 training and 150 test images. These are expected counts pending a file and duplicate audit. No separate reuse licence verified. Contact the publisher before reuse. |
| [PaddleX and ResNet-50 classifier for 163 herbs](https://github.com/mengze666/Image-recognition-of-Chinese-herbal-medicine) · [Revision](https://github.com/mengze666/Image-recognition-of-Chinese-herbal-medicine/tree/a1cd34754ab6e7441a4343e82daae3ae71b27c12) | A Flask application serves a ResNet-50 classifier. The project reports 256,767 training and 10,000 test images. Check label order, weights and preprocessing separately. Reported scores have not been independently reproduced. The repository lists Apache-2.0 for code. Confirm data and weight licences separately. |
| [Epimedium detection scripts and model configuration](https://doi.org/10.57760/sciencedb.01eow) | YOLOv11n-WBE combines wavelet convolution, a bidirectional feature pyramid and channel attention to localise small targets. The record describes scripts and configuration. Training images, labels and trained weights have not been verified. Restricted deposit. Request files and reuse terms from the provider. |
| [An easy method for identifying 315 categories of commonly-used Chinese herbal medicines based on automated image recognition using AutoML platforms](https://doi.org/10.1016/j.imu.2021.100607) | The study compares automated modelling platforms on herbal images. Crossref links the 2020 preprint to the 2021 journal article in both directions. |
| [A Multi-Scale Feature Extraction Algorithm for Chinese Herbal Medicine Image Classification](https://doi.org/10.3390/app15084271) | MSPyraNet extracts features at several scales from 4,485 images of 20 medicinal materials to study subtle visual differences. |
| [An adaptive traditional Chinese herbal medicine image recognition model via ED-HLOA-optimized DenseNet201](https://doi.org/10.4108/airo.9563) | The paper compares ED-HLOA with other methods for selecting settings for a DenseNet201 herbal image classifier. |
| [Study on image detection and target recognition based on traditional Chinese medicine](https://doi.org/10.1097/st9.0000000000000096) | RT-DETR-FDN propagates features across scales for 201 types of herbal slices. The authors report mAP50–95 of 0.851. |
| [Image Texture Feature Extraction & Recognition of Chinese Herbal Medicine Based on Gray Level Co-Occurrence Matrix](https://doi.org/10.4028/www.scientific.net/amr.605-607.2240) | The method converts colour images to greyscale and describes texture using angular second moment, inertia, entropy and correlation. |
| [CHM-315](https://doi.org/10.6084/m9.figshare.32745123) | CHM-315 reports 400 images for each of 315 classes, or 126,000 images. Version 1 lists 35 files. A file can contain multiple classes. |

## Morphology, grading and provenance

| Record and source | What to check |
| --- | --- |
| [Knowledge distillation-based rapid identification of Ligustici Rhizoma et Radix decoction piece varieties](https://doi.org/10.3389/fphar.2026.1923842) | A compact network learned from larger image classifiers. The authors report 99.73% accuracy for a student with 2.23 million parameters. |
| [An Efficient Lightweight Object Detection Algorithm for Defect Identification in <i>Paeoniae Radix Alba</i> With Rapid Area and Diameter Estimation Using OpenCV](https://doi.org/10.1002/fsn3.70947) | The study adapts a detector to locate defects on white peony slices and estimates area and diameters. YOLOv8 provides the baseline. |
| [Boosting microscopic object detection via feature activation map guided poisson blending](https://doi.org/10.3934/mbe.2023813) | A feature activation map guides Poisson blending of microscopic structures into new backgrounds. Two detectors were compared before and after augmentation. |
| [Application of image recognition technology in census of national traditional Chinese medicine resources](https://doi.org/10.19540/j.cnki.cjcmm.2017.0166) | The paper follows image analysis from survey planning and estimation of cultivation area to identification of individual specimens. |
| [Application of spectral image processing with different dimensions combined with large-screen visualization in the identification of boletes species](https://doi.org/10.3389/fmicb.2022.1036527) | The authors compared spectral representations of 1,707 specimens from eight bolete species. The 11,949 images include transformations of those specimens. |
| [A dual-branch CNN-encoder model for rapid geographic traceability of Astragalus using near-infrared spectroscopy](https://doi.org/10.1016/j.saa.2025.126851) | Dual-TCNet used near-infrared spectra from 588 Astragalus samples across five regions. Baselines included SVM, random forest and a 1D CNN. |
| [Rapid identification of moxa wool storage period based on hyperspectral imaging technology and machine learning](https://doi.org/10.1016/j.heliyon.2024.e37650) | The authors selected informative spectral bands and compared machine learning approaches to distinguish moxa wool storage periods. |
| [Hyperspectral imaging with machine learning for non-destructive classification of Astragalus membranaceus var. mongholicus , Astragalus membranaceus , and similar seeds](https://doi.org/10.3389/fpls.2022.1031849) | Separate models for seed morphology and spectra compare machine vision and hyperspectral imaging in seed discrimination. |
| [Rapid Determination of Crocin-I in Gardenia Fruits (Gardenia jasminoides Ellis) by Combining Spectral and Image Data Through Hyperspectral Imaging](https://doi.org/10.1002/pca.3490) | The study predicts crocin I in gardenia fruit using spectra alone and in combination with colour and texture. |
| [Improving the geographical origin classification of Radix glycyrrhizae (licorice) through hyperspectral imaging assisted by U-Net fine structure recognition](https://doi.org/10.1039/d3an02064a) | A U-Net divides licorice images into three regions. The authors compare how spectra from each region support origin classification. |
| [Deep residual network enabled smart hyperspectral image analysis and its application to monitoring moisture, size distribution and contents of four bioactive compounds of granules in the fluid-bed granulation process of Guanxinning tablets](https://doi.org/10.1016/j.saa.2022.122083) | A residual network analyses hyperspectral images of 132 granule samples from Guanxinning tablet manufacture for moisture and particle size distribution. |
| [Rapid qualitative and quantitative detection for adulteration of Atractylodis Rhizoma using hyperspectral imaging combined with chemometric methods](https://doi.org/10.1016/j.saa.2024.125426) | The study treats detection of adulteration and estimation of its proportion in Atractylodis Rhizoma as classification and regression tasks. |
| [ORBMO-RF: a non-destructive classification method for ginseng seeds based on multimodal fusion and improved red-billed blue magpie optimization algorithm](https://doi.org/10.3389/fpls.2025.1743311) | The study selects morphological variables and spectral bands and combines them in a random forest classifier for ginseng seeds. |
| [Hyperspectral imaging technology distinguishes between Puerariae Lobatae Radix and Puerariae Lobatae Caulis](https://doi.org/10.19540/j.cnki.cjcmm.20230515.103) | The authors compared visible and near-infrared imaging with shortwave infrared imaging to distinguish kudzu roots from stems. |
| [A rapid identification of authenticity and specifications of Chinese medicine Fritillariae Cirrhosae Bulbus based on E-eye technology](https://doi.org/10.19540/j.cnki.cjcmm.20200601.301) | An electronic eye was evaluated on 80 batches of Fritillariae Cirrhosae Bulbus against expert and instrumental assessments. |
| [Determination and Visualization of Peimine and Peiminine Content in Fritillaria thunbergii Bulbi Treated by Sulfur Fumigation Using Hyperspectral Imaging with Chemometrics](https://doi.org/10.3390/molecules22091402) | Near-infrared hyperspectral models estimate peimine and peiminine separately and map their predicted distribution across images. |
| [Sensitive Wavelengths Selection in Identification of Ophiopogon japonicus Based on Near-Infrared Hyperspectral Imaging Technology](https://doi.org/10.1155/2017/6018769) | Ten wavelength selection methods are compared for discriminating the geographic origin of Ophiopogon japonicus. |
| [Intelligent material classification of traditional Chinese medicine based on semantic analysis](https://doi.org/10.19540/j.cnki.cjcmm.20231220.301) | The authors build a vocabulary and segmentation rules for texture descriptions and use them to classify medicinal materials. |
| [Material classification of decoction pieces based on physical properties of powder](https://doi.org/10.19540/j.cnki.cjcmm.20210310.303) | Measurements of powders prepared from 55 representative medicines support classification of material properties. |
| [Traditional Chinese Medicine Recognition Based on Target Detection](https://doi.org/10.1155/2022/9220443) | Pharmacy images of 100 medicines were used to compare Faster R-CNN, SSD and YOLOv5 on detection and classification. |
| [Identification of Panax notoginseng origin using terahertz precision spectroscopy and neural network algorithm](https://doi.org/10.1016/j.talanta.2024.125968) | The study uses reference analyses and terahertz spectra to compare approaches to identifying the origin of Panax notoginseng. |
| [FewMedical-XJAU: A Challenging Benchmark for Fine-Grained Medicinal Plant Classification](https://doi.org/10.3390/s25175499) | FewMedical-XJAU covers medicinal plants in varied light, backgrounds and viewpoints. The paper introduces BDCC for fine-grained recognition. |
| [MP-CBA-YOLO: a morphology-preserving class-balanced object detection method for small-sample imbalanced ginseng grade detection](https://doi.org/10.1186/s12870-026-09946-0) | MP-CBA-YOLO addresses four ginseng grades in 679 high-resolution images. The paper varies resolution, augmentation and architecture. |
| [Interpretable Spectral Evidence Learning from Vis/NIR Imaging for Non-Destructive Authentication of Herbal Medicines](https://doi.org/10.3390/molecules31142444) | The authors evaluate 31-band mean grey values at region and sample level for Codonopsis Radix and Aurantii Fructus. |
| [Identifying and mapping individual medicinal plant Lamiophlomis rotata at high elevations by using unmanned aerial vehicles and deep learning](https://doi.org/10.1186/s13007-023-01015-z) | Mask R-CNN identifies individual Lamiophlomis rotata plants in UAV imagery. The study compares two residual backbones. |
| [Medicinal Chrysanthemum Detection under Complex Environments Using the MC-LCNN Model](https://doi.org/10.3390/plants11070838) | MC-LCNN locates medicinal chrysanthemums under field conditions. The paper reports speed for a specified GPU and image resolution. |

## Database versions and identification records

| Record and source | What to check |
| --- | --- |
| [ASAP: a platform for gene functional analysis in Angelica sinensis](https://doi.org/10.1186/s12864-024-09971-z) | ASAP consolidates public records for functional research on Angelica sinensis. A university report credits the undergraduate lead author and her two project advisers. |
| [ASAPv2: an improved platform for exploring gene function in Angelica sinensis](https://doi.org/10.1186/s12864-025-12362-7) | ASAPv2 integrates two reference genomes, 97 transcriptome datasets and metabolomic records from prior work on Angelica sinensis. |
| [GelFAP: Gene Functional Analysis Platform for Gastrodia elata ](https://doi.org/10.3389/fpls.2020.563237) | The first GelFAP paper describes 39 transcriptome records and a shared catalogue of functional annotations for Gastrodia elata. |
| [GelFAP v2.0: an improved platform for Gene functional analysis in Gastrodia elata](https://doi.org/10.1186/s12864-023-09260-1) | GelFAP v2.0 incorporates a chromosome-level reference genome and additional transcriptome records for Gastrodia elata. |
| [DhuFAP: a platform for gene functional analysis in Dendrobium huoshanense](https://doi.org/10.1186/s12864-024-10220-6) | DhuFAP documents functional annotations and expression relationships for Dendrobium huoshanense drawn from 69 RNA sequencing samples. |
| [LjaFGD: Lonicera japonica functional genomics database](https://doi.org/10.1111/jipb.13112) | LjaFGD collects records for Lonicera japonica. The study describes expression relationships based on 77 sequencing samples. |
| [LoniComp: a platform for gene function comparison and analysis between Lonicera japonica and Lonicera macranthoides](https://doi.org/10.1186/s12864-025-11507-y) | LoniComp places Lonicera japonica and Lonicera macranthoides side by side for comparison of annotations. |
| [PeuDB: a comprehensive genomic and transcriptomic platform for gene function analysis in Peucedanum praeruptorum](https://doi.org/10.1186/s12864-026-13302-9) | PeuDB links two reference assemblies of Peucedanum praeruptorum to expression records from multiple projects and provides identifier mappings. |
| [Establishment of a standard DSS library for identification of original plants of medicinal materials in Chinese Pharmacopoeia](https://doi.org/10.19540/j.cnki.cjcmm.20240827.102) | The paper compiles 203 identification markers for source plants listed in the Chinese Pharmacopoeia. |
| [Evolution of commercial specification and experimental identification terms of Gastrodiae Rhizoma](https://doi.org/10.19540/j.cnki.cjcmm.20200329.102) | The authors trace changes in commercial grades and descriptive terms for Gastrodia as cultivation expanded. |
| [Characteristics, origin, and processing of Poria in Qing Dynasty Palace:evidence of both historical relics and documents](https://doi.org/10.19540/j.cnki.cjcmm.20230215.101) | The study examines surviving specimens alongside documents on the appearance, origin and processing of Poria at the Qing court. |
| [Microscopic characterization of five Artemisia crude herbs using light microscopy, scanning electron microscopy, and microscopic quantitative analysis](https://doi.org/10.1002/jemt.24098) | Light and scanning electron microscopy document distinguishing features of five Artemisia materials. |
| [Biological research of color and quality evaluation in "quality discrimination by character" of Chinese medicine](https://doi.org/10.19540/j.cnki.cjcmm.20200726.102) | The article reviews how traditional visual assessment relates colour descriptions to quality evaluation. |

## Faculty and student projects

| Record and source | What to check |
| --- | --- |
| [Jiaotong Yang](https://yaoxue.gzy.edu.cn/info/1458/3700.htm) | Yang received a doctorate from China Agricultural University and joined Guizhou University of Traditional Chinese Medicine. The school credits Yang and Qiaoqiao Xiao as advisers to Silan Wu on ASAP. |
| [Qiaoqiao Xiao](https://yaoxue.gzy.edu.cn/info/1458/3695.htm) · [Project](https://yaoxue.gzy.edu.cn/info/1407/2753.htm) | A 2024 school report names Xiao and Jiaotong Yang as advisers to undergraduate Silan Wu. Wu is first author on ASAP and second on ASAPv2. |
| [Baojun Xu](https://bnbu.edu.cn/info/1506/17348.htm) | Xu completed a doctorate at Chungnam National University in 2005, followed by postdoctoral work at North Dakota State and Purdue. He joined the university in 2009 and became chair professor in 2022. |
| [Furong Zhu](https://research.hkbu.edu.hk/sc/1-1-1-scheme/projects) | Their study of yam slices has a DOI registered in September 2026. Crossref assigns it to the March 2027 print issue. |
| [Zigang Qian](https://dym.ynucm.edu.cn/info/1011/1049.htm) · [Project](https://dym.ynucm.edu.cn/info/1013/1167.htm) | The lab’s 2021 profile dates master’s supervision to 1999 and reports over 20 graduates and eight students then enrolled. These counts refer to 2021. |
| [Hua Zhu](https://www.gxtcmu.edu.cn/yjsy/dsdw1/sssds/1056zyxss/content_45370) · [Project](https://www.gxtcmu.edu.cn/zyyxt/xwzx/content_78979) | The lab credits graduate student Dedong Chen with preparing a project guide under Zhu’s direction. A 2019 profile mentions 16 doctoral trainees. It does not establish Chen’s degree or destination. |

## Related diagnostic instruments

| Record and source | What to check |
| --- | --- |
| [Hyperspectral and structured light capture for tongue imaging](https://patents.google.com/patent/CN224206817U/en) | This utility model combines hyperspectral and structured-light acquisition to capture spectral and surface information. · CN224206817U · Family 99657898 |
| [Diffuse lighting for still and moving tongue images](https://patents.google.com/patent/CN114903436A/zh) | A spherical interior, LEDs and diffuse coating provide controlled lighting for still images and video. · CN114903436A · Family 82765261 |
| [A wristband combining electrical, optical and pressure pulse signals](https://patents.google.com/patent/CN117297564A/zh) | The filing describes a wearable that brings ECG, optical and pressure pulse signals together. · CN117297564A · Family 89249704 |
| [Remote pulse sensing with an articulated arm](https://patents.google.com/patent/CN115781686A/zh) | The proposed arm uses fingertip pressure sensors, joint movement and lateral positioning to vary angle, force and contact location. · CN115781686A · Family 85426747 |
| [Collecting tongue and facial images in one instrument](https://patents.google.com/patent/CN200994769Y/zh) | An early utility model for combined tongue and head or facial imaging lists Jiatuo Xu and Zhifeng Zhang as inventors. · CN200994769Y · Family 38993182 |
| [Managing images and examination records in a tongue analysis system](https://patents.google.com/patent/CN115965607A/zh) | The application describes storing participant information alongside tongue images and analysis records for later retrieval. · CN115965607A · Family 87354630 |

Checked on 28 December 2026. No source photographs, weights or patent documents are redistributed. Check legal status with the issuing office.
