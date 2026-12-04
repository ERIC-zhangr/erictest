---
title: "Gemini 3.5 实时翻译"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate?hl=zh-cn
---

Gemini 3.5 实时翻译支持使用 `gemini-3.5-live-translate-preview` 模型在 70 多种语言之间实现低延迟的实时语音翻译，该模型可通过 Gemini Enterprise Agent Platform 获取。通过为 Gemini Live API 配置翻译设置，您可以输入一种语言的音频流，并接收另一种语言的翻译音频输出，从而实现无缝的实时语音到语音翻译。

如需开始使用，请查看 [Gemini 3.5 实时翻译入门笔记本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_5_live_translate.ipynb)

## 直播翻译

`BidiGenerateContent` (Live) API 维护着一个持久的双向 WebSocket 连接。您将原始音频块流式传输到会话，并实时接收翻译后的音频块和可选转写内容。

```python
import asyncio
from google import genai
from google.genai import types

# Initialize the client
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

model = "gemini-3.5-live-translate-preview"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

async def streaming_translation(audio_stream_generator):
    async with client.aio.live.connect(model=model, config=config) as session:
        # In a complete implementation, stream audio chunks concurrently:
        # async for chunk in audio_stream_generator:
        #     await session.send_realtime_input(
        #         audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
        #     )

        async for response in session.receive():
            if response.server_content:
                server_content = response.server_content

                if server_content.input_transcription:
                    print(f"Input transcript: {server_content.input_transcription.text}")

                if server_content.output_transcription:
                    print(f"Output transcript: {server_content.output_transcription.text}")

                if server_content.model_turn:
                    for part in server_content.model_turn.parts:
                        if part.inline_data:
                            translated_audio_chunk = part.inline_data.data
                            # Process or stream translated audio (24kHz PCM)
                            print(f"Received translated audio: {len(translated_audio_chunk)} bytes")
```

## 音频规范

以原始、小端序、16 位线性 PCM 格式流式传输音频：

- 输入格式：16kHz 的 16 位线性 PCM（单声道，小端序）。
- 输出格式：16 位线性 PCM，采样率 24kHz（单声道，小端序）。
- 流式传输分块大小：建议使用时长为 100 毫秒的分块，以便在吞吐量和延迟时间之间实现最佳平衡。

```python
# Streaming an audio chunk to an active session
await session.send_realtime_input(
    audio=types.Blob(
        data=pcm_bytes,
        mime_type="audio/pcm;rate=16000",
    )
)
```

## 配置

实时翻译是通过将 `TranslationConfig` 附加到 `LiveConnectConfig` 来配置的。

### 配置参数

