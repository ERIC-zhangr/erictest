---
title: "使用代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent?hl=zh-cn
---

## 使用 Agent Platform SDK

使用 Agent Platform SDK 时，无论代理是在[本地](../../build/runtime/create-an-agent.md)运行还是远程[部署](deploy-an-agent.md)，用于查询代理的代码都是相同的。由于不同框架支持的操作集各不相同，因此我们针对特定于框架的模板提供了使用说明：

| 框架 | 说明 |
| --- | --- |
| [智能体开发套件 (ADK)](use-an-adk-agent.md) | 根据 Google 内部最佳实践设计，适用于构建 AI 应用的开发者或需要快速开发原型并部署基于代理的强大解决方案的团队。 |
| [Agent2Agent](use-an-a2a-agent.md)（预览版） | [Agent2Agent (A2A) protocol](https://a2a-protocol.org/) 是一种开放标准，旨在让 AI 代理之间实现无缝通信和协作。 |
| [LangChain](use-a-langchain-agent.md) | 由于具有预定义配置和抽象，因此更易于用于基本应用场景。 |
| [LangGraph](use-a-langgraph-agent.md) | 用于定义工作流的基于图表的方法，具有高级人机协同 (human-in-the-loop) 和快退/重放功能。 |
| [AG2（以前称为 AutoGen）](use-an-ag2-agent.md) | AG2 提供多代理对话框架，作为构建 LLM 工作流的高级抽象。 |
| [LlamaIndex](use-a-llamaindex-agent.md)（预览版） | LlamaIndex 的查询流水线提供了一个高级接口，用于创建检索增强生成 (RAG) 工作流。 |
| [自定义](use-a-custom-agent.md) | 未使用框架专用模板开发和部署的代理。 |
| [运行时合同](runtime-contract.md) | 基于自定义容器的代理的 HTTP API 规范。 |

## 使用在 localhost 上运行的智能体

如果您通过在 `http://localhost:PORT_NUMBER` 上监听请求的 API 服务器提供代理，则需要向以下地址发送请求：

```
http://localhost:PORT_NUMBER/API_PATH
```

其中

- `PORT_NUMBER` 是服务器正在监听的端口号（例如 `8080`）
- `API_PATH` 是相应 API 端点的路径（例如 [`run`](https://adk.dev/runtime/api-server/#run-agent-single-response) 或 [`run_sse`](https://adk.dev/runtime/api-server/#run-agent-streaming)）

## 通过底层 API 使用已部署的智能体

如果您已[部署](deploy-an-agent.md)代理，则需要向相应的端点发送请求：

```
https://LOCATION-aiplatform.googleapis.com/reasoningEngines/v1/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/API_PATH
```

其中

- `PROJECT_ID` 是您[部署](deploy-an-agent.md)智能体的 Google Cloud 项目 ID
- `LOCATION` 是智能体部署所在的[区域](../../resources/agent-locations.md)
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示
- `API_PATH` 是相应 API 端点的路径

此端点相当于将 localhost 基础网址替换为已部署的代理基础网址。如果您要部署自定义容器，则 API 端点以及请求和响应结构由[运行时协定](runtime-contract.md)定义。

举例来说，如果您通过 [Dockerfile](deploy-an-agent.md#from-dockerfile) 或[容器映像](deploy-an-agent.md#from-container-image)部署了 [ADK API 服务器](https://adk.dev/runtime/api-server)，请按如下方式调用 [API 端点](https://adk.dev/runtime/api-server/#api-endpoints)：

### [运行智能体（单次回答）](https://adk.dev/runtime/api-server/#run-agent-single-response)

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run -d '{
  "appName": "my_sample_agent",
  "userId": "u_123",
  "sessionId": "s_abc",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the capital of France?"}]
  }
}'
```

### [运行智能体（流式传输）](https://adk.dev/runtime/api-server/#run-agent-streaming)

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run_sse -d '{
  "appName": "my_sample_agent",
  "userId": "u_123",
  "sessionId": "s_abc",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the weather in New York?"}]
  },
  "streaming": true
}'
```

## 在 Google Cloud 控制台中使用已部署的代理

对于使用 ADK 开发的已部署智能体，您可以使用Google Cloud 控制台与智能体进行交互：

1. 在 Google Cloud 控制台中，前往**智能体平台**“部署”页面。

   [前往 Agent Platform 部署](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)

   属于所选项目的运行时会显示在列表中。您可以使用**过滤条件**字段，按指定列过滤列表。
2. 点击运行时系统的名称。
3. 点击**试用区**标签页。
4. 您可以**输入消息**与代理互动，然后点击**新会话**以与代理开始新会话。
5. 如果您[通过 OpenTelemetry 启用了跟踪记录](tracing.md#write-traces)，则可以查看代理在互动期间的行为详情：

  - **跟踪记录**：您与智能体对话的跟踪记录。
  - **事件**：在您与智能体对话期间调用的 API 和事件详细信息的图表。
  - **状态**：有关智能体在对话期间的状态的信息。
  - **会话**：与智能体关联的会话列表。如需了解详情，请参阅[使用 Google Cloud 控制台或 API 调用进行管理](../sessions/manage-with-api.md)

### Playground 支持

您可以使用以下框架来试用代理：

| 框架 | 与代理对话 | 查看会话 |
| --- | --- | --- |
| ADK | 支持 | 支持。需要智能体实现 [Agent Platform 会话](../sessions.md)以实现持久性。 |
| Agent2Agent (A2A) | 支持。需要智能体实现 [Agent Platform 会话](../sessions.md)以实现持久性。 | 支持。要求智能体使用 Agent Platform 会话，并且智能体必须将 `user_id` 值作为上下文对象的一部分发送。如需查看如何将 `user_id` 值作为 Agent Executor 的一部分进行传递的示例，请参阅[开始使用 A2A](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb?hl=zh-cn#scrollTo=R-d-VhZi7RIM) 笔记本。 |

> **注意**：Playground 不支持上传本地文件。如需向 ADK 代理发送文件（例如文档、图片或音频），请改用 Agent Platform SDK 或 API。如需了解详情，请参阅[使用多模态内容查询智能体](use-an-adk-agent.md#multimodal-content)。

## 后续步骤

- [评估智能体](../../optimize/evaluation/agent-evaluation.md)。
- [管理已部署的智能体](manage-deployed-agents.md)。
- [获取支持](../../resources/agent-support.md)。
