---
title: "Gemini 3 Pro"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro?hl=zh-cn
---

> **预览**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受[《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品条款”的约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业用途，或向第三方披露生成的输出内容，并且可以按照[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

> **注意**：自 2026 年 3 月 26 日起，`gemini-3-pro-preview` 已终止。模型部署和预配吞吐量均不再可用。
>   新项目和现有项目应使用 `gemini-3.1-pro-preview`。

Gemini 3 Pro 是我们推理能力最强的 Gemini 模型，能够解决复杂问题。Gemini 3 Pro 能够利用其 100 万 token 的上下文窗口，理解来自不同信息来源（包括文本、音频、图片、视频、PDF 甚至整个代码库）的海量数据集和复杂难题。

> **注意**：在 `usage_metadata` 中，PDF token 计数将列在 `IMAGE` 模态下，而不是 `DOCUMENT` 模态下。

## 质量变化

从 Gemini 2.5 Pro 迁移到 Gemini 3 Pro 后，您会发现高级推理、复杂指令遵循、工具使用、智能体应用场景以及更出色的长上下文功能（包括图像和文档理解）都有显著改进。Gemini 3 Pro 模型并非旨在优先支持音频理解或图像分割用例。如需在这些应用场景中获得高性能输出，请尝试使用专门针对这些需求构建的模型。对于信息密集或复杂的图表，模型有时可能会错误地提取信息或误解提供的资源。以尽可能简单明了的方式呈现关键信息，有助于确保在使用 Gemini 3 Pro 时获得所需的输出。

## 行为变更

Gemini 3 Pro 旨在实现高效率和行动力。该模型经过训练，能够提供简洁明了的答案，并尽可能快速地尝试解决用户意图。由于模型的设计目的是优先提供有用的回答，因此在缺少信息时，它有时可能会进行猜测，或者优先提供令人满意的回答，而不是严格遵循指令。您可以通过提示来缓解或修改此行为。如需了解详情和最佳实践，请参阅 [Gemini 3 使用入门](../start/get-started-with-gemini-3.md)。

## 新功能

Gemini 3 Pro 引入了多项新功能，以提高性能、可控性和多模态保真度：

- **思考级别**：使用 `thinking_level` 参数控制模型执行的内部推理量（低或高），以平衡回答质量、推理复杂性、延迟和费用。对于 Gemini 3 模型，`thinking_level` 参数取代了 `thinking_budget`。
- **媒体分辨率**：使用 `media_resolution` 参数（低、中或高）控制多模态输入的视觉处理，从而影响 token 用量和延迟。如需了解默认分辨率设置，请参阅 [Gemini 3 使用入门](../start/get-started-with-gemini-3.md#media_resolution)。
- **思考签名**：对[思考签名](../thought-signatures.md)进行更严格的验证，可提高多轮函数调用的可靠性。
- **多模态函数响应**：[除了文本之外，函数响应现在还可以包含图片和 PDF 等多模态对象](../tools/function-calling.md#mm-fr)。
- **流式函数调用**：[流式传输部分函数调用实参](../tools/function-calling.md#streaming-fc)，以改善工具使用过程中的用户体验。

如需详细了解如何使用这些功能，请参阅 [Gemini 3 使用入门](../start/get-started-with-gemini-3.md)。

[在 Agent Platform 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-preview&hl=zh-cn) [在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/gemini-3-pro-preview?hl=zh-cn) [（预览版）部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-preview&hl=zh-cn)

注意：如需使用“部署示例应用”功能，您需要拥有一个启用了结算功能和 Agent Platform API 的 Google Cloud 云项目。

| 模型 ID | `gemini-3-pro-preview` |
| --- | --- |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片、 音频、 视频 PDF - 输出： 文本 |
| token 数量上限 | - 输入词元数上限：1,048,576 - 输出 token 数量上限：65,536 |
| 功能 |  |
| 使用选项 |  |
| 如需了解详情，请参阅[消费选项](../deploy/consumption-options.md)。 |  |
| 技术规范 |  |
| **图片** photo | - 每个提示的图片数量上限： 3,000 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 7 MB - Google Cloud Storage 中每个文件的文件大小上限： 30 MB - 默认分辨率 token 数： 1120 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文档** description | - 每个提示的文件数量上限： 3000 - 每个文件的页数上限： 3,000 - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限： 50 MB(application/pdf) 或 7 MB(text/plain) - 通过控制台直接上传的每个文件的文件大小上限：7 MB - 默认分辨率 token 数： 560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、 `text/plain` |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10 - 每帧的默认分辨率 token 数： 70 - 支持的 MIME 类型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限： 1 - 语音理解，用于：音频摘要、转写和翻译 - 支持的 MIME 类型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - topK：64（固定值） - candidateCount：1-8（默认值为 1） |
| 支持的区域 |  |
| 模型可用性 |  |
| 如需了解详情，请参阅[部署和端点](../../resources/locations.md)。 |  |
| 知识截点日期 | 2025 年 1 月 |
| 版本 | - `gemini-3-pro-preview` |
| 支持的语言 | 请参阅[支持的语言](../google-models.md#expandable-1)。 |
| 价格 | 请参阅[价格](../../generative-ai/pricing.md)。 |
