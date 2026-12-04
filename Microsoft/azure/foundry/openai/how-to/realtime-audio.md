# Use the GPT Realtime API for speech and audio with Azure OpenAI - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio

Azure OpenAI GPT Realtime API for speech and audio offers access to models which support low-latency, "speech in, speech out" conversational interactions, translations or transcriptions.

It's a great fit for use cases involving live interactions between a user and a model, such as customer support agents, voice assistants, and real-time translators.

The Realtime API is turn-based, so the realtime model is interrupted by user speech and may be silent for short periods while generating a response. For applications that do not require turn boundaries and may profit from quicker interaction without full interruptions, the [Azure OpenAI GPT-Live API](gpt-live.md) may also be a good fit.

The Realtime API isn't designed to connect directly to end user devices. It relies on client integrations to terminate end user audio streams. In the case of WebRTC this client integration can be a Website opened in a browser with WebRTC support.

For the Realtime API, use the GA endpoint with `/openai/v1` in the URL. Don't use date-based API versions or the api-version query parameter.

## Connection methods

You can use the Realtime API via WebSocket, WebRTC or session initiation protocol (SIP).

| Connection method | Use case | Best for | Advantages |
| --- | --- | --- | --- |
| **WebSocket** | Server-to-server | Backend services, batch processing, custom middleware | Simple integration, may send output faster than real-time |
| **WebRTC** | Client-side applications | Web apps, mobile apps, browser-based experiences | Optimized low-latency media transport directly from Azure to the users browser or mobile app |
| **SIP** | Telephony integration | Call centers, IVR systems, phone-based applications | Integration in existing telephony systems |

For more information, see:

- [Realtime API via WebSockets](realtime-audio-websockets.md)
- [Realtime API via WebRTC](realtime-audio-webrtc.md)
- [Realtime API via SIP](realtime-audio-sip.md)

Note

The Realtime API has specific rate limits for audio tokens and concurrent sessions. Before deploying to production, review [Azure OpenAI quotas and limits](../quotas-limits.md) for your deployment type.

## Session types

Realtime API supports different session types for conversational interactions, translations or transcriptions. Each session type is for a different use case and differs in session creation.

| Session Type | Use case | WebSocket | WebRTC | SIP |
| --- | --- | --- | --- | --- |
| **Realtime** | Conversation (optionally with tools) | `/openai/v1/realtime?model={deployment}` | `/openai/v1/realtime/calls` with `session.type` set to `realtime` | Accept with `session.type` set to `realtime` |
| **Transcription** | Real-time transcriptions | `/openai/v1/realtime?intent=transcription`, configure deployment through `session.audio.input.transcription.model` | `/openai/v1/realtime/calls` with `session.type` set to `transcription` | Accept with `session.type` set to `transcription` |
| **Translation** | Real-time translation | `/openai/v1/realtime/translations?model={deployment}` | `/realtime/translations/calls` | Not currently supported |

Additional details and example implementations are available on the individual connection method pages:

- [Realtime API via WebSockets](realtime-audio-websockets.md)
- [Realtime API via WebRTC](realtime-audio-webrtc.md)
- [Realtime API via SIP](realtime-audio-sip.md)

## Supported models

The GPT real-time models are available for global deployments.

- `gpt-realtime` (version `2025-08-28`)
- `gpt-realtime-mini` (version `2025-10-06`)
- `gpt-realtime-mini` (version `2025-12-15`)
- `gpt-realtime-1.5` (version `2026-02-23`)
- `gpt-realtime-2` (version `2026-05-07`)
- `gpt-realtime-2.1` (version `2026-07-07`)
- `gpt-realtime-2.1-mini` (version `2026-07-07`)
- `gpt-realtime-translate` (version `2026-05-06`, translation only)
- `gpt-realtime-whisper` (version `2026-05-06`, transcription only)
- `gpt-live-transcribe` (version `2026-07-29`, transcription only)

