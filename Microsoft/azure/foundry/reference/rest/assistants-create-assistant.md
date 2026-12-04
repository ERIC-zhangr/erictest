# Create an assistant | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/assistants-create-assistant

Assistants

# Create an assistant

 `POST`  `/openai/v1/assistants` Deprecated

Creates an assistant from the supplied request.

## Request Body

The request body.

`Content-Type: application/json`

- `model` `string | enum` requiredDeprecated

  ID of the model to use. You can use the [List models](https://developers.openai.com/api/reference/resources/models/methods/list) API to see all of your available models, or see our [Model overview](https://developers.openai.com/api/docs/models) for descriptions of them.

   Any of the following: 

  - `string` Deprecated

  - `enum` Deprecated

    `gpt-5` `gpt-5-mini` `gpt-5-nano` `gpt-5-2025-08-07` `gpt-5-mini-2025-08-07` `gpt-5-nano-2025-08-07` `gpt-4.1` `gpt-4.1-mini` `gpt-4.1-nano` `gpt-4.1-2025-04-14` `gpt-4.1-mini-2025-04-14` `gpt-4.1-nano-2025-04-14` `o3-mini` `o3-mini-2025-01-31` `o1` `o1-2024-12-17` `gpt-4o` `gpt-4o-2024-11-20` `gpt-4o-2024-08-06` `gpt-4o-2024-05-13` `gpt-4o-mini` `gpt-4o-mini-2024-07-18` `gpt-4.5-preview` `gpt-4.5-preview-2025-02-27` `gpt-4-turbo` `gpt-4-turbo-2024-04-09` `gpt-4-0125-preview` `gpt-4-turbo-preview` `gpt-4-1106-preview` `gpt-4-vision-preview` `gpt-4` `gpt-4-0314` `gpt-4-0613` `gpt-4-32k` `gpt-4-32k-0314` `gpt-4-32k-0613` `gpt-3.5-turbo` `gpt-3.5-turbo-16k` `gpt-3.5-turbo-0613` `gpt-3.5-turbo-1106` `gpt-3.5-turbo-0125` `gpt-3.5-turbo-16k-0613`

- `name` `string | null` Deprecated

- `description` `string | null` Deprecated

- `instructions` `string | null` Deprecated

- `reasoning_effort` `string | enum | null` Deprecated

  Constrains effort on reasoning for reasoning models. Currently supported values are `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`. Reducing reasoning effort can result in faster responses and fewer tokens used on reasoning in a response. Not all reasoning models support every value. See the [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) for model-specific support.

   Any of the following: 

  - `string` Deprecated

  - `enum` Deprecated

    `none` `minimal` `low` `medium` `high` `xhigh` `max`

- `tools` `OpenAI.AssistantTool[]` Deprecated

  A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

- `tool_resources` `OpenAI.CreateAssistantRequestToolResources | null` Deprecated

  - `code_interpreter` `OpenAI.CreateAssistantRequestToolResourcesCodeInterpreter` Deprecated

    - `file_ids` `string[]` Deprecated

  - `file_search` `OpenAI.CreateAssistantRequestToolResourcesFileSearch` Deprecated

    - `vector_store_ids` `string[]` Deprecated

    - `vector_stores` `OpenAI.CreateAssistantRequestToolResourcesFileSearchVectorStores[]` Deprecated

- `metadata` `OpenAI.Metadata | null` Deprecated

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
curl "https://api.openai.com/v1/assistants" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "OpenAI-Beta: assistants=v2" \
  -d '{
    "instructions": "You are a personal math tutor. When asked a question, write and run Python code to answer the question.",
    "name": "Math Tutor",
    "tools": [{"type": "code_interpreter"}],
    "model": "gpt-4o"
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
assistant = client.beta.assistants.create(
    model="gpt-4o",
)
print(assistant.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const myAssistant = await openai.beta.assistants.create({
    instructions:
      "You are a personal math tutor. When asked a question, write and run Python code to answer the question.",
    name: "Math Tutor",
    tools: [{ type: "code_interpreter" }],
    model: "gpt-4o",
  });

  console.log(myAssistant);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const assistant = await client.beta.assistants.create({ model: 'gpt-4o' });

console.log(assistant.id);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
    "github.com/openai/openai-go/shared"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    assistant, err := client.Beta.Assistants.New(context.TODO(), openai.BetaAssistantNewParams{
        Model: shared.ChatModelGPT4o,
    })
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
import com.openai.models.ChatModel;
import com.openai.models.beta.assistants.Assistant;
import com.openai.models.beta.assistants.AssistantCreateParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        AssistantCreateParams params = AssistantCreateParams.builder()
            .model(ChatModel.GPT_4O)
            .build();
        Assistant assistant = client.beta().assistants().create(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

assistant = openai.beta.assistants.create(model: :"gpt-4o")

puts(assistant)
```

## Response

```json
{
  "id": "asst_abc123",
  "object": "assistant",
  "created_at": 1698984975,
  "name": "Math Tutor",
  "description": null,
  "model": "gpt-4o",
  "instructions": "You are a personal math tutor. When asked a question, write and run Python code to answer the question.",
  "tools": [
    {
      "type": "code_interpreter"
    }
  ],
  "metadata": {},
  "top_p": 1.0,
  "temperature": 1.0,
  "response_format": "auto"
}
```

## Request

```curl
curl https://api.openai.com/v1/assistants \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "OpenAI-Beta: assistants=v2" \
  -d '{
    "instructions": "You are an HR bot, and you have access to files to answer employee questions about company policies.",
    "tools": [{"type": "file_search"}],
    "tool_resources": {"file_search": {"vector_store_ids": ["vs_123"]}},
    "model": "gpt-4o"
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
assistant = client.beta.assistants.create(
    model="gpt-4o",
)
print(assistant.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const myAssistant = await openai.beta.assistants.create({
    instructions:
      "You are an HR bot, and you have access to files to answer employee questions about company policies.",
    name: "HR Helper",
    tools: [{ type: "file_search" }],
    tool_resources: {
      file_search: {
        vector_store_ids: ["vs_123"]
      }
    },
    model: "gpt-4o"
  });

  console.log(myAssistant);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const assistant = await client.beta.assistants.create({ model: 'gpt-4o' });

console.log(assistant.id);
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
    "github.com/openai/openai-go/shared"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    assistant, err := client.Beta.Assistants.New(context.TODO(), openai.BetaAssistantNewParams{
        Model: shared.ChatModelGPT4o,
    })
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
import com.openai.models.ChatModel;
import com.openai.models.beta.assistants.Assistant;
import com.openai.models.beta.assistants.AssistantCreateParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        AssistantCreateParams params = AssistantCreateParams.builder()
            .model(ChatModel.GPT_4O)
            .build();
        Assistant assistant = client.beta().assistants().create(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

assistant = openai.beta.assistants.create(model: :"gpt-4o")

puts(assistant)
```

## Response

```json
{
  "id": "asst_abc123",
  "object": "assistant",
  "created_at": 1699009403,
  "name": "HR Helper",
  "description": null,
  "model": "gpt-4o",
  "instructions": "You are an HR bot, and you have access to files to answer employee questions about company policies.",
  "tools": [
    {
      "type": "file_search"
    }
  ],
  "tool_resources": {
    "file_search": {
      "vector_store_ids": ["vs_123"]
    }
  },
  "metadata": {},
  "top_p": 1.0,
  "temperature": 1.0,
  "response_format": "auto"
}
```