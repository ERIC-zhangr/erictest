---
title: "合作伙伴模型弃用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/partner-models?hl=zh-cn
---

一段时间后，[MaaS 模型](../partner-models/use-partner-models.md)会被弃用，通常会被更新的模型版本取代。本页面列出了已弃用的 MaaS 模型及其关停日期，以帮助您规划和迁移到更新的模型版本。

## Google Cloud 上的 Anthropic Claude Opus 4.5

Google Cloud 上的 Anthropic Claude Opus 4.5 已于 **2026 年 11 月 23 日弃用**，并将于 **2027 年 1 月 22 日关停**。Google Cloud 上的 Anthropic Claude Opus 4.5 现仅面向现有客户提供。

Google Cloud 上的 Anthropic Claude Opus 4.5 针对编码、智能体、操作电脑和企业工作流进行了优化。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-opus-4-5&hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5?hl=zh-cn)

| 模型 ID | `claude-opus-4-5` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片、 文档 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：64,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 版本 | - `claude-opus-4-5` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：200,000 - 上下文长度：200,000 europe-west1： - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：200,000 - 上下文长度：200,000 asia-southeast1： - QPM：200 - 输入 TPM：2,000,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：200,000 - 上下文长度：200,000 全球端点： - QPM：400 - 输入 TPM：4,000,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：400,000 - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Anthropic Claude Sonnet 4.5

Google Cloud 上的 Anthropic Claude Sonnet 4.5 已于 **2026 年 9 月 29 日弃用**，并将于 **2026 年 11 月 30 日关停**。Google Cloud 上的 Anthropic Claude Sonnet 4.5 现仅面向现有客户提供。

Google Cloud 上的 Anthropic Claude Sonnet 4.5 是 Anthropic 的 Sonnet 类模型，可为实际应用中的智能体提供支持，在编码、计算机使用、网络安全以及处理电子表格等办公文件方面具有强大的能力。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-sonnet-4-5&hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn)

