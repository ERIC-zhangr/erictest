---
title: "Gemini 4 Neon 开发者指南"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon?hl=zh-cn
---

> **注意：**Gemini 4 Neon 是 Google 前沿模型，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 34 条的约束，而 [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber) 是 Google Frontier 网络模型，受第 31 条的约束（请参阅[滥用行为监控](../abuse-monitoring.md#google-frontier-models)）。

**Gemini 4 Neon** 是我们专为复杂编码、分析推理和生产级企业工作流而构建的模型。Carbon 负责处理最棘手的长跨度项目，Hydrogen 负责快速执行日常任务，而 Neon 则兼顾深度和效率，可快速高效地为复杂的高频工作流提供前沿推理。

本文档介绍了 Neon 的关键功能、其强制执行的 API 惯例、如何从 Gemini 3.1 Pro、Gemini 4 Argon 和 Gemini 3.8 Flash 迁移到 Neon，以及快速入门。如需大致了解 Gemini 4 系列，请参阅 [Gemini 4 使用入门](../start/get-started-with-gemini-4.md)。

## Gemini 4 Neon 的主要功能

Gemini 4 Neon 包含以下功能：

- **统一的输入和输出 Token 限制**：Neon 具有统一的 1,048,576 个 Token 的限制，其中包含输入和输出 Token（输出包括思考过程、函数调用和最终回答）。
- **长解码（最多 1,048,576 个 token）**：Neon 在 [Interactions API](../capabilities/interactions.md) 和 `GenerateContent` (`v1beta1`) 上，将生成长度从单个 65,536 token 的前台片段（流式或非流式）扩展到最多 1,048,576 个 token（减去输入 token）。Google Gen AI SDK 会自动跨片段处理 `continuation_token`，您也可以运行异步服务器管理的后台解码 (`background=true`)，或在自定义延续循环中管理 `continuation_token`。
- **思考等级**：Neon 支持 `LOW`、`MEDIUM`、`HIGH`（`gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 的默认等级）以及 `XHIGH`。
- **多模型编排**：使用 `gemini-4-neon` 规划和验证多步骤软件工程或分析工作流，并将 `previous_interaction_id` 传递给 [Interactions API](../capabilities/interactions.md) 上的 `gemini-4-hydrogen` 子智能体，以实现更低延迟的工作器执行。
- **具有持久缓存的隐式缓存**：隐式缓存会自动应用于 4,096 个或更多 token 的共享提示前缀，并且默认启用持久缓存。不支持显式上下文缓存。
- **Office 和 OpenDocument 文件输入**：除了 PDF 和纯文本之外，Neon 还接受 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）和 OpenDocument（`.odt`、`.odp`、`.ods`）文件，这些文件可以以内嵌方式或从 Cloud Storage 传入 `GenerateContent` 和 [Interactions API](../capabilities/interactions.md)，包括在[多模态 `FunctionResponse` 部分](../tools/function-calling.md#mm-fr)中。
- **智能体视频理解**：智能体视频理解功能已正式版，默认处于关闭状态。

> **注意：**为维护平台可靠性、容量和安全性，Gemini 4 Neon 仅面向特定地区的经过验证的企业客户提供。

## 快速入门

在开始之前，您必须使用应用默认凭证 (ADC) 或 API 密钥向 Gemini Enterprise Agent Platform 进行身份验证。如需了解详情，请参阅 [Agent Platform 使用入门](../start.md)。

在以下代码块中，将 `PROJECT_ID` 替换为您的项目 ID。

### 在 Agent Studio 中试用

如需在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-neon&hl=zh-cn) 界面中测试提示并配置 `gemini-4-neon`，请执行以下操作：

1. 在 Google Cloud 项目中打开 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-neon&hl=zh-cn)，然后在 Gemini 组下选择`gemini-4-neon`。
2. 在**模型设置**中，配置以下选项：

  - **思考等级**：选择 `Low`、`Medium`、`High`（默认）或 `Extra high`。
  - **区域**：选择 `global`、`us` 或 `eu`。
  - **输出 token 限制**：设置为 `32,768` 到 `1,048,576` 之间的值（默认值为 `1,048,576`）。Agent Studio 会自动处理超出单次请求限制的回答的延续令牌。

### 安装

升级到最新的 Google Gen AI SDK。如需在 Interactions API 上自动接力，需要使用 `google-genai >= 2.34.0`（Python 版）、`@google/genai >= 2.32.0`（JavaScript/TypeScript 版）、`>= 1.77.0`（Go 版）或 `>= 1.80.0`（Java 版）（在 `GenerateContent` 上，自动接力需要使用 `>= 2.30.1` [Python 版]、`>= 2.29.1` [JavaScript/TypeScript 版]、`>= 1.74.0` [Go 版]、`>= 1.77.0` [Java 版]、`>= 1.26.0` [.NET 版] 或 `>= 1.6.0` [Kotlin 版]）：

```bash
pip install --upgrade "google-genai>=2.34.0"
```

### 基本请求

使用 Google Gen AI SDK 或 REST 向 `gemini-4-neon` 发送请求：

### Python (GenerateContent)

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-4-neon",
    contents="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",  # Default: "HIGH" (Valid: "LOW", "MEDIUM", "HIGH", "XHIGH")
        ),
    ),
)
print(response.text)
```

### Python (Interactions API)

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

# Turn 1: Initial request (stored server-side by default)
turn1 = client.interactions.create(
    model="gemini-4-neon",
    input="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    store=True,
    generation_config={"thinking_level": "high"},
)
print(turn1.output_text)

# Turn 2: Continue the conversation using previous_interaction_id
turn2 = client.interactions.create(
    model="gemini-4-neon",
    input="Add a bounded backpressure policy and unit tests for concurrent writers.",
    previous_interaction_id=turn1.id,
    generation_config={"thinking_level": "high"},
)
print(turn2.output_text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-neon:generateContent" \
-d '{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingConfig": {
      "thinkingLevel": "HIGH"
    }
  }
}'
```

### 结构化输出

如需生成符合架构的 JSON 输出，请配置 `response_mime_type` 和 `response_schema`：

```python
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

