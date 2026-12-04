---
title: "Lyria 2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/lyria/lyria-002?hl=zh-cn
---

Lyria 是 Google 推出的一款音乐生成模型。本页面介绍了 `lyria-002` 的功能和特性。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/music?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `lyria-002` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输入 hide_image 图片 不支持 mic 音频 仅输出 videocam_off 视频 不支持 |  |
| 功能 | - [文本转音乐](../music/generate-music.md) 支持 - [图生音乐](../music/generate-music.md) 不支持 - [人声生成](../music/generate-music.md) 不支持 - [乐器模式](../music/generate-music.md) 不支持 - [歌词生成](../music/generate-music.md) 不支持 - [用户提供的歌词](../music/generate-music.md) 不支持 - [排除提示](../music/music-gen-prompt-guide.md#negative-prompts) 支持 - [歌曲生成](../music/generate-music.md) 不支持 - [详细结构控制](../music/music-gen-prompt-guide.md#detailed-structure) 不支持 - [音频水印](../music/generate-music.md) 不支持 - [过滤](../music/generate-music.md) 不支持 - [提示重写器](../music/generate-music.md) 不支持 - [Content Credentials (C2PA)](../content-credentials.md) 不支持 |  |
| 技术规格 | **音频** mic | - 音频片段时长上限：32.8 秒 - 每个提示的片段数量上限：4 - 支持的采样率：48kHz - 支持的 MIME 类型： `audio/wav` |
| 提示语言 | - 美国英语 (`en-us`) |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| 配额 | - **每个基本模型每分钟的区域级在线预测请求数**：每分钟 10 个 token |  |
| 版本 | - `lyria-002` |  |

如需了解 Lyria 价格信息，请参阅[在 Gemini Enterprise Agent Platform 中构建和部署 AI 模型的费用](../../generative-ai/pricing.md#lyria-models)页面中的 [Lyria](../../generative-ai/pricing.md#lyria) 部分。
