---
title: "使用 Gemini TTS 生成语音"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview?hl=zh-cn
---

> 如需了解详情，请在以下任一环境中运行“Gemini 3.8 Flash TTS”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)

Gemini 文字转语音 (TTS) 模型可将文本转换为单说话者或多说话者音频。您可以使用结构化轮次元数据 (`speech_metadata`) 和内嵌语音标记来控制音频的*风格*、*口音*、*语速*和*语气*。

本页面介绍了如何使用 Gemini Enterprise API 的 `generateContent` 和 `streamGenerateContent` 方法通过以下模型生成语音：

- [Gemini 3.8 Flash TTS](../gemini/3-8-flash-tts.md)
  (`gemini-3.8-flash-tts`)
- [Gemini 3.8 Flash-Lite TTS](../gemini/3-8-flash-lite-tts.md)
  (`gemini-3.8-flash-lite-tts`)

TTS 模型专为精确的文本朗诵而量身定制，可对风格和声音进行精细控制，例如旁白、有声读物和语音代理回答。如需通过音频输入和输出进行交互式实时对话，请改用 [Gemini Live API](../live-api.md)。

如果您使用的是早期 Gemini TTS 模型（例如 `gemini-3.1-flash-tts-preview`），请参阅[迁移指南](migration-guide.md)。

如需在不编写代码的情况下尝试单说话人语音生成，请在 Agent Studio 中打开 Gemini 3.8 Flash TTS：

[在 Agent Studio 中试用 Gemini 3.8 TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts&hl=zh-cn)

## 支持的模型

