---
title: "表格数据的数据分块"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits?hl=zh-cn
---

使用数据集训练 AutoML 模型时，Gemini Enterprise Agent Platform 会将数据划分为三个拆分集：训练拆分集、验证拆分集和测试拆分集。创建数据拆分集的主要目的是确保您的测试集准确地表示生产数据。这样可确保评估指标能够准确表示模型在使用真实数据时的表现。

本页面介绍了 Gemini Enterprise Agent Platform 如何使用数据的训练集、验证集和测试集来训练 AutoML 模型。此外还介绍了如何控制这三个数据集的拆分方式。分类和回归模型的数据拆分算法与预测模型的数据拆分算法不同。

## 用于分类和回归的数据分块

### 如何使用数据分块

在训练过程中，会使用数据分块，如下所示：

1. 模型试验

   训练集用于使用不同的预处理、架构和超参数选项组合来训练模型。Gemini Enterprise Agent Platform 会在验证集上评估这些模型的质量，这有助于其探索其他选项组合。在训练期间，验证集还用于从定期评估中选择最佳检查点。Gemini Enterprise Agent Platform 使用在并行调优阶段确定的最佳参数和架构来训练两个集成学习模型，如下所述。
2. 模型评估

   Agent Platform 会将训练集和验证集用作训练数据来训练评估模型。Agent Platform 会使用测试集在此模型上生成最终[模型评估指标](classification-regression/evaluate-model.md)。这是首次在过程中使用测试集。该方法可确保最终评估指标能公正地反映最终训练出的模型在生产环境中的表现。
3. 应用模型

   Agent Platform 会使用训练集、验证集和测试集来训练模型，以最大限度地提高训练数据量。使用此模型请求[在线预测](classification-regression/get-online-predictions.md)或[批量预测](classification-regression/get-batch-predictions.md)。

### 默认数据拆分

