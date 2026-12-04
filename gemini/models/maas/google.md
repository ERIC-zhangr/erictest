---
title: "Google 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/google?hl=zh-cn
---

Gemini Enterprise Agent Platform 上的 Google 模型以 API 形式提供全代管式无服务器模型。如需在 Agent Platform 上使用 Google 模型，请直接向 Agent Platform API 端点发送请求。由于 Google 模型使用托管式 API，因此无需预配或管理基础设施。

您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用服务器发送的事件 (SSE) 来逐步流式传输回答。

### Gemma 4 26B A4B IT

Gemma 4 26B A4B IT 是 Google 推出的一款多模态模型，可处理文本和图片输入，并生成文本输出。

[前往 Gemma 4 26B A4B IT 模型卡片](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas?hl=zh-cn)

## 使用 Google 模型

对于托管式模型，您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 Gemma 4 26B A4B IT，请使用 `gemma-4-26b-a4b-it-maas`

如需了解如何对 Google 模型进行流式调用和非流式调用，请参阅[调用开放模型 API](call-open-model-apis.md)。

如需使用自行部署的 Gemini Enterprise Agent Platform 模型，请执行以下操作：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)。
2. 找到相关的 Gemini Enterprise Agent Platform 模型。
3. 点击**启用**，然后填写提供的表单，以获取必要的商业用途许可。

如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。

## Google 模型在区域的可用情况

Google 模型可在以下区域使用：

| 模型 | 区域 |
| --- | --- |
| Gemma 4 26B A4B IT | - `global` |

## 后续步骤

了解如何[调用开放模型 API](call-open-model-apis.md)。
