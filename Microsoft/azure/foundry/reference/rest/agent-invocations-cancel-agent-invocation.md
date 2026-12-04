# Cancel an agent invocation | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agent-invocations-cancel-agent-invocation

Agent Invocations

# Cancel an agent invocation

 `POST`  `/agents/{agent_name}/endpoint/protocols/invocations/{invocation_id}/cancel` 

Cancels an invocation. Returns 404 if the agent does not support this operation or if the invocation ID is not found.

## Path parameters

- `agent_name` `string` required

  The name of the agent.

- `invocation_id` `string` required

  The unique identifier of the invocation to cancel.

## Header parameters

- `x-ms-user-identity` `string`

  Opaque per-user identity string used to scope endpoint-scoped data to a specific end user. The caller must have the `agents/endpoints/UserIdentityImpersonation/action` RBAC permission.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

Optional request body.

`Content-Type: */*`

## Responses

The request has succeeded.

### Headers

- `x-agent-session-id` `string` required

  Session ID for this invocation. Returns the session ID associated with the invocation.

### Body

`Content-Type: */*`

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
POST /agents/{agent_name}/endpoint/protocols/invocations/{invocation_id}/cancel HTTP/1.1
```

## Response

```
Status: 200
Content-Type: */*
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```