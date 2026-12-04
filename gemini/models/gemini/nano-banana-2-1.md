---
title: "Gemini Nano Banana 2.1"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1?hl=zh-cn
---

Gemini Nano Banana 2.1 针对多模态图片生成和编辑进行了优化，并且具有良好的性价比。

> **注意：**Nano Banana 2.1 不支持 `seed`、`topK`、`logprobs`、`temperature` 和 `topP` 参数。设置其中任何参数都会返回 API 错误。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-nano-banana-2.1&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-nano-banana-2.1?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-nano-banana-2.1&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-nano-banana-2.1` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 输入和输出 mic_off 音频 不支持 videocam 视频 仅输入 |  |
| token 数量上限 | 上下文窗口 | 131,072 |
| 输出词元数上限 | 32,768 |  |
| 功能 | - [思考](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中） 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [图片生成](../capabilities/image-generation.md) 图片生成、根据视频输入生成图片 支持 - [修改图片](../capabilities/gemini-edit-images.md) 修改图片、多轮图片修改 支持 - [交错图片和文本](../capabilities/image-generation.md#interleaved-images) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [虚拟试穿](../capabilities/generate-virtual-try-on-images.md) 支持 - [人像生成](../../reference/rest/Shared.Types/PersonGeneration.md) 支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、图片搜索、适用于企业的 Web 接地 支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | 500 MiB（已压缩） |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：14 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 每个提示的输出图片数量上限：受限于 32,768 个输出 token - 支持的宽高比：1:1、3:2、2:3、3:4、1:4、4:1、4:3、4:5、5:4、1:8、8:1、9:16、16:9、21:9 - 支持的分辨率：1K、2K、4K - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | - 每个提示的文件数量上限：128k 个 token 的上下文窗口支持的数量 - 每个文件的页数上限：12.8 万个 token 的上下文窗口支持的页数 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **视频** videocam | - 每个提示的输入视频文件数量上限：10 - 每个提示的 YouTube 网址数量上限：1 - 视频时长上限（不含音频）：12.8 万个 token 的上下文窗口支持的时长（约 25 分钟）。 - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **参数默认值** tune | - candidateCount：1 - Temperature、topP、topK、seed、logprobs：不支持 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 全球：`global` |  |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` |  |
| **[优先级随用随付](../priority-paygo.md)** | - 全球：`global` |  |
| 版本 | - `gemini-nano-banana-2.1` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

### 图片生成规范

Nano Banana 2.1 每张输入图片会消耗 1,120 个 token。

输出生成式图像 token 消耗量因生成的图片分辨率而异：

| 输出分辨率 | 大致百万像素数 | 输出图片 token 数 |
| --- | --- | --- |
| 1,000 | 1 | 1120 |
| 2,000 | 4 | 1,680 |
| 4,000 | 16 | 3,780 |

> **注意：**其他模态（例如文本和视频）的输入和输出 token 会产生额外费用。如需了解最新价格，请参阅[价格页面](https://cloud.google.com/model-garden/pricing?hl=zh-cn)。

如需详细了解如何使用 Nano Banana 2.1 生成图片，请参阅[使用 Gemini 生成和修改图片](../capabilities/image-generation.md)。
