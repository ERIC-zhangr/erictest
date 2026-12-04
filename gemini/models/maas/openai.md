---
title: "OpenAI 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai?hl=zh-cn
---

> **注意**：OpenAI 模型不是 Google 产品，其在 Gemini Enterprise Agent Platform 中的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

OpenAI 模型可在 Gemini Enterprise Agent Platform 上作为托管式 API 和自行部署的模型使用。您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用*服务器发送的事件* (SSE) 来逐步流式传输回答。

### gpt-oss 120B

OpenAI gpt-oss 120B 是一款拥有 1200 亿参数的开源权重语言模型，根据 Apache 2.0 许可发布。它尤其适合用于推理和函数调用应用场景。该模型专为在消费级硬件上进行部署而优化。

120B 模型在核心推理基准方面与 OpenAI o4-mini 几乎相当，同时可在单个 80GB GPU 上运行。

[前往 gpt-oss 120B 模型卡片](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas?hl=zh-cn)

## 使用 OpenAI 模型

对于托管式模型，您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 gpt-oss 120B，请使用 `gpt-oss-120b-maas`

如需了解如何对 OpenAI 模型进行流式调用和非流式调用，请参阅[调用开放模型 API](call-open-model-apis.md)。

如需使用自行部署的 Gemini Enterprise Agent Platform 模型，请执行以下操作：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)。
2. 找到相关的 Gemini Enterprise Agent Platform 模型。
3. 点击**启用**，然后填写提供的表单，以获取必要的商业用途许可。

如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。

## OpenAI 模型区域可用性

OpenAI 模型在以下区域提供：

| 模型 | 区域 |
| --- | --- |
| gpt-oss 120B | - `global` |

## 后续步骤

了解如何[调用开放模型 API](call-open-model-apis.md)。
