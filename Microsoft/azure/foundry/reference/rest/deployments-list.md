# List deployments | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/deployments-list

Deployments

# List deployments

 `GET`  `/deployments` 

Returns the deployed models available in the current project, optionally filtered by publisher, model name, or deployment type.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

- `modelPublisher` `string`

  Model publisher to filter models by

- `modelName` `string`

  Model name (the publisher specific name) to filter models by

- `deploymentType` `string | enum`

  Type of deployment to filter list by

   Any of the following: 

  - `string`

  - `enum`

    `ModelDeployment`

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

- `value` `Deployment[]` required

  The Deployment items on this page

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
GET /deployments HTTP/1.1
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