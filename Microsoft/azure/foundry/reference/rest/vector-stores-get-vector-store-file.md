# Get a vector store file | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/vector-stores-get-vector-store-file

Vector stores

# Get a vector store file

 `GET`  `/openai/v1/vector_stores/{vector_store_id}/files/{file_id}` 

Retrieves a vector store file by its identifier.

## Path parameters

- `vector_store_id` `string` required

  The ID of the vector store that the file belongs to.

- `file_id` `string` required

  The ID of the file being retrieved.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  The identifier, which can be referenced in API endpoints.

- `object` `enum` required

  The object type, which is always `vector_store.file`.

  `vector_store.file`

- `usage_bytes` `integer` required

- `created_at` `integer` required

  The Unix timestamp (in seconds) for when the vector store file was created.

- `vector_store_id` `string` required

  The ID of the [vector store](https://developers.openai.com/api/reference/resources/vector_stores) that the [File](https://developers.openai.com/api/reference/resources/files) is attached to.

- `status` `enum` required

  The status of the vector store file, which can be either `in_progress`, `completed`, `cancelled`, or `failed`. The status `completed` indicates that the vector store file is ready for use.

  `in_progress` `completed` `cancelled` `failed`

- `last_error` `OpenAI.VectorStoreFileObjectLastError | null` required

  - `code` `enum` required

    `server_error` `unsupported_file` `invalid_file`

  - `message` `string` required

- `attributes` `OpenAI.VectorStoreFileAttributes | null`

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters, booleans, or numbers.

  - `[key: string]` `string | OpenAI.numeric | boolean`

    Any of the following: 

    - `string`

    - `number`

    - `boolean`

- `chunking_strategy` `static | other`

  The strategy used to chunk the file.

   One of the following: 

  - `static` `OpenAI.StaticChunkingStrategyResponseParam`

    - `type` `enum` required

      Always `static`.

      `static`

    - `static` `OpenAI.StaticChunkingStrategy` required

      - `max_chunk_size_tokens` `integer` required

      - `chunk_overlap_tokens` `integer` required

  - `other` `OpenAI.OtherChunkingStrategyResponseParam`

    This is returned when the chunking strategy is unknown. Typically, this is because the file was indexed before the `chunking_strategy` concept was introduced in the API.

    - `type` `enum` required

      Always `other`.

      `other`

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
curl https://api.openai.com/v1/vector_stores/vs_abc123/files/file-abc123 \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "OpenAI-Beta: assistants=v2"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
vector_store_file = client.vector_stores.files.retrieve(
    file_id="file-abc123",
    vector_store_id="vs_abc123",
)
print(vector_store_file.id)
```

```javascript
import OpenAI from "openai";
const openai = new OpenAI();

async function main() {
  const vectorStoreFile = await openai.vectorStores.files.retrieve(
    "file-abc123",
    { vector_store_id: "vs_abc123" }
  );
  console.log(vectorStoreFile);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const vectorStoreFile = await client.vectorStores.files.retrieve('file-abc123', {
  vector_store_id: 'vs_abc123',
});

console.log(vectorStoreFile.id);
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
    vectorStoreFile, err := client.VectorStores.Files.Get(
        context.TODO(),
        "vs_abc123",
        "file-abc123",
    )
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", vectorStoreFile.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.vectorstores.files.FileRetrieveParams;
import com.openai.models.vectorstores.files.VectorStoreFile;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        FileRetrieveParams params = FileRetrieveParams.builder()
            .vectorStoreId("vs_abc123")
            .fileId("file-abc123")
            .build();
        VectorStoreFile vectorStoreFile = client.vectorStores().files().retrieve(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

vector_store_file = openai.vector_stores.files.retrieve("file-abc123", vector_store_id: "vs_abc123")

puts(vector_store_file)
```

## Response

```json
{
  "id": "file-abc123",
  "object": "vector_store.file",
  "created_at": 1699061776,
  "vector_store_id": "vs_abcd",
  "status": "completed",
  "last_error": null
}
```