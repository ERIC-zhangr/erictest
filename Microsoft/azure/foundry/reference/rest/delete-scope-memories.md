# Delete memories by scope | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/delete-scope-memories

Memory Stores

# Delete memories by scope

 `POST`  `/memory_stores/{name}:delete_scope` 

Deletes all memories in the specified memory store that are associated with the provided scope.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `MemoryStores=V1Preview`

## Path parameters

- `name` `string` required

  The name of the memory store.

## Query parameters

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

`Content-Type: application/json`

- `scope` `string` required

  The namespace that logically groups and isolates memories to delete, such as a user ID.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `object` `enum` required

  The object type. Always 'memory\_store.scope.deleted'.

  `memory_store.scope.deleted`

- `name` `string` required

  The name of the memory store.

- `scope` `string` required

  The scope from which memories were deleted.

- `deleted` `boolean` required

  Whether the deletion operation was successful.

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
POST /memory_stores/{name}:delete_scope HTTP/1.1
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