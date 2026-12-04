---
title: "开始和管理实时会话"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session?hl=zh-cn
---

Gemini Live API 通过处理连续的音频或文本流（称为“会话”）来实现低延迟的语音和文本交互，从而提供即时、自然逼真的语音回答。从初始握手到正常终止，会话生命周期管理由开发者控制。

本页面介绍了如何使用 Gemini Live API 开始与 Gemini 模型进行对话。您可以使用 Agent Studio、Google Gen AI SDK 或 WebSockets 开始会话。

本页面还介绍了如何执行以下操作：

- 将会话延长到超出默认时限
- 恢复上一个会话
- 在会话期间更新系统指令
- 在与 Gemini 3.8 Live 的会话期间更新系统指令和工具
- 配置会话的上下文窗口
- 为会话启用转写功能
- 使用客户管理的加密密钥 (CMEK) 加密会话数据

## 会话生命周期

如果不进行上下文窗口压缩，由于词元限制，纯音频会话的时长上限为 15 分钟，音视频会话的时长上限为 2 分钟。
超出这些限制将终止会话，但您可以使用上下文窗口压缩功能将会话延长至无限时间。

由于 WebSocket 连接限制，连接的生命周期限制为大约 10 分钟。连接终止时，会话也会终止。在这种情况下，您可以配置单个会话，使其在使用会话恢复功能时在多个连接中保持活跃状态。在连接结束之前，您还会收到一条`GoAway`消息，以便您采取进一步措施。

## 并发会话数量上限

系统会在会话开始时检查并发会话配额，无论您使用的是[标准随用随付 (Standard PayGo)](../standard-paygo.md) 还是[预配吞吐量](../provisioned-throughput.md)，系统都会应用该配额：

