---
title: "Mistral AI 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral?hl=zh-cn
---

> **注意**：Mistral AI 模型不是 Google 产品，其在 Gemini Enterprise Agent Platform 中的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

Gemini Enterprise Agent Platform 上的 Mistral AI 模型以 API 形式提供全代管式无服务器模型。如需在 Agent Platform 上使用 Mistral AI 模型，请直接向 Agent Platform API 端点发送请求。由于 Mistral AI 模型使用托管式 API，因此无需预配或管理基础架构。

您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用服务器发送的事件 (SSE) 来逐步流式传输回答。

Mistral AI 模型按实际用量付费（随用随付）。如需了解随用随付价格，请参阅 Gemini Enterprise Agent Platform [价格页面](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn#mistral-ais-models)上的 Mistral AI 模型价格。

> 如需查看开始使用 Agent Platform 上的 Mistral AI 模型的示例，请在以下任一环境中运行“Mistral AI 模型使用入门”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/mistralai_intro.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fmistralai_intro.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fmistralai_intro.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/mistralai_intro.ipynb)

## 可用的 Mistral AI 模型

Mistral AI 提供了以下模型，可在 Gemini Enterprise Agent Platform 中使用。如需访问 Mistral AI 模型，请前往其 Model Garden 模型卡片。

metro
[Mistral Medium 3](mistral/mistral-medium-3.md)
一款多功能多模态模型，专为高级推理、编程、长上下文文档理解、单节点高吞吐量和 Agentic Workflows 而设计。

metro
[Mistral OCR (25.05)](mistral/mistral-ocr.md)
光学字符识别 API，用于丰富文档理解，为多模态 RAG 流水线提取交错图片、表格、图表和 LaTeX 格式。

metro
[Mistral Small 3.1 (25.03)](mistral/mistral-small-3-1.md)
一款多功能、低延迟的多模态模型，具有 128,000 个 token 的上下文窗口，针对高效对话、编程和指令遵循进行了优化。

metro
[Codestral 2](mistral/codestral-2.md)
专用的代码生成模型，专为高精度中间填充 (FIM) 补全、代码审核、重构和开发者工具而构建。

## 使用 Mistral AI 模型

您可以使用 curl 命令通过以下模型名称向 Gemini Enterprise Agent Platform 端点发送请求：

- 对于 Mistral Medium 3，请使用 `mistral-medium-3`
- 对于 Mistral OCR (25.05)，请使用 `mistral-ocr-2505`
- 对于 Mistral Small 3.1 (25.03)，请使用 `mistral-small-2503`
- 对于 Codestral 2，请使用 `codestral-2`

如需详细了解如何使用 Mistral AI SDK，请参阅 [Mistral AI Gemini Enterprise Agent Platform 文档](https://docs.mistral.ai/deployment/cloud/vertex/)。

### 准备工作

如需将 Mistral AI 模型与 Gemini Enterprise Agent Platform 搭配使用，您必须执行以下步骤。必须启用 Agent Platform API (`aiplatform.googleapis.com`) 才能使用 Gemini Enterprise Agent Platform。如果您已有启用了 Agent Platform API 的项目，则可以使用该项目，而无需创建新项目。

1. 前往以下 Model Garden 模型卡片之一，然后点击**启用**：

  - [前往 Mistral Medium 3 模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-medium-3?hl=zh-cn)
  - [前往 Mistral OCR (25.05) 模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-ocr-2505?hl=zh-cn)
  - [前往 Mistral Small 3.1 (25.03) 模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-small-2503?hl=zh-cn)
  - [前往 Codestral 2 模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2?hl=zh-cn)

#### 对 Mistral AI 模型进行流式调用

以下示例对 Mistral AI 模型进行流式调用。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Mistral AI 模型的区域。
- `MODEL`：您要使用的[模型名称](../../index.md#model-list)。在请求正文中，不包括 `@` 模型版本号。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict
```

请求 JSON 正文：

```
{
"model": MODEL,
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": true
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
data: {
    "id": "0e9c8e69e5924f729b39bc60bac9e0be",
    "object": "chat.completion.chunk",
    "created": 1720807292,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "delta": {
              "content": "OUTPUT"
            },
            "finish_reason": null,
            "logprobs": null
        }
    ]
}

data: {
    "id": "0e9c8e69e5924f729b39bc60bac9e0be",
    "object": "chat.completion.chunk",
    "created": 1720807292,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "delta": {
              "content": "OUTPUT"
            },
            "finish_reason": null,
            "logprobs": null
        }
    ]
}
...
```

#### 对 Mistral AI 模型进行一元调用

以下示例对 Mistral AI 模型进行一元调用。

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Mistral AI 模型的区域。
- `MODEL`：您要使用的[模型名称](../../index.md#model-list)。在请求正文中，不包括 `@` 模型版本号。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `STREAM`：一个布尔值，用于指定是否流式传输回答。流式传输您的回答，以降低对最终使用延迟的感知度。设置为 `true` 可流式传输回答，设置为 `false` 可一次性返回所有回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。一个词元约为　3.5 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict
```

请求 JSON 正文：

```
{
"model": MODEL,
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": false
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
    "id": "e71d13ffb77344a08e34e0a22ea84458",
    "object": "chat.completion",
    "created": 1720806624,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "OUTPUT",
                "tool_calls": null
            },
            "finish_reason": "stop",
            "logprobs": null
        }
    ],
    "usage": {
        "prompt_tokens": 17,
        "total_tokens": 295,
        "completion_tokens": 278
    }
}
```

## Mistral AI 模型区域可用性和配额

对于 Mistral AI 模型，提供该模型的每个区域都有相应的配额。配额在每分钟查询次数 (QPM) 和每分钟词元数 (TPM) 中指定。TPM 包括输入和输出词元。

> **重要提示**：如果您向美国的区域级可用 API 发出请求，则所有可用 Mistral AI 模型的机器学习 (ML) 处理都会在美国进行；如果您向欧洲的区域级可用 API 发出请求，则上述处理都会在欧盟进行

。

| 型号 | 区域 | 配额 | 上下文长度 |
| --- | --- | --- | --- |
| Mistral Medium 3 |  |  |  |
| `us-central1` | - QPM: 90 - TPM: 315,000 | 128,000 |  |
| `europe-west4` | - QPM: 90 - TPM: 315,000 | 128,000 |  |
| Mistral OCR (25.05) |  |  |  |
| `us-central1` | - QPM：30 - 每个请求的页面数：30（1 页 = 100 万个输入 token 和 100 万个输出 token） | 30 页 |  |
| `europe-west4` | - QPM：30 - 每个请求的页面数：30（1 页 = 100 万个输入 token 和 100 万个输出 token） | 30 页 |  |
| Mistral Small 3.1 (25.03) |  |  |  |
| `us-central1` | - QPM：60 - TPM：200,000 | 128,000 |  |
| `europe-west4` | - QPM：60 - TPM：200,000 | 128,000 |  |
| Codestral 2 |  |  |  |
| `us-central1` | - QPM：1,100 - 输入 TPM：1,100,000 - 输出 TPM：110,000 | 128,000 个词元 |  |
| `europe-west4` | - QPM：1,100 - 输入 TPM：1,100,000 - 输出 TPM：110,000 | 128,000 个词元 |  |

如果要增加 Agent Platform 的任何配额，您可以使用 Google Cloud 控制台申请增加配额。如需详细了解配额，请参阅 [Cloud 配额概览](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。
