---
title: "使用 Agent2Agent (A2A) 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent?hl=zh-cn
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

- [创建 Agent2Agent (A2A) 智能体](../../build/runtime/create-an-a2a-agent.md)：将智能体作为 [`A2aAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.A2aAgent?hl=zh-cn) 的实例进行创建。
- [用户身份验证](../../build/runtime/setup.md#authentication)，以用户身份进行身份验证，以便查询智能体。
- [导入并初始化 SDK](../../build/runtime/setup.md#sdk-import)：初始化客户端，以获取已部署的实例（如有需要）。

## 获取代理的实例

如需查询 [`A2aAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.A2aAgent?hl=zh-cn)，您需要先[创建新实例](deploy-an-agent.md#create-agent-platform-instance)或[获取现有实例](manage-deployed-agents.md#get)。

如需获取与特定资源 ID 对应的 [`A2aAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.A2aAgent?hl=zh-cn)，请执行以下操作：

### Agent Platform SDK

```python
import agentplatform
from agentplatform import types

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
RESOURCE_ID = "RESOURCE_ID"
RESOURCE_NAME = f"projects/{PROJECT_ID}/locations/{LOCATION}/reasoningEngines/{RESOURCE_ID}"

client = agentplatform.Client(
    project=PROJECT_ID,
    location=LOCATION,
    http_options={"api_version": "v1beta1"},
)

remote_agent = client.runtimes.get(name=RESOURCE_NAME)

print(remote_agent)
```

其中

- `PROJECT_ID` 是您在其中[创建](../../build/runtime/create-an-agent.md)和[部署](deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../index.md#project)。
- `LOCATION` 是[支持的区域](../../resources/agent-locations.md)之一。
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示。

### A2A Python SDK

此方法使用官方 A2A Python SDK，该 SDK 提供了一个客户端库，可用于与符合 A2A 标准的智能体进行互动。如需了解详情，请参阅 [A2A Python SDK 文档](https://a2a-protocol.org/latest/sdk/python/)。

首先，安装该 SDK：

```bash
pip install a2a-sdk>=0.3.4
```

然后，获取智能体的卡片以创建客户端实例。`A2AClient` 会为您处理发现和通信流程。

```python
from google.auth import default
from google.auth.transport.requests import Request
from a2a.client import ClientConfig, ClientFactory
from a2a.types import TransportProtocol
import httpx

# We assume 'agent_card' is an existing AgentCard object.

# Fetch credentials for authentication for demo purpose. Use your own auth
credentials, _ = default(scopes=['https://www.googleapis.com/auth/cloud-platform'])
credentials.refresh(Request())

# Create the client by chaining the factory and config initialization.
factory = ClientFactory(
    ClientConfig(
        supported_transports=[TransportProtocol.http_json], # only support http_json
        use_client_preference=True,
        httpx_client=httpx.AsyncClient(
            headers={
                "Authorization": f"Bearer {credentials.token}",
                "Content-Type": "application/json",
            }
        ),
    )
)
a2a_client = factory.create(agent_card)
```

### Python 请求库

A2A 协议基于标准 HTTP 端点构建。您可以使用任何 HTTP 客户端与这些端点进行交互。

从智能体卡片中检索 A2A 网址，并定义请求标头。

```python
from google.auth import default
from google.auth.transport.requests import Request

# We assume 'agent_card' is an existing object
a2a_url = agent_card.url

# Get an authentication token for demonstration purposes. Use your own authentication mechanism.
credentials, _ = default(scopes=['https://www.googleapis.com/auth/cloud-platform'])
credentials.refresh(Request())

headers = {
    "Authorization": f"Bearer {credentials.token}",
    "Content-Type": "application/json",
}
```

使用 Agent Platform SDK 时，`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含所部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 支持的操作列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)

本部分的其余内容假定您有一个名为 `remote_agent` 的 `AgentRuntime` 实例。

## 支持的操作

在 Agent Runtime 上托管的 A2A 智能体会公开一组直接对应于 A2A 协议的 API 端点的操作。

- [`on_message_send`](../../index.md#send_a_message)：向智能体发送新消息以开始任务。
- [`on_get_task`](../../index.md#get_a_task)：检索现有任务的状态及相关制品。
- [`on_cancel_task`](../../index.md#cancel_a_task)：取消正在运行的任务。
- [`handle_authenticated_agent_card`](../../index.md#retrieve_the_agent_card)：检索智能体的完整功能和技能。

## 检索智能体卡片

请注意，Agent Runtime 不提供公共智能体卡片。如需检索经过身份验证的智能体卡片，请执行以下命令：

### Agent Platform SDK

```python
response = await remote_agent.handle_authenticated_agent_card()
```

### A2A Python SDK

```python
response = await a2a_client.get_card()
```

### Python 请求库

```python
card_endpoint = f"{a2a_url}/v1/card"
response = httpx.get(card_endpoint, headers=headers)
print(json.dumps(response.json(), indent=4))
```

## 发送邮件

如需发送邮件，请按以下步骤操作：

### Agent Platform SDK

```python
message_data = {
  "messageId": "remote-agent-message-id",
  "role": "user",
  "parts": [{"kind": "text", "text": "What is the exchange rate from USD to EUR today?"}],
}

response = await remote_agent.on_message_send(**message_data)
```

您可以在创建 `agentplatform.Client` 时设置 `HttpOptions` 的 `timeout` 字段，以替换用于 `on_message_send` 的超时时间。

### A2A Python SDK

```python
from a2a.types import Message, Part, TextPart
import pprint

message = Message(
    message_id="remote-agent-message-id",
    role="user",
    parts=[Part(root=TextPart(text="What's the currency rate of USD and EUR"))],
)

response_iterator = a2a_client.send_message(message)

async for chunk in response_iterator:
    pprint.pp(chunk)
```

### Python 请求库

```python
import httpx
import json

endpoint = f"{a2a_url}/v1/message:send"

payload = {
    "message": {
        "messageId": "remote-agent-message-id",
        "role": "1",
        "content": [{"text": "What is the exchange rate from USD to EUR today?"}],
    },
    "metadata": {"source": "python_script"},
}

response = httpx.post(endpoint, json=payload, headers=headers)
print(json.dumps(response.json(), indent=4))
```

## 获取任务

获取任务及其状态

### Agent Platform SDK

```python
task_data = {
    "id": task_id,
}

response = await remote_agent.on_get_task(**task_data)
```

### A2A Python SDK

```python
from a2a.types import TaskQueryParams

task_data ={
    "id":task_id,
}
response = await a2a_client.get_task(TaskQueryParams(**task_data))
```

### Python 请求库

```python
task_end_point = f"{a2a_url}/v1/tasks/{task_id}"
response = httpx.get(task_end_point, headers=headers)
print(json.dumps(response.json(), indent=4))
```

## 取消任务

如需取消任务，请执行以下命令：

### Agent Platform SDK

```python
task_data = {
    "id": task_id,
}
response = await remote_agent.on_cancel_task(**task_data)
```

### A2A Python SDK

```python
from a2a.types import TaskQueryParams

task_data = {
    "id":task_id,
}
response = await a2a_client.cancel_task(TaskQueryParams(**task_data))
```

### Python 请求库

```python
task_end_point = f"{a2a_url}/v1/tasks/{task_id}:cancel"
response = httpx.post(task_end_point, headers=headers)
print(json.dumps(response.json(), indent=4))
```

## 后续步骤

- [使用代理](use-an-agent.md)。
- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
