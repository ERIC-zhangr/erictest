---
title: "使用 Anthropic Claude 模型生成结构化输出"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs?hl=zh-cn
---

借助结构化输出，您可以限制 Claude 模型生成的输出，使其完全符合特定的 JSON 架构。这有助于确保 Claude 模型的回答始终采用下游应用、数据库和处理流水线所需的精确格式。

结构化输出提供了两项互补功能，您可以在同一请求中单独使用或结合使用：

- **JSON 输出** (`output_config.format`)：将模型的文本回答限制为与您提供的架构匹配的 JSON 对象。当您需要从文本中提取结构化数据、生成结构化报告或设置 API 响应格式时，可以使用此功能。
- **严格工具使用** (`tools[].strict`)：保证模型传递给工具的参数与工具的 `input_schema` 匹配。当您需要在 Agentic Workflows 中进行类型安全的函数调用时，请使用此方法。

如需了解详情，请参阅 Anthropic 的[使用 Claude 构建：结构化输出](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)和[严格工具使用](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use)文档。

## 受支持的 Anthropic Claude 模型

Gemini Enterprise Agent Platform 支持所有 Anthropic Claude 4.5 及更高版本的结构化输出。

## 控制对结构化输出的访问权限

默认情况下，组织政策限制条件 `constraints/vertexai.allowedPartnerModelFeatures` 会停用结构化输出。如需启用结构化输出，您必须配置此限制条件，以明确允许 `structured_outputs` 功能。

此外，您还可以配置组织政策限制条件 `constraints/vertexai.allowedModels`，以限制对 Claude 模型的访问。

如需详细了解如何配置组织政策限制条件，请参阅[控制对 Model Garden 模型的访问权限](../../control-model-access.md)。

## 发送结构化输出请求

如需请求 JSON 输出，请向发布方模型端点发送 POST 请求，并在请求正文中添加 `output_config` 参数。`output_config` 参数指定模型回答必须符合的 JSON 架构。

### REST

