# List evaluation runs | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evals-list-runs

Evals

# List evaluation runs

 `GET`  `/openai/v1/evals/{eval_id}/runs` 

Returns a page of runs for the specified evaluation. Results can be filtered by run status and paged by using `after` and `limit`.

## Path parameters

- `eval_id` `string` required

  The identifier of the evaluation whose runs to list.

## Query parameters

- `after` `string`

  The identifier of the last item from the previous page. Use this value to retrieve the next page.

- `limit` `integer`

  The maximum number of items to return. The default is 20.

- `order` `enum`

  The order in which to return items by timestamp. Use `asc` for ascending order or `desc` for descending order. The default is `asc`.

  `asc` `desc`

- `status` `enum`

  Filter evaluation runs by status. Accepted values are `queued`, `in_progress`, `completed`, `canceled`, and `failed`.

  `queued` `in_progress` `completed` `canceled` `failed`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `data` `EvalRun[]` required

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
GET /openai/v1/evals/{eval_id}/runs HTTP/1.1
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