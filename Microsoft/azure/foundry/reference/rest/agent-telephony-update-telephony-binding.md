# Update an agent telephony binding | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-telephony-update-telephony-binding

Agent Telephony

# Update an agent telephony binding

 `PATCH`  `/agents/{agent_name}/telephony/bindings/{binding_id}` 

Updates a telephony binding owned by the voice agent named in the path. Updating a SIP binding requires the `VoiceAgents=V1Preview` opt-in.

## Header parameters

- `Foundry-Features` `enum`

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `VoiceAgents=V1Preview`

- `If-Match` `string` required

  The entity tag returned by the latest read. The request fails if the resource changed since that read.

## Path parameters

- `agent_name` `string` required

  The name of the voice agent that owns the binding.

- `binding_id` `string` required

  The service-generated binding identifier.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

The binding properties to update.

`Content-Type: application/merge-patch+json`

- `label` `string | null`

  Replacement label: omit to preserve, null/blank to clear. Trimmed before length validation.

- `connection_name` `string`

  Replacement same-project connection for Teams or SIP (SipInbound only); immutable for Twilio. Null/blank names are invalid.

- `phone_number` `string | null`

  Teams/SIP display number, not SIP routing. Omit to preserve; null/empty/blank clears. Unsupported for Twilio.

- `allowed_calling_numbers` `SipAllowedCallingNumber[]`

  SIP caller restrictions: omit to preserve, [] to clear; null is invalid. Network restrictions belong to the connection.

## Responses

The request has succeeded.

### Headers

- `ETag` `string` required

  The entity tag to send in the `If-Match` header when updating or deleting the binding.

### Body

`Content-Type: application/json`

 One of the following: 

- `teams_phone_extensibility` `TeamsPhoneExtensibilityTelephonyBinding`

  A Microsoft Teams Phone extensibility binding owned by a voice agent.

  - `provider` `enum` required

    The Microsoft Teams Phone extensibility provider.

    `teams_phone_extensibility`

  - `phone_number` `string`

    The optional display phone number for the Teams resource account.

  - `resource_account_object_id` `string` required

    Universally Unique Identifier

- `twilio` `TwilioTelephonyBinding`

  A Twilio binding owned by a voice agent.

  - `provider` `enum` required

    The Twilio provider.

    `twilio`

  - `phone_number` `string` required

    The Twilio E.164 phone number.

- `sip` `SipTelephonyBinding`

  Inbound binding using a same-project SipInbound connection for authentication/network restrictions. Creation does not prove regional runtime readiness.

  - `provider` `enum` required

    The SIP provider.

    `sip`

  - `phone_number` `string`

    Optional display metadata, not a routing key or E.164-constrained destination.

  - `allowed_calling_numbers` `SipAllowedCallingNumber[]`

    Exact E.164 caller numbers or restricted anchored patterns, validated by the service. Omit or use [] for no restriction.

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
PATCH /agents/{agent_name}/telephony/bindings/{binding_id} HTTP/1.1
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