- **`target_language_code`***（字符串）*：所需输出语言的 [BCP-47 语言代码](../../index.md#supported-languages)（例如 `"pl"`、`"es"`、`"ja"`）。默认值为 `"en"`。
- **`echo_target_language`** *（布尔值）*：控制当语音输入已是目标语言时的行为：

  - `True`：模型在输出流中重现并回显输入语音。
  - `False`：当输入内容与目标语言一致时，模型会保持静默。默认值为 `False`。

- **`input_audio_transcription`** *(AudioTranscriptionConfig)*：可选。为传入的源音频启用同步文字转写。
- **`output_audio_transcription`** *(AudioTranscriptionConfig)*：可选。为输出的翻译后音频启用同步文本转写。

### 系统指令

您可以在初次会话设置期间使用 `system_instruction` 字段（在原始 WebSocket 设置消息中为 `systemInstruction`），以指导模型如何翻译语音。使用系统指令指定：

- **领域词汇和术语表**：定义专业术语、首字母缩写词或专有名词应如何翻译或保留不翻译。
- **正式程度和语域**：指定目标语气、代词形式或受众群体设置（例如，在演示文稿中使用正式的单数或复数称谓）。
- **说话者和称呼对象背景信息**：提供有关场景和参与者的背景信息，以便模型准确保留直接称呼。

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    system_instruction=(
        "You are translating a live conference presentation into Spanish. "
        "Use formal Spanish (usted/ustedes). Always translate 'deployment pipeline' "
        "as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
    ),
    translation_config=types.TranslationConfig(
        target_language_code="es",
    ),
)
```

## 限制

- **输入模态**：仅支持音频输入进行翻译。不支持文本输入。
- **系统指令**：系统指令只能在初始 `setup` 消息中设置。不支持在会话中途更新系统指令（包括通过 `clientContent` 或 `realtimeInput` 文本消息更新）；如需更改指令，请启动新会话。仅支持指导翻译行为并与 `target_language_code` 匹配的指令，不支持与 `target_language_code` 冲突、更改输出格式或请求非翻译任务的指令，这些指令可能会被忽略或降低翻译输出质量。
- **语音复刻**：语音复刻可能不一致。在长时间停顿后，声音可能会发生变化；在对话开始时，可能会根据说话方式分配错误的性别；在多人快速对话期间，可能会卡在一种声音上。

> **注意：****开发者责任**：开发者有责任在必要时征得所有相关方的同意，并且不得以违反适用法律、法规或第三方权利的方式使用该 API。

- **语言检测**：语言检测功能难以应对浓重的口音、相似的语言（例如西班牙语和葡萄牙语）或快速的语言切换。

  - **注意**：这只会影响输入的转写内容；语言代码和最终翻译仍保持准确。

- **背景音频**：模型旨在滤除噪音和音乐，以生成清晰的语音，但可能无法忽略所有背景音频。
- **回显目标语言**：当 `echo_target_language` 设置为 `True` (`echoTargetLanguage: true`) 时，如果输入音频已采用目标语言，背景噪音或音乐可能会在翻译后的音频中引入伪影。

## 语言支持

Gemini 3.5 实时翻译支持以下语言和 BCP-47 语言代码：

| 语言 | BCP-47 代码 | 语言 | BCP-47 代码 |
| --- | --- | --- | --- |
| 南非荷兰语 | `af` | 哈萨克语 | `kk` |
| Akan | `ak` | 高棉语 | `km` |
| 阿尔巴尼亚语 | `sq` | 卢旺达语 | `rw` |
| 阿姆哈拉语 | `am` | 韩语 | `ko` |
| 阿拉伯语 | `ar` | 老挝语 | `lo` |
| 亚美尼亚语 | `hy` | 拉脱维亚语 | `lv` |
| 阿塞拜疆语 | `az` | 立陶宛语 | `lt` |
| 巴斯克语 | `eu` | 马其顿语 | `mk` |
| 白俄罗斯语 | `be` | 马来人 | `ms` |
| 孟加拉语 | `bn` | 马拉雅拉姆语 | `ml` |
| 保加利亚语 | `bg` | 马拉地语 | `mr` |
| 缅甸语（缅甸） | `my` | 蒙古语 | `mn` |
| 加泰罗尼亚语 | `ca` | 尼泊尔语 | `ne` |
| 中文（简体） | `zh-Hans` | 挪威语 | `no`，`nb` |
| 中文（繁体） | `zh-Hant` | 波斯语 | `fa` |
| 克罗地亚语 | `hr` | 波兰语 | `pl` |
| 捷克语 | `cs` | 葡萄牙语（巴西） | `pt-BR` |
| 丹麦语 | `da` | 葡萄牙语（葡萄牙） | `pt-PT` |
| 荷兰语 | `nl` | 旁遮普语 | `pa` |
| 英语 | `en` | 罗马尼亚语 | `ro` |
| 爱沙尼亚语 | `et` | 俄语 | `ru` |
| 菲律宾语 | `fil` | 塞尔维亚语 | `sr` |
| 芬兰语 | `fi` | 信德语 | `sd` |
| 法语 | `fr` | 僧伽罗文 | `si` |
| 加利西亚语 | `gl` | 斯洛伐克语 | `sk` |
| 格鲁吉亚语 | `ka` | 斯洛维尼亚语 | `sl` |
| 德语 | `de` | 西班牙语 | `es` |
| 希腊语 | `el` | 巽他语 | `su` |
| 古吉拉特语 | `gu` | 斯瓦希里语 | `sw` |
| 豪萨语 | `ha` | 瑞典语 | `sv` |
| 希伯来语 | `he` | 泰米尔语 | `ta` |
| 印地语 | `hi` | 泰卢固语 | `te` |
| 匈牙利语 | `hu` | 泰语 | `th` |
| 冰岛语 | `is` | 土耳其语 | `tr` |
| 印度尼西亚语 | `id` | 乌克兰语 | `uk` |
| 意大利语 | `it` | 乌尔都语 | `ur` |
| 日语 | `ja` | 乌兹别克语 | `uz` |
| 爪哇语 | `jv` | 越南语 | `vi` |
| 卡纳达语 | `kn` | 祖鲁语 | `zu` |

## 人工客服 vs. 实时翻译

虽然两者都使用 Gemini Live API，但实时翻译的心智模型与对话式实时智能体互动不同：

| 人工客服 | 实时翻译 |
| --- | --- |
| **充当助理**：倾听、推理并代表您采取行动。 | **充当口译员**：充当实时翻译器流水线。 |
| **轮流互动**：依赖于停顿、意图检测和打断处理。 | **持续流处理**：在说话人讲话的同时进行即时翻译，无需等待轮次。 |
| **支持工具和代理**：原生支持函数调用、接地和一般指令。 | **仅支持翻译**：针对低延迟翻译进行了优化；支持通过系统指令指导翻译，不支持工具。 |
| **多模态输入**：支持文本、音频、视频和图片输入。 | **仅音频输入**：输入仅限于音频，以保持严格的实时延迟阈值。 |
| **精细配置**：配置生成、语音、工具和系统指令。 | **简化配置**：配置 `target_language_code`、`echo_target_language` 和可选的 `system_instruction`。 |

## 最佳做法

- 保持一致的采样：确保音频输入严格遵循 16kHz 单声道 PCM，以防止音高偏移和音频伪影。
- 处理声学环境：虽然模型会过滤中等环境噪音，但强烈的背景杂音或说话者声音重叠可能会导致翻译歧义。
- 根据具体应用场景评估回声模式：对于单向口译设置，请将 `echo_target_language=False` 设为，以便在演讲者已使用目标语言时抑制不必要的重新广播。

[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `['gemini-3.5-live-translate-preview']` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输出 hide_image 图片 不支持 mic 音频 输入和输出 videocam_off 视频 不支持 |  |
| 功能 | - [思考](../thinking.md) 不支持 - [系统指令](../prompts/system-instruction-introduction.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) 不支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 支持 - [Count Tokens API](../capabilities/get-token-count.md) 不支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 不支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| 版本 | - `gemini-3.5-live-translate-preview` |  |
