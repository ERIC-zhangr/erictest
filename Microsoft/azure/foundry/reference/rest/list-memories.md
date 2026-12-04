# List memory items | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/list-memories

Memory Stores

# List memory items

 `POST`  `/memory_stores/{name}/items:list` 

Returns memory items from the specified memory store.

## Header parameters

- `Foundry-Features` `enum` required

  A feature flag opt-in required when using preview operations or modifying persisted preview resources.

  `MemoryStores=V1Preview`

## Path parameters

- `name` `string` required

  The name of the memory store.

## Query parameters

- `kind` `string | enum`

  The kind of the memory item.

   Any of the following: 

  - `string`

  - `enum`

    `user_profile` `chat_summary` `procedural`

- `limit` `integer`

  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

- `order` `enum`

  Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and`desc` for descending order.

  `asc` `desc`

- `after` `string`

  A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include after=obj\_foo in order to fetch the next page of the list.

- `before` `string`

  A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include before=obj\_foo in order to fetch the previous page of the list.

- `api-version` `string` required

  The API version to use for this operation.

## Request Body

`Content-Type: application/json`

- `scope` `string` required

  The namespace that logically groups and isolates memories, such as a user ID.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `data` `MemoryItem[]` required

  The requested list of items.

- `first_id` `string`

  The first ID represented in this list.

- `last_id` `string`

  The last ID represented in this list.

- `has_more` `boolean` required

  A value indicating whether there are additional values available not captured in this list.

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
POST /memory_stores/{name}/items:list HTTP/1.1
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