---
title: "配置实时虚拟形象"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars?hl=zh-cn
---

本文档介绍了如何在 Gemini Live API 中配置实时虚拟形象。借助实时虚拟形象，您可以生成与 `gemini-3.8-live` 模型中的合成语音回答同步的说话虚拟形象实时视频。您可以从各种内置虚拟形象中进行选择，并在 Google Cloud 控制台和 Gemini Live API 中将它们与支持的预构建声音配对。

## 在 Google Cloud 控制台中配置实时虚拟形象

执行以下操作：

1. 在 Google Cloud 控制台中，前往 **[Agent Platform > Studio > Stream realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)** 页面。

   [前往“实时流”](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)
2. 点击 mic **切换模型**。
3. 从模型列表中，选择 `gemini-3.8-live`。
4. 在主面板中，选择**实时虚拟形象**。
5. 从**虚拟形象**列表中选择一个虚拟形象。
6. 从**语音**列表中选择一种语音。
7. 可选：添加系统指令，以引导行为和输出。
8. 可选：启用相机输入，以便与 Gemini Live API 分享视频。
9. 在主面板中，点击**开始会话**。

## 使用 API 配置实时虚拟形象

执行以下操作：

1. 在 `generation_config` 中，设置 `"response_modalities": ["VIDEO"]`。
2. 在 `avatar_config` 对象中，指定预构建的头像名称。
3. 在 `speech_config` 对象中，指定预构建的声音。

### WebSocket 配置

WebSocket 连接是通过标准 WebSocket 握手建立的。该端点是区域性的，并使用 OAuth 2.0 不记名令牌进行身份验证。身份验证令牌通常在 WebSocket 标头（例如 `Authorization: Bearer [TOKEN]`）中传递。

以下是 WebSocket 配置示例：

```python
import asyncio
import json
import websockets

# Replace PROJECT_ID and LOCATION with your Project ID and location.
PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

# Authentication
token_list = !gcloud auth application-default print-access-token
ACCESS_TOKEN = token_list[0]

# Configuration
MODEL_ID = "gemini-3.8-live"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

config = {
    "response_modalities": ["VIDEO"],
    "speech_config": {
        "voice_config": {
            "prebuilt_voice_config": {
                "voice_name": "Puck",
            }
        }
    },
}

avatar_config = {
    "avatar_name": "Ben",
}

# Construct the WSS URL
HOST = f"{LOCATION}-aiplatform.googleapis.com"
URI = f"wss://{HOST}/ws/google.cloud.aiplatform.v1.LlmBidiService/BidiGenerateContent"

async def main():
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

    async with websockets.connect(URI, additional_headers=headers) as ws:
        print("Session established.")

        # Send Setup (Handshake)
        await ws.send(json.dumps({
            "setup": {
                "model": MODEL,
                "generation_config": config,
                "avatar_config": avatar_config,
            }
        }))
        # Send and receive audio/video streams...

if __name__ == "__main__":
    asyncio.run(main())
```

### Python SDK 配置

以下示例展示了如何使用 Google Gen AI SDK 配置实时虚拟形象：

```python
from google import genai
from google.genai import types

client = genai.Client()

config = types.LiveConnectConfig(
    response_modalities=["VIDEO"],
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Puck",
            )
        )
    ),
    avatar_config=types.AvatarConfig(
        avatar_name="Ben",
    ),
    system_instruction=types.Content(
        parts=[types.Part.from_text(text="You are a helpful customer service assistant.")]
    ),
)

async with client.aio.live.connect(model="gemini-3.8-live", config=config) as session:
    # Interact with the live session...
    pass
```

## 使用自定义头像

您无需选择预构建的头像，而是可以提供面部参考图片，Gemini Live API 会根据该相似度生成头像视频。自定义头像是在 `avatar_config` 的 `customized_avatar` 字段中按会话配置的。

