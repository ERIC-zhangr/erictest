---
title: "使用 Claude 模型请求预测"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude?hl=zh-cn
---

您可以使用 Anthropic 的 SDK 或 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 Google Cloud 上的 Anthropic Claude Sonnet 5.5，请使用 `claude-sonnet-5-5`
- 对于 Google Cloud 上的 Anthropic Claude Fable 5.2，请使用 `claude-fable-5-2`
- 如需在 Google Cloud 上使用 Anthropic 的 Claude Fable 5.1，请使用 `claude-fable-5-1`
- 对于 Google Cloud 上的 Anthropic Claude Sonnet 5，请使用 `claude-sonnet-5`
- 对于 Google Cloud 上的 Anthropic Claude Opus 5.5，请使用 `claude-opus-5-5`
- 对于 Google Cloud 上的 Anthropic Claude Opus 5，请使用 `claude-opus-5`
- 对于 Google Cloud 上的 Anthropic Claude Fable 5，请使用 `claude-fable-5`
- 对于 Google Cloud 上的 Anthropic Claude Opus 4.8，请使用 `claude-opus-4-8`
- 对于 Google Cloud 上的 Anthropic Claude Opus 4.7，请使用 `claude-opus-4-7`
- 对于 Google Cloud 上的 Anthropic Claude Opus 4.6，请使用 `claude-opus-4-6`
- 对于 Google Cloud 上的 Anthropic Claude Sonnet 4.6，请使用 `claude-sonnet-4-6`
- 对于 Google Cloud 上的 Anthropic Claude Opus 4.5，请使用 `claude-opus-4-5`
- 对于 Google Cloud 上的 Anthropic Claude Sonnet 4.5，请使用 `claude-sonnet-4-5`
- 对于 Google Cloud 上的 Claude 3.7 Sonnet，请使用 `claude-3-7-sonnet`
- 对于 Google Cloud 上的 Claude 3.5 Sonnet v2，请使用 `claude-3-5-sonnet-v2`
- 对于 Google Cloud 上的 Anthropic Claude Haiku 5.5，请使用 `claude-haiku-5-5`
- 对于 Google Cloud 上的 Anthropic Claude Haiku 4.5，请使用 `claude-haiku-4-5`
- 对于 Google Cloud 上的 Claude 3.5 Haiku，请使用 `claude-3-5-haiku`
- 对于 Google Cloud 上的 Claude 3.5 Sonnet，请使用 `claude-3-5-sonnet`
- 对于 Google Cloud 上的 Claude 3 Opus，请使用 `claude-3-opus`
- 对于 Google Cloud 上的 Claude 3 Haiku，请使用 `claude-3-haiku`

> **注意：**允许的图片文件大小上限为 5 MB，一个请求最多可以包含 100 张图片。

### 准备工作

Anthropic 实施的政策禁止某些转销商转销其产品。如果您的 Google Cloud 结算账号由受限转销商管理，您将无法接受《服务条款》或启用 Claude 模型。如果发生这种情况，请直接与您的转销商联系。

> **注意：**如果在 Assured Workloads 边界内使用 Marketplace 启用 Claude 模型，您可能需要为 `cloudcommerceconsumerprocurement.googleapis.com` 和 `commerceagreement.googleapis.com` 创建例外。如需详细了解例外情况流程，请参阅[添加违规例外情况](https://docs.cloud.google.com/assured-workloads/docs/monitor-folder?hl=zh-cn#exception)。

如需将 Anthropic Claude 模型与 Gemini Enterprise Agent Platform 搭配使用，您必须执行以下步骤。必须启用 Agent Platform API (`aiplatform.googleapis.com`) 才能使用 Gemini Enterprise Agent Platform。如果您已有启用了 Agent Platform API 的项目，则可以使用该项目，而无需创建新项目。

确保您拥有启用和使用合作伙伴模型所需的权限。如需了解详情，请参阅[授予所需权限](../use-partner-models.md#grant-permissions)。

1. 前往以下 Model Garden 模型卡片之一，然后点击**启用**：

  - [前往 Google Cloud 模型卡片上的 Anthropic Claude Sonnet 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Fable 5.2 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Fable 5.1 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn)
  - [前往 Google Cloud 模型卡片上的 Anthropic Claude Sonnet 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 5.5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Fable 5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 4.8 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 4.7 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 4.6 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6?hl=zh-cn)
  - [前往 Anthropic 的 Claude Sonnet 4.6 on Google Cloud 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Opus 4.5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5?hl=zh-cn)
  - [前往 Anthropic 的 Claude Sonnet 4.5 on Google Cloud 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Haiku 5.5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5?hl=zh-cn)
  - [前往 Google Cloud 上的 Anthropic Claude Haiku 4.5 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5?hl=zh-cn)
  - [前往 Claude 3.5 Haiku on Google Cloud 模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku?hl=zh-cn)

Anthropic 建议您启用提示和完成活动的 30 天日志记录，以记录任何模型滥用行为。如需启用日志记录，请参阅[记录请求和响应](../../capabilities/request-response-logging.md)。

如需记录每个 Claude 请求的词元数量、延迟时间和错误，而不存储提示或回答，请参阅[记录推理请求元数据](../../capabilities/inference-metadata-logging.md)。如需通过控制台启用该功能，请参阅[在控制台中启用](../../capabilities/inference-metadata-logging.md#enable-console)。

### 使用 Anthropic SDK

您可以使用 [Anthropic Claude SDK](https://pypi.org/project/anthropic/) 向 Anthropic Claude 模型发出 API 请求。如需了解详情，请参阅以下内容：

- [Claude Messages API 参考文档](https://docs.anthropic.com/claude/reference/messages_post)
- [Anthropic Python API 库](https://github.com/anthropics/anthropic-sdk-python)
- [Anthropic Gemini Enterprise Agent Platform TypeScript API 库](https://github.com/anthropics/anthropic-sdk-typescript/tree/main/packages/vertex-sdk)

#### 使用 Anthropic Vertex SDK 对 Claude 模型进行流式调用

以下代码示例使用 Anthropic Vertex SDK 对 Claude 模型执行流式调用。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

以下示例使用区域级端点。如需使用多区域或全球端点，请参阅[指定多区域端点](../use-partner-models.md#multi-region)或[指定全球端点](../use-partner-models.md#global)。

```python
# TODO(developer): Vertex AI SDK - uncomment below & run
# pip3 install --upgrade --user google-cloud-aiplatform
# gcloud auth application-default login
# pip3 install -U 'anthropic[vertex]'

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"

from anthropic import AnthropicVertex

client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
result = []

with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Send me a recipe for banana bread.",
        }
    ],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
        result.append(text)

# Example response:
# Here's a simple recipe for delicious banana bread:
# Ingredients:
# - 2-3 ripe bananas, mashed
# - 1/3 cup melted butter
# ...
# ...
# 8. Bake for 50-60 minutes, or until a toothpick inserted into the center comes out clean.
# 9. Let cool in the pan for a few minutes, then remove and cool completely on a wire rack.
```

#### 使用 Anthropic Vertex SDK 对 Claude 模型进行一元调用

以下代码示例使用 Anthropic Vertex SDK 对 Claude 模型执行一元调用。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

以下示例使用区域级端点。如需使用多区域或全球端点，请参阅[指定多区域端点](../use-partner-models.md#multi-region)或[指定全球端点](../use-partner-models.md#global)。

```python
# TODO(developer): Vertex AI SDK - uncomment below & run
# pip3 install --upgrade --user google-cloud-aiplatform
# gcloud auth application-default login
# pip3 install -U 'anthropic[vertex]'

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"

from anthropic import AnthropicVertex

client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Send me a recipe for banana bread.",
        }
    ],
)
print(message.model_dump_json(indent=2))
# Example response:
# {
#   "id": "msg_vrtx_0162rhgehxa9rvJM5BSVLZ9j",
#   "content": [
#     {
#       "text": "Here's a simple recipe for delicious banana bread:\n\nIngredients:\n- 2-3 ripe bananas...
#   ...
```

### 使用 curl 命令

您可以使用 curl 命令向 Gemini Enterprise Agent Platform 端点发出请求。
curl 命令指定要使用的受支持的 Claude 模型。

以下主题介绍如何创建 curl 命令并包含示例 curl 命令。

### REST

如需使用 Agent Platform API 测试文本提示词，请向发布方模型端点发送 POST 请求。

以下示例使用区域级端点。如需使用多区域或全球端点，请参阅[指定多区域端点](../use-partner-models.md#multi-region)或[指定全球端点](../use-partner-models.md#global)。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Anthropic Claude 模型的[区域](../../../index.md#regions)。如需使用全球端点，请参阅[指定全球端点](../use-partner-models.md#global)。
- `MODEL`：您要使用的[模型名称](../../../index.md#model-list)。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  Claude 模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_TOKENS`：回答中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `TOP_P`（可选）：Top-p 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.3、0.2 和 0.1，并且 top-P 值为 `0.5`，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C，将其作为候选词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `TOP_K`（可选）：Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

  在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `TYPE`：对于 Google Cloud 上的 Claude 3.7 Sonnet 和更高版本的 Claude 模型，如需启用扩展思考模式，请指定 `enabled`。
- `BUDGET_TOKENS`：如果您启用了扩展思考，则必须指定模型可用于其内部推理作为输出内容的一部分的 token 数。更大的预算可以让您对复杂问题进行更全面的分析，并提高回答质量。您必须指定一个大于或等于 `1024` 但小于 `MAX_TOKENS` 的值。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict
```

请求 JSON 正文：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "thinking": {
    "type": "TYPE",
    "budget_tokens": BUDGET_TOKENS
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:streamRawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "id":"msg_012NDLxqh6LsztWCU7zTb14C",
  "type":"message",
  "role":"assistant",
  "content":[{
    "type":"text",
    "text":"Hello! Nice to meet you."
  }],
  "model":"claude-2.1",
  "stop_reason":"end_turn",
  "stop_sequence":null,
  "usage":{
    "input_tokens":11,
    "output_tokens":11
  }
}
```

#### 示例 curl 命令

```bash
MODEL_ID="MODEL"
LOCATION="us-central1"
PROJECT_ID="PROJECT_ID"

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:streamRawPredict -d \
'{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [{
    "role": "user",
    "content": "Hello!"
  }],
  "max_tokens": 50,
  "stream": true}'
```

### 工具使用（函数调用）

Anthropic Claude 模型支持工具和函数调用，以增强模型的功能。如需了解详情，请参阅 Anthropic 文档中的[工具使用概览](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)。Gemini Enterprise Agent Platform 上的 Claude 模型支持客户端工具，但不支持服务器端工具。

以下示例演示了如何通过 SDK 或 curl 命令使用工具。这些示例会搜索旧金山附近正在营业的餐厅。

### Python

如需了解如何安装或更新 Vertex AI SDK for Python，请参阅[安装 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk?hl=zh-cn)。

 如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

以下示例使用区域级端点。如需使用多区域或全球端点，请参阅[指定多区域端点](../use-partner-models.md#multi-region)或[指定全球端点](../use-partner-models.md#global)。

```python
# TODO(developer): Vertex AI SDK - uncomment below & run
# pip3 install --upgrade --user google-cloud-aiplatform
# gcloud auth application-default login
# pip3 install -U 'anthropic[vertex]'
from anthropic import AnthropicVertex

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"

client = AnthropicVertex(project_id=PROJECT_ID, region="us-east5")
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    tools=[
        {
            "name": "text_search_places_api",
            "description": "returns information about a set of places based on a string",
            "input_schema": {
                "type": "object",
                "properties": {
                    "textQuery": {
                        "type": "string",
                        "description": "The text string on which to search",
                    },
                    "priceLevels": {
                        "type": "array",
                        "description": "Price levels to query places, value can be one of [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE, PRICE_LEVEL_EXPENSIVE, PRICE_LEVEL_VERY_EXPENSIVE]",
                    },
                    "openNow": {
                        "type": "boolean",
                        "description": "whether those places are open for business.",
                    },
                },
                "required": ["textQuery"],
            },
        }
    ],
    messages=[
        {
            "role": "user",
            "content": "What are some affordable and good Italian restaurants open now in San Francisco??",
        }
    ],
)
print(message.model_dump_json(indent=2))
# Example response:
# {
#   "id": "msg_vrtx_018pk1ykbbxAYhyWUdP1bJoQ",
#   "content": [
#     {
#       "text": "To answer your question about affordable and good Italian restaurants
#       that are currently open in San Francisco....
# ...
```

### REST

以下示例使用区域级端点。如需使用多区域或全球端点，请参阅[指定多区域端点](../use-partner-models.md#multi-region)或[指定全球端点](../use-partner-models.md#global)。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Anthropic Claude 模型的[区域](../../../index.md#regions)。如需使用全球端点，请参阅[指定全球端点](../use-partner-models.md#global)。
- `MODEL`：要使用的[模型名称](../../../index.md#model-list)。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  Claude 模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_TOKENS`：响应中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```

请求 JSON 正文：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "tools": [
    {
      "name": "text_search_places_api",
      "description": "Returns information about a set of places based on a string",
      "input_schema": {
        "type": "object",
        "properties": {
          "textQuery": {
            "type": "string",
            "description": "The text string on which to search"
          },
          "priceLevels": {
            "type": "array",
            "description": "Price levels to query places, value can be one of [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE, PRICE_LEVEL_EXPENSIVE, PRICE_LEVEL_VERY_EXPENSIVE]",
          },
          "openNow": {
            "type": "boolean",
            "description": "Describes whether a place is open for business at
            the time of the query."
          },
        },
        "required": ["textQuery"]
      }
    }
  ],
  "messages": [
    {
      "role": "user",
      "content": "What are some affordable and good Italian restaurants that are open now in San Francisco??"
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

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "id": "msg_vrtx_01ErR7VMNQdnvDt3n7Nmc4ER",
  "type": "message",
  "role": "assistant",
  "model": "claude-3-opus-20240229",
  "content": [
    {
      "type": "text",
      "text": "\nTo find affordable and good Italian restaurants that are currently open in San Francisco, the text_search_places_api tool seems most relevant. \n\nThe required textQuery parameter can be inferred as \"Italian restaurants in San Francisco\", since the user specified Italian restaurants and the location of San Francisco.\n\nTwo optional parameters are also relevant:\nopenNow - this should be set to true, since the user specified they want restaurants open now\npriceLevels - to find affordable restaurants, this can be set to [PRICE_LEVEL_INEXPENSIVE, PRICE_LEVEL_MODERATE]\n\nWith the textQuery provided and the two optional parameters that can help narrow the results to match the user's criteria, we have enough information to make a good call to the text_search_places_api tool to try to answer the user's request.\n"
    },
    {
      "type": "tool_use",
      "id": "toolu_vrtx_01TAJCTkxe8HhRoaQ69N4ouP",
      "name": "text_search_places_api",
      "input": {
        "textQuery": "Italian restaurants in San Francisco",
        "openNow": true,
        "priceLevels": [
          "PRICE_LEVEL_INEXPENSIVE",
          "PRICE_LEVEL_MODERATE"
        ]
      }
    }
  ],
  "stop_reason": "tool_use",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 727,
    "output_tokens": 308
  }
}
```

### 使用 Agent Studio

对于某些 Anthropic Claude 模型，您可以使用 Agent Studio 在 Google Cloud 控制台中快速对生成式 AI 模型进行原型开发和测试。例如，您可以使用 Agent Studio 将 Claude 模型的回答与其他受支持的模型（例如 Gemini）的回答进行比较。

如需了解详情，请参阅[快速入门：使用 Agent Studio 向 Gemini 发送文本提示词](../../../agent-studio/quickstart.md)。
