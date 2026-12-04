# List campaign validation errors | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/telephony-campaigns-list-validation-errors

TelephonyCampaigns

# List campaign validation errors

 `GET`  `/agents/{agent_name}/telephony_campaigns/{campaign_name}/validation_errors` 

Lists current-round row validation errors. Results may be partial during preparation; an empty page does not establish success. Execution errors are in CallJobs; non-row failures are in Campaign.error.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

## Path parameters

- `agent_name` `string` required

  Owning Agent; never overridden in recipient inputs.

- `campaign_name` `string` required

  Campaign name. Deleting returns 409 campaign\_deleting; absent/deleted returns 404.

## Query parameters

- `limit` `integer`

  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

- `after` `string`

  Opaque last\_id bound to scope/filters/order; error cursors also bind instance/round/snapshot and survive cancel, not replacement. Exclusive with before; invalid tokens return 400 invalid\_cursor.

- `before` `string`

  Opaque first\_id for backward paging with unchanged scope/filters/order; exclusive with after.

- `order` `enum`

  Sort invalid rows by their original row\_number.

  `asc` `desc`

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Headers

- `Cache-Control` `enum` required

  Prevents caches from treating the control token as a validator for changing progress.

  `no-store`

### Body

`Content-Type: application/json`

- `data` `TelephonyCampaignValidationError[]` required

  The requested list of items.

- `has_more` `boolean` required

  A value indicating whether there are additional values available not captured in this list.

- `first_id` `string`

  Opaque cursor for the first returned item; absent when empty.

- `last_id` `string`

  Opaque cursor for the last returned item; absent when empty. Deletion/name reuse does not move its original sort boundary.

- `agent_version` `string`

  Pinned Agent version used for preparation, shared by all errors on the page.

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
GET /agents/{agent_name}/telephony_campaigns/{campaign_name}/validation_errors HTTP/1.1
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