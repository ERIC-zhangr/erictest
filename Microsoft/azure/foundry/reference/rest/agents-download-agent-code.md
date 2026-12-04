# Download agent code | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/agents-download-agent-code

Agents

# Download agent code

 `GET`  `/agents/{agent_name}/code:download` 

Downloads the code zip for a code-based hosted agent. Returns the previously-uploaded zip (`application/zip`).

If `agent_version` is supplied, returns that version's code zip; otherwise returns the latest version's code zip.

The SHA-256 digest of the returned bytes matches the `content_hash` on the resolved version's `code_configuration`.

## Path parameters

- `agent_name` `string` required

  The name of the agent.

## Query parameters

- `agent_version` `string`

  The version of the agent whose code zip should be downloaded. If omitted, the latest version's code zip is returned.

- `api-version` `string` required

  The API version to use for this operation.

## Responses

Response body for downloading a hosted agent's code zip. Body is the raw zip bytes; `Content-Type` declares `application/zip` so clients can route to a zip-aware handler. Streaming is preserved (`bytes` body) regardless of the content-type label.

### Headers

- `x-ms-agent-version` `string` required

  The version of the agent whose code zip is returned in the response body.

### Body

`Content-Type: application/zip`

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
GET /agents/{agent_name}/code:download HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/zip
```

```
Status: 4XX
Content-Type: application/json
```

```
Status: 5XX
Content-Type: application/json
```