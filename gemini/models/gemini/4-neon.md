---
title: "Gemini 4 Neon"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon?hl=zh-cn
---

Gemini 4 Neon 能够以低延迟提供高性能编码、多步推理和多模态理解能力，助力企业打造智能体工作流。
Gemini 4 Neon 是 Google 前沿模型，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 34 条的约束（如需了解详情，请参阅[滥用行为监控](../abuse-monitoring.md#google-frontier-models)）。

Neon 与早期 Gemini 模型的不同之处如下：

- **统一的输入和输出词元限制以及长解码**：Neon 在 [`GenerateContent` API](../../reference/models/inference.md)、[Interactions API](../capabilities/interactions.md) 和[OpenAI 兼容性 Chat Completions API](../start/openai.md) 中共享 1,048,576 个词元的统一输入和输出词元限制。输出 token 包括思考过程、函数调用和最终回答，单个前台片段最多可生成 65,536 个输出 token。在 Interactions API 和 `GenerateContent` (`v1beta1`) 上，长解码可将输出扩展到最多 1,048,576 个 token 减去输入 token。Google Gen AI SDK 和 Agent Studio 会自动跨片段遵循 `continuation_token`（默认情况下为 `v1beta1`）。您还可以在 Interactions API 上运行 `background=true`，或在自定义循环中传递 `continuation_token`。如需了解详情，请参阅[面向开发者的 Gemini 4 Neon 指南](../guides/gemini-4-neon.md#long-decodes)。
- **思考等级**：Neon 支持[思考等级](../thinking.md) `LOW`、`MEDIUM`、`HIGH`（默认）和 `XHIGH`。设置 `thinking_budget` 或 `thinking_level="MINIMAL"` 会返回 HTTP `400` 验证错误。
- **采样参数**：[采样参数](../capabilities/content-generation-parameters.md)（`temperature`、`top_p` 和 `top_k`）的自定义值会被忽略。
- **上下文缓存**：Neon 仅支持[隐式缓存](../context-cache/context-cache-overview.md)（至少 4,096 个 token），并且默认启用持久缓存。不支持显式上下文缓存。自 2027 年 1 月 12 日起，Gemini 4 Hydrogen 及更高版本的模型支持具有 TTL 配置的缓存控制功能。您可以通过 TTL 配置选择要缓存的内容以及缓存内容的有效时长。默认情况下，缓存写入按标准输入 token 价格的 1.25 倍计费，保留时间越长，费用越高。如需了解详情，请参阅 [Gemini 4 价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn#gemini-4)。
- **Office 和 OpenDocument 文件输入**：除了 PDF (`application/pdf`) 和纯文本 (`text/plain`) 之外，Neon 还接受 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）和 OpenDocument（`.odt`、`.odp`、`.ods`）文件，这些文件可以以内嵌方式或从 Cloud Storage 传入 [`GenerateContent` API](../../reference/models/inference.md) 和 [Interactions API](../capabilities/interactions.md)，包括在多模态 `FunctionResponse` 部分中。

> **注意：**为维护平台可靠性、容量和安全性，Gemini 4 Neon 仅面向特定区域内经过验证的企业客户提供。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-neon&hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-4-neon&hl=zh-cn)
[开发者指南](../guides/gemini-4-neon.md)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-4-neon` |  |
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
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：3,000（图片和文档总和） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：1,120 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 每个提示的文件数量上限： 3,000 个文档（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、`text/plain`、`application/msword`、`application/vnd.openxmlformats-officedocument.wordprocessingml.document`、`application/vnd.openxmlformats-officedocument.wordprocessingml.template`、`application/vnd.oasis.opendocument.text`、`application/vnd.ms-powerpoint`、`application/vnd.openxmlformats-officedocument.presentationml.presentation`、`application/vnd.oasis.opendocument.presentation`、`application/vnd.ms-excel`、`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`、`application/vnd.oasis.opendocument.spreadsheet` |  |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 每帧的默认分辨率 token 数：70 - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 - 支持的 MIME 类型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |  |
| **参数默认值** tune | - 温度：1.0（固定；自定义值会被忽略） - topP：0.95（固定；自定义值会被忽略） - topK：64（固定值；自定义值会被忽略） - candidateCount：1（固定值） |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 多区域：`us`、`eu` |
| **[机器学习处理](../../resources/data-residency.md)** | - 多区域：`us`、`eu` |  |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| **[优先级随用随付](../priority-paygo.md)** | - 全球：`global` - 多区域：`us`、`eu` |  |
| 知识截点日期 | 2026 年 3 月 |  |
| 版本 | - `gemini-4-neon` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

## Gemini 4 Neon for cyber

Gemini 4 Neon for cyber 是 Gemini 4 Neon 的一个版本，适用于防御性网络安全应用场景，例如漏洞发现、逆向工程、漏洞利用验证和补丁生成。Gemini 4 Neon for cyber 是一款 Google Frontier Cyber 模型，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 31 条的约束（如需了解详情，请参阅[滥用行为监控](../abuse-monitoring.md#google-frontier-models)）。

Gemini 4 Neon for cyber 已在 Gemini Enterprise Agent Platform 上正式发布，但仅限许可清单中的用户使用。如需申请访问权限，请与您的 Google 团队联系，或通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)进行申请。对早期 Gemini Cyber 模型（例如 Gemini 4 Carbon for cyber、Gemini 4 Argon Cyber Permissive 或 Gemini 3.8 Flash Cyber）的访问权限不会延续，您必须单独申请。

下表显示了 Gemini 4 Neon for cyber 与 Gemini 4 Neon 的区别：

|  | Neon | 4 霓虹灯光（赛博朋克） |
| --- | --- | --- |
| 模型 ID | `gemini-4-neon` | `gemini-4-neon-cyber-permissive` |
| 访问 | 特定区域经过验证的企业客户 | 仅限许可清单（[Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)） |
| 默认思考等级 | `HIGH`（支持 `LOW`、`MEDIUM`、`HIGH`、`XHIGH`） | `HIGH`（支持 `LOW`、`MEDIUM`、`HIGH`、`XHIGH`） |
| 操作电脑 | 支持 | 支持 |
| 支持的区域 | `global`、`us`、`eu` | `global`、`us`、`eu` |
