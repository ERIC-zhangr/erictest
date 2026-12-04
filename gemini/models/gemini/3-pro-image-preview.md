---
title: "Gemini 3 Pro Image 预览版"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image-preview?hl=zh-cn
---

> **预览版**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受
> “正式发布前产品条款”的
> [《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业目的，或向第三方披露生成的输出内容，并且可以按照[《云端数据处理附录》](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

Gemini 3 Pro Image (Nano Banana Pro) 旨在通过融入先进的推理功能，应对最具挑战性的图片生成任务。它是复杂的多轮图片生成和编辑的最佳模型，具有更高的准确性和更出色的图片质量。

> **注意**：下表介绍了已废弃的图片生成端点及其替换端点。我们建议您在 2026 年 7 月 17 日之前更新模型
>  端点，以避免服务中断。
>
>
>
> | 已停用的端点 | 建议的端点迁移 |
> | --- | --- |
> | `gemini-3.1-flash-image-preview` | `gemini-3.1-flash-image` |
> | `gemini-3-pro-image-preview` | `gemini-3-pro-image` |

如需详细了解如何使用 Gemini 3 Pro Image
预览版生成图片，请参阅[使用 Gemini 生成和修改图片](https://docs.cloud.google.com/vertex-ai/docs/models/capabilities/image-generation?hl=zh-cn)。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-image-preview&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3-pro-image-preview?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-image-preview&hl=zh-cn)

注意：“部署示例应用”需要拥有一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-3-pro-image-preview` |  |
| --- | --- | --- |
| 模态 | description Text Input and output photo Image Input and output mic Audio Not supported videocam Video Not supported |  |
| token 数量上限 | 上下文窗口 | 65536 |
| 输出词元数上限 | 32768 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [Gemini Live API](../live-api.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [统计 token 数量](../capabilities/get-token-count.md) 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [聊天补全](../migrate/openai/overview.md) 不支持 - [调优](../tune-models.md) { - [网址上下文](../url-context.md) 不支持 - [图片生成](../capabilities/image-generation.md) 图片生成 支持 - [修改图片](../capabilities/gemini-edit-images.md) 修改图片、多轮图片编辑 支持 - [交织的图片和文本](../capabilities/image-generation.md#interleaved-images) 支持 - [内容凭据 (C2PA)](../content-credentials.md) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索 支持 - [代码执行](../tools/code-execution.md) { - [函数调用](../tools/function-calling.md) { |  |
| 使用选项 | - [预配的吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付、灵活随用随付 支持 - [固定配额](../quotas.md) 不支持 |  |
| 如需了解详情，请参阅[使用选项](../deploy/consumption-options.md)。 |  |  |
| 输入大小限制 | 500 MB |  |
| 技术规范 | **图片** photo | - 每个提示的图片数量上限： 14 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限： 7 MB - Google Cloud Storage 中每个文件的文件大小上限： 30 MB - 每个提示的输出图片数量上限： 受限于 32,768 个输出 token - 支持的宽高比： 1:1、3:2、2:3、3:4、4:3、4:5、5:4、9:16、16:9 和 21:9 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 每个提示的文件数量上限： 65,536 个 token 的上下文窗口支持的数量 - 每个文件的页数上限： 65,536 个 token 的上下文窗口支持的页数 - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限： 50 MB(application/pdf) 或 7 MB(text/plain) - 通过控制台直接上传的每个文件的文件大小上限： 7 MB - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **参数默认值** tune | - 温度：0.0-2.0 - topP：0.0-1.0（默认值为 0.95） - topK：64（固定值） - candidateCount：1 |  |
| 支持的区域 | 模型可用性 |  |
| 如需了解详情，请参阅[部署和端点](../../resources/locations.md)。 |  |  |
| 知识截点日期 | 2025 年 1 月 |  |
| 版本 | - `gemini-3-pro-image-preview` |  |
| 价格 | 请参阅[价格](../../generative-ai/pricing.md)。 |  |
