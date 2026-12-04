# Stream a voice agent conversation's merged recording | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-endpoint-conversations-get-agent-conversation-audio-content

Agent Conversations

# Stream a voice agent conversation's merged recording

 `GET`  `/agents/{agent_name}/endpoint/protocols/voice/conversations/{conversation_id}/audio/content` 

Streams the whole-call merged stereo recording as a WAV (`audio/wav`) byte stream through the service (no SAS URL). This route serves Foundry-managed storage only. For bring-your-own-storage (BYOS) recordings the bytes are not proxied — the caller must download directly from customer storage using the `blob_uri` returned by the metadata route — so this route returns `409 Conflict` for BYOS recordings. While the conversation is `in_progress`, this route returns retriable `409 Conflict` with `error.code = recording_not_ready` and a `Retry-After` header when retry guidance is available. When the conversation is `failed`, it returns terminal `409 Conflict` with `error.code = recording_unavailable`. For a `completed` conversation, content is available subject to the existing BYOS behavior. A conversation without persisted audio (`store = false`) returns `404`.

## Path parameters

- `agent_name` `string` required

  The name of the agent.

- `conversation_id` `string` required

  The id of the conversation whose merged recording is streamed.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Responses

A streamed WAV (`audio/wav`) audio response. The bytes are streamed through the service; no SAS URL is returned.

### Body

`Content-Type: audio/wav`

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` required

  - `code` `string | null` required

  - `message` `string` required

  - `param` `string | null`

  - `type` `string`

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource`

    - `review_target` `string | null`

    - `error_type` `string | enum`

      Any of the following: 

      - `string`

      - `enum`

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string`

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer`

      - `message` `string` required

        The public continuation instruction.

  - `details` `OpenAI.Error[]`

    Additional errors that contributed to this failure.

  - `additionalInfo` `object`

    Additional structured information about the failure.

  - `debugInfo` `object`

    Diagnostic information supplied by the service for troubleshooting.

## Request

```
GET /agents/{agent_name}/endpoint/protocols/voice/conversations/{conversation_id}/audio/content HTTP/1.1
```

## Response

```
Status: 200
Content-Type: audio/wav
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```