默认情况下，Agent Platform 使用[随机拆分](../../index.md#classification-random)算法将数据拆分为三个数据分块。Agent Platform 随机选择 80% 的数据行分配给训练集、10% 分配给验证集、10% 分配给测试集。建议对以下数据集使用默认拆分：

- 随时间变化不变。
- 相对平衡。
- 与用于生产环境中预测的数据类似进行分布。

如需使用默认数据拆分，请在 Google Cloud 控制台中接受默认值，或者将 API 的 [split](../../reference/rest/v1/projects.locations.trainingPipelines.md#inputdataconfig) 字段留空。

### 控制数据拆分的选项

您可使用以下方法之一来控制为哪个拆分选择哪些行：

- **[随机拆分](../../index.md#classification-random)**：设置拆分百分比并随机分配数据行。
- **[手动拆分](../../index.md#classification-manual)**：选择要在数据拆分列中进行训练、验证和测试的特定行。
- **[按时间顺序拆分](../../index.md#classification-time)**：在“时间”列中按时间拆分数据。

您只能选择以上选项之一；您需要在训练模型时进行选择。其中一些选项需要更改训练数据（例如数据拆分列或时间列）。为数据拆分选项添加数据不要求您必须使用这些选项；在训练模型时，您仍然可以选择其他选项。

在以下情况下，默认分配不是最佳选择：

- 您未训练预测模型，但您的数据具有时间敏感性。

  在这种情况下，您可以使用[按时间顺序拆分](../../index.md#classification-time)或[手动拆分](../../index.md#classification-manual)，以便将最新数据用作测试集。
- 测试数据包括生产环境中不会出现的群体的数据。

  例如，假设您使用来自多个商店的消费数据来训练模型。但是，您知道该模型主要用于对训练数据中没有的商店进行预测。为了确保模型能够泛化到新商店，可按商店划分数据集。也就是说，您的测试集应仅包含与验证集不同的商店，而验证集应仅包含与训练集不同的商店。
- 分类不平衡。

  如果您的训练数据中某个类的数据明显多于另一个类，则您可能需要在测试数据中向少数类[手动](../../index.md#classification-manual)添加更多样本。Agent Platform 不执行分层抽样，因此测试集可能包含很少甚至零个少数类的样本。

### 随机拆分

随机拆分也称为“数学拆分”或“分数拆分”。

默认情况下，用于训练集、验证集和测试集的训练数据的百分比分别为 80、10 和 10。如果您使用的是 Google Cloud 控制台，则可以将百分比更改为总和为 100 的任何值。如果您使用的是 Agent Platform API，则使用总和为 1.0 的分数。

如需更改百分比（小数），您可以使用 [FractionSplit](../../reference/rest/v1/projects.locations.trainingPipelines.md#FractionSplit) 对象来定义小数。

Agent Platform 会随机（但具有确定性）地选择数据拆分的行。如果您对生成的数据拆分的构成不满意，请使用手动拆分或更改训练数据。使用相同的训练数据训练新模型将产生相同的数据拆分。

### 手动拆分

手动拆分也称为“预定义拆分”。

您可以使用数据拆分列来选择要用于训练、验证和测试的特定行。创建训练数据时，添加一个可包含以下某个值（区分大小写）的列：

- `TRAIN`
- `VALIDATE`
- `TEST`
- `UNASSIGNED`

此列中的值必须是以下两种组合之一：

- 全部为 `TRAIN`、`VALIDATE` 和 `TEST`
- 只有 `TEST` 和 `UNASSIGNED`

每一行都必须具有该列的值；不能为空字符串。

例如，指定了所有集的情形：

```
"TRAIN","John","Doe","555-55-5555"
"TEST","Jane","Doe","444-44-4444"
"TRAIN","Roger","Rogers","123-45-6789"
"VALIDATE","Sarah","Smith","333-33-3333"
```

仅指定了测试集的情形：

```
"UNASSIGNED","John","Doe","555-55-5555"
"TEST","Jane","Doe","444-44-4444"
"UNASSIGNED","Roger","Rogers","123-45-6789"
"UNASSIGNED","Sarah","Smith","333-33-3333"
```

数据拆分列可以具有任何有效的列名称；其[转换](../datasets/data-types-tabular.md)类型可以是“分类”、“文本”或“自动”。

如果数据拆分列的值为 `UNASSIGNED`，则 Agent Platform 会自动将相应行分配给训练集或验证集。

在模型训练期间将一列指定为数据拆分列。

### 按时间顺序拆分

按时间顺序拆分也称为“时间戳拆分”。

如果您的数据会随时间变化，则可以指定一个列作为时间列。Agent Platform 使用“时间”列来拆分数据，最早的行用于训练，次早的行用于验证，最新的行用于测试。

Agent Platform 将每一行视为一个独立同分布的训练样本；设置时间列不会更改此情况。时间列仅用于拆分数据集。

如果您指定时间列，则可为数据集中的每一行添加一个时间列值。请确保时间列具有足够多的非重复值，从而使验证和测试集不为空。通常，至少应包含 20 个非重复值。

时间列中的数据必须符合[时间戳转换](../datasets/data-types-tabular.md#timestamp)支持的某种格式。但是，时间列可以包含任何受支持的[转换](../datasets/data-types-tabular.md)，因为转换仅影响该列在训练中的使用方式；转换不会影响数据拆分。

您还可以指定分配给每组的训练数据百分比。

在模型训练期间，指定一个列作为时间列。

## 用于预测的数据分块

默认情况下，Agent Platform 使用[按时间顺序拆分](../../index.md#forecasting-default)算法将预测数据拆分为三个数据分块。我们建议您使用默认拆分。但是，如果要控制将哪些训练数据行用于哪个分块，请使用[手动拆分](../../index.md#forecasting-manual)。

### 如何使用数据分块

在训练过程中，会使用数据分块，如下所示：

1. 模型试验

   训练集用于使用不同的预处理、架构和超参数选项组合来训练模型。Gemini Enterprise Agent Platform 会在验证集上评估这些模型的质量，这有助于其探索其他选项组合。在训练期间，验证集还用于从定期评估中选择最佳检查点。Gemini Enterprise Agent Platform 使用在并行调优阶段确定的最佳参数和架构来训练两个集成学习模型，如下所述。
2. 模型评估

   Agent Platform 会将训练和验证集用作训练数据来训练评估模型。Agent Platform 会使用测试集在此模型上生成最终[模型评估指标](forecasting/evaluate-model.md)。这是首次在过程中使用测试集。该方法可确保最终评估指标能公正地反映最终训练出的模型在生产环境中的表现。
3. 应用模型

   Agent Platform 会使用训练集和验证集来训练模型。此外，会使用测试集来验证模型（以选择最佳检查点）。测试集绝不会用来训练模型，也就是说，系统不会根据测试集来计算损失。您可以使用此模型来[获取推理结果](forecasting/get-predictions.md)。

### 默认拆分

默认（时间顺序）数据拆分的工作原理如下：

1. Agent Platform 会按日期对训练数据进行排序。
2. 根据预先设定的数据集百分比 (80/10/10)，Agent Platform 会将训练数据覆盖的时间段分为三段，每个训练集对应一个时间段。
3. Agent Platform 会在每个时序的开头添加空白行，以使模型能够从没有足够历史记录的行（上下文窗口）进行学习。添加的行数是训练时设置的上下文窗口大小。
4. 根据在训练时设置的预测范围大小，Agent Platform 会将未来数据（预测范围）完全落入某一个数据集的每一行用于该数据集。（Agent Platform 会舍弃预测范围横跨两个数据集的行，以避免数据泄露。）

   ![时序拆分图显示了如何根据时间将数据划分为训练集、验证集和测试集。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/tabular-chronological-split.png?hl=zh-cn)

### 手动拆分

您可以使用数据拆分列来选择要用于训练、验证和测试的特定行。创建训练数据时，添加一个可包含以下某个值（区分大小写）的列：

- `TRAIN`
- `VALIDATE`
- `TEST`

每一行都必须具有该列的值；不能为空字符串。

例如：

```
"TRAIN","sku_id_1","2020-09-21","10"
"TEST","sku_id_1","2020-09-22","23"
"TRAIN","sku_id_2","2020-09-22","3"
"VALIDATE","sku_id_2","2020-09-23","45"
```

数据拆分列可以具有任何有效的列名称；其[转换](../datasets/data-types-tabular.md)类型可以是“分类”、“文本”或“自动”。

在模型训练期间将一列指定为数据拆分列。

请务必谨慎，以避免时序之间出现[数据泄露](bp-tabular.md#data-leakage)。
