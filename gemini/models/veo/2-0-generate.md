---
title: "Veo 2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate?hl=zh-cn
---

> **注意**：下表介绍了已弃用的图片生成端点及其替代端点。我们建议您在 2026 年 6 月 30 日之前更新模型端点，以免服务中断。
>
>
>
> | 已停用的端点 | 推荐的端点迁移 |
> | --- | --- |
> | `veo-3.0-generate-001` | `veo-3.1-generate-001` |
> | `veo-3.0-fast-generate-001` | `veo-3.1-fast-generate-001` |
> | `veo-2.0-generate-001` | `veo-3.1-generate-001` |

Veo 2 是我们稳定版视频生成模型系列。本页面介绍了 Veo 2 的功能和特性。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn)

| 模型 ID | `veo-2.0-generate-001` |  |
| --- | --- | --- |
| 模态 | description 文本 仅限输入 photo 图片 不支持 mic 音频 不支持 videocam 视频 仅限输出 |  |
| 功能 | - [视频生成](../video/generate-videos-from-text.md) 文本转视频、图片转视频 支持 - [延长视频](../video/extend-a-veo-video.md) 不支持 - [使用参考图片](../video/use-reference-images-to-guide-video-generation.md) 样式图片、素材资源图片 支持 - [重写提示](../video/turn-the-prompt-rewriter-off.md) 支持 - [声音生成](../video/video-gen-prompt-guide.md#audio) 不支持 - [将对象插入视频中](../video/insert-objects-into-videos.md) 支持 - [从视频中移除对象](../video/remove-objects-from-videos.md) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 受支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 不支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 不支持 - [固定配额](../quotas.md) 支持 |  |
| 如需了解详情，请参阅[消费选项](../deploy/consumption-options.md)。 |  |  |
| 配额 | - 每个基本模型每分钟的区域级在线预测请求数：10 |  |
| 技术规范 | **视频** videocam | - 视频时长： 5 到 8 秒 - 每个提示的输出视频数量上限： 4 - 图片转视频功能支持的输入图片大小上限： 20 MB - 支持的宽高比：9:16、16:9 - 支持的输出分辨率： 720p - 支持的输入分辨率： 720p - 支持的帧速率： 24 FPS - 支持的 MIME 类型： `video/mp4` |
| 提示语言 | - 英语 |  |
| 支持的区域 | 模型可用性 |  |
| 如需了解详情，请参阅[部署和端点](../../resources/locations.md)。 |  |  |
| 版本 | - `veo-2.0-generate-001` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |
| 价格 | 请参阅[价格](../../generative-ai/pricing.md)。 |  |

如需了解 Veo 价格信息，请参阅 [Agent Platform 中构建和部署 AI 模型的费用](../../generative-ai/pricing.md)页面中的 [Veo](../../generative-ai/pricing.md#veo) 部分。
