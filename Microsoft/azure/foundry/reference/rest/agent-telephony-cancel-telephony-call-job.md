# Cancel an outbound telephony call job | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-telephony-cancel-telephony-call-job

Agent Telephony

# Cancel an outbound telephony call job

 `POST`  `/agents/{agent_name}/telephony_call_jobs/{call_job_id}:cancel` 

Cancels future attempts using If-Match; completion may be asynchronous. New cancellation after connection returns 409 and lets the active call finish. Cancelling a SIP call job requires the `VoiceAgents=V1Preview` opt-in.

## Header parameters

- `Foundry-Features` `enum`

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

- `If-Match` `string` required

  The entity tag returned by the latest read. The request fails if the resource changed since that read.

## Path parameters

- `agent_name` `string` required

  The name of the voice agent that owns the call job.

- `call_job_id` `string` required

  The service-generated identifier of the call job to cancel.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Responses

The request has succeeded.

### Headers

- `ETag` `string` required

  The current call-job entity tag. Send it in If-Match when requesting cancellation.

### Body

`Content-Type: application/json`

- `destination` `phone_number | teams | sip` required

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

- `connection_name` `string` required

  Same-project Twilio, ACS/Teams Phone extensibility or SipOutbound connection; no inbound binding needed. SIP requires CustomKeys and a DNS target, revalidated before dialing, not a connectivity guarantee.

- `purpose` `string`

  An optional customer-declared purpose for placing the call.

- `structured_inputs` `object`

  Agent/greeting inputs, including nested JSON and null. Agent schemas, required fields and defaults apply.

- `schedule` `TelephonyCallJobSchedule`

  The optional execution window for a direct outbound call.

  - `not_before` `integer`

  - `expires_at` `integer`

- `id` `string` required

  A service-generated durable outbound call-job identifier.

- `agent_name` `string` required

  The name of the voice agent used at execution time.

- `status` `string | enum` required

  The lifecycle status of a durable outbound call job.

   Any of the following: 

  - `string`

  - `enum`

    `accepted` `waiting_for_schedule` `queued` `dispatching` `in_progress` `waiting_for_retry` `cancellation_requested` `completed` `blocked` `expired` `failed` `cancelled`

- `cancellation` `TelephonyCallJobCancellation`

  A cancellation request recorded for an outbound call job.

  - `requested_by` `string` required

    The authenticated principal that requested cancellation.

  - `mode` `string` required

    The cancellation mode applied to the call job.

  - `requested_at` `integer` required

  - `revision` `integer` required

    The call-job revision at which cancellation was recorded.

- `retry_policy` `fixed_interval` required

  The retry policy for one durable outbound call intent. `max_attempts` includes the first attempt. Strategy-specific settings are defined by the derived policy.

   One of the following: 

  - `fixed_interval` `FixedIntervalRetryPolicy`

    Shared direct-call/Campaign retry policy. Omission means one attempt; CallJobs return max\_attempts=1 and interval=0 seconds.

    - `type` `enum` required

      The fixed-interval retry strategy.

      `fixed_interval`

    - `interval` `integer` required

      A duration encoded as an integer number of seconds.

- `attempt_count` `integer` required

  The number of provider attempts created so far.

- `next_attempt_at` `integer`

- `terminal_reason` `string | enum`

  Known terminal reasons for an overall outbound call job, which can span multiple provider attempts. These are distinct from individual call lifecycle reasons. Additional string codes may be returned.

   Any of the following: 

  - `string`

  - `enum`

    `no_answer` `no_answer_timeout` `answer_failed` `bridge_cancelled` `bridge_failed` `voice_session_configuration_invalid` `connection_project_mismatch` `outbound_connection_changed` `outbound_connection_unavailable` `telephony_binding_invalid` `telephony_binding_not_found` `telephony_binding_inactive` `telephony_binding_changed` `campaign_not_found` `campaign_cancelled` `campaign_completed` `campaign_failed` `origination_fence_not_recorded` `origination_reconciliation_timeout` `cancellation_reconciliation_timeout` `provider_callback_timeout_cancellation_reconciliation_timeout`

