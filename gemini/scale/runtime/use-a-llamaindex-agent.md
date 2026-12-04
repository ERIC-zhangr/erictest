---
title: "使用 LlamaIndex Query Pipeline 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent?hl=zh-cn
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

## 准备工作

本教程假定您已阅读并遵循以下说明：

- [创建 LlamaIndexQueryPipeline 智能体](../../build/runtime/create-a-llamaindex-agent.md)：将 `agent` 作为 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LlamaIndexQueryPipelineAgent?hl=zh-cn) 的实例进行创建。
- [用户身份验证](../../build/runtime/setup.md#authentication)，以用户身份进行身份验证，以便查询智能体。
- [导入并初始化 SDK](../../build/runtime/setup.md#sdk-import)：初始化客户端，以获取已部署的实例（如有需要）。

## 获取智能体实例

如需查询 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LlamaIndexQueryPipelineAgent?hl=zh-cn)，您需要先[创建新实例](deploy-an-agent.md#create-agent-platform-instance)或[获取现有实例](manage-deployed-agents.md#get)。

如需获取与特定资源 ID 对应的 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LlamaIndexQueryPipelineAgent?hl=zh-cn)，请执行以下操作：

### Agent Platform SDK

运行以下代码：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

agent = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

print(agent)
```

其中

- `PROJECT_ID` 是您在其中[创建](../../build/runtime/create-an-agent.md)和[部署](deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)。
- `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示。

### Python 请求库

运行以下代码：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

response = requests.get(
f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {get_identity_token()}",
    },
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK 时，`agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含所部署智能体相关信息的 [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。您还可以调用 `agent.operation_schemas()` 来返回 `agent` 支持的操作列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)
- 允许异步服务交互的 [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)

本部分的其余内容假定您有一个名为 `agent` 的 `AgentRuntime` 实例。

## 支持的操作

`LlamaIndexQueryPipelineAgent` 支持以下操作：

- [`query`](../../index.md#input-messages)：用于同步获取对查询的响应。

## 查询智能体

如需查询代理，请使用 [`.query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LlamaIndexQueryPipelineAgent?hl=zh-cn#vertexai_preview_reasoning_engines_LlamaIndexQueryPipelineAgent_query) 方法：

```python
agent.query(input="What is Paul Graham's life in college?")
```

它相当于以下内容（完整形式）：

```python
agent.query(input={"input": "What is Paul Graham's life in college?"})
```

如需自定义输入字典，请参阅[自定义提示模板](../../build/runtime/create-a-llamaindex-agent.md#prompt-template)。

您还可以通过向 `query()` 传递其他关键字参数，来自定义智能体在 `input` 之外的行为。

```python
response = agent.query(
    input={
      "input": [
        "What is Paul Graham's life in college?",
        "How did Paul Graham's college experience shape his career?",
        "How did Paul Graham's college experience shape his entrepreneurial mindset?",
      ],
    },
    batch=True  # run the pipeline in batch mode and pass a list of inputs.
)
print(response)
```

如需查看可用参数的完整列表，请参阅 [`QueryPipeline.run` 代码](https://github.com/run-llama/llama_index/blob/main/llama-index-core/llama_index/core/query_pipeline/query.py#L392)。

## 后续步骤

- [使用代理](use-an-agent.md)。
- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