- 对于 `gemini-3.8-live`，并发会话配额同时适用于 Gemini Live API 会话和实时虚拟形象会话。如需查看项目的具体限制，请前往Google Cloud 控制台中的[**配额和系统限制**](https://console.cloud.google.com/iam-admin/quotas?hl=zh-cn)页面，然后过滤 `gemini-3.8-live`。如需了解详情，请参阅 [Gemini 3.8 Live 并发会话配额](../gemini/3-8-live.md#concurrent-session-quotas)。
- 对于 `gemini-live-2.5-flash-native-audio`，默认情况下，每个项目最多可以有 1,000 个并发会话。

## 启动会话

以下标签页展示了如何使用 Agent Studio、Google Gen AI SDK 或 WebSockets 开始实时对话会话：

### 控制台

1. 依次打开 [**Agent Studio > 实时流**](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)。
2. 点击 **mic 启动会话**以发起对话。

如需结束会话，请点击 **stop_circle 停止会话**。

### Python

在开始之前，您必须使用 API 密钥或应用默认凭证 (ADC) 向 Gemini Enterprise Agent Platform 进行身份验证：

```bash
gcloud auth application-default login

```

如需详细了解如何设置身份验证，请参阅我们的[快速入门](../start.md)。

```python
import asyncio
from google import genai

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"
config = {
   "response_modalities": ["AUDIO"],
}

async def main():
   # Establish WebSocket session
   async with client.aio.live.connect(model=MODEL, config=config) as session:
       print("Session established. Sending audio...")

if __name__ == "__main__":
    asyncio.run(main())

```

### Python

使用 WebSocket 时，连接是通过标准 WebSocket 握手建立的。该端点是区域性的，使用 OAuth 2.0 不记名令牌进行身份验证。在这种情况下，身份验证令牌通常在 WebSocket 标头（例如 `Authorization: Bearer [TOKEN]`）中传递。

```python
import asyncio
import json
import websockets

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

# Authentication
token_list = !gcloud auth application-default print-access-token
ACCESS_TOKEN = token_list[0]

# Configuration
MODEL_ID = "gemini-3.8-live"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"
config = {
   "response_modalities": ["AUDIO"],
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
               "generation_config": config
           }
       }))
    # Send audio/video ...

if __name__ == "__main__":
    asyncio.run(main())

```

> **注意：**虽然某些参数（包括系统指令）可以在会话期间进行调整，但模型和其他参数通常在设置消息处理后不可变。

## 延长会话

> **注意：**仅当使用 Google Gen AI SDK（而不是 Agent Studio）时，会话延长功能才可用。

对话会话的默认时长上限为 10 分钟，您可以使用 goAway 通知延长该时长。系统会在会话结束前 60 秒向客户端发送 `goAway` 通知 ([`BidiGenerateContentServerMessage.goAway`](../../reference/models/live-api.md#server-messages))。

如需将会话延长至超过 10 分钟的连接限制，您必须使用会话恢复功能重新连接。当您收到 `goAway` 通知或连接因其他原因而终止时，您可以使用在会话期间获取的会话句柄启动新连接。这会恢复您的会话，并在新连接上保留其上下文。您可以无限次地执行此操作。如需查看恢复会话的示例，请参阅[恢复上一个会话](../../index.md#session-resumption)。

以下示例展示了如何通过监听 `goAway` 通知来检测即将发生的会话终止：

### Python

```python
async for response in session.receive():
    if response.go_away is not None:
        # The connection will soon be terminated
        print(response.go_away.time_left)

```

## 恢复上一个会话

> **重要提示：**如果您需要确保应用中不保留任何数据，请勿启用会话恢复功能。

Gemini Live API 支持会话恢复，以防止用户在短暂断开连接（例如，从 Wi-Fi 切换到 5G）期间丢失对话上下文。您可以在 24 小时内恢复之前的会话。会话恢复是通过存储缓存的数据（包括文本、视频、音频提示和模型输出）来实现的。系统会对这些缓存的数据强制执行项目级隐私设置。

默认情况下，会话恢复功能处于停用状态。 如需启用会话恢复功能，请设置 [`BidiGenerateContentSetup`](../../reference/models/live-api.md#bidigeneratecontentsetup) 消息的 `sessionResumption` 字段。如果启用，服务器会定期发送包含 `session_id` 和恢复令牌的 `SessionResumptionUpdate` 消息。如果 WebSocket 断开连接，客户端可以重新连接，并在新的设置消息中包含这些凭证。然后，服务器会恢复之前的上下文，使对话能够无缝继续。

恢复窗口是有限的（通常约为 10 分钟）。如果客户端未在此时间范围内重新连接，系统会舍弃会话状态，以释放服务器资源。

以下示例展示了如何连接到服务、获取会话恢复句柄、模拟断开连接，然后使用该句柄重新连接以恢复会话：

### Python

```python
import asyncio
from google import genai
from google.genai import types
import websockets

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"

async def resumable_session_example():
    """Demonstrates session resumption by connecting, disconnecting, and reconnecting."""
    session_handle = None

    print("Starting a new session...")
    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["AUDIO"],
                session_resumption=types.SessionResumptionConfig(handle=None),
            ),
        ) as session:
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="Hello!")])
            )
            async for message in session.receive():
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        session_handle = update.new_handle
                        print(f"Received session handle: {session_handle}")
                        # For demonstration, we break to simulate a disconnect
                        # after receiving a handle.
                        break
                if message.server_content and message.server_content.turn_complete:
                    break
    except websockets.exceptions.WebSocketException as e:
        print(f"Initial connection failed: {e}")
        return

    if not session_handle:
        print("Did not receive a session handle. Cannot demonstrate resumption.")
        return

    print(f"\nSimulating disconnect and reconnecting with handle {session_handle}...")

    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["AUDIO"],
                session_resumption=types.SessionResumptionConfig(handle=session_handle),
            ),
        ) as session:
            print("Successfully resumed session.")
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="I am back!")])
            )
            async for message in session.receive():
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        session_handle = update.new_handle
                        print(f"Received updated session handle: {session_handle}")
                if message.server_content:
                    print(f"Received server content: {message.server_content}")
                    if message.server_content.turn_complete:
                        break
            print("Resumed session finished.")
    except websockets.exceptions.WebSocketException as e:
        print(f"Failed to resume session: {e}")

if __name__ == "__main__":
    asyncio.run(resumable_session_example())

```

### 通过通透模式启用无缝会话恢复

启用会话恢复后，您还可以启用透明模式，以帮助用户更顺畅地完成恢复流程。 启用透明模式后，系统会明确返回与上下文快照对应的客户端消息的索引。这有助于确定在从恢复句柄恢复会话时需要重新发送哪个客户端消息。

如需启用通透模式，请执行以下操作：

### Python

```python
config = {
   "response_modalities": ["AUDIO"],
   "session_resumption": {
       "transparent": True,
   }
}

```

## 使用 CMEK 加密会话数据

会话恢复功能会将缓存的会话数据静态存储最多 24 小时。如需使用您自己的密钥（而非Google-owned and Google-managed encryption key）保护这些数据，请使用*服务配置文件*。服务配置文件会将 Cloud Key Management Service 密钥关联到项目、位置和 API 范围。当服务配置文件存在时，Agent Platform 会自动加密数据，您的会话配置和请求格式不会发生变化。

`us` 和 `eu` 多区域支持 Gemini Live API 的服务配置 CMEK。不支持全球区域。

如需为 Gemini Live API 设置 CMEK，请执行以下操作：

1. 在项目中启用 Cloud KMS API 和 Agent Platform API。请参阅[准备工作](../../machine-learning/general/cmek.md#before_you_begin)。
2. 在 `us` 或 `eu` 多区域中创建 Cloud KMS 密钥。请参阅[创建密钥环和密钥](../../machine-learning/general/cmek.md#creating-key-ring-and-key)。
3. 为 Gemini Enterprise Agent Platform 服务代理授予密钥的 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色。请参阅[授予 Agent Platform 权限](../../machine-learning/general/cmek.md#grant-permissions)。
4. 创建一个服务配置文件，将 `scope` 设置为 `GEMINI_LIVE`，并将 `cmekConfig.encryptionSpec.kmsKeyName` 设置为您的密钥。请参阅[创建服务配置](../../machine-learning/general/cmek.md#serving-profile-create)。

> **注意：**在您创建服务配置文件之前存储的数据不会使用您的密钥追溯重新加密。

## 在会话期间更新系统指令

Gemini Live API 使您可以在活跃会话期间更新系统指令。使用此方法可调整模型的回答，例如更改回答语言或修改语气。

以下方法适用于 Gemini 2.5 Flash Live API 原生音频。对于 Gemini 3.8 Live，请参阅[使用 Gemini 3.8 Live 更新系统指令和工具](../../index.md#update-context-3-8-live)。

如需在会话中途更新系统指令，您可以使用 `system` 角色发送文本内容。更新后的系统指令将在剩余会话期间保持有效。

### Python

```python
await session.send_client_content(
    turns=types.Content(
        role="system", parts=[types.Part(text="new system instruction")]
    ),
    turn_complete=False,
)

```

## 使用 Gemini 3.8 Live 更新系统指令和工具

借助 Gemini 3.8 Live，您可以通过发送 [`BidiGenerateContentContextUpdate`](../../reference/models/live-api.md#google.cloud.aiplatform.v1.BidiGenerateContentContextUpdate) 消息来更新活跃会话的系统指令和工具。例如，当对话进入新任务时，您可以更改回答语言或语气，或者为模型提供一组不同的函数。使用 Google Gen AI SDK 调用 `send_context_update`。对于 WebSocket，请设置客户端消息的 `context_update` 字段。请勿向 Gemini 3.8 Live 发送具有 `system` 角色的客户端内容。

设置要更改的字段：

- `system_instruction`：在会话的剩余时间内，替换设置消息中的系统指令。
- `tools`：替换会话的整个工具列表。请添加模型仍应能够使用的每个工具。如需移除所有工具，请发送空列表。

您未设置的字段会保留其当前值。更新会与会话的其余输入一起按顺序处理。

> **注意：**系统指令和工具是模型提示前缀的一部分，因此更新它们会使提示缓存失效，并可能增加下一个回答的延迟时间。仅在需要时更新。

### Python

```python
from google.genai import types

# Replace the system instruction.
await session.send_context_update(
    system_instruction="Respond only in Spanish."
)

# Replace the tool list.
get_current_weather = types.FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"location": types.Schema(type=types.Type.STRING)},
    ),
)
await session.send_context_update(
    tools=[types.Tool(function_declarations=[get_current_weather])]
)

# Remove all tools.
await session.send_context_update(tools=[])

```

服务器端工具在会话开始时设置，因此当工具更新包含这些工具时，会受到以下限制。函数声明不受影响，可以在任何工具更新中添加。

- 如需在工具更新后使用“依托 Google 搜索进行接地”，还需在设置消息中声明 `google_search`。
- Web Grounding for Enterprise、Agent Search 和 RAG Engine 工具只能在设置消息中声明。包含这些内容的 `context_update` 会返回 `INVALID_ARGUMENT` 错误。

## 配置会话的上下文窗口

Gemini Live API 上下文窗口用于存储实时流式数据（对于音频为每秒 25 个 token [TPS]，对于视频为每秒 258 个 token）和其他内容，包括文本输入和模型输出。所有 Gemini Live API 模型的上下文窗口限制均为 128k 个 token。

在长时间运行的会话中，随着对话的进行，音频和文本 token 的历史记录会不断累积。如果此历史记录超出模型的限制，模型可能会产生幻觉、速度变慢，或者会话可能会被强制终止。如需启用更长的会话，您可以在会话配置中设置 `contextWindowCompression` 字段，以启用*上下文窗口压缩*。

启用上下文窗口压缩后，系统会使用服务器端滑动窗口来截断最旧的对话轮次。当累积的 token 超过定义的长度上限（在 Agent Studio 中使用**内容大小上限**滑块设置，或在 API 中使用 trigger_tokens 设置）时，服务器会自动修剪最早的对话轮次或对其进行总结，以将上下文保持在限制范围内。在 `ContextWindowCompressionConfig` 中，您可以配置滑动窗口机制以及在 `target_tokens` 参数中定义的触发压缩的词元数量。

从用户的角度来看，这使得会话时长在理论上可以无限长，因为“记忆”会不断得到管理。如果不进行压缩，仅音频会话在达到硬性限制之前可能会被限制在 15 分钟左右。

上下文长度和目标大小的长度下限和上限如下：

| 设置（API 标志） | 最小值 | 最大值 |
| --- | --- | --- |
| 上下文长度上限 (`trigger_tokens`) | 5,000 | 128,000 |
| 目标上下文大小 (`target_tokens`) | 0 | 128,000 |

如需设置上下文窗口，请执行以下操作：

### 控制台

1. 依次打开 [**Agent Studio > 实时流**](https://console.cloud.google.com/agent-platform/studio/multimodal-live?hl=zh-cn)。
2. 点击以打开**高级**菜单。
3. 在**会话上下文**部分中，使用**上下文大小上限**滑块将上下文大小设置为介于 5,000 到 128,000 之间的值。
4. （可选）在同一部分中，使用**目标上下文大小**滑块将目标大小设置为介于 0 到 128,000 之间的值。

### Python

在设置消息中设置 `context_window_compression.trigger_tokens` 和 `context_window_compression.sliding_window.target_tokens` 字段：

```python
config = {
   "response_modalities": ["AUDIO"],
   # Configures compression
   "context_window_compression" : {
    "trigger_tokens": 10000,
    "sliding_window": {"target_tokens" : 512}
   }
}

```

## 为会话启用音频转写功能

您可以为输入和输出音频启用转写功能。

如需接收转写内容，请将 `input_audio_transcription` 和 `output_audio_transcription` 对象添加到会话配置中。
对话式 Gemini Live API 模型（`gemini-3.8-live` 和 `gemini-live-2.5-flash-native-audio`）仅接受 `response_modalities` 中的 `AUDIO`。对于实时虚拟形象，`gemini-3.8-live` 也接受 `VIDEO`。请求 `TEXT` 会返回 `INVALID_ARGUMENT` 错误。

如需提高多语言自动语音识别 (ASR) 的转写质量，您可以使用 `input_audio_transcription` 或 `output_audio_transcription` 中的 `language_codes` 字段提供语言提示。语言提示可降低语言检测错误的风险，尤其是对于简短提示。`language_codes` 字段接受 [BCP-47 语言代码](configure-language-voice.md#languages-supported)列表（例如 `"en-US"`、`"es-US"`）。

```python
config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {
        "language_codes": ["en-US"]
    },
    "output_audio_transcription": {},
}
```

### 处理回答

以下代码示例演示了如何使用配置的会话进行连接，并提取输入和输出转写以及音频数据。

```python
# Receive Output Loop
async for message in session.receive():
    server_content = message.server_content
    if server_content:
        # Handle input and output audio transcriptions
        if (
            server_content.input_transcription
            and server_content.input_transcription.text
        ):
            input_text = server_content.input_transcription.text
            print(f"Input transcription: {input_text}")
        if (
            server_content.output_transcription
            and server_content.output_transcription.text
        ):
            output_text = server_content.output_transcription.text
            print(f"Output transcription: {output_text}")

        # Handle model turns (audio)
        model_turn = server_content.model_turn
        if model_turn and model_turn.parts:
            for part in model_turn.parts:
                if part.inline_data:
                    audio_data = part.inline_data.data
                    # Process audio bytes...
                    pass

        # Check for turn completion
        if server_content.turn_complete:
            print("Turn complete.")
```

## 后续步骤

- [发送音频和视频流](send-audio-video-streams.md)
- [Gemini Live API 的最佳实践](best-practices.md)
- [设计多模态提示](../capabilities/design-multimodal-prompts.md)
- [函数调用简介](../tools/function-calling.md)
