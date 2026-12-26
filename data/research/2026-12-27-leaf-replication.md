# 复现 LEAF 时应该从哪批病历开始？

## 先选样本，再比较算法

1. [TCM-SD 的论文](https://aclanthology.org/2022.ccl-1.80/)和[发布仓库](https://github.com/Borororo/ZY-BERT)介绍了 54,152 条病历、148 个证候和数据划分。核对样本时保留原始分组。数据标注为 CC BY-NC-SA 4.0，代码标注为 MIT。
2. 阅读 [LEAF 论文表 1 和方法](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1990580/full)。作者选出 3,253 条呼吸系统病历，把每类不到 10 条的 17 种证候合并到“其他”中。最终的 14 类已经包含“其他”。
3. 从[论文指定的归档](https://zenodo.org/records/22994254)核对版本。文件名为 `LEAF_code.zip`，Zenodo 标注 CC BY 4.0。[早期版本](https://doi.org/10.5281/zenodo.22227292)和[系列编号](https://doi.org/10.5281/zenodo.22227291)分别用于追溯和找更新。引用时写出实际使用的版本。

### 两个问题分开验证

| 想知道什么 | 先固定哪些条件 | 应查看的材料 |
| --- | --- | --- |
| 大模型能从病历中提取哪些症状？ | 同一批病历、35 项症状的定义和提示词 | 对照抽取结果和特征表，记录遗漏或多抽出的症状。 |
| 减少症状数量后还能否分对证候？ | 相同的特征表、标签、训练集和测试集 | 比较四种算法保留的特征数量和各类表现。单列少数类的测试样本数。 |

完整数据集和呼吸系统子集的样本、标签都不同，准确率无法直接排名。上面的材料清单依据论文的数据声明与公开文件目录整理，尚未解压核对或独立复跑。

## Which records belong in a LEAF replication?

Start with [TCM-SD](https://github.com/Borororo/ZY-BERT), which covers 54,152 records and 148 syndromes. [Table 1 in LEAF](https://doi.org/10.3389/fmed.2026.1990580) describes a respiratory subset of 3,253 records. The authors pool 17 syndromes with under ten examples each. The resulting 14 classes include this pooled class.

Use [the deposit cited by the paper](https://doi.org/10.5281/zenodo.22994254). Record the version used. Zenodo lists CC BY 4.0 for the archive. TCM-SD lists CC BY-NC-SA 4.0 for data and MIT for code.

- To compare extraction, hold the records, 35 symptom definitions and prompts fixed. Inspect missing and extra symptoms in the resulting feature tables.
- To compare the four selection algorithms, freeze the feature table, labels and splits. Report the retained feature count and per-class performance alongside test counts. A full-corpus score cannot be ranked directly against a respiratory-subset score.

This guide draws on the paper and public file listings. The archive contents and experimental results have yet to be independently reproduced.
