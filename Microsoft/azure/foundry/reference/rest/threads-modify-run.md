# Update a run | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/threads-modify-run

Threads, Assistants

# Update a run

 `POST`  `/openai/v1/threads/{thread_id}/runs/{run_id}` 

Updates a run with the supplied changes.

## Path parameters

- `thread_id` `string` required

  The ID of the [thread](https://platform.openai.com/docs/api-reference/threads) that was run.

- `run_id` `string` required

  The ID of the run to modify.

## Request Body

The request body.

`Content-Type: application/json`

- `metadata` `OpenAI.Metadata | null`

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string`

## Responses

The request has succeeded.

### Body

`Content-Type: application/json`

- `id` `string` required

  The identifier, which can be referenced in API endpoints.

- `object` `enum` required

  The object type, which is always `thread.run`.

  `thread.run`

- `created_at` `integer` required

  The Unix timestamp (in seconds) for when the run was created.

- `thread_id` `string` required

  The ID of the [thread](https://developers.openai.com/api/docs/assistants/migration) that was executed on as a part of this run.

- `assistant_id` `string` required

  The ID of the [assistant](https://developers.openai.com/api/docs/assistants/migration) used for execution of this run.

- `status` `enum` required

  The status of the run, which can be either `queued`, `in_progress`, `requires_action`, `cancelling`, `cancelled`, `failed`, `completed`, `incomplete`, or `expired`.

  `queued` `in_progress` `requires_action` `cancelling` `cancelled` `failed` `completed` `incomplete` `expired`

- `required_action` `OpenAI.RunObjectRequiredAction | null` required

  Details on the action required to continue the run. Will be `null` if no action is required.

  - `type` `enum` required

    `submit_tool_outputs`

  - `submit_tool_outputs` `OpenAI.RunObjectRequiredActionSubmitToolOutputs` required

    - `tool_calls` `OpenAI.RunToolCallObject[]` required

- `last_error` `OpenAI.RunObjectLastError | null` required

  The last error associated with this run. Will be `null` if there are no errors.

  - `code` `enum` required

    `server_error` `rate_limit_exceeded` `invalid_prompt`

  - `message` `string` required

- `expires_at` `integer | null` required

  The Unix timestamp (in seconds) for when the run will expire.

- `started_at` `integer | null` required

  The Unix timestamp (in seconds) for when the run was started.

- `cancelled_at` `integer | null` required

  The Unix timestamp (in seconds) for when the run was cancelled.

- `failed_at` `integer | null` required

  The Unix timestamp (in seconds) for when the run failed.

- `completed_at` `integer | null` required

  The Unix timestamp (in seconds) for when the run was completed.

- `incomplete_details` `OpenAI.RunObjectIncompleteDetails | null` required

  Details on why the run is incomplete. Will be `null` if the run is not incomplete.

  - `reason` `enum`

    `max_completion_tokens` `max_prompt_tokens`

- `model` `string` required

  The model that the [assistant](https://developers.openai.com/api/docs/assistants/migration) used for this run.

- `instructions` `string` required

  The instructions that the [assistant](https://developers.openai.com/api/docs/assistants/migration) used for this run.

- `tools` `OpenAI.AssistantTool[]` required

  The list of tools that the [assistant](https://developers.openai.com/api/docs/assistants/migration) used for this run.

- `metadata` `OpenAI.Metadata | null` required

  Set of 16 key-value pairs that can be attached to an object. This can be useful for storing additional information about the object in a structured format, and querying for objects via API or the dashboard. Keys are strings with a maximum length of 64 characters. Values are strings with a maximum length of 512 characters.

  - `[key: string]` `string`

- `usage` `OpenAI.RunCompletionUsage | null` required

  Usage statistics related to the run. This value will be `null` if the run is not in a terminal state (i.e. `in_progress`, `queued`, etc.).

  - `completion_tokens` `integer` required

  - `prompt_tokens` `integer` required

  - `total_tokens` `integer` required

- `temperature` `number | null`

  The sampling temperature used for this run. If not set, defaults to 1.

- `top_p` `number | null`

  The nucleus sampling value used for this run. If not set, defaults to 1.

- `max_prompt_tokens` `integer | null` required

  The maximum number of prompt tokens specified to have been used over the course of the run.

- `max_completion_tokens` `integer | null` required

  The maximum number of completion tokens specified to have been used over the course of the run.

- `truncation_strategy` `OpenAI.TruncationObject | null` required

  Controls for how a thread will be truncated prior to the run. Use this to control the initial context window of the run.

  - `type` `enum` required

    The truncation strategy to use for the thread. The default is `auto`. If set to `last_messages`, the thread will be truncated to the n most recent messages in the thread. When set to `auto`, messages in the middle of the thread will be dropped to fit the context length of the model, `max_prompt_tokens`.

    `auto` `last_messages`

  - `last_messages` `integer | null`

- `tool_choice` `enum | OpenAI.AssistantsNamedToolChoice | null` required

  Controls which (if any) tool is called by the model. `none` means the model will not call any tools and instead generates a message. `auto` is the default value and means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools before responding to the user. Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.

   One of the following: 

  - `enum`

    `none` `auto` `required`

  - `type` `enum` required

    The type of the tool. If type is `function`, the function name must be set

    `function` `code_interpreter` `file_search`

  - `function` `OpenAI.AssistantsNamedToolChoiceFunction`

    - `name` `string` required

- `parallel_tool_calls` `boolean` required

  Whether to enable [parallel function calling](https://developers.openai.com/api/docs/guides/function-calling#parallel-function-calling) during tool use.

- `response_format` `enum | OpenAI.ResponseFormatText | OpenAI.ResponseFormatJsonObject | OpenAI.ResponseFormatJsonSchema | null` required

  Specifies the format that the model must output. Compatible with [GPT-4o](https://developers.openai.com/api/docs/models/gpt-4o), [GPT-4 Turbo](https://developers.openai.com/api/docs/models/gpt-4-turbo), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`. Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs). Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON. *Important:*\* when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

   One of the following: 

  - `enum`

    `auto`

  - `type` `enum` required

    The type of response format being defined. Always `text`.

    `text`

  - `type` `enum` required

    The type of response format being defined. Always `json_object`.

    `json_object`

  - `type` `enum` required

    The type of response format being defined. Always `json_schema`.

    `json_schema`

  - `json_schema` `OpenAI.ResponseFormatJsonSchemaJsonSchema` required

    - `description` `string`

    - `name` `string` required

    - `schema` `OpenAI.ResponseFormatJsonSchemaSchema`

      The schema for the response format, described as a JSON Schema object. Learn how to build JSON schemas [here](https://json-schema.org/).

    - `strict` `boolean | null`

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
curl https://api.openai.com/v1/threads/thread_abc123/runs/run_abc123 \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "OpenAI-Beta: assistants=v2" \
  -d '{
    "metadata": {
      "user_id": "user_abc123"
    }
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
run = client.beta.threads.runs.update(
    run_id="run_id",
    thread_id="thread_id",
)
print(run.id)
```

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

async function main() {
  const run = await openai.beta.threads.runs.update(
    "run_abc123",
    {
      thread_id: "thread_abc123",
      metadata: {
        user_id: "user_abc123",
      },
    }
  );

  console.log(run);
}

main();
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

const run = await client.beta.threads.runs.update('run_id', { thread_id: 'thread_id' });

console.log(run.id);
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
    run, err := client.Beta.Threads.Runs.Update(
        context.TODO(),
        "thread_id",
        "run_id",
        openai.BetaThreadRunUpdateParams{},
    )
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", run.ID)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.beta.threads.runs.Run;
import com.openai.models.beta.threads.runs.RunUpdateParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        RunUpdateParams params = RunUpdateParams.builder()
            .threadId("thread_id")
            .runId("run_id")
            .build();
        Run run = client.beta().threads().runs().update(params);
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

run = openai.beta.threads.runs.update("run_id", thread_id: "thread_id")

puts(run)
```

## Response

```json
{
  "id": "run_abc123",
  "object": "thread.run",
  "created_at": 1699075072,
  "assistant_id": "asst_abc123",
  "thread_id": "thread_abc123",
  "status": "completed",
  "started_at": 1699075072,
  "expires_at": null,
  "cancelled_at": null,
  "failed_at": null,
  "completed_at": 1699075073,
  "last_error": null,
  "model": "gpt-4o",
  "instructions": null,
  "incomplete_details": null,
  "tools": [
    {
      "type": "code_interpreter"
    }
  ],
  "tool_resources": {
    "code_interpreter": {
      "file_ids": [
        "file-abc123",
        "file-abc456"
      ]
    }
  },
  "metadata": {
    "user_id": "user_abc123"
  },
  "usage": {
    "prompt_tokens": 123,
    "completion_tokens": 456,
    "total_tokens": 579
  },
  "temperature": 1.0,
  "top_p": 1.0,
  "max_prompt_tokens": 1000,
  "max_completion_tokens": 1000,
  "truncation_strategy": {
    "type": "auto",
    "last_messages": null
  },
  "response_format": "auto",
  "tool_choice": "auto",
  "parallel_tool_calls": true
}
```