# 模型版本和数据出处 · Model releases and data provenance

2026-12-26 · [收录进度](../../wiki/Coverage.md)

## 模型核查 · Model checks

复查上轮 16 个模型线索，并向发布者的其他版本、配套项目和数据页追溯。按中英日韩等关键词检索 Hugging Face 的模型和数据目录，每种检索词查看按更新时间排列的前 100 条。TCM、Kampo、Sasang、漢方、中醫、한의、tongue、acupuncture、bencao 等词会出现同名或无关结果，按库名与资料类型合并后共 558 个检索命中，不作为收录数量。未下载或执行模型。

- 16 条中 8 条有足够资料记录到项目、权重版本或镜像说明。两个中药植物分类入口列出相同的 pytorch_model.bin 标识和 300 类配置。两页附带的其他代码与许可不同。以 [TCMP-300 项目说明](https://github.com/winycg/TCMP-300)定位[官方演示](https://huggingface.co/spaces/winycg/TCMPRecognition)。演示加载的文件名和哈希不同，未声称训练过程、权重或测试分数相同。
- 仲景 3 早期版与 V2 的两份分片均不同。[DataCite](https://api.datacite.org/dois/10.57967/hf/4751)将早期版本标为 5e6322c。CMLL 与 CMLM 的 13B 文件类型也不同。另一个[中文医疗对话项目](https://github.com/SupritYoung/Zhongjing)与 CMtMedQA 相关，是独立研究。LoRA 只看主要版本，不把训练过程中的检查点算成不同模型。
- 对 ShizhenGPT 7B 和 32B 的 VL 版本比对文件名与 Hugging Face 提供的 LFS SHA-256。第三方副本只保留核验记录。ViT 舌象模型三份权重标识不同。哈希核对限于仓库元数据，未对模型性能或临床效果作验证。
- 另 8 条因具体任务、训练来源或公开项目对应关系缺少依据，仍待核实。

Eight of the sixteen leads were documented as releases, links or mirrors. Eight remain unconfirmed. Matching file identifiers refer to the named files only. They do not establish identical code, licence terms or performance. GGUF conversions, mirrors and intermediate training checkpoints do not count as new model families.

### 公开来源 · Sources

- `hf-tcmp-plant-resnet` [winycg/TCMP_CLS_MODEL @ 645540e9](https://huggingface.co/winycg/TCMP_CLS_MODEL/tree/645540e930b37a6babd725a60d01d49a5c110a7d) · [winycg/TCM-resnet50d @ 9b2ff5bc](https://huggingface.co/winycg/TCM-resnet50d/tree/9b2ff5bc6f86fa625557bf6890e9cc8749e76948)
- `hf-cmll-zhongjing-13b-merged` [CMLL/ZhongjingGPT1_13B_merge @ a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c)
- `ds-tcmp-300` [论文](https://doi.org/10.1038/s41597-025-05522-7) · [代码](https://github.com/winycg/TCMP-300) · [数据 v2](https://doi.org/10.6084/m9.figshare.29432726.v2) · [数据 v1](https://doi.org/10.6084/m9.figshare.29432726.v1) · [文件目录](https://figshare.com/articles/dataset/TCMP-300/29432726) · [识别演示](https://huggingface.co/spaces/winycg/TCMPRecognition) · [相关模型](https://huggingface.co/winycg/TCMP_CLS_MODEL)
- `hf-zhongjing` [CMLM/ZhongjingGPT1_13B @ 305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91) · [CMLM/ZhongJing-2-1_8b @ 4174d275](https://huggingface.co/CMLM/ZhongJing-2-1_8b/tree/4174d2755677b5fb3f9339ba6a31cb31d8f4052e)
- `hf-cmll-zhongjing-3-v2` [CMLL/ZhongJing-3-1_5b_V2 @ fc631fd9](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2/tree/fc631fd976b195099905d86ff5707002bf4c1d9c) · [CMLL/ZhongJing-3-1_5b @ 5e6322c7](https://huggingface.co/CMLL/ZhongJing-3-1_5b/tree/5e6322c72fb85444f889d284631a2e30e114b512)
- `hf-cmll-zhongjing-2` [CMLL/ZhongJing-2-1_8b-merge @ e04f3c82](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge/tree/e04f3c823353953f7cd3225624dc8d4dba016fd5) · [CMLL/ZhongJing-2-1_8b-4bit @ bd470f93](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit/tree/bd470f933958954fcfb8fcc631fd6285171da8ec) · [CMLL/ZhongJing-2-0_5b1 @ 30c199d4](https://huggingface.co/CMLL/ZhongJing-2-0_5b1/tree/30c199d4897681c310ae85f94a25567e1a4e6dde) · [CMLL/ZhongJing-2-1_8b-GGUF @ dd034b05](https://huggingface.co/CMLL/ZhongJing-2-1_8b-GGUF/tree/dd034b056cdf8b146d09ee290677ef6679218bee) · [CMLL/ZhongJing-2-0_5b2 @ 5561d3ab](https://huggingface.co/CMLL/ZhongJing-2-0_5b2/tree/5561d3aba3e0acbbd829710c06a5f8b9f759b1dd)
- `hf-vit-384-tongue-features` [e1010101/vit-384-tongue-image @ ec543434](https://huggingface.co/e1010101/vit-384-tongue-image/tree/ec543434385f545b1a22fc89fbad8d4abbd1105a) · [e1010101/vit-384-tongue-image-segmented-augmented @ ce2bc43c](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented/tree/ce2bc43cd31e6c7bbe614ae730517ba655109d55) · [e1010101/vit-384-large-patch-tongue-image-segmented @ 3203aca9](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented/tree/3203aca91c6bc4ec3e43d1805896764868de3f94)
- `hf-shizhengpt` [FreedomIntelligence/ShizhenGPT-7B-LLM @ e6b41ad7](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM/tree/e6b41ad7a2badb3754ca1f86d6941de77c367847) · [FreedomIntelligence/ShizhenGPT-7B-VL @ f3a2f098](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541) · [FreedomIntelligence/ShizhenGPT-7B-Omni @ eba6bb64](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni/tree/eba6bb64df2712c856a4b905e4fa4835eb558e4d) · [FreedomIntelligence/ShizhenGPT-32B-LLM @ 770d8762](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM/tree/770d87629a28661e9416de28e94d6ff96479f954) · [FreedomIntelligence/ShizhenGPT-32B-VL @ c31c8dc0](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c)
- `zhongjing-cmtmedqa` [Suprit/Zhongjing-LLaMA-base @ 1b53d10b](https://huggingface.co/Suprit/Zhongjing-LLaMA-base/tree/1b53d10b830b864d88032ae467016f8a1d7ba239) · [Suprit/Zhongjing-LLaMA-lora @ 324816c7](https://huggingface.co/Suprit/Zhongjing-LLaMA-lora/tree/324816c72d8a0152a7cf608360dd19d07c3375d4) · [Suprit/Zhongjing-LLaMA-reward-v1 @ 8fa1e6e6](https://huggingface.co/Suprit/Zhongjing-LLaMA-reward-v1/tree/8fa1e6e6ff216b4336b8d3664cb8b6d5d2569df3)
- `tcm-qwen25-7b-sft` [模型](https://huggingface.co/Xxiao2023/TCM-Qwen2.5-7B-SFT-V1) · [GGUF](https://huggingface.co/mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF)
- `baize-tcm` [模型](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model) · [数据集](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) · [GGUF](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF)

### 重复权重与转换版 · Mirrors and conversions

- [shingjian/ShizhenGPT-7B-VL](https://huggingface.co/shingjian/ShizhenGPT-7B-VL/tree/7dc2bc1fb20b0dc9138a99b6b37fa6661ccc3e17) ↔ [FreedomIntelligence/ShizhenGPT-7B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541) · 4 matching weight files
- [zxcvbnmpf1010/ShizhenGPT-32B-VL](https://huggingface.co/zxcvbnmpf1010/ShizhenGPT-32B-VL/tree/e55e80b241de45eea287ab0b58767a1c7268b78d) ↔ [FreedomIntelligence/ShizhenGPT-32B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c) · 14 matching weight files
- [mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF](https://huggingface.co/mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF/tree/4785646bfffbe842142dd0dce722dff644375f69) · 12 GGUF files
- [mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF/tree/f8599a2bb09bca92e897ba878bb52b7fdfccfdd8) · 12 GGUF files

### 待核任务与来源 · Unconfirmed leads

- [zyc-zju/TCM-1.5B-GRPO](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO/tree/a8cae73b84f978b1779691edba9649ce321cc642) · 底座与 GRPO 设置可见，未找到中医任务说明
- [sijiasijia/TCM-rag-qwen2.5-7b](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b/tree/e939814d9f0cceda69c9650974f03ae381c2857f) · 仅确认 Qwen 增量权重，未确认配套检索资料
- [AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL/tree/19bc0ed0989f3ca16e44a865b1de08b45848cc07) · 仅有训练框架和底座信息
- [Sukaii1/Huangdineijing-Professor](https://huggingface.co/Sukaii1/Huangdineijing-Professor/tree/16016296695b0c6471008cbdd9a41c2736320d20) · 仅确认 GGUF 文件，需补训练资料来源
- [dan427/unet-tongue-segmentation](https://huggingface.co/dan427/unet-tongue-segmentation/tree/e52764aba92ef51b5b7ffc9653183c605e981533) · 列出三个分割模型文件，需补来源、标注含义及许可
- [Croaker3/Qwen3-4B-hwtcm-shennong](https://huggingface.co/Croaker3/Qwen3-4B-hwtcm-shennong/tree/fb4624cc1831a2a362dc43a8f2f8cda4018a49f8) · 未确认量化模型来源
- [WJing123/ShenNong-Q](https://huggingface.co/WJing123/ShenNong-Q/tree/079e17318e237472f294916507c75d7bef08e928) · 未确认训练任务与评测来源
- [zx-xf123/QiHuang](https://huggingface.co/zx-xf123/QiHuang/tree/b1ab54cd57bff25a434e49b630af7d1a27d31eb7) · 未确认同名项目归属

## 数据与资料 · Dataset and source checks

- TCM Index 发布者目录在核查时有一个总目录和六个专题。六份统计 CSV 和六份多语语料的文件标识均有区别。专题说明将简体、繁体、英文、日文、法文和西班牙文列为六种文本，注明其多语语料取自发布说明。专题报告中的 N 不当作独立的临床样本量。下列三个 DOI 均按 DataCite 核对到总目录，保留在总目录记录上。
- 白泽问答 V1、V2、V3 归在同一条。V2 开头的数量写成 10.578，正文明确为 10,578。中医药古籍主库注明商业许可，另十个分类页只列出样本。中药植物图像的另一个发布页标注 CC BY-NC-SA 4.0，与 Figshare 记录分开提示，未假设两个存档完全相同。
- 舌象图像按同一发布者的七个加工版本列示。数量来自数据卡，不加总图像版本，不假设患者级去重，也未从另一份模型说明推断标签的顺序。越南语预训练条目仅核到库名、文件清单、列名和划分。古籍及教材只列公开题录与说明，不转存底本。
- 两份 ZhongJing-OMNI 的四个公开文件标识相同，仍未发现完整题库。另查到 AcupunctureEval 的手动申请入口，但没有足够证据确定和 AcupunctureBench 的对应关系。标为私有存档的来源未纳入。

The six TCM Index topics have distinct tables and README-derived corpora. Their shared DOIs resolve to hub records. Seven tongue-image variants are grouped and their counts must not be summed. File identifiers below come from repository metadata. No training files, scans or private archives were redistributed.

### 总目录标识 · Hub records

- [10.57967/hf/12804](https://doi.org/10.57967/hf/12804) · [DataCite](https://api.datacite.org/dois/10.57967/hf/12804)
- [10.34740/kaggle/dsv/25032714](https://doi.org/10.34740/kaggle/dsv/25032714) · [DataCite](https://api.datacite.org/dois/10.34740/kaggle/dsv/25032714)
- [10.5281/zenodo.25631330](https://doi.org/10.5281/zenodo.25631330) · [DataCite](https://api.datacite.org/dois/10.5281/zenodo.25631330)

### 舌象版本 · Tongue image variants

| 版本 · Release | 训练 · Train | 验证 · Validation | 测试 · Test | 标签列 · Label column |
| --- | ---: | ---: | ---: | --- |
| [e1010101/tongue-images-384](https://huggingface.co/datasets/e1010101/tongue-images-384/tree/5fdf03fe4958f3027cc87abce34f0712ecdafc99) | 746 | 214 | 106 | 有 · Yes |
| [e1010101/tongue-images-384-segmented](https://huggingface.co/datasets/e1010101/tongue-images-384-segmented/tree/a2775d05c03ef313d1376c8085f1fb609ee9da4f) | 619 | 181 | 94 | 有 · Yes |
| [e1010101/tongue-images-384-segmented-augmented](https://huggingface.co/datasets/e1010101/tongue-images-384-segmented-augmented/tree/d57eef9beb140be84b91b20704d9c2f5bf6b1c54) | 5222 | 181 | 94 | 有 · Yes |
| [e1010101/tongue-images-384-augmented](https://huggingface.co/datasets/e1010101/tongue-images-384-augmented/tree/ba44fdcf3bb334a1e33d0ea247d334587e88988f) | 5222 | 214 | 106 | 有 · Yes |
| [e1010101/tongue-images-nosplit](https://huggingface.co/datasets/e1010101/tongue-images-nosplit/tree/8e5d8d488b36fd5d82107b82ebdc2cf2f25f6b06) | 1066 | — | — | 未列出 · Unlisted |
| [e1010101/tongue-images-nosplit-segmented](https://huggingface.co/datasets/e1010101/tongue-images-nosplit-segmented/tree/abb68841c2175574d276f665fe328444bc3f3e2d) | 894 | — | — | 未列出 · Unlisted |
| [e1010101/tongue-images-nosplit-cropped](https://huggingface.co/datasets/e1010101/tongue-images-nosplit-cropped/tree/2a8dc7121e77fda4cbd21cda46f7dab7a56e3db5) | 1054 | — | — | 未列出 · Unlisted |

### 数据副本 · Matching public files

- [Awwsomes/Baize-TCM-Corpus-for-Large-Language-Models-V3](https://huggingface.co/datasets/Awwsomes/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/a61b32657601e924e3d2d0eae483e89cc0337664) ↔ [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/ba442936494d1fc680e20f63940928089d7a5ce5) · V3 JSON files (2)
- [chen30w/ZhongJing-OMNI](https://huggingface.co/datasets/chen30w/ZhongJing-OMNI/tree/873206cf5695e489bf52d54a1858cdee46a89007) ↔ [CMLM/ZhongJing-OMNI](https://huggingface.co/datasets/CMLM/ZhongJing-OMNI/tree/532cdb4c26aedab99d4f64d32249c1df51e349c7) · Full public file listing, no benchmark payload found (4)
- [oo124/Chinese-Herbal-Medicine-Sentiment](https://huggingface.co/datasets/oo124/Chinese-Herbal-Medicine-Sentiment/tree/ed31cab5e93155e7e1455a96e99579e2c0b29736) ↔ [OpenModels/Chinese-Herbal-Medicine-Sentiment](https://huggingface.co/datasets/OpenModels/Chinese-Herbal-Medicine-Sentiment/tree/6b2b55d97dd3b99b917aa637da501357f7b8adc0) · Train and validation Parquet files (2)
- [ahmadyarkhan/tcm-materia-medica](https://huggingface.co/datasets/ahmadyarkhan/tcm-materia-medica/tree/1c263333e5c797bf747cb484b5bec807cca9c2fd) ↔ [wangekxy/tcm-materia-medica](https://huggingface.co/datasets/wangekxy/tcm-materia-medica/tree/f5c8e7eda7e6b463bb877993009e100ae67a06f0) · Only the materia medica sample, no full-text comparison (1)

### 来源与版本 · Dataset references

- `ds-zhongyi-ocr-ten-books` [SHPDRG/zhongyi-ancient-books-sample-10 @ bb0be8d8](https://huggingface.co/datasets/SHPDRG/zhongyi-ancient-books-sample-10/tree/bb0be8d84f9177653a8f81a71744713242f8afc0)
- `ds-zhongyi-books-md-21` [wobure/zhongyi-books @ 84d69d97](https://huggingface.co/datasets/wobure/zhongyi-books/tree/84d69d976aaace04456ce2cf820b49e0949b5fb2)
- `ds-vietnamese-tcm-cpt` [Maverfrick/Continued-Pretraining-Vietnamese-TCM @ 6462dc12](https://huggingface.co/datasets/Maverfrick/Continued-Pretraining-Vietnamese-TCM/tree/6462dc12867195463f92be4307875b7bb86e07ea)
- `ds-tcmindex-syn1-04` [TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc @ 8f966f12](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0004-deficiency-excess-mixed-syndrome-n1465-8784cc/tree/8f966f121c64bbcfbd9bf938f00448ed89cc4628)
- `ds-tcmindex-syn1-03` [TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f @ 2ae9df98](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0003-meridian-syndromes-herb-pairing-n1474-71cb4f/tree/2ae9df989506b39a700efc2f0fc0494a805f0247)
- `ds-tcmindex-herb1-01` [TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531 @ 9efe81d8](https://huggingface.co/datasets/TCMINDEX/tcm-index-herb1-0001-colon-tropism-cold-herbs-n1476-ef0531/tree/9efe81d806a17123e074c461f74bb8d2d7b13454)
- `ds-tcmindex-syn1-02` [TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c @ 0bbaf36b](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0002-external-heat-disease-lung-n1487-479c0c/tree/0bbaf36b469a949f2f9c411748ebc12453adea90)
- `ds-tcmindex-syn1-01` [TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849 @ 28082cbd](https://huggingface.co/datasets/TCMINDEX/tcm-index-syn1-0001-postpartum-disorders-spleen-involvemen-n1499-52b849/tree/28082cbda6d1a93a7d9dbd460f121cb717971c57)
- `ds-tcmindex-herb3-01` [TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e @ 0fffcccf](https://huggingface.co/datasets/TCMINDEX/tcm-paper-herb3-0001-tcm-herbs-affecting-cyp-n1500-138e0e/tree/0fffcccfc9c6f7ba075e530c8ec7dc4084fb3cb3)
- `ds-baize-corpus` [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3 @ ba442936](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/ba442936494d1fc680e20f63940928089d7a5ce5) · [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V2 @ 9c890704](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V2/tree/9c8907044fc4a62adaabd09357600ab436a2bfb0) · [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V1 @ 0d39468e](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V1/tree/0d39468e01a6f9077047d58b2f7cef97976afd43)
- `ds-zhongjing-omni` [CMLM/ZhongJing-OMNI @ 532cdb4c](https://huggingface.co/datasets/CMLM/ZhongJing-OMNI/tree/532cdb4c26aedab99d4f64d32249c1df51e349c7)
- `ds-openmodels-herbal-sentiment` [OpenModels/Chinese-Herbal-Medicine-Sentiment @ 6b2b55d9](https://huggingface.co/datasets/OpenModels/Chinese-Herbal-Medicine-Sentiment/tree/6b2b55d97dd3b99b917aa637da501357f7b8adc0)
- `classical-tcm-canon` [wangekxy/classical-tcm-canon @ b0d3f91b](https://huggingface.co/datasets/wangekxy/classical-tcm-canon/tree/b0d3f91b90554350363e1dd86fba30f0f5d8abfd) · [wangekxy/tcm-formulary @ e28ceef2](https://huggingface.co/datasets/wangekxy/tcm-formulary/tree/e28ceef2f735fe2f595045847faeddee75c84a2f) · [wangekxy/tcm-case-records @ 0ce57550](https://huggingface.co/datasets/wangekxy/tcm-case-records/tree/0ce57550be5ca500acc00e6f6347dc1b51aaac60) · [wangekxy/tcm-materia-medica @ f5c8e7ed](https://huggingface.co/datasets/wangekxy/tcm-materia-medica/tree/f5c8e7eda7e6b463bb877993009e100ae67a06f0) · [wangekxy/tcm-acupuncture-classics @ b62bd731](https://huggingface.co/datasets/wangekxy/tcm-acupuncture-classics/tree/b62bd731ce57a2754c57f297e8cc287168cbde54) · [wangekxy/tcm-collected-works @ 517f0cdd](https://huggingface.co/datasets/wangekxy/tcm-collected-works/tree/517f0cdd9790a164d40a0e48f6db1b2782223e7d) · [wangekxy/tcm-diagnostics @ 6632e4c7](https://huggingface.co/datasets/wangekxy/tcm-diagnostics/tree/6632e4c79b132b66382a74388fa7ca1b3748f26f) · [wangekxy/tcm-gynecology-pediatrics @ ab58974c](https://huggingface.co/datasets/wangekxy/tcm-gynecology-pediatrics/tree/ab58974c61d38818da61b1c3aa0a2a9889a9b004) · [wangekxy/tcm-reference-compendia @ ea4d15e0](https://huggingface.co/datasets/wangekxy/tcm-reference-compendia/tree/ea4d15e041172ec47a09a02a82fda08c4fbcbbb9) · [wangekxy/tcm-health-cultivation @ 5c203d4b](https://huggingface.co/datasets/wangekxy/tcm-health-cultivation/tree/5c203d4bf2dd851fec91e6c6dfe71997d15eb70c) · [wangekxy/tcm-external-surgical @ 08583884](https://huggingface.co/datasets/wangekxy/tcm-external-surgical/tree/085838848bd7b8e8c7860c9bbaa0dcd2ea76e17d)
- `ds-cmtmedqa` [Suprit/CMtMedQA @ 20ad72ce](https://huggingface.co/datasets/Suprit/CMtMedQA/tree/20ad72ce62bfa4ffb7a6f79740b6e42405fd195d)
- `ds-tcmp-300` [anzhulin/tcmp-300 @ 7613f038](https://huggingface.co/datasets/anzhulin/tcmp-300/tree/7613f038f48e3ecc84076913a2f3bcd52599b0f2)
- `hf-vit-384-tongue-features` [e1010101/vit-384-tongue-image @ ec543434](https://huggingface.co/e1010101/vit-384-tongue-image/tree/ec543434385f545b1a22fc89fbad8d4abbd1105a) · [e1010101/vit-384-tongue-image-segmented-augmented @ ce2bc43c](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented/tree/ce2bc43cd31e6c7bbe614ae730517ba655109d55) · [e1010101/vit-384-large-patch-tongue-image-segmented @ 3203aca9](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented/tree/3203aca91c6bc4ec3e43d1805896764868de3f94)
- `ds-tcmindex-hub` [TCMINDEX/Tcm-Index-Hub @ feaf1fc7](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub/tree/feaf1fc7731a56d5a3bc6b32d668727f0e47a7b9)
- `ds-e1010101-tongue-images` · 见上方版本表 · See split table above.

### 古籍同名记录 · Two samples of one title

[目录与题名说明](https://huggingface.co/datasets/SHPDRG/zhongyi-ancient-books-sample-10)列出 10 份样本、9 个不同书名。《白喉条辨》的来源编号为 03-06-207 和 784110，目录中的文件大小有别。分别保留两个编号，不推定底本年代或版本关系。

Ten samples represent nine distinct titles. The two Bai Hou Tiao Bian records have distinct source identifiers and file sizes. Their edition history has not been established.

## TCM 检索翻页与同名纠正 · Pagination and identity checks

上方首轮取每个词的前 100 条。随后继续沿 Hugging Face 的 next 链接，TCM 模型共 4 页 301 个，数据共 2 页 117 个。去重后连同其余关键词共命中 776 个模型或数据仓库。检索量包含其他领域碰巧使用 TCM 缩写的条目。该次分页到达返回列表末尾，不能推断已覆盖整个领域。另复核后续页 21 个候选的文件目录和公开说明，未运行代码或下载权重。

- 原 lingdan 条目同时列出两项研究。按 [Lingdan 论文题录](https://api.crossref.org/works/10.1093/jamia/ocae087)和[项目页](https://github.com/TCMAI-BJTU/LingdanLLM)恢复基础模型、处方推荐版及论文关系。项目给出的 Chat 入口在匿名读取时返回 401，未当作可下载版本。
- [TCMLLM-PR](https://www.sciencedirect.com/science/article/pii/S2589377725000072)另有[代码](https://github.com/2020MEAI/TCMLLM)和[项目说明](https://huggingface.co/TCMAI/TCMLLM)。按 [Crossref](https://api.crossref.org/works/10.1016/j.dcmed.2025.01.007)卷期采用 2024 年 12 月，DOI 内的数字不能替代发表日期。Hub 仅有说明文件，未列为独立权重。
- [TCMBench 项目页](https://github.com/ywjawmw/TCMBench)明确引用[解释评分资源](https://huggingface.co/WJing123/TCMBench_code)。其用途和完整评测题库不同。
- jasonXT 两个发布目录中的四个 PyTorch 分片有一份标识相同，另外三份和增量权重均有差异。GGUF 版按转换版处理。另有 TCMKB 同名仓库的两个分片标识相同，项目与中医任务的关联仍待补证。

The expanded search covered 301 model and 117 dataset results for the query TCM. Twenty-one further listings were checked individually. Search hits include unrelated acronyms. The TCMLLM-PR paper and Lingdan records now point to their respective projects. Scoring resources and third-party conversions do not count as benchmark or model releases of their own.

- `paper-tcmllm-pr-2024` [论文](https://doi.org/10.1016/j.dcmed.2025.01.007) · [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2589377725000072) · [代码](https://github.com/2020MEAI/TCMLLM) · [项目说明](https://huggingface.co/TCMAI/TCMLLM)
- `hf-jingfenglin-tcmquestion` [Jingfenglin/TCMquestion @ c6788cc2](https://huggingface.co/Jingfenglin/TCMquestion/tree/c6788cc26dbb372855a2ee0d91387944d2225e10)
- `lingdan` [论文](https://doi.org/10.1093/jamia/ocae087) · [代码](https://github.com/TCMAI-BJTU/LingdanLLM) · [模型](https://huggingface.co/TCMLLM/Lingdan-13B-Base) · [Lingdan-PR](https://huggingface.co/TCMLLM/Lingdan-13B-PR)
- `lingdan-jamia` [DOI](https://doi.org/10.1093/jamia/ocae087) · [代码](https://github.com/TCMAI-BJTU/LingdanLLM)
- `hf-lingdan` [TCMLLM/Lingdan-13B-Base @ eba50541](https://huggingface.co/TCMLLM/Lingdan-13B-Base/tree/eba505414b932dcac1c4060c4dd08fe14b7ca759) · [TCMLLM/Lingdan-13B-PR @ cc7e1c0f](https://huggingface.co/TCMLLM/Lingdan-13B-PR/tree/cc7e1c0fd159b5e143cd9f46c3b9fa34f12662fd)
- `ds-tcmbench` [数据集](https://github.com/ywjawmw/TCMBench) · [论文](https://arxiv.org/abs/2406.01126) · [评分模型](https://huggingface.co/WJing123/TCMBench_code)
- `hf-deepseek-r1-qwen-tcm-jasonxt` [jasonXT/DeepSeek-R1-Qwen-7B-TCM @ 46c81e80](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM/tree/46c81e80481ed4455ebdc7e1d7d01308d49fdebc) · [jasonXT/DeepSeek-R1-Qwen-7B-TCM-50 @ e9cf928c](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM-50/tree/e9cf928cbe4a0a745bfedc1c8f2d22a8624b11d0) · [mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF @ 8687ae42](https://huggingface.co/mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF/tree/8687ae422d6d394ff9c2a494855e6f9bec1bd415)
