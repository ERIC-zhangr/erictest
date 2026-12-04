---
title: "概览：在 Agent Platform 上进行推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-predictions?hl=zh-cn
---

推理结果是经过训练的机器学习模型的输出。本页面简要介绍了在 Gemini Enterprise Agent Platform 上从模型获取推理结果的工作流。

Agent Platform 提供两种获取推理结果的方法：

- **在线推理** 是指向部署到
      的模型发出的同步请求
      [`Endpoint`](../../reference/rest/v1/projects.locations.endpoints.md)。
  因此，在发送请求之前，您必须先将 [`Model`](../../reference/rest/v1/projects.locations.models.md) 资源部署到端点。这会将
      [计算资源](configure-compute.md)与
      模型相关联，以便模型以
      低延迟方式执行在线推理。如果您要发出请求以响应应用输入，或者在其他需要及时推理的情况下，可以使用在线推理。
- **批量推理**是指向未部署到端点的模型发出的异步请求。您可以将请求（作为 [`BatchPredictionJob`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md) 资源）直接发送到 `Model` 资源。如果您不需要立即响应并且希望使用单个请求处理累积的数据，可使用批量推理。

## 在本地测试模型

在获取推理结果之前，在开发和测试阶段将您的模型部署到本地端点会很有用。这样，您就可以更快地迭代并测试模型，而无需将其部署到在线端点，也不会产生推理费用。本地部署适用于本地开发和测试，而不是用于生产部署。

如需在本地部署模型，请使用 Python 版 Agent Platform SDK 并将
[`LocalModel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.prediction.LocalModel?hl=zh-cn)
部署到
[`LocalEndpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.prediction.LocalEndpoint?hl=zh-cn)。

如需观看演示，请参阅[此 笔记本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/find_ideal_machine_type/find_ideal_machine_type.ipynb)。

即使您的客户端不是用 Python 编写的，您仍然可以使用 Python 版 Agent Platform SDK
来启动容器和服务器，以测试来自客户端的请求。

## 从自定义训练模型获取推理结果

如需获取推理结果，您必须先[导入 模型](../model-registry/import-model.md)。
导入后，它将成为
[`Model`](../../reference/rest/v1/projects.locations.models.md)资源
，在
[Model Registry](../model-registry/introduction.md)中显示。

然后，阅读以下文档以了解如何获取推理结果：

*   [获取批量推理结果](get-batch-predictions.md)

```text only
Or
```

- [将模型部署到 端点](../general/deployment.md)
  并[获取在线 推理结果](get-online-predictions.md)。

  ## 从 AutoML 模型获取推理结果

  与自定义训练模型不同，AutoML 模型会在训练后自动导入 Model Registry。

  除此之外，AutoML 模型的工作流是类似的，但会因数据类型和模型目标而略有不同。用于获取 AutoML
  推理结果的文档与其他 AutoML 文档放在一起。以下部分提供了指向该文档的链接。

  ### 图片

  了解如何从以下类型的图片 AutoML 模型获取推理结果：

  ### 表格

  了解如何从以下类型的表格 AutoML 模型中获取推理结果：

  ## 从 BigQuery ML 模型获取推理结果

  您可以通过以下两种方式从 BigQuery ML 模型获取推理结果：

  ## 后续步骤

  - [图片分类模型](../image-data/classification/get-predictions.md)
  - [图片对象检测模型](../image-data/object-detection/get-predictions.md)

  - 表格分类和回归模型

    - [在线推理](../tabular-data/classification-regression/get-online-predictions.md)
    - [批量推理](../tabular-data/classification-regression/get-batch-predictions.md)

  - [表格预测模型](../tabular-data/forecasting/get-predictions.md)（仅限批量推理）

  - 直接从 BigQuery ML 模型请求批量推理结果。
  - 直接将模型注册到 Model Registry，而无需从 BigQuery ML 导出模型或将其导入 Model Registry。

  - 了解[用于 推理](configure-compute.md)的计算资源。
