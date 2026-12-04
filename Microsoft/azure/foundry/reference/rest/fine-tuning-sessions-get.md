# Get a fine-tuning session | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/fine-tuning-sessions-get

FineTuningSessions

# Get a fine-tuning session

 `GET`  `/fine_tuning/sessions/{sessionId}` 

Get information about a specific fine-tuning session.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `FineTuningSessions=V1Preview`

## Path parameters

- `sessionId` `string` required

  Identifier of the fine-tuning session to retrieve.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `session_id` `string` required

  Unique identifier for this fine-tuning session.

- `type` `string | enum` required

  Fine-tuning session type.

   Any of the following: 

  - `string`

  - `enum`

    `training`

- `status` `string | enum` required

  Lifecycle status of a fine-tuning session. Uses the canonical fine-tuning job vocabulary for steady states and includes the initial created state returned during session creation.

   Any of the following: 

  - `string`

  - `enum`

    `created` `queued` `running` `succeeded` `failed`

- `model_data` `SessionFineTuning.FineTuningSessionModelData` required

  Nested model sub-object within a session response.

  - `base_model` `string` required

    Base model used by the session.

  - `lora_config` `SessionFineTuning.LoRAConfig | null`

    LoRA adapter configuration, when the model uses an adapter.

    - `rank` `integer` required

      Number of LoRA rank dimensions required by the service.

    - `alpha` `number`

      LoRA scaling factor (effective scale = alpha / rank). If omitted, the service defaults to 32.0.

    - `seed` `integer`

      Seed for LoRA weight initialisation. If omitted, the service picks a random seed and echoes it back.

    - `freeze_vision_tower` `boolean`

      Whether to freeze the vision tower during training. If omitted, the service defaults to true.

    - `freeze_multi_modal_projector` `boolean`

      Whether to freeze the multimodal projector during training. If omitted, the service defaults to true.

  - `model_name` `string | null`

    Name of the model associated with the session, when available.

Client error

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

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

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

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
GET /fine_tuning/sessions/{sessionId} HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/json
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```