| 模型 | 一位说话者 | 多说话人 | 流式 | [语音设计](voice-design.md)（预览版） | [语音混音](voice-remixing.md)（预览版） | [语音复刻](voice-replication.md)（预览版） |
| --- | --- | --- | --- | --- | --- | --- |
| [Gemini 3.8 Flash TTS](../gemini/3-8-flash-tts.md) (`gemini-3.8-flash-tts`) |  |  |  |  |  |  |
| [Gemini 3.8 Flash-Lite TTS](../gemini/3-8-flash-lite-tts.md) (`gemini-3.8-flash-lite-tts`) |  |  |  |  |  |  |
| [Gemini 3.1 Flash TTS 预览版](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts?hl=zh-cn#gemini-3-1-flash-tts-preview) (`gemini-3.1-flash-tts-preview`) |  |  |  |  |  |  |
| [Gemini 2.5 Pro TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts?hl=zh-cn#gemini-2-5-pro-tts) (`gemini-2.5-pro-tts`) |  |  |  |  |  |  |
| [Gemini 2.5 Flash TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts?hl=zh-cn#gemini-2-5-flash-tts) (`gemini-2.5-flash-tts`) |  |  |  |  |  |  |

本页面中的示例和功能适用于 Gemini 3.8 TTS 模型。如需了解早期模型，请参阅Google Cloud Text-to-Speech 文档中的 [Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts?hl=zh-cn)。

### 何时使用哪种模型

两个 Gemini 3.8 TTS 模型采用相同的请求架构和提示格式，因此您只需更改模型 ID 即可在它们之间切换：

- **如果需要优先考虑声学保真度、细致入微的演绎和富有表现力的控制，请使用 [Gemini 3.8 Flash TTS](../gemini/3-8-flash-tts.md) (`gemini-3.8-flash-tts`)**。它适用于录音室级别的创意作品、复杂的多人对话、频繁的语音爆发标记、难发音、区域或少数民族方言，以及需要稳定语音和房间音调的长篇叙述。
- **使用 [Gemini 3.8 Flash-Lite TTS](../gemini/3-8-flash-lite-tts.md) (`gemini-3.8-flash-lite-tts`)** 处理快速、经济实惠的生产工作负载。它是 `gemini-3.1-flash-tts-preview` 的推荐替代模型，适用于大批量生产、对话式语音智能体级联、大声朗读功能、语音复刻，以及主要语言的日常单人语音。

## 准备工作

1. [设置项目并启用 Gemini Enterprise API](../start.md)。
2. 为您的开发环境[配置应用默认凭证](../start/gcp-auth.md)。
3. 如需使用 Python 示例，请安装 2.33.0 或更高版本的 [Google Gen AI SDK](../start/libraries.md)：

   ```bash
   pip install --upgrade "google-genai>=2.33.0"
   ```

### 可用位置和区域级端点

Gemini 3.8 TTS 模型在 `global` 位置以及 `us` 和 `eu` 多区域位置提供：

| 位置 | 位置参数 | 端点 |
| --- | --- | --- |
| 全球 | `global` | `https://aiplatform.googleapis.com` |
| 美国（多区域） | `us` | `https://aiplatform.us.rep.googleapis.com` |
| 欧盟（多区域） | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

如需缩短流式传输请求的第一个音频时间 (TTFA)，请使用 `us` 或 `eu` 多区域端点，而不是 `global` 端点。`global` 端点会在全球各区域之间路由请求，这可能会在第一个音频块到达之前增加网络延迟时间。

> **注意**：用户拥有的自定义语音（通过语音设计、语音混音或语音复刻创建的语音）仅在 `global` 位置可用。

如需将请求定向到多区域端点，请在 SDK 中初始化客户端时设置 `location="us"`（或 `location="eu"`），或者将请求发送到相应的多区域主机名（`https://aiplatform.us.rep.googleapis.com` 或 `https://aiplatform.eu.rep.googleapis.com`），并在 REST 网址中添加匹配的位置路径：

### Python

```python
from google import genai

# Set location to 'us' or 'eu' for multi-region routing (or 'global' for global)
client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="us",
)

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.wav
```

## 单说话者 TTS

如需将文本转换为单人语音音频，请在 `parts[].text` 中传递逐字转写内容，在 `parts[].speech_metadata` 中添加可选的轮次级样式，并在 `speechConfig.voiceConfig.voice` 中设置语音。`voice` 字段接受[预构建语音](../../index.md#prebuilt-voices)名称、[扩展语音库](../../index.md#voice-library)语音 ID 或[设计](voice-design.md)、[改换风格](voice-remixing.md)或[复制](voice-replication.md)的语音的 ID (`voice_...`)（或可选的无状态 `voicekey_...` 键）。

默认情况下，一元请求会返回完整的 WAV 文件（16 位 PCM、24 kHz、单声道），因此您可以直接将音频字节写入 `.wav` 文件。流式传输请求会返回原始 PCM 数据块。如需了解详情和其他编码，请参阅[音频输出格式](../../index.md#audio-output-formats)。

### 控制台

1. 在 Agent Studio 中打开 [Gemini 3.8 Flash TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts&hl=zh-cn) 或 [Gemini 3.8 Flash-Lite TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts&hl=zh-cn)。
2. 在设置面板中，选择预构建的**声音**、**语言**（或保留**自动检测**），以及可选的**风格**说明（例如 `cheerful and friendly`）。
3. 在提示框中输入要朗读的转写内容，然后提交以生成、播放或下载 WAV 音频。点击**获取代码**，将请求导出为 Python、JavaScript 或 curl。

> **注意：**多说话者对话、流式音频块和自定义语音（`voice_...` 和 `voicekey_...`）通过 API 或 SDK 进行配置。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.wav
```

## 单说话者流式 TTS

如需在模型仍在合成音频时接收音频，请使用 `streamGenerateContent` 方法。流式传输响应会返回无标头的原始 16 位 PCM 数据块（24 kHz，单声道），因此您可以在每个数据块到达时将其传递给播放器、套接字或其他音频流水线。在以下 Python 示例中，`emit_audio` 函数代表该目标位置。

如需缩短 TTFA，请将流式传输请求发送到 `us` 或 `eu` [多区域端点](../../index.md#regional-endpoints)，而不是 `global` 端点（除非您的请求使用自定义语音，这需要 `global`）。

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests (or 'global' for custom voices)
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
    model="gemini-3.8-flash-lite-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-lite-tts:streamGenerateContent?alt=sse" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > streamed.pcm
```

`streamed.pcm` 文件包含原始 16 位 PCM 音频，采样率 24 kHz，单声道。

## 多说话人 TTS

对于两个说话者之间的对话，请在 `speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` 中配置这两个说话者。然后，将每个轮次作为单独的 `part` 传递，将每个轮次的 `speech_metadata.speaker` 设置为某个已配置的说话者名称，并添加可选的轮次级 `style`。

多说话人请求需要正好两个说话人。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

with open("dialogue.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > dialogue.wav
```

## 多说话人流式 TTS

多说话人请求也支持流式传输。使用与[多说话者 TTS](../../index.md#multi-speaker) 相同的请求和 `streamGenerateContent` 方法，并使用 `us` 或 `eu` [多区域端点](../../index.md#regional-endpoints)以缩短 TTFA。

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:streamGenerateContent?alt=sse" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > dialogue_streamed.pcm
```

`dialogue_streamed.pcm` 文件包含原始 16 位 PCM 音频，采样率 24 kHz，单声道。

## 使用元数据和标签控制语音风格

Gemini 3.8 TTS 模型会将 `text` 字段视为逐字转录。写入文本中的指令（例如 `"Say cheerfully: Hello!"` 或 `"Speaker 1: Hello!"`）可能会被大声朗读。如需控制传送，请按范围拆分指令：

- **持续的回合级表达 (`speech_metadata.style`)**：将适用于整个回合的情感、表达风格、韵律、语速和音量放在 `speech_metadata.style` 中。例如 `"style": "whispered urgently"`、`"style": "out of breath"` 或 `"style": "warm and enthusiastic"`。
- **时间点事件（内嵌标签）**：将转写内容中的瞬间非语音声音和停顿放在尖括号内。例如，`"Wait... <short pause> did you hear that? <sigh>"` 或 `"Excuse me <cough> as I was saying..."`。

如需更多指导，请参阅[提示指南](prompting-guide.md)。

## 语音选项

Gemini 3.8 TTS 模型支持通过以下五种方式选择或创建语音：

1. **[预构建语音](../../index.md#prebuilt-voices)**：30 种精选语音。
2. **[扩展语音库](../../index.md#voice-library)**：超过 2,000 种精选预设语音，涵盖各种语言、地区口音和角色。
3. **[语音设计](voice-design.md)**（预览版）：使用 Voices API `create` 方法（Google Gen AI SDK 中的 `client.voices.create()` 或 `POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices`），根据自然语言描述创建自定义语音。将 `type` 设置为 `VOICE_TYPE_PROMPTED`，并将 `store` 设置为 `true`。响应会返回存储的 `voice_...` ID 和语音样本。
4. **[语音混音](voice-remixing.md)**（预览版）：通过使用相同的 `create` 方法修改现有语音来创建新的自定义语音。将 `type` 设置为 `VOICE_TYPE_PROMPTED`，将 `store` 设置为 `true`，将 `prompted.base_voice` 设置为预构建、扩展语音库、设计或改换风格的语音，并将 `prompted.input` 设置为更改说明。响应会返回一个新的已存储 `voice_...` ID 和语音样本。
5. **[语音复刻](voice-replication.md)**（预览版）：使用相同的 `create` 方法，根据参考音频和同意音频复刻说话者的声音。将 `type` 设置为 `VOICE_TYPE_REPLICATED`。使用 `store: true` 时，响应会返回存储的 `voice_...` ID。使用 `store: false` 时，它会返回无状态 `voicekey_...` 密钥。

### 自定义语音限制和 TTL

| 语音类型 | 存储模式 | 管理 | 失效时间 |
| --- | --- | --- | --- |
| **存储的声音**（`voice_...`、设计、混音或复制） | `store: true` | Voices API `list`、`get` 和 `delete` 方法 | **上次使用 1 年后** |
| **语音复刻密钥** (`voicekey_...`) | `store: false` | 由您的应用管理。Google 不会保留该密钥。 | **创建后 7 天** |

使用存储的声音生成语音，或将其用作改换风格的基础声音，会重新开始计算其 1 年的保留期限，因此您经常使用的声音不会过期。语音创建请求受每个项目每分钟配额的限制。如果超出此限制，`create` 方法会返回 `RESOURCE_EXHAUSTED` 错误。如需了解详情，请参阅[配额和系统限制](../quotas.md)。

### 数据存储和保留

Google 会存储您在创建存储的声音时提供的输入，以及从中派生的声音工件，并将其与创建该声音的Google Cloud 项目相关联。

当您根据说话者的录音创建*复制的声音*时，系统会存储以下内容：

- **参考音频**：要复制其声音的说话者的样本。
- **同意音频**：演讲者朗读所需同意声明的音频。

当您使用提示中的语音文本说明创建*设计的语音*时，系统会存储以下内容：

- 您撰写的用于描述声音的文本提示词。
- 根据该提示生成的语音音频，模型会将其用作语音参考。

当您根据基础语音和文本提示词创建*改换风格的语音*时，系统会存储以下内容：

- 您撰写的用于描述更改的文本提示词。
- 根据基础语音和提示生成的语音音频，模型会将其用作语音参考。

设计或改换风格的声音没有同意音频，因为它是根据描述而非真人的录音生成的。

系统会存储语音输入，以便在模型更新后，您的语音仍能正常使用。
当底层模型更新时，系统会根据存储的输入重新生成语音工件。如果找不到某个声音的存储输入，则无法重新生成其工件，并且该声音在模型更新后会停止运行。然后，您必须重新创建语音。

存储的输入仅用于在模型更新时重新生成语音。它们在静态时会进行静态加密，并且仅限于创建该语音的项目。

#### 保留期限

自您上次使用语音合成语音之日起，语音和所有关联的存储数据最多可保留一年（365 天）。该期限从您创建声音时开始，并在您每次发送使用该声音的合成请求或将该声音用作改换风格的基础声音时重置。如果某个声音在 365 天内未使用，则该声音、其存储的输入内容及其派生工件将被删除。

#### 客户删除

您可以随时使用 Voices API [`delete` 方法](voice-design.md#manage)删除声音。删除声音会删除其存储的输入内容及其派生工件。删除拥有语音的 Google Cloud 项目也会删除这些语音，此过程遵循标准项目删除流程。

### 预构建语音

下表列出了每个预构建语音名称及其特征：

- **Achernar**：柔和
- **Achird**：友好
- **Algenib**：沙哑
- **Algieba**：平滑
- **Alnilam**：坚定
- **Aoede**：轻快
- **Autonoe**：清亮
- **Callirrhoe**：舒缓自在
- **Charon**：充实
- **Despina**：流畅
- **Enceladus**：气声
- **Erinome**：晴
- **Fenrir**：激昂
- **Gacrux**：成熟
- **Iapetus**：清晰
- **Kore**：坚定
- **Laomedeia**：欢快
- **Leda**：青春洋溢
- **Orus**：公司
- **Puck**：欢快
- **Pulcherrima**：直率
- **Rasalgethi**：充实
- **Sadachbia**：活泼
- **Sadaltager**：博学
- **Schedar**：均匀
- **Sulafat**：温暖
- **Umbriel**：随和
- **Vindemiatrix**：轻柔
- **Zephyr**：明快
- **Zubenelgenubi**：随性

### 扩展语音库

除了 30 种预构建的声音之外，扩展声音库还提供了 2,000 多种精选预设声音，涵盖各种语言、地区口音、角色形象以及有声读物、对话智能体和新闻等应用场景。如需使用库语音，请在 `speechConfig.voiceConfig.voice` 中传递其 ID，就像传递预构建语音名称一样。

如需浏览该库，请调用 Voices API `list` 方法 (`ListVoices`)。该方法会返回存储在项目中的自定义语音，然后返回预构建语音和扩展语音库语音。每个库语音都包含其 `id` 和元数据，例如 `language_code`、`accent`、`gender`、`pitch`、`persona` 和 `description`。如需缩小结果范围，请使用以下过滤条件：

- `type`：声音来源：`prebuilt` 表示预构建和库中的声音，`prompted` 表示设计和混音的声音，`replicated` 表示复制的声音。如果您传递多个值，该方法会返回与其中任何一个值匹配的语音。
- `search`：要与每个语音的显示名称和说明进行不区分大小写的匹配的文本。

以下示例在库中搜索朗读者声音：

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.voices.list(type_=["prebuilt"], search="narrator", page_size=50)
for voice in response.voices or []:
    print(voice.id, voice.language_code, voice.gender, voice.description)
```

### REST

```bash
curl -G \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  --data-urlencode "type=prebuilt" \
  --data-urlencode "search=narrator" \
  --data-urlencode "pageSize=50"
```

`list` 方法每页最多返回 50 种语音。如需获取下一页，请将响应中的 `next_page_token` 值作为 `page_token` 参数传递。

> **注意：**`list` 方法不支持对其他语音元数据（例如 `language_code` 或 `gender`）进行过滤。设置这些过滤条件的请求会失败，并显示 `INVALID_ARGUMENT` 错误。

## 音频输出格式

默认音频编码取决于方法：

- **一元请求 (`generateContent`)** 会返回一个带有 RIFF 标头的完整 WAV 文件 (`audio/wav`)：16 位 PCM、24 kHz、单声道。
- **串流请求 (`streamGenerateContent`)** 会返回无标头的原始 16 位有符号小端序 PCM 数据块 (`audio/l16`)，采样率为 24 kHz，单声道。

如需请求其他编码，请将 `generationConfig.responseFormat` 设置为音频格式。Gemini 3.8 TTS 模型支持以下 `mimeType` 值：

| `mimeType` 值 | 格式 | 说明 |
| --- | --- | --- |
| `AUDIO_WAV`*（一元默认值）* | WAV (`audio/wav`) | 带有 RIFF 标头的完整 WAV 文件（16 位 PCM、24 kHz、单声道）。 |
| `AUDIO_L16`*（流式传输默认值）* | 线性 PCM (`audio/l16`) | 无标头的原始 16 位有符号小端序 PCM。适用于流式传输、自定义音频流水线或串联多轮对话片段。 |
| `AUDIO_MULAW` | μ 律 (`audio/mulaw`) | G.711 μ-law 压扩音频（8 kHz，单声道），常用于北美和日本的电话系统。 |
| `AUDIO_ALAW` | A-law (`audio/alaw`) | G.711 A-law 压扩音频（8 kHz，单声道），常用于欧洲和国际电话。 |

模型会忽略 `sampleRate` 字段。无论响应 `mimeType` 中的速率如何，线性 PCM 和 WAV 输出均为 24 kHz，μ-law 和 A-law 输出均为 8 kHz。如果您的流水线需要不同的采样率，请在客户端上对输出进行重新采样。

以下示例请求为电话流水线提供 μ-law 输出。Google Gen AI SDK for Python 不会在 `GenerateContentConfig` 中公开 `responseFormat`，因此 Python 示例会将其与 `http_options.extra_body` 一起在请求正文中传递。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
        "http_options": {
            "extra_body": {
                "generationConfig": {
                    "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}]
                }
            }
        },
    },
)

# The response is headerless μ-law audio at 8 kHz, mono.
with open("out.mulaw", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.mulaw
```

## 支持的语言

Gemini 3.8 TTS 模型会自动检测输入语言。Gemini 3.8 Flash TTS 支持 132 种语言，Gemini 3.8 Flash-Lite TTS 支持 103 种语言：

| 语言 | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS |
| --- | --- | --- |
| 亚齐语（阿拉伯字母） |  |  |
| 南非荷兰语 |  |  |
| Akan |  |  |
| 阿姆哈拉语 |  |  |
| 亚美尼亚语 |  |  |
| 阿萨姆语 |  |  |
| 阿瓦德语 |  |  |
| 巴厘文 |  |  |
| 孟加拉语 |  |  |
| 班查语（阿拉伯字母） |  |  |
| 班查语（拉丁字母） |  |  |
| 巴什基尔语 |  |  |
| 巴斯克语 |  |  |
| 白俄罗斯语 |  |  |
| 奔巴语 |  |  |
| 博杰普尔语 |  |  |
| 波斯尼亚语 |  |  |
| 布吉文 |  |  |
| 保加利亚语 |  |  |
| 缅甸语 |  |  |
| 粤语 |  |  |
| 加泰罗尼亚语 |  |  |
| 宿务语 |  |  |
| 中库尔德语 |  |  |
| 恰蒂斯加尔语 |  |  |
| 中文（简体字） |  |  |
| 中文（繁体字） |  |  |
| 克里米亚鞑靼语 |  |  |
| 克罗地亚语 |  |  |
| 捷克语 |  |  |
| 丹麦语 |  |  |
| 荷兰语 |  |  |
| 迪尤拉语 |  |  |
| 宗卡语 |  |  |
| 埃及阿拉伯语 |  |  |
| 英语 |  |  |
| 爱沙尼亚语 |  |  |
| 菲律宾语 |  |  |
| 芬兰语 |  |  |
| 法语 |  |  |
| 加利西亚语 |  |  |
| Ganda |  |  |
| 格鲁吉亚语 |  |  |
| 德语 |  |  |
| 希腊语 |  |  |
| 瓜拉尼人 |  |  |
| 古吉拉特语 |  |  |
| 海地克里奥尔语 |  |  |
| 喀尔喀蒙古语 |  |  |
| 豪萨语 |  |  |
| 希伯来语 |  |  |
| 印地语 |  |  |
| 匈牙利语 |  |  |
| 冰岛语 |  |  |
| 伊博语 |  |  |
| 伊洛果语 |  |  |
| 印度尼西亚语 |  |  |
| 伊朗波斯语 |  |  |
| 意大利语 |  |  |
| 日语 |  |  |
| 爪哇语 |  |  |
| 卡拜尔语 |  |  |
| 卡姆巴语 |  |  |
| 卡纳达语 |  |  |
| 克什米尔语（阿拉伯字母） |  |  |
| 克什米尔语（梵文） |  |  |
| 哈萨克语 |  |  |
| 高棉语 |  |  |
| 吉库尤语 |  |  |
| 卢旺达语 |  |  |
| 刚果语 |  |  |
| 韩语 |  |  |
| 吉尔吉斯语 |  |  |
| 老挝语 |  |  |
| 拉特加莱语 |  |  |
| 林加拉语 |  |  |
| 立陶宛语 |  |  |
| 卢森堡语 |  |  |
| 马其顿语 |  |  |
| 摩揭陀语 |  |  |
| 迈蒂利语 |  |  |
| 马拉雅拉姆语 |  |  |
| 马耳他语 |  |  |
| 曼尼普尔语 |  |  |
| 马拉地语 |  |  |
| 米南加保语（阿拉伯字母） |  |  |
| 米南佳保语（拉丁字母） |  |  |
| 米佐语 |  |  |
| 尼泊尔语（个别语言） |  |  |
| 尼日利亚富拉语 |  |  |
| 北阿塞拜疆语 |  |  |
| 北索托语 |  |  |
| 北乌兹别克语 |  |  |
| 挪威博克马尔语 |  |  |
| 挪威语（尼诺斯克语） |  |  |
| 尼昂加语 |  |  |
| 奥克斯坦语 |  |  |
| 奥里亚语（个别语言） |  |  |
| 邦阿西楠语 |  |  |
| 波斯语（阿富汗） |  |  |
| 波兰语 |  |  |
| 葡萄牙语 |  |  |
| 旁遮普语 |  |  |
| 罗马尼亚语 |  |  |
| 俄语 |  |  |
| 桑塔利语 |  |  |
| 塞尔维亚语 |  |  |
| 信德语 |  |  |
| 僧伽罗文 |  |  |
| 斯洛伐克语 |  |  |
| 斯洛维尼亚语 |  |  |
| 索马里语 |  |  |
| 南阿塞拜疆语 |  |  |
| 南普什图语 |  |  |
| 南索托语 |  |  |
| 西班牙语 |  |  |
| 标准阿拉伯语（阿拉伯语脚本） |  |  |
| 标准阿拉伯语（拉丁字母） |  |  |
| 标准拉脱维亚语 |  |  |
| 标准马来语 |  |  |
| 斯瓦希里语（个别语言） |  |  |
| 斯瓦特语 |  |  |
| 瑞典语 |  |  |
| 塔吉克语 |  |  |
| 泰米尔语 |  |  |
| 泰卢固语 |  |  |
| 泰语 |  |  |
| 提格里尼亚语 |  |  |
| 阿尔巴尼亚语托斯克方言 |  |  |
| 土耳其语 |  |  |
| 维吾尔语 |  |  |
| 越南语 |  |  |

## 限制

- TTS 模型接受纯文本输入，并返回纯音频输出。
- 多说话人请求需要正好两个说话人。如需在多角色对话中组合使用设计 (`voice_...`) 或复制 (`voice_...` 或 `voicekey_...`) 的语音，或使用两个以上的说话者，请单独合成每个说话者的语音，然后拼接音频。为每个回合请求 `AUDIO_L16` 输出，或在串联片段之前从每个片段中剥离 WAV 标头。
- 这些模型在 `global`、`us` 和 `eu` 位置提供。
- 用户拥有的自定义语音（使用语音设计或语音复刻创建的语音）仅在 `global` 位置提供。
- 不支持系统指令。
- 您无法设置输出采样率。不支持 MP3 和 Ogg Opus 输出。

## 后续步骤

- 如需了解如何控制风格、语速和语音，请参阅[提示指南](prompting-guide.md)。
- 使用[语音设计](voice-design.md)（预览版）根据文字说明创建自定义语音。
- 使用[语音复刻](voice-replication.md)（预览版）复刻说话者的声音。
- 在 [Gemini 3.8 Flash TTS](../gemini/3-8-flash-tts.md) 和 [Gemini 3.8 Flash-Lite TTS](../gemini/3-8-flash-lite-tts.md) 模型页面上查看模型规范。