以下示例展示了如何向 Agent Platform API 发送请求，以从非结构化电子邮件中提取结构化联系信息。回答仅限于包含 `name`、`email`、`plan_interest` 和 `demo_requested` 字段的 JSON 对象。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Anthropic Claude 模型的[区域](../../../index.md#regions)。如需使用全球端点，请参阅[指定全球端点](../use-partner-models.md#global)。
- `MODEL`：[支持的 Claude 模型](../../../index.md#models)，例如 `claude-opus-4-7`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。Claude 模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。例如 `Extract the key information from this email: John Smith     (john@example.com) is interested in our Enterprise plan and wants to     schedule a demo for next Tuesday at 2pm.`
- `MAX_TOKENS`：响应中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。
      结构化输出通常以 `false` 形式返回。

该示例使用以下结构化输出字段。如需详细了解每个字段，请参阅[请求字段](../../../index.md#request-fields)部分。

- `output_config`：用于控制模型回答结构的顶级配置块。
- `output_config.format.type`：设置为 `json_schema`，以将回答限制为符合所提供架构的 JSON 对象。
- `output_config.format.schema`：一个 JSON 架构，用于定义模型回答所需的结构。架构必须符合[支持的 JSON 架构子集](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```

请求 JSON 正文：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "email": {"type": "string"},
          "plan_interest": {"type": "string"},
          "demo_requested": {"type": "boolean"}
        },
        "required": ["name", "email", "plan_interest", "demo_requested"],
        "additionalProperties": false
      }
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。`content` 块的 `text` 字段包含一个 JSON 字符串，该字符串符合您在 `output_config` 中指定的架构。

#### 响应

```
{
  "id": "msg_vrtx_01ABcdEFghIJklMNopQRstUV",
  "type": "message",
  "role": "assistant",
  "model": "claude-opus-4-7",
  "content": [
    {
      "type": "text",
      "text": "{\"name\": \"John Smith\", \"email\": \"john@example.com\", \"plan_interest\": \"Enterprise\", \"demo_requested\": true}"
    }
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 78,
    "output_tokens": 42
  }
}
```

### 请求字段

以下字段特定于 JSON 输出。如需了解其他请求字段，请参阅 [Claude Messages API 参考文档](https://docs.anthropic.com/claude/reference/messages_post)。

- `output_config`：用于控制模型回答结构的顶级配置块。
- `output_config.format`：输出的格式定义。仅支持 `json_schema` 类型。
- `output_config.format.type`：要强制执行的输出格式类型。将此值设置为 `json_schema`，以将响应限制为 JSON 对象。
- `output_config.format.schema`：一个 JSON 架构，用于定义模型回答所需的结构。结构化输出支持标准 JSON 架构，但存在一些限制，例如要求将对象的 `additionalProperties` 设置为 `false`，并且不支持数值或字符串长度限制。如需查看受支持和不受支持功能的完整列表，请参阅 Anthropic 的 [JSON 架构限制](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)文档。在架构中，您通常需要指定：

  - `type`：此级别值的 JSON 类型（对于根架构，最常见的是 `object`）。
  - `properties`：字段名称与其类型定义的映射，用于描述模型必须返回的每个字段。
  - `required`：模型必须在其回答中包含的属性名称列表。
  - `additionalProperties`：一个布尔值，如果设置为 `false`，则会阻止模型包含未在 `properties` 中声明的任何字段。

## 使用严格的工具使用模式

严格的工具使用可确保模型传递给工具的实参符合工具的 `input_schema`。如果不使用严格模式，模型可能会调用参数类型不正确的工具（例如，`"2"` 而不是 `2`），或者省略必填字段，这可能会破坏下游函数并需要重试逻辑。启用严格模式后，API 会使用语法受限的采样来确保：

- 工具 `name` 始终是您提供的工具之一。
- 工具 `input` 始终符合工具的 `input_schema`。

如果您需要验证工具参数、构建智能体工作流、确保类型安全的函数调用，或处理具有嵌套属性的复杂工具，请使用严格工具使用模式。

如需启用严格工具使用，请在工具定义中将 `"strict": true` 设置为顶级字段，与 `name`、`description` 和 `input_schema` 并列。

### REST

以下示例展示了如何向 Agent Platform API 发送请求，以定义严格的 `get_weather` 工具。模型一定会使用 `location` 字符串和可选的 `unit`（`celsius` 或 `fahrenheit`）调用该工具。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Anthropic Claude 模型的[区域](../../../index.md#regions)。如需使用全球端点，请参阅[指定全球端点](../use-partner-models.md#global)。
- `MODEL`：[支持的 Claude 模型](../../../index.md#models)，例如 `claude-opus-4-7`。
- `ROLE`：与消息关联的角色。第一条消息必须使用 `user` 角色。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。例如 `What is the weather in San Francisco?`
- `MAX_TOKENS`：响应中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。

该示例使用了以下严格工具使用字段。如需详细了解每个字段，请参阅[严格工具使用字段](../../../index.md#strict-tool-use-fields)部分。

- `tools[].strict`：一个布尔值，设置为 `true` 时，会为工具启用语法限制采样。模型一定会使用与 `input_schema` 匹配的实参调用该工具。
- `tools[].input_schema`：一个 JSON 架构，用于定义模型可以传递给工具的实参。当 `strict` 为 `true` 时，架构必须符合与 JSON 输出的 `output_config` 架构相同的[受支持的 JSON 架构子集](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```

请求 JSON 正文：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "tools": [
    {
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, for example San Francisco, CA"
          },
          "unit": {
            "type": "string",
            "enum": ["celsius", "fahrenheit"]
          }
        },
        "required": ["location"],
        "additionalProperties": false
      }
    }
  ]
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。`tool_use` 内容块包含一个 `input` 字段，其键和值类型保证与工具的 `input_schema` 匹配。

#### 响应

```
{
  "id": "msg_vrtx_01ABcdEFghIJklMNopQRstUV",
  "type": "message",
  "role": "assistant",
  "model": "claude-opus-4-7",
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_vrtx_01TAJCTkxe8HhRoaQ69N4ouP",
      "name": "get_weather",
      "input": {
        "location": "San Francisco, CA",
        "unit": "fahrenheit"
      }
    }
  ],
  "stop_reason": "tool_use",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 412,
    "output_tokens": 64
  }
}
```

### 严格的工具使用字段

以下字段特定于严格工具使用。如需了解其他工具定义字段，请参阅 Anthropic 的[定义工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)文档。

- `tools[].strict`：一个布尔值，设置为 `true` 时，会为工具启用语法限制采样。当 `strict` 为 `true` 时，模型的工具输入会受到限制，以匹配 `input_schema` 中的架构。默认值为 `false`。
- `tools[].input_schema`：一个 JSON 架构，用于定义模型可以传递给工具的实参。当 `strict` 为 `true` 时，架构必须符合 JSON 输出使用的同一 JSON 架构子集。具体而言，您必须：

  如需查看受支持和不受支持功能的完整列表，请参阅 Anthropic 的 [JSON 架构限制](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)文档。

  - 将架构中每个对象的 `additionalProperties` 设置为 `false`。
  - 列出 `required` 数组中的每个属性。
