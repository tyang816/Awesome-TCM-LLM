# 中医 AI 项目怎样核对标准和数据版本

[English](#english) · [资料目录](../../wiki/Expert.md) · [主站资料检索](https://tcmlm.cn/materials/)

给舌照和脉搏数据统一标签时，先查术语，再查采集设备与存储格式。下面 7 组都由全国标准信息公共服务平台明确标为**修改采用**。左侧编号链接到采标依据，右侧指向相应的 ISO 版本。逐项映射仍要核对内容和范围。

| 要统一的内容 | 国内标准或指导性技术文件 | 采标版本 |
| --- | --- | --- |
| 知识图谱的节点和关系 | [GB/T 38324-2019](https://std.samr.gov.cn/gb/search/gbDetailed?id=996A838AC0078372E05397BE0A0AD949) | [ISO/TS 17938:2014](https://www.iso.org/standard/61071.html) |
| 数据集分类 | [GB/T 38327-2019](https://std.samr.gov.cn/gb/search/gbDetailed?id=996A838ABFF98372E05397BE0A0AD949) | [ISO/TS 22558:2019](https://www.iso.org/standard/73437.html) |
| 信息标准目录 | [GB/T 42410-2023](https://std.samr.gov.cn/gb/search/gbDetailed?id=F789206610A7B223E05397BE0A0AE533) | [ISO/TS 18790-1:2015](https://www.iso.org/standard/63381.html) |
| 中医临床术语层级 | [GB/T 46940-2025](https://std.samr.gov.cn/gb/search/gbDetailed?id=473EBB99D72A455EE06397BE0A0ABB9A) | [ISO 19465:2017](https://www.iso.org/standard/64962.html) |
| 舌象标注 | [GB/T 47335.1-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E64ADE7310E8554E06397BE0A0AB633) | [ISO 23961-1:2021](https://www.iso.org/standard/77468.html) |
| 中西医结合术语 | [GB/Z 112-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=48438D1A4CEA5363E06397BE0A0AD12F) | [ISO/TS 22990:2019](https://www.iso.org/standard/74298.html) |
| 脉象标注 | [GB/T 47335.2-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E64ADE7310D8554E06397BE0A0AB633) | [ISO 23961-2:2021](https://www.iso.org/standard/77470.html) |

## 同样是脉诊，读哪份标准？

| 记录的问题 | 核对入口 | 建议保留的字段 |
| --- | --- | --- |
| 医师标注了什么脉象 | [ISO 23961-2:2021](https://www.iso.org/standard/77470.html) | 原始表述、规范词、词表版本、标注人角色 |
| 传感器测的是什么 | [ISO 19614:2017](https://www.iso.org/standard/65479.html) | 信号来源、传感器类型、测量位置 |
| 如何记录脉搏波形 | [ISO 22894:2020](https://www.iso.org/standard/74088.html) | 文件格式、采样率、通道与单位 |
| 整机的性能范围 | [ISO 18615-1:2026](https://www.iso.org/standard/87212.html) | 设备和测试条件。该文件不评价诊断准确性 |

例如，[三类脉搏记录](https://doi.org/10.57760/sciencedb.09756)中沉脉有 1,980 条，占全部 2,758 条的约 72%。比较模型时，应同时查看各类别表现、测试集构成和同一位受试者的记录是否跨组。发布方标记为限制访问。没有证据表明数据按上表标准制作。

## 三种容易数错的资料

- **两条 DOI 指向一份数据。** [第一条登记](https://doi.org/10.21227/ge6y-rz90)和[第二条登记](https://doi.org/10.21227/bws0-nm98)指向同一 IEEE DataPort 页面。两条的作者、日期、题名和说明一致，按一位医师的 654 例失眠医案计。未比对原始文件。
- **方剂、药材记录和预测值的单位不同。** 同一课题分别发布了 [174 首方剂的组成表](https://doi.org/10.57760/sciencedb.25857)与[模型预测](https://doi.org/10.57760/sciencedb.25859)。两者标注 CC BY-NC 4.0。另一个 [Zenodo 版本](https://doi.org/10.5281/zenodo.18222225)按组成记录 1,249 行，标注 CC BY 4.0。跨库合并前请核对方名、药名与剂量单位。
- **代码与数据的许可分开查。** EviTCM 的[构建代码](https://doi.org/10.5281/zenodo.25008845)登记为 MIT，[图谱数据](https://doi.org/10.5281/zenodo.25009493)登记为 CC BY 4.0。Zenodo 显示两者封存至 2027 年 9 月 30 日。开放时间以发布页为准。

## English

Start by deciding what needs to align. The Chinese standards catalogue identifies all seven documents as **modified adoptions** of the editions linked below. Check the scope and wording of both documents before aligning fields.

| Research need | Chinese document | ISO edition |
| --- | --- | --- |
| Graph entities and relations | [GB/T 38324-2019](https://std.samr.gov.cn/gb/search/gbDetailed?id=996A838AC0078372E05397BE0A0AD949) | [ISO/TS 17938:2014](https://www.iso.org/standard/61071.html) |
| Dataset classification | [GB/T 38327-2019](https://std.samr.gov.cn/gb/search/gbDetailed?id=996A838ABFF98372E05397BE0A0AD949) | [ISO/TS 22558:2019](https://www.iso.org/standard/73437.html) |
| Informatics standards catalogues | [GB/T 42410-2023](https://std.samr.gov.cn/gb/search/gbDetailed?id=F789206610A7B223E05397BE0A0AE533) | [ISO/TS 18790-1:2015](https://www.iso.org/standard/63381.html) |
| TCM clinical term hierarchies | [GB/T 46940-2025](https://std.samr.gov.cn/gb/search/gbDetailed?id=473EBB99D72A455EE06397BE0A0ABB9A) | [ISO 19465:2017](https://www.iso.org/standard/64962.html) |
| Tongue annotation | [GB/T 47335.1-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E64ADE7310E8554E06397BE0A0AB633) | [ISO 23961-1:2021](https://www.iso.org/standard/77468.html) |
| Integrative clinical terms | [GB/Z 112-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=48438D1A4CEA5363E06397BE0A0AD12F) | [ISO/TS 22990:2019](https://www.iso.org/standard/74298.html) |
| Pulse annotation | [GB/T 47335.2-2026](https://std.samr.gov.cn/gb/search/gbDetailed?id=4E64ADE7310D8554E06397BE0A0AB633) | [ISO 23961-2:2021](https://www.iso.org/standard/77470.html) |

### Four questions about pulse data

Separate [vocabulary](https://www.iso.org/standard/77470.html), [force transducers](https://www.iso.org/standard/65479.html), [waveform encoding](https://www.iso.org/standard/74088.html) and [device performance](https://www.iso.org/standard/87212.html). Preserve the original label, vocabulary edition, measurement site, sensor, channels, units and sampling rate. The device standard does not assess diagnostic accuracy.

In the [three-pattern deposit](https://doi.org/10.57760/sciencedb.09756), one class accounts for 1,980 of 2,758 records, about 72%. Check per-class results, test composition and participant overlap between splits. Access is restricted. Conformance with the standards above has not been established.

### Three common counting mistakes

- The [first](https://doi.org/10.21227/ge6y-rz90) and [second](https://doi.org/10.21227/bws0-nm98) IEEE DataPort registrations point to the same landing page. Title, creators, issue date and descriptions match. Count the 654 insomnia cases once. Files were not compared.
- [Formula composition](https://doi.org/10.57760/sciencedb.25857) and [predictions](https://doi.org/10.57760/sciencedb.25859) are separate outputs for 174 formulas. Both list CC BY-NC 4.0. A [Zenodo deposit](https://doi.org/10.5281/zenodo.18222225) lists 1,249 ingredient entries under CC BY 4.0. Check names and units before merging.
- EviTCM lists MIT for [construction code](https://doi.org/10.5281/zenodo.25008845) and CC BY 4.0 for [graph data](https://doi.org/10.5281/zenodo.25009493). Both filesets were under embargo until a scheduled release on 30 September 2027 at the time of review. Check the records for current availability.

2026-12-27 · 仅核对公开资料、目录与版本说明。Reviewed public metadata and documentation only.
