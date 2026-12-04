# Get an assistant | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/assistants-get-assistant

Assistants

# Get an assistant

 `GET`  `/openai/v1/assistants/{assistant_id}` Deprecated

Retrieves an assistant by its identifier.

## Path parameters

- `assistant_id` `string` requiredDeprecated

  The ID of the assistant to retrieve.

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` requiredDeprecated

  The identifier, which can be referenced in API endpoints.

- `object` `enum` requiredDeprecated

  The object type, which is always `assistant`.

  `assistant`

- `created_at` `integer` requiredDeprecated

  The Unix timestamp (in seconds) for when the assistant was created.

- `name` `string | null` requiredDeprecated

- `description` `string | null` requiredDeprecated

- `model` `string` requiredDeprecated

  ID of the model to use. You can use the [List models](https://developers.openai.com/api/reference/resources/models/methods/list) API to see all of your available models, or see our [Model overview](https://developers.openai.com/api/docs/models) for descriptions of them.

- `instructions` `string | null` requiredDeprecated

- `tools` `OpenAI.AssistantTool[]` requiredDeprecated

  A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

- `tool_resources` `OpenAI.AssistantObjectToolResources | null` Deprecated

  - `code_interpreter` `OpenAI.AssistantObjectToolResourcesCodeInterpreter` Deprecated

    - `file_ids` `string[]` Deprecated

  - `file_search` `OpenAI.AssistantObjectToolResourcesFileSearch` Deprecated

    - `vector_store_ids` `string[]` Deprecated

- `metadata` `OpenAI.Metadata | null` requiredDeprecated

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string` Deprecated

- `temperature` `number | null` Deprecated

- `top_p` `number | null` Deprecated

- `response_format` `enum | OpenAI.ResponseFormatText | OpenAI.ResponseFormatJsonObject | OpenAI.ResponseFormatJsonSchema | null` Deprecated

  Specifies the format that the model must output. Compatible with [GPT-4o](https://developers.openai.com/api/docs/models/gpt-4o), [GPT-4 Turbo](https://developers.openai.com/api/docs/models/gpt-4-turbo), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`. Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON. *Important:*\* when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

   One of the following: 

  - `enum` Deprecated

    `auto`

  - `type` `enum` requiredDeprecated

    The type of response format being defined. Always `text`.

    `text`

  - `type` `enum` requiredDeprecated

    The type of response format being defined. Always `json_object`.

    `json_object`

  - `type` `enum` requiredDeprecated

    The type of response format being defined. Always `json_schema`.

    `json_schema`

  - `json_schema` `OpenAI.ResponseFormatJsonSchemaJsonSchema` requiredDeprecated

    - `description` `string` Deprecated

    - `name` `string` requiredDeprecated

    - `schema` `OpenAI.ResponseFormatJsonSchemaSchema` Deprecated

      The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

    - `strict` `boolean | null` Deprecated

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
  -H "OpenAI-Beta: assistants=v2"
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
assistant = client.beta.assistants.retrieve(
    "assistant_id",
)
print(assistant.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const myAssistant = await openai.beta.assistants.retrieve(
    "asst_abc123"
  );

  console.log(myAssistant);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const assistant = await client.beta.assistants.retrieve('assistant_id');

console.log(assistant.id);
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
    assistant, err := client.Beta.Assistants.Get(context.TODO(), "assistant_id")
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", assistant.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.beta.assistants.Assistant;
import com.openai.models.beta.assistants.AssistantRetrieveParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        Assistant assistant = client.beta().assistants().retrieve("assistant_id");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

assistant = openai.beta.assistants.retrieve("assistant_id")

puts(assistant)
```

## Response

```json
{
  "id": "asst_abc123",
  "object": "assistant",
  "created_at": 1699009709,
  "name": "HR Helper",
  "description": null,
  "model": "gpt-4o",
  "instructions": "You are an HR bot, and you have access to files to answer employee questions about company policies.",
  "tools": [
    {
      "type": "file_search"
    }
  ],
  "metadata": {},
  "top_p": 1.0,
  "temperature": 1.0,
  "response_format": "auto"
}
```