class ArchitectureReview(BaseModel):
    component: str = Field(description="Service or module name")
    bottlenecks: list[str] = Field(description="Throughput or latency bottlenecks")
    recommended_changes: list[str] = Field(description="Concrete refactoring steps")

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-4-neon",
    contents="Review a synchronous order-processing pipeline backed by a single primary database at 15,000 writes/sec.",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ArchitectureReview,
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
    ),
)
print(response.text)
```

### 使用 Hydrogen 进行多模型编排

在 [Interactions API](../capabilities/interactions.md) 中，您可以将 `gemini-4-neon` 用作规划器或验证方，并将 `previous_interaction_id` 传递给 `gemini-4-hydrogen`，以更低的延迟时间运行限定范围的工作器子智能体步骤：

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Step 1: Plan the workflow with Gemini 4 Neon
plan_turn = client.interactions.create(
    model="gemini-4-neon",
    input="Design a 3-step plan to migrate our REST order service to gRPC in Go.",
    store=True,
)

# Step 2: Run an individual step with Gemini 4 Hydrogen using previous_interaction_id
exec_turn = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Implement step 1 (.proto service definition) from the plan.",
    previous_interaction_id=plan_turn.id,
)
print(exec_turn.output_text)
```

### 长解码示例

默认情况下，单个前台 API 段最多可生成 65,536 个输出 token（流式或非流式），其中输出包括思考过程、函数调用和最终回答。如需生成最多 1,048,576 个 token（减去输入 token）的补全内容，请在 [Interactions API](../capabilities/interactions.md) 或 `GenerateContent` 上使用长解码。如需了解延续选项、状态转换和验证规则，请参阅[长解码](../../index.md#long-decodes)。

> **注意：**长解码 (`continuation_token`) 需要使用 `v1beta1` API，Google Gen AI SDK 默认使用该 API。对于直接 REST 调用，请使用 `/v1beta1/` 端点路径（请参阅[已知问题](../../index.md#known-issues)）。

#### 通过 Interactions API 使用长解码

在 `google-genai >= 2.34.0` (Python)、`@google/genai >= 2.32.0` (JavaScript/TypeScript)、Go `>= 1.77.0` 和 Java `>= 1.80.0` 中，只要某个片段返回 `status="requires_continuation"`，`interactions.create()` 就会自动跨片段跟踪 `continuation_token`。您也可以选择退出 (`automatic_continuation=False`) 以运行自定义存储 (`store=True`) 或无状态 (`store=False`) 循环：

### Python（SDK 自动）

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Automatic continuation is enabled by default in google-genai >= 2.34.0.
# Unary calls merge all segments into one Interaction with summed usage.
interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Write a complete formal proof of the prime number theorem.",
    generation_config={
        "max_output_tokens": 256000,
        "thinking_level": "high",
    },
)
print(interaction.output_text)
print(f"Merged segment IDs: {interaction.continuation_ids}")
print(f"Initial input tokens: {interaction.usage.initial_input_tokens}")

# Streaming yields events across all segments in order. Intermediate segments
# emit interaction.completed with status="requires_continuation".
stream = client.interactions.create(
    model="gemini-4-neon",
    input="Write a complete formal proof of the prime number theorem.",
    stream=True,
    generation_config={
        "max_output_tokens": 256000,
        "thinking_level": "high",
    },
)
for event in stream:
    if event.event_type == "step.delta" and getattr(event.delta, "text", None):
        print(event.delta.text, end="", flush=True)
    elif (
        event.event_type == "interaction.completed"
        and event.interaction.status != "requires_continuation"
    ):
        print(f"\nFinal status: {event.interaction.status}")

# Optional: Delete each stored server segment (last segment first) before its 7-day TTL expires.
for segment_id in reversed(interaction.continuation_ids or [interaction.id]):
    client.interactions.delete(id=segment_id)

# Set automatic_continuation=False to return after a single segment.
single_segment = client.interactions.create(
    model="gemini-4-neon",
    input="Write a complete formal proof of the prime number theorem.",
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
    automatic_continuation=False,
)
```

### Python（自定义循环）

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

prompt = "Write a complete formal proof of the prime number theorem."

# Stored loop (store=True, default): chain previous_interaction_id + continuation_token
# without resending input.
segment = client.interactions.create(
    model="gemini-4-neon",
    input=prompt,
    store=True,
    generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
    automatic_continuation=False,
)
full_text = segment.output_text or ""

while segment.status == "requires_continuation" and segment.continuation_token:
    segment = client.interactions.create(
        model="gemini-4-neon",
        previous_interaction_id=segment.id,
        continuation_token=segment.continuation_token,
        generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
        automatic_continuation=False,
    )
    full_text += segment.output_text or ""

# If status == "incomplete", max_output_tokens was exhausted; raise max_output_tokens to continue.
if segment.status == "incomplete" and segment.continuation_token:
    segment = client.interactions.create(
        model="gemini-4-neon",
        previous_interaction_id=segment.id,
        continuation_token=segment.continuation_token,
        generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
    )
    full_text += segment.output_text or ""

# Stateless loop (store=False): resend original input + continuation_token
# with no previous_interaction_id.
stateless_seg = client.interactions.create(
    model="gemini-4-neon",
    input=prompt,
    store=False,
    generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
    automatic_continuation=False,
)
stateless_text = stateless_seg.output_text or ""
while stateless_seg.status == "requires_continuation" and stateless_seg.continuation_token:
    stateless_seg = client.interactions.create(
        model="gemini-4-neon",
        input=prompt,
        store=False,
        continuation_token=stateless_seg.continuation_token,
        generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
        automatic_continuation=False,
    )
    stateless_text += stateless_seg.output_text or ""
```

### REST（存储）

```bash
# Segment 1: Start a stored interaction (store=true by default)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'

# Segment 2: When status is "requires_continuation", pass previous_interaction_id
# and continuation_token without resending input
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "store": true,
    "previous_interaction_id": "SEGMENT_1_ID",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'
```

### REST（无状态）

```bash
# Segment 1: Stateless interaction (store=false)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "store": false,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'

# Segment 2: Resend the original input and continuation_token (no previous_interaction_id)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "store": false,
    "input": "Write a complete formal proof of the prime number theorem.",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'
```

对于异步服务器管理执行（`background=True` 搭配 `store=True`）或从流式检查点恢复（`interaction.status_update` 事件从 65,536 个输出词元开始发出，之后每 5,000 个词元发出一次），请使用以下模式：

### Python（后台）

```python
import time
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Start a server-managed background long decode (requires store=True)
interaction = client.interactions.create(
    model="gemini-4-neon",
    input="Write a complete formal proof of the prime number theorem.",
    background=True,
    store=True,
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
)

while interaction.status in ("queued", "in_progress"):
    time.sleep(10)
    interaction = client.interactions.get(id=interaction.id)

print(f"Status: {interaction.status}")
print(interaction.output_text)

# Optional: Cancel an in-progress background interaction and resume later
# from its persisted checkpoint continuation_token (if >= 65,536 tokens decoded).
# canceled = client.interactions.cancel(id=interaction.id)
# if canceled.continuation_token:
#     resumed = client.interactions.create(
#         model="gemini-4-neon",
#         previous_interaction_id=canceled.id,
#         continuation_token=canceled.continuation_token,
#         background=True,
#         generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
#     )
```

### REST（后台）

```bash
# Start a server-managed background long decode (requires store=true)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "background": true,
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'

# Poll the interaction until status reaches "completed", "incomplete", "failed", or "cancelled"
curl -s -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"

# Optional: Cancel an in-progress background decode
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel"

# Optional: Resume a canceled background decode from its checkpoint continuation_token
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "background": true,
    "store": true,
    "previous_interaction_id": "INTERACTION_ID",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'
```

### Python（流式检查点）

```python
from google import genai
from google.genai import errors

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# With default automatic_continuation=True, stream=True automatically
# reconnects from the latest interaction.status_update checkpoint (65,536
# output tokens, then every 5,000 tokens) if no output was yielded after the
# checkpoint. If a disconnect occurs after output was yielded since the last
# checkpoint, the SDK raises ContinuationInterruptedError so you can resume
# from err.continuation_token.
stream = client.interactions.create(
    model="gemini-4-neon",
    input="Write a complete formal proof of the prime number theorem.",
    stream=True,
    store=True,
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
)

try:
    for event in stream:
        if event.event_type == "step.delta" and getattr(event.delta, "text", None):
            print(event.delta.text, end="", flush=True)
except errors.ContinuationInterruptedError as err:
    # Resuming from a mid-segment checkpoint regenerates any output yielded
    # after that checkpoint.
    if err.interaction_id and err.continuation_token:
        resumed_stream = client.interactions.create(
            model="gemini-4-neon",
            previous_interaction_id=err.interaction_id,
            continuation_token=err.continuation_token,
            stream=True,
            store=True,
            generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
        )
        for event in resumed_stream:
            if event.event_type == "step.delta" and getattr(event.delta, "text", None):
                print(event.delta.text, end="", flush=True)
```

### REST（流式检查点）

```bash
# Start a streaming interaction; save interaction.id from interaction.created
# and the latest continuation_token from interaction.status_update SSE events
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "stream": true,
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'

# Resume a dropped stream from the last saved checkpoint continuation_token
# (for store=false, resend the original input instead of previous_interaction_id)
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-neon",
    "stream": true,
    "store": true,
    "previous_interaction_id": "SEGMENT_ID",
    "continuation_token": "CHECKPOINT_CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'
```

#### 将长解码与 GenerateContent 搭配使用

在 `GenerateContent` (`v1beta1`) 上，对于流式或非流式请求，将 `max_output_tokens` 设置为大于 65,536（最多 1,048,576）。当 `finish_reason` 为 `CONTINUATION` 时，Google Gen AI SDK 会自动在各个片段中遵循 `continuation_token`（在 `GenerateContentConfig` 中设置 `automatic_continuation=False` 即可停用），或者您也可以在自定义循环中传递 `continuation_token`：

### Python（SDK - 推荐）

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

# Automatic continuation is enabled by default in google-genai >= 2.30.1.
# Chunks across all continuation requests are yielded as a single stream.
for chunk in client.models.generate_content_stream(
    model="gemini-4-neon",
    contents="Write a complete formal proof of the prime number theorem.",
    config=types.GenerateContentConfig(
        max_output_tokens=256000,
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
    ),
):
    print(chunk.text, end="")

# Set automatic_continuation=False to disable automatic continuation.
for chunk in client.models.generate_content_stream(
    model="gemini-4-neon",
    contents="Write a complete formal proof of the prime number theorem.",
    config=types.GenerateContentConfig(
        max_output_tokens=200000,
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
        automatic_continuation=False,
    ),
):
    print(chunk.text, end="")
```

### REST（自定义接续循环）

```bash
# Request 1: Initial request with maxOutputTokens > 65,536
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-neon:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{"text": "Write a complete formal proof of the prime number theorem."}]
    }],
    "generationConfig": {
      "maxOutputTokens": 131072,
      "thinkingConfig": {"thinkingLevel": "HIGH"}
    }
  }'

