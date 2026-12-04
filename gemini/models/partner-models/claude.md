---
title: "Google Cloud 模型上的 Anthropic Claude"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude?hl=zh-cn
---

> **注意**：Anthropic 模型不是 Google 产品，其在 Gemini Enterprise Agent Platform 中的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

Google Cloud 上的 Anthropic Claude 模型以 API 形式提供全代管式无服务器模型。如需在 Agent Platform 上使用 Claude 模型，请直接向 Agent Platform API 端点发送请求。由于 Anthropic Claude 模型使用托管式 API，因此无需预配或管理基础设施。如需改为在 Anthropic 管理的基础设施上使用 Anthropic 的 Claude 开发者平台，请参阅[在 Google Cloud 上使用 Claude 模型（Anthropic 管理）](claude/anthropic-managed.md)。

您可以流式传输 Claude 回答，以降低对最终用户延迟的感知度。流式回答使用服务器发送的事件 (SSE) 来逐步流式传输回答。

您可以按实际用量（随用随付）或按固定费用（使用[预配吞吐量](../provisioned-throughput.md)时）为 Claude 模型付费。如需了解随用随付定价，
请参阅 [Google Cloud Vertex AI 价格页面上的 Anthropic Claude 模型](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn#anthropics-claude-models)。

## 可用的 Claude on Google Cloud 模型

> **重要提示：**通过智能体平台访问 Claude on Google Cloud 模型符合 FedRAMP High 要求，并在 Google Cloud FedRAMP High 授权边界内运行。

Anthropic 提供了以下模型，可在 Gemini Enterprise Agent Platform 中使用。如需访问 Claude on Google Cloud 模型，请前往其 Model Garden 模型卡片。

Anthropic 的 Claude 模型支持 Agent Platform 请求-响应日志记录。启用提示和完成活动的 30 天请求-响应日志记录，以跟踪用户滥用模型的行为。如需了解详情，请参阅[记录请求和响应](../capabilities/request-response-logging.md)。

如需记录每个 Claude 请求的词元数量、延迟时间和错误，而不存储提示或回答，请参阅[记录推理请求元数据](../capabilities/inference-metadata-logging.md)。如需了解 Claude 字段名称，请参阅 [Claude 模型的词元数](../capabilities/inference-metadata-logging.md#claude-models)。

### 验证模型启用状态

合作伙伴模型启用是特定于项目的，通过 Google Cloud Marketplace 授权进行管理，而不是通过项目范围的 Agent Platform API 设置进行管理。如需了解所需的角色和组织政策，请参阅[向用户授予对合作伙伴模型的访问权限](use-partner-models.md#grant-permissions)。

如需验证 Claude 模型是否已启用，请在Google Cloud 控制台中选择您的项目，然后在 Model Garden 中打开模型卡片：

- 如果为项目启用了模型，则模型卡片会显示使用操作，例如**查看代码**或**打开笔记本**。
- 如果未为项目启用该模型，则模型卡片会显示**启用**或**请求访问权限**。

不支持使用 Google Cloud CLI 或 Agent Platform API 列出为项目启用的合作伙伴模型。`gcloud ai model-garden models list` 命令会列出公开的 Model Garden 目录，而不是按项目的 Cloud Marketplace 授权进行过滤。

## Claude Fable 模型

cognition

[Google Cloud 上的 Anthropic Claude Fable 5.2](claude/fable-5-2.md)

      专为技术和科学工作而设计，包括编码和金融。

cognition
[Google Cloud 上的 Anthropic Claude Fable 5.1](claude/fable-5-1.md)
针对自主知识工作和编码进行了优化，可处理长时间运行的复杂异步任务。

cognition
[Google Cloud 上的 Anthropic Claude Fable 5](claude/fable-5.md)
针对自主知识工作和编码进行了优化，可使用智能体 Harness 处理长时间运行的复杂异步任务。

## Claude Opus 模型

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 5.5](claude/opus-5-5.md)
Anthropic 最先进的 Opus 模型，可为长期运行的智能体提供支持，同时提升编程和专业工作表现。

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 5](claude/opus-5.md)
Anthropic 的高智能模型，专为编码、智能体和专业工作而构建。

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 4.8](claude/opus-4-8.md)
一款专为编码和智能体打造的高智能 Opus 模型，可为企业工作流提供深度推理。

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 4.7](claude/opus-4-7.md)
针对编码、企业智能体、界面设计和多日企业工作流进行了优化。

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 4.6](claude/opus-4-6.md)
针对编码、企业智能体、实时运营工作流和专业工作进行了优化。

arrow_selector_tool
[Google Cloud 上的 Anthropic Claude Opus 4.5](claude/opus-4-5.md)
针对编码、智能体、计算机使用和庞大的企业工作流进行了优化。

## Claude Sonnet 模型

graph_5
[Google Cloud 上的 Anthropic Claude Sonnet 5.5](claude/sonnet-5-5.md)
专为大规模编码、智能体和专业工作打造。

graph_5
[Google Cloud 上的 Anthropic Claude Sonnet 5](claude/sonnet-5.md)
专为大规模编码、智能体和专业工作而构建。

graph_5
[Google Cloud 上的 Anthropic Claude Sonnet 4.6](claude/sonnet-4-6.md)
具备大规模前沿智能能力，专为编码、代理、网络安全和企业工作流而打造。

graph_5
[Google Cloud 上的 Anthropic Claude Sonnet 4.5](claude/sonnet-4-5.md)
专为赋能实际应用中的智能体而打造，在编码、计算机使用和办公文件处理方面具备强大能力。

## Claude Haiku 模型

raven
[Google Cloud 上的 Anthropic Claude Haiku 5.5](claude/haiku-5-5.md)
高性能、高性价比的模型，专为编码、子智能体和对延迟敏感的大规模体验而构建。

raven
[Google Cloud 上的 Anthropic Claude Haiku 4.5](claude/haiku-4-5.md)
高性能模型，兼具速度和成本效益，可大规模赋能免费产品和对延迟敏感的体验。

## Google Cloud 上的 Claude 模型（由 Anthropic 管理）

**Google Cloud 上的 Claude 模型（由 Anthropic 管理）**是一项服务，可让您在 Google Cloud中使用 Anthropic 的 Claude 开发者平台。在 Anthropic 发布最新功能（包括新模型和研究预览版）的当天，您就可以通过它来使用这些功能。

如需了解详情，请参阅[在 Google Cloud 上使用 Claude 模型（由 Anthropic 管理）](claude/anthropic-managed.md)。
