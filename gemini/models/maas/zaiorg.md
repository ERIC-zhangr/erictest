---
title: "GLM 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg?hl=zh-cn
---

Gemini Enterprise Agent Platform 上的 GLM 模型以 API 形式提供全代管式无服务器模型。如需在 Agent Platform 上使用 GLM 模型，请直接向 Agent Platform API 端点发送请求。由于 GLM 模型使用托管式 API，因此无需预配或管理基础设施。

您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用服务器发送的事件 (SSE) 来逐步流式传输回答。

### GLM 5.2

GLM 5.2 是 GLM 推出的模型，专为长跨度智能体和编码任务而设计，具有 100 万 token 的上下文窗口。

[前往 GLM 5.2 模型卡片](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas?hl=zh-cn)

## 使用 GLM 模型

对于托管式模型，您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 GLM 5.2，请使用 `glm-5.2-maas`

如需了解如何对 GLM 模型进行流式和非流式调用，请参阅[调用开放模型 API](call-open-model-apis.md)。

如需使用自行部署的 Gemini Enterprise Agent Platform 模型，请执行以下操作：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)。
2. 找到相关的 Gemini Enterprise Agent Platform 模型。
3. 点击**启用**，然后填写提供的表单，以获取必要的商业用途许可。

如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。

## GLM 模型区域可用性

GLM 模型可在以下区域使用：

| 模型 | 区域 |
| --- | --- |
| GLM 5.2 | - `global` |

## 后续步骤

了解如何[调用开放模型 API](call-open-model-apis.md)。
