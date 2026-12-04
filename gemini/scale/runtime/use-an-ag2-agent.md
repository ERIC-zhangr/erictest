---
title: "使用 AG2 代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent?hl=zh-cn
---

除了[使用智能体](use-an-agent.md)的一般说明之外，本页面还介绍了特定于 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn) 的功能。

## 准备工作

本教程假定您已阅读并遵循以下说明：

- [创建 AG2 代理](../../build/runtime/create-an-ag2-agent.md)：将 `agent` 作为 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn) 的实例进行创建。
- [用户身份验证](../../build/runtime/setup.md#authentication)，以用户身份进行身份验证，以便查询智能体。
- [导入并初始化 SDK](../../build/runtime/setup.md#sdk-import)：初始化客户端，以获取已部署的实例（如有需要）。

## 获取智能体实例

如需查询 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn)，您需要先[创建新实例](deploy-an-agent.md#create-agent-platform-instance)或[获取现有实例](manage-deployed-agents.md#get)。

如需获取与特定资源 ID 对应的 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn)，请执行以下操作：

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

- `PROJECT_ID` 是您在其中[创建](../../build/runtime/create-an-agent.md)和[部署](deploy-an-agent.md)代理的 Google Cloud [项目 ID](../../build/runtime/setup.md#project)。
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

[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn) 支持以下操作：

- [`query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn#vertexai_agent_engines_AG2Agent_query)：用于同步获取对查询的响应。

`query` 方法支持以下参数：

- `input`：要发送给智能体的消息。
- `max_turns`：允许的最大对话轮数。使用工具时，至少需要 `max_turns=2` 轮对话：一轮用于生成工具参数，另一轮用于执行工具。

## 查询智能体

`query()` 方法提供了一种与代理进行交互的简化方式。典型的调用如下所示：

```python
response = agent.query(input="What is the exchange rate from US dollars to Swedish currency?", max_turns=2)
```

此方法处理与代理的底层通信，并以字典形式返回代理的最终响应。它相当于以下内容（完整形式）：

```python
from autogen import ConversableAgent
import dataclasses
import json

input_message: str = "What is the exchange rate from US dollars to Swedish currency?"
max_turns: int = 2

with agent._runnable._create_or_get_executor(
    tools=agent._ag2_tool_objects,            # Use the agent's existing tools
    agent_name="user",                        # Default
    agent_human_input_mode="NEVER",           # query() enforces this
) as executor:
    chat_result = executor.initiate_chat(
        agent._runnable,
        message=input_message,
        max_turns=max_turns,
        clear_history=False,                  # Default
        summary_method="last_msg"             # Default
    )

response = json.loads(
  json.dumps(dataclasses.asdict(chat_result)) # query() does this conversion
)
```

您可以通过向 `query()` 传递其他关键字参数来自定义智能体在 `input` 和 `max_turns` 之外的行为。

```python
response = agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?",
    max_turns=2,
    msg_to="user"  # Start the conversation with the "user" agent
)
print(response)
```

如需查看可用参数的完整列表，请参阅 [`ConversableAgent.run` 文档](https://docs.ag2.ai/latest/docs/api-reference/autogen/ConversableAgent/)。不过，请注意，`user_input` 始终会被 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent?hl=zh-cn) 模板替换为 `False`。

## 后续步骤

- [使用代理](use-an-agent.md)。
- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
