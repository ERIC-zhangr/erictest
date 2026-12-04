---
title: "查看模型架构"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging?hl=zh-cn
---

本页面介绍了如何使用 Cloud Logging 查看有关 Gemini Enterprise Agent Platform 模型的详细信息。您可以使用
Logging 查看以下信息：

- 最终模型的超参数（作为键值对提供）。
- 模型训练和调节期间使用的超参数和对象值，以及目标值。

默认情况下，系统会在 30 天后删除日志。

具体涵盖以下主题：

1. [查看训练日志](../../../index.md#training-logs)。
2. [日志字段](../../../index.md#log-fields)。

> **注意**：模型架构日志是 Cloud Logging 服务的一部分。如需大致了解 Cloud Logging，请参阅 [Cloud Logging](https://docs.cloud.google.com/logging/docs?hl=zh-cn) 文档。

## 准备工作

您必须先[训练模型](train-model.md)，然后才能查看模型的超参数日志。

如需执行此任务，您必须拥有下列[权限](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn#permissions)：

- 针对项目的 `logging.logServiceIndexes.list` 权限
- 针对项目的 `logging.logServices.list` 权限

## 查看训练日志

您可以使用 Google Cloud 控制台访问
最终模型的超参数日志和调节试验的超参数日志。

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform **模型** 页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 在**区域**下拉列表中，选择您的模型所在的区域。
3. 从模型列表中，选择您的模型。
4. 选择模型的版本号。
5. 打开**版本详情**标签页。
6. 如需查看最终模型的超参数日志，请转到**模型超参数**行，然后点击**模型**。

  1. 系统只提供了一个日志条目。如下所示，展开载荷。如需了解详情，请参阅[日志字段](../../../index.md#log-fields)。

     ![展开的模型日志](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/images/model-logs-expanded.png?hl=zh-cn)

7. 如需查看调节试验的超参数日志，请转到**模型超参数**行，然后点击**试验**。

  1. 每个调节试验都有一个条目。如下所示，展开载荷。如需了解详情，请参阅[日志字段](../../../index.md#log-fields)。

     ![展开的试验日志](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/images/trials-logs-expanded.png?hl=zh-cn)

## 日志字段

[LogEntry](https://docs.cloud.google.com/logging/docs/exported_logs?hl=zh-cn#the_logentry_type)

以下为 Gemini Enterprise Agent Platform 模型日志包含的一些字段：

- `labels`：`log_type` 字段设置为 `automl_tables`。
- `jsonPayload`：日志条目的特定详细信息，以 JSON 对象格式提供。如需了解详情，请参阅[最终模型的超参数日志的载荷内容](../../../index.md#final-payload)或[调节试验的超参数日志的载荷内容](../../../index.md#trial-payload)。
- `timestamp`：创建模型或运行试验的日期和时间。

### 最终模型的超参数日志的载荷内容

最终模型的超参数日志的 `jsonPayload` 字段包含 `modelParameters` 字段。此字段包含影响最终集成学习模型的每个模型的一个条目。每个条目都有一个 `hyperparameters` 字段，其内容取决于模型类型。如需了解详情，请参阅[超参数列表](../../../index.md#hps)。

### 调节试验的超参数日志的载荷内容

调节试验的超参数日志的 `jsonPayload` 字段包含以下字段：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `modelStructure` | JSON | 对 Agent Platform 模型结构的说明。 此字段包含 `modelParameters` 字段。`modelParameters` 字段包含 `hyperparameters` 字段，该字段的内容取决于模型类型。如需了解详情，请参阅[超参数列表](../../../index.md#hps)。 |
| `trainingObjectivePoint` | JSON | 用于模型训练的优化目标。此条目包含记录日志条目时的时间戳和目标值。 |

### 超参数列表

日志中提供的超参数数据因模型类型而异。以下部分介绍了每个模型类型的超参数。

#### 梯度提升决策树模型

- 树 L1 正则化
- 树 L2 正则化
- 树深度上限
- 模型类型：`GBDT`
- 树数量
- 树复杂度

#### 前馈神经网络模型

- 漏失率
- 启用 batchNorm（`True` 或 `False`）
- 启用嵌入 L1（`True` 或 `False`）
- 启用嵌入 L2（`True` 或 `False`）
- 启用 L1（`True` 或 `False`）
- 启用 L2（`True` 或 `False`）
- 启用 layerNorm（`True` 或 `False`）
- 启用数值嵌入（`True` 或 `False`）
- 隐藏层大小
- 模型类型：`nn`
- 标准化数值列（`True` 或 `False`）
- 交叉层数
- 隐藏层数量
- 跳过连接类型（`dense`、`disable`、`concat` 或 `slice_or_padding`）

## 后续步骤

准备好通过分类或回归模型进行预测后，您可以采用以下两种方法开始预测：

- [使用模型进行在线（实时）预测](get-online-predictions.md)。
- [直接从模型获取批量预测结果](get-batch-predictions.md)。

此外，您可以：

- [评估模型](evaluate-model.md)。
- [查看有关 Cloud Logging 的一般信息](https://docs.cloud.google.com/logging/docs?hl=zh-cn)。
- 您可以将日志导出到 BigQuery、Cloud Storage 或 Pub/Sub。阅读 Logging 文档中的[将日志路由到支持的目标位置](https://docs.cloud.google.com/logging/docs/export/configure_export_v2?hl=zh-cn)，了解如何导出活动日志。
