---
title: "Priority PayGo"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo?hl=zh-cn
---

优先级随用随付 (Priority PayGo) 使用方案可提供比标准随用随付 (Standard PayGo) 更稳定的性能，且无需像预配吞吐量那样预先做出承诺。

使用优先级随用随付时，您需要按 token 用量付费，费率高于标准随用随付。如需了解价格信息，请参阅 [Gemini Enterprise Agent Platform 价格页面](../generative-ai/pricing.md)。

## 何时使用 Priority PayGo

Priority PayGo 非常适合流量模式波动或不可预测的关键业务工作负载。以下是示例用例：

- 面向客户的虚拟助理
- Agentic Workflows 和跨智能体互动
- 研究模拟

## 支持的模型和位置

一般来说，`global`、`us` 和 `eu` 端点支持优先级随用随付。不过，某些模型（例如 Gemini 2.5 模型）可能不支持所有这三种端点。请查看 [Google 模型](google-models.md)中链接的各个模型页面，了解使用 Priority PayGo 时支持哪些端点。

当您向 `us` 或 `eu` 多区域端点发送 Priority PayGo 请求时，机器学习 (ML) 处理会根据[数据驻留](../resources/data-residency.md#ml-processing)承诺保留在该端点的管辖范围内。此承诺也适用于以下情况：

- 由于该多区域中没有可用的备用优先容量，因此请求会降级为标准 PayGo (`trafficType: ON_DEMAND`)。
- 预配吞吐量溢出流量会以 `X-Vertex-AI-LLM-Shared-Request-Type: priority` 标头发送。

如需查看支持区域级和多区域级机器学习处理的功能列表，请参阅[支持的功能](../resources/supported-capabilities.md)。

以下模型支持 Priority PayGo：

- [`gemini-4-neon`](gemini/4-neon.md)
- [`gemini-4-neon-cyber-permissive`](gemini/4-neon.md#cyber)
- [`gemini-4-hydrogen`](gemini/4-hydrogen.md)
- [`gemini-4-carbon`](gemini/4-carbon.md)
- [`gemini-4-carbon-cyber-permissive`](gemini/4-carbon.md#cyber)
- [`gemini-4-argon`](gemini/4-argon.md)
- [`gemini-4-argon-cyber-permissive`](gemini/4-argon.md#cyber)
- [`gemini-3.8-flash-cyber`](gemini/3-8-flash-cyber.md)
- [`gemini-3.8-flash`](gemini/3-8-flash.md)
- [`gemini-3.7-flash`](gemini/3-7-flash.md)
- [`gemini-3.6-flash`](gemini/3-6-flash.md)
- [`gemini-3.5-flash-lite`](gemini/3-5-flash-lite.md)
- [`gemini-3.1-flash-lite-image`](gemini/3-1-flash-lite-image.md)
- [`gemini-3-pro-image`](gemini/3-pro-image.md)
- [`gemini-nano-banana-2.1`](gemini/nano-banana-2-1.md)
- [`gemini-3.1-flash-image`](gemini/3-1-flash-image.md)
- [`gemini-3.5-flash`](gemini/3-5-flash.md)
- [`gemini-3.1-flash-lite`](gemini/3-1-flash-lite.md)
- [`gemini-3.1-pro-preview`](gemini/3-1-pro.md)
- [`gemini-3-flash-preview`](gemini/3-flash.md)
- [`gemini-2.5-pro`](gemini/2-5-pro.md)
- [`gemini-2.5-flash`](gemini/2-5-flash.md)
- [`gemini-2.5-flash-lite`](gemini/2-5-flash-lite.md)

## 使用优先级随用随付

如需使用 Priority PayGo 向 Gemini API 发送请求，您必须在请求中添加 `X-Vertex-AI-LLM-Shared-Request-Type` 标头。您可以通过以下两种方式使用 Priority PayGo：

- 使用预配吞吐量配额（如有），并溢出到优先级随用随付。
- 仅使用优先级随用随付。

以下示例使用 `global` 端点。如需改为将请求发送到多区域端点，请将 `global` 替换为 `us` 或 `eu`。对于 REST 请求，您还必须将 `aiplatform.googleapis.com` 主机名替换为 `aiplatform.us.rep.googleapis.com` 或 `aiplatform.eu.rep.googleapis.com`。如需了解详情，请参阅[多区域端点](../resources/locations.md#multi-region_endpoints)。

### 使用优先级随用随付，同时将预配吞吐量用作默认设置

如需在使用优先级随用随付之前先利用任何可用的预配吞吐量配额，请在请求中添加标头 `X-Vertex-AI-LLM-Shared-Request-Type: priority`，如以下示例所示。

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

初始化 GenAI 客户端，以使用优先级随用随付。执行此步骤后，您无需进一步调整代码，即可在同一客户端上使用 Priority PayGo 与 Gemini API 进行交互。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST

设置您的环境后，您可以使用 REST 测试文本提示词。以下示例会向发布方模型端点发送请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_ID`：您要为其初始化 Priority PayGo 的模型的模型 ID。如需查看支持 Priority PayGo 的模型列表，请参阅[模型版本](priority-paygo.md#supported-models)。
- `PROMPT_TEXT`：要包含在提示中的文本说明。
   JSON。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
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
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- 使用 [`generateContent`](../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。

### 仅使用优先级随用随付

如需仅使用 Priority PayGo，请在请求中添加标头 `X-Vertex-AI-LLM-Request-Type: shared` 和 `X-Vertex-AI-LLM-Shared-Request-Type: priority`，如以下示例所示。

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

初始化 GenAI 客户端，以使用优先级随用随付。执行此步骤后，您无需进一步调整代码，即可在同一客户端上使用 Priority PayGo 与 Gemini API 进行交互。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL_ID`：您要为其初始化 Priority PayGo 的模型的模型 ID。如需查看支持 Priority PayGo 的模型列表，请参阅[模型版本](priority-paygo.md#supported-models)。
- `PROMPT_TEXT`：要包含在提示中的文本说明。
   JSON。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Request-Type: shared" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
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
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- 使用 [`generateContent`](../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 方法请求在回答完全生成后返回回答。
      为了降低真人观众对于延迟的感知度，请使用 [`streamGenerateContent`](../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 方法在生成回答时流式传输回答。
- 多模态模型 ID 位于网址末尾且位于方法之前（例如 `gemini-3.5-flash`）。此示例可能还支持其他模型。

## 验证优先级随用随付用量

您可以根据响应中的流量类型来验证请求是否使用了 Priority PayGo，如以下示例所示。

### Python

您可以从响应中的 `traffic_type` 字段验证请求是否使用了 Priority PayGo。如果您的请求是使用优先级随用随付处理的，则 `traffic_type` 字段会设置为 `ON_DEMAND_PRIORITY`。

```python
sdk_http_response=HttpResponse(
  headers=<dict len=9>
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
  traffic_type=<TrafficType.ON_DEMAND_PRIORITY: 'ON_DEMAND_PRIORITY'>
) automatic_function_calling_history=[] parsed=None
```

### REST

您可以从响应中的 `trafficType` 字段验证请求是否使用了 Priority PayGo。如果您的请求是使用优先级随用随付处理的，则 `trafficType` 字段会设置为 `ON_DEMAND_PRIORITY`。

```json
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
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

## 吞吐量限制

Priority PayGo 在组织级层为每个模型提供基准吞吐量限制，以每分钟消耗调整后的 token 数 (TPM) 为单位：

- **Gemini Pro、Neon、Carbon 和 Argon 模型**：每分钟 10,000,000 个 token
- **Gemini Flash、Flash-Lite 和 Hydrogen 模型**：每分钟 50,000,000 个 token

这些限额会立即对您的组织生效。没有磨合期，也无需在达到这些折扣之前建立持续用量。与[标准 PayGo](standard-paygo.md#usage-tiers-and-throughput) 类似，模型系列显示的吞吐量限制会单独应用于该系列中的每个模型。

这些 TPM 限制衡量的是*经过消耗调整*的 token，而不是原始 token 数量。Agent Platform 使用预配吞吐量所用的每个模型的[消耗率](provisioned-throughput/measure-provisioned-throughput.md#gsu-burndown-rate)来计算 token 使用量：

- **缓存的输入 token**：使用模型的缓存消耗率，以折扣费率读取隐式或显式[上下文缓存](context-cache/context-cache-overview.md)计数。例如，如果缓存折扣为 95%，则每个缓存的输入 token 仅计为 0.05 个 token，计入 TPM 限制。缓存命中可让您在相同限制内处理更多原始输入 token。
- **输出和多模态 token**：输出 token（包括思考 token）和非文本输入 token 计数，使用模型的消耗乘数。

如需了解各模型的确切乘数和缓存折扣，请参阅[支持的模型和消耗率](provisioned-throughput/supported-models.md)。

超出限额的流量不会自动降级。当有可用容量时，Agent Platform 会继续优先处理该流量，并按优先级随用随付费率计费。只有在没有空闲容量来优先处理请求时，请求才会降级为标准随用随付，并且这些请求会按标准随用随付费率计费。

您可以根据响应来验证请求是否已降级。对于降级为标准 PayGo 的请求，流量类型会设置为 `ON_DEMAND`。如需了解详情，请参阅[验证 Priority PayGo 用量](../index.md#verify-usage)。

为降低降级几率，请在每分钟内平滑流量，而不是发送急剧的秒级峰值。如果您的工作负载需要更高的限制，请与您的销售团队联系。对于需要专用、有保障的容量的工作负载，请参阅[预配吞吐量](provisioned-throughput.md)。

## 后续步骤

- 如需详细了解预配吞吐量，请参阅[预配吞吐量](provisioned-throughput.md)。
- 如需了解 Agent Platform 的配额和限制，请参阅 [Gemini Enterprise Agent Platform 配额和限制](quotas.md)。
- 如需详细了解 Google Cloud 配额和系统限制，请参阅 [Cloud 配额文档](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。
