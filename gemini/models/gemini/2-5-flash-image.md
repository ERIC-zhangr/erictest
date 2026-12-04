---
title: "Gemini 2.5 Flash 图片"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image?hl=zh-cn
---

> **已弃用：**Gemini 2.5 Flash Image 已弃用，并将于 2027 年 3 月 15 日停用。迁移到 [Gemini 3.1 Flash-Lite Image](3-1-flash-lite-image.md)。

Gemini 2.5 Flash Image 针对图像理解和生成进行了优化，并且具有良好的性价比。
Gemini 2.5 Flash Image 利用 Gemini 2.5 Flash 的速度和成本效益，提供快速高效的图片生成和修改功能。

### 图片生成规范

使用 Gemini 2.5 Flash Image 生成图片时，每生成一张图片会消耗 1,290 个 token。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-2.5-flash-image&hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-2.5-flash-image&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-2.5-flash-image` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 输入和输出 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| token 数量上限 | 上下文窗口 | 32,768 |
| 输出词元数上限 | 32,768 |  |
| 功能 | - [思考](../thinking.md) 不支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [图片生成](../capabilities/image-generation.md) 图片生成 支持 - [修改图片](../capabilities/gemini-edit-images.md) 修改图片、多轮图片修改 支持 - [交错图片和文本](../capabilities/image-generation.md#interleaved-images) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [虚拟试穿](../capabilities/generate-virtual-try-on-images.md) 不支持 - [人像生成](../../reference/rest/Shared.Types/PersonGeneration.md) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) 不支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | 500 MiB（已压缩） |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：3 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：7 MB - Google Cloud Storage 中每个文件的文件大小上限：30 MB - 每个提示的输出图片数量上限：10 - 支持的宽高比：1:1、3:2、2:3、3:4、4:3、4:5、5:4、9:16、16:9 和 21:9 - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文本** description | - 每个提示的文件数量上限：3 - 每个文件的页数上限：3 - 通过 API 或 Cloud Storage 导入时，每个文件的文件大小上限：50 MB (application/pdf) 或 7 MB (text/plain) - 通过控制台直接上传的每个文件的文件大小上限：7 MB - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - topK：64（固定值） - candidateCount：1 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 美国：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 欧洲：`europe-central2`、`europe-north1`、`europe-southwest1`、`europe-west1`、`europe-west4`、`europe-west8` |
| **[机器学习处理](../../resources/data-residency.md)** | - 美国：`Multi-region` - 欧洲：`Multi-region` |  |
| 版本 | - `gemini-2.5-flash-image` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。
