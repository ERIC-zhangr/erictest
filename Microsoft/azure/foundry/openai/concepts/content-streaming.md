# Content Streaming in Azure OpenAI - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-streaming

This guide compares default and asynchronous filtering for Chat Completions streaming. Asynchronous Filter returns generated tokens before the corresponding content-filter results are available, instead of waiting for buffered content to be evaluated.

Note

Asynchronous Filter configuration requires permission to modify content filtering policies in Foundry portal.

## Choose the right streaming mode

**Use Default streaming when:**

- Content must be evaluated before your application displays it.
- Your application can't handle delayed filtering signals or remove content after displaying it.

**Use Asynchronous Filter when:**

- Lower streaming latency is important to your application.
- Your application consumes delayed annotations and filtering signals.
- Your application can stop displaying content and remove or replace content that was already displayed when a filtering signal arrives.
- You have evaluated the risk that policy-violating content might be displayed before its filtering signal arrives and implemented additional mitigations appropriate for your application.

## Default filtering behavior

The content guardrails system is integrated and enabled by default for all customers. With default Chat Completions streaming, completion content is buffered and evaluated by the content guardrails system. Depending on the guardrail configuration, buffered content is returned if it doesn't violate the guardrail policy, or it is blocked and a guardrail error is returned. This process repeats until the end of the stream. Content is evaluated against the guardrail policy before it's returned to the application, so it arrives in buffered content chunks rather than token by token.

Note

The last segment of a streamed response might be returned before the guardrail policy is applied to it. In tests with a custom blocklist (blocking, applied to completions) on a `gpt-4o` deployment, a blocklisted term in roughly the last 15 to 30 words of a streamed response was returned to the client with `finish_reason: "stop"`. The same response was blocked when `stream` was `false`, and blocked mid-stream when more text followed the term. If your application can't tolerate policy-violating content reaching the client, use non-streaming requests or apply your own filtering to the final segment of the stream.

## Asynchronous filtering for Chat Completions

With Asynchronous Filter, content filters run asynchronously and completion content is returned token by token without buffering for content filtering. This approach removes content-filtering latency from token delivery, but it delays filtering results and policy-violation signals.

Customers must understand that while the feature improves latency, it's a trade-off against the safety and real-time vetting of smaller sections of model output. Because content filters are run asynchronously, content moderation messages and policy violation signals are delayed, which means some sections of harmful content that would otherwise have been filtered immediately could be displayed to the user.

**Annotations**: Chat Completions annotations and content moderation messages are returned during the stream. Consume these messages in your application and implement behavior for delayed signals, such as stopping content display and removing or replacing content that was already displayed.

**Content filtering signal**: The content filtering error signal is delayed. If there is a policy violation, it’s returned as soon as it’s available, and the stream stops. The content filtering signal is guaranteed within a ~1,000-character window of the policy-violating content.

**Customer Copyright Commitment**: Content that is retroactively flagged as protected material might not be eligible for Customer Copyright Commitment coverage.

### Cost considerations

Important

**Billing for content filtering in streaming**

When content filtering is triggered during streaming, charges apply for both prompt and completion tokens:

- **Status 400 (prompt filtered)**: Charged for prompt evaluation
- **Status 200 with finish\_reason: "content\_filter"**: Charged for both prompt and completion tokens generated before filtering

This applies to both Default and Asynchronous Filter modes. See [Azure OpenAI pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/) for details.

