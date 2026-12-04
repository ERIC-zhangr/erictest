# List telephony campaigns | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/telephony-campaigns-list

TelephonyCampaigns

# List telephony campaigns

 `GET`  `/agents/{agent_name}/telephony_campaigns` 

Lists the Agent's Campaigns without inline recipients. Filters are live views, not snapshots.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

## Path parameters

- `agent_name` `string` required

  Owning Agent; never overridden in recipient inputs.

## Query parameters

- `limit` `integer`

  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

- `order` `enum`

  Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and`desc` for descending order.

  `asc` `desc`

- `after` `string`

  Opaque last\_id bound to scope/filters/order; error cursors also bind instance/round/snapshot and survive cancel, not replacement. Exclusive with before; invalid tokens return 400 invalid\_cursor.

- `before` `string`

  Opaque first\_id for backward paging with unchanged scope/filters/order; exclusive with after.

- `status` `string | enum`

  Filter by Campaign business state.

   Any of the following: 

  - `string`

  - `enum`

    `validating` `running` `cancelling` `completed` `failed` `cancelled` `deleting`

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Headers

- `Cache-Control` `enum` required

  Progress-bearing list responses are not cacheable.

  `no-store`

### Body

`Content-Type: application/json`

- `data` `TelephonyCampaign[]` required

  The requested list of items.

- `has_more` `boolean` required

  A value indicating whether there are additional values available not captured in this list.

- `first_id` `string`

  Opaque cursor for the first returned item; absent when empty.

- `last_id` `string`

  Opaque cursor for the last returned item; absent when empty. Deletion/name reuse does not move its original sort boundary.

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
GET /agents/{agent_name}/telephony_campaigns HTTP/1.1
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