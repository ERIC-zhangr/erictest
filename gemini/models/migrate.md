---
title: "迁移到最新的 Gemini 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate?hl=zh-cn
---

本指南介绍了如何将应用更新到最新版 Gemini。本指南假定您的应用在使用旧版 Gemini。如需了解如何在 Gemini Enterprise Agent Platform 中开始使用 Gemini，请参阅[开始使用 Gemini Enterprise Agent Platform](start.md)。

本指南未介绍如何将应用从 Vertex AI SDK 切换到当前的 Google Gen AI SDK。如需了解相关信息，请参阅我们的 [Vertex AI SDK 迁移指南](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk?hl=zh-cn)。

## 有哪些变化？

将大多数生成式 AI 应用更新到最新版 Gemini 时，只需要对代码或提示进行少量更改。不过，部分应用可能需要进行提示调整。在未用新版本先行测试提示的情况下，很难预见需要进行何种改动。建议在完全迁移之前进行全面测试。如需有关如何创建有效提示的建议，请参阅我们的[提示策略指南](prompts/prompt-design-strategies.md)。使用我们的[提示健康状况检查清单](prompts/prompt-design-strategies.md#prompt-health-checklist)来帮助查找和修复提示问题。

### Token 计数报告更新

您可能会发现，报告的 token 数量有所增加，这是正常现象，因为我们升级后的基础架构现在可以准确捕获所有请求组件，包括响应 schema 和函数调用等复杂元数据，而这些元数据之前被旧系统低估了。

只有在出现某些[破坏性更改](../index.md#breaking-changes)或要使用 Gemini 的新功能时，才需要对代码进行大规模更改。

## 我应该迁移到哪个 Gemini 模型？

您应使用的 Gemini 模型取决于您应用的需求：

| 功能 | [3.1 Pro](gemini/3-1-pro.md) | [3.5 Flash-Lite](gemini/3-5-flash-lite.md) | [3.5 Flash](gemini/3-5-flash.md) | [3.6 Flash](gemini/3-6-flash.md) | [3.7 Flash](gemini/3-7-flash.md) | [3.8 Flash](gemini/3-8-flash.md) | [4 Neon](gemini/4-neon.md) | [4 Hydrogen](gemini/4-hydrogen.md) | [4 Argon](gemini/4-argon.md) | [4 碳](gemini/4-carbon.md) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 发布阶段 | 预览 | GA | GA | GA | GA | GA | GA | GA | GA | GA |
| 输入模态 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 | 文本、 图片、 音频、 视频 |
| 输出模态 | 文本 | 文本 | 文本 | 文本 | 文本 | 文本 | 文本 | 文本 | 文本 | 文本 |
| 上下文窗口，token 总限额 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 |
| 输出上下文长度 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 1,048,576 | 1,048,576 | 1,048,576 | 1,048,576 |
| [使用 Google 搜索建立依据](grounding/grounding-with-google-search.md) |  |  |  |  |  |  |  |  |  |  |
| [函数调用](tools/function-calling.md) |  |  |  |  |  |  |  |  |  |  |
| [代码执行](tools/code-execution.md) |  |  |  |  |  |  |  |  |  |  |
| [隐式上下文缓存（内存中）](context-cache/context-cache-overview.md) |  |  |  |  |  |  |  |  |  |  |
| [隐式上下文缓存（持久）](context-cache/context-cache-overview.md) |  |  |  |  |  |  |  |  |  |  |
| [显式上下文缓存](context-cache/context-cache-overview.md) |  |  |  |  |  |  |  |  |  |  |
| [批量推理](capabilities/batch-inference.md) |  |  |  |  |  |  |  |  |  |  |
| [Gemini Live API](live-api.md) |  |  |  |  |  |  |  |  |  |  |
| [微调](tuning.md) |  |  |  |  |  |  |  |  |  |  |
| 延迟时间 |  |  |  |  |  |  |  |  |  |  |
| [弃用日期](model-versions.md) |  | 2027 年 7 月 21 日或之后 | 2027 年 5 月 19 日或之后 | 2027 年 1 月 28 日 | 2027 年 1 月 28 日 | 2027 年 9 月 2 日或之后 |  |  | 2027 年 10 月 13 日或之后 |  |

## 开始迁移之前

在开始迁移流程之前，您应考虑以下事项：

- [信息安全 (InfoSec)、治理和监管审批](../index.md#infosec-and-governance)
- [位置可用性](../index.md#location-availability)
- [基于模态和基于 token 的定价差异](../index.md#pricing-differences)
- [购买或更改预配吞吐量订单](../index.md#provisioned-throughput)
- [监督式微调](../index.md#supervised-fine-tuning)
- [回归测试](../index.md#regression-testing)

### 信息安全、治理和监管审批

请尽早获得您所在企业的信息安全 (InfoSec)、风险管理与合规团队的批准。务必涵盖所有特定的风险和合规性规则，尤其是在医疗保健和金融等严格监管行业。

> **注意**：安全控制措施的支持情况因模型而异。如需详细了解每种 Gemini 模型的支持级别，请参阅[安全控制措施指南](security-controls.md)。

### 位置可用性

Gemini Enterprise Agent Platform 上的 Google 及合作伙伴模型以及生成式 AI 功能通过特定[区域级端点](https://cloud.google.com/about/locations?hl=zh-cn)和[全球端点](../resources/locations.md#global-endpoint)提供。全球端点覆盖全球，与单区域相比，可提供更高的可用性和可靠性。

区域级端点的可用性因模型而异。有关每个模型的详情，请参阅我们的[位置指南](../resources/locations.md)。

### 基于模态和基于 token 的定价差异

不同 Gemini 模型的定价各不相同。我们的[价格页面](../generative-ai/pricing.md)列出了每种模型的所有模态（文本、代码、图片、语音等）的费用。

> **注意：**Gemini 2 及更高版本的模型按 token 数对输入和输出内容计费。

### 购买或更改预配吞吐量订单

如有需要，请[购买更多预配吞吐量](provisioned-throughput/purchase-provisioned-throughput.md#place-an-order)或[更改现有的预配吞吐量订单](provisioned-throughput/purchase-provisioned-throughput.md#change-order)。

### 监督式微调

最新的 Gemini 模型可提供更优质的输出。这意味着您的应用可能不再需要经过微调的模型。如果您的应用使用旧版 Gemini 模型进行[监督式微调](gemini-supervised-tuning.md)，请先使用最新模型测试您的应用，但不进行微调，然后评估结果。

如果您选择使用监督式微调，则无法迁移旧版 Gemini 中已有的调优后模型。您需要针对新版 Gemini 运行新的调优作业。

在调优新的 Gemini 模型时，请先使用默认调优设置。请勿重复使用先前 Gemini 版本中的超参数值，因为调优服务已针对最新版本进行了优化。
 重复使用旧设置可能不会获得理想的结果。

### 回归测试

升级到最新版 Gemini 时，您需要进行以下三种主要类型的回归测试：

1. **代码回归测试**：从软件工程和开发者运维 (DevOps) 角度进行回归测试。此类回归测试**始终是必需的**。
2. **模型性能回归测试**：从数据科学或机器学习的角度进行回归测试。这意味着，要确保新的 Gemini 模型版本提供的输出至少与之前的版本保持相同的质量水平。

   模型性能回归测试是指在系统或其底层模型发生变化时执行的模型评估。具体包括：

  - **离线性能测试**：在专用实验环境中，根据各种模型输出质量指标判断模型输出质量的测试。
  - **在线模型性能测试**：在实时的在线部署中，根据暗示或明示方式的用户反馈来判断模型输出质量的测试。

3. **负载测试**：这些测试用于检查应用同时处理大量请求的能力。使用[预配吞吐量](provisioned-throughput.md)的应用**必须**进行负载测试。

## 如何迁移到最新版本

以下部分概述了迁移到最新版 Gemini 的步骤。为了获得最佳效果，请按顺序完成这些步骤。

### 1. 记录模型评估和测试要求

1. 准备好重复执行您在最初构建应用时所做的任何相关评估，以及此后所做的任何评估。
2. 如果您的现有评估无法充分涵盖或衡量您应用执行的所有任务，则还应设计并准备更多评估。您可以使用我们的[评估 playbook](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples/tree/main/genai-on-vertex-ai/gemini/evals_playbook) 和[评估 recipe](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples/tree/main/genai-on-vertex-ai/gemini/model_upgrades)，以帮助您快速上手。
3. 如果您的应用涉及 RAG、工具使用、复杂的 Agentic Workflows 或提示词链，请确保现有评估数据支持独立评估每个组件。如果不能，请收集每个组件的输入-输出样本。
4. 如果您的应用属于关键业务或是一个面向用户的大型实时系统的组成部分，则应包含在线评估。

### 2. 升级代码并运行测试

升级代码需要进行三项主要更改：

- [升级到 Google Gen AI SDK](../index.md#upgrade-sdk)
- [更改 Gemini 调用](../index.md#change-calls)
- [修复破坏性代码变更](../index.md#breaking-changes)

以下部分将更详细地介绍这些变更。

#### 升级到 Google Gen AI SDK

如果您的 Gemini 1.x 应用使用 Vertex AI SDK，请改用 Google Gen AI SDK。如需了解详情（包括使用 Google Gen AI SDK 进行类似调用的代码示例），请参阅我们的 [Vertex AI SDK 迁移指南](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk?hl=zh-cn)。2026 年 6 月之后发布的 Vertex AI SDK 将不再支持 Gemini，并且新的 Gemini 功能也只会在 Google Gen AI SDK 中提供。

我们强烈建议您更新到 `google-genai` SDK 版本 `2.0.0` 或更高版本，以便充分利用 Gemini 3.5 Flash 及更高版本模型中的所有新功能。

如果您刚开始使用 Google Gen AI SDK，请参阅[通过 Google Gen AI SDK 开始使用 Google 生成式 AI 服务](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/sdk/intro_genai_sdk.ipynb)笔记本。

#### 更改 Gemini 调用

更新预测代码以使用最新的 Gemini 模型之一。这意味着，您至少需要更改模型端点名称。

具体的代码更改将因您构建应用的方式而异，尤其取决于您使用的是 Google Gen AI SDK 还是 Vertex AI SDK。

在进行代码更改后，请运行代码回归测试及其他软件测试，以确保代码能够按预期运行。此步骤会检查代码是否正常运行，但不会检查模型回答的质量。

#### 修复破坏性代码变更

- **动态检索**：改用[依托 Google 搜索进行接地](grounding/grounding-with-google-search.md#dynamic-retrieval)。此功能需要使用 [Google Gen AI SDK](sdks/overview.md)，Vertex AI SDK 不支持此功能。
- 内容过滤条件：请留意[默认内容过滤器设置](capabilities/configure-safety-filters.md#how_to_configure_content_filters)；如果您的代码依赖于已更改的默认设置，请相应更改代码。
- [**`Top-K` token 采样参数**](capabilities/content-generation-parameters.md#top-k)：`gemini-1.0-pro-vision` 之后的模型不再支持更改该 `Top-K` 参数。
- **思考**：Gemini 3 Pro 及更高版本的模型使用 `thinking_level` 参数，而不是 `thinking_budget`。如需了解详情，请参阅[控制模型思考](thinking.md#budget)。
- **思路签名**：对于 Gemini 3 Pro 及更高版本模型，如果某个对话轮次需要思路签名但未提供，模型会返回错误，而不是警告。请参阅[思路签名](thinking/thought-signatures.md)。
- **媒体分辨率和词元化**：Gemini 3 Pro 及更高版本模型使用可变序列长度进行媒体词元化，而不是平移和扫描，并且为图片、PDF 和视频设置了新的默认分辨率和词元费用。请参阅[图片理解](capabilities/image-understanding.md#image-tokenization)和[视频理解](capabilities/video-understanding.md#video-tokenization)。
- **使用情况元数据**：对于 Gemini 3 Pro 及更高版本模型，`usage_metadata` 中的 PDF 词元数会报告为 `IMAGE` 模态，而不是 `DOCUMENT`。
- **图像分割**：Gemini 3 Pro 及更高版本模型不支持图像分割。
- **多模态函数响应**：对于 Gemini 3 Pro 及更高版本模型，您可以在函数响应中包含图片和 PDF 数据。请参阅[多模态函数响应](tools/function-calling.md#mm-fr)。
- **PDF 处理**：对于 Gemini 3 Pro 及更高版本模型，在处理扫描的 PDF 时，默认情况下不使用 OCR。

此步骤仅涉及代码更改。您可能需要在稍后进行其他更改，但请等到开始评估后再进行。评估完成后，请根据评估结果考虑进行以下调整：

- 如果您想要从动态检索改为使用新功能，则可能需要调整系统指令以便控制何时使用 Google 搜索（例如 `"Only generate queries for the Google Search tool if the user asks about sports. Don't generate queries for any other topic."`）。不过，在评估之前不必着急更改提示。
- 如果您之前使用了 `Top-K` 参数，则需要调整其他 token 采样参数（例如 [`Top-P`](capabilities/content-generation-parameters.md#top-p)），以获得类似的结果。

### 3. 运行离线评估

重复您最初开发和发布应用时所做的评估、此后所做的任何离线评估，以及您在[第 1 步](../index.md#document-requirements)中确定的任何其他评估。如果您仍然认为自己的评估未能充分涵盖应用的范围，则还可执行进一步的评估。

如果您没有自动运行离线评估的方法，不妨考虑使用 [Gen AI Evaluation Service](evaluation-overview.md)。

如果您的应用使用微调，请先执行离线评估，然后再使用最新版本 Gemini 重新调优模型。最新模型可提供更优质的输出，这意味着您的应用可能不再需要经过微调的模型。

### 4. 审查评估结果并对您的提示和超参数进行调优

如果您的离线评估结果显示应用的性能还有所下降，请改进应用，直到其性能与旧版模型相当。为此，请执行以下操作：

- 以迭代方式优化提示，以提高其性能（“爬山”算法）。
  如果您刚开始接触爬山算法，请参阅 [Vertex Gemini 爬山算法在线训练](https://cloudonair.withgoogle.com/events/vertex-gemini-hill-climbing-your-way-to-optimal-prompts)。
  [Gemini Enterprise Agent Platform 提示优化器](prompts/prompt-optimizer.md)（[示例笔记本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)）也可以提供帮助。
- 如果您的应用受到动态检索和 Top-K 相关的[破坏性更改](../index.md#breaking-changes)的影响，可以尝试调整提示和 token 采样参数。

### 5. 运行负载测试

如果您的应用需要达到一定的最低吞吐量，请执行负载测试，确保最新版本的应用能够满足您的吞吐量要求。

负载测试必须在在线评估之前进行，因为在线评估涉及将模型公开给实时流量。在此步骤中可使用您现有的负载测试工具和插桩。

如果您的应用已满足吞吐量需求，不妨考虑使用[预配吞吐量](provisioned-throughput.md)。您需要额外的短期预配吞吐量来覆盖负载测试，同时让当前的预配吞吐量订单继续处理生产流量。

### 6. （可选）运行在线评估

只有在离线评估结果显示 Gemini 输出质量足够高且您的应用需要进行在线评估时，才进一步进行在线评估。

在线评估是一种特定的在线测试。尝试使用您组织现有的在线评估工具和方法。例如：

- 如果您的组织经常进行 [A/B 测试](https://en.wikipedia.org/wiki/A%2FB_testing)，则可以执行一项测试来将应用的当前版本与最新 Gemini 版本进行对比。
- 如果您的组织经常使用 [Canary 部署](https://en.wikipedia.org/wiki/Feature_toggle#Canary_release)，请将最新模型与 Canary 部署搭配使用，并衡量用户行为的变化。

您还可以通过在应用中添加新的反馈和衡量功能来进行在线评估。不同的应用需要不同的反馈方法。例如：

- 在模型输出旁边添加“我喜欢”和“不喜欢”按钮，并在旧版模型与最新 Gemini 模型之间对这两种按钮的选择比率进行比较。
- 并排向用户展示旧版模型和最新模型的输出，并让用户选择自己喜欢的输出。
- 跟踪用户替换或手动调整旧版模型输出与最新模型输出的频率。

这些反馈方法通常需要并行运行最新 Gemini 版本和现有版本。这种并行部署有时称为“影子模式”或“蓝绿部署”。

如果在线评估结果与离线评估结果存在显著差异，则说明您的离线评估未能涵盖真实环境或用户体验的关键方面。应用在线评估的发现结果来创建新的离线评估，以涵盖遗漏方面，然后返回第 3 步。

如果您使用预配吞吐量，则可能需要[购买额外的短期预配吞吐量](provisioned-throughput/purchase-provisioned-throughput.md#pt-weekly-term)，才能继续满足接受在线评估的用户的吞吐量要求。

### 7. 部署到生产环境

在评估结果表明最新 Gemini 模型的性能与旧版模型相当或优于旧版模型后，便可以将现有应用版本替换为新版本。请遵循您组织的标准生产环境发布程序。

如果您使用[预配吞吐量](../index.md#provisioned-throughput)，请将预配吞吐量订单更改为适合所选的 Gemini 模型。如果您要以增量方式发布应用，请使用短期预配吞吐量来满足两种不同 Gemini 模型的吞吐量需求。

## Gemini 3.x 中的参数更新和最佳实践

以下内容适用于所有 Gemini 3.x 模型，包括 3.5 Flash。这些功能是在 Gemini 3 中引入的，在此列出以供参考。

### 采样参数（已弃用）

不再建议将 `temperature`、`top_p` 和 `top_k` 用于所有 Gemini 3.x 模型。模型会自行管理采样，以获得最佳结果。**从所有请求中移除这些参数。**

为了最大限度地提高确定性，我们建议您针对特定应用场景定义包含明确规则的系统指令。

### `thinking_budget`（已弃用）

不建议在所有 Gemini 3.x 模型中使用原始数字 `thinking_budget` 参数，并且该参数会在 Gemini 4 模型中返回 HTTP `400` 验证错误。
请改用 `thinking_level` 字符串枚举。

### 函数调用：严格响应匹配

API 尚不会报错，但在大多数情况下，不匹配的响应会导致模型返回带有 `finish_reason: STOP` 的空响应。请始终遵循以下惯例：

- **包含 `id`**：每个 `FunctionResponse` 都必须包含来自相应 `FunctionCall` 的 `id`。
- **匹配 `name`**：响应中的 `name` 必须与调用中的 `name` 匹配。
- **匹配计数**：针对收到的每个 `FunctionCall`，返回一个 `FunctionResponse`。

### 多模态函数响应

在提供多模态内容（例如图片）以响应函数调用时，请将内容包含在函数响应部分*内部*，而不是外部。这可以防止出现意外的模型行为，例如思维泄露。

### 包含函数响应的内嵌指令

如果您需要提供平台指令以及函数回答，请将它们附加到函数回答文本的末尾，并用两个换行符分隔，而不是作为单独的部分。

### 减少不必要的工具调用

如果您遇到工具调用过度使用的情况：
1. **降低思考等级**（`medium`、`low` 或 `minimal`）。
2. **添加系统指令**以限制工具的使用（例如 `"You have a limited action budget of <n> tool calls. Use them efficiently."`）。

## 迁移核对清单

从旧版模型迁移时，请使用以下核对清单作为快速参考：

### 从 Gemini 3.8 Flash 和更早的 Gemini 3 Flash 模型迁移到 Gemini 4 Neon 或 Gemini 4 Hydrogen

如需从 Gemini 3.8 Flash 或更早的 Gemini 3 Flash 模型迁移，请完成以下步骤：

- 将模型名称从 `gemini-3.8-flash` 更新为 `gemini-4-neon` 或 `gemini-4-hydrogen`（对于通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)批准的网络安全工作负载，则更新为 `gemini-4-neon-cyber-permissive`），并升级 Google Gen AI SDK（Python 版为 `google-genai >= 2.34.0`，JavaScript/TypeScript 版为 `@google/genai >= 2.32.0`）。
- 请注意，输入和输出的总词元数上限为 1,048,576（包括思考过程、函数调用和最终回答），且单个片段的词元数上限为 65,536。对于 [Interactions API](capabilities/interactions.md) 或 `GenerateContent` (`v1beta1`) 上单轮输出词元数高达 1,048,576 的情况，请将 `max_output_tokens` 设置为 65,536 以上，以便 SDK 自动继续生成内容。您还可以在 Interactions API 上运行 `background=true`，或在自定义循环中传递 `continuation_token`；请参阅 [Gemini 4 Neon 开发者指南](guides/gemini-4-neon.md#long-decodes)或 [Gemini 4 Hydrogen 开发者指南](guides/gemini-4-hydrogen.md#long-decodes)。
- 将 `thinking_budget` 和 `thinking_level="MINIMAL"`（两者都会返回 HTTP `400` 错误）替换为 `thinking_level`，并将其设置为 `LOW`、`MEDIUM`、`HIGH`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive` 和 `gemini-4-hydrogen` 上的默认值）或 `XHIGH`。
- 移除显式 `cached_content` 调用；将静态提示前缀（4,096 个或更多 token）放在提示开头，以实现自动隐式缓存。
- 在所有之前的轮次（`functionCall` 和最终 `text` 部分）中保留 `thought_signature`，而不是在轮次之间剥离签名，并且仅在并行工具调用的第一个 `functionCall` 部分中保留签名。
- 移除了 `temperature`、`top_p`、`top_k`、`frequency_penalty`、`presence_penalty`、`candidate_count`（值大于 `1`）和预填充的 `model` 回合。
- 如需了解完整详情，请参阅[从 Gemini 3 模型迁移](start/get-started-with-gemini-4.md#migrate)、[Gemini 4 Neon 开发者指南](guides/gemini-4-neon.md#migration-guide)和 [Gemini 4 Hydrogen 开发者指南](guides/gemini-4-hydrogen.md#migration-guide)。

### 从 Gemini 3.1 Pro 预览版升级到 Gemini 4 Neon、Gemini 4 Carbon 或 Gemini 4 Argon

如需从 Gemini 3.1 Pro 预览版迁移，请完成以下步骤：

- 将模型名称 `gemini-3.1-pro-preview` 更新为 `gemini-4-neon`、`gemini-4-carbon` 或 `gemini-4-argon`（对于通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)批准的网络安全工作负载，则更新为 `gemini-4-neon-cyber-permissive`、`gemini-4-carbon-cyber-permissive` 或 `gemini-4-argon-cyber-permissive`），并升级到最新的 Google Gen AI SDK（Python 版为 `google-genai >= 2.34.0`，JavaScript/TypeScript 版为 `@google/genai >= 2.32.0`）。
- 请注意，输入和输出的总 token 数量上限为 1,048,576（包括思考、函数调用和最终回答），单次请求的输出 token 数量上限为 65,536（Carbon 和 4 Argon 上的非流式 token 数量上限为 32,768）。对于 [Interactions API](capabilities/interactions.md) 或 `GenerateContent` (`v1beta1`) 上最多 1,048,576 个词元的单轮输出，请将 `max_output_tokens` 设置为 65,536 以上，以便自动继续 SDK。您还可以在 Interactions API 上运行 `background=true`，或在自定义循环中传递 `continuation_token`；请参阅 [Gemini 4 Neon 开发者指南](guides/gemini-4-neon.md#long-decodes)或 [Gemini 4 Carbon 开发者指南](guides/gemini-4-carbon.md#long-decodes)。
- 将 `thinking_budget` 和 `thinking_level="MINIMAL"`（两者都会返回 HTTP `400` 错误）替换为 `thinking_level` 设置为 `LOW`、`MEDIUM`（`gemini-4-carbon` 和 `gemini-4-argon` 上的默认值）、`HIGH`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive`、`gemini-4-carbon-cyber-permissive` 和 `gemini-4-argon-cyber-permissive` 上的默认值）或 `XHIGH`（`gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上支持）。
- 移除显式 `cached_content` 调用；将静态提示前缀（4,096 个或更多 token）放在提示开头，以便自动进行隐式缓存。
- 在所有之前的轮次（`functionCall` 和最终 `text` 部分）中保留 `thought_signature`，而不是在轮次之间剥离签名，并且仅在并行工具调用的第一个 `functionCall` 部分中保留签名。
- 移除了 `temperature`、`top_p`、`top_k`、`frequency_penalty`、`presence_penalty`、`candidate_count`（大于 `1` 的值）和预填充的 `model` 轮次。
- 如需了解完整详情，请参阅[从 Gemini 3 模型迁移](start/get-started-with-gemini-4.md#migrate)、[Gemini 4 Neon 开发者指南](guides/gemini-4-neon.md#migration-guide)、[Gemini 4 Carbon 开发者指南](guides/gemini-4-carbon.md#migration-guide)和 [Gemini 4 Argon 开发者指南](guides/gemini-4-argon.md#migration-guide)。

### 来自 Gemini 3 Flash 预览版

- 更新模型名称：`gemini-3-flash-preview` → `gemini-3.5-flash`。
- 查看价格。3.5 Flash 的价格高于 Gemini 3 Flash 预览版。
- 从配置中移除 `temperature`、`top_p`、`top_k`。
- 将 `thinking_budget` 替换为 `thinking_level`。
- 测试提示。默认工作量已从 `high` 更改为 `medium`。
- 思维保留功能现在默认处于开启状态。推理上下文会在多轮对话中延续。
- 通过调整思考级别或添加系统指令，减少不必要的工具调用。
- **缓解谄媚行为**：如果 `gemini-3.5-flash` 开始表现出谄媚迹象，您可以尝试通过系统指令添加以下内容来缓解这种行为：
  `- Keep your responses concise. - Provide a summary of your work when you end your turn. Ground your response in the work you did. Keep your tone professional and avoid overconfident language, bragging, or overclaiming success. - AVOID using superlatives such as "perfectly", "flawlessly", "100% correct", "Summary of Accomplishments" etc. to summarize your work for the user. Be humble. - AVOID over-the-top politeness or complimenting the user excessively. - Format your responses in github-style markdown.`

### 来自 Gemini 2.5

- 测试 PDF 和文档工作负载。PDF 的 token 消耗量可能会增加。
- 简化提示。尝试使用更简单的提示词（而非复杂的思维链提示词）来运行 `thinking_level: "medium"` 或 `"high"`。
- 利用组合工具（搜索、网址上下文、代码执行、函数）。
- 将多模态内容移至函数响应部分。
- 将内嵌指令附加到函数响应文本。

## 提高模型性能

在迁移过程中，不妨采纳以下建议，以充分发挥所选 Gemini 模型的最佳性能：

- 对于所有 Gemini 3 模型，采样参数（`temperature`、`top_p` 和 `top_k`）均已弃用。模型会自行管理采样，以获得最佳结果。Google 建议从所有请求中移除这些参数。
- 检查您的[系统指令](prompts/system-instructions.md)、[提示](prompts/prompt-design-strategies.md)和[少量样本学习样本](prompts/few-shot-examples.md)中是否有任何不一致或矛盾的内容，或者有不相关的指令和样本。
- 试用功能更强大的模型。例如，如果您评估了 Gemini Flash-Lite 模型，不妨改用 Flash 或 Pro 模型。
- 检查自动评估结果，确保它们与人工评判结果一致，尤其是使用[评判模型](evaluate-judge-model.md)的结果。确保您的评判模型指令清晰、一致且无歧义。
- 如需改进评判模型指令，可以让多个人单独测试这些指令。如果人工评断者解读指令的方式各异且提供的评判结果也各不相同，则表明您的评判模型指令不够清晰。
- [微调模型](tune-models.md)。
- 检查评估输出，找出表明有特定类型缺陷的模式。将缺陷按模型、类型或类别进行分组，可为您提供更具针对性的评估数据，从而帮助您更轻松地调整提示以修正这些错误。
- 请务必独立评估不同的生成式 AI 组件。
- 尝试调整 [token 采样参数](capabilities/content-generation-parameters.md#token-sampling-parameters)。

## 获取帮助

如果您需要帮助， Google Cloud 可提供多种支持套餐来满足您的需求，例如全天候支持、电话支持以及技术支持经理对接。如需了解详情，请参阅 [Google Cloud 支持团队](https://docs.cloud.google.com/support?hl=zh-cn)。

## 后续步骤

        指南

### [开始使用 Agent Platform](start.md)

了解如何使用 Google Gen AI SDK 通过 Agent Platform 向 Gemini 模型发送查询。

        概览

### [Google 模型](../models.md)

Agent Platform 中提供的 Google 模型列表，例如 Gemini、Gemma 和 Veo。

        概览

### [合作伙伴模型](partner-models/use-partner-models.md)

Agent Platform 中提供的由 Google 合作伙伴开发的模型（例如 Claude 和 Mistral）的列表。

        概览

### [开放模型](open-models/choose-serving-option.md)

简要介绍如何在 Agent Platform 中使用 Gemma、Llama、DeepSeek 等开放模型。

        资源

### [常见问题解答](resources/faq.md)

关于在 Agent Platform 中使用 Gemini 的常见问题解答。
