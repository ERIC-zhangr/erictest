---
title: "使用自定义代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent?hl=zh-cn
---

> **注意**：本页面适用于从 Python 类模板（pickled）部署的自定义代理。如果您要部署自定义容器或使用 Dockerfile，请参阅[运行时协定](runtime-contract.md)。

## 准备工作

本教程假定您已阅读并遵循以下说明：

- [创建自定义代理](../../build/runtime/create-a-custom-agent.md)：创建自定义 `agent`。
- [用户身份验证](../../build/runtime/setup.md#authentication)，以用户身份进行身份验证，以便查询智能体。
- [导入并初始化 SDK](../../build/runtime/setup.md#sdk-import)：初始化客户端，以获取已部署的实例（如有需要）。

## 获取代理的实例

如需查询代理，您首先需要代理的实例。您可以[创建新实例](deploy-an-agent.md#create-agent-platform-instance)，也可以[获取代理的现有实例](manage-deployed-agents.md#get)。

如需获取与特定资源 ID 对应的智能体，请执行以下操作：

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

- `PROJECT_ID` 是您在其中[创建](../../build/runtime/create-an-agent.md)和[部署](deploy-an-agent.md)代理的 Google Cloud 项目 ID。
- `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示。

### 请求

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

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK for Python 时，`agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含所部署智能体相关信息的 [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。您还可以调用 `agent.operation_schemas()` 来返回 `agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)
- 允许异步服务交互的 [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)

本部分的其余内容假设您有一个名为 `agent` 的实例。

## 列出支持的操作

在本地开发代理时，您可以访问并了解其支持的操作。如需使用[部署的代理](https://docs.cloud.google.com/agent-builder/agent-engine/deploy?hl=zh-cn)，您可以枚举其支持的操作：

### Agent Platform SDK

运行以下代码：

```python
print(agent.operation_schemas())
```

### 请求

运行以下代码：

```python
import json

json.loads(response.content).get("spec").get("classMethods")
```

### REST

以 `spec.class_methods` 形式表示，来自对 curl 请求的响应。

每个操作的架构都是一个字典，用于记录您可以调用的代理方法的相关信息。支持的操作集取决于您用于开发智能体的框架：

- [智能体开发套件 (ADK)](use-an-adk-agent.md#supported-operations)
- [Agent2Agent](use-an-a2a-agent.md#supported-operations)
- [LangChain](use-a-langchain-agent.md#supported-operations)
- [LangGraph](use-a-langgraph-agent.md#supported-operations)
- [AG2](use-an-ag2-agent.md#supported-operations)
- [LlamaIndex](use-a-llamaindex-agent.md#supported-operations)
- [自定义](../../build/runtime/create-a-custom-agent.md#custom-methods)

例如，以下是 `LangchainAgent` 的 `query` 操作的架构：

```python
{'api_mode': '',
 'name': 'query',
 'description': """Queries the Agent with the given input and config.
    Args:
        input (Union[str, Mapping[str, Any]]):
            Required. The input to be passed to the Agent.
        config (langchain_core.runnables.RunnableConfig):
            Optional. The config (if any) to be used for invoking the Agent.
    Returns:
        The output of querying the Agent with the given input and config.
""",            '        ',
 'parameters': {'$defs': {'RunnableConfig': {'description': 'Configuration for a Runnable.',
                                             'properties': {'configurable': {...},
                                                            'run_id': {...},
                                                            'run_name': {...},
                                                            ...},
                                             'type': 'object'}},
                'properties': {'config': {'nullable': True},
                               'input': {'anyOf': [{'type': 'string'}, {'type': 'object'}]}},
                'required': ['input'],
                'type': 'object'}}
```

其中

- `name` 是操作的名称（即，对于名为 `query` 的操作为 `agent.query`）。
- `api_mode` 是操作的 API 模式（`""` 表示同步，`"stream"` 表示流式传输）。
- `description` 是操作的说明，基于方法的文档字符串。
- `parameters` 是输入参数的架构，采用 OpenAPI 架构格式。

## 使用支持的操作查询代理

对于自定义代理，您可以使用在开发代理时定义的以下任意查询或流式传输操作：

- [`query`](../../index.md#query-agent)
- [`stream_query`](../../index.md#stream-responses)
- [`async_query`](../../index.md#async-query-agent)
- [`async_stream_query`](../../index.md#async-stream-responses)

请注意，某些框架仅支持特定的查询或流式操作：

| 框架 | 支持的查询操作 |
| --- | --- |
| ADK | `async_stream_query` |
| LangChain | `query`、`stream_query` |
| LangGraph | `query`、`stream_query` |
| AG2 | `query` |
| LlamaIndex | `query` |

### 查询智能体

使用 `query` 操作查询代理：

### Agent Platform SDK

```python
agent.query(input="What is the exchange rate from US dollars to Swedish Krona today?")
```

### 请求

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "query",
        "input": {
            "input": "What is the exchange rate from US dollars to Swedish Krona today?"
        }
    })
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{
  "class_method": "query",
  "input": {
    "input": "What is the exchange rate from US dollars to Swedish Krona today?"
  }
}'
```

查询响应是一个字符串，类似于[本地应用测试](../../build/runtime/create-a-custom-agent.md#test-async-query)的输出：

```python
{"input": "What is the exchange rate from US dollars to Swedish Krona today?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 从代理流式传输响应

使用 `stream_query` 操作从代理流式传输响应：

### Agent Platform SDK

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

for response in agent.stream_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
):
    print(response)
```

### 请求

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "stream_query",
        "input": {
            "input": "What is the exchange rate from US dollars to Swedish Krona today?"
        },
    }),
    stream=True,
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "stream_query",
  "input": {
    "input": "What is the exchange rate from US dollars to Swedish Krona today?"
  }
}'
```

Agent Platform 会以迭代生成的对象序列的形式流式传输响应。例如，一组三个响应可能如下所示：

```python
{'actions': [{'tool': 'get_exchange_rate', ...}]}  # first response
{'steps': [{'action': {'tool': 'get_exchange_rate', ...}}]}  # second response
{'output': 'The exchange rate is 11.0117 SEK per USD as of 2024-12-03.'}  # final response
```

### 异步查询代理

如果您在[创建智能体](../../build/runtime/create-a-custom-agent.md#async-query)时定义了 `async_query` 操作，则 Agent Platform SDK for Python 支持对智能体进行客户端异步查询：

### Agent Platform SDK for Python

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

response = await agent.async_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
)
print(response)
```

查询响应是一个字典，与[本地测试](../../build/runtime/create-a-custom-agent.md#test-async-query)的输出相同：

```python
{"input": "What is the exchange rate from US dollars to Swedish Krona today?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 从代理异步流式传输响应

如果您在[创建代理](../../build/runtime/create-a-custom-agent.md#async-stream-responses)时定义了 `async_stream_query` 操作，则可以使用代理的某个操作（例如 `async_stream_query`）从代理异步流式传输响应：

### Agent Platform SDK for Python

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

async for response in agent.async_stream_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
):
    print(response)
```

`async_stream_query` 操作在后台调用相同的 [`streamQuery` 端点](../../index.md#stream-responses)，并以迭代生成的对象序列的形式异步流式传输响应。例如，一组三个响应可能如下所示：

```python
{'actions': [{'tool': 'get_exchange_rate', ...}]}  # first response
{'steps': [{'action': {'tool': 'get_exchange_rate', ...}}]}  # second response
{'output': 'The exchange rate is 11.0117 SEK per USD as of 2024-12-03.'}  # final response
```

响应应与[本地测试](../../build/runtime/create-a-custom-agent.md#test-async-stream-query)期间生成的响应相同。

## 长时间运行的查询作业

对于可能需要很长时间才能完成的查询（最长 7 天），您可以将其作为长时间运行的作业运行。如需了解详情，请参阅[使用 ADK 代理](use-an-adk-agent.md#long-running-query-jobs)。

### 启动长时间运行的查询作业

如需启动长时间运行的查询作业，请执行以下操作：

### Agent Platform SDK for Python

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

response = client.runtimes.run_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "query": '{ "input": {"product": "Google"} }',
        "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE",
    },
)
print(response)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:asyncQuery -d \
'{
  "input_gcs_uri": "gs://GCS_BUCKET_NAME/INPUT_FILE",
  "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE"
}'
```

### 检查长时间运行的查询作业的状态

如需检查长时间运行的查询作业的状态并检索其结果，请执行以下操作：

### Agent Platform SDK

```python
response = client.runtimes.check_query_job(
    name="JOB_NAME",
    config={
        "retrieve_result": True,
    },
)
print(response)
```

## 后续步骤

- [使用代理](use-an-agent.md)。
- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