| 模型 ID | `claude-sonnet-4-5` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：100 万（预览版） 20 万（正式版） - 输出 token 数量上限：64,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2025 年 7 月 |
| 版本 | - `claude-sonnet-4-5` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） europe-west1： - QPM：1,800 - 输入 TPM：1,800,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：180,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） asia-southeast1： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） 全球端点： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](../partner-models/claude/use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Anthropic Claude 3 Haiku

Google Cloud 上的 Anthropic Claude 3 Haiku 已于 **2026 年 2 月 23 日弃用**，并将于 **2026 年 8 月 23 日关停**。Google Cloud 上的 Anthropic Claude 3 Haiku 现仅面向现有客户提供。

Google Cloud 上的 Anthropic Claude 3 Haiku 是 Anthropic 最快的视觉和文本模型，能够近乎即时地回答基本的查询，旨在打造模仿人类互动的无缝 AI 体验。

| 模型 ID | `claude-3-haiku` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：8,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2023 年 8 月 |
| 版本 | - `claude-3-haiku` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM: 245 - TPM：600,000（输入和输出） - 上下文长度：200,000 europe-west1： - QPM: 75 - TPM：181,000（输入和输出） - 上下文长度：200,000 asia-southeast1： - QPM: 70 - TPM：174,000（输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Claude 3.5 Haiku

Google Cloud 上的 Claude 3.5 Haiku 已于 **2026 年 1 月 5 日弃用**，并将于 **2026 年 7 月 5 日关停**。Google Cloud 上的 Claude 3.5 Haiku 现仅面向现有客户提供。

Google Cloud 上的 Claude 3.5 Haiku 是 Anthropic 最快且最具成本效益的新一代模型，非常适合速度和经济性重要的应用场景。

[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku?hl=zh-cn)

| 模型 ID | `claude-3-5-haiku` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：8,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2024 年 7 月 |
| 版本 | - `claude-3-5-haiku` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM: 80 - TPM：350,000（输入和输出） - 上下文长度：200,000 europe-west1： - QPM: 90 - TPM：400,000（输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Claude 3.7 Sonnet

Google Cloud 上的 Claude 3.7 Sonnet 已于 **2025 年 11 月 11 日起弃用**，并将于 **2026 年 5 月 11 日关停**。Google Cloud 上的 Claude 3.7 Sonnet 现仅面向现有客户提供。

Google Cloud 上的 Claude 3.7 Sonnet 是用于处理实际的软件工程任务和智能体功能的前沿模型。

| 模型 ID | `claude-3-7-sonnet` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：128,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2024 年 11 月 |
| 版本 | - `claude-3-7-sonnet` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM: 55 - TPM：500,000（[未缓存](../partner-models/claude/use-claude.md#input)的输入和输出） - 上下文长度：200,000 europe-west1： - QPM: 40 - TPM：300,000（[未缓存](../partner-models/claude/use-claude.md#input)的输入和输出） - 上下文长度：200,000 全球端点： - QPM: 35 - TPM：300,000（[未缓存](../partner-models/claude/use-claude.md#input)的输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Claude 3.5 Sonnet v2

Google Cloud 上的 Claude 3.5 Sonnet v2 已于 **2025 年 8 月 20 日弃用**，并将于 **2026 年 2 月 19 日关停**。Google Cloud 上的 Claude 3.5 Sonnet v2 现仅面向现有客户提供。

Google Cloud 上的 Claude 3.5 Sonnet v2 是用于处理实际的软件工程任务和智能体功能的前沿模型。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-3-5-sonnet-v2&hl=zh-cn)

| 模型 ID | `claude-3-5-sonnet-v2` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：8,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2024 年 8 月 |
| 版本 | - `claude-3-5-sonnet-v2` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM: 90 - TPM：540,000（输入和输出） - 上下文长度：200,000 europe-west1： - QPM: 55 - TPM：330,000（输入和输出） - 上下文长度：200,000 全球端点： - QPM: 25 - TPM：140,000（输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Claude 3.5 Sonnet

Google Cloud 上的 Claude 3.5 Sonnet 已于 **2025 年 8 月 20 日弃用**，并将于 **2026 年 2 月 19 日关停**。Google Cloud 上的 Claude 3.5 Sonnet 现仅面向现有客户提供。

在 Anthropic 的各项广泛评估中，Google Cloud 上的 Claude 3.5 Sonnet 的性能全面超越了 Google Cloud 上的 Claude 3 Opus 模型，尽管其速度和费用沿袭了 Google Cloud 上的 Anthropic 中端模型 Claude 3 Sonnet。

| 模型 ID | `claude-3-5-sonnet` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：8,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2024 年 4 月 |
| 版本 | - `claude-3-5-sonnet` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM: 80 - TPM：350,000（输入和输出） - 上下文长度：200,000 europe-west1： - QPM: 130 - TPM：600,000（输入和输出） - 上下文长度：200,000 asia-southeast1： - QPM: 35 - TPM：150,000（输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Jamba 1.5 Large

Jamba 1.5 Large 已于 **2025 年 8 月 27 日弃用**，并将于 **2026 年 2 月 27 日关停**。Jamba 1.5 Large 现仅面向现有客户提供。

AI21 Labs 的 Jamba 1.5 Large 在质量、吞吐量和低成本方面取得了良好的平衡。

[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)

| 模型 ID | `jamba-1.5-large` |
| --- | --- |
| 发布阶段 | 预览版 |
| 支持的输入和输出 | - 输入： 文本、文档 - 输出： 文本 |
| 使用类型 |  |
| 知识截点日期 | 2024 年 3 月 |
| 版本 | - `jamba-1.5-large` |
| 支持的区域 |  |
| 模型可用性 |  |
| 机器学习处理 |  |
| 配额限制 | us-central1： - QPM：20 - TPM：20,000 - 上下文长度：256,000 europe-west4： - QPM：20 - TPM：20,000 - 上下文长度：256,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Jamba 1.5 Mini

Jamba 1.5 Mini 已于 **2025 年 8 月 27 日弃用**，并将于 **2026 年 2 月 27 日关停**。Jamba 1.5 Mini 现仅面向现有客户提供。

AI21 Labs 的 Jamba 1.5 Mini 在质量、吞吐量和低成本方面取得了良好的平衡。

[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)

| 模型 ID | `jamba-1.5-mini` |
| --- | --- |
| 发布阶段 | 预览版 |
| 支持的输入和输出 | - 输入： 文本、文档 - 输出： 文本 |
| 使用类型 |  |
| 知识截点日期 | 2024 年 3 月 |
| 版本 | - `jamba-1.5-mini` |
| 支持的区域 |  |
| 模型可用性 |  |
| 机器学习处理 |  |
| 配额限制 | us-central1： - QPM：50 - TPM：60,000 - 上下文长度：256,000 europe-west4： - QPM：50 - TPM：60,000 - 上下文长度：256,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## Google Cloud 上的 Claude 3 Opus

Google Cloud 上的 Anthropic Claude 3 Opus 已于 **2025 年 6 月 30 日弃用**，并已于 **2025 年 8 月 1 日关停**。Google Cloud 上的 Claude 3 Opus 现仅面向现有客户提供。

Google Cloud 上的 Anthropic Claude 3 Opus 是一个强大的 AI 模型，在处理高度复杂的任务方面的表现绝佳。它能够处理开放式提示和背后可能的方案，具有出色的流利度和真人理解能力。 Google Cloud 上的 Claude 3 Opus 针对以下应用场景进行了优化：

- 任务自动化，例如互动式编码和规划，或在 API 和数据库之间执行复杂的操作。
- 研究和开发任务，诸如研究综述、集思广益及 Hypothesis Generation，以及产品测试。
- 策略任务，例如对图表和图形、财务数据和市场趋势进行高级分析，并以此为基础进行预测。
- 视觉任务，例如处理图片以返回文本输出。此外，还可以分析图表、图形、技术图解、报告和其他直观内容。

| 模型 ID | `claude-3-opus` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：200,000 - 输出 token 数量上限：8,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2023 年 8 月 |
| 版本 | - `claude-3-opus` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM：20 - TPM：105,000（输入和输出） - 上下文长度：200,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |
