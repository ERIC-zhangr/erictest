# Get a telephony campaign | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/telephony-campaigns-get

TelephonyCampaigns

# Get a telephony campaign

 `GET`  `/agents/{agent_name}/telephony_campaigns/{campaign_name}` 

Gets Campaign configuration and execution state without inline recipients. Absent or deleted Campaigns return 404.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

## Path parameters

- `agent_name` `string` required

  Owning Agent; never overridden in recipient inputs.

- `campaign_name` `string` required

  Immutable Campaign name.

## Query parameters

- `operation_id` `string`

  Original response's Operation-Id guards its instance/round and survives same-round actions. Replacement/name reuse: 409 campaign\_operation\_mismatch; missing/expired/wrong-scope operation: 404.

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

- `connection_name` `string` required

  Human-readable name of the provider connection in the current project.

- `source` `phone_number | teams | sip` required

  Shared source, recipient and transfer address. Connections validate each role before dialing; unsupported types fail. New types may be added.

   One of the following: 

  - `phone_number` `PhoneNumber`

    Phone-number address used by supported source and destination roles.

    - `type` `enum` required

      The phone-number address type.

      `phone_number`

    - `value` `string` required

      E.164 phone number.

  - `teams` `TeamsAddress`

    Teams source/transfer identity, validated by role and provider. Not supported for outbound recipients.

    - `type` `enum` required

      The Microsoft Teams address type.

      `teams`

    - `value` `string` required

      Source: nonempty resource-account GUID. Transfer: user/resource-account GUID or 28:orgid:{guid}.

  - `sip` `SipAddress`

    SIP/SIPS transfer address, subject to provider validation. SIP outbound sources and recipients use phone\_number, not SIP URIs.

    - `type` `enum` required

      The SIP address type.

      `sip`

    - `value` `string` required

      The SIP or SIPS URI to call.

- `recipient_dataset` `DatasetReference`

  Reference to a Foundry Dataset in the current project. Consuming operations define supported Dataset kinds and resolution behavior.

  - `name` `string` required

    Dataset name.

  - `version` `string`

    Optional Dataset version. Omit to select latest when the consuming operation resolves the reference.

- `schedule` `immediate | scheduled | recipient`

  Creation authorizes dialing; every scheduling mode waits for successful preparation.

   One of the following: 

  - `immediate` `ImmediateSchedule`

    Dispatch automatically as soon as preparation succeeds and capacity permits.

    - `type` `enum` required

      Identifies immediate scheduling after successful preparation.

      `immediate`

  - `scheduled` `AtTimeSchedule`

    Uses one earliest dispatch time for all recipients. Past times are allowed; preparation must still succeed.

    - `type` `enum` required

      Identifies scheduling with one common earliest dispatch time.

      `scheduled`

    - `scheduled_at` `integer` required

  - `recipient` `PerRecipientSchedule`

    Uses each recipient's scheduled\_at: RFC 3339 with timezone in Datasets, Unix seconds for inline recipients.

    - `type` `enum` required

      Identifies scheduling with a separate earliest dispatch time for each recipient.

      `recipient`

- `retry_policy` `fixed_interval`

  The retry policy for one durable outbound call intent. `max_attempts` includes the first attempt. Strategy-specific settings are defined by the derived policy.

   One of the following: 

  - `fixed_interval` `FixedIntervalRetryPolicy`

    Shared direct-call/Campaign retry policy. Omission means one attempt; CallJobs return max\_attempts=1 and interval=0 seconds.

    - `type` `enum` required

      The fixed-interval retry strategy.

      `fixed_interval`

    - `interval` `integer` required

      A duration encoded as an integer number of seconds.

- `status` `string | enum` required

  Campaign execution state, separate from preparation/cancel/delete LROs. All recipients terminal means completed, not necessarily successful.

   Any of the following: 

  - `string`

  - `enum`

    `validating` `running` `cancelling` `completed` `failed` `cancelled` `deleting`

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

- `name` `string` required

  Immutable customer-chosen Campaign name within a project and Agent.

- `created_at` `integer` required

- `updated_at` `integer` required

- `etag` `string` required

  The ETag (or entity tag) HTTP response header is an identifier for a specific version of a resource. It lets caches be more efficient and save bandwidth, as a web server does not need to resend a full response if the content was not changed. It is a string of ASCII characters placed between double quotes, like "675af34563dc-tr34".

- `operation_id` `string` required

  Latest accepted action, for discovery only. Poll the initiating response's Operation-Id/Operation-Location instead.

- `finished_at` `integer`

- `locked_agent_version` `string`

  Latest Agent version pinned once per preparation and shared by retries/calls. Omitted until resolved; replacement clears it. Unavailable pins fail without fallback.

- `progress` `TelephonyCampaignProgress` required

  Recipient execution counts, zero until preparation succeeds; then mutually exclusive and summing to total\_recipients.

  - `total_recipients` `integer`

    Total input rows, including invalid rows. Omitted until known; never an estimate.

  - `pending` `integer` required

    Recipients waiting for their schedule, capacity or retry after preparation has completed.

  - `active` `integer` required

    Recipients with a durable origination reservation or unresolved provider attempt, including dispatching before a call ID is received.

  - `completed` `integer` required

    Recipients whose CallJob completed; not proof of business success.

  - `failed` `integer` required

    Recipients whose CallJob exhausted retries or failed.

  - `cancelled` `integer` required

    Recipients cancelled before completion. Does not include dispatch-window expiry.

  - `expired` `integer` required

    Recipients whose dispatch deadline elapsed before a new attempt could start.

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
GET /agents/{agent_name}/telephony_campaigns/{campaign_name} HTTP/1.1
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