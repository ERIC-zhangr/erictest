---
title: "Gemini Omni 1.1 Flash 预览版"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash?hl=zh-cn
---

> **已弃用：**Gemini Omni 1.1 Flash (`gemini-omni-1.1-flash-preview`) 已弃用。迁移到 [Gemini Omni 1.2 Flash](omni-1-2-flash.md) (`gemini-omni-1.2-flash`)。

> **预览**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受[《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品条款”约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业用途，或向第三方披露生成的输出，并可以按照[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

Gemini Omni 1.1 Flash（预览版）是一款专为视频、图片和文本任务设计的多模态模型。它针对视频生成进行了优化，可在单个模型中同时提供视频输出和文本回答。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-omni-1.1-flash-preview&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-omni-1.1-flash-preview?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-omni-1.1-flash-preview&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-omni-1.1-flash-preview` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic_off 音频 不支持 videocam 视频 输入和输出 |  |
| token 数量上限 | 输入 token 数上限 | 131,072 |
| 输出词元数上限 | 57,920 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [图片生成](../capabilities/image-generation.md) 不支持 - [修改图片](../capabilities/gemini-edit-images.md) 不支持 - [交错图片和文本](../capabilities/image-generation.md#interleaved-images) 不支持 - [根据文本生成视频](../video/generate-videos-from-text.md) 支持 - [根据图片生成视频](../video/generate-videos-from-an-image.md) 支持 - [根据参考内容生成视频](../video/generate-videos-from-references.md) 支持 - [根据第一帧和最后一帧生成视频](../video/generate-videos-from-first-and-last-frames.md) 支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 语音、音乐、音效 支持 - [视频编辑](../video/edit-videos.md) 支持 - [延长视频](../video/extend-videos.md) 支持 - [提高视频的分辨率](../video/upscale-videos.md) 不支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) 不支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 不支持 - [Interactions API](../capabilities/interactions.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 不支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：10 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：20 MB - Google Cloud Storage 中每个文件的文件大小上限：30 MB - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限：50 MB - 通过控制台直接上传的每个文件的文件大小上限：7 MB - 支持的 MIME 类型： `text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：10 秒 - 视频时长上限（不含音频）：10 秒 - 每个提示的视频数量上限：3 - 支持的宽高比：16:9、9:16 - 支持的分辨率： 360p、720p、1080p、4k - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - candidateCount：1 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` |  |
| 版本 | - `gemini-omni-1.1-flash-preview` |  |
