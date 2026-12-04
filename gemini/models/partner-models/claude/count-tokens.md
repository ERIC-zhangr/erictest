---
title: "计算 Claude 模型的词元数"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens?hl=zh-cn
---

借助 `count-tokens` 端点，您可以在将消息发送到 Claude 之前确定消息中的词元数，从而帮助您就提示和使用情况做出明智的决策。

免费使用 `count-tokens` 端点。

## 支持的 Claude 模型

以下模型支持计算词元数：

- [Google Cloud 上的 Anthropic Claude Sonnet 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5.2](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5.1](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Fable 5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.8](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.7](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.6](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.6](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Opus 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Haiku 5.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5?hl=zh-cn)
- [Google Cloud 上的 Anthropic Claude Haiku 4.5](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5?hl=zh-cn)
- [Google Cloud 上的 Claude 3.5 Haiku](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku?hl=zh-cn)

## 支持的区域

以下区域支持计算词元数：

- `global`
- `us`
- `eu`
- `asia-southeast1`

## 计算基本消息中的 token 数

如需计算词元数，请向 `count-tokens` 端点发送 `rawPredict` 请求。请求正文必须包含您要针对其计数词元数的模型的模型 ID。

> **注意：**如果您的组织通过许可清单强制执行 `constraints/vertexai.allowedModels` 组织政策限制条件，则您必须将 `publishers/anthropic/models/count-tokens:predict` 添加到允许的值 (`allowedValues`) 中。除了要统计其 token 数量的 Claude 模型（例如 `publishers/anthropic/models/claude-sonnet-5:predict`）之外，还要添加此值。如需了解详情，请参阅[控制对 Model Garden 模型的访问权限](../../control-model-access.md)。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Anthropic Claude 模型的[区域](../../../index.md#regions)。如需使用全球端点，请参阅[指定全球端点](../use-partner-models.md#global)。
- `MODEL`：要对其计算词元数的[模型](../../../index.md#model-list)。
- `ROLE`：与消息关联的角色。您可以指定 `user` 或 `assistant`。第一条消息必须使用 `user` 角色。  Claude 模型使用交替的 `user` 和 `assistant` 回合运行。如果最终消息使用 `assistant` 角色，则回答内容会立即从该消息中的内容继续。您可以使用它来限制模型的部分回答。
- `CONTENT`：`user` 或 `assistant` 消息的内容（如文本）。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict
```

请求 JSON 正文：

```
{
  "model": "MODEL",
  "messages": [
    {
      "role": "user",
      "content":"how many tokens are in this request?"
    }
  ],
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{ "input_tokens": 14 }
```

如需了解如何使用工具、图片和 PDF 计算消息中的词元数，请参阅 [Anthropic 的文档](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)。

## 配额

默认情况下，`count-tokens` 端点的配额为每分钟 2,000 个请求。
