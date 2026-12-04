---
title: "Lyria 3"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/lyria/lyria-3?hl=zh-cn
---

> **预览**
>
>
>
>
> 本产品或功能为生成式 AI 预览版产品，受[《Google Cloud 服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品条款”约束。对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业用途，或向第三方披露生成的输出，并可以按照[云端数据处理附录](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

Lyria 是 Google 推出的一款音乐生成模型。本页面介绍了 Lyria 3 的功能和特性。

## 3 Pro 预览版

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/music?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `lyria-3-pro-preview` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 photo 图片 仅输入 mic 音频 仅输出 videocam_off 视频 不支持 |  |
| 功能 | - [文本转音乐](../music/generate-music.md) 支持 - [图片转音乐](../music/generate-music.md) 支持 - [人声生成](../music/generate-music.md) 支持 - [乐器模式](../music/generate-music.md) 支持 - [歌词生成](../music/generate-music.md) 支持 - [用户提供的歌词](../music/generate-music.md) 支持 - [排除提示](../music/music-gen-prompt-guide.md#negative-prompts) 不支持 - [歌曲生成](../music/generate-music.md) 整首歌 支持 - [详细结构控制](../music/music-gen-prompt-guide.md#detailed-structure) 时长、BPM、强度 支持 - [音频水印](../music/generate-music.md) 支持 - [过滤](../music/generate-music.md) 输入、输出（背诵）、输出（声音相似度） 支持 - [提示重写器](../music/generate-music.md) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 |  |
| 技术规格 | **音频** mic | - 音频片段时长上限：184 秒 - 每个提示的片段数量上限：1 - 支持的采样率：44.1 kHz - 支持的比特率：192 kbps - 支持的语言：英语、德语、西班牙语、法语、印地语、日语、韩语和葡萄牙语 - 支持的 MIME 类型： `audio/mp3` |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 10 个 token |  |
| 版本 | - `lyria-3-pro-preview` |  |

## 3 Clip 预览版

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/music?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `lyria-3-clip-preview` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 photo 图片 仅输入 mic 音频 仅输出 videocam_off 视频 不支持 |  |
| 功能 | - [文本转音乐](../music/generate-music.md) 支持 - [图片转音乐](../music/generate-music.md) 支持 - [人声生成](../music/generate-music.md) 支持 - [乐器模式](../music/generate-music.md) 支持 - [歌词生成](../music/generate-music.md) 支持 - [用户提供的歌词](../music/generate-music.md) 支持 - [排除提示](../music/music-gen-prompt-guide.md#negative-prompts) 不支持 - [歌曲生成](../music/generate-music.md) 30 秒片段 支持 - [详细结构控件](../music/music-gen-prompt-guide.md#detailed-structure) BPM、强度 支持 - [音频水印](../music/generate-music.md) 支持 - [过滤](../music/generate-music.md) 输入、输出（背诵）、输出（声音相似度） 支持 - [提示重写器](../music/generate-music.md) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 |  |
| 技术规格 | **音频** mic | - 音频片段时长上限：30 秒 - 每个提示的片段数量上限：1 - 支持的采样率：44.1 kHz - 支持的比特率：192 kbps - 支持的语言：英语、德语、西班牙语、法语、印地语、日语、韩语和葡萄牙语 - 支持的 MIME 类型： `audio/mp3` |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 10 个 token |  |
| 版本 | - `lyria-3-clip-preview` |  |

如需了解 Lyria 价格信息，请参阅[在 Gemini Enterprise Agent Platform 中构建和部署 AI 模型的费用](../../generative-ai/pricing.md#lyria-models)页面中的 [Lyria](../../generative-ai/pricing.md#lyria) 部分。
