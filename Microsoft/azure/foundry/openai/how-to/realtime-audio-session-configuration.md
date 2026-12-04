# Configure your GPT Realtime API session - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio-session-configuration

Realtime API sessions can be configured by sending a session configuration as part of a `session.update` message once connectivity is established. WebRTC sessions can additionally be configured through the session object passed in the request body during session creation.

An example session configuration looks like this:

```json
{
  "type": "realtime",
  "output_modalities": ["audio"],
  "audio": {
    "input": {
      "format": {
        "type": "audio/pcm",
        "rate": 24000
      },
      "turn_detection": {
        "type": "server_vad",
        "threshold": 0.5,
        "prefix_padding_ms": 300,
        "silence_duration_ms": 200,
        "create_response": true
      }
    },
    "output": {
      "format": {
        "type": "audio/pcm",
        "rate": 24000
      },
      "voice": "alloy"
    }
  },
  "tools": []
}
```

## Modalities

Realtime API supports `text` and `audio` as output modalities. Only one of the two can be enabled at a time. By default Realtime API sessions are configured to use `audio`.

Depending on the configured output, Realtime API will emit different response events. Sessions with `text` use `response.output_text.delta` events to emit new text, while `audio` sessions will produce `response.output_audio.delta` and `response.output_audio_transcript.delta` events.

The input is not affected by this configuration, making it possible to build an audio-in text-out (or text-in audio out) service.

## Voice activity detection and audio buffer

Realtime API collects audio in an input audio buffer on the server. Audio sessions can use voice activity detection (VAD) to detect speech and automatically commit the input audio buffer and create a response.

This behavior can be configured through the `session.audio.input.turn_detection` object.

### No VAD

VAD can be disabled by setting:

```json
"turn_detection": null
```

Without turn detection, audio is appended to the audio buffer but never used automatically. To commit the audio buffer, an `input_audio_buffer.commit` has to be sent by the client, which is confirmed by the server with a `input_audio_buffer.commited` response. The audio buffer can also be cleared by sending `input_audio_buffer.clear`.

Committing the audio buffer will trigger transcription, but will not trigger an automatic response. To create a response the client will need to send a `response.create` message after committing audio.

### Server VAD

Server VAD uses a volume threshold to detect voice activity in the appended audio. Here is an example configuration of Server VAD with default values:

```json
"turn_detection": {
  "type": "server_vad",
  "create_response": true,
  "interrupt_response": true,
  "prefix_padding_ms": 300,
  "silence_duration_ms": 500,
  "threshold": 0.5
}
```

Setting `create_response` to `true` will instruct the server to automatically create a response after a detected speech segment ends. The `interrupt_response` value determines whether newly detected speech should cancel an ongoing response.

Several detection parameters can be adjusted to finetune how audio segments are detected as speech:

- `prefix_padding_ms` - Amount of audio that is included before the detected speech
- `silence_duration_ms` - Silence duration that is required to end activity detection
- `threshold` - Activation threshold (0.0 to 1.0)

### Semantic VAD

Semantic VAD uses a server-side semantic model to determine when a user is done speaking based on the content of their speech. It is configured in a similar manner to Semantic VAD:

```json
"turn_detection": {
  "type": "semantic_vad",
  "create_response": true,
  "interrupt_response": true,
  "eagerness": "auto"
}
```

Setting `create_response` to `true` will instruct the server to automatically create a response after a detected speech segment ends. The `interrupt_response` value determines whether newly detected speech should cancel an ongoing response.

To configure the eagerness of the model to respond, the `eagerness` value can be set to one of `low`, `medium`, `high` or `auto`. Higher eagerness means, that the model will respond more quickly, but is also more likely to cut the user off.

## Tools and MCP

The session configuration allows passing tools and MCP servers to Realtime API which may be used by the model.

### Custom function tool

An example configuration for a function tool which allows the model to look up the weather may looks like this:

```json
{
  "type": "function",
  "name": "get_weather",
  "description": "Get the current weather for a city.",
  "parameters": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "The city to look up."
      }
    },
    "required": ["city"],
    "additionalProperties": false
  }
}
```

The model calls this custom function by emitting an `response.output_item.done` event with `item.type` equal to `function_call`.

```json
{
  "type": "response.output_item.done",
  "response_id": "[REDACTED]",
  "output_index": 0,
  "item": {
    "id": "item_123",
    "object": "realtime.item",
    "type": "function_call",
    "status": "completed",
    "name": "get_weather",
    "call_id": "call_123",
    "arguments": "{\"city\":\"Seattle\"}"
  }
}
```

After receiving said event, the client should create a new conversation item with the function call output.

```json
{
  "type": "conversation.item.create",
  "item": {
    "type": "function_call_output",
    "call_id": "call_123",
    "output": "{\"city\":\"Seattle\",\"temperature_c\":12,\"conditions\":\"rainy\"}"
  }
}
```

Followed up by a request for a new response:

```json
{
  "type": "response.create"
}
```

### MCP tool

To enable MCP support in a Realtime API session, provide the URL of a remote MCP server in your session configuration. This allows the API service to automatically manage tool calls on your behalf.

You can easily enhance your agent's functionality by specifying a different MCP server in the session configuration—any tools available on that server will be accessible immediately.

The following example JSON tool body sets up an MCP server:

```json
{
  "type": "mcp",
  "server_label": "stripe",
  "server_url": "https://mcp.stripe.com",
  "authorization": "{access_token}",
  "require_approval": "never"
}
```