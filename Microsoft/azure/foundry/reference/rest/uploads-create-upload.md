# Create an upload | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/uploads-create-upload

Uploads

# Create an upload

 `POST`  `/openai/v1/uploads` 

Creates an upload from the supplied request.

## Request Body

The request body.

`Content-Type: application/json`

- `filename` `string` required

  The name of the file to upload.

- `purpose` `enum` required

  The intended purpose of the uploaded file. See the [documentation on File purposes](https://developers.openai.com/api/reference/resources/files/methods/create#%28resource%29%20files%20%3E%20%28method%29%20create%20%3E%20%28params%29%200%20%3E%20%28param%29%20purpose%20%3E%20%28schema%29).

  `assistants` `batch` `fine-tune` `vision`

- `bytes` `integer` required

- `mime_type` `string` required

  The MIME type of the file. This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.

- `expires_after` `OpenAI.FileExpirationAfter`

  The expiration policy for a file. By default, files with `purpose=batch` expire after 30 days and all other files are persisted until they are manually deleted.

  - `anchor` `enum` required

    Anchor timestamp after which the expiration policy applies. Supported anchors: `created_at`.

    `created_at`

  - `seconds` `integer` required

    The number of seconds after the anchor time that the file will expire. Must be between 3600 (1 hour) and 2592000 (30 days).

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
curl https://api.openai.com/v1/uploads \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "purpose": "fine-tune",
    "filename": "training_examples.jsonl",
    "bytes": 2147483648,
    "mime_type": "text/jsonl",
    "expires_after": {
      "anchor": "created_at",
      "seconds": 3600
    }
  }'
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const upload = await client.uploads.create({
  bytes: 0,
  filename: 'filename',
  mime_type: 'mime_type',
  purpose: 'assistants',
});

console.log(upload.id);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
upload = client.uploads.create(
    bytes=0,
    filename="filename",
    mime_type="mime_type",
    purpose="assistants",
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
    upload, err := client.Uploads.New(context.TODO(), openai.UploadNewParams{
        Bytes:    0,
        Filename: "filename",
        MimeType: "mime_type",
        Purpose:  openai.FilePurposeAssistants,
    })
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
import com.openai.models.files.FilePurpose;
import com.openai.models.uploads.Upload;
import com.openai.models.uploads.UploadCreateParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        UploadCreateParams params = UploadCreateParams.builder()
            .bytes(0L)
            .filename("filename")
            .mimeType("mime_type")
            .purpose(FilePurpose.ASSISTANTS)
            .build();
        Upload upload = client.uploads().create(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

upload = openai.uploads.create(bytes: 0, filename: "filename", mime_type: "mime_type", purpose: :assistants)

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
  "status": "pending",
  "expires_at": 1719127296
}
```