---
title: "Gemini 3.8 Flash Cyber"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber?hl=zh-cn
---

Gemini 3.8 Flash Cyber 是 Gemini 3.8 Flash 模型的训练后版本，专为网络安全应用场景量身打造。Gemini 3.8 Flash 是一款 Gemini Cyber 模型，须遵守[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 31(a) 条的规定。

Gemini 3.8 Flash Cyber 已正式发布，但目前仅面向许可清单中的用户开放。如需申请访问权限，请与您的 Google 团队联系，或在 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)中申请访问权限。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-3.8-flash-cyber&hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3.8-flash-cyber&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-3.8-flash-cyber` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 |  |
| token 数量上限 | 上下文窗口 | 1,048,576 |
| 输出词元数上限 | 65536 |  |
| 功能 | - [思考](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中）、隐式上下文缓存（持久）、显式上下文缓存 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、适用于企业的 Web 接地 支持 - [代码执行](../tools/code-execution.md) 支持 - [函数调用](../tools/function-calling.md) 支持 - [网址上下文](../url-context.md) 不支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付（按用量分级）、弹性随用随付、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | - GenerateContent API：500 MiB（压缩后） - Interactions API： 256 MiB 压缩数据（同步或流式传输） |  |
| Interactions API URI 限制 | 在 [Interactions API](../capabilities/interactions.md) 上，每个请求中所有模态的 Cloud Storage (`gs://`) URI 总数不得超过 100 个，包括使用 `previous_interaction_id` 从先前对话轮次中继承的 URI。`generateContent` 支持 `gs://` URI，但不得超过每种模态的模型项数上限（如果包含纯文本文件，则多模态文件总数不得超过 6,500 个）。 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：3,000（图片和 PDF 合计） - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：1,120 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 默认分辨率 token 数：560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 每帧的默认分辨率 token 数：70 - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 - 内嵌部分的大小上限 (GenerateContent API)：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 - 支持的 MIME 类型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |  |
| **参数默认值** tune | - 温度：1.0 - topP: 0.95 - topK：64 - 频次惩罚：0 - 存在性惩罚：0 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 多区域：`us` |
| **[机器学习处理](../../resources/data-residency.md)** | - 多区域：`us` |  |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` - 多区域：`us` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` - 多区域：`us` |  |
| **[优先级随用随付](../priority-paygo.md)** | - 全球：`global` - 多区域：`us` |  |
| 版本 | - `gemini-3.8-flash-cyber` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |
