---
title: "Gemini 3.5 Transcribe"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe?hl=zh-cn
---

Gemini 3.5 Transcribe 是 Google 的多语言语音转文字模型，可通过 Agent Platform 使用。依托 Gemini 的音频理解能力，它能提供低延迟、高准确度的转写服务，并支持基于话语的语言检测、说话人区分、字词级时间戳、[智能转写](../../index.md#transcription-modes)以及自定义词汇语音纠偏。

Gemini 3.5 Transcribe 是主要的音频转写工具，可弥合深度推理多模态模型与高度优化的语音转文字工作流之间的差距。

如需开始使用，请查看 [Gemini 3.5 Transcribe 简介笔记本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_5_transcribe.ipynb)。

它支持两种主要操作方法：

- **流式（实时）转写**：使用 `gemini-3.5-transcribe-live` 模型流式传输音频并实时接收转写结果。
- **同步转写**：使用 `gemini-3.5-transcribe` 模型在单个请求中转写完整的预录音频文件。

## 功能支持和限制

Gemini 3.5 Transcribe 的两个端点支持以下功能：

| 功能 | 直播 (`gemini-3.5-transcribe-live`) | 音频文件处理 (`gemini-3.5-transcribe`) | 发布阶段 | 备注/限制 |
| --- | --- | --- | --- | --- |
| **语言自动检测** | 支持（85 种以上的语言） | 支持（85 种以上的语言） | 支持 | 包括会话中途混用代码。 |
| **话语级时间戳** | 支持 | 不支持 | 支持 |  |
| **字词级时间戳** | 不支持 | 支持 | 实验性 | 降低转写准确率。 |
| **自定义词汇偏向** | 支持（最多 1,000 个字词） | 支持（最多 1,000 个字词） | 支持 | 客户通常会在使用最多 100 个字词时获得最佳效果。 |
| **智能听写和格式设置** | 支持（通过手动端点设置） | 支持 | 实验性 | 包括填充词移除和意图感知字母数字格式设置。对于直播，请与[手动端点](../../index.md#smart-live-manual-endpointing)搭配使用。 |
| **端点检测敏感度级别** | 支持 | 不支持 | 支持 | 控制自动语音活动检测 (VAD) 的[语音开始和语音结束灵敏度](../../index.md#sensitivity_levels)。 |
| **讲话人区分** | 不支持 | 支持（最多 8 个音箱） | 实验性 | 3 位及以上演讲者的归因功能尚处于实验阶段。 |
| **音频时长上限** | 最多 10 分钟 | 最长 15 分钟 | 支持 | 启用说话人标识或时间戳等功能后，文件处理时间上限为 15 分钟。 |
| **语音编辑 (`source_text`)** | 支持（使用 `SMART` 模式和手动端点设置） | 支持（使用 `SMART` 模式） | 实验性 | 当 `mode="SMART"` 时，默认处于启用状态。最多可接受 64 KB 的现有`source_text`，以便使用语音指令进行编辑、重写或重新设置格式。与字词级时间戳和讲话人区分功能不兼容。 |

## 转写模式

Gemini 3.5 Transcribe 通过 `AudioTranscriptionConfig` 中的 `mode` 参数支持两种转写模式：

- **`VERBATIM`（默认）**：返回逐字逐句的精确转写内容，保留原始填充词（“嗯”“啊”“就像”“你知道”）、重复、停顿和口误。
- **`SMART`（智能转写）**：通过应用智能后处理功能，优化转写内容以方便阅读：

  - **流畅度优化**：去除对话中的填充词、口吃和误启动。
  - **内嵌自我更正**：直接解决口头更正（例如，*“我们周二见，不，周三下午两点见”*会变成*“我们周三下午 2:00 见”*）。
  - **自动结构化格式设置**：自动将语音内容整理成段落、编号列表、项目符号、格式化日期、货币和数字。
  - **语法修正**：应用自然的标点符号、句子大小写和语流。

| 语音音频 | `VERBATIM` 输出 | `SMART`（智能转写）输出 |
| --- | --- | --- |
| “嗯，对于这次会议，我认为我们应该，呃，邀请 Alice，不，等等，Bob 和 Carol。” | “嗯，对于这次会议，我认为我们应该邀请 Alice，不，是 Bob 和 Carol。” | “对于这次会议，我认为我们应该邀请 Bob 和 Carol。” |
| “第一项：审核预算；第二项：确定时间表；第三项：发送总结” | “第一项：审核预算；第二项：确定时间表；第三项：发送总结” | “1. 查看预算 2. 确定时间轴 3. 发送总结” |

> **注意**：智能转写 (`SMART`) 与 `word_timestamp` 和 `diarization` 不兼容。如果您需要字词级时间戳或讲话人区分，请使用 `VERBATIM` 模式。

## 直播转写

`BidiGenerateContent (Live) API` 会保持打开状态，以便您向模型流式传输小块音频，并逐步接收转写结果。此功能用于近乎实时地为麦克风输入内容添加字幕或进行转写。

如需在不编写任何代码的情况下试用流式转写，请在 Agent Studio 的 Gemini Live API 页面上打开 `gemini-3.5-transcribe-live`，然后录制或上传音频，并观看转写内容流式返回。

[在 Agent Studio 中试用 Gemini 3.5 Transcribe](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.5-transcribe-live&hl=zh-cn)

如需转写流式音频，请构建 `LiveConnectConfig`，并将 `response_modalities` 设置为 `["TEXT"]`，同时配置 `input_audio_transcription`。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["it-IT", "en-US"],
    ),
)

async def streaming_main(audio_file, config):
    # Connect to the Live API session
    async with client.aio.live.connect(model="gemini-3.5-transcribe-live", config=config) as session:
        # In a complete implementation, you would chunk the audio and send via:
        # await session.send_realtime_input(audio=types.Blob(data=data, mime_type="audio/pcm;rate=16000"))
        # await session.send_realtime_input(audio_stream_end=True)

        async for message in session.receive():
            if message.server_content:
                server_content = message.server_content

                # Track the active interim segment
                interim = server_content.interim_input_transcription
                if interim and interim.text:
                    print(f"Interim: {interim.text}")

                # Save final transcript and clear the interim
                final = server_content.input_transcription
                if final and final.text:
                    print(f"Final: {final.text}")
```

> **注意：**建立 Gemini Live API 连接时，客户端必须先等待接收来自服务器的 `setup_complete` 消息，然后才能流式传输音频数据。在收到 `setup_complete` 之前发送音频请求可能会导致会话意外取消，并可能导致转写内容为空，尤其是在音频片段较短的情况下。

### 调整端点检测灵敏度

借助 Agent Platform，您可以使用 `gemini-3.5-transcribe-live` 控制流式应用和实时应用的延迟时间与准确率之间的权衡。默认情况下，识别模型会使用自动语音活动检测 (VAD)，并在检测到语音后等待短暂的静音，然后再提交最终的 `input_transcription` 片段。这有助于确保用户已说完一个完整的句子或短语，从而最大限度地提高准确性，但最终回答会有轻微延迟。

您可以调整 `AutomaticActivityDetection` 中的 `start_of_speech_sensitivity`、`end_of_speech_sensitivity`、`prefix_padding_ms` 和 `silence_duration_ms`，以便对时间敏感的应用（例如语音指令或语音机器人）更快地检测语音开始、滤除背景噪声或完成转写。（如果您需要客户端控制的轮次边界，而不是自动 VAD，请使用[手动端点检测](../../index.md#smart-live-manual-endpointing)。）灵敏度级别仅适用于使用自动 VAD 时的直播转写 (`gemini-3.5-transcribe-live`)，不支持同步音频文件处理 (`gemini-3.5-transcribe`)。

> **注意**：如果用户在说话时短暂暂停，提高语音结束敏感度或降低 `silence_duration_ms` 以最大限度地减少延迟时间可能会导致系统“打断”用户并提前提交转写内容。

### 敏感度级别

在 `RealtimeInputConfig` 中使用自动 VAD 时，您可以根据用例在 `AutomaticActivityDetection` 中配置以下参数：

- **开始语音识别的灵敏度 (`start_of_speech_sensitivity`)**：控制模型检测语音开始的灵敏度。

  - `START_SENSITIVITY_UNSPECIFIED`：使用默认的语音开始灵敏度。
  - `START_SENSITIVITY_HIGH`：更频繁地检测语音的开始。
    经过优化，可尽快捕获轻声说话或简短话语（例如单字指令）。在嘈杂的环境中，此设置可能会增加误触发。
  - `START_SENSITIVITY_LOW`：检测语音开始的频率会降低。
    针对嘈杂环境进行了优化，可减少背景声音造成的误触发。

- **结束语音识别的灵敏度 (`end_of_speech_sensitivity`)**：控制模型结束检测到的语音并提交最终转写内容的速度。

  - `END_SENSITIVITY_UNSPECIFIED`：使用默认的语音结束敏感度。
  - `END_SENSITIVITY_HIGH`：更频繁地结束检测到的语音。针对简短话语（例如单句或“提醒我明天给牙医打电话”等指令）进行了优化。此设置可缩短语音停止后的等待时间，在保持合理的句子级准确率的同时，提供更快的响应。
  - `END_SENSITIVITY_LOW`：结束检测到的语音的频率较低。针对长篇听写和在短语之间停顿时间较长的说话者进行了优化，有助于防止过早切断话语，但延迟时间较长。

- **前缀填充 (`prefix_padding_ms`)**：在模型提交语音开始之前检测到的所需语音时长（以毫秒为单位）。较低的值可以更快地捕获简短的话语，而较高的值有助于滤除短暂的噪声尖峰（例如咔哒声或爆音）。
- **静音时长 (`silence_duration_ms`)**：模型提交语音结束之前所需的持续静音时长（以毫秒为单位）。值越低，在语音停止后完成转写内容的速度越快；值越高，则允许在句子中间出现更长的自然停顿，而不会拆分语音。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            start_of_speech_sensitivity=types.StartSensitivity.START_SENSITIVITY_LOW,
            end_of_speech_sensitivity=types.EndSensitivity.END_SENSITIVITY_HIGH,
            prefix_padding_ms=200,
            silence_duration_ms=500,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["en-US"],
    ),
)

async def streaming_with_sensitivity(audio_file, config):
    # Connect to the Live API session
    async with client.aio.live.connect(
        model="gemini-3.5-transcribe-live", config=config
    ) as session:
        # In a complete implementation, you would chunk the audio and send via:
        # await session.send_realtime_input(
        #     audio=types.Blob(data=data, mime_type="audio/pcm;rate=16000")
        # )
        # await session.send_realtime_input(audio_stream_end=True)

        async for message in session.receive():
            if message.server_content:
                server_content = message.server_content

                # Track the active interim segment
                interim = server_content.interim_input_transcription
                if interim and interim.text:
                    print(f"Interim: {interim.text}")

                # Save final transcript and clear the interim
                final = server_content.input_transcription
                if final and final.text:
                    print(f"Final: {final.text}")
```

### 使用 `SMART` 模式和手动端点检测进行实时转写

将 `SMART` 模式与直播转写 (`gemini-3.5-transcribe-live`) 搭配使用时，您应使用**手动端点检测**（手动语音活动检测），而不是自动 VAD。由于 `SMART` 模式会应用话语级后处理（例如解析内嵌自我更正以及设置列表或段落的结构），因此自动 VAD 可能会在自然停顿期间过早地拆分用户的想法。

如需配置手动端点检测，请在 `RealtimeInputConfig` 中停用 `automatic_activity_detection`，并使用 `activity_start` 和 `activity_end` 明确标记用户语音轮次的开始和结束：

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
    ),
)

async with client.aio.live.connect(
    model="gemini-3.5-transcribe-live", config=config
) as session:
    # Signal start of speech turn
    await session.send_realtime_input(activity_start=types.ActivityStart())

    # Stream audio chunks...
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )

    # Signal end of speech turn so SMART mode can process the complete utterance
    await session.send_realtime_input(activity_end=types.ActivityEnd())
```

### 实时语音编辑

将 `gemini-3.5-transcribe-live` 与 `mode="SMART"` 和手动端点检测 (`automatic_activity_detection.disabled=True`) 搭配使用时，语音编辑功能会在会话中的每个轮次中处于启用状态：

- **从空白开始**：从 `LiveConnectConfig` 字段中省略 `source_text`，以便从空白状态开始听写。后续的语音更正或格式设置指令会自动修改累积的会话转写内容。
- **种子启动**：在会话设置期间，通过 `input_audio_transcription` 传递初始 `source_text`（最多 64 KB），以便第一个语音轮次立即修改预先存在的文本。
- **有状态进展**：与同步请求不同，Live 会话会保留最新完成的 `input_transcription` 作为下一轮对话的活跃文本上下文，您无需在各轮对话之间重新发送 `source_text`。如果用户在语音轮次之间使用键盘手动修改文本缓冲区，请关闭当前会话，并打开一个新会话，其中包含 `source_text` 中更新后的缓冲区。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
        source_text="Draft agenda: 1. Q3 metrics 2. Hiring plan",
    ),
)

async def live_voice_edit(audio_bytes: bytes):
    async with client.aio.live.connect(
        model="gemini-3.5-transcribe-live",
        config=config,
    ) as session:
        # Signal start of spoken edit command
        await session.send_realtime_input(activity_start=types.ActivityStart())

        # Stream 16kHz mono PCM audio chunks
        await session.send_realtime_input(
            audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
        )

        # Signal end of utterance so SMART mode finalizes the edited text
        await session.send_realtime_input(activity_end=types.ActivityEnd())

        async for message in session.receive():
            if message.server_content and message.server_content.input_transcription:
                # Contains the full updated text after applying the voice edit
                print(f"Updated text: {message.server_content.input_transcription.text}")
```

## 同步转写

您可以使用标准 `generate_content` 方法来转写已录制的完整音频文件。通过在 `GenerateContentConfig` 内构建 `AudioTranscriptionConfig` 来配置参数。

### 字词级时间戳

设置 `word_timestamp=True` 会返回字词级时间。响应的 `audio_transcription.words` 列表包含每个识别出的字词及其 `start_offset` 和 `end_offset`。

```python
from google import genai
from google.genai import types

# Initialize the client
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

with open("input.wav", "rb") as f:
    audio_bytes = f.read()

response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            word_timestamp=True,
        ),
    ),
)

parts = getattr(response, "parts", []) or []
if parts and (audio_tx := getattr(parts[0], "audio_transcription", None)):
    for w in getattr(audio_tx, "words", []) or []:
        print(f"[{w.start_offset} - {w.end_offset}] {w.word}")

if text := "".join(p.text for p in parts if getattr(p, "text", None)):
    print(f"**{text}**")
```

### 讲话人区分和自定义词汇

设置 `diarization=True` 会要求模型识别并标记各个说话人。您还可以提供一个 `custom_vocabulary` 字段，其中包含一系列短语，这些短语会使 `Gemini 3.5 Transcribe` 偏向于识别特定字词。如果还使用 `language_codes` 指定了语言，模型通常会更可靠地遵循自定义词汇表指令。

```python
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/coffee_order.wav",
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            diarization=True,
            language_codes=["en-US"],
            custom_vocabulary=["oatmilk", "oz"],
        ),
    ),
)

parts = getattr(response, "parts", []) or []
for p in parts:
    audio_tx = getattr(p, "audio_transcription", None)
    speaker = getattr(audio_tx, "speaker_label", "UNKNOWN") if audio_tx else "UNKNOWN"
    text = getattr(p, "text", "") or (getattr(audio_tx, "text", "") if audio_tx else "")

    if text:
        print(f"**{speaker}**: {text}")
```

### 使用 `SMART` 模式进行同步转写

```python
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            mode="SMART",
        ),
    ),
)
```

### 同步语音编辑

只要设置了 `mode="SMART"`，语音编辑功能就会默认启用。除了在实时听写过程中清理口语不流畅和内联自我纠正之外，您还可以通过 `source_text` 传递现有文本（最多 64 KB），以便模型直接对该草稿应用口语编辑、重写或格式设置指令。

`gemini-3.5-transcribe` 不会返回差异，而是在 `response.text` 中返回完整的更新后文本。由于 `generate_content` 请求是无状态的，因此在实现多轮语音编辑时，请在下一次请求中将上一轮的输出作为 `source_text` 传回：

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

current_text = "The project sync is scheduled for Tuesday at 2 PM in Room 4B."

with open("edit_instruction.wav", "rb") as f:
    audio_bytes = f.read()

# Example spoken audio: "Change Tuesday to Wednesday and make it sound more formal."
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            mode="SMART",
            source_text=current_text,
        ),
    ),
)

updated_text = response.text
print(updated_text)
```

## 语言支持

Gemini 3.5 Transcribe 支持以下语言和 BCP-47 语言代码：

| 语言 | BCP-47 代码 | 就绪 | 语言 | BCP-47 代码 | 就绪 |
| --- | --- | --- | --- | --- | --- |
| 南非荷兰语 | `af-ZA` | 实验性 | 日语 | `ja-JP` | 支持 |
| 阿姆哈拉语 | `am-ET` | 实验性 | 爪哇语 | `jv-ID` | 实验性 |
| 阿拉伯语（埃及） | `ar-EG` | 实验性 | 卡布佛得鲁语 | `kea-CV` | 实验性 |
| 亚美尼亚语 | `hy-AM` | 实验性 | 卡纳达语 | `kn-IN` | 实验性 |
| 阿萨姆语 | `as-IN` | 实验性 | 哈萨克语 | `kk-KZ` | 实验性 |
| 阿塞拜疆语 | `az-AZ` | 实验性 | 韩语 | `ko-KR` | 支持 |
| 白俄罗斯语 | `be-BY` | 实验性 | 吉尔吉斯语 | `ky-KG` | 实验性 |
| 孟加拉语（孟加拉） | `bn-BD` | 实验性 | 拉脱维亚语 | `lv-LV` | 实验性 |
| 孟加拉语（印度） | `bn-IN` | 实验性 | 林加拉语 | `ln-CD` | 实验性 |
| 波斯尼亚语 | `bs-BA` | 实验性 | 立陶宛语 | `lt-LT` | 实验性 |
| 保加利亚语 | `bg-BG` | 实验性 | 马其顿语 | `mk-MK` | 实验性 |
| 保加利亚语（阿罗马尼亚语） | `rup-BG` | 实验性 | 马来人 | `ms-MY` | 实验性 |
| 缅甸语 | `my-MM` | 实验性 | 马拉雅拉姆语 | `ml-IN` | 实验性 |
| 粤语（繁体） | `yue-Hant-HK` | 实验性 | 马耳他语 | `mt-MT` | 实验性 |
| 加泰罗尼亚语 | `ca-ES` | 支持 | 普通话（简体） | `cmn-Hans-CN` | 支持 |
| 宿务语 | `ceb` | 实验性 | 马拉地语 | `mr-IN` | 实验性 |
| 中部高棉语 | `km-KH` | 实验性 | 蒙古语 | `mn-MN` | 实验性 |
| 克罗地亚语 | `hr-HR` | 支持 | 尼泊尔语 | `ne-NP` | 实验性 |
| 捷克语 | `cs-CZ` | 实验性 | 挪威语 | `nb-NO` | 实验性 |
| 丹麦语 | `da-DK` | 支持 | 奥里亚语 | `or-IN` | 实验性 |
| 荷兰语 | `nl-NL` | 支持 | 波兰语 | `pl-PL` | 支持 |
| 英语（澳大利亚） | `en-AU` | 支持 | 葡萄牙语（巴西） | `pt-BR` | 支持 |
| 英语（英国） | `en-GB` | 支持 | 葡萄牙语（葡萄牙） | `pt-PT` | 支持 |
| 英语（印度） | `en-IN` | 支持 | 旁遮普语 | `pa-IN` | 实验性 |
| 英语（美国） | `en-US` | 支持 | 旁遮普语（果鲁穆奇文） | `pa-Guru-IN` | 实验性 |
| 爱沙尼亚语 | `et-EE` | 实验性 | 罗马尼亚语 | `ro-RO` | 支持 |
| 波斯语 | `fa-IR` | 实验性 | 俄语 | `ru-RU` | 支持 |
| 菲律宾语 | `fil-PH` | 实验性 | 塞尔维亚语 | `sr-RS` | 实验性 |
| 芬兰语 | `fi-FI` | 支持 | 信德语（阿拉伯字母） | `sd-Arab-IN` | 实验性 |
| 法语 | `fr-FR` | 支持 | 斯洛伐克语 | `sk-SK` | 实验性 |
| 法语（加拿大） | `fr-CA` | 支持 | 斯洛维尼亚语 | `sl-SI` | 实验性 |
| 加利西亚语 | `gl-ES` | 实验性 | 西班牙语（拉丁美洲） | `es-419` | 实验性 |
| 格鲁吉亚语 | `ka-GE` | 实验性 | 西班牙语（西班牙） | `es-ES` | 支持 |
| 德语 | `de-DE` | 支持 | 西班牙语（美国） | `es-US` | 支持 |
| 希腊语 | `el-GR` | 支持 | 斯瓦希里语（肯尼亚） | `sw-KE` | 实验性 |
| 古吉拉特语 | `gu-IN` | 实验性 | 瑞典语 | `sv-SE` | 支持 |
| 豪萨语 | `ha-NG` | 实验性 | 塔吉克语 | `tg-TJ` | 实验性 |
| 希伯来语 | `he-IL` | 实验性 | 泰卢固语 | `te-IN` | 实验性 |
| 印地语 | `hi-IN` | 支持 | 泰语 | `th-TH` | 实验性 |
| 匈牙利语 | `hu-HU` | 实验性 | 土耳其语 | `tr-TR` | 支持 |
| 冰岛语 | `is-IS` | 实验性 | 乌克兰语 | `uk-UA` | 支持 |
| 印度尼西亚语 | `id-ID` | 实验性 | 乌兹别克语 | `uz-UZ` | 实验性 |
| 意大利语 | `it-IT` | 支持 | 越南语 | `vi-VN` | 支持 |

## 区域级可用性

Gemini 3.5 Transcribe 适用于以下 Google Cloud 位置：

| 端点 | Google Cloud 位置 | 发布就绪情况 |
| --- | --- | --- |
| `gemini-3.5-transcribe` | `global` | 支持 |
| `gemini-3.5-transcribe` | `us` | 支持 |
| `gemini-3.5-transcribe` | `eu` | 支持 |
| `gemini-3.5-transcribe-live` | `global` | 支持 |
| `gemini-3.5-transcribe-live` | `us` | 支持 |
| `gemini-3.5-transcribe-live` | `eu` | 支持 |

## 最佳做法

- **提供清晰的音频**：确保录音中的语音清晰可辨，并避免严重削波。
- **在已知的情况下提供语言提示**：如果您提前知道音频语言，请指定 `language_codes`，以尽可能提高准确率。
- **目标自定义词汇表**：在 `custom_vocabulary` 中仅包含独特的领域术语、品牌名称或专有名词，而不是常见的日常用语。
- **在实时转写中使用手动端点检测和 `SMART` 模式**：停用自动 VAD (`automatic_activity_detection`)，并显式发送 `activity_start` 和 `activity_end` 信号，以便模型可以对完整话语应用流畅度优化、自我更正和格式设置。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.5-transcribe-live&hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live']` |  |
| --- | --- | --- |
| 模态 | description 文本 仅输出 hide_image 图片 不支持 mic 音频 仅输入 videocam_off 视频 不支持 |  |
| 功能 | - [思考](../thinking.md) 不支持 - [系统指令](../prompts/system-instruction-introduction.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) 不支持 - [代码执行](../tools/code-execution.md) 不支持 - [函数调用](../tools/function-calling.md) 不支持 - [网址上下文](../url-context.md) 不支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 支持 - [Count Tokens API](../capabilities/get-token-count.md) 不支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 不支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` - 多区域：`us`、`eu` |
| **[机器学习处理](../../resources/data-residency.md)** | - 美国：`Multi-region` - 欧洲：`Multi-region` |  |
| 版本 | - `gemini-3.5-transcribe-preview` - `gemini-3.5-transcribe` - `gemini-3.5-transcribe-live-preview` - `gemini-3.5-transcribe-live` |  |
| 安全控制 | **在线预测** | - 数据驻留 - CMEK - VPC-SC - AXT |
| 如需了解详情，请参阅[安全控制](../security-controls.md)。 |  |  |
