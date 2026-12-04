---
title: "使用 Agent Platform 生成视频"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/overview?hl=zh-cn
---

> 如需查看在 Agent Platform 中生成视频的示例，请在以下任一环境中运行“Gemini Omni 1.2 Flash 视频生成”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_omni_1_2_flash_video_gen.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_omni_1_2_flash_video_gen.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

您可以使用 Gemini Enterprise Agent Platform 生成视频，方法是在 [Agent Platform Media Studio](https://console.cloud.google.com/agent-platform/studio/media/video?hl=zh-cn) 中使用 Gemini Omni 或 Veo on Gemini Enterprise Agent Platform 模型，或者使用它们各自的 API。

## 模型版本

您可以使用多种视频生成模型。如需了解详情，请参阅 [Google 模型](../google-models.md)。

## 主要特性

Gemini Omni 和 Veo 擅长各种视觉和电影风格，并具备以下功能：

- [文本转视频](generate-videos-from-text.md)
- [首帧图片转视频](generate-videos-from-an-image.md)
- [根据第一帧和最后一帧生成视频](generate-videos-from-first-and-last-frames.md)
- [根据参考内容生成视频](generate-videos-from-references.md)
- [延长视频](extend-videos.md)
- [编辑视频](edit-videos.md)
- [提高视频的分辨率](upscale-videos.md)

借助 `gemini-omni-1.2-flash`，您可以生成或编辑时长为 3 到 15 秒、分辨率为 360p、720p、1080p 或 4K 的视频，指定 `generation_config.seed` 以获得可重现的视频输出，并附加自定义元数据[标签](../capabilities/add-labels-to-api-calls.md) (`labels`) 以整理请求和跟踪已出账单费用。

如需详细了解如何编写有效的文本提示词来生成视频，请参阅[视频生成提示词指南](video-gen-prompt-guide.md)和 [Veo 最佳实践](best-practice.md)。

## 位置

如需详细了解 Google 模型在哪些位置可用，请参阅[部署和端点](../../resources/locations.md)。

## Responsible AI

Gemini Omni 和 Veo 在设计时考虑到了 Google 的 [AI 原则](https://ai.google/principles/?hl=zh-cn)。不过，请务必了解如何以负责任的方式安全地测试和部署 Google 的模型。如需了解详情，请参阅 [Veo 的 Responsible AI](responsible-ai-and-usage-guidelines.md)。
