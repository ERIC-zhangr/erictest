---
title: "请求 Llama 预测"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/use-llama?hl=zh-cn
---

您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 Llama 4 Maverick 17B-128E，请使用 `llama-4-maverick-17b-128e-instruct-maas`
- 对于 Llama 4 Scout 17B-16E，请使用 `llama-4-scout-17b-16e-instruct-maas`

如需了解如何对 Llama 模型进行流式调用和非流式调用，请参阅[针对开放模型调用 MaaS API](../../maas/call-open-model-apis.md)。

> 如需查看使用自动并排评估 (AutoSxS) 功能来评估 Llama 3.1 模型的示例，请在以下任一环境中运行“使用 Agent Platform AutoSxS 评估 Llama 3.1 模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_openai_api_llama3_1.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_openai_api_llama3_1.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_openai_api_llama3_1.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_openai_api_llama3_1.ipynb)

### 准备工作

如需将 Llama 模型与 Gemini Enterprise Agent Platform 搭配使用，您必须执行以下步骤。必须启用 Agent Platform API (`aiplatform.googleapis.com`) 和 Cloud Commerce Consumer Procurement API (`cloudcommerceconsumerprocurement.googleapis.com`)，才能在 Gemini Enterprise Agent Platform 上使用 Llama 模型。如果您已有启用了这些 API 的项目，则可以使用该项目，而无需创建新项目。

> **注意**：如需使用 Llama 4 模型即服务端点，您必须接受模型卡片上的最终用户许可协议 (EULA)。

1. 前往以下 Model Garden 模型卡片之一，然后点击**启用**：

  - [前往 Llama 4 Maverick 17B-128E 模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas?hl=zh-cn)
  - [前往 Llama 4 Scout 17B-16E 模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas?hl=zh-cn)

### 所需的角色

如需获得启用和使用 Llama 模型所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Consumer Procurement Entitlement Manager](https://docs.cloud.google.com/iam/docs/roles-permissions/consumerprocurement?hl=zh-cn#consumerprocurement.entitlementManager) (`roles/consumerprocurement.entitlementManager`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

如需详细了解如何为合作伙伴模型授予权限和配置组织政策，请参阅[向用户授予对合作伙伴模型的访问权限](../use-partner-models.md#grant-permissions)。

### 对 Llama 模型进行流式调用

以下示例会对 Llama 模型进行流式调用。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Llama 模型的区域，例如 `us-east5`。
- `MODEL`：您要使用的模型名称，例如 `llama-4-maverick-17b-128e-instruct-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions
```

请求 JSON 正文：

```
{
  "model": "meta/MODEL",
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions" | Select-Object -Expand Content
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
      "index": 0
    }
  ],
  "model": "meta/MODEL_NAME",
  "object": "chat.completion.chunk"
}

data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "finish_reason": "stop",
      "index": 0
    }
  ],
  "model": "meta/MODEL_NAME",
  "object": "chat.completion.chunk",
  "usage": {
    "completion_tokens": 131,
    "prompt_tokens": 14,
    "total_tokens": 145
  }
}
```

### 对 Llama 模型进行一元调用

以下示例会对 Llama 模型进行一元调用。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Llama 模型的区域，例如 `us-east5`。
- `MODEL`：您要使用的模型名称，例如 `llama-4-maverick-17b-128e-instruct-maas`。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions
```

请求 JSON 正文：

```
{
  "model": "meta/MODEL",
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
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "message": {
        "content": "CONTENT",
        "role": "assistant"
      }
    }
  ],
  "model": "meta/llama-4-maverick-17b-128e-instruct-maas",
  "object": "chat.completion",
  "usage": {
    "completion_tokens": 367,
    "prompt_tokens": 14,
    "total_tokens": 381
  }
}
```

### 使用 Agent Studio

对于 Llama 模型，您可以在 Google Cloud 控制台中使用 Agent Studio 快速地对生成式 AI 模型进行原型设计和测试。例如，您可以使用 Agent Studio 将 Llama 模型响应与其他受支持的模型（例如 Google 的 Gemini）的响应进行比较。

## Llama 模型区域可用性和配额

对于 Llama 模型，提供该模型的每个区域都有相应的配额。配额以每分钟查询次数 (QPM) 来指定。

| 型号 | 区域 | 配额 | 上下文长度 |
| --- | --- | --- | --- |
| Llama 4 Maverick 17B-128E |  |  |  |
| `us-east5` |  | 524,288 |  |
| Llama 4 Scout 17B-16E |  |  |  |
| `us-east5` |  | 1,310,720 |  |

如果要增加 Agent Platform 的任何配额，您可以使用 Google Cloud 控制台申请增加配额。如需详细了解配额，请参阅 [Cloud 配额概览](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。