> 自定义虚拟形象仅面向部分客户提供。如需申请访问权限，请与您的 Google Cloud 客户支持团队联系。您有责任确保已获得处理人脸和/或语音样本所需的所有同意和权利。使用此功能时，您必须遵守[《生成式 AI 使用限制政策》](https://policies.google.com/terms/generative-ai/use-policy?hl=zh-cn)、[《Google Cloud 使用限制政策》](https://cloud.google.com/terms/aup?e=48754805&hl=zh-cn)以及您访问和使用 Google Cloud 服务时所依据的协议，包括[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 32 条。

### 参考图片要求

参考图片必须符合以下规范：

- **图片格式**：建议使用 PNG。PNG 采用无损压缩，且 Alpha 透明度可防止在浅色和深色模式下头像周围出现可见的框。
- **颜色模式**：RGB。
- **图片大小**：至少 704 x 1280 像素（纵向），至少 1280 x 704 像素（横向）。
- **分辨率**：720p 或更高。
- **宽高比**：标准宽高比为 9:16（竖屏）和 16:9（横屏）。
- **文件大小**：小于 5 MB
- **质量**：无模糊或压缩失真。

为获得最佳效果，还请遵循以下构图准则：

- **取景：**使用半身照，头部和肩膀占据画面 60% 以上。剪裁掉下半身、手臂、手以及任何手持物品（例如麦克风或手机）。
- **背景：**使用简单、整洁的背景，不要有其他人或其他明显的物体。
- **视角：**正对摄像头，头部保持水平，双眼直视镜头。
- **表情：**保持表情自然放松，不要微笑、眯眼或露出牙齿。
- **安全：**请勿使用未成年人、名人的图片或冒犯性内容。

### 在 Google Cloud 控制台中配置自定义虚拟形象

执行以下操作：

1. 在 Google Cloud 控制台中，前往 **[Agent Platform > Studio > Stream realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)** 页面。

   [实时流式传输](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)
2. 从模型列表中，选择 `gemini-3.8-live`。
3. 在主面板中，点击**实时虚拟形象**。
4. 在虚拟形象选项下选择“上传”，然后上传虚拟形象图片。
5. 点击**开始会话**，然后点击**开始对话**。

### 使用 API 配置自定义头像

在通过 WebSocket 连接发送的初始 `setup` 载荷中配置自定义头像：

```python
import base64
import json
import websockets

# Load custom avatar image (PNG format, 704x1280 min)
with open("/path/to/your/sample_avatar.png", "rb") as f:
    avatar_b64 = base64.b64encode(f.read()).decode("utf-8")

GENERATION_CONFIG = {
    "response_modalities": ["VIDEO"],
}

# Setup avatar config with custom face image
AVATAR_CONFIG = {
    "customized_avatar": {
        "image_data": avatar_b64,
        "image_mime_type": "png",
    }
}

# Session setup message
SETUP_MESSAGE = {
    "setup": {
        "model": "gemini-3.8-live",
        "generation_config": GENERATION_CONFIG,
        "avatar_config": AVATAR_CONFIG,
        "system_instruction": {
            "parts": [{"text": "Your system instruction here"}]
        },
        "input_audio_transcription": {},
        "output_audio_transcription": {},
    }
}
```

上述示例使用了以下字段：

| 字段路径 | 类型 | 说明 |
| --- | --- | --- |
| `generation_config.response_modalities` | `list[string]` | 必须设置为 `["VIDEO"]` 才能启用头像视频输出。 |
| `avatar_config.customized_avatar.image_data` | `string` | 采用 Base64 编码的图片字符串。 |
| `avatar_config.customized_avatar.image_mime_type` | `string` | 图片 MIME 格式 (`"png"`)。 |

您可以将自定义头像与预构建的声音或[自定义声音](configure-language-voice.md#custom-voice)配对。

## 可用的预构建语音

您可以将预构建的头像与 Gemini Live API 中的 30 种预构建高清声音中的任何一种配对。如需详细了解支持的语音，请参阅[支持的语音](configure-language-voice.md#voices-supported)。

## 后续步骤

- [配置语言和语音](configure-language-voice.md)
- [开始和管理实时会话](start-manage-session.md)
- [发送音频和视频流](send-audio-video-streams.md)
- [Gemini Live API 的最佳实践](best-practices.md)