- `revision` `integer` required

  The monotonically increasing optimistic-concurrency revision.

- `created_at` `integer` required

- `updated_at` `integer` required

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

- `campaign_name` `string`

  Immutable customer-chosen Campaign name within a project and Agent.

The request has been accepted for processing, but processing has not yet completed.

### Headers

- `ETag` `string` required

  The current call-job entity tag. Send it in If-Match when requesting cancellation.

- `Location` `string` required

  The URI for reading the accepted call-job resource and its execution status.

- `Retry-After` `integer` required

  Suggested delay in seconds before reading the call-job resource again.

### Body

`Content-Type: application/json`

- `destination` `phone_number | teams | sip` required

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

- `connection_name` `string` required

  Same-project Twilio, ACS/Teams Phone extensibility or SipOutbound connection; no inbound binding needed. SIP requires CustomKeys and a DNS target, revalidated before dialing, not a connectivity guarantee.

- `purpose` `string`

  An optional customer-declared purpose for placing the call.

- `structured_inputs` `object`

  Agent/greeting inputs, including nested JSON and null. Agent schemas, required fields and defaults apply.

- `schedule` `TelephonyCallJobSchedule`

  The optional execution window for a direct outbound call.

  - `not_before` `integer`

  - `expires_at` `integer`

- `id` `string` required

  A service-generated durable outbound call-job identifier.

- `agent_name` `string` required

  The name of the voice agent used at execution time.

- `status` `string | enum` required

  The lifecycle status of a durable outbound call job.

   Any of the following: 

  - `string`

  - `enum`

    `accepted` `waiting_for_schedule` `queued` `dispatching` `in_progress` `waiting_for_retry` `cancellation_requested` `completed` `blocked` `expired` `failed` `cancelled`

- `cancellation` `TelephonyCallJobCancellation`

  A cancellation request recorded for an outbound call job.

  - `requested_by` `string` required

    The authenticated principal that requested cancellation.

  - `mode` `string` required

    The cancellation mode applied to the call job.

  - `requested_at` `integer` required

  - `revision` `integer` required

    The call-job revision at which cancellation was recorded.

- `retry_policy` `fixed_interval` required

  The retry policy for one durable outbound call intent. `max_attempts` includes the first attempt. Strategy-specific settings are defined by the derived policy.

   One of the following: 

  - `fixed_interval` `FixedIntervalRetryPolicy`

    Shared direct-call/Campaign retry policy. Omission means one attempt; CallJobs return max\_attempts=1 and interval=0 seconds.

    - `type` `enum` required

      The fixed-interval retry strategy.

      `fixed_interval`

    - `interval` `integer` required

      A duration encoded as an integer number of seconds.

- `attempt_count` `integer` required

  The number of provider attempts created so far.

- `next_attempt_at` `integer`

- `terminal_reason` `string | enum`

  Known terminal reasons for an overall outbound call job, which can span multiple provider attempts. These are distinct from individual call lifecycle reasons. Additional string codes may be returned.

   Any of the following: 

  - `string`

  - `enum`

    `no_answer` `no_answer_timeout` `answer_failed` `bridge_cancelled` `bridge_failed` `voice_session_configuration_invalid` `connection_project_mismatch` `outbound_connection_changed` `outbound_connection_unavailable` `telephony_binding_invalid` `telephony_binding_not_found` `telephony_binding_inactive` `telephony_binding_changed` `campaign_not_found` `campaign_cancelled` `campaign_completed` `campaign_failed` `origination_fence_not_recorded` `origination_reconciliation_timeout` `cancellation_reconciliation_timeout` `provider_callback_timeout_cancellation_reconciliation_timeout`

- `revision` `integer` required

  The monotonically increasing optimistic-concurrency revision.

- `created_at` `integer` required

- `updated_at` `integer` required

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

- `campaign_name` `string`

  Immutable customer-chosen Campaign name within a project and Agent.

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
POST /agents/{agent_name}/telephony_call_jobs/{call_job_id}:cancel HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/json
```

```
Status: 202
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