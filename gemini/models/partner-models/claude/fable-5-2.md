---
title: "Google Cloud 上的 Anthropic Claude Fable 5.2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-2?hl=zh-cn
---

Google Cloud 上的 Anthropic Claude Fable 5.2 专为技术和科学工作而设计，包括编程和金融。它能长时间处理模糊问题、自我验证并编排子智能体。

> **高级 AI 安全声明：**Google Cloud 上的 Anthropic Claude Fable 5.2 属于[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)的适用范围。
>   所有提示和回答最多会存储 30 天，其唯一目的是监控可能违反相关服务条款的滥用行为。如需了解详情，请参阅 [Responsible AI](../../responsible-ai.md) 和[滥用行为监控](../../abuse-monitoring.md#advanced-ai-safety)。

**弃用日期：**不早于 2027 年 11 月 9 日。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)

| 模型 ID | `claude-fable-5-2` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、图片、PDF - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：1,000,000 - 输出 token 数量上限：128,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 版本 | - `claude-fable-5-2` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us（美国多区域）： - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - 上下文长度：1,000,000 eu（欧洲多区域）： - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - 上下文长度：1,000,000 global（全球端点）： - QPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - TPM：在启用模型时授予（[共享沿袭配额](quotas.md#shared-lineage-quotas)） - 上下文长度：1,000,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## 快速模式

Google Cloud 上的 Anthropic Claude Fable 5.2 支持[快速模式](fast-mode.md)，可加快对延迟敏感的交互式工作负载的输出 token 生成速度。将在线预测请求中的 `"speed": "fast"` 设置为 `claude-fable-5-2`：

- **价格**：对于所有 token 类型（输入、输出、5 分钟和 1 小时缓存写入以及缓存命中 token），快速模式的价格是**标准速度 token 费率的 2 倍**。[网页搜索](web-search.md)工具调用按标准费率计费。请参阅 [Agent Platform 价格页面](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn#anthropics-claude-models)。
- **配额**：在全球和多区域端点上，快速模式请求会从专用的 `anthropic-claude-fable-fast` [共享沿袭配额](quotas.md#shared-lineage-quotas)存储桶中提取，该存储桶与标准 `anthropic-claude-fable` 配额分开。
- **无预配吞吐量**：快速模式不支持[预配吞吐量](../../provisioned-throughput.md)。快速模式请求始终使用[pay-as-you-go](../../standard-paygo.md)，并且使用 `X-Vertex-AI-LLM-Request-Type: dedicated` 标头发送的快速模式请求会受到限制，并返回 `HTTP 429` (`RESOURCE_EXHAUSTED`) 错误。

如需查看代码示例、监控和限制，请参阅[使用 Anthropic Claude 模型的快速模式](fast-mode.md)。

## 在项目中启用 Google Cloud 上的 Anthropic Claude Fable 5.2

请按照以下步骤在项目中启用 Google Cloud 上的 Anthropic Claude Fable 5.2：

- 在 Model Garden 中同意[《高级 AI 安全附录》](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)（每个项目只需同意一次）。如需了解详情，请参阅[监控滥用行为](../../abuse-monitoring.md#advanced-ai-safety)。
- 对于在线条款客户，请点击 [Model Garden 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)上的**启用**，以执行以下操作：

  - 在 Model Garden 中回答有关公司和应用场景的相关问题。
  - 在 Cloud Marketplace 中接受 Anthropic 和 Marketplace 服务条款。

- 对于非公开优惠客户：

  - [在 Cloud Marketplace 中接受非公开优惠](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer?hl=zh-cn)（每个结算账号只需接受一次）。
  - 使用 `enableModel` API 启用模型位置。

- 根据 Anthropic 的[服务专用条款](https://www.anthropic.com/legal/service-specific-terms) F 部分的要求，为每个模型位置启用与 Anthropic 的提示-回答共享。如需了解详情，请参阅[请求-响应日志记录和共享](../../capabilities/request-response-logging.md#share-requests-responses-with-maas-partners)。
