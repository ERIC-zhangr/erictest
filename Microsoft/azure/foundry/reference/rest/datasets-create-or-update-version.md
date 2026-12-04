# Create or update a version | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/datasets-create-or-update-version

Datasets

# Create or update a version

 `PATCH`  `/datasets/{name}/versions/{version}` 

Create a new or update an existing DatasetVersion with the given version id

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Path parameters

- `name` `string` required

  The name of the resource

- `version` `string` required

  The specific version id of the DatasetVersion to create or update.

## Request Body

The DatasetVersion to create or update.

`Content-Type: application/merge-patch+json`

 One of the following: 

- `uri_file` `FileDatasetVersionUpdate`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_file`

- `uri_folder` `FolderDatasetVersionUpdate`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_folder`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

 One of the following: 

- `uri_file` `FileDatasetVersion`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_file`

- `uri_folder` `FolderDatasetVersion`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_folder`

The request has succeeded and a new resource has been created as a result.

### Body

`Content-Type: application/json`

 One of the following: 

- `uri_file` `FileDatasetVersion`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_file`

- `uri_folder` `FolderDatasetVersion`

  FileDatasetVersion Definition

  - `type` `enum` required

    Dataset type

    `uri_folder`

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
PATCH /datasets/{name}/versions/{version} HTTP/1.1
```

## Response

```
Status: 200
Content-Type: application/json
```

```
Status: 201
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