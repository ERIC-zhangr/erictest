# Create a fine-tuning session | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/fine-tuning-sessions-create

FineTuningSessions

# Create a fine-tuning session

 `POST`  `/fine_tuning/sessions` 

Create a new fine-tuning session and allocate it to a GPU engine. The response contains a single session identifier and a request identifier to poll for session initialization.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `FineTuningSessions=V1Preview`

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

Configuration of the fine-tuning session to create.

`Content-Type: application/json`

- `type` `string | enum` required

  Fine-tuning session type.

   Any of the following: 

  - `string`

  - `enum`

    `training`

- `base_model` `string` required

  Base model to use for the new training session.

- `lora_config` `SessionFineTuning.LoRAConfig` required

  LoRA adapter configuration. If optional settings are omitted, the service applies the defaults described below.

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

- `user_metadata` `object | null`

  Caller-provided metadata whose values can be any JSON value.

- `from_checkpoint` `SessionFineTuning.FineTuningFromCheckpoint | null`

  Training checkpoint to load while initializing the session, when provided.

  - `source_session_id` `string` required

    Identifier of the session containing the source training checkpoint.

  - `checkpoint_id` `string` required

    Identifier of the training checkpoint within the source session.

- `training_type` `string | enum`

  Training tiers available for fine-tuning sessions.

   Any of the following: 

  - `string`

  - `enum`

    `GlobalStandard` `DatazoneStandard` `DeveloperTier`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `session_id` `string` required

  Identifier of the newly created fine-tuning session.

- `type` `string | enum` required

  Fine-tuning session type.

   Any of the following: 

  - `string`

  - `enum`

    `training`

- `base_model` `string` required

  Base model used by the session.

- `lora_config` `SessionFineTuning.LoRAConfig` required

  LoRA adapter configuration. If optional settings are omitted, the service applies the defaults described below.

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

- `status` `string | enum` required

  Lifecycle status of a fine-tuning session. Uses the canonical fine-tuning job vocabulary for steady states and includes the initial created state returned during session creation.

   Any of the following: 

  - `string`

  - `enum`

    `created` `queued` `running` `succeeded` `failed`

- `request_id` `string` required

  Request identifier used to poll for session initialization.

- `info_message` `string | null`

  Informational message associated with session creation, when available.

- `warning_message` `string | null`

  Warning associated with session creation, when available.

- `user_metadata` `object | null`

  Caller-provided metadata associated with the session.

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
POST /fine_tuning/sessions HTTP/1.1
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