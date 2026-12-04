---
title: "在 Agent Runtime 中使用智能体时进行问题排查"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage?hl=zh-cn
---

本文档介绍了如何解决在[使用代理](../scale/runtime/use-an-agent.md)时可能遇到的错误。

注意：如需搜索和过滤代理错误日志，请[使用 Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface?hl=zh-cn)，将 `RESOURCE TYPE` 选择为“Vertex AI 推理引擎”，然后选择相应的 `RESOURCE CONTAINER` 值（即项目编号）和 `REASONING ENGINE ID` 值。

## 操作架构为空

如果您的代理从 `.operation_schemas()` 返回一个空列表，则可能是以下某一问题导致的：

### 在创建代理期间生成架构失败

**问题**：

部署代理时，您收到类似以下内容的警告：

```
WARNING:vertexai.agent_engines:failed to generate schema: issubclass() arg 1 must be a class
```

**可能的原因**：

如果您在低于 `1.49.0` 的 `google-cloud-aiplatform` 版本上使用预构建的 `LangchainAgent` 模板部署代理，则可能会出现此警告。如需检查您所使用的版本，请在终端中运行以下命令：

```bash
pip show google-cloud-aiplatform
```

**推荐的解决方案**：

在终端中运行以下命令以更新 `google-cloud-aiplatform` 软件包：

```bash
pip install google-cloud-aiplatform --upgrade
```

更新 `google-cloud-aiplatform` 软件包后，请运行以下命令以验证其版本是否为 `1.49.0` 或更高版本：

```bash
pip show google-cloud-aiplatform
```

如果您在使用笔记本实例（例如 Jupyter、Colab 或 Workbench），则可能需要重启运行时才能使用更新后的软件包。当您验证 `google-cloud-aiplatform` 版本为 `1.49.0` 或更高版本后，请尝试再次[部署代理](../scale/runtime/deploy-an-agent.md)。

## 查询代理时出现 `PermissionDenied` 错误

如果您没有所需的权限，您的查询可能会失败。

### Agent Platform 扩展程序权限

**问题**

您可能会收到类似于以下内容的 `PermissionDenied` 错误：

```
Permission 'aiplatform.extensions.get' denied on resource
'//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/extensions/
{EXTENSION}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
domain: "aiplatform.googleapis.com"
metadata {
  key: "permission"
  value: "aiplatform.extensions.get"
}
metadata {
  key: "resource"
  value: "projects/{PROJECT_ID}/locations/{LOCATION}/extensions/{EXTENSION}"
}
]
```

