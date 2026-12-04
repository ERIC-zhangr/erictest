# List schedule runs | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/schedules-list-runs

Schedules

# List schedule runs

 `GET`  `/schedules/{id}/runs` 

Returns schedule runs that match the supplied filters.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

- `type` `string | enum`

  Filter by the type of schedule.

   Any of the following: 

  - `string`

  - `enum`

    `Evaluation` `Insight`

- `enabled` `boolean`

  Filter by the enabled status.

## Path parameters

- `id` `string` required

  Identifier of the schedule.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `Schedules=V1Preview`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `value` `ScheduleRun[]` required

  The ScheduleRun items on this page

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
GET /schedules/{id}/runs HTTP/1.1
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