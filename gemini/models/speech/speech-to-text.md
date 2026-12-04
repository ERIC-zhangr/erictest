---
title: "将语音转成文字"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/speech/speech-to-text?hl=zh-cn
---

本页面介绍如何使用 Vertex AI Studio 将语音转成文字。

如需了解如何将文字转成语音，请参阅[使用 Gemini TTS 生成语音](../text-to-speech/overview.md)。

## 将语音转成文字

如需将语音转成文字，请执行以下操作：

1. 在 Google Cloud 控制台的“Agent Platform”部分中，前往 **Vertex AI Studio** 页面。

   [进入 Vertex AI Studio](https://console.cloud.google.com/agent-platform/studio/overview?hl=zh-cn)
2. 点击**生成语音**。
3. 选择**语音转文字**标签页。
4. 在**语音**中，点击**浏览**以选择要转成文字的音频文件。
5. 在**语言**选择器框中，选择音频文件中的语音语言。
6. 点击**提交**。

   转换后的文字会显示在**文字**中。

## 限制

- 音频文件不得超过 60 秒或 10 MB（以较小者为准）。
- 文件使用 [Chirp](https://cloud.google.com/speech-to-text/v2/docs/usm/usm-model?hl=zh-cn) 模型进行转写。
- 仅支持 16 位线性 PCM WAV 文件。

您可以直接使用 [Speech-to-Text 界面](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console?hl=zh-cn)来突破这些限制。

## 后续步骤

- 如需了解更多模型、高级功能以及最多可转写 8 小时的文件的功能，请参阅 [Speech-to-Text](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console?hl=zh-cn)。
