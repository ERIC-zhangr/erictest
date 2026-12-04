# Delete an evaluation | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/evals-delete-eval

Evals

# Delete an evaluation

 `DELETE`  `/openai/v1/evals/{eval_id}` 

Deletes an evaluation and its associated data.

This operation cannot be undone.

## Path parameters

- `eval_id` `string` required

  The identifier of the evaluation to delete.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `object` `enum` required

  The object type. Always `eval.deleted`.

  `eval.deleted`

- `eval_id` `string` required

  The identifier of the deleted evaluation.

- `deleted` `boolean` required

  Whether the evaluation was deleted.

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

```curl
curl https://api.openai.com/v1/evals/eval_abc123 \
  -X DELETE \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
eval = client.evals.delete(
    "eval_id",
)
print(eval.eval_id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

const deleted = await openai.evals.delete("eval_abc123");
console.log(deleted);
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const _eval = await client.evals.delete('eval_id');

console.log(_eval.eval_id);
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.evals.EvalDeleteParams;
import com.openai.models.evals.EvalDeleteResponse;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        EvalDeleteResponse eval = client.evals().delete("eval_id");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

eval_ = openai.evals.delete("eval_id")

puts(eval_)
```

## Response

```json
{
  "object": "eval.deleted",
  "deleted": true,
  "eval_id": "eval_abc123"
}
```