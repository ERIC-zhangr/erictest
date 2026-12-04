---
title: "Veo 3.1"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate?hl=zh-cn
---

Veo 3.1 是我们最新的视频生成模型系列。本页面介绍了 Veo 3.1 的功能和特性。

## 3.1 Generate

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `veo-3.1-generate-001` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 photo 图片 仅输入 mic_off 音频 不支持 videocam 视频 仅输出 |  |
| 功能 | - [视频生成](../video/generate-videos-from-text.md) 文生视频、图生视频、根据第一帧和最后一帧生成视频 支持 - [延长视频](../video/extend-videos.md) 支持 - [使用参考图片](../video/generate-videos-from-references.md) 图片素材资源 支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 不支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 技术规格 | **视频** videocam | - 视频时长： 4 秒、6 秒或 8 秒；参考图片转视频仅支持 8 秒。 - 每个提示的输出视频数量上限：4 - 图片转视频输入图片大小上限：20 MB - 支持的宽高比：9:16、16:9 - 支持的输入分辨率：720p、1080p - 支持的输出分辨率： 720p、1080p、4K - 支持的帧速率：24 FPS - 支持的 MIME 类型： `video/mp4` |
| 提示语言 | - 英语 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 美国：`us-central1` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 50 个 token |  |
| 版本 | - `veo-3.1-generate-001` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。

## 3.1 Fast Generate

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `veo-3.1-fast-generate-001` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 photo 图片 仅输入 mic_off 音频 不支持 videocam 视频 仅输出 |  |
| 功能 | - [视频生成](../video/generate-videos-from-text.md) 文生视频、图生视频、根据第一帧和最后一帧生成视频 支持 - [延长视频](../video/extend-videos.md) 支持 - [使用参考图片](../video/generate-videos-from-references.md) 图片素材资源 支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 不支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 技术规格 | **视频** videocam | - 视频时长：4 秒、6 秒或 8 秒。 - 每个提示的输出视频数量上限：4 - 图片转视频输入图片大小上限：20 MB - 支持的宽高比：9:16、16:9 - 支持的输入分辨率：720p、1080p - 支持的输出分辨率：720p、1080p - 支持的帧速率：24 FPS - 支持的 MIME 类型： `video/mp4` |
| 提示语言 | - 英语 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 美国：`us-central1` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 50 个 token |  |
| 版本 | - `veo-3.1-fast-generate-001` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。

> **预览**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受[《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品条款”约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业用途，或向第三方披露生成的输出，并可以按照[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

## 3.1 Lite Generate

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `veo-3.1-lite-generate-001` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 hide_image 图片 不支持 mic_off 音频 不支持 videocam 视频 仅输出 |  |
| 功能 | - [视频生成](../video/generate-videos-from-text.md) 文生视频、图生视频、根据第一帧和最后一帧生成视频 支持 - [延长视频](../video/extend-videos.md) 支持 - [使用参考图片](../video/generate-videos-from-references.md) 不支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 不支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 技术规格 | **视频** videocam | - 视频时长：4 秒、6 秒或 8 秒。 - 每个提示的输出视频数量上限：4 - 图片转视频输入图片大小上限：20 MB - 支持的宽高比：9:16、16:9 - 支持的输入分辨率：720p、1080p - 支持的输出分辨率：720p、1080p - 支持的帧速率：24 FPS - 支持的 MIME 类型： `video/mp4` |
| 提示语言 | - 英语 preview预览版功能 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 美国：`us-central1` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 50 个 token |  |
| 版本 | - `veo-3.1-lite-generate-001` |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。

如需了解 Veo 价格信息，请参阅[在 Agent Platform 中构建和部署 AI 模型的费用](../../generative-ai/pricing.md)页面中的 [Veo](../../generative-ai/pricing.md#veo) 部分。
