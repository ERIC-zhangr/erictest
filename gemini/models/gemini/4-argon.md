---
title: "Gemini 4 Argon"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon?hl=zh-cn
---

Gemini 4 Argon 是 Google 的前沿模型，擅长在编码、金融、法律、网络安全和科学等领域处理复杂的实际任务。

4 Argon 与早期 Gemini 模型的不同之处如下：

- **统一的输入和输出 token 限制以及长解码**：4 Argon 具有统一的 1,048,576 token 限制，涵盖所有受支持的 API 接口（[`GenerateContent` API](../../reference/models/inference.md)、[Interactions API](../capabilities/interactions.md) 和[与 OpenAI 兼容的 Chat Completions API](../start/openai.md)）中的输入和输出 token（其中输出包括思考过程、函数调用和最终回答）。单个前台片段在流式传输时最多可生成 65,536 个输出词元（在非流式传输时最多可生成 32,768 个词元）。在 [Interactions API](../capabilities/interactions.md) 和 [`GenerateContent` API](../../reference/models/inference.md) (`v1beta1`) 中，您可以使用长解码功能将输出扩展到最多 1,048,576 个 token（减去输入 token）：Google Gen AI SDK 和 Agent Studio 会自动跨片段处理 `continuation_token`，您也可以在 Interactions API 中使用 `background=true`，或在自定义延续循环中传递 `continuation_token`（已知问题：`continuation_token` 仅在 `v1beta1` API 中受支持，Google Gen AI SDK 默认使用该 API）。如需了解详情，请参阅[面向 Gemini 4 Argon 的开发者指南](../guides/gemini-4-argon.md#long-decodes)。
- **思考等级**：支持[思考等级](../thinking.md) `LOW`、`MEDIUM`（默认）和 `HIGH`。设置 `thinking_budget` 或 `thinking_level="MINIMAL"` 会返回 HTTP `400` 验证错误。
- **采样参数**：[采样参数](../capabilities/content-generation-parameters.md)（`temperature`、`top_p` 和 `top_k`）的自定义值会被忽略。
- **上下文缓存**：4 Argon 仅支持[隐式缓存](../context-cache/context-cache-overview.md)（至少 4,096 个 token），默认启用持久缓存。不支持显式上下文缓存。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-argon&hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-4-argon&hl=zh-cn)
[开发者指南](../guides/gemini-4-argon.md)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-4-argon` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 |  |
| token 数量上限 | 上下文窗口 | 1,048,576 |
| 输出词元数上限 | 1,048,576 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中）、隐式上下文缓存（持久） 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 支持 - [调优](../tuning.md) 不支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、Google 地图、智能体搜索、并行网页搜索、Exa 网页搜索、适用于企业的 Web 接地 支持 - [代码执行](../tools/code-execution.md) 支持 - [函数调用](../tools/function-calling.md) 支持 - [网址上下文](../url-context.md) 支持 - [Computer Use](../computer-use.md) 支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付（按用量分级）、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | - GenerateContent API：500 MiB（压缩后） - Interactions API： 256 MiB（压缩后，同步或流式传输）；9.75 MiB（未压缩，延迟，当 background 和 store 为 true 时） |  |
| Interactions API URI 限制 | 在 [Interactions API](../capabilities/interactions.md) 上，每个请求中所有模态的 Cloud Storage (`gs://`) URI 总数不得超过 100 个，包括使用 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 支持的 `gs://` URI 数量上限取决于每种模态的模型项数上限（如果包含纯文本文件，则最多可包含 6,500 个多模态文件）。 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：3,000（图片和 PDF 合计） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：1,120 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 每帧的默认分辨率 token 数：70 - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 - 支持的 MIME 类型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 多区域：`us`、`eu` - 欧洲：`europe-west2` - 亚太地区：`asia-southeast1` |
| **[机器学习处理](../../resources/data-residency.md)** | - 多区域：`us`、`eu` - 欧洲：`europe-west2` - 亚太地区：`asia-southeast1` |  |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` - 多区域：`us`、`eu` - 欧洲：`europe-west2` - 亚太地区：`asia-southeast1` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| **[优先级随用随付](../priority-paygo.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| 版本 | - `gemini-4-argon` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。

## Gemini 4 Argon Cyber Permissive

Gemini 4 Argon Cyber Permissive 是 Gemini 4 Argon 的一个版本，适用于防御性网络安全用例，例如漏洞发现、逆向工程、漏洞利用验证和补丁生成。Gemini 4 Argon Cyber Permissive 是 Google Frontier Cyber 模型，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 31 条的约束。

Gemini 4 Argon Cyber Permissive 仅供列入许可清单的用户使用。直接在 Gemini Enterprise Agent Platform 上访问时，该产品为正式版，但也可以与 [CodeMender](../../agents/codemender.md) 搭配使用，后者受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。如需申请访问权限，请与您的 Google 团队联系，或通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)进行申请。Gemini 3.8 Flash Cyber 的访问权限不会自动延续，您必须单独申请。

下表展示了 Gemini 4 Argon Cyber Permissive 与 Gemini 4 Argon 的区别：

|  | 4 Argon | 4 Argon Cyber Permissive |
| --- | --- | --- |
| 模型 ID | `gemini-4-argon` | `gemini-4-argon-cyber-permissive` |
| 访问 | 公开提供 | 仅限许可清单（[Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)） |
| 默认思考等级 | `MEDIUM`（支持 `LOW`、`MEDIUM`、`HIGH`） | `HIGH`（支持 `LOW`、`MEDIUM`、`HIGH`） |
| 操作电脑 | 支持 | 不支持 |
| 支持的区域 | `global`、`us`、`eu`、`europe-west2`、`asia-southeast1` | `global`、`us`、`eu` |
