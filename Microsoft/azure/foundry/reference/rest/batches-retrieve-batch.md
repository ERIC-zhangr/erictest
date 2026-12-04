# Get a batch | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/batches-retrieve-batch

Batch

# Get a batch

 `GET`  `/openai/v1/batches/{batch_id}` 

Retrieves a batch by its identifier.

## Path parameters

- `batch_id` `string` required

  The ID of the batch to retrieve.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

- `object` `enum` required

  The object type, which is always `batch`.

  `batch`

- `endpoint` `string` required

  The OpenAI API endpoint used by the batch.

- `model` `string`

  Model ID used to process the batch, like `gpt-6-astra`. OpenAI offers a wide range of models with different capabilities, performance characteristics, and price points. Refer to the [model guide](https://developers.openai.com/api/docs/models) to browse and compare available models.

- `errors` `OpenAI.BatchErrors | null`

  - `object` `string`

  - `data` `OpenAI.BatchError[]`

- `input_file_id` `string` required

  The ID of the input file for the batch.

- `completion_window` `string` required

  The time frame within which the batch should be processed.

- `status` `enum` required

  The current status of the batch.

  `validating` `failed` `in_progress` `finalizing` `completed` `expired` `cancelling` `cancelled`

- `output_file_id` `string | null`

  The ID of the file containing the outputs of successfully executed requests.

- `error_file_id` `string | null`

  The ID of the file containing the outputs of requests with errors.

- `created_at` `integer` required

  The Unix timestamp (in seconds) for when the batch was created.

- `in_progress_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch started processing.

- `expires_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch will expire.

- `finalizing_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch started finalizing.

- `completed_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch was completed.

- `failed_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch failed.

- `expired_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch expired.

- `cancelling_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch started cancelling.

- `cancelled_at` `integer | null`

  The Unix timestamp (in seconds) for when the batch was cancelled.

- `request_counts` `OpenAI.BatchRequestCounts`

  The request counts for different statuses within the batch.

  - `total` `integer` required

  - `completed` `integer` required

  - `failed` `integer` required

- `usage` `OpenAI.BatchUsage`

  - `input_tokens` `integer` required

  - `input_tokens_details` `OpenAI.BatchUsageInputTokensDetails` required

    - `cached_tokens` `integer` required

  - `output_tokens` `integer` required

  - `output_tokens_details` `OpenAI.BatchUsageOutputTokensDetails` required

    - `reasoning_tokens` `integer` required

  - `total_tokens` `integer` required

- `metadata` `OpenAI.Metadata | null`

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string`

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
curl https://api.openai.com/v1/batches/batch_abc123 \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
batch = client.batches.retrieve(
    "batch_id",
)
print(batch.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const batch = await openai.batches.retrieve("batch_abc123");

  console.log(batch);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const batch = await client.batches.retrieve('batch_id');

console.log(batch.id);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    batch, err := client.Batches.Get(context.TODO(), "batch_id")
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", batch.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.batches.Batch;
import com.openai.models.batches.BatchRetrieveParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        Batch batch = client.batches().retrieve("batch_id");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

batch = openai.batches.retrieve("batch_id")

puts(batch)
```

## Response

```json
{
  "id": "batch_abc123",
  "object": "batch",
  "endpoint": "/v1/completions",
  "errors": null,
  "input_file_id": "file-abc123",
  "completion_window": "24h",
  "status": "completed",
  "output_file_id": "file-cvaTdG",
  "error_file_id": "file-HOWS94",
  "created_at": 1711471533,
  "in_progress_at": 1711471538,
  "expires_at": 1711557933,
  "finalizing_at": 1711493133,
  "completed_at": 1711493163,
  "failed_at": null,
  "expired_at": null,
  "cancelling_at": null,
  "cancelled_at": null,
  "request_counts": {
    "total": 100,
    "completed": 95,
    "failed": 5
  },
  "metadata": {
    "customer_id": "user_123456789",
    "batch_description": "Nightly eval job",
  }
}
```