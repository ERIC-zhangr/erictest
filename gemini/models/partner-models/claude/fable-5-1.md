---
title: "Google Cloud 上的 Anthropic Claude Fable 5.1"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-1?hl=zh-cn
---

Google Cloud 上的 Anthropic Claude Fable 5.1 针对自主知识工作和编码进行了优化，可处理长时间运行的复杂异步任务。

> **高级 AI 安全声明：**Google Cloud 上的 Anthropic Claude Fable 5 属于[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)的范围。
>   所有提示和回答最多会存储 30 天，其唯一目的是监控可能违反相关服务条款的滥用行为。如需了解详情，请参阅 [Responsible AI](../../responsible-ai.md) 和[滥用行为监控](../../abuse-monitoring.md#advanced_ai_safety)。

**弃用日期：**不早于 2027 年 3 月 1 日。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn)

| 模型 ID | `claude-fable-5-1` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、图片、PDF - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：1,000,000 - 输出 token 数量上限：128,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 版本 | - `claude-fable-5-1` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us（美国多区域）： eu（欧洲多区域）： 全球端点： |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## 在项目中启用 Google Cloud 上的 Anthropic Claude Fable 5.1

如需在项目中启用 Google Cloud 上的 Anthropic Claude Fable 5.1，请按以下步骤操作：

- 在 Model Garden 中同意[《高级 AI 安全附录》](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)（每个项目只需同意一次）。如需了解详情，请参阅[监控滥用行为](../../abuse-monitoring.md#advanced-ai-safety)。
- 对于在线条款客户，请点击 [Model Garden 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5?hl=zh-cn)上的“启用”以：

  - 在 Model Garden 中回答有关公司和应用场景的相关问题。
  - 在 Cloud Marketplace 中接受 Anthropic 和 Marketplace 服务条款。

- 对于非公开优惠客户：

  - [在 Cloud Marketplace 中接受非公开优惠](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer?hl=zh-cn)（每个结算账号只需接受一次）。
  - 使用 `enableModel` API 启用模型位置

- 根据 Anthropic 的[服务专用条款](https://www.anthropic.com/legal/service-specific-terms) F 部分的要求，为每个模型位置启用与 Anthropic 的提示-回答共享。如需了解详情，请参阅[请求-响应日志记录和共享](../../capabilities/request-response-logging.md#share-requests-responses-with-maas-partners)。
