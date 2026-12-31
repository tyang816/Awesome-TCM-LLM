# Traditional Chinese Medicine & AI · Awesome TCM LLM

[中文](README.md) · English ｜ [TCMLM](https://tcmlm.cn/en/) · [Browse guides](https://tcmlm.cn/en/topics/#guides) · [Start here](wiki/Getting-Started_EN.md) · [Search](https://tcmlm.cn/catalog/?lang=en) · [Quick lookup](wiki/QuickFind.md) · [Contribute](CONTRIBUTING.md) · [Updates](data/research/)

**6,320 entries** · Updated 2026-12-31 · [Browse all](wiki/Home.md) · [JSON index](data/catalog.json) · [Coverage and gaps](wiki/Coverage.md)

| Task | GitHub collections | Website |
| --- | --- | --- |
| **Research** | [Papers and tools 2861](wiki/Papers_EN.md) · [Surveys 368](wiki/Surveys.md) · [With code 83](wiki/QuickFind.md#catalog-topic-2) | [Browse](https://tcmlm.cn/papers/?lang=en) |
| **Check studies** | [Registrations and papers](wiki/ClinicalStudies_EN.md) | [Compare samples and dates](https://tcmlm.cn/en/topics/study-registrations/) |
| **Datasets** | [All datasets 758](wiki/Datasets_EN.md) · [Versions and access 758](wiki/QuickFind.md#catalog-topic-3) | [Browse](https://tcmlm.cn/datasets/?lang=en) |
| **Models** | [Models and products 194](wiki/Models.md) · [TCM checkpoints 98](wiki/QuickFind.md#catalog-topic-1) | [Browse](https://tcmlm.cn/models/?lang=en) |
| **Evaluation** | [Benchmarks](wiki/Benchmarks.md#catalog-topic-1) · [Evaluation papers](wiki/Benchmarks.md#catalog-topic-2) | [Browse](https://tcmlm.cn/benchmarks/?lang=en) |
| **People** | [By region and institution 762](wiki/People.md) · [Experts and standards](wiki/Expert.md) | [Browse](https://tcmlm.cn/people/?lang=en) |
| **Learn** | [Courses 211](wiki/Courses_EN.md) · [Getting started](wiki/Getting-Started_EN.md) | [Browse](https://tcmlm.cn/materials/?lang=en) |
| **Updates** | [Patents 699](wiki/Patents_EN.md) · [News 161](wiki/News.md) · [Corrections 16](wiki/QuickFind.md#catalog-topic-4) | [Patents](https://tcmlm.cn/patents/) · [News](https://tcmlm.cn/news/) |

**Topics** · [Agents 49](wiki/Topics.md#catalog-topic-1) · [Tongue imaging 309](wiki/Topics.md#catalog-topic-2) · [Pulse signals 94](wiki/Topics.md#catalog-topic-3) · [Acupuncture 309](wiki/Topics.md#catalog-topic-4) · [Safety 103](wiki/Topics.md#catalog-topic-5)

Check citations and primary links here. [TCMLM](https://tcmlm.cn/en/) adds bilingual guides, links papers to models and compares dataset versions. The two collections update separately. Some details require sign-in.

## Start with a research task

### How did MedChatZH learn to handle TCM consultations?

**[MedChatZH: A tuning LLM for traditional Chinese medicine consultations](https://doi.org/10.1016/j.compbiomed.2024.108290)**

Yang Tan et al. · *Computers in Biology and Medicine* · 2024 · 172, 108290

The team continued pretraining Baichuan-7B on Chinese medicine books and then fine-tuned it on medical instructions. The paper reports better results than several Chinese dialogue models on a real-world medical dialogue dataset.

[Read the paper and file guide](https://tcmlm.cn/en/topics/medchatzh/) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/38503097/) · [BibTeX](data/citations/medchatzh.bib) · [RIS](data/citations/medchatzh.ris) · [Code](https://github.com/tyang816/MedChatZH) · [Dialogue data](https://huggingface.co/datasets/tyang816/MedChatZH) · [Weights](https://huggingface.co/tyang816/MedChatZH) · [Replication guide](data/research/2026-12-27-medchatzh.md#english) · [Citing papers](data/research/2026-12-27-medchatzh.md#find-citing-papers-by-topic) · [Model record (sign-in)](https://tcmlm.cn/items/medchatzh/)

The project limits use to non-commercial research. Hugging Face lists Apache-2.0. Check with the authors before reuse.

### More research tasks

Open a group for papers, code and experimental materials. [TCMLM guides](https://tcmlm.cn/en/topics/#guides) explain the methods, release differences and requirements for replication.

<details>
<summary>Consultations and models · 3 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#models)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Run a text model | [BianCang](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct) | [Paper](https://doi.org/10.1109/jbhi.2025.3612415) · [Code](https://github.com/QLU-NLP/BianCang) |
| Compare training stages | [Lingdan-V2](https://huggingface.co/TCMLLM/Lingdan-8B-R1) | [Paper](https://arxiv.org/abs/2610.14705) · [Code](https://github.com/TCMAI-BJTU/Lingdan-V2) |
| Match models to training data | [ChatTCM](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain) · [Baize corpus](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) | [60 repository revisions and file types](data/research/2026-12-27-model-files.md#english) · [Check before downloading](data/research/2026-12-28-model-versions.md#english) |

</details>

<details>
<summary>Clinical text, signals and patterns · 9 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#clinical)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Study images and signals | [ShizhenGPT](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni) | [Paper](https://aclanthology.org/2026.findings-emnlp.2037/) · [Code](https://github.com/FreedomIntelligence/ShizhenGPT) · [Data](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) |
| Choose tongue images | [TCM-Tongue](https://doi.org/10.5061/dryad.1c59zw48r) · [DMT](https://github.com/yjy-97/DMT/blob/main/README.md) | [13 datasets and labels](data/research/2026-12-27-tongue.md#english) · [Comparing tongue, pulse and voice](data/research/2026-12-27-diagnostic-signals.md#english) |
| Compare TCM AI studies | [Segmentation](https://journal.sitp.ac.cn/hwyhmb/hwyhmbcn/article/abstract/20070118?st=article_issue) · [SinoMedminer](https://github.com/Tianyi-TCM/SinoMedMiner/tree/88e19c95a575251af61df6e0ea4a0150aa2d2dd6) | [Seven questions on images, records and formulas](data/research/2026-12-28-tongue-mining.md#english) |
| Find evidence in notes | [Tag terms](https://huggingface.co/Monor/hwtcmner) · [Retrieve passages](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3) | [Compare releases and terms](data/research/2026-12-28-clinical-text.md#english) |
| Replicate respiratory syndrome classification | [LEAF](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1990580/full) · [Scripts and features](https://zenodo.org/records/22994254) | [From 54,152 records to 3,253](data/research/2026-12-27-leaf-replication.md) |
| Understand pattern grouping | [Six-step primer](https://doi.org/10.1016/j.phymed.2022.154392) · [Lantern](https://cse.hkust.edu.hk/~lzhang/tcm/resource.html) | [From checklists to trees and scoring](data/research/2026-12-28-syndrome-patterns.md#english) |
| Trace tongue images, pulse and palpation data | [Colour report](https://www.iso.org/standard/70523.html) · [Pulse and ECG](https://pubmed.ncbi.nlm.nih.gov/40800731/) | [Devices, data, mentors and papers](data/research/2026-12-28-diagnostic-evidence.md#english) |
| Interpret TCM signal studies | [Who made the 96 recordings?](data/research/2026-12-29-four-examinations.md) | [From collection to evaluation](https://tcmlm.cn/en/topics/four-examinations/) · [RIS](data/citations/four-examinations.ris) · [BibTeX](data/citations/four-examinations.bib) |
| Check samples and metrics | [How many images underlie 5,120 questions?](data/research/2026-12-29-evaluation-units.md) | [Reading the numbers](https://tcmlm.cn/en/topics/evaluation-units/) · [Checking sources](data/research/2026-12-29-source-checks.md) · [RIS](data/citations/evaluation-units.ris) · [BibTeX](data/citations/evaluation-units.bib) |

</details>

<details>
<summary>Evaluation and teaching · 5 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#evaluate)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Evaluate multimodal QA | TCM-Ladder | [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/file/cbdd26a4490f5a8dad0d732508714029-Paper-Datasets_and_Benchmarks_Track.pdf) · [Code](https://github.com/orangeshushu/TCM-Ladder) · [Data](https://huggingface.co/datasets/timzzyus/TCM-Ladder) · [Scores](https://tcmladder.com) |
| Evaluate clinical interviews | [KampoBench](https://github.com/medicalcloud/kampobench) · [Kampo OSCE](https://doi.org/10.1186/s12909-022-03264-3) | [Scripts, rubrics and access](data/research/2026-12-28-clinical-exams.md#english) · [Interpret scores](data/research/2026-12-28-clinical-training.md#english) |
| Evaluate AI patient interviews | [Virtual patient](https://doi.org/10.13048/jkm.24013) · [Scoring](https://doi.org/10.13048/jkm.24067) | [Exams and scoring](data/research/2026-12-28-clinical-teaching.md#english) · [Simulation and feedback](data/research/2026-12-28-simulation.md#english) |
| Assess TCM AI from exam questions to clinical skills | [CTCMB](https://github.com/TrustedGPT/CTCMB/tree/a191fd0c8496a8785b16514837b510e004931bce) · [LingLan code](https://github.com/TCMAI-BJTU/LingLan/tree/ab76a50018de65d2b9de44b3292105e80cf2a2e0) | [Six-station OSCE](https://jwc.ahtcm.edu.cn/info/1161/5641.htm) · [Choosing tasks and scores](data/research/2026-12-28-tcm-assessment.md#english) |
| Reproduce TCM evaluations | [KampoBench](https://github.com/medicalcloud/kampobench/tree/322623d45428a15df44d820d7f7e366c0e4d70c7) · [MTCMB](https://github.com/Wayyuanyuan/MTCMB/tree/faffd813c67fe012cef74277a23270d5dd6db9b8) | [Versions, scoring and terms for 15 tools](data/research/2026-12-28-benchmark-reproduction.md#english) |

</details>

<details>
<summary>Papers, terminology and data standards · 10 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#start)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Align research labels | [7 Chinese and ISO pairs](data/research/2026-12-27-standards-and-data.md#english) | Tongue, pulse, graphs and clinical terms |
| Compare Han–Viet translation | [Character readings](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json) · [YHCT](https://huggingface.co/datasets/hoaiduc/YHCT-V2-Pilot-500/tree/003cddc56c909101b727fd90e36ec20597d6988d) | [Revisions, questions and 21 patent families](data/research/2026-12-28-medical-translation.md#english) |
| Verify data and code versions | [Pulse files](https://doi.org/10.6084/m9.figshare.28287185.v1) · [IF-RCNet](https://doi.org/10.5281/zenodo.14874334) | [Pulse, tongue and questionnaire records](data/research/2026-12-27-data-versions.md#english) |
| Mine classical texts and formulas | [CHDSC](https://doi.org/10.1155/2020/1862168) · [TCM Index](https://huggingface.co/datasets/TCMINDEX/Tcm-Index-Hub) | [19 studies and 11 reporting units](data/research/2026-12-27-text-mining.md#english) |
| Compare TCM translations | [Terminology and evaluation guide](wiki/Terminology_EN.md) | [376 contrasts](https://doi.org/10.5281/zenodo.21852354) |
| Extract relations from papers | [TFDR](https://doi.org/10.6084/m9.figshare.27073672.v1) · [MHDR](https://doi.org/10.6084/m9.figshare.29555549.v2) | [Compare formula and herb corpora](data/research/2026-12-27-evidence-corpora.md) |
| Recognise clinical terms | [Annotation](https://doi.org/10.1186/s12911-020-1079-2) · [DG-SpanTCM](https://doi.org/10.1038/s41598-025-22283-w) | [Compare tasks and data access](data/research/2026-12-27-clinical-text-and-versions.md) |
| Check East Asian sources and model data | [Donguibogam](https://doi.org/10.1155/2014/329563) · [Korean retrieval](https://huggingface.co/datasets/cnupo23/korean-medicine-embedding-dataset) | [Compare corpora, releases and tasks](data/research/2026-12-27-east-asian-models-and-texts.md) |
| Check a historical transcription | [Xing yi ba shi tu](https://doi.org/10.5281/zenodo.24763564) | [Library copy](https://rmda.kulib.kyoto-u.ac.jp/item/rb00002347) · [Compare scans and transcriptions](data/research/2026-12-27-kyoto-and-ai.md) |
| Find TCM terms in case narratives | [Xin’an annotations](https://www.sinomed.ac.cn/article.do?ui=2025441516) · [12 papers](data/research/2026-12-29-tcm-entity-recognition.md) | [Labels, evaluation and QA](https://tcmlm.cn/en/topics/entity-recognition/) · [RIS](data/citations/tcm-entity-recognition.ris) · [BibTeX](data/citations/tcm-entity-recognition.bib) |

</details>

<details>
<summary>Herbs and formulas · 10 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#herbs)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Identify herbal materials | [95 image classes](https://figshare.com/articles/dataset/Chinese_Materia_Medica_Image_Dataset/13073087/1) · [HerbMet](https://github.com/syysha0k/HerbMet) | [Images, spectra or metabolomics?](data/research/2026-12-28-herbal-identification.md#english) · [What did the model see?](data/research/2026-12-28-herbal-evidence.md#english) |
| Trace graphs, prescriptions and editions | [SCEIKG](https://doi.org/10.1145/3815178) · [Set2Set](https://github.com/yuanyuansiyuan/ICDE-2020-SMGCN/tree/main/Data/Set2Set) | [Graph versions and 33 library matches](data/research/2026-12-27-graphs-and-editions.md#english) |
| Compare formula classification and herb ranking | [TCM2Vec](https://doi.org/10.1007/s11042-023-14701-w) · [SMRGAT](https://doi.org/10.1016/j.jep.2023.116693) | [Samples, code and patents](data/research/2026-12-27-formula-models.md) |
| Trace food and medicine evidence | [ShiYao-Bench](https://doi.org/10.5281/zenodo.24750598) · [ShenNongDiet](https://doi.org/10.1186/s13020-026-01505-x) | [Supplement](https://doi.org/10.6084/m9.figshare.33346790.v1) · [Sources and validation](data/research/2026-12-28-food-evidence.md#english) |
| Choose a herbal database | [TCMID](https://doi.org/10.1093/nar/gkx1028) · [TCM-ID](https://www.bidd.group/TCMID/) | [MAMGN-HTI](https://doi.org/10.3390/bioengineering12101085) · [Versions, evidence and teams](data/research/2026-12-28-herbal-databases.md#english) |
| Compare herb recommenders | [HPR-GTCL](https://www.sciopen.com/article/10.26599/BDMA.2026.9020032) · [TCMPR](https://github.com/xdong97/TCMPR/tree/b4b8d218a667cee020581e3e6805fa8b9a3eb339) | [Check splits](https://doi.org/10.5281/zenodo.20625612) · [Code, metrics and patents](data/research/2026-12-28-prescription-ranking.md#english) |
| Trace formula data and evidence | [KIOM API](https://www.data.go.kr/data/15179472/openapi.do) · [RippleNet](https://doi.org/10.13048/jkm.25017) | [Tsinghua thesis](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=277798) · [China, Japan and Korea](data/research/2026-12-28-east-asian-formulas.md#english) |
| Check interaction alerts | [Hospital study](https://pubmed.ncbi.nlm.nih.gov/25733840/) · [WHO](https://www.who.int/publications/i/item/9789240019140) | [Classifiers](https://doi.org/10.5281/zenodo.21249900) · [Alerts and reports](data/research/2026-12-29-herb-drug-evidence.md#english) |
| Identify medicinal plants and herbal slices | [Source data](https://doi.org/10.57760/sciencedb.013q9) · [Benchmark](https://doi.org/10.5281/zenodo.25017102) | [Data and scoring](data/research/2026-12-28-herbal-images.md#english) · [Vietnamese labels](data/research/2026-12-28-herbal-labels.md#english) · [Authentication](data/research/2026-12-28-herbal-auth.md#english) |
| Compare pattern and herb prediction | [TCM-TBOSD](https://aclanthology.org/2025.ccl-2.45/) · CCL 2025 | [Compare four reports](data/research/2026-12-27-ccl-and-patents.md) · [Data access](https://github.com/QLU-NLP/TCM-Syndrome-and-Disease-Differentiation-and-Prescription-Recommendation/blob/963e075696566a5d63d7cd929424582fdf2e46e9/README.md) · [Research notes (sign-in)](https://tcmlm.cn/items/tcm-tbosd/) |

</details>

<details>
<summary>Acupuncture and acupoints · 4 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#acupuncture)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Choose acupuncture AI data | [CS-A](https://doi.org/10.6084/m9.figshare.c.7030580.v1) · [AcuSim](https://doi.org/10.5061/dryad.zs7h44jkz) | [12 resources and replication checks](data/research/2026-12-27-acupuncture.md#english) · [Location error and feedback](data/research/2026-12-28-acupoint-measurement.md#english) · [Trace teaching evidence](data/research/2026-12-28-training-evidence.md#english) · [Check AI and trial evidence](data/research/2026-12-28-acupuncture-evidence.md#english) |
| Assess acupuncture and Tuina training | [CME-AQA](https://doi.org/10.1109/tnsre.2026.3705649) · [Reader agreement](https://doi.org/10.3390/diagnostics12112732) | [Files, cohorts and measures](data/research/2026-12-27-rehabilitation-and-cohorts.md) |
| Compare needling and brain signals | [Tactile sensing](https://doi.org/10.1016/j.compbiomed.2022.105827) · [EEG decoding](https://doi.org/10.1109/tnsre.2019.2939655) | [Paired EEG](https://doi.org/10.6084/m9.figshare.33286716.v1) · [Imaging and controls](data/research/2026-12-28-acupuncture-brain.md#english) |
| Build an acupuncture teaching index | [Point names](https://iris.who.int/handle/10665/207716) · [Training](https://iris.who.int/handle/10665/341723) | [3D system](https://patents.google.com/patent/TWM622486U/zh) · [Editions and model files](data/research/2026-12-29-acupuncture-training.md#english) |

</details>

<details>
<summary>Teams and patents · 3 questions</summary>

[Browse related guides on TCMLM](https://tcmlm.cn/en/topics/#teams)

| Question | Primary resources | Versions, methods and guides |
| --- | --- | --- |
| Read examination patents | [Color chart](https://patents.google.com/patent/CN102509318A/en) · [Clinical text](https://patents.google.com/patent/CN117708338A/en) | [Acquisition, inference and patent families](data/research/2026-12-28-exam-signals.md#english) · [Families and teams](data/research/2026-12-28-patent-reading.md#english) |
| Trace patents to teams | [Medical classics graph](https://patents.google.com/patent/CN109190113A/zh) · [Yonghong Xie](https://faculty.ustb.edu.cn/YonghongXie/zh_CN/index.htm) | [Check families, supervision and graduate outcomes](data/research/2026-12-28-patent-teams.md#english) |
| Trace patent families | [Pulse recording](https://patents.google.com/patent/CN104224138A/zh) · [Herb selection](https://patents.google.com/patent/CN115171842A/zh) | [Counting families](data/research/2026-12-27-patent-families.md#english) · [34 families by task](data/research/2026-12-27-patent-evidence.md#english) |

</details>

[Cite the catalogue](https://tcmlm.cn/en/about/cite/) · [Versions](https://tcmlm.cn/en/about/versions/) · [Reuse](https://tcmlm.cn/en/about/reuse/) · [Corrections](https://tcmlm.cn/en/about/contribute/)

## Browse collections and earlier releases

<a name="models-and-weights"></a>
<details>
<summary>Models and weights</summary>


The table above is a shortlist. Expand the folds for public checkpoints, paper-only models, general Chinese medical bases, closed products, and Kampo/Korean-medicine work.

<details>
<summary>Public weights (22)</summary>

| Model | Year | Org | Focus | Links |
| --- | :---: | --- | --- | --- |
| **ZhongJingGPT** | 2026 | Fuyao University of Science and Technology | The team turned expert consultation… | [Paper](https://doi.org/10.26599/TST.2025.9010046) · [Weights](https://huggingface.co/CMLM/ZhongjingGPT1_13B) · [Code](https://github.com/pariskang/CMLM-ZhongJing) |
| **ZhiFangDanTai** | 2026 | Capital Normal University | RAG · KG | [Paper](https://arxiv.org/abs/2509.05867) · [Weights](https://huggingface.co/tczzx6/ZhiFangDanTai1.0) · [Data](https://huggingface.co/datasets/tczzx6/ZhiFangDanTai1.0) |
| **Lingdan-V2** | 2026 | Beijing Jiaotong University | Rx · Reason | [Paper](https://arxiv.org/abs/2610.14705) · [Weights](https://huggingface.co/TCMLLM/Lingdan-8B-R1) · [Code](https://github.com/TCMAI-BJTU/Lingdan-V2) · [4B-SFT](https://huggingface.co/TCMLLM/Lingdan-4B-SFT) · [8B-SFT](https://huggingface.co/TCMLLM/Lingdan-8B-SFT) · [14B-SFT](https://huggingface.co/TCMLLM/Lingdan-14B-SFT) · [4B-R1](https://huggingface.co/TCMLLM/Lingdan-4B-R1) · [4B-Base](https://huggingface.co/TCMLLM/Lingdan-4B-Base) · [8B-Base](https://huggingface.co/TCMLLM/Lingdan-8B-Base) · [14B-Base](https://huggingface.co/TCMLLM/Lingdan-14B-Base) |
| **Xinghe** | 2026 | Xinghe-TCM | Reason · Classics | [Weights](https://huggingface.co/zsyjsld/Xinghe1.2-9B) · [Data](https://huggingface.co/datasets/zsyjsld/neijing-sft-v1.2) |
| **中医体质 Qwen3-8B 量化权重** | 2026 | — | Quantized Qwen3-8B weights for tradi… | [Weights](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-gguf) |
| **TCM-Qwen3.5-9B-SFT-R2** | 2026 | Xxiao2023 (Hugging Face) | Reason | [Weights](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-SFT-R2) |
| **TCM-Qwen2.5-7B-SFT** | 2026 | — | TCM fine-tuning of Qwen2.5-7B. The o… | [Weights](https://huggingface.co/Xxiao2023/TCM-Qwen2.5-7B-SFT-V1) |
| **Qwen3.5-9B 中医继续预训练** | 2026 | — | Full weights after continued pretrai… | [Weights](https://huggingface.co/arthur789/qwen3.5-9b-tcm-cpt) |
| **MiMo-9B-TCM-Andrology-LoRA** | 2026 | johnson (Hugging Face) | Rx | [Weights](https://huggingface.co/johnson/MiMo-9B-TCM-Andrology-LoRA) · [Data](https://huggingface.co/datasets/johnson/TCM-Andrology-EMR) |
| **Fu-TCM-9B** | 2026 | fudanxai (Hugging Face account) | The fudanxai account hosts 9.41B BF1… | [Weights](https://huggingface.co/fudanxai/Fu-TCM-9B) · [Data](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| **Fu-TCM-27B** | 2026 | — | MM | [Paper](https://arxiv.org/abs/2610.38333) · [Weights](https://huggingface.co/fudanxai/Fu-TCM-27B) · [Data](https://huggingface.co/datasets/fudanxai/Fu_TCM) |
| **Baize-TCM-LLM** | 2025 | Institute of Chinese Materia Medica | Baize combines Qwen3-based TCM dialo… | [Weights](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model) · [Data](https://huggingface.co/datasets/DigitalIntelligenceCenter-of-ICMM/Baize-TCM-Corpus-for-Large-Language-Models-V3) |
| **BianCang** | 2025 | Qilu University of Technology | BianCang offers six releases. Select… | [Paper](https://arxiv.org/abs/2411.11027) · [Weights](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct) · [Code](https://github.com/QLU-NLP/BianCang) |
| **ViTCM-LLM** | 2025 | Tsinghua Shenzhen International Graduate School | MM · RAG | [Paper](https://doi.org/10.1109/bibm66473.2025.11357113) · [Weights](https://huggingface.co/Mark-CHAE/ViTCM-LLM) · [Code](https://github.com/jw-chae/ViTCM_LLM) |
| **TCM-VisResolve (TCM-VR)** | 2025 | Yunnan Minzu University | MM | [Paper](https://doi.org/10.1109/BIBM66473.2025.11356679) · [Weights](https://huggingface.co/dylanyang963/TCM-VR) |
| **ShizhenGPT** | 2025 | The Chinese University of Hong Kong | MM | [Published](https://aclanthology.org/2026.findings-emnlp.2037/) · [Preprint](https://arxiv.org/abs/2508.14706) · [Weights](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni) · [Code](https://github.com/FreedomIntelligence/ShizhenGPT) · [Pretraining data](https://huggingface.co/datasets/FreedomIntelligence/TCM-Pretrain-Data-ShizhenGPT) · [SFT data](https://huggingface.co/datasets/FreedomIntelligence/TCM-Instruction-Tuning-ShizhenGPT) |
| **MedChatZH** | 2024 | East China University of Science and Technology | The team continued pretraining Baich… | [Paper](https://doi.org/10.1016/j.compbiomed.2024.108290) · [Code](https://github.com/tyang816/MedChatZH) · [Weights](https://huggingface.co/tyang816/MedChatZH) · [Data](https://huggingface.co/datasets/tyang816/MedChatZH) |
| **Lingdan** | 2024 | Beijing Jiaotong University | Lingdan studies TCM knowledge encodi… | [Paper](https://doi.org/10.1093/jamia/ocae087) · [Weights](https://huggingface.co/TCMLLM/Lingdan-13B-Base) · [Code](https://github.com/TCMAI-BJTU/LingdanLLM) |
| **仲景（CMtMedQA 线，Yang et al.）** | 2024 | — | Chinese medical dialogue project bas… | [Paper](https://doi.org/10.1609/aaai.v38i17.29907) · [Weights](https://huggingface.co/Suprit/Zhongjing-LLaMA-base) · [Code](https://github.com/SupritYoung/Zhongjing) · [Data](https://huggingface.co/datasets/Suprit/CMtMedQA) |
| **TCMChat** | 2024 | — | TCMChat studies herbal knowledge que… | [Paper](https://doi.org/10.1016/j.phrs.2024.107530) · [Weights](https://huggingface.co/ZJUFanLab/TCMChat-600k) · [Code](https://github.com/ZJUFanLab/TCMChat) · [Data](https://huggingface.co/datasets/ZJUFanLab/TCMChat-dataset-600k) |
| **ChatTCM** | 2024 | — | SylvanL supplies two ChatTCM checkpo… | [Weights](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain) · [Pretraining data](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-Pretrain) · [SFT data](https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT) |
| **神农大模型 (ShenNong-TCM-LLM)** | 2023 | — | ShenNong builds prompts around entit… | [Weights](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM) · [Code](https://github.com/michael-wzhu/ShenNong-TCM-LLM) · [Data](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset) |

</details>

<details>
<summary>Paper or product only, no verified weights (49)</summary>

<details>
<summary>2026 · 16</summary>

- [*Zenodo*] **Herbal cross-section classifiers · checkpoints** Five architectures, two settings, three seeds and five folds yield 150 trained states. Zenodo lists 12 outer files for this release. [[DOI](https://doi.org/10.5281/zenodo.23934271)] [[Files](https://zenodo.org/records/23934271)] [[DOI](https://doi.org/10.5281/zenodo.23934270)]
- [*Chinese Medicine*] **DFGLM-TCM** DFGLM-TCM separates general knowledge from practitioner experience. It uses a 22 GB corpus, roughly 5,000 outpatient records and 2,000 reviewed augmented cases. [Beijing University of Chinese Medicine, Zhipu AI] [[DOI](https://doi.org/10.1186/s13020-026-01512-y)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42665833/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13523272/)] [[Link](https://doi.org/10.6084/m9.figshare.33384091.v1)] [[Link](https://doi.org/10.6084/m9.figshare.c.8681263.v1)] [[Europe PMC](https://europepmc.org/article/MED/42665833)]
- [*JMIR Medical Informatics*] **TongueVLM** TongueVLM combines visual encoding and language generation for tongue descriptions and constitution reasoning. Report each evaluation task separately. [Hefei University of Technology, Anhui University of Chinese Medicine et al.] [[Paper](https://doi.org/10.2196/87237)] [[JMIR](https://medinform.jmir.org/2026/1/e87237)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41818740/)] [[Preprint](https://doi.org/10.2196/preprints.87237)]
- [*Chinese Medicine*] **GastroTCM** The team adapted Llama3-8B for TCM gastroenterology using about 20 million tokens. The paper evaluates single and multi-turn answers and tests how retrieval affects unsupported sta… [Tsinghua University, China-Japan Friendship Hospital] [[Paper](https://link.springer.com/article/10.1186/s13020-025-01295-8)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41566401/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12825222/)] [[DOI](https://doi.org/10.1186/s13020-025-01295-8)]
- [*Digital Chinese Medicine*] **QingNangTCM** GLM-4-9B-Chat adapted with P-Tuning v2 for TCM question answering and clinical reasoning; trained with the 100,000-entry QnTCM_Dataset. [Hebei North University] [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.002)]
- [*ISCTIS 2026*] **Tongue–face multimodal fusion diagnosis** Tongue–face multimodal feature fusion with LLM-driven intelligent TCM diagnosis. [Xiamen University of Technology] [[DOI](https://doi.org/10.1109/ISCTIS70043.2026.11572361)]
- **砭石云中医** Bianshi Yun Zhongyi is Wisdom Eye's TCM application on its filed multimodal Bianshi model, using a symptom-to-formula knowledge graph for four-diagnostic capture and decision suppo… [[Website](https://www.a-eye.cn/news_list/420.html)] [[Website](https://www.a-eye.cn/news_list/356.html)]
- **岐元** Qiyuan is the Seventh People's Hospital of Shanghai's TCM model, trained with pretraining, domain fine-tuning, and expert reinforcement learning, for generative records and famous-… [[News](https://finance.sina.com.cn/jjxw/2026-07-26/doc-inikassr0678770.shtml)]
- [*Information Fusion*] **Tianyi** 7.6-billion-parameter TCM LLM from NJUCM et al. with reading–clinic–apprenticeship training stages, TCMEval, and real-world validation (Information Fusion, February 2026). [Nanjing University of Chinese Medicine] [[Published](https://doi.org/10.1016/j.inffus.2025.103663)] [[Paper](https://arxiv.org/abs/2505.13156)] [[News](https://blog.sciencenet.cn/blog-279293-1501581.html)]
- **Huazu Bencao** Huazu Bencao is an ethnic medicine model led by a Guizhou Medical University team. It draws on historical texts and knowledge graphs for constituent searches, quality research and… [Guizhou Medical University, State Key Laboratory for the Discovery and Utilization of Functional Constituents in Chinese Medicine] [[News](https://www.news.cn/tech/20260804/f973d6fa9de640328fec0194c63335a3/c.html)] [[Website](https://www.gmc.edu.cn/info/1059/30300.htm)]
- [*APWeb-WAIM 2025*] **TCM-R1** TCM-R1 studies group relative policy optimization for Chinese medicine tasks. APWeb-WAIM took place in 2025. The proceedings chapter appeared in 2026 on pages 322–337. [Southwest University] [[Conference](https://apweb2025.sau.edu.cn/Research_Papers.html)] [[Crossref](https://api.crossref.org/works/10.1007/978-981-95-5640-3_21)] [[Paper](https://link.springer.com/chapter/10.1007/978-981-95-5640-3_21)] [[DOI](https://doi.org/10.1007/978-981-95-5640-3_21)]
- [*世界科学技术-中医药现代化*] **TCM Classic-Translator** He Jiayi and colleagues study translation from classical to contemporary Chinese using supervised fine-tuning and annotations. [Institute of Information on Traditional Chinese Medicine, China Academy of Chinese Medical Sciences, School of Artificial Intelligence and Information Technology, Nanjing University of Chinese Medicine] [[Issue contents](https://coaa.istic.ac.cn/openjournal/periodical/sjkxjs-zyxdh?activeIssue=006&activeYear=2026&page=2&prePage=1&titleAuthor=)] [[Citing paper](https://sc.cipsc.org.cn/mt/conference/2026/files/accepted-papers/paper-005.pdf#page=9)] [[DOI](https://doi.org/10.11842/wst.20250916005)]
- [*Digital Chinese Medicine*] **Qwen-TCM-Dia** Qwen2.5-based model for TCM diarrhea care, using two-stage LoRA for continued domain pretraining and chain-of-thought instruction tuning across symptoms, pathogenesis, treatment pr… [Beijing Hospital of TCM, Capital Medical University, Beijing University of Chinese Medicine et al.] [[DOI](https://doi.org/10.1016/j.dcmed.2026.02.003)]
- [*arXiv*] **Med-Shicheng** Extends Tianyi's staged training approach on Qwen2.5-1.5B-Base with continued pretraining, supervised fine-tuning, and KTO; models five physicians' expertise across seven tasks. [Nanjing University of Chinese Medicine et al.] [[Paper](https://arxiv.org/abs/2603.23520)] [[Code](https://github.com/NJUCM-BJUCM-TCM-AI/Med-Shicheng)]
- [*Chinese Herbal Medicines*] **HerbWise** Domain LLM for traditional herbal medicine (THM), serving herbal modernization and standardization. [Chengdu University of Traditional Chinese Medicine] [[DOI](https://doi.org/10.1016/j.chmed.2026.02.010)]
- [*arXiv*] **DongYuan** Integrative spleen–stomach disease diagnosis LLM framework combining TCM pattern differentiation with Western diagnostic reasoning. [Hebei Provincial Hospital of Traditional Chinese Medicine, Institute of Automation, Chinese Academy of Sciences et al.] [[Paper](https://arxiv.org/abs/2603.28191)]

</details>

<details>
<summary>2025 · 22</summary>

- [*Chinese Medicine*] **TCM-DS** TCM-DS combines low-rank tuning and retrieval for formula recommendations. The methods name DeepSeek-LLM-7B while the abstract names DeepSeek R1. [Macau University of Science and Technology] [[DOI](https://doi.org/10.1186/s13020-025-01249-0)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/41243110/)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621383/)] [[Link](https://doi.org/10.6084/m9.figshare.30633005.v1)] [[Link](https://doi.org/10.6084/m9.figshare.c.8150720.v1)]
- [*Computers in Biology and Medicine*] **TCM-KLLaMA** KG-fused LLM for intelligent TCM formula generation. PubMed 40056842 lists Zhejiang Gongshang University and Hangzhou First People's Hospital (Westlake University School of Medicin… [Zhejiang Gongshang University, Hangzhou First People's Hospital, Westlake University School of Medicine] [[DOI](https://doi.org/10.1016/j.compbiomed.2025.109887)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/40056842)] [[Europe PMC](https://europepmc.org/article/MED/40056842)]
- **Xinhuo Zhongguoyao** Beijing University of Chinese Medicine describes Xinhuo Zhongguoyao as an education and research service. University notices distinguish classroom uses from the service filing. [Beijing University of Chinese Medicine, iFLYTEK, China Press of Traditional Chinese Medicine] [[Website](https://www.bucm.edu.cn/xwgl/6762cbff37ae4939829bbd3efae96225.htm)] [[Website](https://www.bucm.edu.cn/bzyyw/1c0b0fe535764fcc886c87b560caa0ee.htm)] [[News](https://www.beijing.gov.cn/fuwu/lqfw/gggs/202604/t20260423_4605343.html)]
- [*arXiv*] **ZMT-M1** The team fine-tuned DeepSeek-R1 on questions paired with reasoning and evaluated it on TCM-Eval. Version 2 reports 96.26 in Table 4, 96.32 in the introduction and 96. [Beihang University, Beijing Zhimingtang Technology Co., Ltd., Beijing Zhiyan AI Technology Co., Ltd., Guangzhou University of Chinese Medicine] [[Paper](https://arxiv.org/abs/2511.07148)] [[Platform](https://tcmeval.bamaidical.com)] [[arXiv v2](https://arxiv.org/html/2511.07148v2)] [[TCM-PQ-Exam](https://tcmeval.bamaidical.com/leaderboard)]
- [*Chinese Medicine*] **XuanHuGPT** ChatGLM2-6B adapted to TCM using parameter-efficient fine-tuning with LoRA and P-Tuning v2. [Hebei North University] [[DOI](https://doi.org/10.1186/s13020-025-01200-3)]
- **张仲景中医药大模型** The Zhang Zhongjing TCM model, released by Henan University of Chinese Medicine and the University of Science and Technology Beijing, covers syndrome differentiation, syndrome-elem… [[Website](https://hactcm.edu.cn/info/1022/211754.htm)] [[Website](https://news.ustb.edu.cn/info/1981/67772.htm)]
- **Guangyi Qizhi** Guang’anmen Hospital describes Guangyi Qizhi as a tool for intake, triage and drafting records. A separate 2.0 release describes agents participating in the consultation workflow. [Guang’anmen Hospital, China Academy of Chinese Medical Sciences] [[News](https://www.gamyy.cn/gzb/news/big/113898.html)] [[Website](https://www.gamyy.cn/gzb/news/big/110133.html)] [[Website](https://www.gamyy.cn/gzb/news/big/114632.html)]
- [*Expert Systems with Applications*] **Qibo** TCM LLM and Qibo Benchmark from Tianjin University et al.; CPT + SFT for SDT and QA. [Tianjin University, Tianjin University of Traditional Chinese Medicine] [[Published](https://doi.org/10.1016/j.eswa.2025.127672)] [[Paper](https://arxiv.org/abs/2403.16056)] [[DOI](https://doi.org/10.1016/j.eswa.2025.127672)]
- **女娲 (Nüwa / TCM-Nvwa)** A TCM training stack on Ziya-LLaMA-13B: continued pretraining, supervised fine-tuning, a reward model, and RLAIF. [[Code](https://github.com/synbol/TCM-Nvwa)]
- [*arXiv*] **TianHui** Domain LLM for 12 TCM scenarios (DeepSeek-R1-Distill-Qwen-14B + PT/SFT) with open code and eval scripts. arXiv PDF authors at Chengdu University of TCM. [Chengdu University of Traditional Chinese Medicine] [[Paper](https://arxiv.org/abs/2509.19834)] [[Code](https://github.com/JYfantast/TianHui)]
- **Gushengtang TCM Brain** Gushengtang describes a clinic system that collects patient histories, drafts notes and retrieves material based on clinicians’ experience. [Gushengtang] [[Website](https://www.gstzy.cn/news/detail/10/14125.html)] [[Website](https://www.gstzy.cn/news/detail/10/14076.html)]
- **Zhongxing Changbai Qihuang** Jilin Business and Technology College, Changchun University of Chinese Medicine and partners report two interfaces for Zhongxing Changbai Qihuang, one for households and one for cl… [Changchun University of Chinese Medicine, Jilin Business and Technology College, Changchun Institute of Technology] [[Website](https://www.jlbtc.edu.cn/info/1042/93113.htm)] [[News](https://news.cnjiwang.com/jwyc/202512/4006547.html)]
- **Yiyin model for Chinese medical classics** The Yiyin model from Zhongyi Online draws on Chinese medical classics and traditional formulas. A report on the project describes use at primary care facilities in Song County. [Zhongyi Online, Zhongyuan Pharmaceutical Valley] [[News](https://www.cntcm.com.cn/content/202509/17/c284139.html)]
- **Rendu Suwen** Transn’s announcement uses Rendu Suwen, while its product page uses Transn Suwen. Both describe an interactive medical history workflow and services for different users. [Transn] [[Release](https://www.transn.com/mobile/about_us/consult/article/1924766101036437505)] [[Product](https://www.transn.com/ai/suwen)] [[Website](https://www.transn.com/about_us/consult/article/1965645664716955649)]
- **Hengqin-R1** Guangzhou University of Chinese Medicine reports that the Guangdong laboratory built three agents on Hengqin-R1 for Chinese medicine, Western medicine and combined medication revie… [Guangdong Laboratory of Chinese Medicine (Hengqin Laboratory)] [[Website](https://www.gzucm.edu.cn/info/1621/109561.htm)] [[Website](https://www.hengqin.gov.cn/macao_zh_hans/hzqgl/dtyw/dtxx/content/post_3807664.html)]
- [*arXiv*] **RACE-Align** RACE-Align: retrieval-augmented, CoT-style DPO alignment of a compact Qwen3-1.7B for TCM reasoning. [ShanghaiTech University, Henan University, Liaoning University of Traditional Chinese Medicine] [[arXiv](https://arxiv.org/abs/2506.02726)]
- [*IEEE ICIP 2025*] **MCM** Multi-agent collaborative multimodal TCM diagnosis framework (IEEE ICIP 2025). [Shanghai Computer Software Technology Development Center] [[Code](https://github.com/JerryMazeyu/MCM)] [[Published](https://doi.org/10.1109/icip55913.2025.11084334)]
- [*arXiv*] **Ladder-base (GRPO-TCM)** First GRPO reinforcement-learning-aligned TCM LLM, from the TCM-Ladder team. arXiv PDF authors at University of Missouri and Shanghai University of TCM et al. [University of Missouri, Shanghai University of Traditional Chinese Medicine et al.] [[Paper](https://arxiv.org/abs/2510.17402)]
- [*Applied Sciences*] **Gen-SynDi** Knowledge-guided generative-AI framework for dual education of syndrome differentiation and disease diagnosis. [College of Korean Medicine, Wonkwang University, Iksan 54538, Republic of Korea, College of Korean Medicine, Woosuk University, Jeon-Ju 54987, Republic of Korea, Dongje Medical Co., Ltd., Daegu 42187, Republic of Korea, College of Medicine, Yeungnam University, Daegu 42415, Republic of Korea] [[DOI](https://doi.org/10.3390/app15094862)]
- [*arXiv*] **DoPI** Proactive inquiry system combining guidance and expert models; DoPI-7B achieves 84.68% final diagnostic accuracy in the paper's simulated-consultation evaluation. [Tianjin University, The Chinese University of Hong Kong et al.] [[Paper](https://arxiv.org/abs/2507.04877)]
- [*IEEE BIBM 2025*] **ChatGLM-FGIDs-TCM** Knowledge-fused ChatGLM clinical decision-support model for functional gastrointestinal disorders (FGIDs). [CAMS / Peking Union Medical College] [[DOI](https://doi.org/10.1109/BIBM66473.2025.11356283)]
- [*arXiv*] **BenCao** Instruction-aligned multimodal TCM assistant (ChatGPT/GPTs Store) with tongue APIs and knowledge bases (distinct from HuaTuo/BenCao). [University of Missouri, Shanghai University of Traditional Chinese Medicine et al.] [[Paper](https://arxiv.org/abs/2510.17415)]

</details>

<details>
<summary>2024 · 9</summary>

- **Tiangong by Zhifu Qihuang** Zhifu Qihuang’s Tiangong page describes case records, examination devices and constitution classification. Its company profile gives the development context. [Zhifu Qihuang, Harbin Institute of Technology] [[Website](https://qihuang-ai.com/ai-platform/tiangong)] [[Website](https://qihuang-ai.com/about)]
- **Shuzhi Bencao** Tasly and Huawei Cloud presented Shuzhi Bencao as a project combining language tasks with molecular computation for Chinese medicine literature and drug research. [Tasly, Huawei Cloud] [[News](https://www.news.cn/politics/20240509/be28f085474b45fd9d6829766195568d/c.html)] [[Website](https://tjdsj.tjcac.gov.cn/tjsg/hyzx/202405/t20240523_6632807.html)] [[Website](https://www.huawei.com/cn/huaweitech/publication/202503/pioneer-developers-of-huaweicloud)]
- **数智岐黄** Shuzhi Qihuang is a TCM model from East China Normal University and partner institutes; version 1.0 offers QA and knowledge-graph interaction, and version 2. [[Website](https://www.ecnu.edu.cn/info/1426/65503.htm)] [[Website](https://www.shanghai.gov.cn/nw4411/20240120/1a19dcf117f7430b971db72e53ed4d9b.html)] [[News](https://hub.baai.ac.cn/view/41476)]
- **Tianhe Lingshu** The National Supercomputer Center in Tianjin and Tianjin University of Traditional Chinese Medicine describe an acupuncture-focused first release of Tianhe Lingshu and a later vers… [National Supercomputer Center in Tianjin, Tianjin University of Traditional Chinese Medicine, Haihe Laboratory of Modern Chinese Medicine] [[Website](https://www.tjutcm.edu.cn/info/1047/2084.htm)] [[Website](https://www.nscc-tj.cn/xwxq.php?id=628)] [[News](https://www.tjlgbj.gov.cn/tjlgb/system/2025/08/09/030003838.shtml)]
- **大数中医 (BigDataTCM)** BigDataTCM (34B): a vertical TCM LLM co-developed by HAUT's Complexity Science institute and Apus, offering medical QA, diagnostic support and TCM knowledge services. [[Code](https://github.com/HAUT-CS/BigDataTCM)]
- **Dayi Jingui** Wenge and the China Academy of Chinese Medical Sciences describe Dayi Jingui as both a Chinese medicine model and the basis of a health management platform. [Zhongke Wenge, China Academy of Chinese Medical Sciences] [[Project overview](https://www.wenge.com/cityMini/site/a/202511/19/details_53_4793.html)] [[Launch coverage](https://www.wenge.com/cityMini/site/a/202511/19/details_53_4862.html)] [[Website](https://tcm.wenge.com/)]
- **Zhongsi** Zhongsi is a collaboration between Zhaolian, academic partners and a hospital. Its public account describes question answering and consultation notes in Shenzhen community care. [Merchants Union Consumer Finance (Zhaolian), Sun Yat-sen University, Shenzhen Hospital of Guangzhou University of Chinese Medicine] [[News](https://www.stcn.com/article/detail/1454029.html)]
- [*Computer Methods and Programs in Biomedicine Update*] **TCM-GPT** Efficient pre-training of LLMs for domain adaptation in Traditional Chinese Medicine. Journal metadata lists BUPT and UCL. [Beijing University of Posts and Telecommunications, University College London] [[DOI](https://doi.org/10.1016/j.cmpbup.2024.100158)] [[Paper](https://arxiv.org/abs/2311.01786)]
- [*Scientific Reports*] **CPMI-ChatGLM** Parameter-efficient fine-tuning of ChatGLM with Chinese patent medicine instructions. Authors at Anhui University of Chinese Medicine and CACMS Anhui Computer Application Research… [Anhui University of Chinese Medicine, Anhui Computer Application Research Institute of Chinese Medicine, CACMS] [[DOI](https://doi.org/10.1038/s41598-024-56874-w)]

</details>

<details>
<summary>2023 · 2</summary>

- **黄帝 (HuangDi)** HuangDi: a TCM classics QA LLM built on Ziya-LLaMA-13B, pretrained on 22 TCM textbooks plus TCM web corpora and SFT-tuned with ancient-book instruction data (Library Tribune 2024). [[Code](https://github.com/Zlasejd/HuangDI)]
- **Qihuang Wendao** Dajing’s Qihuang Wendao combines a Chinese medicine knowledge graph with question answering and pattern identification support. [Nanjing Dajing Chinese Medicine Information Technology] [[News](https://js.cnr.cn/rdzt/qnjs/qnjsgdxw/20230801/t20230801_526358407.shtml)]

</details>


</details>

<details>
<summary>General Chinese medical models, often used as bases (31)</summary>

<details>
<summary>2026 · 1</summary>

- [*arXiv*] **Baichuan-M3** Baichuan's third open medical reasoning model (235B on Qwen3) with SPAR staged RL and fact-aware RL for active inquiry and hallucination control. [Baichuan Intelligence] [[Paper](https://arxiv.org/abs/2602.06570)] [[Code](https://github.com/baichuan-inc/Baichuan-M3-235B)] [[Model](https://huggingface.co/baichuan-inc/Baichuan-M3-235B)]

</details>

<details>
<summary>2025 · 4</summary>

- [*arXiv*] **Baichuan-M2** Baichuan's second open medical reasoning model (32B on Qwen2.5-32B) with a large verifier system and multi-stage RL; strong open-source HealthBench results. [Baichuan Intelligence] [[Paper](https://arxiv.org/abs/2509.02208)] [[Code](https://github.com/baichuan-inc/Baichuan-M2-32B)] [[Model](https://huggingface.co/baichuan-inc/Baichuan-M2-32B)]
- [*arXiv*] **Baichuan-M1** Baichuan's from-scratch open medical LLM (14B), trained on ~20T medical+general tokens across 20+ specialties; a common base for later TCM fine-tunes. [Baichuan Intelligence] [[Paper](https://arxiv.org/abs/2502.12671)] [[Code](https://github.com/baichuan-inc/Baichuan-M1-14B)] [[Model](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Instruct)] [[Base](https://huggingface.co/baichuan-inc/Baichuan-M1-14B-Base)]
- **Taiyi-2** Taiyi2-chat uses GLM4-9B. Its four weight shards match by name, size and SHA-256 across both platforms. The JAMIA article cited on the project page describes the first Taiyi model. [Dalian University of Technology] [[Model](https://huggingface.co/DUTIR-BioNLP/Taiyi2-chat)] [[Code](https://github.com/DUTIR-BioNLP/Taiyi-LLM)] [[0acea94f](https://huggingface.co/DUTIR-BioNLP/Taiyi2-chat/tree/0acea94f3cacf55f9a66d41aa8373b4a2aea41d1)] [[ModelScope](https://modelscope.cn/models/DUTIRbionlp/Taiyi2-chat)]
- [*arXiv*] **WiNGPT3** Winning Health's third medical reasoning model (32B on Qwen2.5) with multi-stage SFT+RL and WiNEX hospital integration. [Winning Health] [[Paper](https://arxiv.org/abs/2505.17387)] [[Code](https://github.com/winninghealth/WiNGPT3)]

</details>

<details>
<summary>2024 · 6</summary>

- [*arXiv*] **明医 (MING)** MING: a Chinese medical consultation LLM using a sparse mixture of low-rank adapter experts (MING-MoE) for medical multi-task learning (arXiv 2024). [[Paper](https://arxiv.org/abs/2404.09027)] [[Related MedCare](https://aclanthology.org/2024.findings-emnlp.619/)] [[Code](https://github.com/MediaBrain-SJTU/MING)]
- [*JAMIA*] **Taiyi** Taiyi is a bilingual biomedical model based on Qwen-7B. Hugging Face lists eight Safetensors and eight PyTorch shards. [Dalian University of Technology] [[DOI](https://doi.org/10.1093/jamia/ocae037)] [[Code](https://github.com/DUTIR-BioNLP/Taiyi-LLM)] [[Model](https://huggingface.co/DUTIR-BioNLP/Taiyi-LLM)] [[0973d98a](https://huggingface.co/DUTIR-BioNLP/Taiyi-LLM/tree/0973d98a6a923fe531093b3f8989435d51a9b28a)] [[ModelScope](https://modelscope.cn/models/DUTIRbionlp/Taiyi-LLM)]
- [*arXiv*] **HuatuoGPT-o1** HuatuoGPT medical complex-reasoning model trained with verifiable problems and a medical verifier. The repository lists 7B, 8B, and 70B checkpoints. [The Chinese University of Hong Kong, Shenzhen, Shenzhen Institute of Big Data] [[Paper](https://arxiv.org/abs/2412.18925)] [[Code](https://github.com/FreedomIntelligence/HuatuoGPT-o1)] [[Model](https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-7B)]
- [*arXiv*] **HuatuoGPT-Vision** HuatuoGPT multimodal medical model that injects visual knowledge at scale; a common Chinese medical vision baseline. [The Chinese University of Hong Kong, Shenzhen, Shenzhen Institute of Big Data] [[Paper](https://arxiv.org/abs/2406.19280)] [[Code](https://github.com/FreedomIntelligence/HuatuoGPT-Vision)] [[Model](https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-7B-Qwen2.5VL)]
- [*ACL*] **ChiMed-GPT** The ACL 2024 paper on this Chinese medical model distinguishes documents, questions with answers, dialogues and human preferences in Table 2. [University of Science and Technology of China, University of Washington, International Digital Economy Academy] [[Published](https://aclanthology.org/2024.acl-long.386/)] [[DOI](https://doi.org/10.18653/v1/2024.acl-long.386)] [[Paper](https://arxiv.org/abs/2311.06025)] [[Code](https://github.com/synlp/ChiMed-GPT)] [[Model](https://huggingface.co/SYNLP/ChiMed-GPT-1.0)] [[Link](https://huggingface.co/capricornstone/ChiMed-GPT-1.0-Q4_K_M-GGUF/tree/aa474ea13c21895cb9756f4ff5fb1873e5d28e84)] [[Link](https://huggingface.co/SYNLP/ChiMed-GPT-1.0/tree/08526472592ce49ebd1d380ac423ec7045190f32)] [[Link](https://arxiv.org/abs/2311.06025v3)] [[Link](https://github.com/synlp/ChiMed-GPT/tree/4b7b31274c1021a907c4ba265269569862bdedd0)]
- [*arXiv*] **Apollo** FreedomIntelligence multilingual medical LLM (including Chinese) with ApolloCorpus and XMedBench. [The Chinese University of Hong Kong, Shenzhen, Shenzhen Institute of Big Data] [[Paper](https://arxiv.org/abs/2403.03640)] [[Code](https://github.com/FreedomIntelligence/Apollo)] [[Model](https://huggingface.co/FreedomIntelligence/Apollo-7B)]

</details>

<details>
<summary>2023 · 20</summary>

- [*arXiv*] **Qilin-Med** The team trains a Chinese medical text model in stages. The project lists separate inputs for pretraining, instruction tuning and preference learning. [Peking University, Hong Kong University of Science and Technology (Guangzhou) et al.] [[Paper](https://arxiv.org/abs/2310.09089)] [[Code](https://github.com/williamliujl/Qilin-Med)] [[Dataset](https://huggingface.co/datasets/williamliu/ChiMed)] [[Link](https://arxiv.org/abs/2310.09089v2)] [[Link](https://github.com/williamliujl/Qilin-Med/tree/9b96dc6232af1685f46db6d63f7cfc1dee9d6ed6)]
- [*arXiv*] **BenCao (formerly HuaTuo)** BenCao, first called HuaTuo, is an instruction-tuned medical model from HIT SCIR, trained with Chinese medical knowledge. The 2023 paper is HuaTuo. [Harbin Institute of Technology] [[Paper](https://arxiv.org/abs/2304.06975)] [[Related paper](https://arxiv.org/abs/2309.04175)] [[Journal](https://doi.org/10.1145/3686807)] [[Code](https://github.com/SCIR-HI/Huatuo-Llama-Med-Chinese)]
- **BianQue-2** Second BianQue open consultation model with stronger multi-turn questioning; a common CMB baseline. [South China University of Technology, Guangdong Key Laboratory of Digital Twin Humans] [[Code](https://github.com/scutcyr/BianQue)] [[Model](https://huggingface.co/scutcyr/BianQue-2)]
- [*arXiv*] **BianQue** General Chinese health dialogue model trained on instructions and multi-turn consultations to ask follow-up questions. Version 1.0 provides weights and sample conversations. [South China University of Technology, Guangdong Key Laboratory of Digital Twin Humans] [[Code](https://github.com/scutcyr/BianQue)] [[Paper](https://arxiv.org/abs/2310.15896)] [[1.0](https://huggingface.co/scutcyr/BianQue-1.0)] [[ff60a237](https://huggingface.co/scutcyr/BianQue-1.0/tree/ff60a237bb50a8b4c7f8fb6f896957ea821bfbe4)]
- **孙思邈 (Sunsimiao)** The Qwen2-7B release lists nine weight shards. Earlier Baichuan-7B releases include a merged two-shard model and two differently sized sets of fine-tuned weights. [[Code](https://github.com/X-D-Lab/Sunsimiao)] [[Qwen2-7B](https://modelscope.cn/models/X-D-Lab/Sunsimiao-Qwen2-7B)] [[0.1M](https://modelscope.cn/models/thomas/Sunsimiao-01M-Chat)] [[0.1M](https://modelscope.cn/models/thomas/Sunsimiao-01M-Chat-lora)] [[Link](https://modelscope.cn/models/thomas/Sunsimiao_lora)]
- **QiZhenGPT** Chinese clinical QA model for drugs, diseases, procedures, and labs (QiZhenGPT). [Zhejiang University] [[Code](https://github.com/CMKRG/QiZhenGPT)]
- **WiNGPT2** Winning Health open medical LLM on Qwen for medical QA, record understanding, and multi-turn consults; 7B/14B weights are public. [Winning Health] [[Model](https://huggingface.co/winninghealth/WiNGPT2-14B-Chat)] [[7B](https://huggingface.co/winninghealth/WiNGPT2-7B-Chat)]
- [*arXiv*] **HuatuoGPT-II** Second HuatuoGPT generation with one-stage medical adaptation; 7B/13B use Baichuan2 backbones and remain a standard Chinese medical baseline. [The Chinese University of Hong Kong, Shenzhen, Shenzhen Institute of Big Data] [[Paper](https://arxiv.org/abs/2311.09774)] [[Code](https://github.com/FreedomIntelligence/HuatuoGPT-II)] [[Model](https://huggingface.co/FreedomIntelligence/HuatuoGPT2-7B)]
- [*EMNLP findings*] **HuaTuoGPT** Large language model trained on Chinese medical corpora (HuaTuoGPT). [The Chinese University of Hong Kong, Shenzhen, Shenzhen Institute of Big Data] [[DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.725)] [[Paper](https://aclanthology.org/2023.findings-emnlp.725/)] [[Code](https://github.com/FreedomIntelligence/HuatuoGPT)]
- [*arXiv*] **SoulChat** SCUT mental-health dialogue LLM from the same lab as BianQue; a common Chinese health-conversation baseline. [South China University of Technology, Guangdong Key Laboratory of Digital Twin Humans] [[Paper](https://arxiv.org/abs/2311.00273)] [[Code](https://github.com/scutcyr/SoulChat)] [[Model](https://huggingface.co/scutcyr/SoulChat)]
- [*arXiv*] **Qilin-Med-VL** Training aligns medical images with text before instruction tuning for captions and question answering. Two weight releases are listed for this general Chinese medical comparator. [[Paper](https://arxiv.org/abs/2310.17956)] [[Link](https://arxiv.org/abs/2310.17956v2)] [[Code](https://github.com/williamliujl/Qilin-Med-VL)] [[Link](https://github.com/williamliujl/Qilin-Med-VL/tree/05d04ae9b82470fe6ce45e94fa68b14174736a76)] [[Model](https://huggingface.co/williamliu/Qilin-Med-VL)] [[Chat](https://huggingface.co/williamliu/Qilin-Med-VL-Chat)] [[Dataset](https://huggingface.co/datasets/williamliu/ChiMed-VL)]
- **PULSE** OpenMEDLab Chinese medical LLM. PULSE-7b is fine-tuned from bloomz-7b1-mt and PULSE-20b from InternLM-20B, for exams, report reading, record structuring, and simulated diagnosis. [Shanghai AI Laboratory] [[Code](https://github.com/openmedlab/PULSE)] [[Model](https://huggingface.co/OpenMEDLab/PULSE-7bv5)]
- **MedicalGPT** Open training stack for Chinese medical LLMs (pretrain/SFT/RLHF/DPO), often reused as a baseline pipeline in TCM fine-tuning. [[Code](https://github.com/shibing624/MedicalGPT)]
- [*arXiv*] **IvyGPT** LLaMA-based Chinese medical QA model fine-tuned with curated clinical QA and RLHF; listed as an open baseline in the CMB paper. arXiv PDF authors at Macao Polytechnic University. [Macao Polytechnic University] [[Paper](https://arxiv.org/abs/2307.10512)] [[Code](https://github.com/Ivy0529/IvyGPT)]
- [*arXiv*] **DoctorGLM** Early open Chinese consultation model on ChatGLM-6B with LoRA/P-Tuning; a frequent 2023 Chinese medical baseline. [ShanghaiTech University, United Imaging Intelligence et al.] [[Paper](https://arxiv.org/abs/2304.01097)] [[Code](https://github.com/xionghonglin/DoctorGLM)]
- [*arXiv*] **DISC-MedLLM** Fudan’s Chinese consultation model combines rewritten conversations and knowledge graph questions on Baichuan-13B. [Fudan University] [[Paper](https://arxiv.org/abs/2308.14346)] [[Code](https://github.com/FudanDISC/DISC-MedLLM)] [[Model](https://huggingface.co/Flmc/DISC-MedLLM)] [[Dataset](https://huggingface.co/datasets/Flmc/DISC-Med-SFT)] [[Documentation](https://github.com/FudanDISC/DISC-MedLLM/blob/7e84ece91eb2eebcf0fef336b754510d3ac8c7bb/README.md)] [[Link](https://huggingface.co/Flmc/DISC-MedLLM/tree/c63decba7cb81129fba4157e1d2cc86eca3da44f)] [[Link](https://arxiv.org/abs/2308.14346v1)]
- [*arXiv*] **ClinicalGPT** BUPT clinical Chinese medical model (BLOOM-7B) fine-tuned on records, knowledge, exams, and multi-turn consults; a common CMB-era baseline. HF hosts a medicalai snapshot. [Beijing University of Posts and Telecommunications] [[Paper](https://arxiv.org/abs/2306.09968)] [[Model](https://huggingface.co/medicalai/ClinicalGPT-base-zh)]
- **ChatMed** ChatMed series of Chinese medical LLMs, including ChatMed-Consult trained on 500k+ online consultation dialogues. GitHub README cites Wei Zhu and Xiaoling Wang. [East China Normal University] [[Code](https://github.com/michael-wzhu/ChatMed)] [[Model](https://huggingface.co/michaelwzhu/ChatMed-Consult)]
- **ChatGLM-Med** HIT-SCIR ChatGLM-6B instruction-tuned on Chinese medical KGs, sharing data lineage with BenCao/HuaTuo; a frequent CMB baseline. [Harbin Institute of Technology] [[Code](https://github.com/SCIR-HI/Med-ChatGLM)]
- **CareGPT** Open Chinese medical LLM training stack (pretrain through DPO) with accompanying weights, often used to reproduce Chinese medical fine-tunes. [Macao Polytechnic University] [[Code](https://github.com/WangRongsheng/CareGPT)]

</details>


</details>

<details>
<summary>Closed Chinese medical products, no verified weights (4)</summary>

- **iFlytek Spark Medical** iFlytek Spark Medical X1, released in March 2025 and used in Xiaoyi. The reported tests draw on Xiaoyi, Zhiyi Assistant, and other real clinical settings. [iFlytek] [[Website](https://www.xunfeihealthcare.com/)] [[News](https://www.cn-healthcare.com/article/20250303/wap-content-585822.html)]
- **Ant Afu** On 5 July 2024, Alipay released a multimodal medical model at the World Artificial Intelligence Conference, built on Bailing and able to read medicines, reports, and images. [Ant Group] [[Website](https://www.antafu.com/)] [[Press](https://www.antgroup.com/news-media/press-releases/1720166400000)] [[News](https://www.antgroup.com/news-media/press-releases/1765785600000)]
- **Tencent Hunyuan Medical** Closed Tencent Health medical LLM on Hunyuan for QA, triage, records, and imaging; announced by Tencent Jarvis Lab, no public weights. [Tencent] [[Website](https://healthcare.tencent.com/)] [[News](https://healthcare.tencent.com/news/1603)]
- [*Sci China Life Sci*] **PanGu Drug Model** Closed Huawei Cloud / SIMM molecule foundation model (~1.7B small molecules) for property prediction, generation, and optimization; later used under Shuzhi Bencao. [Huawei Cloud, Shanghai Institute of Materia Medica, CAS] [[DOI](https://doi.org/10.1007/s11427-022-2239-y)] [[Website](https://www.huaweicloud.com/cases/pgyw.html)]

</details>

<details>
<summary>Kampo / Korean-medicine models and systems (1)</summary>

- **KAMPO LLM** Official site still live. Closed Kampo API from VARYTEX with the Japan Society for Oriental Medicine; page reports 97.4% (Pro) and 92.1% (Flash) on 471 specialist-training items. [VARYTEX, Japan Society for Oriental Medicine] [[Website](https://kampollm.varytex.co.jp/)]

</details>

<details>
<summary>Other Hugging Face sizes and GGUF (87)</summary>

- **Qwen Korean Medicine LoRA** · `public adapter` · `APACHE 2.0` — Qwen3.8-27B and Qwen4-35B-A3B each have two Korean medicine LoRA releases. Version 2 adds textbook prescriptions and herb questions and excludes variants and combinations of evalua… [[Qwen3.8-27B v2](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2)] [[Qwen3.8-27B v2](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2/tree/ef4250a3669809963ebdb996ce457e8705315354)] [[Qwen4-35B-A3B v2](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2)] [[Qwen4-35B-A3B v2](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2/tree/9f27f26bccffd39ea94f649551dff24e7e339a45)] [[Qwen3.8-27B v1](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora)] [[Qwen3.8-27B v1](https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora/tree/0e3e9212ba9e8c7690f21a4eb0247a92b0cb7179)] [[Qwen4-35B-A3B v1](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora)] [[Qwen4-35B-A3B v1](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora/tree/1a2824dfdbbc3260d896dcbf508eafd874ab5800)] [[Link](https://doi.org/10.5281/zenodo.25782961)] [[Link](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)]
- **MedGemma 2 Korean Medicine LoRA** · `public adapter` — These adapters pair with MedGemma 2 E4B and 26B-A4B and use the first Korean medicine training corpus. [[medgemma-2-26B-A4B-it v1](https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora)] [[medgemma-2-26B-A4B-it v1](https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora/tree/101722328d19fc0a613e860bcd791f1409cee497)] [[medgemma-2-E4B-it v1](https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora)] [[medgemma-2-E4B-it v1](https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora/tree/8ba710bcf325226acd16234a0ddf776939bfe552)] [[Link](https://doi.org/10.5281/zenodo.25782961)] [[Link](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)] [[Link](https://developers.google.com/health-ai-developer-foundations/terms)]
- **Gemma 4 Korean Medicine LoRA** · `public adapter` · `APACHE 2.0` — These Korean medicine LoRAs cover the 12B, 26B-A4B and 31B Gemma 4 base models. The 31B release includes both training versions. [[gemma-4-31B-it v2](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2)] [[gemma-4-31B-it v2](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2/tree/ba26dfa303b0d983cf70812573c168db76427dc6)] [[gemma-4-12B-it v1](https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora)] [[gemma-4-12B-it v1](https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora/tree/6e5b1d35446ac683672f07c63ed6693b92193457)] [[gemma-4-26B-A4B-it v1](https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora)] [[gemma-4-26B-A4B-it v1](https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora/tree/ccf69fcb21dd83c7d781f938ee12671af25bf356)] [[gemma-4-31B-it v1](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora)] [[gemma-4-31B-it v1](https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora/tree/46fe94af86cdc11b6810747cbe297e2062ebd0bc)] [[Link](https://doi.org/10.5281/zenodo.25782961)] [[Link](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)]
- **ZhiWei-TCM 0.8B** · `public weights` — ZhiWei 0.8B uses Qwen3.5-0.8B. It can run independently or propose tokens for another model. [[Model](https://huggingface.co/JayShen0507/ZhiWei-TCM-0.8B)] [[284b8111](https://huggingface.co/JayShen0507/ZhiWei-TCM-0.8B/tree/284b81117f8530d3eb0a55f626e0109fb12c8366)] [[ModelScope](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-0.8B)]
- **ZhiWei-TCM 27B** · `public weights` — Hugging Face lists two original ZhiWei 27B shards and five GGUF files. ModelScope lists 24 GGUF files, including split builds. The separate LoRA weights require Qwen3.5-27B. [[Model](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B)] [[GGUF](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF)] [[LoRA](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-LoRA)] [[aeaec0b3](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B/tree/aeaec0b323fe245a3104a6161f83dbb4f97f30d8)] [[def21db5](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-GGUF/tree/def21db586ea23de8fe6c78c0518747499c62de0)] [[9f485960](https://huggingface.co/JayShen0507/ZhiWei-TCM-27B-LoRA/tree/9f485960babd25e57eb0ae2c69a57350cca82d2d)] [[ModelScope 27B-GGUF](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-GGUF)] [[ModelScope 27B-LoRA](https://modelscope.cn/models/JayShen0507/ZhiWei-TCM-27B-LoRA)]
- **Korean medicine Qwen3.8-27B by cnupo23** · `files listed` · `APACHE 2.0` — The publisher merged a LoRA fine-tune into Qwen3.8-27B after training on 159,498 Korean medicine text pairs. The card reports validation loss. [[Model](https://huggingface.co/cnupo23/qwen3.8-27b-kiom)] [[Link](https://huggingface.co/Qwen/Qwen3.8-27B)] [[Link](https://huggingface.co/cnupo23/qwen3.8-27b-kiom/tree/be5bf572c032c24c84da9523902d6d2c4975f8db)]
- **Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029** · `public weights` — The publisher continued training an instruction model on TCM text and merged the added parameters. Vision weights remained frozen and no new instruction stage was reported. [[Model](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029)] [[7c660c17](https://huggingface.co/Xxiao2023/TCM-Qwen3.5-9B-Instruct-CPT-1029/tree/7c660c1793e1811a68bb2af4b121c442476af171)]
- **SHENNONG traditional medicine text models** · `public weights` — The authors report tuning the 1.5B model on 88,082 examples of traditional medicine and describe scoring limitations for a 200-question test. The smaller 0.5B release is separate. [[1.5B](https://huggingface.co/cptlight/shennong-1.5b-sft)] [[0.5B](https://huggingface.co/cptlight/shennong-0.5b-sft)] [[Code](https://github.com/cptlight/shennong)] [[GGUF · mradermacher](https://huggingface.co/mradermacher/shennong-1.5b-sft-GGUF/tree/d1960c43be020499279dab06b7cb674ff66da264)] [[6ace62d7](https://huggingface.co/cptlight/shennong-1.5b-sft/tree/6ace62d7ce633598dbdd49110a9f02daf290cd4e)] [[ad18af24](https://huggingface.co/cptlight/shennong-0.5b-sft/tree/ad18af24b54d314141cd65d0da64a3b486a42074)]
- **Han–Viet medical translation · Qwen3.6-27B with readings, v2** · `files listed` — The inference configuration adds character readings from hanviet.json. Unlisted characters remain unchanged. Both the source and its readings are supplied to the model. [[Model](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2)] [[Link](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/tree/9c43729001dc8c7cc0953544f3320fb03b7c5a92)] [[Link](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF-v2/blob/9c43729001dc8c7cc0953544f3320fb03b7c5a92/inference.json)]
- **Han–Viet medical translation · Qwen3.6-27B GGUF** · `files listed` — The configuration requests Vietnamese translations of classical texts, medicinal verses and modern Chinese with Sino-Vietnamese terminology. Q4_K_M and Q8_0 files are listed. [[Model](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF)] [[Link](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/tree/466f7654c290ccc31862cad6f0e483b19bd3ac70)] [[Link](https://huggingface.co/thuy99/Qwen3.6-27B-hanviet-yhct-GGUF/blob/466f7654c290ccc31862cad6f0e483b19bd3ac70/inference.json)]
- **TraceMed generation model and examples** · `public weights` — The repository provides Qwen3 generation weights, configuration and a chat template, with examples covering patterns, formula comparisons and multiple choice. [[Model](https://huggingface.co/GancaoDoctorAI/TraceMed)] [[bfef0147](https://huggingface.co/GancaoDoctorAI/TraceMed/tree/bfef0147608602d142c04a4b26cc178c6dfb1023)] [[Link](https://huggingface.co/GancaoDoctorAI/TraceMed/blob/bfef0147608602d142c04a4b26cc178c6dfb1023/config.json)]
- **Chinese materia medica Q&A LoRA for Qwen3-8B** · `public weights` — These rank-32 LoRA weights are configured for Unsloth’s 4-bit Qwen3-8B. A second release lists three merged GGUF builds. [[Model](https://huggingface.co/chenhaodev/tcm-qwen3-8b-lora)] [[GGUF](https://huggingface.co/chenhaodev/tcm-qwen3-8b-gguf)] [[b097e797](https://huggingface.co/chenhaodev/tcm-qwen3-8b-lora/tree/b097e797705988e444bfc87fc3427f69771f4c86)] [[9adbdffc](https://huggingface.co/chenhaodev/tcm-qwen3-8b-gguf/tree/9adbdffcd0dcdd08c472ec48e7e2c53e5ce306c4)]
- **TCM constitution and theory LoRA for Qwen3-8B** · `public adapter` — This project covers constitution classification and basic TCM theory. Its rank-16 LoRA weights are configured for Unsloth’s 4-bit Qwen3-8B. [[Model](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-lora)] [[fa4c5f11](https://huggingface.co/chenhaodev/tcm-constitution-qwen3-8b-lora/tree/fa4c5f11d5323bb9539db4457c924f31f2db9638)]
- **Tongue image LoRA for HuatuoGPT Vision** · `public adapter` — This tongue image project provides one set of fine-tuned weights for HuatuoGPT-Vision-7B. The training data, evaluation results and reuse terms remain unverified. [[Model](https://huggingface.co/wwabc/tongue-diagnosis-lora)] [[056c26e5](https://huggingface.co/wwabc/tongue-diagnosis-lora/tree/056c26e52d3d3156dedf705d1ab74d7b0fdedbd3)]
- **TCM-RM-Qwen3-8B reward model** · `public weights` — This Qwen3-8B reward model scores open-ended TCM-RobustSDT criteria without expert reference answers. The project documents the scoring rubrics. [[Model](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B)] [[Evaluation code](https://github.com/DYJG-research/TCM-RobustSDT)] [[Evaluation set](https://doi.org/10.6084/m9.figshare.33054974)] [[a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/tree/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e)] [[a465f7ff](https://huggingface.co/DYJG-research/TCM-RM-Qwen3-8B/blob/a465f7ff7f6e9edd8e61e9577022f81d6a639f1e/model.safetensors.index.json)]
- **Xinghe 1 for reasoning over the Huangdi Neijing** · `public weights` — The publisher reports three epochs and 195 steps on Qwen3.5-9B-Instruct. Full weights and three GGUF variants are listed separately. [[Model](https://huggingface.co/zsyjsld/Xinghe1-9B)] [[a95f92cd](https://huggingface.co/zsyjsld/Xinghe1-9B/tree/a95f92cde25846e3a5cf36fcb9c477499b406d83)] [[Link](https://huggingface.co/zsyjsld/Xinghe1-9B/blob/a95f92cde25846e3a5cf36fcb9c477499b406d83/config.json)] [[Link](https://huggingface.co/zsyjsld/Xinghe1-9B-GGUF)] [[7cd52867](https://huggingface.co/zsyjsld/Xinghe1-9B-GGUF/tree/7cd52867566636bc18f546c55154244430784e9d)] [[ModelScope](https://modelscope.cn/models/zsyjsld/Xinghe1-9B)]
- **Zhongjing-ACP role-specific LoRA weights** · `public weights` — This advance care planning project lists three rank-32 LoRA sets for an assistant, vignette generation and evaluation, all referencing Zhongjing-LLaMA-base. [[Model](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP)] [[9481d9b4](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/tree/9481d9b45fba9e5d707c918d3de6870484bc24ff)] [[1](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/assistant_zhongjing/adapter_config.json)] [[2](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/evaluator_zhongjing/adapter_config.json)] [[3](https://huggingface.co/Cassiopeia2026/Zhongjing-ACP/blob/9481d9b45fba9e5d707c918d3de6870484bc24ff/vignette_zhongjing/adapter_config.json)]
- **Tongue image classification file by somtamrich** · `public weights` — The title identifies tongue classification. The listing contains best_model.pt and minimal licence information. [[Model](https://huggingface.co/somtamrich/tcm-tongue-classification-model)] [[f0432348](https://huggingface.co/somtamrich/tcm-tongue-classification-model/tree/f0432348728c8197df8100cccee4ce85654e2216)]
- **BianCang Reasoner 7B by XenonAesir** · `public weights` — A third-party release with four listed shards. The card references two 7B instruction models from BianCang and Qwen2.5. [[Model](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B-Instruct)] [[a4283ce4](https://huggingface.co/XenonAesir/BianCang-Reasoner-7B-Instruct/tree/a4283ce4ff7d1034ef22c44e195c776bd2816f64)] [[ModelScope](https://modelscope.cn/models/XenonAesir/BianCang-Reasoner-7B-Instruct)]
- **TOM tongue segmentation checkpoint and desktop releases** · `files listed` — The listing includes a 48.5 MB TOM_S.pth checkpoint and separate Windows and macOS applications. The installers are not additional models. [[Model](https://huggingface.co/orangeshushu/TOM)] [[Link](https://huggingface.co/orangeshushu/TOM/tree/9d6d43fa5c65a138bd0e2d2aa41b411be0d3a3ee)] [[Project](https://github.com/orangeshushu/TOM-Tongue-Segmentation-Model)] [[Paper](https://doi.org/10.1016/j.eswa.2026.131499)]
- **Duoclieu ViT classifier with 104 labels** · `public weights` — This vision transformer lists 104 labels and one safetensors weight file. Its processor resizes images to 224 × 224 and applies rescaling and normalisation. [[Link](https://huggingface.co/Tunghoangtrung/Duoclieu)] [[Link](https://huggingface.co/Tunghoangtrung/Duoclieu/tree/f1d1be60b9295023c7e50e99398c7d905c125c12)] [[Link](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/config.json)] [[Link](https://huggingface.co/Tunghoangtrung/Duoclieu/blob/f1d1be60b9295023c7e50e99398c7d905c125c12/preprocessor_config.json)]
- **Qihuang AI LSAN model for Chinese medicine** · `public weights` — Label-specific attention model for Chinese medicine research. The repository provides PyTorch weights and vocabulary metadata. [[LSAN](https://huggingface.co/zw1223/qihuang-ai-model)] [[0d5c31d1](https://huggingface.co/zw1223/qihuang-ai-model/tree/0d5c31d17e80324dda58ba83e9d4aa6b6fb5e9a5)]
- **Dao1 (小道)** · `public weights` — Dao1 uses Qwen3-30B-A3B. Roughly 3 billion of its 30 billion parameters are active at a time. The release lists 13 weight shards. [[Model](https://huggingface.co/CMLM/Dao1-30b-a3b)] [[DOI](https://doi.org/10.57967/hf/7969)] [[931d8507](https://huggingface.co/CMLM/Dao1-30b-a3b/tree/931d85072cd42c9e002ff69eb5dc1a2adbe3dca3)]
- **Saffron Verify ConvNeXt for three image labels** · `public weights` — The 512 × 512 ConvNeXt distinguishes Lacha, Mogra and adulterated samples. Its reported 98.96% uses 192 augmented validation images derived from 41 originals. [[Link](https://huggingface.co/Arko007/saffron-verify-pretrained)] [[Link](https://huggingface.co/Arko007/saffron-verify-pretrained/tree/7f0437393cb7d6a0ea7df4c564c7861a2976e631)] [[Link](https://huggingface.co/Arko007/saffron-verify-pretrained/blob/7f0437393cb7d6a0ea7df4c564c7861a2976e631/README.md)]
- **Xinghe** · `public weights` — Xinghe 1.2 merges fine-tuned parameters into Qwen3.5-9B. The publisher also lists five GGUF files for different inference environments. [[Model](https://huggingface.co/zsyjsld/Xinghe1.2-9B)] [[GGUF](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF)] [[e2efac2f](https://huggingface.co/zsyjsld/Xinghe1.2-9B/tree/e2efac2f264a344c4f57d45853d478f958ef702f)] [[83ebe445](https://huggingface.co/zsyjsld/Xinghe1.2-9B-GGUF/tree/83ebe44589a4a849a039e57b453b87d02d379ffa)] [[ModelScope](https://modelscope.cn/models/zsyjsld/Xinghe1.2-9B)]
- **ABL-TCM experiment checkpoints** · `public weights` — The 24 parameter files span several models and ablations. Rescoring Tables 3–5 needs the authors’ corpus. [[Weights](https://huggingface.co/henry1211/ABL-TCM)] [[Code](https://github.com/Zshiner/ABL-TCM)] [[Paper](https://doi.org/10.1109/access.2024.3454278)] [[Link](https://huggingface.co/henry1211/ABL-TCM/blob/dbc371f1c834d6381716b88c6c7d1fa33b97c57d/README.md)] [[Link](https://github.com/Zshiner/ABL-TCM/blob/4e73dd776f5f716c52026aef84520a51ba8b854d/README.md)] [[dbc371f1](https://huggingface.co/henry1211/ABL-TCM/tree/dbc371f1c834d6381716b88c6c7d1fa33b97c57d)]
- **DeepPulse Embedding M3** · `public weights` — The BGE-M3 retrieval model has a mirror with the same listed weight digest and configuration. Count it once. A third party also provides one Q8_0 GGUF file. [[Model](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3)] [[a7e0fbfb](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3/tree/a7e0fbfb496b7153eab736184af8ee344e6faa8f)] [[Link](https://huggingface.co/PneumaAI/DeepPulse-Embedding-m3/blob/a7e0fbfb496b7153eab736184af8ee344e6faa8f/config.json)] [[GGUF 00c08828](https://huggingface.co/Merlinoz11/DeepPulse-Embedding-m3-Q8_0-GGUF/tree/00c088285c547b9188ddd3d6f6e58ec88e92de5c)] [[Link](https://huggingface.co/WangLong213/DeepPulse-Embedding-m3/tree/e9c0cb976139b259a6ab69edefdf4a1977fe3556)]
- **DeepPulse Embedding 0.6B** · `public weights` — The publisher fine-tuned Qwen3-Embedding-0.6B for retrieving medical passages. The configuration has a hidden size of 1,024. [[Model](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b)] [[3cc142bc](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b/tree/3cc142bc6acd063364e3d749fb822919544d33bb)] [[Link](https://huggingface.co/PneumaAI/DeepPulse-Embedding-0.6b/blob/3cc142bc6acd063364e3d749fb822919544d33bb/config.json)]
- **DeepPulse 80B Instruct and Thinking** · `public weights` — Instruct and Thinking each have 40 shards totaling 159,358,036,600 bytes per release. Their file identifiers differ. A third party lists 11 GGUF files for each. [[Instruct](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1)] [[Thinking](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1)] [[d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/tree/d042a278557ea3d84512cf39043c4defe4a42e39)] [[af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/tree/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce)] [[GGUF fb539fa1](https://huggingface.co/mradermacher/DeepPulse-80B-Thinking-V0.1-GGUF/tree/fb539fa18335c9a3fb86fd6e4986582af5fc0958)] [[GGUF 7cb55e90](https://huggingface.co/mradermacher/DeepPulse-80B-Instruct-V0.1-GGUF/tree/7cb55e90e555adf5529610014d8182ab2cc11eaf)] [[af26eafb](https://huggingface.co/PneumaAI/DeepPulse-80B-Thinking-V0.1/blob/af26eafbce9fbfd9ff0e6c10f2cf61a1ebb586ce/model.safetensors.index.json)] [[d042a278](https://huggingface.co/PneumaAI/DeepPulse-80B-Instruct-V0.1/blob/d042a278557ea3d84512cf39043c4defe4a42e39/model.safetensors.index.json)]
- **s1pitz ConvNeXt for 100 medicinal plant classes** · `public weights` — Labels pair scientific and common names. Class 0 is okra. The processor sets the shortest edge to 224 pixels. [[Link](https://huggingface.co/s1pitz/convnext-medicinal-plants)] [[Link](https://huggingface.co/s1pitz/convnext-medicinal-plants/tree/9a94ea6e858e8cc852f646c6779f2f2669dc22af)] [[Link](https://huggingface.co/s1pitz/convnext-medicinal-plants/blob/9a94ea6e858e8cc852f646c6779f2f2669dc22af/config.json)] [[Link](https://huggingface.co/s1pitz/convnext-medicinal-plants/blob/9a94ea6e858e8cc852f646c6779f2f2669dc22af/preprocessor_config.json)]
- **danielli2003/llama3.2-3b-tcm-sft** · `public weights` — The card names an Unsloth Llama-3.2-3B-Instruct base. Two weight shards totaling about 6.43 GB form a single checkpoint. [[Model](https://huggingface.co/danielli2003/llama3.2-3b-tcm-sft)] [[Link](https://huggingface.co/danielli2003/llama3.2-3b-tcm-sft/tree/78b81cc5ad6c494f8216eef8d167fdba500bd2ae)]
- **sijiasijia/TCM-rag-qwen2.5-7b** · `files listed` — The model card specifies Qwen2.5-7B-Instruct as the base. The roughly 323 MB weight update requires a matching copy of that base model. [[Model](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b)] [[Link](https://huggingface.co/sijiasijia/TCM-rag-qwen2.5-7b/tree/e939814d9f0cceda69c9650974f03ae381c2857f)]
- **NYCU Qwen3 Reranker for TCM-SD** · `public weights` — Reranks candidate syndromes for a case. The publisher lists 0.6B weights. The project shows a 4B training example, but we found no matching 4B release in that account. [[0.6B Reranker](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD)] [[Code](https://github.com/NYCU-CGI-LLM/TCMEmbeddingModel)] [[TCM-SD](https://github.com/Borororo/ZY-BERT)] [[3764c4b2](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Reranker-0.6B-TCM-SD/tree/3764c4b22f5b36316df7fa98701904de54e8c3af)]
- **NYCU Qwen3 Embedding for TCM-SD** · `public weights` — Embeds cases and syndrome descriptions for first-stage retrieval. The 0.6B release lists one weight file and the 4B release lists two shards. [[0.6B](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD)] [[4B](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD)] [[Code](https://github.com/NYCU-CGI-LLM/TCMEmbeddingModel)] [[TCM-SD](https://github.com/Borororo/ZY-BERT)] [[4ed7b94b](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-0.6B-TCM-SD/tree/4ed7b94b7fd008138022f665e36cf5aa43761582)] [[58ac8e56](https://huggingface.co/NYCU-CGI-LLM/Qwen3-Embedding-4B-TCM-SD/tree/58ac8e56d9f2e47dd203286eb0fdc1d139b46c4d)]
- **AYUSH Xception for seven medicinal plant labels** · `public weights` — The Xception classifier uses a 299-pixel input. Its seven leaf labels include ginger, turmeric and neem. [[Link](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier)] [[Link](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/tree/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8)] [[Link](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/blob/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8/README.md)] [[Link](https://huggingface.co/Tushansh/ayush-medicinal-plant-classifier/blob/4f2fd5f0bead7dcc9cf068c361c52bf36e1abaa8/config.json)]
- **Releer/Traditional_Chinese_Medicine_Agent** · `public source downloads` — The repository lists retrieval and application code for a Chinese medicine agent. No standalone model weights were identified in the file listing. [[Model](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent)] [[d7c8d36c](https://huggingface.co/Releer/Traditional_Chinese_Medicine_Agent/tree/d7c8d36c0ee776baae9670aab94e4639b6b7d056)]
- **Croaker3/Qwen3-4B-hwtcm-shennong** · `public weights` — The listing contains one Q4_K_M GGUF file of about 2.50 GB. Metadata identifies the Qwen3 architecture. Training data, evaluation and license remain unverified. [[Model](https://huggingface.co/Croaker3/Qwen3-4B-hwtcm-shennong)] [[Link](https://huggingface.co/Croaker3/Qwen3-4B-hwtcm-shennong/tree/fb4624cc1831a2a362dc43a8f2f8cda4018a49f8)]
- **catmeomeo ViT for 78 Vietnamese herbal labels** · `public weights` — All 78 Vietnamese labels match the Laimaimai listing in order. The weight identifiers differ. Test outputs separately. [[Link](https://huggingface.co/catmeomeo/herbal_identification)] [[Link](https://huggingface.co/catmeomeo/herbal_identification/tree/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d)] [[Link](https://huggingface.co/catmeomeo/herbal_identification/blob/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d/config.json)] [[Link](https://huggingface.co/catmeomeo/herbal_identification/blob/dbd0cbfeb9fe992f234ec95acbe6945ef2b88d6d/preprocessor_config.json)]
- **ZhongJing 3 1.5B V2 (CMLL)** · `mixed` — V2 is based on Qwen2.5-1.5B-Instruct. The original gated release and V2 each list two distinct weight shards. The DOI identifies the earlier release. [[1.5B V2](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2)] [[Earlier release DOI](https://doi.org/10.57967/hf/4751)] [[1.5B original](https://huggingface.co/CMLL/ZhongJing-3-1_5b)] [[GGUF · moonlitwolf](https://huggingface.co/moonlitwolf/ZhongJing-3-1_5b_V2-Q8_0-GGUF/tree/2ac1e6d84f56afc354b7ec7052a9a0e8cb2a4ac6)] [[fc631fd9](https://huggingface.co/CMLL/ZhongJing-3-1_5b_V2/tree/fc631fd976b195099905d86ff5707002bf4c1d9c)] [[5e6322c7](https://huggingface.co/CMLL/ZhongJing-3-1_5b/tree/5e6322c72fb85444f889d284631a2e30e114b512)]
- **Medicinal plant image classification · 300-class ResNet** · `public weights` — Both model listings point to the same weight file. The demo loads a different checkpoint, resizes the short edge to 256 and uses a 224-pixel centre crop for 300-way ResNet-50 class… [[TCMP CLS](https://huggingface.co/winycg/TCMP_CLS_MODEL)] [[TCM ResNet50d](https://huggingface.co/winycg/TCM-resnet50d)] [[Recognition demo](https://huggingface.co/spaces/winycg/TCMPRecognition)] [[Documentation](https://github.com/winycg/TCMP-300)] [[Companion resources](https://doi.org/10.6084/m9.figshare.29432726.v2)] [[Link](https://huggingface.co/spaces/winycg/TCMPRecognition/blob/204d8c4fdf8eb75b2456b1ec23b017d059b9d354/app.py)] [[645540e9](https://huggingface.co/winycg/TCMP_CLS_MODEL/tree/645540e930b37a6babd725a60d01d49a5c110a7d)] [[9b2ff5bc](https://huggingface.co/winycg/TCM-resnet50d/tree/9b2ff5bc6f86fa625557bf6890e9cc8749e76948)]
- **TCMquestion fine-tuning · Q8_0 GGUF** · `public weights` — The uploader reports adapting a DeepSeek 8B model with TCM instruction data. One Q8_0 file is listed. [[GGUF](https://huggingface.co/Jingfenglin/TCMquestion)] [[c6788cc2](https://huggingface.co/Jingfenglin/TCMquestion/tree/c6788cc26dbb372855a2ee0d91387944d2225e10)]
- **zhongyi315** · `public adapter` — The main directory lists about 168 MB of tuning parameters for DeepSeek-R1-Distill-Llama-8B. Three similarly named releases from the same account do not list weight files. [[Model](https://huggingface.co/yyxa9/zhongyi315)] [[LoRA](https://huggingface.co/yyxa9/zhongyi315/blob/6a2fa3df4c286fb4ac1936bb2d3af826b6d428ce/adapter_config.json)] [[zhongyi315-4](https://huggingface.co/yyxa9/zhongyi315-4/tree/a5b70fa5ad6db3091714b0ba7e0276303358b34c)] [[zhongyi315-3](https://huggingface.co/yyxa9/zhongyi315-3/tree/d2ecbf20619fdd643114cd86680393a3c9ec5c18)] [[zhongyi315-gguf](https://huggingface.co/yyxa9/zhongyi315-gguf/tree/815121557a17a7cc7f3741a527021c9c0569c784)] [[6a2fa3df](https://huggingface.co/yyxa9/zhongyi315/tree/6a2fa3df4c286fb4ac1936bb2d3af826b6d428ce)]
- **Three TCM fine-tuning releases for TAIDE** · `files listed` — Three releases require TAIDE-LX-8B-Chat. All are about 168 MB and have distinct file hashes. [[ALL](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL)] [[ALL](https://huggingface.co/AlinaTsai/taide_Llama-3.1-TAIDE-LX-8B-Chat_TCM_ALL/tree/19bc0ed0989f3ca16e44a865b1de08b45848cc07)] [[3](https://huggingface.co/AlinaTsai/Llama-3.1_8b_TCM_LLM_1000_TEST)] [[3](https://huggingface.co/AlinaTsai/Llama-3.1_8b_TCM_LLM_1000_TEST/tree/f77047418e785a2a58bc91bcceb853c4f8976a85)] [[2](https://huggingface.co/AlinaTsai/TCM_LLM_1000_TEST_model)] [[2](https://huggingface.co/AlinaTsai/TCM_LLM_1000_TEST_model/tree/cd7aaabe99e1bc716feee9b758c384ef76c17bcc)]
- **Zhongyi Zhengli · LoRA weights for Qwen2.5-3B-Instruct** · `public adapter` — The root directory lists roughly 240 MB of fine-tuned weights for Qwen2.5-3B-Instruct. A training checkpoint is also listed. [[Model](https://huggingface.co/yyxa9/zhongyizhengliu)] [[Link](https://huggingface.co/yyxa9/zhongyizhengliu/tree/244db96c908f1e1aaa86f175c57983fa67594e32)]
- **Zhongyi Zhengli · Qwen2.5-3B model shards** · `files listed` — The card describes a TCM fine-tune of Qwen2.5-3B-Instruct. Two model shards total about 6.17 GB. Output equivalence with the author’s smaller LoRA release has not been established. [[Model](https://huggingface.co/yyxa9/zhongyizhengliu2)] [[Link](https://huggingface.co/yyxa9/zhongyizhengliu2/tree/305e08518fafceca93e3842490de253f54df73f2)]
- **AttenUNet tongue segmentation** · `public weights` — Segments the tongue region in photographs. Both releases list the architecture and weights. The YC split example names file 29, while its repository lists only file 25. [[AttenUNet](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet)] [[YC split](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split)] [[c661223d](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet/tree/c661223d740e702d4d8a7e749e58a48ec2e19a83)] [[768482cc](https://huggingface.co/Jiahao123/tongue_segmentation_attenunet_YC_split/tree/768482cc868c04a9b9acbeed24768835a4294d00)]
- **zyc-zju/TCM-1.5B-GRPO** · `public weights` — The card names Qwen2.5-1.5B-Instruct as the base and includes a GRPO training tag. The listing has one weight file of about 3.09 GB. [[Model](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO)] [[Link](https://huggingface.co/zyc-zju/TCM-1.5B-GRPO/tree/a8cae73b84f978b1779691edba9649ce321cc642)]
- **DeepSeek-R1-Distill-Qwen-7B with ShenNong instruction data** · `public weights` — The main release names the ShenNong instructions. Both versions list four PyTorch shards and separate fine-tuned weights for 4-bit DeepSeek-R1-Distill-Qwen-7B. [[Model](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM)] [[Training data](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset)] [[7B -50](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM-50)] [[GGUF](https://huggingface.co/mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF)] [[46c81e80](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM/tree/46c81e80481ed4455ebdc7e1d7d01308d49fdebc)] [[e9cf928c](https://huggingface.co/jasonXT/DeepSeek-R1-Qwen-7B-TCM-50/tree/e9cf928cbe4a0a745bfedc1c8f2d22a8624b11d0)] [[8687ae42](https://huggingface.co/mradermacher/DeepSeek-R1-Qwen-7B-TCM-GGUF/tree/8687ae422d6d394ff9c2a494855e6f9bec1bd415)]
- **BERT classifier for routing Chinese medicine questions** · `public weights` — The author describes routing Chinese medicine questions to databases with Chinese BERT. About 409 MB of weights are listed. [[Model](https://huggingface.co/XiaoEnn/tcm_RouterModel)] [[Link](https://huggingface.co/XiaoEnn/tcm_RouterModel/tree/f1c43e569dfaa789e91f455eca0baa2ff11f179c)]
- **ZhongjingGPT1 13B merged release by CMLL** · `gated` — The gated CMLL release lists 15 BF16 shards and a Baichuan configuration. Its tokenizer file matches CMLM’s 13B listing. The exact delta used in the merge remains unverified. [[13B merge](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge)] [[CMLM LoRA](https://huggingface.co/CMLM/ZhongjingGPT1_13B)] [[a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c)] [[305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91)]
- **GGUF files for the third-party DeepSeek-R1-MedChatZH model** · `public weights` — mradermacher lists 12 GGUF files made from the model published by tain198127. The directory includes multiple quantisation levels and F16. [[Link](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF)] [[Link](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/tree/caa90a4cf961361075affb8ae569c2cde3fd22ac)] [[Link](https://huggingface.co/mradermacher/DeepSeek-R1-DeepSeek-R1-MedChatZH-GGUF/blob/caa90a4cf961361075affb8ae569c2cde3fd22ac/README.md)]
- **DeepSeek-R1-DeepSeek-R1-MedChatZH by tain198127** · `public weights` — The publisher names a four-bit DeepSeek-R1-Distill-Llama-8B build as the base. The directory lists four PyTorch shards and a separate set of fine-tuning parameters. [[Link](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH)] [[Link](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/tree/d245e58af8028d2ca3a6530e92dc04e1242c5b9a)] [[Link](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/blob/d245e58af8028d2ca3a6530e92dc04e1242c5b9a/README.md)] [[Link](https://huggingface.co/tain198127/DeepSeek-R1-DeepSeek-R1-MedChatZH/blob/d245e58af8028d2ca3a6530e92dc04e1242c5b9a/config.json)]
- **TCM-m3 retrieval encoder** · `public weights` — This encoder supports first-stage retrieval of TCM passages. The same publisher provides a separate reranker for the retrieved shortlist. [[Model](https://huggingface.co/cduoduo/TCM-m3)] [[Retrieval data](https://huggingface.co/datasets/cduoduo/TCM-m3-SFT-dataset)] [[Reranker](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3)] [[09aba1cb](https://huggingface.co/cduoduo/TCM-m3/tree/09aba1cbd3adaa108004e2b86ec30a7cbe1de6ff)]
- **TCM-Rerank-v2-m3** · `public weights` — This model reorders retrieved TCM passages. Compare results before and after reranking the TCM-m3 shortlist. Training details on the model card are sparse. [[Model](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3)] [[Reranking data](https://huggingface.co/datasets/cduoduo/TCM-Rerank-v2-m3-SFT-dataset)] [[Encoder](https://huggingface.co/cduoduo/TCM-m3)] [[9f71792e](https://huggingface.co/cduoduo/TCM-Rerank-v2-m3/tree/9f71792ed48bc43441ab7dcd3486c072e18cad4a)]
- **Baize TCM language model** · `public weights` — The publisher provides 16-bit and 4-bit releases for each of V1, V2 and V3. Compare quantisation within a generation and check training data terms separately. [[Model](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model)] [[8B-16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit)] [[V3 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit)] [[V2 · 16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit)] [[V2 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit)] [[V1 · 16bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit)] [[V1 · 4bit](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit)] [[7520dc08](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model/tree/7520dc083543cc1eab851cfed61e70d0a89df03e)] [[37b71b7a](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-16bit/tree/37b71b7aa8ff309b148fccd8803028b7b3a435f8)] [[7b15a268](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V3-4bit/tree/7b15a2683f7a0eb2ae99b09c48c7db4e2d33a3db)] [[38e38f6b](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-16bit/tree/38e38f6b4fd9e38e09bffbc91b4129713d7b2532)] [[f37afea3](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V2-4bit/tree/f37afea3e4961a286d706c1b77cab33da1b1c937)] [[7ea983ed](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-16bit/tree/7ea983ed794dcdd9d1af4f1a73b3043d166fd14c)] [[40ac0af7](https://huggingface.co/DigitalIntelligenceCenter-of-ICMM/Baize-Traditional-Chinese-Medicine-Large-Language-Model-V1-4bit/tree/40ac0af787b47b1b626167632cc20e01e21f4bd4)] [[GGUF f8599a2b](https://huggingface.co/mradermacher/Baize-Traditional-Chinese-Medicine-Large-Language-Model-GGUF/tree/f8599a2bb09bca92e897ba878bb52b7fdfccfdd8)]
- **ZhongJingGPT 13B and ZhongJing 2 1.8B** · `mixed` — The gated 13B release supplies a 1.67 MB delta for Baichuan2-13B-Chat. The 1.8B release uses Qwen1.5-1.8B-Chat. Three listings share the same 1.8B delta. [[ZhongjingGPT1_13B](https://huggingface.co/CMLM/ZhongjingGPT1_13B)] [[ZhongJing-2-1.8B](https://huggingface.co/CMLM/ZhongJing-2-1_8b)] [[CMLL 13B merge](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge)] [[yanderong · 1.8B](https://huggingface.co/yanderong/ZhongJing-2-1_8b/tree/e784380badf95bab4c1a8136de28aad3f6f49b91)] [[gptgreatwall · 1.8B](https://huggingface.co/gptgreatwall/ZhongJing-2-1_8b/tree/b0121b0d1289f9bc75b5e48ac56bc406e5be79e4)] [[Documentation](https://github.com/pariskang/CMLM-ZhongJing)] [[13B DOI](https://doi.org/10.57967/hf/4831)] [[305d040d](https://huggingface.co/CMLM/ZhongjingGPT1_13B/tree/305d040d71bb401682c3464339f3d2bed8733d91)] [[4174d275](https://huggingface.co/CMLM/ZhongJing-2-1_8b/tree/4174d2755677b5fb3f9339ba6a31cb31d8f4052e)] [[a96f8540](https://huggingface.co/CMLL/ZhongjingGPT1_13B_merge/tree/a96f8540b7d23a7c72e66ded2b534a065577864c)] [[1.8B  DOI](https://doi.org/10.57967/hf/2548)]
- **ShizhenGPT** · `public weights` — Five publisher releases. For two third-party VL mirrors all four 7B and fourteen 32B weight shard names and LFS identifiers match the original releases. [[7B-LLM](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM)] [[7B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL)] [[7B-Omni](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni)] [[32B-LLM](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM)] [[32B-VL](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL)] [[e6b41ad7](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-LLM/tree/e6b41ad7a2badb3754ca1f86d6941de77c367847)] [[f3a2f098](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-VL/tree/f3a2f0985690c69f2cf60aca49f180c1da783541)] [[eba6bb64](https://huggingface.co/FreedomIntelligence/ShizhenGPT-7B-Omni/tree/eba6bb64df2712c856a4b905e4fa4835eb558e4d)] [[770d8762](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-LLM/tree/770d87629a28661e9416de28e94d6ff96479f954)] [[c31c8dc0](https://huggingface.co/FreedomIntelligence/ShizhenGPT-32B-VL/tree/c31c8dc075f0dd8c6eaa53f51406a6b42357595c)]
- **BianCang** · `public weights` — BianCang offers base and instruction releases for Qwen2 7B and Qwen2.5 7B and 14B. All 28 weight shards match by name, size and SHA-256 across the two platforms. [[Qwen2.5-7B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct)] [[Qwen2.5-14B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct)] [[Qwen2-7B](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B)] [[Qwen2-7B-Instruct](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct)] [[Qwen2.5-7B](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B)] [[Qwen2.5-14B](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B)] [[cd3e8614](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B-Instruct/tree/cd3e86142ed04a6d2d40b262e8bf36c3c3b267bc)] [[78359910](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B-Instruct/tree/78359910883acb5e87779cccf5c31bb9c63625f7)] [[abf08a86](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B/tree/abf08a86ac938bc6936e86568dbff6dc66868bd3)] [[8dac5892](https://huggingface.co/QLU-NLP/BianCang-Qwen2-7B-Instruct/tree/8dac58922a449ce100c8a40d907f5fc8f73836b4)] [[48819bd7](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-7B/tree/48819bd7671b6733cb6d3c44a141057cf96ed194)] [[2a815e1b](https://huggingface.co/QLU-NLP/BianCang-Qwen2.5-14B/tree/2a815e1b15d6dc6b3030e56750d75c632786541a)] [[ModelScope Qwen2-7B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2-7B-Instruct)] [[ModelScope Qwen2.5-7B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-7B-Instruct)] [[ModelScope Qwen2.5-7B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-7B)] [[ModelScope Qwen2-7B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2-7B)] [[ModelScope Qwen2.5-14B-Instruct](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-14B-Instruct)] [[ModelScope Qwen2.5-14B](https://modelscope.cn/models/QLUNLP/BianCang-Qwen2.5-14B)]
- **TCMConverse-14B-SFT** · `public weights` — Qwen2.5-14B-Instruct fine-tuned for TCM conversations, with 8 weight shards. The authors report using the full TCM_19W dataset. Only a subset is linked publicly. [[Model](https://huggingface.co/cduoduo/TCMConverse-14B-SFT)] [[Training subset](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[44278094](https://huggingface.co/cduoduo/TCMConverse-14B-SFT/tree/442780948f0443195693661ad77431880020654b)]
- **TCMConverse-7B-SFT** · `public weights` — Qwen2.5-7B-Instruct fine-tuned for TCM conversations, with 4 weight shards. The authors report using the full TCM_19W dataset. Only a subset is linked publicly. [[Model](https://huggingface.co/cduoduo/TCMConverse-7B-SFT)] [[Training subset](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[eebb5bd7](https://huggingface.co/cduoduo/TCMConverse-7B-SFT/tree/eebb5bd7647dd314e1f6d7e41730bfa3e30f7a57)]
- **TCMConverse-4B-SFT** · `public weights` — Qwen1.5-4B-Chat fine-tuned on TCM_19W. The SFT release lists two shards. Only part of the training data is linked. [[Model](https://huggingface.co/cduoduo/TCMConverse-4B-SFT)] [[Training subset](https://huggingface.co/datasets/cduoduo/TCM_19W_DataSet-SFT)] [[DPO notes](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-DPO-Alignment)] [[PPO notes](https://huggingface.co/cduoduo/TCMConverse-4B-SFT-PPO-MultiReward-Alignment)] [[5797aa82](https://huggingface.co/cduoduo/TCMConverse-4B-SFT/tree/5797aa82c8e0a6f83d1d36cef754fa8cfbcce761)]
- **ViT-384 for tongue features** · `public weights` — Three distinct checkpoints classify tongue cracks, red dots and tooth marks. The two segmented-image variants use ViT Base patch 16 and Large patch 32. [[ViT-384](https://huggingface.co/e1010101/vit-384-tongue-image)] [[ViT Base 16 · augmented](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented)] [[ViT Large 32](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented)] [[Related images](https://huggingface.co/datasets/e1010101/tongue-images-384)] [[ec543434](https://huggingface.co/e1010101/vit-384-tongue-image/tree/ec543434385f545b1a22fc89fbad8d4abbd1105a)] [[ce2bc43c](https://huggingface.co/e1010101/vit-384-tongue-image-segmented-augmented/tree/ce2bc43cd31e6c7bbe614ae730517ba655109d55)] [[3203aca9](https://huggingface.co/e1010101/vit-384-large-patch-tongue-image-segmented/tree/3203aca91c6bc4ec3e43d1805896764868de3f94)]
- **dima806 ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Amla and Curry. [[Link](https://huggingface.co/dima806/medicinal_plants_image_detection)] [[Link](https://huggingface.co/dima806/medicinal_plants_image_detection/tree/ee9577b422c1e26c2db18b010572cfea6db66d6c)] [[Link](https://huggingface.co/dima806/medicinal_plants_image_detection/blob/ee9577b422c1e26c2db18b010572cfea6db66d6c/config.json)] [[Link](https://huggingface.co/dima806/medicinal_plants_image_detection/blob/ee9577b422c1e26c2db18b010572cfea6db66d6c/preprocessor_config.json)]
- **ElonYi/Qwen2.5-7B-zhongyi** · `public weights` — This revision lists one weight update and four GGUF variants at BF16, Q4_K_M, Q5_K_M and Q8_0. The declared base is an Unsloth four-bit Qwen2.5-7B release. [[Model](https://huggingface.co/ElonYi/Qwen2.5-7B-zhongyi)] [[Link](https://huggingface.co/ElonYi/Qwen2.5-7B-zhongyi/tree/1acb0083f65016ce8109747dc2ae4cb895dadc2c)]
- **Laimaimai ViT for 78 Vietnamese herbal labels** · `public weights` — The 78-class configuration puts 78_Cam_thao_day at zero-based index 74. The final three labels from the 77-class table each move one place. [[Link](https://huggingface.co/Laimaimai/herbal_identification)] [[Link](https://huggingface.co/Laimaimai/herbal_identification/tree/d96f404b9cedeb227af3eb4215ce5c2a464c4313)] [[Link](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/config.json)] [[Link](https://huggingface.co/Laimaimai/herbal_identification/blob/d96f404b9cedeb227af3eb4215ce5c2a464c4313/preprocessor_config.json)]
- **ShangHanLun Llama 3.1 fine-tuning and two GGUF files** · `public weights` — One release lists a rank-16 LoRA file and F16 and Q4_K_M GGUF files. The configuration points to a four-bit Llama 3.1 8B Instruct base. [[Model](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun)] [[f3461c2e](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/tree/f3461c2ec4810797e560de94f37df7277e92ae4d)] [[1](https://huggingface.co/Huanghaonan88/Llama-3.1-8B-bnb-4bit-ShangHanLun/blob/f3461c2ec4810797e560de94f37df7277e92ae4d/adapter_config.json)]
- **TCM FAQ releases and a multistage fine-tune** · `files listed` — The FAQ releases rely on Qwen1.5 and Llama 3.1. A third release is labelled multistage. Check the exact base and instruction variant. [[Qwen](https://huggingface.co/soaring0616/tcm_faq_data_ZJmodel1)] [[Qwen](https://huggingface.co/soaring0616/tcm_faq_data_ZJmodel1/tree/5b215b0a71c59b07dd1675df4d62f3f1790b1f10)] [[Llama](https://huggingface.co/soaring0616/tcm_faq_data_model1)] [[Llama](https://huggingface.co/soaring0616/tcm_faq_data_model1/tree/2a1df8359006cf1d271b88223c85383705a8178c)] [[Link](https://huggingface.co/soaring0616/tcm_ft_model_unsloth_multistage2)] [[Link](https://huggingface.co/soaring0616/tcm_ft_model_unsloth_multistage2/tree/8c9695545bce076881015b9ff4324a3e4fd9a280)]
- **LongLe3102000 v3 ViT for 77 Vietnamese herbal labels** · `public weights` — The v3 model preserves the order of all 77 labels from another classifier under the same account. The weight identifiers differ. Both expect 224 × 224 images. [[Link](https://huggingface.co/LongLe3102000/herbal_identification_v3)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification_v3/tree/9cda562f92798c6772db41681baaab13cf9f8b4d)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification_v3/blob/9cda562f92798c6772db41681baaab13cf9f8b4d/config.json)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification_v3/blob/9cda562f92798c6772db41681baaab13cf9f8b4d/preprocessor_config.json)]
- **LongLe3102000 ViT for 77 Vietnamese herbal labels** · `public weights` — This ViT uses 77 Vietnamese herbal labels and resizes images to 224 × 224. Zero-based output 74 maps to 7_Can_khuong. [[Link](https://huggingface.co/LongLe3102000/herbal_identification)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification/tree/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/config.json)] [[Link](https://huggingface.co/LongLe3102000/herbal_identification/blob/3a00bc5f6cec0226f180409c9dcb6a46fd8f5928/preprocessor_config.json)]
- **A medicinal plant ViT with a non-plant label** · `public weights` — The ViT has 41 outputs, including Not_a_plant at zero-based index 32. Keep this label separate when counting plants. [[Link](https://huggingface.co/funkepal/vit-medicinal-plant-finetune)] [[Link](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/tree/fdefbffedb6798b982684e8a67d55a87957c13e6)] [[Link](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/blob/fdefbffedb6798b982684e8a67d55a87957c13e6/README.md)] [[Link](https://huggingface.co/funkepal/vit-medicinal-plant-finetune/blob/fdefbffedb6798b982684e8a67d55a87957c13e6/config.json)]
- **ZhongJing 2 releases by CMLL** · `public weights` — The 1.8B releases include merged, 4-bit and GGUF options. Two 0.5B LoRA releases require Qwen1.5-0.5B-Chat and have different top-level adapter files. [[1.8B merge](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge)] [[1.8B 4bit](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit)] [[0.5B LoRA](https://huggingface.co/CMLL/ZhongJing-2-0_5b1)] [[1.8B GGUF](https://huggingface.co/CMLL/ZhongJing-2-1_8b-GGUF)] [[0.5B LoRA 2](https://huggingface.co/CMLL/ZhongJing-2-0_5b2)] [[30c199d4](https://huggingface.co/CMLL/ZhongJing-2-0_5b1/tree/30c199d4897681c310ae85f94a25567e1a4e6dde)] [[5561d3ab](https://huggingface.co/CMLL/ZhongJing-2-0_5b2/tree/5561d3aba3e0acbbd829710c06a5f8b9f759b1dd)] [[bd470f93](https://huggingface.co/CMLL/ZhongJing-2-1_8b-4bit/tree/bd470f933958954fcfb8fcc631fd6285171da8ec)] [[e04f3c82](https://huggingface.co/CMLL/ZhongJing-2-1_8b-merge/tree/e04f3c823353953f7cd3225624dc8d4dba016fd5)] [[dd034b05](https://huggingface.co/CMLL/ZhongJing-2-1_8b-GGUF/tree/dd034b056cdf8b146d09ee290677ef6679218bee)]
- **HWTCMNER for Chinese medical entities** · `public weights` — The model identifies sources, formulas, patterns, diseases, symptoms and herbs. Its configuration has 12 beginning or inside labels and one outside label. [[Model](https://huggingface.co/Monor/hwtcmner)] [[d61d95ac](https://huggingface.co/Monor/hwtcmner/tree/d61d95ac41ef68d455a0571ac7d6b96dbb6f7299)] [[Link](https://huggingface.co/Monor/hwtcmner/blob/d61d95ac41ef68d455a0571ac7d6b96dbb6f7299/config.json)]
- **hareeshr ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Amla and Curry. [[Link](https://huggingface.co/hareeshr/medicinal_plants_image_detection)] [[Link](https://huggingface.co/hareeshr/medicinal_plants_image_detection/tree/237c5204982511aee0b17bf7adfc307078551f6f)] [[Link](https://huggingface.co/hareeshr/medicinal_plants_image_detection/blob/237c5204982511aee0b17bf7adfc307078551f6f/config.json)] [[Link](https://huggingface.co/hareeshr/medicinal_plants_image_detection/blob/237c5204982511aee0b17bf7adfc307078551f6f/preprocessor_config.json)]
- **AK1818 ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Amla and Curry. [[Link](https://huggingface.co/AK1818/medicinal_plants_image_detection)] [[Link](https://huggingface.co/AK1818/medicinal_plants_image_detection/tree/6ef3bac3bd22a9457ee6dc22a713977687d73bbf)] [[Link](https://huggingface.co/AK1818/medicinal_plants_image_detection/blob/6ef3bac3bd22a9457ee6dc22a713977687d73bbf/config.json)] [[Link](https://huggingface.co/AK1818/medicinal_plants_image_detection/blob/6ef3bac3bd22a9457ee6dc22a713977687d73bbf/preprocessor_config.json)]
- **medchatzh** · `public weights` — The authors list Safetensors and PyTorch weight files of about 14 GB each. Choose the format supported by your loader. [[medchatzh](https://huggingface.co/tyang816/MedChatZH)] [[Code](https://github.com/tyang816/MedChatZH)] [[Related paper](https://pubmed.ncbi.nlm.nih.gov/38503097/)] [[GGUF](https://huggingface.co/mradermacher/MedChatZH-GGUF)] [[7f285beb](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab)] [[bb7b8708](https://huggingface.co/mradermacher/MedChatZH-GGUF/tree/bb7b87081c935615cdae5dc896058bfa5f818c96)]
- **TCMChat** · `public weights` — ZJUFanLab stores its TCMChat checkpoints in separate pretrain and sft folders. Record both the repository revision and the selected directory. [[TCMChat-600k](https://huggingface.co/ZJUFanLab/TCMChat-600k)] [[fe48b065](https://huggingface.co/ZJUFanLab/TCMChat-600k/tree/fe48b0658edca575ffac004d7de18b9883a8d59d)]
- **Lingdan** · `public weights` — The original Lingdan 13B base and prescription models each have three weight shards. A third party lists twelve base GGUF files and eleven prescription GGUF files. [[Lingdan-13B-Base](https://huggingface.co/TCMLLM/Lingdan-13B-Base)] [[Lingdan-13B-PR](https://huggingface.co/TCMLLM/Lingdan-13B-PR)] [[Code](https://github.com/TCMAI-BJTU/LingdanLLM)] [[13B  GGUF](https://huggingface.co/mradermacher/Lingdan-13B-PR-GGUF/tree/f29d330eca0acb7d2b6036405e3b68a1e0f2ce11)] [[13B  GGUF](https://huggingface.co/mradermacher/Lingdan-13B-Base-GGUF/tree/554ef29e665742ad61737a9392ab4643b9843c9a)] [[eba50541](https://huggingface.co/TCMLLM/Lingdan-13B-Base/tree/eba505414b932dcac1c4060c4dd08fe14b7ca759)] [[cc7e1c0f](https://huggingface.co/TCMLLM/Lingdan-13B-PR/tree/cc7e1c0fd159b5e143cd9f46c3b9fa34f12662fd)]
- **ChatTCM-7B-SFT** · `public weights` — SylvanL fine-tuned its ChatTCM pretrained release on instructions. The repository lists four weight shards and identifies a separate dataset. [[Model](https://huggingface.co/SylvanL/ChatTCM-7B-SFT)] [[af1efcad](https://huggingface.co/SylvanL/ChatTCM-7B-SFT/tree/af1efcad5902405f98a062734ee9f1cf5b4ebebe)]
- **ChatTCM** · `public weights` — SylvanL continued pretraining from Qwen2-7B-Instruct. The release lists six weight shards and has a separate instruction-tuned successor. [[ChatTCM-7B-Pretrain](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain)] [[a3257079](https://huggingface.co/SylvanL/ChatTCM-7B-Pretrain/tree/a3257079370fea7ac3c7743a1490b457411d6d71)]
- **rahulgawade ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Aloevera and Jackfruit. [[Link](https://huggingface.co/rahulgawade/medicinal_plants_image_detection)] [[Link](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/tree/f7f1a71fc10d89986dcbb0542cd63f02556aa467)] [[Link](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/blob/f7f1a71fc10d89986dcbb0542cd63f02556aa467/config.json)] [[Link](https://huggingface.co/rahulgawade/medicinal_plants_image_detection/blob/f7f1a71fc10d89986dcbb0542cd63f02556aa467/preprocessor_config.json)]
- **tayyab786 ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Doddpathre and Arali. [[Link](https://huggingface.co/tayyab786/medicinal_plants_image_detection)] [[Link](https://huggingface.co/tayyab786/medicinal_plants_image_detection/tree/37da1953167166f29319bbfb36ae5fe97e7ff254)] [[Link](https://huggingface.co/tayyab786/medicinal_plants_image_detection/blob/37da1953167166f29319bbfb36ae5fe97e7ff254/config.json)] [[Link](https://huggingface.co/tayyab786/medicinal_plants_image_detection/blob/37da1953167166f29319bbfb36ae5fe97e7ff254/preprocessor_config.json)]
- **Ayush7871 ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Jackfruit and Ashoka. [[Link](https://huggingface.co/Ayush7871/medicinal_plants_image_detection)] [[Link](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/tree/009da15aa78eb1fbe066bad13d359797dbbc5acc)] [[Link](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/blob/009da15aa78eb1fbe066bad13d359797dbbc5acc/config.json)] [[Link](https://huggingface.co/Ayush7871/medicinal_plants_image_detection/blob/009da15aa78eb1fbe066bad13d359797dbbc5acc/preprocessor_config.json)]
- **Hom-ksd ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Doddapatre and Ganike. [[Link](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection)] [[Link](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/tree/baeb2cd857f199e8aa9d866024c3f98421c1e195)] [[Link](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/blob/baeb2cd857f199e8aa9d866024c3f98421c1e195/config.json)] [[Link](https://huggingface.co/Hom-ksd/medicinal_plants_image_detection/blob/baeb2cd857f199e8aa9d866024c3f98421c1e195/preprocessor_config.json)]
- **JanR317 ViT with 99 medicinal plant labels** · `public weights` — This 224 × 224 ViT assigns Ginger to 0 and includes all 52 names in the smaller dima806 vocabulary. [[Link](https://huggingface.co/JanR317/medicinal_plants_image_detection)] [[Link](https://huggingface.co/JanR317/medicinal_plants_image_detection/tree/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe)] [[Link](https://huggingface.co/JanR317/medicinal_plants_image_detection/blob/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe/config.json)] [[Link](https://huggingface.co/JanR317/medicinal_plants_image_detection/blob/395a9c1d8c2e51008ba10ab3134c0c9c1952f8fe/preprocessor_config.json)]
- **yadnyeshkhotre2001 ViT for 52 medicinal plant labels** · `public weights` — This ViT takes 224 × 224 images. Indices 0 and 1 denote Ashwagandha and Basale. [[Link](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection)] [[Link](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/tree/b3a412b42733fddf935f62f4d60f1775ef12c1a0)] [[Link](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/blob/b3a412b42733fddf935f62f4d60f1775ef12c1a0/config.json)] [[Link](https://huggingface.co/yadnyeshkhotre2001/medicinal_plants_image_detection/blob/b3a412b42733fddf935f62f4d60f1775ef12c1a0/preprocessor_config.json)]
- **Image classifier with five Chinese materia medica examples** · `public weights` — The model card shows examples labelled baihe, dangshen, gouqi, huaihua and jinyinhua. It lists classification weights but gives no train and test split. [[Model](https://huggingface.co/Bazaar/cv_chinese_medicine_classification)] [[435fc3bc](https://huggingface.co/Bazaar/cv_chinese_medicine_classification/tree/435fc3bcef355f141e25d6ee00ef847be8d888b8)]
- **ShenNong-TCM-LLM** · `files listed` — The rank-16 LoRA weights are configured for Chinese-LLaMA-Alpaca-Plus-LoRA-7B. The model card describes how the ShenNong v0. [[ShenNong-TCM-LLM](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM)] [[Training data](https://huggingface.co/datasets/michaelwzhu/ShenNong_TCM_Dataset)] [[e2c08ef3](https://huggingface.co/michaelwzhu/ShenNong-TCM-LLM/tree/e2c08ef328a1b965ac7058cb60f44479e5e732ef)]

</details>

[Third-party GGUF conversions by source model](wiki/Models.md#gguf-conversions)


</details>

<a name="papers"></a>
<details>
<summary>Papers</summary>


Methods, evaluations, systems, and key TCM papers (named domain LLMs live under Open models). Full list of 2861 papers is on [Wiki · Papers](wiki/Papers.md) and searchable on the [project page](https://tcmlm.cn/).

- **Agents** (30)
- **Multimodal** (183)
- **RAG / knowledge graphs** (143)
- **Prescription** (278)
- **Extraction / PLM** (35)
- **Evaluation** (192)
- **Platforms / tools** (51)
- **Other methods** (632)
- **Before LLMs** (1317)


</details>

<a name="datasets"></a>
<details>
<summary>Datasets</summary>


Full list of 758 datasets is on [Wiki · Datasets](wiki/Datasets_EN.md) and [Wiki · Benchmarks](wiki/Benchmarks.md), also searchable on the [project page](https://tcmlm.cn/).

- **By category**: Curated lists (206) · Formula / extract databases (73) · Clinical structured / prescription sets (30) · General Chinese medical data (19) · East Asian traditional medicine (246) · Books / pretraining corpora (31) · Benchmarks (62) · Exam datasets (14) · Instruction / dialogue datasets (25) · Knowledge graphs (45) · Other (4) · Retrieval training corpora (3)


</details>

<a name="surveys"></a>
<details>
<summary>Surveys</summary>


Full list of 368 surveys is on [Wiki · Surveys](wiki/Surveys.md); latest 5 below.

- [*Spectrochim Acta A Mol Biomol Spectrosc*] **Machine learning algorithms empower traditional Chinese medicine: Breakthrough approaches from chemical component analysis to pharmacological mechanism research** This review compares machine learning for compound identification, processing analysis and mechanism studies, drawing on work published from 2022 through 2026. [[PubMed](https://pubmed.ncbi.nlm.nih.gov/42830003/)] [[Europe PMC](https://europepmc.org/article/MED/42830003)] [[DOI](https://doi.org/10.1016/j.saa.2026.128859)]
- [*Natural product research*] **Repurposing traditional Chinese medicine as a therapeutic strategy in Alzheimer's disease** Natural product research (2026.12.19) TCM review: Repurposing traditional Chinese medicine as a therapeutic strategy in Alzheimer's disease. [[DOI](https://doi.org/10.1080/14786419.2026.2776595)] [[PubMed](https://pubmed.ncbi.nlm.nih.gov/43216119/)]
- [*Frontiers in medicine*] **A bibliometric and visualization analysis of traditional Chinese medicine for bacillary dysentery (Shigella infection): research hotspots and future trends** Frontiers in medicine (2026.12.18, OA) TCM review: A bibliometric and visualization analysis of traditional Chinese medicine for bacillary dysentery (Shigella infection): research… [[Paper](https://europepmc.org/article/PMC/PMC13878575)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13878575/)] [[PDF](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13878575/pdf/?tool=EBI)]
- [*Phytotherapy Research*] **Zou Z 等 2026：中药防治放射性肠损伤的肠道菌群-代谢物-宿主轴机制综述（Phytotherapy Research）** Phytotherapy Research (2026-12-17) review on traditional Chinese herbal medicine for radiation-induced intestinal injury via the gut microbiota-metabolite-host axis. [[DOI](https://doi.org/10.1002/ptr.70577)]
- [*Chinese Medicine*] **Liu H 等 2026：中药配体垂钓：策略、应用与未来展望（Chinese Medicine）** Liu H et al., Chinese Medicine (17 Dec 2026, OA): review of ligand fishing strategies and applications for bioactive constituent discovery in Chinese herbal medicines. [[Paper](https://cmjournal.biomedcentral.com/articles/10.1186/s13020-026-01555-1)] [[DOI](https://doi.org/10.1186/s13020-026-01555-1)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13879177/)]


</details>

<a name="supervisors"></a>
<details>
<summary>Supervisors</summary>


[Browse 762 faculty and researcher profiles](wiki/People.md) by region and institution. 352 entries have separately checked links documenting supervision roles. Check the current admissions notice for openings.

**By organization type**

| Category | Count |
| --- | ---: |
| Universities | 637 |
| Research institutes | 22 |
| Industry | 46 |
| Hospitals | 57 |

**By region**

| Category | Count |
| --- | ---: |
| Beijing | 97 |
| Tianjin | 33 |
| Hebei | 5 |
| Shanxi | 4 |
| Inner Mongolia | 8 |
| Liaoning | 10 |
| Jilin | 4 |
| Heilongjiang | 4 |
| Shanghai | 60 |
| Jiangsu | 34 |
| Zhejiang | 18 |
| Anhui | 12 |
| Fujian | 14 |
| Jiangxi | 18 |
| Shandong | 33 |
| Henan | 13 |
| Hubei | 16 |
| Hunan | 18 |
| Guangdong | 30 |
| Guangxi | 12 |
| Hainan | 16 |
| Chongqing | 11 |
| Sichuan | 34 |
| Guizhou | 14 |
| Yunnan | 9 |
| Tibet | 3 |
| Shaanxi | 3 |
| Gansu | 12 |
| Qinghai | 19 |
| Ningxia | 6 |
| Xinjiang | 3 |
| Hong Kong | 36 |
| Macao | 25 |
| Taiwan | 20 |
| Japan | 15 |
| Korea | 32 |
| Singapore | 5 |
| United States | 1 |
| Australia | 2 |
| Other | 53 |


</details>

<a name="learning-materials"></a>
<details>
<summary>Learning Materials</summary>


[Courses and syllabi · 211](wiki/Courses_EN.md) · [AI and data science · 20](wiki/Courses_EN.md#catalog-topic-1) · [Compare curricula on TCMLM](https://tcmlm.cn/en/topics/ai-courses/)

Start with a task. Compare how universities teach language models, how a clinical record becomes data, or how to check an annotation against a classic. Each title links to the provider. A syllabus may be public even when course access is restricted.

</details>

<a name="expert-references"></a>
<details>
<summary>Expert references</summary>


The full list of 315 items (including selected News entries cross-listed here) is on [Wiki · Expert references](wiki/Expert.md). Only per-category counts are kept here. Clinical norms, standards, pharmacopoeia, insurance lists, classic formulas, ancient texts, talent, research programs, ethnic medicine, and materia medica—not papers. Prevention schemes, consensuses, nursing plans and CDE guidances already filed under News are cross-listed on the Wiki without duplicating catalog records.

| Category | Count |
| --- | ---: |
| Clinical norms | 17 |
| Standards | 89 |
| Pharmacopoeia & quality | 5 |
| Insurance & drug lists | 6 |
| Classic formulas & preparations | 6 |
| Ancient texts & cases | 15 |
| Inheritance & talent | 16 |
| Research & programs | 147 |
| Ethnic medicine & international | 9 |
| Materia medica & industry | 5 |


</details>

<a name="patents"></a>
<details>
<summary>Patents</summary>


[Browse 699 patent records and family links](wiki/Patents_EN.md) covering language models, consultations, prescriptions, tongue imaging and pulse sensing. The five latest records appear below.

- [*CN123299704A*] **基于超图与多视图融合的中药推荐方法及系统** The proposal combines symptom co-occurrence, herb co-occurrence and links between the two. It was filed on 10 October 2026 and published on 15 December in family 102385543. Family 102385543 [[Publication](https://patents.google.com/patent/CN123299704A/zh)] [[Link](https://eureka.patsnap.com/patent/CN123299704A)]
- [*CN123277786A*] **一种基于证候锚点与药理靶点的中药组方筛选方法及系统** The proposal organizes pattern features and herb attributes to compare candidate combinations and trace their selection. Family 102363531 [[Publication](https://patents.google.com/patent/CN123277786A/zh)] [[Patent family](https://patents.google.com/patent/CN123277786A/en)]
- [*CN123277661A*] **一种基于多模态大模型的中医问诊辨证辅助决策系统及方法** The consultation system organizes observations from several sources and identifies conflicting clues in the preliminary assessment. Family 102346346 [[Publication](https://patents.google.com/patent/CN123277661A/zh)] [[Patent family](https://patents.google.com/patent/CN123277661A/en)]
- [*CN123277580A*] **一种基于固本调和策略的中医处方生成方法及系统** Paired symptom and prescription records train a sequence model. Test whether generation order changes the final set of herbs. Family 102367310 [[Publication](https://patents.google.com/patent/CN123277580A/zh)] [[Patent family](https://patents.google.com/patent/CN123277580A/en)]
- [*CN123244413A*] **基于舌象图像的数据处理方法及装置、存储介质** The method extracts features from the tongue surface and the sublingual veins. Check whether both images were captured in the same session. [Sanliwu Wisdom Beijing Medical Technology Co ltd] Family 102238108 [[Publication](https://patents.google.com/patent/CN123244413A/zh)] [[Patent family](https://patents.google.com/patent/CN123244413A/en)]


</details>

<a name="news"></a>
<details>
<summary>News</summary>


Full list of 161 items is on [Wiki · News](wiki/News.md); latest 5 below.

- [2026.12.21] Xinhua reported on Dec 21, 2026 that traditional medicine experts from Lancang-Mekong countries convened in Phnom Penh to advance regional collaboration and exchange of traditional… [[Link](https://english.news.cn/20261221/273a02f2c5d747a99efaeea618f65372/c.html)]
- [2026.12.20] Xinhua reported on Dec 20, 2026 that over 30 years since 1996, 17 Chinese medical teams have supported acupuncture services at Katutura Hospital in Namibia. [[Link](https://www.news.cn/world/20261220/3eb6a81c1ff74ccda861a3a194a9ad85/c.html)]
- [2026.12.18] NATCM mid-term progress meeting on the smart TCM hospital pilot projects held in Nanjing (18 Dec 2026), attended by 127 pilot institutions. [[NATCM](http://www.natcm.gov.cn/guicaisi/gongzuodongtai/2026-12-18/39406.html)]
- [2026.12.16] Hong Kong Baptist University and Lanzhou University launched ACE-iMed (2026-12-16), an AI-empowered clinical evidence platform for integrated Chinese-Western medicine covering 8 co… [[Press](https://www.hkbu.edu.hk/zh_cn/whats-new/press-release/2026/1216-hkbu-launches-evidence-platform-for-integrated-chinese-western-medicine-to-break-down-language-barriers-support-clinical-practice-and-research-and-advance-the-internationalisation-of-chinese-medicine.html)] [[Platform](https://www.aceimed.org/)]
- [2026.12.15] On Dec 15, 2026, NATCM disclosed in its reply to NPC Proposal No. 0129 that 42,000 TCM clinics (Zhongyiguan) have been established across township health centers and community heal… [[NATCM](http://www.natcm.gov.cn/bangongshi/gongzuodongtai/2026-12-15/39353.html)]


</details>

---

Search and filter by tag on the [project page](https://tcmlm.cn). Longer notes live in the [wiki](wiki/Home.md).
Add entries in `data/catalog.yml` and run `python3 scripts/build_readme.py`. Do not edit this README by hand.
