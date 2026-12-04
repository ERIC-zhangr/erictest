# Send image input to a voice agent - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/send-image-input-voice-agent

Send text and an image in the same turn to give a voice-based prompt agent visual context. This article shows how to connect to an existing voice agent, send an uploaded image, add optional camera frames, and validate the response lifecycle.

This workflow uses the Foundry Agent Service voice endpoint. It doesn't use the separate Voice Live API.

Voice agents are generally available, with some features still in preview. See [General availability and preview features](../overview.md#general-availability-and-preview-features).

Model-specific image support and SDK experimental diagnostics are separate from service availability.

## Prerequisites

- A [Foundry project](../../how-to/create-projects.md) with access to voice-based agents.
- [Foundry User role](../../concepts/rbac-foundry.md) on the Foundry account.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- An existing voice-based prompt agent. To create one and complete a text turn, see [Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).
- A model deployment that supports image input. A voice-capable model isn't necessarily image-capable. Confirm support for the deployment selected by your agent.
- A small, non-sensitive image for your first test. Don't use customer data, credentials, or screenshots that contain secrets.
- The Azure CLI, signed in with `az login`.

::: zone pivot="python"

- Python 3.10 or later.
- Version 2.11.0 or later of the Azure AI Projects client library with the `voice` extra, installed by following [the Python quickstart setup](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#install-the-packages).
- The `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_VOICE_AGENT_NAME` environment variables from the [Python voice-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=python#set-environment-variables).

::: zone-end

::: zone pivot="csharp"

- .NET 8 or later.
- Version 3.0.0 of `Azure.AI.Projects`, `Azure.AI.Projects.Agents`, and `Azure.AI.Extensions.OpenAI`, version 2.15.0 of `OpenAI`, and `Azure.Identity`. Suppress the `AAIP001`, `AAIP002`, and `OPENAI002` experimental diagnostics as shown in the public C# voice-agent samples.
- The `FOUNDRY_PROJECT_ENDPOINT` environment variable set to your project endpoint and `FOUNDRY_VOICE_AGENT_NAME` set to your existing voice-agent name.

::: zone-end

::: zone pivot="javascript"

- Node.js 22 or later.
- Version 2.11.0 or later of the Azure AI Projects client library, installed by following [the JavaScript quickstart setup](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#install-the-packages).
- The `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_VOICE_AGENT_NAME` environment variables from the [JavaScript voice-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-voice-agent?pivots=javascript#set-environment-variables).

::: zone-end

::: zone pivot="java"

- JDK 8 or later and Apache Maven.
- Version 2.6.0 or later of the Azure AI Agents client library for Java. The public Java voice-agent samples declare `com.azure:azure-ai-agents:2.6.0` and `com.azure:azure-identity:1.18.6`.
- The `FOUNDRY_PROJECT_ENDPOINT` environment variable set to your project endpoint and `FOUNDRY_VOICE_AGENT_NAME` set to your existing voice-agent name.

::: zone-end

## Understand an image turn

An image turn sends one `conversation.item.create` event with a user message. The message contains these ordered content parts:

1. An `input_text` part that asks a question about the image.
2. An `input_image` part whose `image_url` value is a Base64 data URL.

After you add the message, send one `response.create` event. Don't request another response while the first response is active.

The connection uses the voice-agent route relative to the Foundry project endpoint:

`wss://<project-endpoint-host>/<project-endpoint-path>/agents/<agent-name>/endpoint/protocols/voice?api-version=v1`

Preserve the existing project endpoint path, and URL-encode the agent name. A native SDK client supplies Microsoft Entra authentication. A browser client requires an authenticated server-side proxy because browser WebSockets can't set an arbitrary `Authorization` header. Never put a bearer token in the WebSocket URL.

## Connect to the voice agent

Start with the connection and response-handling pattern from the voice-agent quickstart. Wait for the session to be ready before you send image input. An open WebSocket connection alone doesn't indicate that the session is ready.

::: zone pivot="python"

Use `AIProjectClient` with `DefaultAzureCredential`, and open the connection through `project_client.voice_agents.realtime.connect`. If the agent has a greeting, receive its complete response before you send the image turn.

The Python SDK exposes `input_image`, `image_url`, and `detail` through `RealtimeConversationItemMessageUserContent`.

::: zone-end

::: zone pivot="csharp"

Use `AIProjectClient` with `DefaultAzureCredential`, and open the connection through `ProjectsRealtimeClient.StartSessionAsync`. The returned `ProjectsRealtimeSessionClient` uses the same realtime command and event model as the OpenAI .NET client.

Use the session's protocol-method overload, `SendCommandAsync(BinaryData, RequestOptions)`, to send the complete, verified client event.

::: zone-end

::: zone pivot="javascript"

Use `AIProjectClient` with `DefaultAzureCredential`, and open the connection through `project.voiceAgents.realtime.connect`. Configure the session, and receive the agent's greeting before you send the image turn.

The JavaScript SDK exposes `input_image`, `image_url`, and `detail` through `RealtimeConversationItemMessageUserContent`. `VoiceAgentConnection.sendEvent` sends the complete client protocol event.

::: zone-end

::: zone pivot="java"

Use `AgentsClientBuilder` with `DefaultAzureCredentialBuilder`, enable the SDK's preview APIs with `allowPreview(true)`, and create a `BetaVoiceAgentWebSocketSessionClient` through `BetaVoiceAgentWebSocketClient.openWebSocketSession`. This SDK setting is separate from service availability.

Version 2.6.0 doesn't expose a typed image content model. Use the session's `sendEvent(BinaryData)` overload to send the complete, verified client event.

::: zone-end

## Send text and an image

Read the image as bytes, encode the bytes as Base64, and prefix the encoded value with the image's media type. For example, a PNG data URL starts with `data:image/png;base64,`.

Don't log the data URL. It contains the complete image and can be much larger than the original binary value.

The sample clients accept one JPEG, PNG, or WebP image up to 8 MiB and send it with `detail` set to `low`. These values are sample choices, not published service or model requirements.

::: zone pivot="python"

1. Read the image and construct its Base64 data URL.
2. Create a `RealtimeConversationItemMessageUser`.
3. Add a `RealtimeConversationItemMessageUserContent` value with `type="input_text"` and the question.
4. Add a second content value with `type="input_image"`, the data URL in `image_url`, and the selected image detail.
5. Call `conn.conversation.item.create` once with the user message.
6. Call `conn.response.create` once.

```python
def send_image_turn(connection, data_url: str, prompt: str) -> None:
    """Send one ordered text-and-image item and request exactly one response."""
    text = prompt.strip() or DEFAULT_IMAGE_PROMPT
    item = RealtimeConversationItemMessageUser(
        type=RealtimeConversationItemType.MESSAGE,
        content=[
            RealtimeConversationItemMessageUserContent(type="input_text", text=text),
            RealtimeConversationItemMessageUserContent(
                type="input_image",
                image_url=data_url,
                detail="low",
            ),
        ],
    )
    connection.conversation.item.create(item=item)
    connection.response.create()

```

Expected output:

```output
Agent: <answer based on the image>
```

::: zone-end

::: zone pivot="csharp"

1. Read the image and construct its Base64 data URL.
2. Create an object for the complete `conversation.item.create` event.
3. Add an `input_text` content part with the question.
4. Add an `input_image` content part with the data URL in `image_url` and the selected image detail.
5. Serialize the event with `BinaryData.FromObjectAsJson`.
6. Call `session.SendCommandAsync` once with the serialized event.
7. Call `session.StartResponseAsync` once.

```csharp
static BinaryData BuildImageCommandFromDataUrl(string dataUrl, string prompt) =>
    BinaryData.FromObjectAsJson(new
    {
        type = "conversation.item.create",
        item = new
        {
            type = "message",
            role = "user",
            content = new object[]
            {
                new
                {
                    type = "input_text",
                    text = string.IsNullOrWhiteSpace(prompt)
                        ? DefaultImagePrompt
                        : prompt.Trim(),
                },
                new
                {
                    type = "input_image",
                    image_url = dataUrl,
                    detail = "low",
                },
            },
        },
    });

static async Task SendImageTurnAsync(
    ProjectsRealtimeSessionClient session,
    BinaryData command)
{
    await SendImageTurnCoreAsync(
        value => session.SendCommandAsync(value, new RequestOptions()),
        () => session.StartResponseAsync(),
        command);
}
```

Expected output:

```output
<answer based on the image>
```

::: zone-end

::: zone pivot="javascript"

1. Read the image and construct its Base64 data URL.
2. Create a `conversation.item.create` event whose item has `type: "message"` and `role: "user"`.
3. Add an `input_text` content part with the question.
4. Add an `input_image` content part with the data URL in `image_url` and the selected image detail.
5. Pass the event to `connection.sendEvent`.
6. Call `connection.requestResponse` once.

### JavaScript

```javascript
function buildImageEvent(dataUrl, prompt) {
  return {
    type: "conversation.item.create",
    item: {
      type: "message",
      role: "user",
      content: [
        { type: "input_text", text: prompt.trim() || defaultImagePrompt },
        {
          type: "input_image",
          image_url: dataUrl,
          detail: "low",
        },
      ],
    },
  };
}

async function sendImageTurn(connection, event) {
  await connection.sendEvent(event);
  await connection.requestResponse();
}
```

Expected output:

```output
Agent: <answer based on the image>
```

### TypeScript

```typescript
function buildImageEvent(dataUrl: string, prompt: string) {
  return {
    type: "conversation.item.create",
    item: {
      type: "message",
      role: "user",
      content: [
        { type: "input_text", text: prompt.trim() || defaultImagePrompt },
        {
          type: "input_image",
          image_url: dataUrl,
          detail: "low",
        },
      ],
    },
  } satisfies ImageInputEvent;
}

async function sendImageTurn(
  connection: ImageTurnConnection,
  event: ImageInputEvent,
): Promise<void> {
  await connection.sendEvent(event);
  await connection.requestResponse();
}
```

Expected output:

```output
Agent: <answer based on the image>
```

::: zone-end

::: zone pivot="java"

1. Read the image and construct its Base64 data URL.
2. Create maps for the complete `conversation.item.create` event and its ordered content parts.
3. Add an `input_text` content part with the question.
4. Add an `input_image` content part with the data URL in `image_url` and the selected image detail.
5. Serialize the event with `BinaryData.fromObject`.
6. Call `session.sendEvent` once with the serialized event.
7. Call `session.createResponse` once.

```java
    private static BinaryData buildImageEvent(String dataUrl, String prompt) {
        Map<String, Object> text = new LinkedHashMap<>();
        text.put("type", "input_text");
        text.put(
            "text",
            prompt == null || prompt.trim().isEmpty()
                ? DEFAULT_IMAGE_PROMPT
                : prompt.trim());

        Map<String, Object> image = new LinkedHashMap<>();
        image.put("type", "input_image");
        image.put("image_url", dataUrl);
        image.put("detail", "low");

        List<Map<String, Object>> content = new ArrayList<>();
        content.add(text);
        content.add(image);

        Map<String, Object> item = new LinkedHashMap<>();
        item.put("type", "message");
        item.put("role", "user");
        item.put("content", content);

        Map<String, Object> event = new LinkedHashMap<>();
        event.put("type", "conversation.item.create");
        event.put("item", item);
        return BinaryData.fromObject(event);
    }

    private static void sendImageTurn(
        BetaVoiceAgentWebSocketSessionClient session,
        BinaryData event) {
        sendImageTurnCore(session::sendEvent, session::createResponse, event);
    }
```

Expected output:

```output
Agent: <answer based on the image>
```

::: zone-end

If the user doesn't provide a question, the sample clients use `Describe this image briefly.` This default is sample behavior, not a service requirement.

## Add camera context

Camera context uses the same `input_image` content part as an uploaded image. A browser client can capture a JPEG frame approximately every two seconds instead of streaming continuous video.

1. Request camera permission only after the user starts the camera.
2. Add each sampled frame as a user conversation item.
3. Don't send `response.create` for each camera frame.
4. Send a text or audio turn when the user wants the agent to respond to the retained visual context.
5. Stop the camera to release the device.

The reference client retains three frames by default and allows a value from one through five. These values are client choices, not service limits. Camera access requires `localhost` or HTTPS and browser permission. Cleanup of remote context is best effort when a connection closes unexpectedly.

## Validate the response

Process server events until the response reaches a terminal state:

- Treat `session.created` and `session.updated` as session-readiness signals.
- Handle `error` events and unexpected connection closure explicitly.
- Collect text, audio, or audio-transcript deltas according to the agent's output configuration.
- On `response.done`, check that the response status is `completed`.

A `conversation.item.created` event confirms that the service accepted the item. It doesn't prove that the model understood the image. Verify the answer against the actual image.

## Distinguish model input, storage, and traces

The `input_image` content part is the model-input path. Conversation storage and content capture are separate settings with separate data-retention effects. Setting `store` to `true` doesn't enable trace content capture.

Image tracing doesn't require an image-specific setting. When approved [content capture](../../observability/how-to/traces-sensitive-content.md) is enabled, traces can contain model inputs and outputs, including customer content. Protect `gen_ai.input.messages` by applying the trace access and retention controls described in [Manage sensitive content in traces](../../observability/how-to/traces-sensitive-content.md).

A correct model answer doesn't prove that tracing is enabled, and a trace that contains an image doesn't prove visual understanding.

Use synthetic data when you test. Image previews stay in browser memory, and content capture can retain image data. Don't share Base64 data, signed URLs, bearer tokens, raw wire payloads, or unreviewed log exports.

## Troubleshoot image turns

| Symptom | Check |
| --- | --- |
| The text-only turn works, but the image turn fails | Confirm that the selected model deployment supports image input. |
| The client rejects the file | Check the client sample's media-type and size validation. Don't treat those values as service limits. |
| The browser shows a preview, but the answer ignores the image | Confirm that the client sent an `input_image` part and requested one response after the item. |
| The service reports an active response | Wait for the current `response.done` event before requesting another response. |
| The image turn is sent before the greeting completes | Wait for the greeting's terminal response and session-readiness events. |
| The camera doesn't start | Use `localhost` or HTTPS, grant browser permission, and confirm that another application isn't holding the camera. |
| A trace doesn't contain the image | Confirm that approved content capture is enabled. Don't use an empty telemetry query alone as proof that capture is disabled. |