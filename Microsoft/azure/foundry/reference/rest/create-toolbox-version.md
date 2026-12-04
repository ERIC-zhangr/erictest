# Create a new version of a toolbox | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/create-toolbox-version

Toolboxes

# Create a new version of a toolbox

 `POST`  `/toolboxes/{name}/versions` 

Creates a new toolbox version, provisioning the toolbox itself if it does not already exist.

## Path parameters

- `name` `string` required

  The name of the toolbox. If the toolbox does not exist, it will be created.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

`Content-Type: application/json`

- `description` `string`

  A human-readable description of the toolbox.

- `metadata` `object`

  Arbitrary key-value metadata to associate with the toolbox.

  - `[key: string]` `string`

- `tools` `ToolboxTool[]` required

  The list of tools to include in this version.

- `skills` `ToolboxSkill[]`

  The list of skill sources to include in this version. A skill reference specifies a skill name and optionally a version. If version is omitted, the skill's default version is used.

- `policies` `ToolboxPolicies`

  Policy configuration for a toolbox, including content safety and other governance settings.

  - `rai_config` `RaiConfig`

    Configuration for Responsible AI (RAI) content filtering and safety features.

    - `rai_policy_name` `string` required

      The name of the RAI policy to apply.

    - `invocations_moderation` `RaiInvocationModeration`

      Declares where request/response text lives so content-safety guardrails can extract it.

      - `input_content_type` `string | enum`

        How an invocations request/response body is parsed to locate text for content-safety moderation.

         Any of the following: 

        - `string`

        - `enum`

          `json` `text`

      - `output_content_type` `string | enum`

        How an invocations request/response body is parsed to locate text for content-safety moderation.

         Any of the following: 

        - `string`

        - `enum`

          `json` `text`

      - `response_mode` `string | enum` required

        Author-declared response shape for the invocations protocol.

         Any of the following: 

        - `string`

        - `enum`

          `non_streaming` `streaming` `both`

      - `input_paths` `string[]`

        Path(s) to user text in the REQUEST body. Required when input\_content\_type is `json`.

      - `output_paths` `string[]`

        Path(s) to agent text in a NON-STREAMING response body. Required when response\_mode is non\_streaming/both and output\_content\_type is `json`.

      - `stream_selectors` `RaiSseTextSelector[]`

        One SSE event-&gt;field selector per event type carrying text. Required when response\_mode is streaming/both and output\_content\_type is `json`.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `metadata` `object | null` required

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string`

- `id` `string` required

  The unique identifier of the toolbox version.

- `name` `string` required

  The name of the toolbox.

- `version` `string` required

  The version identifier of the toolbox. Toolbox versions are immutable and every update creates a new version.

- `description` `string`

  A human-readable description of the toolbox.

- `created_at` `integer` required

  The Unix timestamp (seconds) when the toolbox version was created.

- `tools` `ToolboxTool[]` required

  The list of tools contained in this toolbox version.

- `skills` `ToolboxSkill[]`

  The list of skill sources included in this toolbox version.

- `policies` `ToolboxPolicies`

  Policy configuration for a toolbox, including content safety and other governance settings.

  - `rai_config` `RaiConfig`

    Configuration for Responsible AI (RAI) content filtering and safety features.

    - `rai_policy_name` `string` required

      The name of the RAI policy to apply.

    - `invocations_moderation` `RaiInvocationModeration`

      Declares where request/response text lives so content-safety guardrails can extract it.

      - `input_content_type` `string | enum`

        How an invocations request/response body is parsed to locate text for content-safety moderation.

         Any of the following: 

        - `string`

        - `enum`

          `json` `text`

      - `output_content_type` `string | enum`

        How an invocations request/response body is parsed to locate text for content-safety moderation.

         Any of the following: 

        - `string`

        - `enum`

          `json` `text`

      - `response_mode` `string | enum` required

        Author-declared response shape for the invocations protocol.

         Any of the following: 

        - `string`

        - `enum`

          `non_streaming` `streaming` `both`

      - `input_paths` `string[]`

        Path(s) to user text in the REQUEST body. Required when input\_content\_type is `json`.

      - `output_paths` `string[]`

        Path(s) to agent text in a NON-STREAMING response body. Required when response\_mode is non\_streaming/both and output\_content\_type is `json`.

      - `stream_selectors` `RaiSseTextSelector[]`

        One SSE event-&gt;field selector per event type carrying text. Required when response\_mode is streaming/both and output\_content\_type is `json`.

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
POST /toolboxes/{name}/versions HTTP/1.1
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