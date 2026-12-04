---
title: "准备训练数据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data?hl=zh-cn
---

本页面介绍了如何准备表格数据，以便在 Gemini Enterprise Agent Platform 中训练分类和回归模型。训练数据的质量会影响所创建的模型的效果。

本文档介绍了以下主题：

1. [数据结构要求](../../../index.md#data-structure)
2. [准备导入源](../../../index.md#import-source)
3. [向训练数据添加权重](../../../index.md#weight)

默认情况下，Agent Platform 使用
[随机拆分](../data-splits.md#classification-random)
算法将数据拆分为三个数据分块。Agent Platform 随机选择 80% 的数据行分配给训练集、10% 分配给验证集、10% 分配给测试集。或者，您可以使用
[手动拆分](../data-splits.md#classification-manual)
或[按时间排序拆分](../data-splits.md#classification-time)，
但这需要您准备数据拆分列或时间列。
[详细了解](../data-splits.md)数据分块。

## 数据结构要求

您的训练数据必须符合以下基本要求：

| 要求类型 | 要求 |
| --- | --- |
| 大小 | 数据集不得超过 100 GB。 |
| 列数 | 数据集必须至少有 2 列，且不得超过 1,000 列。数据集必须有一个目标，并且至少有一个特征可用于训练模型。理想情况下，您的训练数据应远超两列。 特征列和非特征列均会计入列数上限计数。 |
| 目标列 | 您必须指定目标列。借助目标列，Gemini Enterprise Agent Platform 可以将训练数据与所需结果相关联。该值不得包含 null 值，并且必须是“分类”或“数值”。如果是“分类”，则必须包含至少 2 个且不超过 500 个非重复值。 |
| 列名称格式 | 列名称可以包含任何字母数字字符或下划线 (`_`)，但不能以下划线开头。 |
| 行数 | 数据集必须至少有 1,000 行且不得超过 1 亿行。根据数据集的特征数量，1,000 行可能不足以训练出高性能模型。[了解详情](../bp-tabular.md#how-many-rows)。 |
| 数据格式 | 请针对目标使用适当的[数据格式](https://en.wikipedia.org/wiki/Wide_and_narrow_data)（宽或窄）。宽格式通常是最好的，其中每行代表一个训练数据项（产品、人员等）。[了解如何选择数据格式](../bp-tabular.md#data-format)。 |

## 准备导入源

您可以通过以下两种格式为 Gemini Enterprise Agent Platform 提供模型训练数据：

- BigQuery 表
- 逗号分隔值 (CSV)

使用哪种来源取决于存储数据的方式以及数据的规模和复杂程度。如果您的数据集很小，而且您不需要更复杂的数据类型，则 CSV 可能更易于使用。对于包含数组和结构体的较大数据集，请使用 BigQuery。

### BigQuery

您的 BigQuery 表或视图必须符合
[BigQuery 位置要求](../../general/locations.md#bq-locations)。

如果您的 BigQuery 表或视图与要在其中创建 Agent Platform 数据集的项目位于不同的项目中，或者您的 BigQuery
表或视图由外部数据源提供支持，请向 Agent Platform Service Agent 添加一个或多个角色。请参阅
[BigQuery 的角色添加要求](../../general/access-control.md#bq-roles)。

您无需为 BigQuery 表指定架构。
导入数据时，Agent Platform 会自动推断表的架构。

您的 BigQuery URI（指定训练数据的位置）必须符合以下格式：

```
bq://<project_id>.<dataset_id>.<table_id>
```

URI 不能包含任何其他特殊字符。

如需了解 BigQuery 数据类型及其如何映射到
Agent Platform，请参阅 [BigQuery 表](../../datasets/data-types-tabular.md#transformations)。如需详细了解如何使用 BigQuery 外部数据源，请参阅
[外部数据源简介](https://docs.cloud.google.com/bigquery/external-data-sources?hl=zh-cn)。

### CSV

CSV 文件可以位于 Cloud Storage 中，也可以位于本地机器。它们必须符合以下要求：

- 第一个文件的第一行必须是包含列名称的标题。如果后续文件的第一行与标题行相同，则也会被视为标题行，否则将视为数据。
- 列名称可以包含任何字母数字字符或下划线 (_)。但不能以下划线开头。
- 每个文件不得超过 10 GB。

  可以包含多个文件，但总大小不得超过 100 GB。
- 分隔符必须是英文逗号（“,”）。

您无需为 CSV 数据指定架构。导入数据时，Agent Platform 会自动推断表的架构，并使用标题行作为列名称。

如需详细了解 CSV 文件格式和数据类型，请参阅
[CSV 文件](../../datasets/data-types-tabular.md#introduction)。

如果从 Cloud Storage 导入数据，必须将其存储在满足以下要求的存储桶中：

- 符合 [Agent Platform 存储桶要求](../../general/locations.md#buckets)。
- 如果存储桶与 Agent Platform 不在同一项目中，请向 Agent Platform Service Agent 添加一个或多个角色。
  请参阅 [Cloud Storage 的角色添加要求](../../general/access-control.md#storage-roles)。

如果从本地机器导入数据，则必须具有满足以下要求的 Cloud Storage 存储桶：

- 符合 [Agent Platform 存储桶要求](../../general/locations.md#buckets)。
- 如果存储桶与 Agent Platform 不在同一项目中，请向 Agent Platform Service Agent 添加一个或多个角色。
  请参阅 [Cloud Storage 的角色添加要求](../../general/access-control.md#storage-roles)。

  在导入数据之前，Agent Platform 会将此存储桶用作暂存区域。

## 向训练数据添加权重

默认情况下，Agent Platform 会为训练数据的每一行分配相同的权重。在训练中每一行的权重都相同。

有时候，您可能希望某些行在训练中发挥更大的影响力。例如，如果您使用消费数据，您可能希望与支出更高的消费者关联的数据对模型产生更大的影响。如果您希望避免缺失某个特定结果，那么可以为具有该结果的行分配更大的权重。

您可以向数据集添加权重列，为各行提供相对权重。权重列必须是数值列，权重值可以是 0-10000。值越大，则表示在训练模型时行越重要。权重为 0 的行会被忽略。如果您添加了权重列，则必须包含每一行的值。

稍后，在训练模型时，将此列指定为 `Weight` 列。

自定义加权方案仅用于训练模型，对用于模型评估的测试集并无影响。

## 后续步骤

- [创建数据集](create-dataset.md)。
- 了解创建表格训练数据的[最佳实践](../bp-tabular.md)。
- 了解 [Agent Platform 如何与不同类型的表格数据搭配使用](../../datasets/data-types-tabular.md)。