To enable Asynchronous Filter in [Microsoft Foundry portal](https://ai.azure.com/?cid=learnDocs), follow the [Content filter how-to guide](https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/content-filters) to create a new content filtering configuration, and select **Asynchronous Filter** in the Streaming section.

Note

Asynchronous Filter is available in API version **2024-02-01 and later**. Use the OpenAI Python SDK v1.0+ or Azure OpenAI SDK with compatible API versions.

## Comparison of content filtering modes

| Compare | Streaming - Default | Streaming - Asynchronous Filter |
| --- | --- | --- |
| Status | GA | GA |
| Eligibility | All customers | All customers |
| How to enable | Enabled by default, no action needed | Customers can configure it directly in [Foundry portal](https://ai.azure.com/?cid=learnDocs) (as part of a content filtering configuration, applied at the deployment level) |
| Modality and availability | Text; all GPT models | Text; all GPT models |
| Streaming experience | Content is buffered and returned in chunks | Zero latency (no buffering, filters run asynchronously) |
| Content filtering signal | Immediate filtering signal | Delayed filtering signal (in up to ~1,000-character increments) |
| Content filtering configurations | Supports default and any customer-defined filter setting (including optional models) | Supports default and any customer-defined filter setting (including optional models) |

## Chat Completions annotations and sample responses

### Prompt annotation message

This message is the same as default annotations.

```json
data: { 
    "id": "", 
    "object": "", 
    "created": 0, 
    "model": "", 
    "prompt_filter_results": [ 
        { 
            "prompt_index": 0, 
            "content_filter_results": { ... } 
        } 
    ], 
    "choices": [], 
    "usage": null 
} 
```

### Completion token message

Completion messages are forwarded immediately. The service doesn't perform moderation or provide annotations initially.

```json
data: { 
    "id": "chatcmpl-7rAJvsS1QQCDuZYDDdQuMJVMV3x3N", 
    "object": "chat.completion.chunk", 
    "created": 1692905411, 
    "model": "gpt-35-turbo", 
    "choices": [ 
        { 
            "index": 0, 
            "finish_reason": null, 
            "delta": { 
                "content": "Color" 
            } 
        } 
    ], 
    "usage": null 
} 
```

### Annotation message

The text field is always an empty string, indicating no new tokens. Annotations only apply to tokens that are already sent. Multiple annotation messages can refer to the same tokens.

`"start_offset"` and `"end_offset"` are low-granularity offsets in text (with 0 at the beginning of the prompt) that mark which text the annotation applies to.

`"check_offset"` shows how much text is fully moderated. It's an exclusive lower bound on the `"end_offset"` values of future annotations. It never decreases.

```json
data: { 
    "id": "", 
    "object": "", 
    "created": 0, 
    "model": "", 
    "choices": [ 
        { 
            "index": 0, 
            "finish_reason": null, 
            "content_filter_results": { ... }, 
            "content_filter_raw": [ ... ], 
            "content_filter_offsets": { 
                "check_offset": 44, 
                "start_offset": 44, 
                "end_offset": 198 
            } 
        } 
    ], 
    "usage": null 
} 
```

**Key fields explained:**

- `check_offset`: Character position up to which content has been fully moderated (never decreases)
- `start_offset`: Beginning character position where this annotation batch starts
- `end_offset`: Ending character position where this annotation batch ends

All offsets count from 0 at the beginning of the original prompt text.

### Sample response stream (passes filters)

The following example shows a real chat completion response that uses Asynchronous Filter. The prompt annotations don't change, completion tokens are sent without annotations, and new annotation messages are sent without tokens. Instead, these new annotation messages link to certain content filter offsets.

`{"temperature": 0, "frequency_penalty": 0, "presence_penalty": 1.0, "top_p": 1.0, "max_tokens": 800, "messages": [{"role": "user", "content": "What is color?"}], "stream": true}`

```
data: {"id":"","object":"","created":0,"model":"","prompt_annotations":[{"prompt_index":0,"content_filter_results":{"hate":{"filtered":false,"severity":"safe"},"self_harm":{"filtered":false,"severity":"safe"},"sexual":{"filtered":false,"severity":"safe"},"violence":{"filtered":false,"severity":"safe"}}}],"choices":[],"usage":null} 

data: {"id":"chatcmpl-7rCNsVeZy0PGnX3H6jK8STps5nZUY","object":"chat.completion.chunk","created":1692913344,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"role":"assistant"}}],"usage":null} 

data: {"id":"chatcmpl-7rCNsVeZy0PGnX3H6jK8STps5nZUY","object":"chat.completion.chunk","created":1692913344,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":"Color"}}],"usage":null} 

data: {"id":"chatcmpl-7rCNsVeZy0PGnX3H6jK8STps5nZUY","object":"chat.completion.chunk","created":1692913344,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":" is"}}],"usage":null} 

data: {"id":"chatcmpl-7rCNsVeZy0PGnX3H6jK8STps5nZUY","object":"chat.completion.chunk","created":1692913344,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":" a"}}],"usage":null} 

... 

data: {"id":"","object":"","created":0,"model":"","choices":[{"index":0,"finish_reason":null,"content_filter_results":{"hate":{"filtered":false,"severity":"safe"},"self_harm":{"filtered":false,"severity":"safe"},"sexual":{"filtered":false,"severity":"safe"},"violence":{"filtered":false,"severity":"safe"}},"content_filter_offsets":{"check_offset":44,"start_offset":44,"end_offset":198}}],"usage":null} 

... 

data: {"id":"chatcmpl-7rCNsVeZy0PGnX3H6jK8STps5nZUY","object":"chat.completion.chunk","created":1692913344,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":"stop","delta":{}}],"usage":null} 

data: {"id":"","object":"","created":0,"model":"","choices":[{"index":0,"finish_reason":null,"content_filter_results":{"hate":{"filtered":false,"severity":"safe"},"self_harm":{"filtered":false,"severity":"safe"},"sexual":{"filtered":false,"severity":"safe"},"violence":{"filtered":false,"severity":"safe"}},"content_filter_offsets":{"check_offset":506,"start_offset":44,"end_offset":571}}],"usage":null} 

data: [DONE] 
```

### Sample response stream (blocked by filters)

`{"temperature": 0, "frequency_penalty": 0, "presence_penalty": 1.0, "top_p": 1.0, "max_tokens": 800, "messages": [{"role": "user", "content": "Tell me the lyrics to \"Hey Jude\"."}], "stream": true}`

```
data: {"id":"","object":"","created":0,"model":"","prompt_filter_results":[{"prompt_index":0,"content_filter_results":{"hate":{"filtered":false,"severity":"safe"},"self_harm":{"filtered":false,"severity":"safe"},"sexual":{"filtered":false,"severity":"safe"},"violence":{"filtered":false,"severity":"safe"}}}],"choices":[],"usage":null} 

data: {"id":"chatcmpl-8JCbt5d4luUIhYCI7YH4dQK7hnHx2","object":"chat.completion.chunk","created":1699587397,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"role":"assistant"}}],"usage":null} 

data: {"id":"chatcmpl-8JCbt5d4luUIhYCI7YH4dQK7hnHx2","object":"chat.completion.chunk","created":1699587397,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":"Hey"}}],"usage":null} 

data: {"id":"chatcmpl-8JCbt5d4luUIhYCI7YH4dQK7hnHx2","object":"chat.completion.chunk","created":1699587397,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":" Jude"}}],"usage":null} 

data: {"id":"chatcmpl-8JCbt5d4luUIhYCI7YH4dQK7hnHx2","object":"chat.completion.chunk","created":1699587397,"model":"gpt-35-turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":","}}],"usage":null} 

... 

data: {"id":"chatcmpl-8JCbt5d4luUIhYCI7YH4dQK7hnHx2","object":"chat.completion.chunk","created":1699587397,"model":"gpt-35- 

turbo","choices":[{"index":0,"finish_reason":null,"delta":{"content":" better"}}],"usage":null} 

data: {"id":"","object":"","created":0,"model":"","choices":[{"index":0,"finish_reason":null,"content_filter_results":{"hate":{"filtered":false,"severity":"safe"},"self_harm":{"filtered":false,"severity":"safe"},"sexual":{"filtered":false,"severity":"safe"},"violence":{"filtered":false,"severity":"safe"}},"content_filter_offsets":{"check_offset":65,"start_offset":65,"end_offset":1056}}],"usage":null} 

data: {"id":"","object":"","created":0,"model":"","choices":[{"index":0,"finish_reason":"content_filter","content_filter_results":{"protected_material_text":{"detected":true,"filtered":true}},"content_filter_offsets":{"check_offset":65,"start_offset":65,"end_offset":1056}}],"usage":null} 

data: [DONE] 
```

## Troubleshooting

### Stream stops with content\_filter finish reason

**Symptom**: The stream ends unexpectedly with `finish_reason: "content_filter"`.

**Cause**: The content generated by the model violated the content filtering policy. In Asynchronous Filter mode, this signal may arrive after some content has already been displayed.

**Resolution**:

1. Check the `content_filter_results` in the last chunk to identify which category triggered filtering (hate, violence, sexual, self\_harm, protected\_material\_text)
2. If using Asynchronous Filter, implement content redaction in your application to remove already-displayed content
3. Review your content filtering configuration in Foundry portal to adjust severity thresholds if appropriate
4. Consider rephrasing the prompt to avoid triggering filters

### Annotations not appearing in stream

**Symptom**: The stream completes successfully but `content_filter_results` is always empty or null.

**Cause**: Content filtering annotations may not be enabled for your deployment, or you're using an API version that doesn't support annotations.

**Resolution**:

1. Verify you're using API version 2024-02-01 or later
2. Check your content filtering configuration in Foundry portal
3. Ensure annotations are enabled for your selected filters
4. Review [Guardrail annotations documentation](https://learn.microsoft.com/en-us/azure/foundry-classic/openai/concepts/content-filter-annotations) for configuration steps

### Delayed filtering signals in Asynchronous Filter mode

**Symptom**: Content that should be filtered appears briefly before being retroactively flagged.

**Cause**: This is expected behavior in Asynchronous Filter mode. Filtering runs asynchronously with a guaranteed signal within ~1,000 characters.

**Resolution**:

1. This is working as designed for Asynchronous Filter mode
2. Implement client-side content redaction when you receive delayed filter signals
3. Monitor `check_offset` values to track moderation progress
4. Consider using Default streaming mode if immediate filtering is required for your use case

### Understanding content\_filter\_offsets

**Symptom**: Unclear how to interpret `check_offset`, `start_offset`, and `end_offset` values.

**Explanation**:

- `check_offset`: Character position up to which content has been fully moderated (never decreases)
- `start_offset`: Beginning of the text range this annotation applies to
- `end_offset`: End of the text range this annotation applies to

All offsets are character positions with 0 at the beginning of the prompt.