For more information, see the [models and versions documentation](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai,standard-chat-completions,global-standard&amp;pivots=azure-openai#audio-models).

gpt-realtime and gpt-realtime-1.5 models support up to 32,000 input tokens and 4,096 output tokens. The newer gpt-realtime-2 and gpt-realtime-2.1 models allow up to 128,000 input tokens and 32,000 output tokens.

For region-by-region model support, see [Region availability for Foundry Models sold by Azure](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability?pivots=standard).

Note

Azure OpenAI prices `gpt-realtime-translate`, `gpt-realtime-whisper`, and `gpt-live-transcribe` models by duration. For current rates, see the **Audio Models** section on the [Azure OpenAI pricing page](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

### Language support guidance

The realtime translation and transcription models are designed for multilingual audio scenarios. Language quality can vary by scenario, acoustics, and speaking style.

- If you use transcription settings, pass an ISO-639-1 language hint (for example, `en`) when available to improve accuracy and latency.
- Validate your required languages with production-like audio before rollout.
- For broader language and locale references, see [Language and voice support for the Speech service](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support).

### Use existing realtime quickstarts with these models

Quickstart examples are given for each connection type on their respective documentation page:

- [Realtime API via WebSockets](realtime-audio-websockets.md)
- [Realtime API via WebRTC](realtime-audio-webrtc.md)
- [Realtime API via SIP](realtime-audio-sip.md)

## Prerequisites

Before you can use GPT real-time audio, you need:

- An Azure subscription - [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Microsoft Foundry resource - [Create a Microsoft Foundry resource](https://learn.microsoft.com/en-us/azure/ai-services/multi-service-resource?pivots=azportal) in one of the supported regions.
- An API key or Microsoft Entra ID credentials for authentication. For production applications, we recommend using [Microsoft Entra ID](https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/managed-identity) for enhanced security.
- A deployment of a GPT realtime model in a supported region as described in the supported modelssection in this article.
    - In the Microsoft Foundry portal, open your project and navigate to **Build** &gt; **Catalog** &gt; **Model Catalog**. Search for the model you want, and select **Deploy** on the model page.

## Session configuration

Often, the first event sent by the caller on a newly established `/realtime` session is a `session.update` payload. This event controls a wide set of input and output behavior, such as input transcription, turn detection and tools.

An example `session.update` that configures several aspects of the session, including tools, follows. All session parameters are optional and can be omitted if not needed.

```json
{
  "type": "session.update",
  "session": {
    "voice": "alloy",
    "instructions": "Your custom system instructions.",
    "input_audio_format": "pcm16",
    "input_audio_transcription": {
      "model": "<your-transcription-deployment-name>"
    },
    "turn_detection": {
      "type": "server_vad",
      "threshold": 0.5,
      "prefix_padding_ms": 300,
      "silence_duration_ms": 200,
      "create_response": true
    },
    "tools": []
  }
}
```

The server responds with a `session.updated` event to confirm the session configuration. More details can be found in the [session configuration article](realtime-audio-session-configuration.md).

## Conversation flow

A typical audio conversation follows these stages, from session startup to a completed response. The examples are abbreviated event excerpts, not complete payloads. Comments mark omitted fields, and each JSON object represents a separate event.

1. **Start and configure the session.** After the connection opens, the server sends `session.created`. Send `session.update` to change the configuration; the server confirms it with `session.updated`.

    ```jsonc
    // Server -> client
    {
      "type": "session.created"
      // Omitted in example: event_id and session
    }
    // Client -> server
    {
      "type": "session.update",
      "session": {
        "type": "realtime",
        "instructions": "Keep responses brief."
      }
    }
    // Server -> client
    {
      "type": "session.updated"
      // Omitted in example: event_id and session
    }
    ```
2. **Receive the default conversation.** The server creates a conversation automatically at session startup and sends `conversation.created`. You don't need to create it yourself. This event can arrive before the `session.updated` confirmation.

    ```jsonc
    {
      "type": "conversation.created",
      "conversation": {
        "id": "conv_123"
        // Other conversation fields omitted.
      }
      // event_id omitted.
    }
    ```
3. **Send input.** For WebSocket audio, send repeated `input_audio_buffer.append` events containing base64-encoded audio chunks in the configured input format. The server doesn't acknowledge each append event.

    ```jsonc
    {
      "type": "input_audio_buffer.append",
      "audio": "AAAAAA..."
    }
    ```

    The `audio` value shows only the first few encoded bytes. The `...` marks omitted audio and isn't part of a valid payload. With WebRTC, send audio through the audio transport instead. For text input, send `conversation.item.create` with an `input_text` content part.
4. **Commit the input and trigger a response.** With server voice activity detection (VAD), the server detects the end of speech and commits the audio buffer automatically. It also creates a response if `create_response` is enabled.

    Without VAD, send these two events in order:

    ```json
    { "type": "input_audio_buffer.commit" }
    { "type": "response.create" }
    ```

    The server confirms an audio commit with `input_audio_buffer.committed`. Conversation item events (`conversation.item.added` and `conversation.item.done`) identify the new user message. Text input doesn't use the audio buffer and always requires `response.create`. If VAD commits audio but automatic response creation is disabled, send `response.create` yourself. For configuration details, see [Voice activity detection and audio buffer](realtime-audio-session-configuration.md#voice-activity-detection-and-audio-buffer).
5. **Handle the streaming response.** The server sends `response.created`, followed by events containing incremental output.

    ```jsonc
    {
      "type": "response.created",
      "response": {
        "id": "resp_123",
        "status": "in_progress"
        // Other response fields omitted.
      }
      // event_id omitted.
    }
    {
      "type": "response.output_audio.delta",
      "delta": "AAAAAA..."
      // Audio truncated; event_id, response_id, item_id,
      // output_index, and content_index omitted.
    }
    ```

    Audio responses also include transcript updates through `response.output_audio_transcript.delta`. For text output, handle `response.output_text.delta` instead. Item and content-part events, such as `response.output_item.added` and `response.content_part.done`, mark the boundaries of the streamed output. To interrupt generation, send `response.cancel`. VAD can also interrupt a response automatically when configured to do so.
6. **Check the final result.** The server sends `response.done` when generation ends, including when a response is cancelled or fails. Check `response.status` rather than assuming success.

    ```jsonc
    {
      "type": "response.done",
      "response": {
        "id": "resp_123",
        "status": "completed"
        // Omitted: output (generated items, including text or transcripts),
        // usage (token counts and breakdowns), and other response fields.
      }
      // event_id omitted.
    }
    ```

    The full event includes the output items and token usage, but not the raw audio bytes. Collect audio from the delta events as they arrive.

### Text-in, text-out example conversation

The following diagram shows an example text conversation with manual response creation. Detailed documentation for each event type can be found in the [Realtime API reference](../realtime-audio-reference.md).

The `session.update` event in this example set `session.output_modalities` to `["text"]`.

[![Diagram of the Realtime API event flow for text session.](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/conversation-flow-text.png)](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/conversation-flow-text.png#lightbox)

### Audio-in, audio-out example conversation

The following diagram shows an example audio conversation with voice activity detection and automatic response creation. Detailed documentation for each event type can be found in the [Realtime API reference](../realtime-audio-reference.md).

The `session.update` event in this example configured the following:

- Set `session.output_modalities` to `["audio"]`.
- Set `session.audio.input.turn_detection.type` to `["server_vad"]`.
- Set `session.audio.input.turn_detection.create_response` to `true`.

[![Diagram of the Realtime API event flow for a VAD-enabled audio session.](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/conversation-flow-audio-voice-activity-detection.png)](https://learn.microsoft.com/en-us/azure/foundry/openai/media/how-to/real-time/conversation-flow-audio-voice-activity-detection.png#lightbox)

### Out-of-band responses

By default, responses generated during a session are added to the default conversation state. In some cases, you might want to generate responses outside the default conversation. This can be useful for generating multiple responses concurrently or for generating responses that don't affect the default conversation state. For example, you can limit the number of turns considered by the model when generating a response.

You can create out-of-band responses by setting the `response.conversation` field to the string `none` when creating a response with the `response.create` client event.

In the same `response.create` client event, you can also set the `response.metadata` field to help you identify which response is being generated for this client-sent event.

```json
{
  "type": "response.create",
  "response": {
    "conversation": "none",
    "metadata": {
      "topic": "world_capitals"
    },
    "modalities": ["text"],
    "prompt": "What is the capital/major city of France?"
  }
}
```

When the server responds with a `response.done` event, the response contains the metadata you provided. You can identify the corresponding response for the client-sent event via the `response.metadata` field.

Important

If you create any responses outside the default conversation, be sure to always check the `response.metadata` field to help you identify the corresponding response for the client-sent event. You should even check the `response.metadata` field for responses that are part of the default conversation. That way, you can ensure that you're handling the correct response for the client-sent event.

### Custom context for out-of-band responses

You can also construct a custom context that the model uses outside of the session's default conversation. To create a response with custom context, set the `conversation` field to `none` and provide the custom context in the `input` array. The `input` array can contain new inputs or references to existing conversation items.

```json
{
  "type": "response.create",
  "response": {
    "conversation": "none",
    "modalities": ["text"],
    "prompt": "What is the capital/major city of France?",
    "input": [
      {
        "type": "item_reference",
        "id": "existing_conversation_item_id"
      },
      {
        "type": "message",
        "role": "user",
        "content": [
          {
            "type": "input_text",
            "text": "The capital/major city of France is Paris."
          }
        ]
      }
    ]
  }
}
```

### Conversation sequence and items

You can have one active conversation per session. The conversation accumulates input signals until a response is started, either via a direct event by the caller or automatically by voice activity detection (VAD).

- The server `conversation.created` event is returned right after session creation.
- The client adds new items to the conversation with a `conversation.item.create` event.
- The server `conversation.item.created` event is returned when the client adds a new item to the conversation.

Optionally, the client can truncate or delete items in the conversation:

- The client truncates an earlier assistant audio message item with a `conversation.item.truncate` event.
- The server `conversation.item.truncated` event is returned to sync the client and server state.
- The client deletes an item in the conversation with a `conversation.item.delete` event.
- The server `conversation.item.deleted` event is returned to sync the client and server state.

### Response interruption

The client `response.cancel` event is used to cancel an in-progress response.

A user might want to interrupt the assistant's response or ask the assistant to stop talking. The server can produce audio faster than real-time. The client can send a `conversation.item.truncate` event to truncate the audio before it's played.

- The server's understanding of the audio with the client's playback is synchronized.
- Truncating audio deletes the server-side text transcript to ensure there isn't text in the context that the user doesn't know about.
- The server responds with a `conversation.item.truncated` event.

### Image input

The GPT real-time models support image input as part of the conversation. The model can ground responses in what the user is currently seeing. You can send images to the model as part of a conversation item. The model can then generate responses that reference the images.

The following example JSON body adds an image to the conversation:

```json
{
    "type": "conversation.item.create",
    "previous_item_id": null,
    "item": {
        "type": "message",
        "role": "user",
        "content": [
            {
                "type": "input_image",
                "image_url": "data:image/{format(example: png)};base64,{some_base64_image_bytes}"
            }
        ]
    }
}
```

## Available SDKs

There is official SDKs maintained by OpenAI for the following languages:

- Python: [PyPi openai](https://pypi.org/project/openai/)
- JavaScript and TypeScript: [npm openai](https://www.npmjs.com/package/openai)
- Go: [openai-go](https://github.com/openai/openai-go)
- .NET: [NuGet OpenAI](https://www.nuget.org/packages/OpenAI)
- Java: [openai-java](https://github.com/openai/openai-java)
- Ruby: [RubyGems openai](https://rubygems.org/gems/openai)

They are compatible with Azure OpenAI Realtime API. Usage examples are available through the [Realtime API via WebSockets](realtime-audio-websockets.md) documentation and in the [azure-openai-start repository](https://github.com/Azure-Samples/azure-openai-starter/).

## Troubleshooting

This section provides guidance for common issues when using the Realtime API.

### Authentication errors

If you're using keyless authentication (Microsoft Entra ID) and receive authentication errors:

- Verify the `AZURE_OPENAI_API_KEY` environment variable is **not set**. Keyless authentication fails if this variable exists.
- Confirm you've run `az login` to authenticate with Azure CLI.
- Check that your account has the `Cognitive Services OpenAI User` role assigned to the Azure OpenAI resource.

### Connection errors

| Error | Cause | Resolution |
| --- | --- | --- |
| WebSocket connection failed | Network or firewall blocking WebSocket connections | Ensure port 443 is open and check proxy settings. Verify your endpoint URL is correct. |
| 401 Unauthorized | Invalid or expired API key, or incorrect Microsoft Entra ID configuration | Regenerate your API key in the Azure portal, or verify your managed identity configuration. |
| 429 Too Many Requests | Rate limit exceeded | Implement exponential backoff retry logic. Check your [quota and limits](../quotas-limits.md). |
| Connection timeout | Network latency or server unavailability | Retry the connection. If using WebSocket, consider switching to WebRTC for lower latency. |

### Audio format issues

The Realtime API expects audio in a specific format. By default this format is:

- **Format**: PCM 16-bit (pcm16)
- **Channels**: Mono (single channel)
- **Sample rate**: 24kHz

If you experience audio quality issues or errors:

- Verify your audio is in the correct format before sending.
- When using JSON transport, ensure audio chunks are base64-encoded.
- Check that audio chunks aren't too large; send audio in small increments (recommended: 100ms chunks).

### Rate limit exceeded

If you receive rate limit errors:

- The Realtime API has specific quotas separate from chat completions.
- Check your current usage in the Azure portal under your Azure OpenAI resource.
- Implement exponential backoff for retry logic in your application.

For more information about quotas, see [Azure OpenAI quotas and limits](../quotas-limits.md).

### Session timeout

Realtime sessions have a maximum duration of **60 minutes**. To handle long interactions:

- Monitor the `session.created` event's `expires_at` field.
- Implement session renewal logic before timeout.
- Save conversation context to restore state in a new session.