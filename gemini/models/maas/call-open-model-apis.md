---
title: "针对开放模型调用 MaaS API"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis?hl=zh-cn
---

Gemini Enterprise Agent Platform 上的许多开放模型都使用 Gemini Enterprise Agent Platform [Chat Completions API](../../reference/rest/v1beta1/projects.locations.endpoints.chat/completions.md)，以 API 的形式提供全代管式无服务器模型。对于这些模型，您无需预配或管理基础设施。

您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用服务器发送的事件 (SSE) 来逐步流式传输回答。

本页面介绍了如何对支持 OpenAI Chat Completions API 的开放模型进行流式调用和非流式调用。如需了解 Llama 的特定注意事项，请参阅[请求 Llama 预测](../partner-models/llama/use-llama.md)。

## 准备工作

如需将开放模型与 Gemini Enterprise Agent Platform 搭配使用，您必须执行以下步骤。必须启用 Agent Platform API (`aiplatform.googleapis.com`) 和 Cloud Commerce Consumer Procurement API (`cloudcommerceconsumerprocurement.googleapis.com`)，才能在 Gemini Enterprise Agent Platform 上使用开放模型。如果您已有启用了这些 API 的项目，则可以使用该项目，而无需创建新项目。

1. 前往要使用的模型的 Model Garden 模型卡片，然后点击**启用**，以在项目中启用该模型。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)

### 所需的角色

如需获得启用和使用开放模型所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Consumer Procurement Entitlement Manager](https://docs.cloud.google.com/iam/docs/roles-permissions/consumerprocurement?hl=zh-cn#consumerprocurement.entitlementManager) (`roles/consumerprocurement.entitlementManager`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

如需详细了解如何为开放模型授予权限和配置组织政策，请参阅[向用户授予开放模型的使用权限](grant-access-open-models.md)。

## 对开放模型进行流式调用

以下示例会对开放模型进行流式调用：

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

在运行此示例之前，请务必设置 `OPENAI_BASE_URL` 环境变量。
如需了解详情，请参阅[身份验证和凭证](../migrate/openai/auth-and-credentials.md)。

```python
from openai import OpenAI
client = OpenAI()

stream = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=True,
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

- `MODEL`：您要使用的模型名称，例如 `openai/gpt-oss-120b-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud项目 ID。
- `MODEL`：您要使用的模型名称，例如 `openai/gpt-oss-120b-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```

请求 JSON 正文：

```
{
  "model": "MODEL",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_OUTPUT_TOKENS,
  "stream": true
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": ""
}

data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 131,
    "prompt_tokens": 14,
    "total_tokens": 145
  }
}

data: [DONE]
```

## 对开放模型进行非流式调用

以下示例会对开放模型进行非流式调用：

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

在运行此示例之前，请务必设置 `OPENAI_BASE_URL` 环境变量。
如需了解详情，请参阅[身份验证和凭证](../migrate/openai/auth-and-credentials.md)。

```python
from openai import OpenAI
client = OpenAI()

completion = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
)
print(completion.choices[0].message)
```

- `MODEL`：您要使用的模型名称，例如 `openai/gpt-oss-120b-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud项目 ID。
- `MODEL`：您要使用的模型名称，例如 `openai/gpt-oss-120b-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```

请求 JSON 正文：

```
{
  "model": "MODEL",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_OUTPUT_TOKENS,
  "stream": false
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null,
      "message": {
        "content": "CONTENT",
        "role": "assistant"
      }
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 367,
    "prompt_tokens": 14,
    "total_tokens": 381
  }
}
```

## 区域端点和全球端点

对于区域端点，请求会从您指定的区域进行处理。如果您有数据驻留要求，或者模型不支持全球端点，请使用区域端点。

当您使用全球端点时，Google 可以从您所用模型支持的任何区域处理和提供请求。在某些情况下，这可能会导致延迟时间增加。全球端点有助于提高整体可用性并减少错误。

使用全球端点时，价格与区域端点没有差异。不过，全球端点配额和支持的模型功能可能与区域级端点不同。如需了解详情，请查看相关的第三方模型页面。

### 指定全球端点

如需使用全球端点，请将区域设置为 `global`。

例如，curl 命令的请求网址采用以下格式：
`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi`

对于 Agent Platform SDK，默认使用区域端点。将区域设置为 `GLOBAL` 以使用全球端点。

### 限制全球 API 端点用量

为了帮助强制使用区域端点，请使用 `constraints/gcp.restrictEndpointUsage` 组织政策限制条件来阻止对全球 API 端点的请求。如需了解详情，请参阅[限制端点用量](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage?hl=zh-cn)。

## 后续步骤

- 了解如何使用[函数调用](capabilities/function-calling.md)。
- 了解[结构化输出](capabilities/structured-output.md)。
- 了解[批量预测](capabilities/batch-prediction.md)。
