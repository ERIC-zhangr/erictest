# List connections | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/connections-list

Connections

# List connections

 `GET`  `/connections` 

Returns the connections available in the current project, optionally filtered by type or default status.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

- `connectionType` `string | enum`

  Lists connections of this specific type

   Any of the following: 

  - `string`

  - `enum`

    `AzureOpenAI` `AzureBlob` `AzureStorageAccount` `CognitiveSearch` `CosmosDB` `ApiKey` `AppConfig` `AppInsights` `CustomKeys` `RemoteTool_Preview` `OpenAPI` `RemoteA2A`

- `defaultConnection` `boolean`

  Lists connections that are default connections

## Header parameters

- `x-ms-client-request-id` `string`

  An opaque, globally-unique, client-generated string identifier for the request.

## Responses

The request has succeeded.

### Headers

- `x-ms-client-request-id` `string`

  An opaque, globally-unique, client-generated string identifier for the request.

### Body

`Content-Type: application/json`

- `value` `Connection[]` required

  The Connection items on this page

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
GET /connections HTTP/1.1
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