---
title: "Lyria | AI 音乐生成器"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/overview?hl=zh-cn
---

> 如需查看 Lyria 音乐生成示例，
> 请在以下任一环境中运行“使用 Python SDK 进行 Lyria 音乐生成”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fmusic%2Fgetting-started%2Flyria3_music_generation.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fmusic%2Fgetting-started%2Flyria3_music_generation.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb)

Lyria 提供了多种模型，可用于生成音频。
借助 Lyria 3，您可以生成 30 秒的歌曲片段。
借助 Lyria 3 Pro，您可以生成 184 秒的音轨，这些音轨具有
清晰的音乐结构和人声，并且是根据您在
Google Cloud 控制台中提供的提示或在 Agent Platform API 请求中发送的提示生成的。

[在 Agent Platform (Agent Platform Studio) 上试用 Lyria](https://console.cloud.google.com/agent-platform/studio/media/music?hl=zh-cn)

## Gemini Enterprise Agent Platform 上的 Lyria 模型

您可以使用多种 Lyria 音乐创作模型。如需了解详情，请参阅 [Lyria 模型](../google-models.md#lyria-models)。

## 位置

位置是您可以在请求中指定的[区域](https://docs.cloud.google.com/about/locations?hl=zh-cn)，用于
控制静态数据的存储位置。如需查看
Gemini Enterprise Agent Platform 服务的可用区域列表，请参阅 [Agent Platform 位置](../../resources/locations.md)。

## Responsible AI

Lyria 根据提示生成音乐。Lyria 采取了安全措施，包括内容安全过滤器、朗诵检查和艺术家意图检查，以防止输入和生成有害或不当内容。生成音频时会使用 SynthID 水印。违反 [Responsible AI 准则](../responsible-ai.md) 的提示可能会被屏蔽。