# Request 2: Resend the original request with top-level continuationToken
# from Request 1 (candidates[0].continuationToken)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-neon:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{"text": "Write a complete formal proof of the prime number theorem."}]
    }],
    "continuationToken": "CONTINUATION_TOKEN",
    "generationConfig": {
      "maxOutputTokens": 131072,
      "thinkingConfig": {"thinkingLevel": "HIGH"}
    }
  }'
```

## 强制性 API 规则和行为规范

> **重要提示：**设置 `thinking_budget` 或 `thinking_level="MINIMAL"` 会返回 HTTP `400` 错误。`gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上 `thinking_level` 的有效值为 `LOW`、`MEDIUM`、`HIGH`（默认）和 `XHIGH`（或 Interactions API 上的小写 `"low"`、`"medium"`、`"high"` 和 `"xhigh"`）。

Neon 会强制执行以下各部分中关于思考级别、词元限制、缓存、生成参数和多轮工具执行的规范。

### 思考等级

Neon 支持四个 `thinking_level` 值（`thinking_budget` 和 `MINIMAL` 会返回 HTTP `400` 验证错误）。下表列出了各个思考级别及其推荐的工作负载：

| 思考等级 | 推荐的工作负载 |
| --- | --- |
| `XHIGH` | 深度推理、数学证明、科学分析以及最复杂的多文件软件工程任务。 |
| `HIGH`（在 `gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上默认使用） | 多步智能体工具循环、代码生成、架构重构、漏洞发现和复杂的多模态分析。 |
| `MEDIUM` | 通用编码、工具使用、文档问答和视频理解，延迟时间均衡。 |
| `LOW` | 高吞吐量分类、路由、摘要和结构化元数据提取。 |

### Token 数量上限、缓存和结算

Neon 适用以下 token、缓存、媒体和结算规则：

- **统一的输入和输出 token 限制以及单次请求输出限制**：
  token 预算和单次请求限制的工作方式如下：

  - 模型的总体 token 限制为 `1,048,576` 个 token，包括输入和输出 token（其中输出包括思考、函数调用和最终回答）。`max_output_tokens` 控制生成的输出 token 上限（最多为 `1,048,576` 减去输入 token）；如果将 `max_output_tokens` 设置为大于 `1,048,576`，则会返回 HTTP `400` 错误。
  - 为避免意外生成过长的回答，对于流式和非流式请求，默认输出预算和单段前台限制（思考、函数调用和模型回答）均为 65,536 个 token。
  - 在 `HIGH`（默认）和 `XHIGH` 处生成的推理 token 会计入 `max_output_tokens`，并在您跨轮次保留思维签名时在多轮对话上下文中累积。将 `max_output_tokens` 设置得足够高，以便同时进行思考和最终输出；避免在多轮编码测试框架中设置过低的上下文压缩阈值；或在对延迟时间敏感的工具轮次中设置 `thinking_level="MEDIUM"`。

- **长解码**：单段前台回答最多可生成 65,536 个输出词元（流式或非流式）。如需在 [Interactions API](../capabilities/interactions.md) 或 `GenerateContent` (`v1beta1`) 上将单轮输出扩展到最多 1,048,576 个词元（减去输入词元），请参阅[长解码](../../index.md#long-decodes)。
- **上下文缓存**：不支持显式上下文缓存。隐式缓存（默认启用持久缓存）会自动应用于 4,096 个或更多 token 的共享提示前缀，因此请将静态内容放在提示的开头。
- **Office 和 OpenDocument 输入**：在 Interactions API 上，使用 `GenerateContent`（包括 `FunctionResponse` 部分内部）的 `inlineData` 或 `fileData` 以及 `document` 输入（包括工具结果），以内嵌方式或通过 Cloud Storage URI (`gs://`) 传递 Word（`application/vnd.openxmlformats-officedocument.wordprocessingml.document`、`application/vnd.openxmlformats-officedocument.wordprocessingml.template`、`application/msword`、`application/vnd.oasis.opendocument.text`）、PowerPoint（`application/vnd.openxmlformats-officedocument.presentationml.presentation`、`application/vnd.ms-powerpoint`、`application/vnd.oasis.opendocument.presentation`）和 Excel 或 OpenDocument 电子表格（`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`、`application/vnd.ms-excel`、`application/vnd.oasis.opendocument.spreadsheet`）文件。
- **智能体视频**：上传的视频默认使用 `media_processing="static"`。设置 `media_processing="agentic"` 以启用[智能体视频处理](../capabilities/video-understanding.md#agentic-video-processing)。
- **Token 统计和结算**：模型处理的每个 Token 都会被统计并计费，包括思考 Token、内部工具系统指令以及使用接地功能时的函数声明。“依托 Google 搜索进行接地”功能仍按查询次数计费。

### 参数、函数调用和对话验证

Neon 针对生成参数、工具调用、思考签名和对话记录强制执行以下规则：

- **忽略的采样参数（`temperature`、`top_k`、`top_p`）**：后端会忽略自定义值。使用 `thinking_level` 控制推理深度，使用 `response_schema` 控制输出格式。
- **不支持的参数（`frequency_penalty`、`presence_penalty` 和 `candidate_count` 大于 `1`）**：传递 `frequency_penalty`、`presence_penalty` 或 `candidate_count` 大于 `1`（`candidateCount` 固定为 `1`）会返回 HTTP `400` 错误。请从您的请求中移除这些参数。
- **函数调用和思考签名**：工具声明、并行工具调用和多轮 `thought_signature` 重放遵循以下规则：

  - **回合对称性**：每个 `FunctionResponse` 必须与前一个 `FunctionCall` 的 `id`、`name` 和顺序相匹配。
  - **多模态 `FunctionResponse` 部分**：在[多模态 `FunctionResponse` 部分](../tools/function-calling.md#mm-fr)（或 Interactions API 上的工具结果）中添加 Office 文档、电子表格、演示文稿、PDF、图片、音频和视频，而不是将其作为单独的用户轮次部分附加。
  - **并行函数调用 `thought_signature` 放置**：当模型在单个 `model` 轮次中发出多个并行 `functionCall` 部分时，只有第一个 `functionCall` 部分包含 `thought_signature`。将所有并行的 `functionCall` 部分放在一个 `model` 回合中，然后将所有匹配的 `functionResponse` 部分放在一个 `user` 回合中。如果从活跃轮次的第一个 `functionCall` 部分中省略 `thought_signature`，则会返回 HTTP `400` 错误。将签名复制到同级 `functionCall` 部分或交错轮次也会返回 HTTP `400` 错误。如需了解详情，请参阅[思考签名](../thinking/thought-signatures.md)。
  - **跨轮次 `thought_signature` 保留**：在多轮对话历史记录中，将每个 `thought_signature` 传回其原始 `Part` 内，包括 `functionCall` 和最终 `text` 部分。HTTP `400` 签名验证仅适用于当前轮次中的 `functionCall` 步骤。即便如此，剥离较早的 `thought_signature` 值或使用 `skip_thought_signature_validator` 等占位符会丢弃推理上下文，并可能触发 `MALFORMED_FUNCTION_CALL`。当您在 Interactions API 上跨模型传递 `previous_interaction_id` 时，服务器会自动丢弃先前模型的签名。
  - **工具前格式设置**：使用 `\n\n` 分隔内嵌指令，并避免在工具调用之前使用非结构化文本。如需在工具调用之前记录中间状态，请使用专用函数声明：

    ```json
    {
      "name": "update",
      "description": "Update working notes before tool execution",
      "parameters": {
        "type": "OBJECT",
        "properties": {
          "previous_step": {"type": "STRING"},
          "plan": {"type": "STRING"},
          "next_step": {"type": "STRING"}
        },
        "required": ["previous_step", "plan", "next_step"]
      }
    }
    ```

- **对话序列验证**：多轮对话载荷强制执行以下限制：

  - 历史记录载荷不能以 `model` 角色轮次结尾。
  - 不支持预填模型轮次。

## 长解码

长解码功能会将 [Interactions API](../capabilities/interactions.md) 或 `GenerateContent` (`v1beta1`) 上最多 1,048,576 个词元（减去输入词元）的生成内容拆分为多个片段。在 Interactions API 上，每个前台片段最多会生成 65,536 个输出词元，并返回带有加密 `continuation_token` 的 `status="requires_continuation"`。您还可以使用 `store=true` 设置 `background=true`，以便服务器异步运行循环并将合并后的输出存储在一个 `Interaction` 中。在 `GenerateContent` 上，每个片段最多生成 65,536 个输出 token，并发出带有 `continuation_token` 的 `finish_reason=CONTINUATION`，直到 `finish_reason=STOP`。在 Agent Studio 中，如果将输出 token 限制设置为 65,536 以上（最高 1,048,576），系统会自动处理延续 token。如需查看可运行的代码示例，请参阅[长解码示例](../../index.md#long-decodes-quickstart)。

### 何时使用长解码

大多数请求都会在每个片段 65,536 个 token 的输出限制内完成。仅当一个回答需要更多输出时，才使用长解码。长解码为模型提供了更多推理空间，但不会使回答变长（使用 `thinking_level` 控制推理深度）。

| 工作负载 | 要使用长解码吗？ | 原因 |
| --- | --- | --- |
| 高难度数学、科学、研究和形式证明 | 是 | 模型可以花费超过 65,536 个 token 来探索和检查其推理过程。 |
| 最棘手的编程和智能体任务 | 是 | 有些任务在单次回答中需要超过 65,536 个 token 的思考和代码。大多数编码和智能体任务在 65,536 个 token 内即可完成。 |
| 在输出限制处停止的评估框架 | 是 | 长解码功能可防止模型在花费整个 65,536 token 的片段进行思考时，出现回答被截断的情况。 |
| Chat、问答、总结、分类和提取 | 否 | 这些任务在 65,536 个 token 内即可顺利完成。 |
| 要求固定长度，例如“写一本 70 万字的书” | 否 | 模型不遵循长度目标。 |
| 智能体在多个简短回合中调用工具 | 否 | 每个回合都很短。每轮对话的大量输出会很快达到 1,048,576 个 token 的统一输入和输出限制。 |
| 提示接近 1,048,576 个 token 的输入限制 | 否 | 输出只能使用 1,048,576 个词元减去输入词元数。 |
| 对延迟时间敏感的请求 | 否 | 长解码可能需要运行几分钟。 |

### 选择继续选项

根据您的 API 接口、存储状况和运行时环境选择延续模式。下表中的所有选项在 `gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上都达到相同的 1,048,576 个词元限制（减去输入词元）。

| 接续选项 | API 接口 | 每个片段的启动者 | 每个片段的词元数 | 每个请求的时间限制 | 服务器存储空间 | 适用场景 |
| --- | --- | --- | --- | --- | --- | --- |
| **Google Gen AI SDK 自动继续（推荐）** | Interactions API (`v1beta1`) | Google Gen AI SDK：Python (`google-genai >= 2.34.0`)、JavaScript/TypeScript (`@google/genai >= 2.32.0`)、Go (`>= 1.77.0`) 和 Java (`>= 1.80.0`) | 最多 65,536 个（`stream=true` 或 `stream=false`） | 每个片段 20 分钟 | 默认情况下，服务器存储空间可供使用 7 天 (`store=true`)，或不提供 (`store=false`) | 大多数有状态或无状态 Interactions API 应用 |
| **后台服务器管理的循环 (`background=true`)** | Interactions API (`v1beta1`) | Agent Platform 服务器循环；您的代码会轮询 `get` | 服务器端管理，最多 `max_output_tokens` | 异步（无需打开客户端流） | 7 天服务器存储空间（需要 `store=true`） | 异步作业、.NET/Kotlin 调用方和单条记录持久化 |
| **自定义前台存储循环 (`store=true`)** | Interactions API (`v1beta1`) | 您的代码（`previous_interaction_id` + `continuation_token`，无 `input`） | 最多 65,536 个（`stream=true` 或 `stream=false`；检查点从 65,536 开始，之后每 5,000 个 token 检查一次） | 每个片段 20 分钟 | 7 天服务器存储空间 (`store=true`) | REST 调用方和自定义检查点恢复 |
| **自定义前台无状态循环 (`store=false`)** | Interactions API (`v1beta1`) | 您的代码（原始 `input` + `continuation_token`，无 `previous_interaction_id`） | 最多 65,536 个（`stream=true` 或 `stream=false`；检查点从 65,536 开始，之后每 5,000 个 token 检查一次） | 每个片段 20 分钟 | 无服务器存储（[零数据保留](../../resources/zero-data-retention.md#customer-data-retention)工作流） | 需要无状态执行的自定义 REST 自动化测试框架 |
| **Google Gen AI SDK 自动继续（推荐）** | `GenerateContent` (`v1beta1`) | Google Gen AI SDK：Python (`>= 2.30.1`)、JavaScript/TypeScript (`>= 2.29.1`)、Go (`>= 1.74.0`)、Java (`>= 1.77.0`)、.NET (`>= 1.26.0`) 和 Kotlin (`>= 1.6.0`) | 最多 65,536 个（`generate_content_stream` 或 `generate_content`） | 每个片段 20 分钟 | 无服务器存储（[零数据保留](../../resources/zero-data-retention.md#customer-data-retention)工作流） | 现有 `GenerateContent` 应用 |
| **自定义延续循环** | `GenerateContent` (`v1beta1`) | 您的代码（原始 `contents` + `continuation_token`） | 最多 65,536 个（`streamGenerateContent` 或 `generateContent`；检查点从 65,536 开始，之后每 5,000 个 token 检查一次） | 每个片段 20 分钟 | 无服务器存储（[零数据保留](../../resources/zero-data-retention.md#customer-data-retention)工作流） | 直接 REST `GenerateContent` 调用方和评估工具 |

### API 版本和 SDK 要求

长解码需要以下 API 版本和最低 SDK 版本：

- **`v1beta1` API 要求（已知问题）**：Interactions API 和 `GenerateContent`（`generateContent` 和 `streamGenerateContent`）上的长解码 (`continuation_token`) 仅在 Agent Platform 上的 `v1beta1` API（而非 `v1`）中受支持。
  Google Gen AI SDK 默认使用 `v1beta1`，除非在 `http_options`（或 `interactions.create` 上的 `api_version="v1"`）中指定了 `api_version='v1'`；对于直接 REST 调用，请使用 `/v1beta1/` 端点路径。
- **SDK 版本和 OpenAI 兼容性**：如需在 Interactions API 上自动接力，请升级到 Python `google-genai >= 2.34.0`、JavaScript/TypeScript `@google/genai >= 2.32.0`、Go `>= 1.77.0` 或 Java `>= 1.80.0`（对于 Interactions API 上的 .NET 和 Kotlin，请使用 `background=true` 或自定义继续循环）。如需在 `GenerateContent` 上自动接力，请升级到 Python `>= 2.30.1`、JavaScript/TypeScript `>= 2.29.1`、Go `>= 1.74.0`、Java `>= 1.77.0`、.NET `>= 1.26.0` 或 Kotlin `>= 1.6.0`。早期 SDK 版本和 OpenAI 兼容性层无法使用延续令牌检索长补全。

### Interactions API 延续规则

以下状态转换、链式规则和存储行为适用于 Interactions API 上的长解码。

#### 状态值和输出 token 预算

如果在 Interactions API 请求中省略 `generation_config.max_output_tokens`，则总输出预算默认为 65,536 个 token（与流式和非流式请求的 65,536 个 token 单段前台限制一致）。对于前台和 `background=true` 模式下的多段长解码，请将 `generation_config.max_output_tokens` 设置为大于 `65,536`（最多为 `1,048,576` 减去输入 token 数）。服务器会返回以下状态值：

- `requires_continuation`：在 `max_output_tokens` 之前已达到每个片段 65,536 个 token 的输出限制；请在下一个请求中传递返回的 `continuation_token` 以继续解码。
- `incomplete`：总 `max_output_tokens` 预算已用尽；在不提高 `max_output_tokens` 的情况下继续使用 `continuation_token` 会返回 HTTP `400` 错误 (`max_output_tokens has already been exhausted`)。在下一个请求中增加 `max_output_tokens` 以恢复解码。
- `completed`：生成自然完成，`continuation_token` 已清除。

#### 链式执行、模式切换和片段存储

Interactions API 上的延续请求会强制执行以下规则：

- **存储的延续 (`store=true`)（默认）**：将 `previous_interaction_id` 设置为发出 `continuation_token` 的片段 `id`，并与 `continuation_token` 一起传递，同时省略 `input`（存储的片段已包含轮次输入）。始终将每个 `continuation_token` 与发出该令牌的片段的 `previous_interaction_id` 配对；在已 `completed` 的互动中传递 `continuation_token` 会返回 HTTP `400` 错误。
- **无状态延续 (`store=false`)**：省略 `previous_interaction_id`，并在每个片段中重新发送原始 `input` 以及 `continuation_token`。
- **在不同片段之间切换 `store` 模式**：您可以在解码过程中从存储模式 (`store=true`) 切换到无状态模式 (`store=false`)，方法是省略 `previous_interaction_id` 并使用 `continuation_token` 重新发送原始 `input`。不支持从无状态 (`store=false`) 切换到存储 (`store=true`)，因为 `previous_interaction_id` 不存在存储的父级互动。
- **前台和 `background=true` 模式切换和分支**：存储的延续 (`store=true`) 可以在前台 (`background=false`) 和后台 (`background=true`) 执行之间切换。您可以在任一模式下从检查点 `continuation_token` 恢复已取消的 `background=true` 互动，该检查点在 65,536 个输出词元处保留，之后每 5,000 个词元保留一次。重复使用相同的 `previous_interaction_id` 和 `continuation_token` 会创建独立的分支延续。
- **轮次边界强制执行**：如果从状态为 `requires_continuation` 或 `incomplete` 的片段开始新的用户轮次（`previous_interaction_id` 具有新的 `input` 且没有 `continuation_token`），则会返回 HTTP `400` 错误。完成继续解码到 `completed`，或从最近的 `completed` 互动中分支您的下一个回合。当最后一个片段达到 `completed` 时，将该最终片段的 `id` 作为 `previous_interaction_id` 传递，即可重构所有先前片段的完整对话历史记录。
- **各片段之间的参数一致性**：更改延续片段上的 `model`、`system_instruction` 或函数声明 (`tools`) 会返回 HTTP `400` 错误。在各个细分中，`thinking_level` 和内置工具也保持不变（请参阅[已知问题](../../index.md#known-issues)）。
- **单段 `get`、`list` 和 `delete` 行为**：在前台模式 (`background=false`) 下，每个段都存储为单独的 `Interaction` 资源。调用 `get`、`list` 或 `delete` 会对各个段进行操作；请从最后一个段开始，按相反顺序删除段链。使用 `automatic_continuation=True` (`stream=False`) 时，Google Gen AI SDK 会在返回时合并所有片段，并在 `interaction.continuation_ids`（以 `interaction.id` 结尾）中记录有序 ID。如果某个片段在可续传检查点之后失败、超时或断开连接，SDK 会引发 `ContinuationInterruptedError`。对该错误使用 `continuation_token` 和 `interaction_id`（以及 `partial_interaction` 和 `continuation_ids`）以恢复解码。

### GenerateContent 自定义循环规则

在自定义 `GenerateContent` 延续循环中，请遵循以下规则：

- 将 `max_output_tokens` 设置为大于 65,536（最多 1,048,576），并在每个后续请求中重新发送原始 `contents`、`system_instruction` 和 `tools`，以及最新的 `continuation_token`（REST 中 `GenerateContentRequest` 的顶级字段，或 Google Gen AI SDK 中 `GenerateContentConfig` 的顶级字段）。
- 请勿将部分模型输出附加到 `contents` 中，也不要发送后续提示要求模型继续。
- 只要 `finish_reason` 为 `CONTINUATION` 且存在 `continuation_token`，就继续循环，即使某个片段在思考 (`parts: [{"text": ""}]`) 上用尽了所有 65,536 个 token 也是如此。如果存在 `continuation_token` 时 `finish_reason` 为 `MAX_TOKENS`，请在下一个请求中提高 `max_output_tokens`。
- 仅在 `STOP` 之后，将累积的部分合并为多轮对话历史记录中的单个 `model` 轮次。

### 词元计数、压缩和隐式缓存

跨延续片段的 token 统计和缓存工作原理如下：

- 在 Interactions API 上，带有 `automatic_continuation=True` 的非流式 `interactions.create()` 调用和服务器管理的 `background=true` 互动会汇总 `usage`（`total_input_tokens`、`total_cached_tokens`、`total_output_tokens`、`total_thought_tokens`、`total_tokens`）中所有片段的 token 数量，并在 `usage.initial_input_tokens` 中保留第一个片段的提示数量。在自定义前台循环和流式 `interaction.completed` 事件中，每个片段的 `usage` 仅报告该片段的增量，因此需要将各片段的 `usage` 字段相加，才能得出计费 token 总数。
- 在 `GenerateContent` 上，Python Google Gen AI SDK（`generate_content` 和 `generate_content_stream`）会在最终 `usage_metadata` 中累积各片段的总计费 token，并保留 `initial_prompt_token_count`。在自定义 REST 循环中，对各细分受众群的最终 `prompt_token_count`、`cached_content_token_count`、`candidates_token_count` 和 `thoughts_token_count` 求和。
- 由于每个前台延续片段都会重新预填充对话和之前生成的词元作为输入，因此 `usage.total_input_tokens`（在 Interactions API 上）和 `prompt_token_count`（在 `GenerateContent` 上）会跨片段增加。请勿使用累积输入计数来触发智能体 Harness 中的上下文压缩；而应检查 `usage.initial_input_tokens`（或 `GenerateContent` 上的 `initial_prompt_token_count`），并且仅在轮次结束后（`status="completed"` 或没有 `continuation_token`）进行压缩。
- 每个后续片段都会重新预填充提示以及之前解码的 token，并且在片段连续运行时自动符合[隐式上下文缓存](../context-cache/context-cache-overview.md)（至少 4,096 个 token，默认启用持久缓存）的条件。即使后续分段失败或被取消，已完成的分段也会在每个分段结束时计费。

## 迁移到 Neon

Gemini 4 Neon (`gemini-4-neon`) 是 Gemini 3.1 Pro (`gemini-3.1-pro-preview`) 的目标升级模型，也是 Gemini 4 Argon (`gemini-4-argon`) 上通用编码和企业推理工作负载的目标升级模型。此外，它还是从 Gemini 3.8 Flash (`gemini-3.8-flash`) 或更早的 Gemini 3 Flash 模型迁移的复杂编码或科学工作负载的目标模型。对于日常高容量智能体循环，请使用 `gemini-4-hydrogen`；对于批量分类，请使用 `gemini-3.5-flash-lite`；对于通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)批准的防御性网络安全工作负载，请使用 `gemini-4-neon-cyber-permissive`（请参阅[适用于网络安全的 Gemini 4 Neon](../gemini/4-neon.md#cyber)，或使用 `gemini-4-carbon-cyber-permissive` 进行长跨度研究）。

从 `gemini-3.1-pro-preview`、`gemini-4-argon` 或 `gemini-3.8-flash` 迁移时，以下行为会有所不同：

- Neon 采用统一的 1,048,576 个 token 限制，涵盖输入和输出 token（包括思考、函数调用和最终回答），取代了 Gemini 3 模型上的单独限制。
  对于流式和非流式请求，单段前台输出最多可生成 65,536 个 token，高于 `gemini-4-argon` 上的 32,768 个非流式 token。如需在 [Interactions API](../capabilities/interactions.md) 或 `GenerateContent` 上生成最多 1,048,576 个词元，请通过自动 SDK 延续、`background=true` 或自定义 `continuation_token` 循环使用[长解码](../../index.md#long-decodes)。
- 默认 `thinking_level` 为 `HIGH`（在 `gemini-4-argon` 和 `gemini-3.8-flash` 上从 `MEDIUM` 更改），并且 `XHIGH` 支持深度推理任务（与 `gemini-3.1-pro-preview` 和 `gemini-4-argon` 不同，后者的上限为 `HIGH`）。在多轮编码框架中，为 `HIGH` 和 `XHIGH` 推理轨迹留出上下文压缩余量，或在对延迟时间敏感的轮次中设置 `MEDIUM`。`thinking_budget` 和 `thinking_level="MINIMAL"` 会返回 HTTP `400` 错误。
- 不支持显式上下文缓存 (`cached_content`)。隐式缓存会自动应用于至少 4,096 个词元（从 `gemini-3.8-flash` 上的 6,144 个词元减少），并且默认启用持久缓存。
- 支持以内嵌方式或通过 Cloud Storage URI (`gs://`) 传递 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）和 OpenDocument（`.odt`、`.odp`、`.ods`）文件，包括在[多模态 `FunctionResponse` 部分](../tools/function-calling.md#mm-fr)中。
- 并行函数调用轮次强制执行严格的 `thought_signature` 放置（并行轮次中只有第一个 `functionCall` 部分带有 `thought_signature`；在活跃轮次中省略它或将其复制到后续同级 `functionCall` 部分会返回 HTTP `400` 错误）。在所有之前的轮次中也保留 `thought_signature` 部分（`functionCall` 和最终 `text` 部分），以保持推理质量并避免 `MALFORMED_FUNCTION_CALL` 结束原因。
- `gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 在 `global` 端点以及 `us` 和 `eu` 多区域中可用（如果从 `gemini-4-argon` 上的 `europe-west2` 或 `asia-southeast1` 迁移，请将 `location` 切换到 `"global"`、`"us"` 或 `"eu"`）。
- 模型处理的每个词元都会计费，包括使用接地时的内部工具系统指令和函数声明。

如需进行对照比较，请参阅[从 Gemini 3 模型迁移](../start/get-started-with-gemini-4.md#migrate)。

```diff
 client = genai.Client(
     enterprise=True,
     project="PROJECT_ID",
     location="global", # Supports "global", "us", and "eu"
 )

 response = client.models.generate_content(
-    model="gemini-3.1-pro-preview", # Or "gemini-4-argon" / "gemini-3.8-flash"
+    model="gemini-4-neon",
     contents=prompt,
     config=types.GenerateContentConfig(
-        temperature=0.0,
-        cached_content="projects/.../cachedContents/...", # Explicit caching unsupported
         thinking_config=types.ThinkingConfig(
-            thinking_budget=16384, # Returns HTTP 400 instead of mapping silently
-            thinking_level="MINIMAL", # MINIMAL unsupported on Gemini 4 Neon
+            thinking_level="HIGH", # Valid: "LOW", "MEDIUM", "HIGH" (default), "XHIGH"
         ),
     ),
 )
```

如需从 `gemini-3.1-pro-preview`、`gemini-4-argon` 或 `gemini-3.8-flash` 迁移，请执行以下操作：

1. **将模型 ID 更新**为 `gemini-4-neon`（或通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)批准的网络安全工作负载的 `gemini-4-neon-cyber-permissive`），并将 `location` 设置为 `"global"`、`"us"` 或 `"eu"`。
2. **升级到最新的 Google Gen AI SDK，并为统一的输入和输出 token 限制做好预算**：将 SDK 升级到[安装](../../index.md#installation)中列出的最低版本（Python 为 `google-genai >= 2.34.0`，JavaScript/TypeScript 为 `@google/genai >= 2.32.0`）。输入和输出 token（包括思考和函数调用）共用 1,048,576 个 token 的统一限制。如需生成超过 65,536 个输出 token（最多 1,048,576 个），请在 Interactions API 或 `GenerateContent` 上将 `max_output_tokens` 设置为超过 65,536。然后，Google Gen AI SDK 会自动跨片段继续，或者您也可以使用 `background=true` 或自定义 `continuation_token` 循环（请参阅[长解码](../../index.md#long-decodes)）。
3. **更新 `thinking_level` 配置**：将 `thinking_budget` 和 `MINIMAL` 替换为 `thinking_level`，并将其设置为 `LOW`、`MEDIUM`、`HIGH`（`gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上的默认值）或 `XHIGH`（在 Interactions API 上使用小写 `"low"`、`"medium"`、`"high"` 或 `"xhigh"`）。如果您的工作负载依赖于 `MEDIUM` 作为 `gemini-4-argon` 或 `gemini-3.8-flash` 上的默认值，请明确设置 `thinking_level="MEDIUM"` 以保持等效的推理延迟时间。
4. **移除显式缓存**，并预先加载静态提示内容（4,096 个或更多 token），以便进行自动隐式缓存。
5. **验证多轮和并行 `thought_signature` 保留**：在之前的所有轮次（`functionCall` 和最终 `text` 部分）中保留 `thought_signature`，而不是在轮次之间剥离签名，并且仅在并行工具调用轮次的第一个 `functionCall` 部分保留 `thought_signature`。
6. **移除无效或不受支持的参数**：移除被忽略和被拒绝的生成字段，如下所示：

  - 移除 `temperature`、`top_p` 和 `top_k`，这些内容会被忽略。
  - 移除 `frequency_penalty`、`presence_penalty` 以及任何大于 `1` 的 `candidate_count` 值。
  - 从对话记录中移除所有预填模型轮次。

## 面向开发者的摘要核对清单

使用以下核对清单验证 Neon 集成：

    将模型 ID 设置为 `gemini-4-neon`（对于通过 [Fairwind 计划](https://deepmind.google/fairwind-program/?hl=zh-cn)获得批准的项目，则设置为 `gemini-4-neon-cyber-permissive`），并升级到[安装](../../index.md#installation)中列出的最低 Google Gen AI SDK 版本，以便自动继续使用。

    位置：`gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 的 `global`、`us` 或 `eu`

    为 1,048,576 个 Token 的统一上限和 65,536 个 Token 的单段上限预留预算，并为 `HIGH` 和 `XHIGH` 思考 Token 留出压缩空间。对于[长解码](../../index.md#long-decodes)，请将 `max_output_tokens` 设置为不超过 1,048,576。

    使用 `thinking_level`（在 `gemini-4-neon` 和 `gemini-4-neon-cyber-permissive` 上默认为 `HIGH`；有效值：`LOW`、`MEDIUM`、`HIGH`、`GenerateContent` 上的 `XHIGH`，或 Interactions API 上的 `low`、`medium`、`high`、`xhigh`）。移除了 `thinking_budget` 和 `MINIMAL`。

    在所有之前的轮次（`functionCall` 和最终 `text` 部分）中保留 `thought_signature`，并在并行工具调用中仅将其保留在第一个 `functionCall` 部分。

    移除了 `frequency_penalty`、`presence_penalty`、`candidate_count`（值大于 `1`）、`temperature`、`top_p` 和 `top_k`。

    从多轮对话请求历史记录中移除所有预填模型轮次。

    移除显式缓存调用，并将静态提示内容（4,096 个或更多 token）放在最前面，以便进行隐式缓存。

## 已知问题

以下已知问题适用于 Neon 长解码：

- **长解码需要 `v1beta1`**：`continuation_token` 仅在 `/v1beta1/` 端点（Google Gen AI SDK 中默认使用）上受支持，在 `v1` 上不受支持。如需了解 API 和 SDK 版本要求，请参阅[长解码](../../index.md#long-decodes)。
- **Interactions API 延续片段中的参数更改**：在延续片段中更改 `model`、`system_instruction` 或函数声明会返回 HTTP `400` 错误，而在解码过程中对 `generation_config.thinking_level` 或内置工具（`google_search`、`code_execution`、`url_context`）进行的更改不会被服务器验证拒绝。在延续循环的所有片段中，保持 `thinking_level` 和内置工具不变。

## 后续步骤

- [Gemini 4 Neon 模型页面](../gemini/4-neon.md)
- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [开始使用 Gemini 4](../start/get-started-with-gemini-4.md)
- [Interactions API](../capabilities/interactions.md)
- [思考签名](../thinking/thought-signatures.md)
