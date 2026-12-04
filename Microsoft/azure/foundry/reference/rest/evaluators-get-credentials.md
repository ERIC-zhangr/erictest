# Get evaluator credentials | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evaluators-get-credentials

Evaluators

# Get evaluator credentials

 `POST`  `/evaluators/{name}/versions/{version}/credentials` 

Retrieves SAS credentials for accessing the storage account associated with the specified evaluator version.

## Path parameters

- `name` `string` required

  The name path parameter.

- `version` `string` required

  The specific version id of the EvaluatorVersion to operate on.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

The credential request parameters

`Content-Type: application/json`

- `blob_uri` `string` required

  The blob URI for the evaluator storage. Example: `https://account.blob.core.windows.net:443/container`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `blobReference` `BlobReference` required

  Blob reference details.

  - `blobUri` `string` required

    Blob URI path for client to upload data. Example: `https://blob.windows.core.net/Container/Path`

  - `storageAccountArmId` `string` required

    ARM ID of the storage account to use.

  - `credential` `SasCredential` required

    SAS Credential definition

    - `sasUri` `string` required

      SAS uri

    - `type` `enum` required

      Type of credential

      `SAS`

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
POST /evaluators/{name}/versions/{version}/credentials HTTP/1.1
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