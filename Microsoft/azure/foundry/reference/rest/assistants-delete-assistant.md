# Delete an assistant | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/assistants-delete-assistant

Assistants

# Delete an assistant

 `DELETE`  `/openai/v1/assistants/{assistant_id}` Deprecated

Deletes an assistant by its identifier.

## Path parameters

- `assistant_id` `string` requiredDeprecated

  The ID of the assistant to delete.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` requiredDeprecated

- `deleted` `boolean` requiredDeprecated

- `object` `enum` requiredDeprecated

  `assistant.deleted`

Client error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` requiredDeprecated

  - `code` `string | null` requiredDeprecated

  - `message` `string` requiredDeprecated

  - `param` `string | null` Deprecated

  - `type` `string` Deprecated

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource` Deprecated

    - `review_target` `string | null` Deprecated

    - `error_type` `string | enum` Deprecated

      Any of the following: 

      - `string` Deprecated

      - `enum` Deprecated

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string` Deprecated

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer` Deprecated

      - `message` `string` requiredDeprecated

        The public continuation instruction.

  - `details` `OpenAI.Error[]` Deprecated

    Additional errors that contributed to this failure.

  - `additionalInfo` `object` Deprecated

    Additional structured information about the failure.

  - `debugInfo` `object` Deprecated

    Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

`Content-Type: application/json`

- `error` `OpenAI.Error` requiredDeprecated

  - `code` `string | null` requiredDeprecated

  - `message` `string` requiredDeprecated

  - `param` `string | null` Deprecated

  - `type` `string` Deprecated

  - `misalignment` `OpenAI.MisalignmentErrorDetailsResource` Deprecated

    - `review_target` `string | null` Deprecated

    - `error_type` `string | enum` Deprecated

      Any of the following: 

      - `string` Deprecated

      - `enum` Deprecated

        `potentially_unintended_data_transfer` `potentially_unintended_data_access` `potentially_unintended_destructive_activity` `other`

    - `detailed_explanation` `string` Deprecated

      The public explanation for this block.

    - `steer` `OpenAI._MisalignmentSteer` Deprecated

      - `message` `string` requiredDeprecated

        The public continuation instruction.

  - `details` `OpenAI.Error[]` Deprecated

    Additional errors that contributed to this failure.

  - `additionalInfo` `object` Deprecated

    Additional structured information about the failure.

  - `debugInfo` `object` Deprecated

    Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/assistants/asst_abc123 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "OpenAI-Beta: assistants=v2" \
  -X DELETE
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
assistant_deleted = client.beta.assistants.delete(
    "assistant_id",
)
print(assistant_deleted.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const response = await openai.beta.assistants.delete("asst_abc123");

  console.log(response);
}
main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const assistantDeleted = await client.beta.assistants.delete('assistant_id');

console.log(assistantDeleted.id);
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
    assistantDeleted, err := client.Beta.Assistants.Delete(context.TODO(), "assistant_id")
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", assistantDeleted.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.beta.assistants.AssistantDeleteParams;
import com.openai.models.beta.assistants.AssistantDeleted;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        AssistantDeleted assistantDeleted = client.beta().assistants().delete("assistant_id");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

assistant_deleted = openai.beta.assistants.delete("assistant_id")

puts(assistant_deleted)
```

## Response

```json
{
  "id": "asst_abc123",
  "object": "assistant.deleted",
  "deleted": true
}
```