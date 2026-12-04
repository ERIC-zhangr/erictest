---
title: "Gemini 2.5 Flash"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash?hl=zh-cn
---

> **重要提示：**此模型将于 2026 年 10 月 20 日停用。如需了解推荐的替换模型，请参阅[迁移到最新的 Gemini 模型](../migrate.md)。

Gemini 2.5 Flash 在价格和性能方面都是我们的最佳模型，并且提供全面的功能。Gemini 2.5 Flash 是我们的首款具备[思考能力](../thinking.md)的 Gemini Flash 模型，可让您了解模型在生成回答时所经历的思考过程。

如需详细了解 Gemini 2.5 Flash 的技术信息（例如性能基准、训练数据集信息、在可持续发展方面的努力、预期用途和局限性，以及我们在伦理和安全方面的做法），请参阅我们关于 Gemini 2.5 模型的[技术报告](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf)。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-2.5-flash&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-2.5-flash?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `gemini-2.5-flash` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 |  |
| token 数量上限 | 上下文窗口 | 1,048,576 |
| 输出词元数上限 | 65536 |  |
| 功能 | - [思考](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中）、显式上下文缓存 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 支持 - [调优](../tuning.md) 监督式微调、持续调优、偏好调优、调优检查点 支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、Parallel Web Search、Exa Web Search、适用于企业的 Web 接地 支持 - [代码执行](../tools/code-execution.md) 支持 - [函数调用](../tools/function-calling.md) 支持 - [网址上下文](../url-context.md) 支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付（按用量分级）、优先级随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 输入大小限制 | 500 MiB（已压缩） |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限： 3,000（图片和 PDF 文件总和；在未迁移的区域级、调优或 Model Armor 端点上，最多可包含 10 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB（在未迁移的端点上为 30 MiB） - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减 500 KiB（在未迁移的端点上为 30 MiB） - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 支持的 MIME 类型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | - 每个提示的文件数量上限： 3,000 个 PDF 文件（与图片共享；如果包含纯文本，则总文件数上限为 6,500 个） - 每个文件的页数上限：3,000（在未迁移的端点上为 1,000） - 内嵌部分大小上限： 256 MB（对于未迁移的端点，PDF 为 50 MiB，纯文本为 7 MiB） - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB（对于未迁移的端点，PDF 文件大小上限为 50 MiB，纯文本文件大小上限为 7 MiB） - 通过公开 HTTP 或 HTTPS 网址导入时，每个文件的文件大小上限： 15 MiB（对于未迁移端点上的纯文本，上限为 7 MiB） - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中通过 Google 云端硬盘导入的每个文件的文件大小上限：7 MB（总共 10 MB） - 支持的 MIME 类型： `application/pdf`、`text/plain` |  |
| **视频** videocam | - 视频时长上限（包含音频）：约 45 分钟 - 视频时长上限（不含音频）：约 1 小时 - 每个提示的视频数量上限：10（在未迁移的端点上最多 1 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 支持的 MIME 类型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |  |
| **音频** mic | - 每个提示的音频长度上限：约 8.4 小时或最多 100 万个 token - 每个提示的音频文件数量上限：1,000 个（在未迁移的端点上最多 1 个 HTTP 或 HTTPS 网址） - 内嵌部分大小上限：256 MB - Cloud Storage 中每个文件的文件大小上限：2 GiB 减去 500 KiB - 来自公开 HTTP 或 HTTPS 网址的每个文件的文件大小上限：15 MiB - 语音理解用途：音频总结、转写和翻译 - 支持的 MIME 类型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |  |
| **参数默认值** tune | - 温度：0.0-2.0（默认值为 1.0） - topP：0.0-1.0（默认值为 0.95） - topK：64（固定值） - candidateCount：1-8（默认值为 1） |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 美国：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 南美洲：`southamerica-east1` - 欧洲：`europe-central2`、`europe-north1`、`europe-southwest1`、`europe-west1`、`europe-west2`、`europe-west3`、`europe-west4`、`europe-west8`、`europe-west9` - 亚太地区：`asia-northeast1`、`asia-northeast3`、`asia-south1`、`asia-southeast1`、`australia-southeast1` - 全球：`global` |
| **[机器学习处理](../../resources/data-residency.md)** | - 美国：`Multi-region` - 加拿大：`northamerica-northeast1` - 南美洲：`southamerica-east1` - 欧洲：`Multi-region`、`europe-west2`、`europe-west3`、`europe-west9` - 亚太地区：`asia-northeast1`、`asia-northeast3`、`asia-south1`、`asia-southeast1`、`australia-southeast1` |  |
| 版本 | - `gemini-2.5-flash` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| **批量推理** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **调优** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **上下文缓存** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **RAG 引擎** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| **依托 Google 搜索进行接地和 Grounding with Google Maps** | - 数据驻留 - CMEK - VPC-SC - AXT |  |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。
