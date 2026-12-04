---
title: "Agent Platform 中的 Access Transparency"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-transparency?hl=zh-cn
---

本页面简要介绍了 [Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview?hl=zh-cn) 为 Agent Platform 提供的支持。

## 概览

Access Transparency 可为您提供有关 Google 员工在访问您的内容时所采取的操作的日志。

[Cloud Audit Logs](audit-logging.md) 会显示贵组织成员何时访问您的 Google Cloud 项目中的内容。同样，Access Transparency 还会提供有关 Google 员工所执行操作的[日志](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs?hl=zh-cn)。

如果 Google Cloud 项目位于某个组织中，则您可以为该项目[启用 Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/enable?hl=zh-cn)。

## 支持的服务

Access Transparency 支持以下 Gemini Enterprise Agent Platform 服务：

- [Gemini Enterprise Agent Platform Colab Enterprise](https://docs.cloud.google.com/colab/docs/introduction?hl=zh-cn)
- [Gemini Enterprise Agent Platform 上的生成式 AI](../../models.md)
- [Gemini Enterprise Agent Platform 上的 AutoML 训练](../training/automl-training-overview.md)
- [Gemini Enterprise Agent Platform 自定义训练](../training/overview.md)
- [Agent Platform Feature Store](../featurestore.md)
- [Gemini Enterprise Agent Platform 上的模型监控](../model-monitoring/overview.md)
- [Gemini Enterprise Agent Platform 流水线](../pipelines/introduction.md)
- [Gemini Enterprise Agent Platform 推理](../predictions.md)
- [Gemini Enterprise Agent Platform 上的 Vector Search](../../build/vector-search/overview.md)
- [Vertex AI TensorBoard](../experiments/tensorboard-introduction.md)
- [Gemini Enterprise Agent Platform Workbench 实例](../../notebooks/workbench/introduction.md)
- [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai?hl=zh-cn)
- [Gemini Enterprise Agent Platform ML Metadata](../ml-metadata/introduction.md)
- [Agent Platform Vizier](../vizier/overview.md)
- [Gemini Enterprise Agent Platform 上的 Agent Runtime](../../build/runtime.md)
- [Gemini Enterprise Agent Platform 模型调优](../../models/tuning.md)

## Agent Platform 中 Access Transparency 的限制

除以下情况外，Google 员工对 Gemini Enterprise Agent Platform 中您数据的所有访问均会记录在日志中：

- [在所有受支持的Google Cloud 服务中不记录 Access Transparency 日志的场景](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/exclusions?hl=zh-cn)
- 使用[自定义容器](../predictions/use-custom-container.md)处理来自自定义训练模型的[在线推理](../predictions/get-online-predictions.md)或[批量推理](../predictions/get-batch-predictions.md)请求
- 将 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn) 与[自定义容器](../predictions/use-custom-container.md)搭配使用
- 使用 AutoML 预测相关资源，例如预测数据集和预测模型。
- 使用以下组件：

  - [Agent Platform Vizier](../vizier/overview.md)
  - [Gemini Enterprise Agent Platform 上的 RAG 引擎](../../build/rag-engine/rag-overview.md)
  - [Gemini Enterprise Agent Platform 上的智能体检索](../../build/vector-search-2/overview.md)

## 后续步骤

- 了解 [Access Transparency 日志的内容](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs?hl=zh-cn)。
- 了解[何时会使用 Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview?hl=zh-cn#when-to-use)。
