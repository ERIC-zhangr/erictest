---
title: "机器学习元数据工件类型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/artifact-types?hl=zh-cn
---

为跟踪资源并实现Google Cloud 流水线组件的各项功能，我们定义了一组标准的 Vertex ML Metadata 制品类型。这些第一方制品类型由 Google Cloud 流水线组件定义。

| 制品类型 | 说明 |
| --- | --- |
| `google.VertexModel` | 表示 Gemini Enterprise Agent Platform [`Model`](../../reference/rest/v1/projects.locations.models.md) 资源的制品 |
| `google.VertexEndpoint` | 表示 Gemini Enterprise Agent Platform [`Endpoint`](../../reference/rest/v1/projects.locations.endpoints.md) 资源的制品 |
| `google.VertexBatchPredictionJob` | 表示 Gemini Enterprise Agent Platform [`BatchPredictionJob`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md) 资源的制品 |
| `google.VertexDataset` | 表示 Gemini Enterprise Agent Platform [`Dataset`](../../reference/rest/v1/projects.locations.datasets.md) 资源的制品 |
| `google.BQMLModel` | 代表 BigQuery ML [`Model`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/models?hl=zh-cn) 资源的制品 |
| `google.BQTable` | 代表 BigQuery [`Table`](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables?hl=zh-cn) 资源的制品 |
| `google.UnmanagedContainerModel` | 表示 [`UnmanagedContainerModel`](../../reference/rest/v1/projects.locations.batchPredictionJobs.md#unmanagedcontainermodel) 资源的工件 |

如需详细了解如何使用机器学习元数据工件，请参阅[在组件中使用或生成工件](use-components.md#consume_or_produce_artifacts_in_your_component)。
