# List evaluation rules | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evaluation-rules-list

Evaluation Rules

# List evaluation rules

 `GET`  `/evaluationrules` 

Returns the evaluation rules configured for the project, including scheduled trace and dataset evaluations, optionally filtered by action type, agent name, or enabled state.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

- `actionType` `string | enum`

  Filter by action type. When omitted, rules of all action types are returned.

   Any of the following: 

  - `string`

  - `enum`

    `continuousEvaluation` `humanEvaluationPreview` `traceEvaluation` `datasetEvaluation`

- `agentName` `string`

  Filter by the agent name.

- `enabled` `boolean`

  Filter by the enabled status.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `value` `EvaluationRule[]` required

  The EvaluationRule items on this page

- `nextLink` `string`

  The link to the next page of items

Client error

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

### Body

`Content-Type: application/json`

- `error` `Azure.Core.Foundations.Error` required

  The error object.

  - `code` `string` required

    One of a server-defined set of error codes.

  - `message` `string` required

    A human-readable representation of the error.

  - `target` `string`

    The target of the error.

  - `details` `Azure.Core.Foundations.Error[]`

    An array of details about specific errors that led to this reported error.

  - `innererror` `Azure.Core.Foundations.InnerError`

    An object containing more specific information about the error. As per Azure REST API guidelines - https://aka.ms/AzureRestApiGuidelines#handling-errors.

    - `code` `string`

      One of a server-defined set of error codes.

    - `innererror` `Azure.Core.Foundations.InnerError`

Server error

### Headers

- `x-ms-error-code` `string`

  String error code indicating what went wrong.

### Body

`Content-Type: application/json`

- `error` `Azure.Core.Foundations.Error` required

  The error object.

  - `code` `string` required

    One of a server-defined set of error codes.

  - `message` `string` required

    A human-readable representation of the error.

  - `target` `string`

    The target of the error.

  - `details` `Azure.Core.Foundations.Error[]`

    An array of details about specific errors that led to this reported error.

  - `innererror` `Azure.Core.Foundations.InnerError`

    An object containing more specific information about the error. As per Azure REST API guidelines - https://aka.ms/AzureRestApiGuidelines#handling-errors.

    - `code` `string`

      One of a server-defined set of error codes.

    - `innererror` `Azure.Core.Foundations.InnerError`

## Request

```
GET /evaluationrules HTTP/1.1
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