---
title: "xAI Grok 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok?hl=zh-cn
---

> ****注意****： xAI 模型不是 Google 产品，其
> 在 Gemini Enterprise Agent Platform 中的可用性受《[服务专用 条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)》的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

xAI Grok 模型可在 Gemini Enterprise Agent Platform 上作为受管理 API 使用。您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用 *服务器发送的事件* (SSE) 来逐步流式传输回答。

## 受管理的 xAI 模型

xAI 提供了以下模型，可在 Gemini Enterprise Agent Platform 中使用。如需访问 xAI 模型，请前往其 Model Garden 模型卡片。

[Grok 4.7](grok/grok-4-7.md)
xAI 的高能力模型，专为编码和知识工作而打造。它在处理困难任务时工作时间更长，并会检查自己的工作。

[Grok 4.6](grok/grok-4-6.md)
xAI 的高能力模型，专为编码、代理任务和知识工作而打造。

[Grok 4.3](grok/grok-4-3.md)
xAI 的高性能模型。

[Grok 4.20（推理）](grok/grok-4-20.md#reasoning)
xAI 的高性能模型，具有低幻觉率。擅长处理文档理解任务和长跨度智能体工具调用。

[Grok 4.20（非推理）](grok/grok-4-20.md#non-reasoning)
xAI 的高性能非思考模型，具有低幻觉率。擅长处理对延迟敏感的用例，例如客户支持和分类。

## 使用 xAI 模型

如需了解如何对 xAI
模型进行流式调用和非流式调用，请参阅[调用开放模型 API](../maas/call-open-model-apis.md)。

对于受管理模型，您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 Grok 4.7，请使用 `grok-4.7`
- 对于 Grok 4.6，请使用 `grok-4.6`
- 对于 Grok 4.3，请使用 `grok-4.3`
- 对于 Grok 4.20（推理），请使用 `grok-4.20-reasoning`
- 对于 Grok 4.20（非推理），请使用 `grok-4.20-non-reasoning`

## Grok 配额

Grok 模型具有单个全局配额，该配额适用于每个基础模型，而不是每个端点：对全局端点和美国多区域端点的请求会使用相同的底层限制。配额在每分钟查询次数 (QPM) 和每分钟词元数 (TPM) 中指定，其中 TPM 包括输入和输出词元。

为了保持整体服务性能和可接受的使用情况，配额上限可能会因账号而异，并且在某些情况下，访问可能会受到限制。在控制台的 Google Cloud [**配额和系统限制**](https://console.cloud.google.com/quotas?hl=zh-cn) 页面上查看项目的
配额。您还必须拥有以下配额：

- `global_generate_content_requests_per_minute_per_project_per_base_model`
  定义了 QPM 配额。
- 对于 TPM，有两个配额值适用于特定模型：`global_generate_content_input_tokens_per_minute_per_base_model` 定义了输入 TPM 配额，`global_generate_content_output_tokens_per_minute_per_base_model` 定义了输出 TPM 配额。

如需了解哪些模型分别统计输入和输出词元，请参阅特定模型页面。

## 后续步骤

- 了解如何[调用开放模型 API](../maas/call-open-model-apis.md)。
- 了解如何[调用 Responses API](grok/responses.md)。
