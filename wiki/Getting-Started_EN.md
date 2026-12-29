# Start with a research question

[中文](Getting-Started.md) · [Browse collections](Home.md) · [Code, weights and versions](QuickFind.md) · [Search TCMLM](https://tcmlm.cn/en/)

Use the repository to verify citations, identifiers and release links. Follow the guide in the last column when you want to understand how a study used a dataset, compare models or reconstruct a method. The website has separate releases and access rules.

| Question | Primary sources and indexes | Read on TCMLM |
| --- | --- | --- |
| How did MedChatZH learn to conduct TCM consultations? | [Journal article](https://doi.org/10.1016/j.compbiomed.2024.108290) · [Code](https://github.com/tyang816/MedChatZH) · [Data](https://huggingface.co/datasets/tyang816/MedChatZH) · [Weights](https://huggingface.co/tyang816/MedChatZH) | [Training, evaluation, files and terms](https://tcmlm.cn/en/topics/medchatzh/) |
| How can I identify terms in medical cases? | [12 studies](../data/research/2026-12-29-tcm-entity-recognition.md) · [RIS](../data/citations/tcm-entity-recognition.ris) · [BibTeX](../data/citations/tcm-entity-recognition.bib) | [From annotation to retrieval](https://tcmlm.cn/en/topics/entity-recognition/) |
| Can I reproduce a model? | [Models](Models.md) · [Software](QuickFind.md#catalog-topic-2) | [Choosing models](https://tcmlm.cn/en/topics/model-selection/) · [Reading a release](https://tcmlm.cn/en/topics/model-files/) |
| How do I extract terms or retrieve evidence? | [Information extraction](Papers-extract_EN.md) · [Knowledge graphs](Papers-rag-kg_EN.md) | [Clinical text](https://tcmlm.cn/en/topics/clinical-text/) · [Classical texts](https://tcmlm.cn/en/topics/classics/) |
| Which tongue images or pulse signals should I use? | [Multimodal studies](Papers-multimodal_EN.md) · [Datasets](Datasets_EN.md) | [How signals were acquired](https://tcmlm.cn/en/topics/diagnostic-evidence/) · [Tongue image datasets](https://tcmlm.cn/en/topics/tongue-datasets/) |
| Can I compare two QA scores? | [Tasks](Benchmarks.md) · [Evaluation studies](Papers-eval_EN.md) | [Choosing test sets](https://tcmlm.cn/en/topics/tcm-qa-benchmarks/) · [Checking reproducibility](https://tcmlm.cn/en/topics/benchmark-reproduction/) |
| What supports a claim about herbs? | [Formulas](Papers-prescription_EN.md) · [Tools](Papers-tool_EN.md) | [Herbal databases](https://tcmlm.cn/en/topics/herbal-databases/) · [Interpreting interaction alerts](https://tcmlm.cn/en/topics/herb-drug-evidence/) |
| How can I find teams and patent families? | [Patent records](Patents_EN.md) · [Researchers](People.md) | [Find teams from patents](https://tcmlm.cn/en/topics/patent-teams/) · [Research network](https://tcmlm.cn/en/topics/research-network/) |
| Where should I start a review? | [Papers by topic](Papers_EN.md) · [Reviews](Surveys.md) · [Discovery](Discovery.md) | [Literature search](https://tcmlm.cn/en/topics/literature-search/) · [Fixed review index](https://tcmlm.cn/en/review/) |
| What standards and teaching materials are available? | [Reference materials](Expert.md) · [Courses](Courses.md) | [Standards](https://tcmlm.cn/en/topics/standards/) · [Education](https://tcmlm.cn/en/topics/clinical-training/) |

## An example with MedChatZH

1. Check the title, authors and DOI in [PubMed](https://pubmed.ncbi.nlm.nih.gov/38503097/). Identify whether you read the 2024 journal article or the earlier preprint.
2. Record the files used from the [data release](https://huggingface.co/datasets/tyang816/MedChatZH/tree/c3ec8b78a39f103e8b608a44d092baea00485769). Check overlap between medical and mixed dialogues before adding counts.
3. Pick one compatible weight format from the [author release](https://huggingface.co/tyang816/MedChatZH/tree/7f285beb0fdceb2c7358e1a27d43b1277c35d2ab). Record the configuration, tokenizer and revision. Report third-party conversions separately.
4. Identify the test split, prompt template and decoding settings. Distinguish author-reported results from your own checks. The authors specify non-commercial research use. Clarify other uses directly with them.
5. [Replication notes and citing studies](../data/research/2026-12-27-medchatzh.md#english) · [BibTeX](../data/citations/medchatzh.bib) · [RIS](../data/citations/medchatzh.ris)

## Citing a release

Cite the original article, dataset, weights or code for individual findings. For work based on this index, record the commit, queries, scope and dates. For a TCMLM chart or a linked record, add the [catalogue edition](https://tcmlm.cn/en/about/versions/), access level, filters and date. [Get a citation](https://tcmlm.cn/en/about/cite/).

Check [reuse terms](https://tcmlm.cn/en/about/reuse/) for each component. [Send a correction](https://tcmlm.cn/en/about/contribute/) or check [coverage and gaps](Coverage.md). Keep patient records, credentials and unpublished work out of public issues.
