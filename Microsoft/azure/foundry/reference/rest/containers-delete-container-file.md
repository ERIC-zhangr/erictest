# Delete a container file | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/containers-delete-container-file

Containers

# Delete a container file

 `DELETE`  `/openai/v1/containers/{container_id}/files/{file_id}` 

Deletes a container file by its identifier.

## Path parameters

- `container_id` `string` required

  The ID of the container.

- `file_id` `string` required

  The ID of the file.

## Responses

The request has succeeded.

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
curl -X DELETE https://api.openai.com/v1/containers/cntr_682dfebaacac8198bbfe9c2474fb6f4a085685cbe3cb5863/files/cfile_682e0e8a43c88191a7978f477a09bdf5 \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

await client.containers.files.delete('file_id', { container_id: 'container_id' });
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
client.containers.files.delete(
    file_id="file_id",
    container_id="container_id",
)
```

```go
package main

import (
    "context"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    err := client.Containers.Files.Delete(
        context.TODO(),
        "container_id",
        "file_id",
    )
    if err != nil {
        panic(err.Error())
    }
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.containers.files.FileDeleteParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        FileDeleteParams params = FileDeleteParams.builder()
            .containerId("container_id")
            .fileId("file_id")
            .build();
        client.containers().files().delete(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

result = openai.containers.files.delete("file_id", container_id: "container_id")

puts(result)
```

## Response

```json
{
    "id": "cfile_682e0e8a43c88191a7978f477a09bdf5",
    "object": "container.file.deleted",
    "deleted": true
}
```