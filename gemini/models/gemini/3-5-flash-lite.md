---
title: "Gemini 3.5 Flash-Lite"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite?hl=zh-cn
---

Gemini 3.5 Flash-Lite 是我们高性价比 Flash-Lite 系列模型的最新成员。它针对简单的编码任务、精确的文档理解以及需要以极低成本实现快速推理的轻量级智能体工作流进行了优化。3.5 Flash-Lite 是 Gemini 2.5 Flash 和不太复杂的 Gemini 3 Flash 工作负载的合适替代模型。

使用 3.5 Flash-Lite 时，您可以选择不同的思考级别，以优化质量、速度和 token 输出：

- **对于对延迟敏感或较简单的分类和提取任务，请使用 `thinking_level.MINIMAL`**：3.5 Flash-Lite 默认采用最少思考，从而优化速度和成本效益。这非常适合高吞吐量分类、路由或 JSON 提取任务。
- **将 `thinking_level.LOW` 用于需要轻度推理的高吞吐量任务**：使用较少的思考 token，以便在复杂度较低的任务中更快地给出回答。
- **为子智能体使用 `thinking_level.MEDIUM` 或 `thinking_level.HIGH`**：如果您将 3.5 Flash-Lite 用作自主子智能体，让其编写代码、运行终端命令或调用外部 API，请将思考级别设置为中或高。使用最低思考级别可能会导致工具在多步骤任务中过早终止。

与之前的 Gemini 模型相比，3.5 Flash-Lite 包含以下可能具有破坏性的更改：

- **不支持温度、Top-K 和 Top-P 等参数的自定义值。**如果您为这些参数设置了自定义值，该值将被忽略。
- **不支持频率和存在惩罚参数的自定义值。**为这些参数设置自定义值会抛出错误。
- 不支持最后一个输入轮次的角色为 `Model` 的 API 请求。以下类型的请求将返回错误：

  - 使用 Interactions API 时：`input` 数组中最后一个对象具有 `"type": "model_output"` 的请求。
  - 使用 GenerateContent API 时：`contents` 数组中最后一个对象具有 `"role": "model"` 的请求。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-3.5-flash-lite&hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3.5-flash-lite&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-3.5-flash-lite` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 |  |
| token 数量上限 | 上下文窗口 | 1,048,576 |
| 输出词元数上限 | 65536 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中）、显式上下文缓存 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 支持 - [调优](../tuning.md) 监督式微调、持续调优、调优检查点 支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、Google 地图、Parallel Web Search、Exa Web Search 支持 - [代码执行](../tools/code-execution.md) 支持 - [函数调用](../tools/function-calling.md) 支持 - [网址上下文](../url-context.md) 支持 - [Computer Use](../computer-use.md) 支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付（按用量分级）、弹性随用随付、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | - GenerateContent API：500 MiB（压缩后） - Interactions API： 256 MiB 压缩（同步或流式传输）；9.75 MiB 未压缩（延迟，当 background 和 store 为 true 时） |  |
| Interactions API URI 限制 | 在 [Interactions API](../capabilities/interactions.md) 上，每个请求中所有模态的 Cloud Storage (`gs://`) URI 总数不得超过 100 个，包括使用 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 支持 `gs://` URI，但不得超过每种模态的模型项数上限（如果包含纯文本文件，则多模态文件总数不得超过 6,500 个）。 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：3,000（图片和 PDF 合计） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：1,120 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 每帧的默认分辨率 token 数：70 - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 - 支持的 MIME 类型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |  |
| **参数默认值** tune | - 温度：1.0 - topP: 0.95 - topK：64 - 频次惩罚：0 - 存在性惩罚：0 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 多区域：`us`、`eu` - 亚太地区：`asia-south1` |
| **[机器学习处理](../../resources/data-residency.md)** | - 多区域：`us`、`eu` - 亚太地区：`asia-south1` |  |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` - 多区域：`us`、`eu` - 亚太地区：`asia-south1` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| 版本 | - `gemini-3.5-flash-lite` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持这些模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。
