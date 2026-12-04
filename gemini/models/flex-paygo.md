---
title: "Flex PayGo"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

> **注意：**Flex PayGo 仅在部分 Gemini 3.8 Flash 及更早的模型中受支持。较新的 Gemini 模型（例如 Gemini 4 Argon）不支持此功能。现有的[受支持模型](../index.md#supported-models)仍然可用。请考虑改用以下选项之一：
>
>
>
>
> - **[Batch API](capabilities/batch-inference.md)**：最适合对延迟不敏感的大批量离线作业
> - **[延迟层级](deferred-tier.md)**：最适合第三方和自定义智能体的异步智能体和工具调用工作负载

灵活随用随付 (Flex PayGo) 是一种经济实惠的方案，适用于可以容忍更长响应时间和更高限制的非关键工作负载，让您能够访问 Gemini 模型。与标准 PayGo 相比，Flex PayGo 可享受 50% 的折扣。

## 何时使用 Flex PayGo

Flex PayGo 非常适合对时间不敏感的同步、可容忍延迟和非关键任务。以下是示例用例：

- 离线分析文本、文档、图片、音频和视频文件
- 模型质量评估
- 数据注解和标签
- 文档翻译
- 构建商品清单

[批量推理](capabilities/batch-inference.md)可提高每天处理数千亿个 token 的大型 24 小时工作负载的吞吐量和成功率。

## 支持的模型和位置

以下 Gemini 模型仅在 `global` 端点中支持 Flex PayGo。Flex PayGo 不支持单区域或多区域端点。

- [`gemini-3.8-flash-cyber`](gemini/3-8-flash-cyber.md)
- [`gemini-3.8-flash`](gemini/3-8-flash.md)
- [`gemini-3.7-flash`](gemini/3-7-flash.md)
- [`gemini-3.6-flash`](gemini/3-6-flash.md)
- [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md)
- [`gemini-3.1-flash-lite-image`](gemini/3-1-flash-lite-image.md)
- [`gemini-3-pro-image`](gemini/3-pro-image.md)
- [`gemini-3.1-flash-image`](gemini/3-1-flash-image.md)
- [`gemini-3.5-flash`](gemini/3-5-flash.md)
- [`gemini-3.1-flash-lite`](gemini/3-1-flash-lite.md)
- [`gemini-3.1-pro-preview`](gemini/3-1-pro.md)
- [`gemini-3-flash-preview`](gemini/3-flash.md)

## 请求载荷限制

对于载荷直接包含在请求正文中的请求，Flex PayGo 请求的总载荷大小上限为 20 MB。如需处理更大的文件，请在请求中提供 Cloud Storage URI。

## 使用灵活随用随付

如需使用 Flex PayGo 向 Gemini API 发送请求，您必须在请求中添加 `X-Vertex-AI-LLM-Shared-Request-Type` 标头。您可以通过以下两种方式使用 Flex PayGo：

- 使用预配吞吐量配额（如有），然后使用灵活随用随付。
- 仅使用 Flex PayGo。

请注意，使用 Flex PayGo 的请求的预期延迟时间比 Standard PayGo 长。

您可以将请求超时设置为最长 30 分钟。

### 使用 Flex PayGo，同时将预配吞吐量用作默认方案

如需在采用 Flex PayGo 之前利用任何可用的预配吞吐量配额，请在请求中添加标头 `X-Vertex-AI-LLM-Shared-Request-Type: flex`，如以下示例所示。

### Python

#### 安装

```
pip install --upgrade google-genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

初始化生成式 AI 客户端，以便使用 Flex PayGo。完成此步骤后，您无需进一步调整代码，即可在同一客户端上使用 Flex PayGo 与 Gemini API 进行交互。

> 您可以使用 `timeout` 参数替换默认超时。超时时间以毫秒为单位。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex"
      },
    # timeout = 600000  # Timeout in milliseconds
  )
)
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换。

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_ID`：要为其初始化 Flex PayGo 的模型的模型 ID。如需查看支持 Flex PayGo 的模型列表，请参阅[模型版本](flex-paygo.md#supported-models)。
- `PROMPT_TEXT`：要包含在提示中的文本说明。
   JSON。

> 您可以通过设置 `X-Server-Timeout` 标头来替换默认超时。超时时间以秒为单位。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Server-Timeout: 600" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: flex" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

您应该收到类似以下内容的 JSON 响应。

```bash
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中任何冲突的位置都会被忽略。

### 仅使用 Flex PayGo

如需仅使用 Flex PayGo，请在请求中添加标头 `X-Vertex-AI-LLM-Request-Type: shared` 和 `X-Vertex-AI-LLM-Shared-Request-Type: flex`，如以下示例所示。

### Python

#### 安装

```
pip install --upgrade google-genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

初始化生成式 AI 客户端，以便使用 Flex PayGo。完成此步骤后，您无需进一步调整代码，即可在同一客户端上使用 Flex PayGo 与 Gemini API 进行交互。

> 您可以使用 `timeout` 参数替换默认超时。超时时间以毫秒为单位。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex"
      },
    # timeout = 600000  # Timeout in milliseconds
  )
)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_ID`：要为其初始化 Flex PayGo 的模型的模型 ID。如需查看支持 Flex PayGo 的模型列表，请参阅[模型版本](flex-paygo.md#supported-models)。
- `PROMPT_TEXT`：要包含在提示中的文本说明。
   JSON。

> 您可以通过设置 `X-Server-Timeout` 标头来替换默认超时。超时时间以秒为单位。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Server-Timeout: 600" \
  -H "X-Vertex-AI-LLM-Request-Type: shared" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: flex" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

您应该收到类似以下内容的 JSON 响应。

```bash
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```

请注意此示例网址中的以下内容：

- 使用 [`generateContent`](../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。
- 使用区域级 API 端点（例如 `us-central1`）时，端点网址中的区域决定了请求的处理位置。资源路径中任何冲突的位置都会被忽略。

## 验证 Flex PayGo 使用情况

您可以根据响应中的流量类型来验证请求是否使用了 Flex PayGo，如以下示例所示。

### Python

您可以通过响应中的 `traffic_type` 字段验证请求是否使用了 Flex PayGo。如果您的请求是使用 Flex PayGo 处理的，则 `traffic_type` 字段会设置为 `ON_DEMAND_FLEX`。

```python
sdk_http_response=HttpResponse(
  headers=
) candidates=[Candidate(
  avg_logprobs=-0.539712212302468,
  content=Content(
    parts=[
      Part(
        text="""Response to sample request.
        """
      ),
    ],
    role='model'
  ),
  finish_reason=<FinishReason.STOP: 'STOP'>
)] create_time=datetime.datetime(2025, 12, 3, 20, 32, 55, 916498, tzinfo=TzInfo(0)) model_version='gemini-2.5-flash' prompt_feedback=None response_id='response_id' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=1408,
  candidates_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=1408
    ),
  ],
  prompt_token_count=5,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=5
    ),
  ],
  thoughts_token_count=1356,
  total_token_count=2769,
  traffic_type=<TrafficType.ON_DEMAND_FLEX: 'ON_DEMAND_FLEX'>
) automatic_function_calling_history=[] parsed=None
```

### REST

您可以通过响应中的 `trafficType` 字段验证请求是否使用了 Flex PayGo。如果您的请求是使用 Flex PayGo 处理的，则 `trafficType` 字段会设置为 `ON_DEMAND_FLEX`。

```restructuredtext
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```

## Flex 随用随付的额外配额

除了内容生成请求的可用配额（包括溢出流量的预配吞吐量配额）之外，利用 Flex PayGo 的请求还受以下配额限制：

| 说明 | 项目中每个基本模型的 QPM |
| --- | --- |
| 项目中每个基础模型的配额请求（使用 Flex PayGo） | 3000 |

## 后续步骤

        资源

### [生成式 AI 配额和限制](quotas.md)

专门与 Agent Platform 相关的配额和限制。

        资源

### [Agent Platform 配额和限制](../machine-learning/quotas.md)

与 Agent Platform 相关的配额和限制，不包括特定于产品的限制。

        概览

### [Google Cloud 配额](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)

了解 Google Cloud 如何限制 Google Cloud 项目可使用的资源数量，以及配额如何应用于一系列资源类型，包括硬件、软件和网络组件。
