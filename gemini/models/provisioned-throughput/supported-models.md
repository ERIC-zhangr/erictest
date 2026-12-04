---
title: "支持的模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models?hl=zh-cn
---

下表显示了支持预配吞吐量的模型、每个[生成式 AI 算力单元 (GSU) 的吞吐量，以及每个模型的消耗率](measure-provisioned-throughput.md#gsu-burndown-rate)。

## Google 模型

预配吞吐量仅支持您使用特定模型 ID（而非模型别名）直接从项目中调用的模型。如需使用预配吞吐量对模型进行 API 调用，您必须使用特定的模型版本 ID（例如 `gemini-2.0-flash-001`），而不是[模型版本别名](../../machine-learning/model-registry/model-alias.md)。

虽然预配吞吐量可确保模型请求的容量，但它不包含或绕过您可能使用的其他工具（例如[接地](../grounding/overview.md)）的配额。根据工作负载的大小，您可能需要单独为这些工具申请更多配额。

此外，预配吞吐量不支持由其他 Gemini Enterprise Agent Platform 产品（例如 Gemini Enterprise Agent Platform 上的 Agent Conversation 和 Gemini Enterprise Agent Platform 上的 Agent Search）调用的模型。例如，如果您在使用 Agent Search 时向 Gemini 3.5 Flash 发出 API 调用，则您为 Gemini 3.5 Flash 订购的预配吞吐量无法保证 Agent Search 发出的调用。

预配吞吐量不支持[批量预测](../capabilities/batch-prediction-gemini.md)调用。

下表显示了支持预配吞吐量的 Google 模型的吞吐量、购买增量和消耗率。每秒吞吐量是指每秒所有请求中的提示输入和生成的输出。

如需了解您的工作负载需要多少 token，请参阅 [SDK 词元化器](../capabilities/list-token.md)或 [countTokens API](../capabilities/get-token-count.md)。

| **模型** | **每个 GSU 的每秒吞吐量** | **单位** | **最小 GSU 购买增量** | **消耗率** |
| --- | --- | --- | --- | --- |
| [Gemini 4 Neon](../gemini/4-neon.md) 支持的最新版本：`gemini-4-neon` | 345 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token **自 2027 年 1 月 12 日起（默认）：** 1 个输入文本缓存写入 token = 1.25 个 token 1 个输入图片缓存写入 token = 1.25 个 token 1 个输入视频缓存写入 token = 1.25 个 token 1 个输入音频缓存写入 token = 1.25 个 token |
| [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) 支持的最新版本：`gemini-4-neon-cyber-permissive` | 345 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token **自 2027 年 1 月 12 日起（默认）：** 1 个输入文本缓存写入 token = 1.25 个 token 1 个输入图片缓存写入 token = 1.25 个 token 1 个输入视频缓存写入 token = 1.25 个 token 1 个输入音频缓存写入 token = 1.25 个 token |
| [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) 支持的最新版本：`gemini-4-hydrogen` | 685 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token **自 2027 年 1 月 12 日起（默认）：** 1 个输入文本缓存写入 token = 1.25 个 token 1 个输入图片缓存写入 token = 1.25 个 token 1 个输入视频缓存写入 token = 1.25 个 token 1 个输入音频缓存写入 token = 1.25 个 token |
| [Gemini 4 Carbon](../gemini/4-carbon.md) 支持的最新版本：`gemini-4-carbon` | 260 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token |
| [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) 支持的最新版本：`gemini-4-carbon-cyber-permissive` | 260 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token |
| [Gemini 4 Argon](../gemini/4-argon.md) 支持的最新版本：`gemini-4-argon` | 260 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token |
| [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) 支持的最新版本：`gemini-4-argon-cyber-permissive` | 260 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.05 个 token 1 个输入图片缓存读取 token = 0.05 个 token 1 个输入视频缓存读取 token = 0.05 个 token 1 个输入音频缓存读取 token = 0.05 个 token 1 个输出回答/推理文本 token = 5 个 token |
| [Gemini 3.8 Live](../gemini/3-8-live.md) 支持的最新版本：`gemini-3.8-live` | 1,350 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入音频 token = 4 个 token 1 个输入图片/视频 token = 1.4 个 token 1 个输出文本 token = 6 个 token 1 个输出音频 token = 16 个 token 1 个输出视频 token = 1.4 个 token |
| [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) 支持的最新版本：`gemini-3.8-flash-cyber` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 5 个 token |
| [Gemini 3.8 Flash](../gemini/3-8-flash.md) 支持的最新版本：`gemini-3.8-flash` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 5 个 token |
| [Gemini Omni 1.2 Flash](../gemini/omni-1-2-flash.md) 支持的最新版本：`gemini-omni-1.2-flash` | 685 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输出文本 token（回答和推理）= 6 个 token 1 个输出视频 token = 8 个 token |
| [Gemini Omni 1.1 Flash](../gemini/omni-1-1-flash.md) 支持的最新版本：`gemini-omni-1.1-flash-preview`（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 670 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输出文本 token（回答和推理）= 6 个 token 1 个输出视频 token = 12 个 token |
| [Gemini 3.7 Flash](../gemini/3-7-flash.md) 支持的最新版本：`gemini-3.7-flash` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 5 个 token |
| [Gemini 3.6 Flash](../gemini/3-6-flash.md) 支持的最新版本：`gemini-3.6-flash` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 5 个 token |
| [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) 支持的最新版本：`gemini-3.5-flash-lite` | 3,360 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 9 个 token |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md) 支持的最新版本：`gemini-3.1-flash-lite-image` | 4,030 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token 1 个输出图片 token = 120 个 token |
| [Gemini 3 Pro Image](../gemini/3-pro-image.md) 支持的最新版本：`gemini-3-pro-image` | 500 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token 1 个输出图片 token = 60 个 token |
| [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) 支持的最新版本：`gemini-nano-banana-2.1` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输出回答文本 token = 5 个 token 1 个输出推理文本 token = 5 个 token 1 个输出图片 token = 20 个 token |
| [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) 支持的最新版本：`gemini-3.1-flash-image` | 2,015 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token 1 个输出图片 token = 120 个 token |
| [Gemini 3.5 Flash](../gemini/3-5-flash.md) 支持的最新版本：`gemini-3.5-flash` | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本 token = 6 个 token |
| [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) 支持的最新版本：`gemini-3.1-flash-lite` | 4030 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 2 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.2 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token |
| [Gemini 3.1 Pro](../gemini/3-1-pro.md) 支持的最新版本：`gemini-3.1-pro-preview`（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 500 | 令牌 | 1 | **输入 token 数量小于或等于 200,000：** 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入缓存 token = 0.1 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token **输入 token 数量大于 200,000：** 1 个输入文本 token = 2 个 token 1 个输入图片 token = 2 个 token 1 个输入视频 token = 2 个 token 1 个输入音频 token = 2 个 token 1 个输入缓存 token = 0.2 个 token 1 个输出回答文本 token = 9 个 token 1 个输出推理文本 token = 9 个 token |
| [Gemini 3 Flash](../gemini/3-flash.md) 支持的最新版本：`gemini-3-flash-preview`（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 2015 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 2 个 token 1 个输入文本、图片、视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.2 个 token 1 个输出回答文本 token = 6 个 token 1 个输出推理文本 token = 6 个 token |
| [Gemini 2.5 Pro](../gemini/2-5-pro.md) 支持的最新版本：`gemini-2.5-pro` | 650 | 令牌 | 1 | **小于或等于 200,000 个输入 token：** 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输出回答文本 token = 8 个 token 1 个输出推理文本 token = 8 个 token **大于 200,000 个输入 token：** 1 个输入文本 token = 2 个 token 1 个输入图片 token = 2 个 token 1 个输入视频 token = 2 个 token 1 个输入音频 token = 2 个 token 1 个输出回答文本 token = 12 个 token 1 个输出推理文本 token = 12 个 token |
| [Gemini 2.5 Flash 图片](../gemini/2-5-flash-image.md) 支持的最新版本：`gemini-2.5-flash-image` | 2,690 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输出文本 token = 9 个 token 1 个输出图片 token = 100 个 token |
| [Gemini 2.5 Flash](../gemini/2-5-flash.md) 支持的最新版本：`gemini-2.5-flash` | 2690 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 4 个 token 1 个输出回答文本 token = 9 个 token 1 个输出推理文本 token = 9 个 token |
| [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) 支持的最新版本 ([GA](https://cloud.google.com/products?hl=zh-cn#product-launch-stages))：`gemini-2.5-flash-lite` 支持的最新版本（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)）：`gemini-2.5-flash-lite-preview-09-2025` | 8,070 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 3 个 token 1 个输出回答文本 token = 4 个 token 1 个输出推理文本 token = 4 个 token |
| [Gemini 2.5 Flash（支持 Gemini Live API 原生音频功能）](../gemini/2-5-flash-live-api.md) 支持的最新版本：`gemini-live-2.5-flash-native-audio` | 1,620 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入音频 token = 6 个 token 1 个输入视频 token = 6 个 token 1 个输入图片 token = 6 个 token 1 个输入会话记忆 token = 1 个 token 1 个输出文本 token = 4 个 token 1 个输出音频 token = 24 个 token |
| [虚拟试穿](../vto/virtual-try-on-001.md) 支持的最新版本：`virtual-try-on-001` | 0.02 | 图片 | 1 | 每秒 1 张图片 = 0.02 个 token |
| [Veo 3.1 Lite Generate](../veo/3-1-generate.md#3.1-lite-generate-001-preview) 支持的最新版本：`veo-3.1-lite-generate-001` | 0.0350 | 视频秒数 (720p) | 1 | 1 秒 (720p) 输出视频 = 1 秒输出视频 |
| 视频+音频秒数 (720p) | 1 | 1 秒输出视频+音频 (720p) = 1.75 秒输出视频 |  |  |
| 视频秒数 (1080p) | 1 | 1 秒输出视频 (1080p) = 1.75 秒输出视频 (720p) |  |  |
| 视频+音频秒数 (1080p) | 1 | 1 秒 (1080p) 输出视频+音频 = 2.33 秒 (720p) 输出视频 |  |  |
| [Veo 3.1](../veo/3-1-generate.md#3.1-generate-001) 支持的最新版本：`veo-3.1-generate-001` | 0.0040 | 视频秒数 | 1 | 1 秒输出视频 = 1 秒输出视频 |
| 视频+音频秒数 | 1 | 1 秒输出视频+音频 = 2 秒输出视频 |  |  |
| [Veo 3.1 Fast](../veo/3-1-generate.md#3.1-fast-generate-001) 支持的最新版本：`veo-3.1-fast-generate-001` | 0.01 | 视频秒数 (720p) | 1 | 1 秒 (720p) 输出视频 = 1 秒输出视频 |
| 视频和音频秒数 (720p) | 1 | 1 秒输出视频 (720p) + 音频 = 1.30 秒输出视频 |  |  |
| 视频秒数 (1080p) | 1 | 1 秒输出视频 (1080p) = 1.30 秒输出视频 (720p) |  |  |
| 视频和音频秒数 (1080p) | 1 | 1 秒输出视频 + 音频 (1080p) = 1.60 秒输出视频 (720p) |  |  |
| 视频秒数 (4k) | 1 | 1 秒输出视频 (4k) = 3.40 秒输出视频 (720p) |  |  |
| 视频 + 音频秒数 (4k) | 1 | 1 秒输出视频 + 音频 (4k) = 4 秒输出视频 (720p) |  |  |

如需了解模型的功能以及输入或输出限制，请参阅相应模型的文档。

> **注意：**自 2027 年 1 月 12 日起，[Gemini 4 Hydrogen](../gemini/4-hydrogen.md) 及更高版本的模型支持具有 TTL 配置的缓存控制功能。对于这些模型，默认情况下，缓存写入操作会以每个 token 1.25 个 token 的速率消耗，而保留时间越长，消耗速率越高。

> **申请访问权限：**模型 `gemini-live-2.5-flash` 为非公开正式版。如需了解如何访问此版本，请参阅[访问权限申请页面](https://docs.google.com/forms/d/e/1FAIpQLScxBeD4UJ8GbUfX4SXjj5a1XJ1K7Urwvb0iSGdGccNcFRBrpQ/viewform?hl=zh-cn)。

您可以随时升级到新模型。如需了解模型可用性和停用日期，请参阅 [Google 模型](../model-versions.md#stable-versions-available)。

如需详细了解受支持的位置，请参阅[可用位置](../../resources/locations.md#available-regions)。

## 合作伙伴模型

下表显示了支持预配吞吐量的[合作伙伴模型](../partner-models/use-partner-models.md)的吞吐量、购买增量和消耗率。[Claude 模型](../../index.md#partner-models)以每秒词元数为单位进行衡量，每秒词元数定义为所有请求中每秒的输入和输出词元的总数。

| **模型** | **每个 GSU 的吞吐量（词元数/秒）** | **最低 GSU 购买量** | **GSU 购买增量** | **消耗率** |
| --- | --- | --- | --- | --- |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 | 10,417 | 1 | 1 | **100,000 个输入 token 或更少：** 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token **超过 100,000 个输入 token：** 1 个输入 token = 5 个 token 1 个输出 token = 25 个 token 1 个缓存写入（5 分钟）token = 6.25 个 token 1 个缓存写入（1 小时）token = 10 个 token 1 个缓存命中 token = 0.5 个 token |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 | 525 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.05 个 token |
| Google Cloud 上的 Anthropic Claude Opus 5.5 | 261 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.05 个 token |
| Google Cloud 上的 Anthropic Claude Fable 5.2 [快速模式](../partner-models/claude/fast-mode.md) (`"speed": "fast"`) 不在预配吞吐量涵盖范围内，始终按[pay-as-you-go](../standard-paygo.md)模式计费。 | 131 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.025 个 token |
| Google Cloud 上的 Anthropic Claude Fable 5.1 | 105 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.025 个 token |
| Google Cloud 上的 Anthropic Claude Opus 5 | 210 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Sonnet 5 | 350 | 25 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Fable 5 | 105 | 1 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Opus 4.8 | 210 | 35 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Opus 4.7 | 210 | 35 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 | 350 | 25 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Opus 4.6 | 210 | 35 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） | 210 | 35 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） | 350 | 25 | 1 | **输入 token 数量少于 200,000 个：** 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token **输入 token 数量大于或等于 200,000 个：** 1 个输入 token = 2 个 token 1 个输出 token = 7.5 个 token 1 个缓存写入（5 分钟）token = 2.5 个 token 1 个缓存写入（1 小时）token = 4 个 token 1 个缓存命中 token = 0.2 个 token |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 | 1050 | 8 | 1 | **输入 token 数量少于 200,000 个：** 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet（已弃用） | 350 | 25 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3.5 Sonnet v2（已弃用） | 350 | 25 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku（已弃用） | 2000 | 10 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3 Opus | 70 | 35 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） | 4,200 | 5 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存写入（1 小时）token = 2 个 token 1 个缓存命中 token = 0.1 个 token |
| Google Cloud 上的 Anthropic Claude 3.5 Sonnet（已弃用） | 350 | 25 | 1 | 1 个输入 token = 1 个 token 1 个输出 token = 5 个 token 1 个缓存写入（5 分钟）token = 1.25 个 token 1 个缓存命中 token = 0.1 个 token |

如需了解支持的位置，请参阅 [Anthropic Claude 区域可用性](../../resources/locations.md#genai-partner-models)。如需为 Anthropic 模型订购预配吞吐量，请与您的 [Google Cloud 客户代表](https://cloud.google.com/contact?hl=zh-cn)联系。

## 开放模型

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

下表显示了支持预配吞吐量的[开放模型](../maas/use-open-models.md)的吞吐量、购买增量和消耗率。

| **模型** | **每个 GSU 的吞吐量（词元数/秒）** | **最低 GSU 购买量** | **GSU 购买增量** | **消耗率** |
| --- | --- | --- | --- | --- |
| [Gemma 4 26B A4B IT](../maas/google/gemma-4-26b-a4b-it.md) 支持的最新版本：`gemma-4-26b-a4b-it-maas` 此模型的预配吞吐量支持按与 Google 模型相同的 SKU 计费，但受开放模型[功能](supported-models.md#capabilities)的约束。 | 6,725 | 1 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输出文本 token = 4 个 token |
| [Llama 4 Maverick 17B-128E](../partner-models/llama/llama4-maverick.md) 支持的最新版本：`llama-4-maverick-17b-128e-instruct-maas` | 2,800 | 1 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输出文本 token = 4 个 token |
| [Llama 4 Scout 17B-16E](../partner-models/llama/llama4-scout.md) 支持的最新版本：`llama-4-scout-17b-16e-instruct-maas` | 4,035 | 1 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输出文本 token = 3 个 token |
| [OpenAI gpt-oss 120B](../maas/openai/gpt-oss-120b.md) 支持的最新版本：`gpt-oss-120b-maas` | 11,205 | 1 | 1 | 1 个输入文本 token = 1 个 token 1 个输出文本 token = 4 个 token |

## Google 模型和开放模型的功能

下表列出了 Google 模型和开放模型的预配吞吐量提供的功能：

| 能力 | Google 模型 | 开放模型（预览版） |
| --- | --- | --- |
| 通过 Google Cloud 控制台订购 | 是 | 是 |
| 支持全球端点 | 请参阅[全球端点模型支持](../../index.md#global-endpoint)。 | 请参阅[全球端点模型支持](../../index.md#global-endpoint)。 |
| 支持[监督式微调模型](../../index.md#supervised-fine-tuned-model-support) | 是 | 否 |
| 支持 [API 密钥使用](use-provisioned-throughput.md#api-key) | 是 | 否 |
| 与[隐式上下文缓存](measure-provisioned-throughput.md#context_caching)集成 | 是 | 不适用 |
| 与显式上下文缓存集成 | 是 | 不适用 |
| 机器学习处理 | 仅在特定区域提供。如需了解详情，请参阅[单可用区预配吞吐量](szpt.md)。 | 不适用 |
| 可用的订单条款 | 1 周、1 个月、3 个月和 1 年 | 1 周、1 个月、3 个月和 1 年 |
| 通过控制台[更改顺序](purchase-provisioned-throughput.md#change-order) | 是 | 否 |
| [订单状态](purchase-provisioned-throughput.md#check-order-status) | 待审核、已批准、已拒绝、有效、已取消、已终止、已过期 | 待审核、已批准、已拒绝、有效、已过期 |
| 默认情况下，超额用量会[溢出](use-provisioned-throughput.md#default)到随用随付模式 | 是 | 是 |
| [API 标头控制](use-provisioned-throughput.md#use-rest-api)：使用“dedicated”仅使用预配吞吐量，或使用“shared”仅使用随用随付 | 是 | 是 |
| [Monitoring](use-provisioned-throughput.md#monitor_provisioned_throughput)：[指标](use-provisioned-throughput.md#metrics)、[信息中心](use-provisioned-throughput.md#dashboards)和[提醒](use-provisioned-throughput.md#alerts) | 是 | 是 |

## 全球端点模型支持

预配吞吐量支持 Google 模型和开放模型的[全球端点](../../resources/locations.md#global-endpoint)。

超出预配吞吐量配额的流量默认使用全球端点。

如需为模型的全球端点分配预配吞吐量，请在[下达预配吞吐量订单](purchase-provisioned-throughput.md#place-an-order)时选择 `global` 作为区域。

### 支持全球端点的 Google 模型

下表列出了预配吞吐量支持全球端点的 Google 模型：

| 模型 | 支持的最新模型版本 |
| --- | --- |
| [Gemini 4 Neon](../gemini/4-neon.md) | `gemini-4-neon` |
| [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) | `gemini-4-neon-cyber-permissive` |
| [Gemini 4 Hydrogen](../gemini/4-hydrogen.md) | `gemini-4-hydrogen` |
| [Gemini 4 Carbon](../gemini/4-carbon.md) | `gemini-4-carbon` |
| [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber) | `gemini-4-carbon-cyber-permissive` |
| [Gemini 4 Argon](../gemini/4-argon.md) | `gemini-4-argon` |
| [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber) | `gemini-4-argon-cyber-permissive` |
| [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md) | `gemini-3.8-flash-cyber` |
| [Gemini 3.8 Flash](../gemini/3-8-flash.md) | `gemini-3.8-flash` |
| [Gemini Omni 1.2 Flash](../gemini/omni-1-2-flash.md) | `gemini-omni-1.2-flash` |
| [Gemini Omni 1.1 Flash](../gemini/omni-1-1-flash.md) 预览版 | `gemini-omni-1.1-flash-preview` |
| [Gemini 3.7 Flash](../gemini/3-7-flash.md) | `gemini-3.7-flash` |
| [Gemini 3.6 Flash](../gemini/3-6-flash.md) | `gemini-3.6-flash` |
| [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md) | `gemini-3.5-flash-lite` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md) | `gemini-3.1-flash-lite-image` |
| [Gemini 3 Pro Image](../gemini/3-pro-image.md) | `gemini-3-pro-image` |
| [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md) | `gemini-nano-banana-2.1` |
| [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md) | `gemini-3.1-flash-image` |
| [Gemini 3.5 Flash](../gemini/3-5-flash.md) | `gemini-3.5-flash` |
| [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md) | `gemini-3.1-flash-lite` |
| [Gemini 3.1 Pro](../gemini/3-1-pro.md) 预览版 | `gemini-3.1-pro-preview` |
| [Gemini 3 Flash](../gemini/3-flash.md) 预览版 | `gemini-3-flash-preview` |
| [Gemini 2.5 Pro](../gemini/2-5-pro.md) | `gemini-2.5-pro` |
| [Gemini 2.5 Flash 图片](../gemini/2-5-flash-image.md) | `gemini-2.5-flash-image` |
| [Gemini 2.5 Flash](../gemini/2-5-flash.md) | `gemini-2.5-flash` |
| [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md) | `gemini-2.5-flash-lite` |

### 支持全球端点的开放模型

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

下表列出了预配吞吐量支持全球端点的开放模型：

| **模型** | **支持的最新模型版本** |
| --- | --- |
| OpenAI gpt-oss 120B | `gpt-oss-120b-maas` |

## 监督式微调模型支持

您为 Google 基础模型购买的预配吞吐量也涵盖该模型的监督式微调版本，这些版本会共享基础模型的配额。这适用于[支持监督式微调](../tuning/supervised-tuning/use.md#expandable-1)的 Google 模型：

- 预配吞吐量可应用于基本模型以及这些基本模型的监督式微调版本。
- 监督式微调模型端点及其对应的基础模型会计入同一预配吞吐量配额。例如，为特定项目的 `gemini-3.1-flash-lite` 购买的预配吞吐量会优先处理使用该项目中创建的监督式微调版本的 `gemini-3.1-flash-lite` 发出的请求。[使用适当的标头](use-provisioned-throughput.md#use-rest-api)来控制流量行为。

微调模型推理的消耗率可能高于基础模型推理。如果模型有[微调推理附加费](https://cloud.google.com/model-garden/pricing?hl=zh-cn#model-tuning)，则消耗率会包含与该附加费成正比的附加费。例如，如果微调推理的费用比基础模型推理高 50%，则微调推理的消耗率会高 50%：1 个输入文本 token 会消耗基础模型的 1 个 token，以及微调模型的 1.5 个 token。

## 后续步骤

- [计算预配吞吐量要求](measure-provisioned-throughput.md)。
