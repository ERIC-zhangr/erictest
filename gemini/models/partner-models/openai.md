---
title: "OpenAI GPT 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai?hl=zh-cn
---

> **非公开预览版**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。
>
>  非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

OpenAI 合作伙伴模型已在 Gemini Enterprise Agent Platform 上推出非公开预览版。您可以通过 OpenAI Responses API 调用这些模型。

## 申请非公开预览版访问权限

如需申请对 OpenAI 合作伙伴模型的非公开预览版访问权限，请与您的 Google Cloud 客户支持团队联系。如果贵组织的政策限制了模型访问权限，请[在该政策中允许使用该模型](../control-model-access.md)。

在启用模型之前，请先查看 OpenAI 合作伙伴模型的[条款](../../index.md#terms)。

## 条款

以下是 Agent Platform 上 OpenAI 合作伙伴模型的默认条款。如果您有单独的协议或非公开优惠，则可能适用不同的条款。

- **OpenAI 条款：**[OpenAI 服务协议 - Google Cloud](https://terms-gcp.openai.chatgpt.site/) 是您与 OpenAI 之间针对 OpenAI 合作伙伴模型的默认协议。
- **Google Cloud 条款：**您与 Google 达成的协议适用于您对 Agent Platform 和其他 Google Cloud 服务的使用。此协议包含本文档顶部的通知中所述的正式发布前条款。

## 可用的 OpenAI 模型

Gemini Enterprise Agent Platform 上提供的 OpenAI 合作伙伴模型包括 Astra、Sol、Terra 和 Luna 系列中的旗舰模型。这些旗舰模型具有以下核心功能：

- **1,050,000 个 token 的上下文窗口：**支持最多 922,000 个输入 token 和 128,000 个输出 token。
- **多模态输入：**接受文本和图片输入，并返回文本输出。
- **可配置的推理力度：**控制推理期间生成的推理 token 数量。
- **多区域端点：**支持全球端点 (`global`) 和美国多区域端点 (`us`)。
- **长上下文价格层级：**输入 token 数量超过 272,000 的请求将按长上下文价格计费。

### 模型系列

OpenAI 将这些模型分为四个不同的系列：

- **GPT Astra 系列：**功能最强大的合作伙伴模型，适用于复杂的多步推理、困难的工程任务和长跨度智能体工作流。
- **GPT Sol 系列：**专为自主编码、智能体工具编排和复杂分析工作负载而构建的旗舰合作伙伴模型。
- **GPT Terra 系列：**高吞吐量、成本均衡的推理模型，专为一般企业工作负载和高容量自动化而构建。
- **GPT Luna 系列：**低延迟合作伙伴模型，针对快速编码辅助和对延迟敏感的企业工作负载进行了优化。

## GPT Astra 模型

cognition
[GPT 6.2 Astra](openai/gpt-6-2-astra.md)
      (`gpt-6.2-astra`)
OpenAI (`gpt-6.2-astra`) 推出的高性能合作伙伴模型，专为要求严苛的专业工作而打造，例如复杂的编码和遵循模板的交付成果。

cognition
[GPT 6.0 Astra](openai/gpt-6-astra.md) (`gpt-6-astra`)
OpenAI (`gpt-6-astra`) 提供的功能最强大的合作伙伴模型，专为复杂的多步推理、困难的工程任务和长跨度 Agentic Workflows 而构建。

## GPT Sol 模型

arrow_selector_tool
[GPT 6.2 Sol](openai/gpt-6-2-sol.md)
      (`gpt-6.2-sol`)
来自 OpenAI (`gpt-6.2-sol`) 的快速、多功能合作伙伴模型，专为日常专业工作而构建，例如功能实现、调试、代码审核和周期性工作流。

arrow_selector_tool
[GPT 6.1 Sol](openai/gpt-6-1-sol.md) (`gpt-6.1-sol`)
OpenAI (`gpt-6.1-sol`) 的旗舰合作伙伴模型，专为自主编码、智能体工具编排和复杂分析工作负载而构建。

## GPT Terra 模型

graph_5
[GPT 6.1 Terra](openai/gpt-6-1-terra.md) (`gpt-6.1-terra`)
OpenAI (`gpt-6.1-terra`) 推出的高吞吐量、成本均衡的推理模型，专为通用企业工作负载和高容量自动化而构建。

## GPT Luna 模型

bolt
[GPT 6.0 Luna](openai/gpt-6-luna.md) (`gpt-6-luna`)
来自 OpenAI (`gpt-6-luna`) 的低延迟合作伙伴模型，针对快速交互式编码助手和对延迟敏感的企业工作负载进行了优化。

## 功能可用性

Agent Platform 上的 OpenAI 模型会公开 OpenAI Responses API，同时使用 Google Cloud Identity and Access Management (IAM) 和 OAuth 2.0 凭证进行身份验证。在非公开预览版期间，Agent Platform 不支持直接 OpenAI API 中的部分托管工具、端点和功能。如需详细了解功能，请参阅 OpenAI 的[非公开预览版功能可用性](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/)指南。

| 功能或特性 | 直接使用 OpenAI API | Agent Platform（非公开预览版） | 详细信息 |
| --- | --- | --- | --- |
| API 请求和端点 |  |  |  |
| Responses API | 支持 | 支持 | 在 `publishers/openai/v1/responses` 的 `global` 和 `us` 多区域端点上提供。请参阅[调用 Responses API](openai/responses.md)。 |
| 流式响应 | 支持 | 支持 | 使用服务器发送的事件 (SSE) 流式传输增量文本和工具事件。 |
| Chat Completions、Assistants、Decisions 和 Sandbox API | 支持 | 不支持 | 在非公开预览版中，仅 Responses API 可用。不支持 Chat Completions、Assistants、Decisions API、Sandbox API 和远程代码执行沙盒。 |
| 批量、后台和实时 (WebSocket) API | 支持 | 不支持 | 不支持异步批处理、后台模式、流式传输恢复、输入 token 计数和 Realtime API（WebSocket 连接）。 |
| 输出和推理 |  |  |  |
| 函数调用和结构化输出 | 支持 | 支持 | 支持客户端并行和异步函数调用、JSON 架构结构化输出以及 JSON 模式。 |
| 可配置的推理工作量 | 支持 | 支持 | 支持推理工作量级别和跨轮次加密推理 token。 |
| 推理摘要 | 支持 | 支持 | 支持模型推理摘要。 |
| 原始推理模式 | 不支持 | 不支持 | 不支持原始推理模式。 |
| 工具和集成 |  |  |  |
| 客户端工具和搜索 | 支持 | 支持 | 支持客户端函数调用、并行工具调用、结构化函数实参、自定义工具、客户端工具搜索、客户端运行的 MCP 和客户端 shell 工具。 |
| 托管式 OpenAI 工具和 Google 网页搜索 | 支持 | 不支持 | 不支持托管式 Google 网页搜索、文件搜索、代码解释器、向量存储区和远程 MCP 服务器。工具在客户端运行。 |
| Codex CLI 和 Codex 桌面应用 | 支持 | 支持（API 模式） | 使用 Google Cloud OAuth 凭据在开发者工作站上针对 Agent Platform 端点在本地运行。不支持托管式 Codex Cloud。 |
| 文档和媒体 |  |  |  |
| 多模态图片和文件输入 | 支持 | 支持 | 支持内嵌图片输入和直接 PDF 文本提取。 |
| 对话状态和缓存 |  |  |  |
| 对话压缩 | 支持 | 支持 | 支持独立的 `POST .../responses/compact` 端点，可将对话记录压缩为加密的压缩项。 |
| 提示缓存 | 支持 | 支持 | 支持隐式和显式提示缓存。请参阅[提示缓存](../../index.md#prompt-caching)。 |
| Flex 模式 | 支持 | 不支持 | 不支持 OpenAI 灵活模式定价和执行。 |
| 区域和企业可用性 |  |  |  |
| 区域库存状况（亚太地区和欧盟） | 支持 | 不支持 | 在非公开预览版中，只有 `global` 端点和 `us` 多区域端点可用。亚太地区、欧盟和单区域端点不可用。 |
| 旧版、媒体、Cyber 和专用模型 | 支持 | 不支持 | 仅支持此页面上列出的 GPT 6.0、6.1 和 6.2 合作伙伴模型。不支持旧版模型、图片模型、语音和音频模型、Cyber 模型以及其他专用模型。 |
| Model Armor | 不适用 | 不支持 | 在非公开预览版期间，OpenAI 合作伙伴模型不支持 Model Armor 安全过滤器。 |
| FedRAMP 高风险级别 | 不适用 | 不支持 | 在非公开预览版期间，OpenAI 合作伙伴模型不支持 FedRAMP High 授权。 |

## 提示缓存

OpenAI 在模型中实现提示缓存，而不是在 Agent Platform 中实现。当请求重复使用相同提示前缀时，提示缓存可以缩短延迟时间并降低费用。

Agent Platform 上的 OpenAI 模型支持以下类型的提示缓存：

- **隐式缓存：**模型会自动缓存符合条件的提示前缀。您无需更改请求。
- **显式缓存：**您在 Responses API 请求中添加提示缓存控件。通过这些控件，您可以选择模型将提示的哪些部分写入缓存。

默认情况下，缓存条目的最短生命周期为 30 分钟。模型可能会将缓存条目保留更长时间。模型写入缓存或从缓存中读取的 token 的计费费率与标准输入费率不同。如需了解费率，请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。

如需详细了解提示缓存的工作原理、显式缓存的请求字段以及如何设计提示结构，请参阅 OpenAI [提示缓存](https://developers.openai.com/api/docs/guides/prompt-caching)文档。

## 数据记录、数据保留和无人工审核

默认情况下， Google Cloud 会记录并保留提示和回答长达 30 天，以便监控滥用行为。在非公开预览版期间，Google 和 OpenAI 都不会对客户提示或回答进行人工审核。

- **默认 30 天安全保留期 Google Cloud：**
  Agent Platform 上的 OpenAI 合作伙伴模型在 Google 的[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)中被指定为“高级 AI”模型。如需启用这些模型，您需要在 Model Garden 中提供一次性项目同意。此同意声明允许 Google Cloud 在 Google 拥有的美国存储空间中记录提示和回答，最长可保留 30 天，仅用于检测滥用行为和违规行为。
- **非公开预览版期间不进行人工审核：**在非公开预览版期间，Google 和 OpenAI 都不会使用人工审核员来评估客户提示、文件输入或模型回答。自动化分类器和安全系统会评估服务边界内的请求。
- **不用于模型训练：**Google 和 OpenAI 都不会使用客户的提示、输入或回答来训练、微调或改进任何 AI/机器学习模型。

如需了解详情，请参阅[滥用行为监控](../abuse-monitoring.md)。

## 零数据保留 (ZDR)

每个合作伙伴模型提供商都可以自行定义零数据保留的范围、资格要求以及请求和审批流程。如需了解详情，请参阅[合作伙伴模型](../../resources/zero-data-retention.md#partner-models)。

Google 不会为 OpenAI 合作伙伴模型定义零数据保留 (ZDR)。如需了解 OpenAI 对 ZDR 的定义，请参阅 [OpenAI 如何定义 ZDR](../../index.md#zdr-definition)。

ZDR 仅适用于已获批准的Google Cloud 项目中的 OpenAI 合作伙伴模型。它不适用于您在同一项目中使用的其他模型。

ZDR 在 Google Cloud 项目级进行配置，默认情况下，Agent Platform 上的所有 OpenAI 合作伙伴模型均处于停用状态。在 ZDR 获得批准并对您的项目生效之前，请求仍需遵守[《高级 AI 安全附录》](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)中规定的 30 天滥用监控日志要求。此外，在 Model Garden 中启用模型时，系统仍会显示附录同意提示。为项目启用 ZDR 后，Google Cloud 不会对该项目中向 OpenAI 合作伙伴模型发出的请求应用 30 天滥用监控日志记录。

现有的直接 OpenAI API ZDR 批准或在 API 请求中设置 `store: false` 不会在智能体平台上配置 ZDR。设置 `store: false` 会将请求配置为无状态，但不会授予或保证 ZDR。ZDR 需要获得 OpenAI 的项目级批准，并在初始配置期间进行确认。

### OpenAI 如何定义 ZDR

OpenAI 在以下 OpenAI 文档中介绍了 ZDR 的工作原理：

- [OpenAI 平台中的数据控制功能](https://developers.openai.com/api/docs/guides/your-data#zero-data-retention)：OpenAI 对 ZDR 和其他数据保留控制功能的定义。
- [Google Cloud上的 OpenAI](https://developers.openai.com/api/docs/guides/google-cloud#data-retention)： Google Cloud上 OpenAI 模型的数据保留。

### 请求 ZDR 并验证激活

如需为 Google Cloud 项目启用 ZDR，请按以下步骤操作：

1. 请与您的 Google Cloud 客户支持团队联系，并提供您希望 ZDR 涵盖的Google Cloud 项目 ID 和项目编号。
2. 您的 Google Cloud 客户支持团队会将您的请求提交给 OpenAI。OpenAI 会进行审核，并决定是否为您的组织和指定项目批准 ZDR。
3. OpenAI 批准 ZDR 并发出确认后，Google Cloud 会将 ZDR 配置应用于您已获批准的Google Cloud 项目。此配置会在 24 小时内分发到所有服务基础架构。
4. 分发完成后，ZDR 将对已获批准的Google Cloud 项目生效。在 Model Garden 的模型页面上查看是否存在**零数据保留功能已启用**横幅，以验证 ZDR 是否处于启用状态。启用模型时，系统不再显示《高级 AI 安全附录》同意提示。

另请参阅 [Agent Platform 和零数据保留](../../resources/zero-data-retention.md)。

## 后续步骤

- 了解如何使用 [Responses API](openai/responses.md)。
- 在[将 OpenAI Codex 连接到 Google Cloud](openai/codex.md) 中配置开发者工具。
- 查看[监控滥用行为](../abuse-monitoring.md)和[零数据保留](../../resources/zero-data-retention.md)。
- 在 OpenAI 的[非公开预览版功能可用性](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/)指南中比较功能。
- 探索 OpenAI 的 [Google Cloud 上的 OpenAI](https://developers.openai.com/api/docs/guides/google-cloud) 和[将 Codex 连接到 Google Cloud Vertex AI](https://developers.openai.com/codex/enterprise/connect-to-vertex-ai) 指南。
