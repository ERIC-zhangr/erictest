---
title: "DeepSeek 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek?hl=zh-cn
---

DeepSeek 模型可在 Gemini Enterprise Agent Platform 上作为托管式 API 和自行部署的模型使用。您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用*服务器发送的事件* (SSE) 来逐步流式传输回答。

## 代管式 DeepSeek 模型

> **注意**：DeepSeek 模型不是 Google 产品，其在 Gemini Enterprise Agent Platform 中的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

DeepSeek 模型以 API 形式提供全代管式无服务器模型。如需在 Agent Platform 上使用 DeepSeek 模型，请直接向 Agent Platform API 端点发送请求。将 DeepSeek 模型用作托管式 API 时，无需预配或管理基础设施。

DeepSeek 提供了以下模型，可在 Gemini Enterprise Agent Platform 中使用。如需访问 DeepSeek 模型，请前往其 Model Garden 模型卡片。

### DeepSeek-V4.1-Flash-1017

DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的更新版本，具有更强的推理、编码、智能体和视觉性能，并且输出更短。它接受文本和图片输入，上下文窗口最多可达 100 万个 token。

[前往 DeepSeek-V4.1-Flash-1017 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn)

### DeepSeek-V4.1-Flash

DeepSeek-V4.1-Flash 是 DeepSeek 推出的一款多模态混合专家 (MoE) 模型，专为智能体和编码任务而构建。它接受文本和图片输入，上下文窗口最多可达 100 万个 token。

[前往 DeepSeek-V4.1-Flash 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas?hl=zh-cn)

## 使用 DeepSeek 模型

对于托管式模型，您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 DeepSeek-V4.1-Flash-1017，请使用 `deepseek-v4.1-flash-1017-maas`
- 对于 DeepSeek-V4.1-Flash，请使用 `deepseek-v4.1-flash-maas`

如需了解如何对 DeepSeek 模型进行流式调用和非流式调用，请参阅[调用开放模型 API](call-open-model-apis.md)。

如需使用自行部署的 Gemini Enterprise Agent Platform 模型，请执行以下操作：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)。
2. 找到相关的 Gemini Enterprise Agent Platform 模型。
3. 点击**启用**，然后填写提供的表单，以获取必要的商业用途许可。

如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。

## DeepSeek 模型区域可用性

DeepSeek 模型可在以下区域使用：

| 模型 | 区域 |
| --- | --- |
| DeepSeek-V4.1-Flash-1017 | - `global` |
| DeepSeek-V4.1-Flash | - `global` |

## 后续步骤

了解如何[调用开放模型 API](call-open-model-apis.md)。
