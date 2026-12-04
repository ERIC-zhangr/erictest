---
title: "Meta 的 Muse 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta?hl=zh-cn
---

> **注意**：Meta 模型不是 Google 产品，其在 Gemini Enterprise Agent Platform 中的可用性受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“AI/机器学习服务”部分中“单独提供的服务”条款以及相关模型卡片中的单独条款的约束。

Meta 的 Muse 模型可在 Agent Platform 上作为托管式 API 使用。您可以流式传输回答，以降低最终用户对延迟时间的感知度。流式回答使用*服务器发送的事件* (SSE) 来逐步流式传输回答。

## 受管理的 Meta 模型

Meta 提供了以下模型，可在 Agent Platform 中使用。如需查找和启用 Meta 模型，请前往 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn) 中的模型卡片。

### Meta 的 Muse Wonder

[Meta 的 Muse Wonder](meta/muse-wonder-1-0.md) 是一款高性能推理模型，专为复杂的软件工程和长跨度智能体工作而打造。在多步骤编码、自主智能体和计算机使用工作流中，它会规划任务、委派给子智能体、并行调用工具，并从错误中恢复。

### Meta 的 Muse Ember

[Meta 的 Muse Ember](meta/muse-ember-1-0.md) 是一款高效的推理模型，专为处理大量代理任务而构建，包括工具调用、编码子任务、路由、提取和长文档处理。将其与 Muse Wonder 或 Muse Spark 1.3 搭配使用，可实现多步规划和推理。

### Meta 的 Muse Spark 1.3

[Meta 的 Muse Spark 1.3](meta/muse-spark-1-3.md) 是一款推理模型，专为 Agentic Workflows 和竞技编程而训练。它支持内置工具调用，并支持 Model Context Protocol (MCP) 和 100 万 token 上下文窗口，可用于执行多步骤任务。

## 使用 Meta 模型

Meta 的 Muse 模型通过 `global` 端点上与 OpenAI 兼容的无状态 [Responses API](../../reference/rest/v1/projects.locations.publishers.v1.responses.md) 提供。不支持 Chat 补全和有状态响应存储 (`store: true`)。向 `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses` 发送 `POST` 请求，并在 `model` 字段中传递裸模型 ID（`muse-wonder-1.0`、`muse-ember-1.0` 或 `muse-spark-1.3`）。

发送请求时，请注意以下参数详情：

- **输入：**支持文本和图片输入。不支持音频、视频和 PDF 输入。
- **推理工作量：**将 `reasoning.effort` 设置为 `minimal`、`low`、`medium`、`high` 或 `xhigh`（`Muse Ember` 还支持 `max`）。不支持 `none`。
- **工具调用：**`tool_choice` 仅支持 `auto`（不支持 `none`、`required` 和命名函数选项）。

以下示例向全球端点上的 Muse Wonder 发送提示请求。将 `PROJECT_ID` 替换为您的Google Cloud 项目 ID。

### REST (curl)

```
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses" \
  -d '{
    "model": "muse-wonder-1.0",
    "reasoning": {"effort": "high"},
    "input": "Write a Python binary search function with type annotations.",
    "max_output_tokens": 4096,
    "stream": false
  }'
```

### Python (OpenAI SDK)

安装 `openai` 和 `google-auth` 库 (`pip install --upgrade openai google-auth`)，设置[应用默认凭证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn) (`gcloud auth application-default login`)，然后发送请求：

```
import google.auth
import google.auth.transport.requests
from openai import OpenAI

PROJECT_ID = "PROJECT_ID"
LOCATION = "global"

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())

client = OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/meta/v1",
    api_key=credentials.token,
)

response = client.responses.create(
    model="muse-wonder-1.0",
    reasoning={"effort": "high"},
    input="Write a Python binary search function with type annotations.",
    max_output_tokens=4096,
)
print(response.output_text)
```
