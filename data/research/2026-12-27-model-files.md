# 中医大模型和训练数据怎么配对

[English](#english) · 2026-12-27 · [回到研究任务](../../README.md)

60 个入口按发布者排列，同一模型的不同精度和训练阶段分别列出。每行锁定一个文件目录。这里只核对发布说明、文件类型及版本，未下载权重或病历。

- **复现问诊**。先读 [MedChatZH 论文和引用](2026-12-27-medchatzh.md)。训练、验证与混合文件的样本有可能重合，不能直接相加。标 * 的两项虽显示 Apache-2.0，[项目说明](https://github.com/tyang816/MedChatZH)另注明限非商业研究，复用前请确认。
- **比较训练阶段**。SylvanL 的 ChatTCM 先从 Qwen2-7B-Instruct 继续预训练，随后在对应模型上学习指令。ZJUFanLab 的 TCMChat 是另一个项目。做对照时固定测试题、底座、对话模板和生成参数。
- **选择模型文件**。CMLM 的仲景 13B 和 1.8B 需要不同底座。白泽同一代的 16 位与 4 位版本可以配对比较。时珍的语音输入先看 7B-Omni，图文可对照 7B-VL 和 32B-VL。
- **核对标签**。[证候映射](https://doi.org/10.5281/zenodo.20588337)把 164 个高频标签与国标对照。它不随附原始 TCM-SD。论文中的疾病、人次和标签数应分开统计。

| 仓库与固定版本 | 文件类型 | 访问条件 | 平台许可标签 |
|---|---|---|---|
| [CMLL/ZhongjingGPT1_13B_merge · a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c) | 模型权重 | 需接受条款 | 未标明 |
| [CMLM/Dao1-30b-a3b · 931d8507](https://huggingface.co/CMLM/Dao1-30b-a3b/tree/931d85072cd42c9e002ff69eb5dc1a2adbe3dca3) | 模型权重 | 未设门禁 | 未标明 |
| [CMLM/ZhongJing-2-1_8b · 4174d275](https://huggingface.co/CMLM/ZhongJing-2-1_8b/tree/4174d2755677b5fb3f9339ba6a31cb31d8f4052e) | 需配底座的增量 | 未设门禁 | other |
| [CMLM/ZhongjingGPT1_13B · 305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91) | 需配底座的增量 | 需接受条款 | other |
| [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3 · ba442936](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/ba442936494d1fc680e20f63940928089d7a5ce5) | 数据 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model · 7520dc08](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model/tree/7520dc083543cc1eab851cfed61e70d0a89df03e) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit · 7ea983ed](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit/tree/7ea983ed794dcdd9d1af4f1a73b3043d166fd14c) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit · 40ac0af7](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit/tree/40ac0af787b47b1b626167632cc20e01e21f4bd4) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit · 38e38f6b](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit/tree/38e38f6b4fd9e38e09bffbc91b4129713d7b2532) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit · f37afea3](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit/tree/f37afea3e4961a286d706c1b77cab33da1b1c937) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit · 37b71b7a](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit/tree/37b71b7aa8ff309b148fccd8803028b7b3a435f8) | 模型权重 | 未设门禁 | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit · 7b15a268](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit/tree/7b15a2683f7a0eb2ae99b09c48c7db4e2d33a3db) | 模型权重 | 未设门禁 | apache-2.0 |
| [DYJG-research/TCM-RM-Qwen3-8B · a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/tree/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e) | 评分模型 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT · 718596f0](https://huggingface.co/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT/tree/718596f04350cc6c4c7735f8d62899a5a1649cb8) | 数据 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT · db4874ce](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT/tree/db4874ce4e322f47432fe322c558e516c5aad71e) | 数据 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/TCM-Text-Exams · fb0a6e45](https://huggingface.co/datasets/FreedomIntelligence/TCM-Text-Exams/tree/fb0a6e45f97cefa6e0d60b747e60a582c23d8927) | 数据 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/TCM-Vision-Benchmark · 86871c8f](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark/tree/86871c8fb48f0a678efe839cebe1936ed4dcf495) | 数据 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-32B-LLM · 770d8762](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM/tree/770d87629a28661e9416de28e94d6ff96479f954) | 模型权重 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-32B-VL · c31c8dc0](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c) | 模型权重 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-LLM · e6b41ad7](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM/tree/e6b41ad7a2badb3754ca1f86d6941de77c367847) | 模型权重 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-Omni · eba6bb64](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni/tree/eba6bb64df2712c856a4b905e4fa4835eb558e4d) | 模型权重 | 未设门禁 | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-VL · f3a2f098](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541) | 模型权重 | 未设门禁 | apache-2.0 |
| [mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF · f8599a2b](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF/tree/f8599a2bb09bca92e897ba878bb52b7fdfccfdd8) | GGUF | 未设门禁 | apache-2.0 |
| [mradermacher/MedChatZH-GGUF · bb7b8708](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96) | GGUF | 未设门禁 | apache-2.0 |
| [mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF · 4785646b](https://huggingface.co/mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF/tree/4785646bfffbe842142dd0dce722dff644375f69) | GGUF | 未设门禁 | apache-2.0 |
| [PneumaAI/DeepPulse-80B-Instruct-V0.1 · d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/tree/d042a278557ea3d84512cf39043c4defe4a42e39) | 模型权重 | 未设门禁 | apache-2.0 |
| [PneumaAI/DeepPulse-80B-Thinking-V0.1 · af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/tree/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce) | 模型权重 | 未设门禁 | apache-2.0 |
| [QLU-NLP/BianCang-Qwen2-7B · abf08a86](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B/tree/abf08a86ac938bc6936e86568dbff6dc66868bd3) | 模型权重 | 未设门禁 | 未标明 |
| [QLU-NLP/BianCang-Qwen2-7B-Instruct · 8dac5892](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct/tree/8dac58922a449ce100c8a40d907f5fc8f73836b4) | 模型权重 | 未设门禁 | 未标明 |
| [QLU-NLP/BianCang-Qwen2.5-14B · 2a815e1b](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B/tree/2a815e1b15d6dc6b3030e56750d75c632786541a) | 模型权重 | 未设门禁 | 未标明 |
| [QLU-NLP/BianCang-Qwen2.5-14B-Instruct · 78359910](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct/tree/78359910883acb5e87779cccf5c31bb9c63625f7) | 模型权重 | 未设门禁 | 未标明 |
| [QLU-NLP/BianCang-Qwen2.5-7B · 48819bd7](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B/tree/48819bd7671b6733cb6d3c44a141057cf96ed194) | 模型权重 | 未设门禁 | 未标明 |
| [QLU-NLP/BianCang-Qwen2.5-7B-Instruct · cd3e8614](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct/tree/cd3e86142ed04a6d2d40b262e8bf36c3c3b267bc) | 模型权重 | 未设门禁 | 未标明 |
| [Releer/Traditional_Chinese_Medicine_Agent · d7c8d36c](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent/tree/d7c8d36c0ee776baae9670aab94e4639b6b7d056) | 应用代码 | 未设门禁 | apache-2.0 |
| [scutcyr/BianQue-1.0 · ff60a237](https://huggingface.co/scutcyr/BianQue-1.0/tree/ff60a237bb50a8b4c7f8fb6f896957ea821bfbe4) | 模型权重 | 未设门禁 | apache-2.0 |
| [Suprit/CMtMedQA · 20ad72ce](https://huggingface.co/datasets/Suprit/CMtMedQA/tree/20ad72ce62bfa4ffb7a6f79740b6e42405fd195d) | 数据 | 未设门禁 | mit |
| [Suprit/Zhongjing-LLaMA-base · 1b53d10b](https://huggingface.co/Suprit/Zhongjing-LLaMA-base/tree/1b53d10b830b864d88032ae467016f8a1d7ba239) | 模型权重 | 未设门禁 | mit |
| [Suprit/Zhongjing-LLaMA-lora · 324816c7](https://huggingface.co/Suprit/Zhongjing-LLaMA-lora/tree/324816c72d8a0152a7cf608360dd19d07c3375d4) | 需配底座的增量 | 未设门禁 | mit |
| [Suprit/Zhongjing-LLaMA-reward-v1 · 8fa1e6e6](https://huggingface.co/Suprit/Zhongjing-LLaMA-reward-v1/tree/8fa1e6e6ff216b4336b8d3664cb8b6d5d2569df3) | 评分模型 | 未设门禁 | apache-2.0 |
| [SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain · fd01649d](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain/tree/fd01649d8e019ed2b002119e0fd74076c5f7b73d) | 数据 | 未设门禁 | apache-2.0 |
| [SylvanL/Traditional-Chinese-Medicine-Dataset-SFT · 412f3ff8](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT/tree/412f3ff8417bdf1d7d0e2157c4e5d2323a74b5e5) | 数据 | 未设门禁 | apache-2.0 |
| [SylvanL/ChatTCM-7B-Pretrain · a3257079](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain/tree/a3257079370fea7ac3c7743a1490b457411d6d71) | 模型权重 | 未设门禁 | apache-2.0 |
| [SylvanL/ChatTCM-7B-SFT · af1efcad](https://huggingface.co/SylvanL/ChatTCM-7B-SFT/tree/af1efcad5902405f98a062734ee9f1cf5b4ebebe) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-14B-Base · 15735d9e](https://huggingface.co/TCMLLM/Lingdan-14B-Base/tree/15735d9e71903ec5a977db12224b772451b07544) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-14B-SFT · d1321add](https://huggingface.co/TCMLLM/Lingdan-14B-SFT/tree/d1321addd38d235a129e555c2173a6fc8eb8ace2) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-4B-Base · 9c62a2e3](https://huggingface.co/TCMLLM/Lingdan-4B-Base/tree/9c62a2e3b0a31195e3f75618d229aadf243c67dd) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-4B-R1 · 01c4c7f8](https://huggingface.co/TCMLLM/Lingdan-4B-R1/tree/01c4c7f8f22fbbec8d9b70c579e6a5c3b419d9b2) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-4B-SFT · fbfcd0ee](https://huggingface.co/TCMLLM/Lingdan-4B-SFT/tree/fbfcd0ee1ef83c262248608610a95b441b67936b) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-8B-Base · 02bda921](https://huggingface.co/TCMLLM/Lingdan-8B-Base/tree/02bda921ab287337fc916914f8674da4cdf2ae33) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-8B-R1 · 6205581b](https://huggingface.co/TCMLLM/Lingdan-8B-R1/tree/6205581b9927310a07570fc22ddb43f170f42d65) | 模型权重 | 未设门禁 | apache-2.0 |
| [TCMLLM/Lingdan-8B-SFT · bf181305](https://huggingface.co/TCMLLM/Lingdan-8B-SFT/tree/bf181305de49f0e10f64e97a5bb69aa3947fc505) | 模型权重 | 未设门禁 | apache-2.0 |
| [tyang816/MedChatZH · c3ec8b78](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | 数据 | 未设门禁 | apache-2.0 * |
| [tyang816/MedChatZH · 7f285beb](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab) | 模型权重 | 未设门禁 | apache-2.0 * |
| [Xxiao2023/TCM-Qwen2.5-7B-SFT-V1 · 8b63896f](https://huggingface.co/Xxiao2023/TCM-Qwen2.5-7B-SFT-V1/tree/8b63896f4fca2fc03e5011230273019e63fb2ef7) | 模型权重 | 未设门禁 | apache-2.0 |
| [Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029 · 7c660c17](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029/tree/7c660c1793e1811a68bb2af4b121c442476af171) | 模型权重 | 未设门禁 | 未标明 |
| [zhangxinxin0428/TCMNSCLC · ac7d3cae](https://huggingface.co/datasets/zhangxinxin0428/TCMNSCLC/tree/ac7d3caebde3c3f4024f28c31b614ab9e9435380) | 数据 | 需接受条款 | apache-2.0 |
| [ZJUFanLab/TCMChat-dataset-600k · c65f284f](https://huggingface.co/datasets/ZJUFanLab/TCMChat-dataset-600k/tree/c65f284fc43d7de94ecc83e58dac0db281d73295) | 数据 | 未设门禁 | apache-2.0 |
| [ZJUFanLab/TCMChat-600k · fe48b065](https://huggingface.co/ZJUFanLab/TCMChat-600k/tree/fe48b0658edca575ffac004d7de18b9883a8d59d) | 模型权重 | 未设门禁 | apache-2.0 |
| [zsyjsld/Xinghe1.2-9B · e2efac2f](https://huggingface.co/zsyjsld/Xinghe1.2-9B/tree/e2efac2f264a344c4f57d45853d478f958ef702f) | 模型权重 | 未设门禁 | apache-2.0 |
| [zsyjsld/Xinghe1.2-9B-GGUF · 83ebe445](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF/tree/83ebe44589a4a849a039e57b453b87d02d379ffa) | GGUF | 未设门禁 | apache-2.0 |

未设门禁只表示核对时可查看文件目录。底座、数据、代码和权重各有使用条件，平台标签不能代替逐项核实。

## English

[Back to research tasks](../../README_EN.md) · Checked 27 December 2026

These 60 directories include variants from the same projects. Each link pins a revision. The review covers publisher documentation and file lists. No weights or medical records were downloaded.

- **Consultation research.** Start with [MedChatZH and its citations](2026-12-27-medchatzh.md#english). Training, validation and mixed files may overlap. Both starred listings say Apache-2.0. The [project notice](https://github.com/tyang816/MedChatZH) limits use to non-commercial research. Confirm terms before reuse.
- **Training stages.** SylvanL continued pretraining from Qwen2-7B-Instruct and then tuned ChatTCM on instructions. ZJUFanLab’s TCMChat is separate. Fix the questions, base, template and generation settings for comparisons.
- **Files.** The two CMLM Zhongjing updates require distinct bases. Compare 16-bit and 4-bit Baize within one generation. For ShizhenGPT speech check 7B-Omni. For vision compare 7B-VL and 32B-VL.
- **Labels.** This [alignment project](https://doi.org/10.5281/zenodo.20588337) maps 164 frequent labels to a national standard. Obtain TCM-SD separately. Count diseases, visits and labels separately.

| Repository at revision | Contents | Access | Licence label |
|---|---|---|---|
| [CMLL/ZhongjingGPT1_13B_merge · a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c) | Weights | Terms apply | Unspecified |
| [CMLM/Dao1-30b-a3b · 931d8507](https://huggingface.co/CMLM/Dao1-30b-a3b/tree/931d85072cd42c9e002ff69eb5dc1a2adbe3dca3) | Weights | Ungated | Unspecified |
| [CMLM/ZhongJing-2-1_8b · 4174d275](https://huggingface.co/CMLM/ZhongJing-2-1_8b/tree/4174d2755677b5fb3f9339ba6a31cb31d8f4052e) | Tuning updates | Ungated | other |
| [CMLM/ZhongjingGPT1_13B · 305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91) | Tuning updates | Terms apply | other |
| [DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3 · ba442936](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3/tree/ba442936494d1fc680e20f63940928089d7a5ce5) | Data | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model · 7520dc08](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model/tree/7520dc083543cc1eab851cfed61e70d0a89df03e) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit · 7ea983ed](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit/tree/7ea983ed794dcdd9d1af4f1a73b3043d166fd14c) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit · 40ac0af7](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit/tree/40ac0af787b47b1b626167632cc20e01e21f4bd4) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit · 38e38f6b](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit/tree/38e38f6b4fd9e38e09bffbc91b4129713d7b2532) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit · f37afea3](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit/tree/f37afea3e4961a286d706c1b77cab33da1b1c937) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit · 37b71b7a](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit/tree/37b71b7aa8ff309b148fccd8803028b7b3a435f8) | Weights | Ungated | apache-2.0 |
| [DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit · 7b15a268](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit/tree/7b15a2683f7a0eb2ae99b09c48c7db4e2d33a3db) | Weights | Ungated | apache-2.0 |
| [DYJG-research/TCM-RM-Qwen3-8B · a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/tree/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e) | Scorer | Ungated | apache-2.0 |
| [FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT · 718596f0](https://huggingface.co/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT/tree/718596f04350cc6c4c7735f8d62899a5a1649cb8) | Data | Ungated | apache-2.0 |
| [FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT · db4874ce](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT/tree/db4874ce4e322f47432fe322c558e516c5aad71e) | Data | Ungated | apache-2.0 |
| [FreedomIntelligence/TCM-Text-Exams · fb0a6e45](https://huggingface.co/datasets/FreedomIntelligence/TCM-Text-Exams/tree/fb0a6e45f97cefa6e0d60b747e60a582c23d8927) | Data | Ungated | apache-2.0 |
| [FreedomIntelligence/TCM-Vision-Benchmark · 86871c8f](https://huggingface.co/datasets/FreedomIntelligence/TCM-Vision-Benchmark/tree/86871c8fb48f0a678efe839cebe1936ed4dcf495) | Data | Ungated | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-32B-LLM · 770d8762](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM/tree/770d87629a28661e9416de28e94d6ff96479f954) | Weights | Ungated | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-32B-VL · c31c8dc0](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c) | Weights | Ungated | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-LLM · e6b41ad7](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM/tree/e6b41ad7a2badb3754ca1f86d6941de77c367847) | Weights | Ungated | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-Omni · eba6bb64](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni/tree/eba6bb64df2712c856a4b905e4fa4835eb558e4d) | Weights | Ungated | apache-2.0 |
| [FreedomIntelligence/ShizhenGPT-7B-VL · f3a2f098](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541) | Weights | Ungated | apache-2.0 |
| [mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF · f8599a2b](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF/tree/f8599a2bb09bca92e897ba878bb52b7fdfccfdd8) | GGUF | Ungated | apache-2.0 |
| [mradermacher/MedChatZH-GGUF · bb7b8708](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96) | GGUF | Ungated | apache-2.0 |
| [mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF · 4785646b](https://huggingface.co/mradermacher/TCM-Qwen2.5-7B-SFT-V1-GGUF/tree/4785646bfffbe842142dd0dce722dff644375f69) | GGUF | Ungated | apache-2.0 |
| [PneumaAI/DeepPulse-80B-Instruct-V0.1 · d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/tree/d042a278557ea3d84512cf39043c4defe4a42e39) | Weights | Ungated | apache-2.0 |
| [PneumaAI/DeepPulse-80B-Thinking-V0.1 · af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/tree/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce) | Weights | Ungated | apache-2.0 |
| [QLU-NLP/BianCang-Qwen2-7B · abf08a86](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B/tree/abf08a86ac938bc6936e86568dbff6dc66868bd3) | Weights | Ungated | Unspecified |
| [QLU-NLP/BianCang-Qwen2-7B-Instruct · 8dac5892](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct/tree/8dac58922a449ce100c8a40d907f5fc8f73836b4) | Weights | Ungated | Unspecified |
| [QLU-NLP/BianCang-Qwen2.5-14B · 2a815e1b](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B/tree/2a815e1b15d6dc6b3030e56750d75c632786541a) | Weights | Ungated | Unspecified |
| [QLU-NLP/BianCang-Qwen2.5-14B-Instruct · 78359910](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct/tree/78359910883acb5e87779cccf5c31bb9c63625f7) | Weights | Ungated | Unspecified |
| [QLU-NLP/BianCang-Qwen2.5-7B · 48819bd7](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B/tree/48819bd7671b6733cb6d3c44a141057cf96ed194) | Weights | Ungated | Unspecified |
| [QLU-NLP/BianCang-Qwen2.5-7B-Instruct · cd3e8614](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct/tree/cd3e86142ed04a6d2d40b262e8bf36c3c3b267bc) | Weights | Ungated | Unspecified |
| [Releer/Traditional_Chinese_Medicine_Agent · d7c8d36c](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent/tree/d7c8d36c0ee776baae9670aab94e4639b6b7d056) | App code | Ungated | apache-2.0 |
| [scutcyr/BianQue-1.0 · ff60a237](https://huggingface.co/scutcyr/BianQue-1.0/tree/ff60a237bb50a8b4c7f8fb6f896957ea821bfbe4) | Weights | Ungated | apache-2.0 |
| [Suprit/CMtMedQA · 20ad72ce](https://huggingface.co/datasets/Suprit/CMtMedQA/tree/20ad72ce62bfa4ffb7a6f79740b6e42405fd195d) | Data | Ungated | mit |
| [Suprit/Zhongjing-LLaMA-base · 1b53d10b](https://huggingface.co/Suprit/Zhongjing-LLaMA-base/tree/1b53d10b830b864d88032ae467016f8a1d7ba239) | Weights | Ungated | mit |
| [Suprit/Zhongjing-LLaMA-lora · 324816c7](https://huggingface.co/Suprit/Zhongjing-LLaMA-lora/tree/324816c72d8a0152a7cf608360dd19d07c3375d4) | Tuning updates | Ungated | mit |
| [Suprit/Zhongjing-LLaMA-reward-v1 · 8fa1e6e6](https://huggingface.co/Suprit/Zhongjing-LLaMA-reward-v1/tree/8fa1e6e6ff216b4336b8d3664cb8b6d5d2569df3) | Scorer | Ungated | apache-2.0 |
| [SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain · fd01649d](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain/tree/fd01649d8e019ed2b002119e0fd74076c5f7b73d) | Data | Ungated | apache-2.0 |
| [SylvanL/Traditional-Chinese-Medicine-Dataset-SFT · 412f3ff8](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT/tree/412f3ff8417bdf1d7d0e2157c4e5d2323a74b5e5) | Data | Ungated | apache-2.0 |
| [SylvanL/ChatTCM-7B-Pretrain · a3257079](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain/tree/a3257079370fea7ac3c7743a1490b457411d6d71) | Weights | Ungated | apache-2.0 |
| [SylvanL/ChatTCM-7B-SFT · af1efcad](https://huggingface.co/SylvanL/ChatTCM-7B-SFT/tree/af1efcad5902405f98a062734ee9f1cf5b4ebebe) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-14B-Base · 15735d9e](https://huggingface.co/TCMLLM/Lingdan-14B-Base/tree/15735d9e71903ec5a977db12224b772451b07544) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-14B-SFT · d1321add](https://huggingface.co/TCMLLM/Lingdan-14B-SFT/tree/d1321addd38d235a129e555c2173a6fc8eb8ace2) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-4B-Base · 9c62a2e3](https://huggingface.co/TCMLLM/Lingdan-4B-Base/tree/9c62a2e3b0a31195e3f75618d229aadf243c67dd) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-4B-R1 · 01c4c7f8](https://huggingface.co/TCMLLM/Lingdan-4B-R1/tree/01c4c7f8f22fbbec8d9b70c579e6a5c3b419d9b2) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-4B-SFT · fbfcd0ee](https://huggingface.co/TCMLLM/Lingdan-4B-SFT/tree/fbfcd0ee1ef83c262248608610a95b441b67936b) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-8B-Base · 02bda921](https://huggingface.co/TCMLLM/Lingdan-8B-Base/tree/02bda921ab287337fc916914f8674da4cdf2ae33) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-8B-R1 · 6205581b](https://huggingface.co/TCMLLM/Lingdan-8B-R1/tree/6205581b9927310a07570fc22ddb43f170f42d65) | Weights | Ungated | apache-2.0 |
| [TCMLLM/Lingdan-8B-SFT · bf181305](https://huggingface.co/TCMLLM/Lingdan-8B-SFT/tree/bf181305de49f0e10f64e97a5bb69aa3947fc505) | Weights | Ungated | apache-2.0 |
| [tyang816/MedChatZH · c3ec8b78](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769) | Data | Ungated | apache-2.0 * |
| [tyang816/MedChatZH · 7f285beb](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab) | Weights | Ungated | apache-2.0 * |
| [Xxiao2023/TCM-Qwen2.5-7B-SFT-V1 · 8b63896f](https://huggingface.co/Xxiao2023/TCM-Qwen2.5-7B-SFT-V1/tree/8b63896f4fca2fc03e5011230273019e63fb2ef7) | Weights | Ungated | apache-2.0 |
| [Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029 · 7c660c17](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029/tree/7c660c1793e1811a68bb2af4b121c442476af171) | Weights | Ungated | Unspecified |
| [zhangxinxin0428/TCMNSCLC · ac7d3cae](https://huggingface.co/datasets/zhangxinxin0428/TCMNSCLC/tree/ac7d3caebde3c3f4024f28c31b614ab9e9435380) | Data | Terms apply | apache-2.0 |
| [ZJUFanLab/TCMChat-dataset-600k · c65f284f](https://huggingface.co/datasets/ZJUFanLab/TCMChat-dataset-600k/tree/c65f284fc43d7de94ecc83e58dac0db281d73295) | Data | Ungated | apache-2.0 |
| [ZJUFanLab/TCMChat-600k · fe48b065](https://huggingface.co/ZJUFanLab/TCMChat-600k/tree/fe48b0658edca575ffac004d7de18b9883a8d59d) | Weights | Ungated | apache-2.0 |
| [zsyjsld/Xinghe1.2-9B · e2efac2f](https://huggingface.co/zsyjsld/Xinghe1.2-9B/tree/e2efac2f264a344c4f57d45853d478f958ef702f) | Weights | Ungated | apache-2.0 |
| [zsyjsld/Xinghe1.2-9B-GGUF · 83ebe445](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF/tree/83ebe44589a4a849a039e57b453b87d02d379ffa) | GGUF | Ungated | apache-2.0 |

Ungated describes visibility at the time of review. Verify base, corpus, code and weight terms separately.
