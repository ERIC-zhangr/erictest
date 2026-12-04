# List assistants | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/assistants-list-assistants

Assistants

# List assistants

 `GET`  `/openai/v1/assistants` Deprecated

Lists assistants matching the request filters.

## Query parameters

- `limit` `integer` Deprecated

  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

- `order` `enum` Deprecated

  Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

  `asc` `desc`

- `after` `string` Deprecated

  A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include after=obj\_foo in order to fetch the next page of the list.

- `before` `string` Deprecated

  A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj\_foo, your subsequent call can include before=obj\_foo in order to fetch the previous page of the list.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `object` `string` requiredDeprecated

- `data` `OpenAI.AssistantObject[]` requiredDeprecated

- `first_id` `string` requiredDeprecated

- `last_id` `string` requiredDeprecated

- `has_more` `boolean` requiredDeprecated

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
curl "https://api.openai.com/v1/assistants?order=desc&limit=20" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "OpenAI-Beta: assistants=v2"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
page = client.beta.assistants.list()
page = page.data[0]
print(page.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const myAssistants = await openai.beta.assistants.list({
    order: "desc",
    limit: "20",
  });

  console.log(myAssistants.data);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

// Automatically fetches more pages as needed.
for await (const assistant of client.beta.assistants.list()) {
  console.log(assistant.id);
}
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
    page, err := client.Beta.Assistants.List(context.TODO(), openai.BetaAssistantListParams{})
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", page)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.beta.assistants.AssistantListPage;
import com.openai.models.beta.assistants.AssistantListParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        AssistantListPage page = client.beta().assistants().list();
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

page = openai.beta.assistants.list

puts(page)
```

## Response

```json
{
  "object": "list",
  "data": [
    {
      "id": "asst_abc123",
      "object": "assistant",
      "created_at": 1698982736,
      "name": "Coding Tutor",
      "description": null,
      "model": "gpt-4o",
      "instructions": "You are a helpful assistant designed to make me better at coding!",
      "tools": [],
      "tool_resources": {},
      "metadata": {},
      "top_p": 1.0,
      "temperature": 1.0,
      "response_format": "auto"
    },
    {
      "id": "asst_abc456",
      "object": "assistant",
      "created_at": 1698982718,
      "name": "My Assistant",
      "description": null,
      "model": "gpt-4o",
      "instructions": "You are a helpful assistant designed to make me better at coding!",
      "tools": [],
      "tool_resources": {},
      "metadata": {},
      "top_p": 1.0,
      "temperature": 1.0,
      "response_format": "auto"
    },
    {
      "id": "asst_abc789",
      "object": "assistant",
      "created_at": 1698982643,
      "name": null,
      "description": null,
      "model": "gpt-4o",
      "instructions": null,
      "tools": [],
      "tool_resources": {},
      "metadata": {},
      "top_p": 1.0,
      "temperature": 1.0,
      "response_format": "auto"
    }
  ],
  "first_id": "asst_abc123",
  "last_id": "asst_abc789",
  "has_more": false
}
```