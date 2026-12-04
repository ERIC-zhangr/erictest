# Complete an upload | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/uploads-complete-upload

Uploads

# Complete an upload

 `POST`  `/openai/v1/uploads/{upload_id}/complete` 

Completes an upload from the supplied request.

## Path parameters

- `upload_id` `string` required

  The ID of the Upload.

## Request Body

The request body.

`Content-Type: application/json`

- `part_ids` `string[]` required

  The ordered list of Part IDs.

- `md5` `string`

  The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  The Upload unique identifier, which can be referenced in API endpoints.

- `created_at` `integer` required

  The Unix timestamp (in seconds) for when the Upload was created.

- `filename` `string` required

  The name of the file to be uploaded.

- `bytes` `integer` required

- `purpose` `string` required

  The intended purpose of the file. [Please refer here](https://developers.openai.com/api/reference/resources/files#%28resource%29%20files%20%3E%20%28model%29%20file_object%20%3E%20%28schema%29%20%3E%20%28property%29%20purpose) for acceptable values.

- `status` `enum` required

  The status of the Upload.

  `pending` `completed` `cancelled` `expired`

- `expires_at` `integer` required

  The Unix timestamp (in seconds) for when the Upload will expire.

- `object` `enum`

  The object type, which is always "upload".

  `upload`

- `file` `OpenAI.OpenAIFile | null`

  The ready File object after the Upload is completed.

  - `id` `string` required

    The file identifier, which can be referenced in the API endpoints.

  - `bytes` `integer | null` required

    The size of the file, in bytes. In a completed file upload response, this can be null when the file size is not yet available.

  - `created_at` `integer` required

    The Unix timestamp (in seconds) for when the file was created.

  - `expires_at` `integer`

    The Unix timestamp (in seconds) for when the file will expire. In a completed file upload response, this can be null when no expiry is set.

  - `filename` `string` required

    The name of the file.

  - `object` `enum` required

    The object type, which is always `file`.

    `file`

  - `purpose` `enum` required

    The intended purpose of the file. Supported values are `assistants`, `assistants_output`, `batch`, `batch_output`, `fine-tune`, `fine-tune-results`, `vision`, and `user_data`.

    `assistants` `assistants_output` `batch` `batch_output` `fine-tune` `fine-tune-results` `vision` `user_data`

  - `status` `enum` required

    Deprecated. The current status of the file, which can be either `uploaded`, `processed`, or `error`.

    `uploaded` `processed` `error`

  - `status_details` `string`

    Deprecated. For details on why a fine-tuning training file failed validation, see the `error` field on `fine_tuning.job`. Completed file upload responses can return null when these details are unset.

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
curl https://api.openai.com/v1/uploads/upload_abc123/complete
  -d '{
    "part_ids": ["part_def456", "part_ghi789"]
  }'
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const upload = await client.uploads.complete('upload_abc123', { part_ids: ['string'] });

console.log(upload.id);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
upload = client.uploads.complete(
    upload_id="upload_abc123",
    part_ids=["string"],
)
print(upload.id)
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
    upload, err := client.Uploads.Complete(
        context.TODO(),
        "upload_abc123",
        openai.UploadCompleteParams{
            PartIDs: []string{"string"},
        },
    )
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", upload.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.uploads.Upload;
import com.openai.models.uploads.UploadCompleteParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        UploadCompleteParams params = UploadCompleteParams.builder()
            .uploadId("upload_abc123")
            .addPartId("string")
            .build();
        Upload upload = client.uploads().complete(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

upload = openai.uploads.complete("upload_abc123", part_ids: ["string"])

puts(upload)
```

## Response

```json
{
  "id": "upload_abc123",
  "object": "upload",
  "bytes": 2147483648,
  "created_at": 1719184911,
  "filename": "training_examples.jsonl",
  "purpose": "fine-tune",
  "status": "completed",
  "expires_at": 1719127296,
  "file": {
    "id": "file-xyz321",
    "object": "file",
    "bytes": 2147483648,
    "created_at": 1719186911,
    "expires_at": 1719127296,
    "filename": "training_examples.jsonl",
    "purpose": "fine-tune",
  }
}
```