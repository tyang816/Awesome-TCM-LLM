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
