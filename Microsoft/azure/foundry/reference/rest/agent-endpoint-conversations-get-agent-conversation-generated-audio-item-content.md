# Stream a voice agent conversation item's generated audio | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-endpoint-conversations-get-agent-conversation-generated-audio-item-content

Agent Conversations

# Stream a voice agent conversation item's generated audio

 `GET`  `/agents/{agent_name}/endpoint/protocols/voice/conversations/{conversation_id}/items/{item_id}/audio/generated/content` 

Streams a conversation item's generated audio as a WAV (`audio/wav`) byte stream through the service. This subordinate artifact exists only when playback was interrupted and the service rendered more audio than the listener heard, including when the response ends as cancelled. This route serves Foundry-managed storage only. For bring-your-own-storage (BYOS) recordings the bytes are not proxied, so this route returns `409 Conflict`. Returns `404` when the conversation or item was not persisted, or when no generated audio exists beyond the heard segment.

## Path parameters

- `agent_name` `string` required

  The name of the agent.

- `conversation_id` `string` required

  The id of the conversation that contains the item.

- `item_id` `string` required

  The id of the conversation item whose generated audio is streamed.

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
GET /agents/{agent_name}/endpoint/protocols/voice/conversations/{conversation_id}/items/{item_id}/audio/generated/content HTTP/1.1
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