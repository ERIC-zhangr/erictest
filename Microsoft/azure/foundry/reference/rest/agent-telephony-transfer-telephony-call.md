# Transfer an active agent telephony call | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-telephony-transfer-telephony-call

Agent Telephony

# Transfer an active agent telephony call

 `POST`  `/agents/{agent_name}/telephony/calls/{call_id}:transfer` 

Transfers an active inbound call to a configured target for the voice agent named in the path. Transferring a SIP call requires the `VoiceAgents=V1Preview` opt-in.

## Header parameters

- `Foundry-Features` `enum`

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

## Path parameters

- `agent_name` `string` required

  The name of the voice agent that owns the active call.

- `call_id` `string` required

  The service-generated call identifier.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

`Content-Type: application/json`

- `target` `string` required

  The unique name of a telephony transfer target.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  A service-generated telephony call identifier.

- `provider` `string | enum` required

  A telephony provider supported by an agent binding. Known values are stable; additional values may be added over time.

   Any of the following: 

  - `string`

  - `enum`

    `teams_phone_extensibility` `twilio` `sip`

- `provider_call_id` `string`

  The provider-assigned call identifier, when available.

- `caller_number` `string`

  The caller's phone number, when supplied by the provider.

- `provider_number` `string`

  The Teams Phone extensibility or Twilio number that received the call.

- `status` `string | enum` required

  The lifecycle status of an inbound telephony call.

   Any of the following: 

  - `string`

  - `enum`

    `in_progress` `success` `failed`

- `phase` `string | enum` required

  The provider-neutral phase reached by an inbound telephony call.

   Any of the following: 

  - `string`

  - `enum`

    `received` `validated` `admitted` `answering` `answered` `media_connected` `agent_session_ready` `bridging` `managing` `completed` `rejected` `failed`

- `started_at` `integer` required

- `answered_at` `integer`

- `media_connected_at` `integer`

- `agent_session_ready_at` `integer`

- `ended_at` `integer`

- `duration_ms` `integer`

  A duration encoded as an integer number of milliseconds.

- `end_reason` `string | enum`

  Known service-generated reasons that one telephony call ended, rather than reasons for an overall outbound call job. Additional string codes may be returned.

   Any of the following: 

  - `string`

  - `enum`

    `invalid_webhook_payload` `webhook_validation_failed` `binding_not_found` `binding_suspended` `admission_rejected` `admission_check_failed` `route_agent_mismatch` `invalid_binding_configuration` `credential_resolution_failed` `provider_resource_mismatch` `endpoint_resolution_failed` `ingress_setup_failed` `live_call_conflict` `live_call_persistence_failed` `answer_failed` `provider_disconnected` `provider_busy` `provider_no_answer` `provider_cancelled` `provider_failed` `provider_stream_error` `provider_stream_stopped` `agent_session_connect_failed` `media_stream_ended` `bridge_cancelled` `bridge_failed` `managed_hangup` `managed_transfer` `manage_hangup_failed` `manage_transfer_failed`

- `provider_status_code` `integer`

  The provider status code associated with the terminal result.

- `provider_sub_code` `integer`

  The provider subcode associated with the terminal result.

- `provider_message` `string`

  The provider message associated with the terminal result.

- `timing` `TelephonyCallTiming` required

  Detailed provider-neutral timing for an inbound telephony call.

  - `received_at` `integer`

  - `validated_at` `integer`

  - `admitted_at` `integer`

  - `answer_requested_at` `integer`

  - `answered_at` `integer`

  - `media_connected_at` `integer`

  - `agent_session_ready_at` `integer`

  - `first_caller_audio_at` `integer`

  - `first_agent_audio_at` `integer`

  - `ended_at` `integer`

  - `duration_basis` `string | enum`

    The timestamp used as the basis for call duration.

     Any of the following: 

    - `string`

    - `enum`

      `answered` `received`

  - `timestamp_source` `string | enum` required

    The source of a telephony lifecycle timestamp.

     Any of the following: 

    - `string`

    - `enum`

      `provider` `gateway` `derived`

- `trace` `TelephonyCallTrace`

  Correlation from a durable telephony call record to its customer-facing Foundry trace.

  - `status` `string | enum` required

    The availability status of a customer-facing telephony call trace.

     Any of the following: 

    - `string`

    - `enum`

      `pending` `emitting` `available` `not_recorded` `not_applicable` `failed`

  - `trace_id` `string`

    The W3C trace identifier, when a trace was recorded.

  - `root_span_id` `string`

    The root span identifier, when a trace was recorded.

  - `conversation_id` `string`

    The voice-agent conversation identifier, when a conversation was created.

  - `mode` `string | enum`

    The mode used to expose a telephony call as a customer-facing Foundry trace.

     Any of the following: 

    - `string`

    - `enum`

      `live` `post_call`

- `events` `TelephonyCallLifecycleEvent[]` required

  The lifecycle timeline.

- `events_truncated` `boolean` required

  Whether older lifecycle events were omitted from the timeline.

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
POST /agents/{agent_name}/telephony/calls/{call_id}:transfer HTTP/1.1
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