您的代理没有 Agent Platform 扩展程序权限。如需将 Agent Platform 扩展程序与 Agent Runtime 搭配使用，请向您的代理身份服务账号授予 Agent Platform User (`roles/aiplatform.user`) 角色。如需了解详情，请参阅[为代理设置身份和权限](../build/runtime/setup.md#identity-and-permissions)。

### LLM 权限

**问题**：

您可能会收到类似于以下内容的 `PermissionDenied` 错误：

```
PermissionDenied: 403 Permission 'aiplatform.endpoints.predict' denied on resource
'//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/
google/models/{MODEL}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
domain: "aiplatform.googleapis.com"
metadata {
  key: "permission"
  value: "aiplatform.endpoints.predict"
}
metadata {
  key: "resource"
  value: "projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL}"
}
]
```

**可能的原因**：

您的代理身份[服务账号](../build/runtime/setup.md#identity-and-permissions)可能没有适当的权限来查询您的大语言模型 (LLM)。

**推荐的解决方案**：

确保您的服务账号具有错误消息中列出的适当 Identity and Access Management (IAM) 权限。您可能缺少的 IAM 权限的一个例子是 `aiplatform.endpoints.predict`。如需了解详情，请参阅[为代理设置身份和权限](../build/runtime/setup.md#identity-and-permissions)。

### 外部 Google Cloud 服务和工具权限

**问题**：

智能体在容器启动期间或在调用其他 Google Cloud服务或工具（例如 Application Integration、Integration Connectors、BigQuery 或 Cloud Storage）回答查询时失败，并显示 `403`、`PERMISSION_DENIED` 错误。

**可能的原因**：

默认情况下，代理的运行时身份（无论是使用[代理身份](../scale/runtime/agent-identity.md)还是默认 AI Platform Reasoning Engine Service Agent）仅具有默认 Agent Runtime 权限。它不会自动包含外部 Google Cloud 服务或工具集（例如 ADK 的 `ApplicationIntegrationToolset`）的 IAM 角色。在容器启动时，如果工具在初始化期间提取连接元数据或架构，可能会在智能体开始处理流量之前失败，并显示 `403` 错误。

**推荐的解决方案**：

- 在 Logs Explorer 中查看代理的日志，找到缺失的权限或被拒绝的服务调用。
- 向代理的[代理身份](../scale/runtime/agent-identity.md)或专用[自定义服务账号](../build/runtime/setup.md#custom-service-account)授予该服务所需的 IAM 角色，而不是向共享的默认服务代理授予宽泛的角色。如需了解所需的确切角色，请参阅[为代理设置身份和权限](../build/runtime/setup.md#identity-and-permissions)以及外部服务或工具的文档。

## 请求在到达您的代理之前被拒绝

如果您的请求在 Agent Runtime 将其发送到您的智能体之前失败，则可能是以下某一问题导致的：

### 找不到智能体

**问题**：

请求失败，并显示 `404`、`NOT_FOUND` 状态 (`REASONING_ENGINE_NOT_FOUND`) 和类似于以下内容的消息：

```
The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` was not found.
```

**可能的原因**：

- 请求中的项目、位置或资源 ID 不正确。
- 智能体已删除。

**推荐的解决方案**：

- 将出错提示中的资源名称与已部署的代理进行比较。请参阅[列出已部署的代理](../scale/runtime/manage-deployed-agents.md#list)。
- 确保您的客户端将请求发送到您部署智能体的项目和区域。

### 智能体处于非活跃状态

**问题**：

请求失败，并显示 `403`、`PERMISSION_DENIED` 状态 (`REASONING_ENGINE_NOT_ACTIVE`) 和类似于以下内容的消息：

```
The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` is not active, so it can't serve requests.
```

**可能的原因**：

- 智能体仍在创建中。
- 未能创建智能体。
- 正在删除代理。

**推荐的解决方案**：

- 如果您刚刚创建了代理，请等待创建完成，然后重试请求。
- 如果代理创建失败，请查看错误元数据的 `logs_url` 字段中链接的日志，以找出原因。请修正错误，然后重新部署代理。请参阅[排查智能体部署问题](agent-deployment.md)。

### 代理没有正在运行的实例

**问题**：

请求失败，并显示 `400`、`FAILED_PRECONDITION` 状态 (`REASONING_ENGINE_NO_RUNNING_INSTANCES`) 和类似于以下内容的消息：

```
The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` has no running instances because no agent is deployed to it.
```

**可能的原因**：

资源存在，但在创建或更新期间未指定要部署的智能体（对象、源文件或容器映像）。

**推荐的解决方案**：

使用要部署的代理更新资源。请参阅[更新已部署的代理](../scale/runtime/manage-deployed-agents.md#update)。

### 未定义 A2A 方法

**问题**：

A2A 请求失败，状态为 `400`、`FAILED_PRECONDITION` (`REASONING_ENGINE_A2A_NOT_CONFIGURED`)，并显示类似于以下内容的消息：

```
The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` does not define A2A methods, so it can't serve A2A requests.
```

**可能的原因**：

您向一个并非 A2A 智能体的智能体发送了 A2A 请求，例如请求智能体卡片或发送消息。

**推荐的解决方案**：

- 如需处理 A2A 请求，请部署 A2A 智能体。请参阅[创建 A2A 智能体](../build/runtime/create-an-a2a-agent.md)。
- 如需查询非 A2A 智能体，请参阅[使用智能体](../scale/runtime/use-an-agent.md)。

### 请求载荷过大

**问题**：

请求失败，并显示 `400`、`FAILED_PRECONDITION` 状态 (`REASONING_ENGINE_REQUEST_TOO_LARGE`) 或 HTTP `413 Request Entity Too Large` 错误，以及类似于以下内容的消息：

```
The request to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` exceeds the 32 MiB maximum HTTP payload size (about 24 MiB for Base64-encoded files).
```

**可能的原因**：

- Agent Runtime 强制执行固定的 32 MiB HTTP 请求正文大小上限。
- 在 JSON 中采用 Base64 编码的内嵌文件附件会扩大约 33%，因此大于约 24 MiB 的文件会超出 32 MiB 的载荷限制。
- 在多轮对话中，累积的对话历史记录和请求载荷中发送的先前附件会导致总请求正文超过 32 MiB。

> **注意：**调整实例数量、CPU 或内存伸缩设置不会增加 32 MiB 的 HTTP 请求载荷上限，并且被拒绝的请求不会到达代理容器或生成容器日志。

**推荐的解决方案**：

- 将大文件上传到 Cloud Storage，并在请求中传递 `gs://` URI，而不是内嵌的 Base64 编码字节。
- 在发送大型附件之前，请先对其进行压缩、拆分或缩减，使序列化 HTTP 请求正文的总大小保持在 32 MiB（约 24 MiB 的原始文件）以下。
- 当多轮对话上下文接近上限时，请发起新对话或从对话记录中剪除较早的附件。

## 调用代理时请求失败

如果您的请求在 Agent Runtime 调用代理时失败，则可能是以下某一问题导致的：

### 智能体未及时完成回答

**问题**：

请求失败，并显示 `400`、`FAILED_PRECONDITION` 状态 (`REASONING_ENGINE_AGENT_TIMEOUT`) 和类似于以下内容的消息：

```
The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` did not finish responding before the request timed out.
```

Agent Runtime 调用了您的智能体，但智能体未在请求的时间限制内完成回答。

**可能的原因**：

智能体处理此请求的时间过长。常见原因可能包括：

- 模型或工具调用速度缓慢。
- 正在等待外部服务。
- 智能体中长时间运行的代码。

**推荐的解决方案**：

- 检查错误元数据的 `logs_url` 字段中关联的日志，了解请求在哪些方面花费了时间。
- 减少代理针对每个请求的工作量，或加快缓慢的依赖项。
  如需了解流式查询的超时上限，请参阅[流式响应](../build/runtime/create-a-custom-agent.md#streaming-responses)。
- 重试请求。

### 智能体未能响应

**问题**：

请求失败，并显示 `400`、`FAILED_PRECONDITION` 状态 (`REASONING_ENGINE_AGENT_UNAVAILABLE`) 和类似于以下内容的消息：

```
The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`, or the environment that runs it, failed to respond: the connection failed or closed early, or it returned a server error (HTTP 5xx).
```

与代理的连接失败或在收到完整响应之前关闭，或者代理或其 Google 管理的环境返回了 HTTP `5xx` 状态。

> **注意：**如果您的代理返回 HTTP `5xx` 状态，并将 JSON 对象作为响应正文，您会改为在 `Reasoning Engine Execution failed` 错误中收到该正文。请参阅[推理引擎执行失败](../index.md#execution-failed)。

**可能的原因**：

- 代理代码中存在未捕获的异常。
- 智能体的容器在处理请求时崩溃或重启。例如，容器内存不足。
- 代理的容器不接受连接。
- 没有可用于处理请求的代理实例。

**推荐的解决方案**：

- 检查错误元数据的 `logs_url` 字段中关联的日志，看看在请求发生时是否存在未捕获的异常、崩溃或重启。
- 请修正错误，然后重新部署代理。请参阅[更新已部署的代理](../scale/runtime/manage-deployed-agents.md#update)。
- 如果容器内存不足，请减少代理的内存用量或提高其内存上限。请参阅[定义自定义资源控制](../scale/runtime/deploy-an-agent.md#customized-resource-controls)。
- 重试请求。

### 调用智能体时发生内部超时

**问题**：

请求失败，并显示 `500`、`INTERNAL` 状态 (`REASONING_ENGINE_INTERNAL_TIMEOUT`) 和类似于以下内容的消息：

```
An internal timeout occurred while calling the agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`. The agent did not cause this error.
```

**可能的原因**：

Agent Runtime 内部发生超时。此错误并非由您的代理引起。

**推荐的解决方案**：

- 重试请求。
- 如果此错误仍然存在，请参阅[获取代理帮助](../resources/agent-support.md)。

## 推理引擎执行失败

如果您在查询代理时收到“推理引擎执行失败”错误消息，则可能是由本部分中所述的某个问题所导致的。

### `.query()` 的输入无效

**问题**：

您可能会收到类似于以下内容的 `FailedPrecondition` 错误：

```
FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
{"detail":"Invalid request: `{'query': ...}`"}
```

**可能的原因**：

如果您将查询的输入指定为位置参数（而不是关键字参数），就会发生此错误。例如，您可以调用 `agent.query(query_str)` 而非 `agent.query(input=query_str)`。

**推荐的解决方案**：

查询已部署的推理引擎实例时，请将所有输入指定为关键字参数。

### Gemini 模型配额用尽

**问题**：

您可能会收到类似于以下内容之一的错误，这表示错误是从对 Gemini 的调用中引发的：

```
FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
{"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.ResourceExhausted: 429 Unable to submit request because the service is temporarily out of capacity. Try again later."}
```

或者，您会看到其他错误消息：

```
FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
{"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.InternalServerError: 500 Internal error occurred."}
```

**可能的原因**：

如果您最近发送的请求过多，并且已用尽 Gemini 模型配额，就可能会发生这种情况。

**推荐的解决方案**：

请按照 [Gemini 模型配额管理流程](../resources/agent-quotas.md)增加配额。或者，您也可以对测试进行速率限制，然后稍后重试。

### 推理引擎 ID 不正确

**问题**：

您可能会收到一条错误消息，指出推理引擎执行失败，详情为 `Not Found`。

**可能的原因**：

如果您在查询智能体时使用了错误的推理引擎 ID，则可能会发生此错误。

**推荐的解决方案**：

验证您是否为智能体使用了正确的推理引擎 ID。

## 支持资源

如果问题仍未解决，请参阅我们的[支持指南](../resources/agent-support.md)以获取帮助。
