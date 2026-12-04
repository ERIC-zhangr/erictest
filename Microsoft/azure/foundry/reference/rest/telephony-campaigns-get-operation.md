# Get a campaign operation | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/telephony-campaigns-get-operation

TelephonyCampaigns

# Get a campaign operation

 `GET`  `/agents/{agent_name}/telephony_campaigns/{campaign_name}/operations/{operation_id}` 

Gets the initiating operation's status. PUT/cancel pollers finish with a guarded Campaign GET; deletion completes without a resource result.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

## Path parameters

- `agent_name` `string` required

  Owning Agent.

- `campaign_name` `string` required

  Immutable Campaign name.

- `operation_id` `string` required

  Operation-Id from the initiating response. Saved project/Agent authorization still applies after resource deletion.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Headers

- `Retry-After` `integer`

  Recommended number of seconds to wait before polling again.

- `Cache-Control` `enum` required

  Prevents caches from treating the control token as a validator for changing progress.

  `no-store`

### Body

`Content-Type: application/json`

- `id` `string` required

  Server-assigned unique identifier.

- `status` `string | enum` required

  Extensible status values shared by Foundry jobs.

   Any of the following: 

  - `string`

  - `enum`

    `queued` `in_progress` `succeeded` `failed` `cancelled` `skipped`

- `error` `OpenAI.Error`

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

- `kind` `string | enum` required

  Kind of asynchronous work associated with a Campaign.

   Any of the following: 

  - `string`

  - `enum`

    `validation` `cancel` `delete`

- `created_at` `integer` required

- `finished_at` `integer`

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
GET /agents/{agent_name}/telephony_campaigns/{campaign_name}/operations/{operation_id} HTTP/1.1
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