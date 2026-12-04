---
title: "Gemini Omni 1.2 Flash"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash?hl=zh-cn
---

Gemini Omni 1.2 Flash 是一款多模态模型，专为视频、图片和文本任务而设计。Omni 1.2 Flash 针对视频生成、编辑、扩展和独立视频放大进行了优化，可在单个模型中生成或编辑分辨率为 360p、720p、1080p 或 4K 的视频输出（最长 15 秒，音频同步），并提供文本回答。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-omni-1.2-flash&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-omni-1.2-flash?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-omni-1.2-flash&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-omni-1.2-flash` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic_off 音频 不支持 videocam 视频 输入和输出 |  |
| token 数量上限 | 输入 token 数上限 | 131,072 |
| 输出词元数上限 | 260,640 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [图片生成](../capabilities/image-generation.md) 不支持 - [修改图片](../capabilities/gemini-edit-images.md) 不支持 - [交错图片和文本](../capabilities/image-generation.md#interleaved-images) 不支持 - [根据文本生成视频](../video/generate-videos-from-text.md) 支持 - [根据图片生成视频](../video/generate-videos-from-an-image.md) 支持 - [根据参考内容生成视频](../video/generate-videos-from-references.md) 支持 - [根据第一帧和最后一帧生成视频](../video/generate-videos-from-first-and-last-frames.md) 支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 语音、音乐、音效 支持 - [视频编辑](../video/edit-videos.md) 支持 - [延长视频](../video/extend-videos.md) 支持 - [提高视频分辨率](../video/upscale-videos.md) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) 不支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 不支持 - [Interactions API](../capabilities/interactions.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：10 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：20 MB - Google Cloud Storage 中每个文件的文件大小上限：30 MB - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限：50 MB - 通过控制台直接上传的每个文件的文件大小上限：7 MB - 支持的 MIME 类型： `text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：15 秒 - 视频时长上限（不含音频）：15 秒 - 输入视频时长上限（视频理解）：10 分钟 - 输入视频时长上限（编辑）：15 秒 - 输入视频时长上限（扩展）： 任意时长（最多使用最后 10 秒） - 输入视频时长上限（放大）：15 秒 - 输出视频时长（生成和编辑）： 3 到 15 秒（第一帧和最后一帧为 3 到 10 秒） - 输出视频时长（扩展）： 3 到 10 秒（串接到输入视频的最后 30 秒） - 每个提示的视频数量上限：3 - 支持的宽高比：16:9、9:16 - 支持的分辨率： 360p、720p、1080p、4k - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - candidateCount：1 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` |  |
| 版本 | - `gemini-omni-1.2-flash` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。
