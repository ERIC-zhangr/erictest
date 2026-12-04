---
title: "Gemini 3 Pro Image (Nano Banana Pro)"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image?hl=zh-cn
---

Gemini 3 Pro Image (Nano Banana Pro) 旨在通过融入先进的推理功能，应对最具挑战性的图片生成任务。它是复杂的多轮图片生成和编辑的最佳模型，具有更高的准确性和更出色的图片质量。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-image&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3-pro-image?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-image&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-3-pro-image` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 输入和输出 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| token 数量上限 | 输入 token 数上限 | 65536 |
| 输出词元数上限 | 32,768 |  |
| 功能 | - [思考](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中） 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [图片生成](../capabilities/image-generation.md) 图片生成、根据视频输入生成图片 支持 - [修改图片](../capabilities/gemini-edit-images.md) 修改图片、多轮图片修改 支持 - [交错图片和文本](../capabilities/image-generation.md#interleaved-images) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [虚拟试穿](../capabilities/generate-virtual-try-on-images.md) 支持 - [人像生成](../../reference/rest/Shared.Types/PersonGeneration.md) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、适用于企业的 Web 接地 支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付、弹性随用随付、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | 500 MiB（已压缩） |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：14 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 每个提示的输出图片数量上限：受限于 32,768 个输出 token - 支持的宽高比：1:1、3:2、2:3、3:4、1:4、4:1、4:3、4:5、5:4、1:8、8:1、9:16、16:9、21:9 - 支持的分辨率：1K、2K、4K - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | - 每个提示的文件数量上限：65,536 个 token 的上下文窗口支持的数量 - 每个文件的页数上限： 65,536 个 token 的上下文窗口支持的页数 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - candidateCount：1 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` |  |
| **[优先级随用随付](../priority-paygo.md)** | - 全球：`global` |  |
| 知识截点日期 | 2025 年 1 月 |  |
| 版本 | - `gemini-3-pro-image` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。

## 图片生成规范

Gemini 3 Pro Image 每张输入图片消耗 560 个 token。

输出生成式图像 token 消耗量因生成的图片分辨率而异：

| 输出分辨率 | 大致百万像素数 | 输出图片 token 数 |
| --- | --- | --- |
| 1,000 | 1 | 1120 |
| 2,000 | 4 | 1120 |
| 4,000 | 16 | 2000 |

> **注意：**其他模态（例如文本和视频）的输入和输出 token 会产生额外费用。如需了解最新价格，请参阅[价格页面](https://cloud.google.com/model-garden/pricing?hl=zh-cn)。

提示最多支持 14 张输入图片。在 `Part.from_uri` 方法中使用 HTTP 或 HTTPS 网址传递图片时，请求最多只能包含 10 个图片链接。如需添加最多 14 张图片，请以 Cloud Storage URI (`gs://`) 或内嵌数据的形式传递图片。

如需详细了解如何使用 Gemini 3 Pro Image 生成图片，请参阅[使用 Gemini 生成和修改图片](../capabilities/image-generation.md)。

## 正在思考

Gemini 3 Pro Image 始终使用 `HIGH` 思考级别的思考来处理提示，然后再生成最终图片。您无法为此模型关闭思考功能或降低 `thinking_level`。

在思考过程中，模型会生成中间文本和图片思考，这些思考默认会作为标记为 `thought: true` 的 `Part` 对象包含在回答中。如需从回答中省略中间思考部分，请在 `ThinkingConfig` 中将 `include_thoughts` 设置为 `false`（或在 REST 中将 `includeThoughts` 设置为 `false`）。

如需在多轮图片编辑请求中保持上下文，请在后续轮次中传回先前回答中的 `thought_signature` 值。如需了解详情，请参阅[思考](../thinking.md#image-generation-models)和[思考签名](../thinking/thought-signatures.md#multi-turn-image-editing)。
