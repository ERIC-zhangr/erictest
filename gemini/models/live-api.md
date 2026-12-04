---
title: "Gemini Live API 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api?hl=zh-cn
---

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/live-api/live-api-diagram.png?hl=zh-cn)

Gemini Live API 支持与 Gemini 进行低延迟、实时的语音和视频交互。它能够处理连续的音频、视频或文本流，以提供即时、自然逼真的语音回答。这为您的用户创造了自然的对话式体验。实时虚拟形象提供了一个选项，可让用户与一个与语音回答同步的拟人化图标进行互动，从而为用户提供更优质、更具亲和力的体验。

[在 Agent Studio 中试用 Gemini Live API](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)

## 应用场景示例

Gemini Live API 可用于为各种行业构建实时语音和视频代理，包括：

- **品牌企业大使**：在企业网站媒体资源或移动应用中部署的互动式品牌代表，由授权员工肖像或已签署企业授权书的付费人才生成。
- **电子商务和零售**：提供个性化推荐的购物助理，以及解决客户问题的支持人员。
- **游戏**：互动式非玩家角色 (NPC)、游戏内帮助助理和游戏内内容的实时翻译。
- **新一代界面**：在机器人、智能眼镜和车辆中提供语音和视频功能。
- **医疗保健**：协助处理设施和护理后勤工作的导航指南。
- **金融服务**：用于对日常银行请求进行分类的对话智能体。
- **教育**：提供个性化指导和反馈的 AI 导师和学习伙伴。

## 主要特性

Gemini Live API 提供了一套全面的功能，用于构建强大的语音和视频代理：

- **高音质**：Gemini Live API 可提供多种语言的自然、逼真的语音。
- [**预构建和自定义语音**](live-api/configure-language-voice.md#voices-supported)：使用 30 种预构建的高清语音配置回答，或在每个会话中复制自定义语音。
- [**多语言支持**](live-api/configure-language-voice.md#languages-supported)：支持用 24 种语言进行对话。
- [**打断功能**](live-api/configure-language-voice.md#voice-activity-detection)：用户可以随时中断模型，以便进行响应式互动。
- [**共情对话**](live-api/configure-gemini-capabilities.md#use-affective-dialog)：根据用户输入内容的情绪表达调整回答风格和语气。
- [**工具使用**](live-api/configure-gemini-capabilities.md#configure-tool-use)：集成函数调用和 Google 搜索等工具，实现动态交互。
- [**音频转写**](live-api/start-manage-session.md#enable-audio-transcription)：提供用户输入和模型输出的文本转写内容。如需将转写作为最终目标，而不是对话的辅助渠道，请参阅 [Gemini 3.5 Transcribe](gemini/3-5-transcribe.md)。
- [**主动音频**](live-api/configure-gemini-capabilities.md#use-proactive-audio)：可让您控制模型何时响应以及在哪些情境下响应。

## 技术规格

下表列出了 Gemini Live API 的技术规范：

| 类别 | 详细信息 |
| --- | --- |
| 输入模态 | 音频（原始 16 位 PCM 音频，16 kHz，小端序）、图片/视频（JPEG 1 FPS）、文本 |
| 输出模态 | 对话式 Gemini Live API 模型输出音频（原始 16 位 PCM 音频，24 kHz，小端序），如果您启用[音频转写](live-api/start-manage-session.md#enable-audio-transcription)，则还会输出可选的文本转写内容。`gemini-3.5-transcribe-live` 仅输出文本。 |
| 视频（实时虚拟形象） | 视频 (MP4) |
| 协议 | 有状态 WebSocket 连接 (WSS) |

## 支持的模型

以下模型支持 Gemini Live API。根据您的交互需求选择合适的模型。

| 模型 ID | 可用性 | 使用场景 | 主要特性 |
| --- | --- | --- | --- |
| [`gemini-3.8-live`](gemini/3-8-live.md) | 已全面推出 | **推荐**。低延迟语音代理。支持无缝多语言切换。 | - 原生音频 - 音频转写 - 语音活动检测 - 共情对话 - 主动音频 - 工具使用 - 实时虚拟形象 |
| [`gemini-live-2.5-flash-native-audio`](gemini/2-5-flash-live-api.md) | 正式版 | **推荐**。低延迟语音代理。支持无缝多语言切换和情感基调。 | - 原生音频 - 音频转写 - 语音活动检测 - 共情对话 - 主动音频 - 工具使用 |
| [`gemini-3.5-transcribe-live`](gemini/3-5-transcribe.md) | 正式版 | 仅限语音转文字。实时字幕、听写和通话转写。返回文本而非音频，因此不会进行对话。 | - 临时和最终转写内容 - 自动检测语言，支持代码切换 - 话语级时间戳 - 自定义词汇偏好 |

## 开始使用

选择与您的开发环境相符的指南：

> **提示：**如果您使用 AI 编码助理，则可以通过运行 `npx skills add google/skills --skill gemini-live-api`，从 [`google/skills` GitHub 代码库](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/SKILL.md)安装 Gemini Live API 智能体技能 (`gemini-live-api`)。

        推荐（因其易用性）

### [生成式 AI SDK 教程](live-api/get-started-sdk.md)

使用 Gen AI SDK 连接到 Gemini Live API，以构建具有 Python 后端的实时多模态应用。

        原始协议控制

### [WebSocket 教程](live-api/get-started-websocket.md)

使用 WebSockets 连接到 Gemini Live API，以构建一个具有 JavaScript 前端和 Python 后端的实时多模态应用。

        智能体开发套件

### [ADK 教程](live-api/get-started-adk.md)

创建代理，并使用智能体开发套件 (ADK) 流式传输功能来实现语音和视频通信。

### 合作伙伴集成

如果您想与我们的部分合作伙伴集成，这些平台已通过 WebRTC 协议集成了 Gemini Live API，可简化实时音频和视频应用的开发。

- [每天](https://www.daily.co/products/gemini/multimodal-live-api/)
- [LiveKit](https://docs.livekit.io/agents/integrations/google/#multimodal-live-api)
- [Twilio](https://www.twilio.com/docs)
- [Voximplant](https://voximplant.com/products/gemini-client)

#### LiveKit 和 ADK 参考架构

对于需要复杂会话编排、路由和多智能体委托的高级生产级语音助理，您可以使用 **LiveKit (WebRTC)**，通过**智能体开发套件 (ADK)** 与 **Gemini Live API** 进行低延迟双向集成。

借助此架构，您可以部署一个编排智能体来处理初始客户互动，并动态地将请求路由到专门的子智能体（例如，使用 `transferAgent` 编排将上下文委托给机票预订或酒店预订智能体）。

如需探索和部署此参考设计，请参阅 [GitHub 上的官方参考代码库实现](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/multimodal-live-api/livekit-adk)。
