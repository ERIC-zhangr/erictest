---
title: "AutoML 模型的数据拆分简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use?hl=zh-cn
---

本页面介绍 Gemini Enterprise Agent Platform 如何使用数据的训练集、验证集和测试集来训练 AutoML
模型，以及控制这三个数据集拆分方式的方法。根据训练数据的数据类型，AutoML 使用数据拆分的方式有所不同。

本页面介绍图片数据的数据拆分。如需了解表格数据的数据拆分，请参阅[表格数据的数据拆分](../tabular-data/data-splits.md)。

对于图片数据集，AutoML 使用训练集来训练模型，使用验证集来验证模型在训练期间返回的结果。训练完成后，AutoML
使用测试集提供最终评估指标。

您可以让 Gemini Enterprise Agent Platform 自动划分您的数据。您的数据会按百分比随机拆分为三个集合。这是拆分数据最简单的方式，并且在大多数情况下效果都很好。

| 集合 | 百分比 |
| --- | --- |
| 培训 | 80 |
| 验证 | 10 |
| 测试 | 10 |

如需使用默认数据拆分，请在 Google Cloud 控制台中接受默认值，或者将 API 的 [split](../../reference/rest/v1/projects.locations.trainingPipelines.md#inputdataconfig) 字段留空。

如果您想要控制数据集的拆分方式，可以使用以下选项：

- [手动拆分](../../index.md#ml-use-unstructured)
- [数据过滤条件拆分](../../index.md#filter)
- [数学拆分](../../index.md#percentages)

您只能选择以上选项之一；您需要在训练模型时进行选择。其中一些选项需要更改训练数据（例如 `ml_use` 标签）。为数据拆分选项添加数据或标签不要求您必须使用这些选项；在训练模型时，您仍然可以选择其他选项。

## 非结构化数据的手动拆分

手动拆分也称为“预定义拆分”。

如需使用 `ml_use` 标签来控制数据拆分，您必须首先为数据设置 `ml_use` 标签。

### 设置 ml_use 标签的值

您可以在数据导入时为图片数据设置 `ml_use` 标签（按数据项或整个导入文件），或在数据导入之后使用 Google Cloud 控制台进行设置。

#### 在导入时为各个数据项设置 ml_use

您可以通过在 [JSON Lines](https://jsonlines.org/) 数据中添加 `aiplatform.googleapis.com/ml_use` 字段的值或设置 CSV 文件第一列的值来设置每个数据项的 `ml_use` 标签。如需了解详情，请参阅相关数据类型的准备数据部分。

如果数据中有重复数据项（即相同的图片片段在导入文件中多次出现），Agent Platform 会使用遇到的第一个数据项的 `ml_use`
值，并忽略任何后续 `ml_use` 值。第一个遇到的项不一定是最靠近上传文件开头的项。

#### 为整个上传文件设置 ml_use

如果您的数据可以按 `ml_use` 值归类为不同的上传文件，您可以为整个上传文件设置 `ml_use` 值，具体方法是，在使用 Google Cloud 控制台上传文件时使用每个文件的下拉菜单，或者使用 [datasets.import](../../reference/rest/v1/projects.locations.datasets/import.md) 方法中的 [`dataItemLabels`](../../reference/rest/v1/projects.locations.datasets/import.md#ImportDataConfig) 映射字段。

如果您为上传文件设置了 `ml_use`，并且该文件也包含 `ml_use` 值，则文件中的 `ml_use` 值优先于文件级的值。

#### 导入后设置 ml_use

上传数据后，您可以在 Google Cloud 控制台中设置或更新特定数据项的 `ml_use` 值，只需在列表视图中选择一个或多个项并使用**指定机器学习用途**下拉菜单。

如果您重新上传数据文件，即使 ml_use 值已更改，它也不会更新 `ml_use` 值。您无法使用 Agent Platform
API 在导入后更新 `ml_use` 值。

### 使用 ml_use 标签

在训练模型时，您可以在
控制台中将数据拆分指定为**手动（高级）**。 Google Cloud 如果您使用 Agent Platform API 进行训练，请使用
[FilterSplit](../../reference/rest/v1/projects.locations.trainingPipelines.md#filtersplit) 对象，
并指定 `labels.aiplatform.googleapis.com/ml_use=training` 作为训练
过滤条件、指定 `labels.aiplatform.googleapis.com/ml_use=validation` 作为验证
过滤条件，以及指定 `labels.aiplatform.googleapis.com/ml_use=test` 作为测试过滤条件。
例如：

```python
model = job.run(
dataset=dataset,
model_display_name=_name,
training_filter_split="labels.aiplatform.googleapis.com/ml_use=training",
validation_filter_split="labels.aiplatform.googleapis.com/ml_use=validation",
test_filter_split="labels.aiplatform.googleapis.com/ml_use=test")
```

具有 `ml_use` 值的所有数据项会被分配给指定的数据集。未设置 `ml_use` 的数据项会从训练过程中排除。

## 数据过滤条件拆分

借助 Agent Platform API 中的
 [FilterSplit](../../reference/rest/v1/projects.locations.trainingPipelines.md#filtersplit)对象，您可以使用其他标签（除了 ml-use）和其他字段来拆分数据。例如，您可以将
`trainingFilter` 设置为 `labels.flower=rose`，将 `validationFilter` 设置为
`labels.flower=daisy`，并将 `testFilter` 设置为 `labels.flower=dahlia`。此设置会使标记为 `rose` 的所有数据添加到训练集，标记为 `daisy` 的所有数据添加到验证集，标记为 `dahlia` 的所有数据添加到测试集。

如果您对多个字段进行过滤，那么一个数据项可能匹配多个过滤条件。在这种情况下，训练集优先，其次是验证集，最后是测试集。换句话说，只有在数据项匹配测试集的过滤条件且不匹配训练集和验证集的过滤条件时，该数据项才会放入测试集中。如果一个数据项不匹配任何集合的过滤条件，则会从训练中排除。

请勿将与模型预测内容相关的数据拆分类别用于数据拆分；每个数据集必须反映模型用于预测的数据的范围。（例如，不应为要按花卉类型对图片进行分类的模型使用上文所述的过滤条件。）

如果您不想让过滤条件匹配任何数据项，请将其设置为“`-`”（减号）。

## 数学拆分

数学拆分也称为“分数拆分”。

默认情况下，系统会根据数据类型的默认百分比将数据随机拆分为各个数据集。您可以将百分比更改为总和为 100 的任意值（对于 Agent
Platform API，使用总和为 1.0 的小数）。

如需更改百分比（小数），您可以使用
[FractionSplit](../../reference/rest/v1/projects.locations.trainingPipelines.md#FractionSplit) 对象来定义
小数。对于图片数据类型，您还可以在训练模型时使用Google Cloud 控制台来更新拆分百分比。
