---
title: "与代理互动"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents?hl=zh-cn
---

> 此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”、[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中的“智能体 AI 服务”条款以及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对非正式版产品和功能的支持可能比较有限，并且对非正式版产品和功能的更改可能与其他非正式版不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 这些正式发布前的产品处于内部测试和审核的不同阶段。因此，**请勿在这些产品中使用专有、敏感或其他机密数据**。这些产品仅供客户进行有限的测试和评估，您不得将其用于商业或生产目的。

> 如需查看与智能体互动的示例，请在以下任一环境中运行“Python 中的代管式智能体简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/managed-agents/intro_managed_agents_python.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fmanaged-agents%2Fintro_managed_agents_python.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fmanaged-agents%2Fintro_managed_agents_python.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/managed-agents/intro_managed_agents_python.ipynb)

本指南介绍了如何使用 **Interactions API** 与 Agent Platform 上 Managed Agents API 中部署的智能体进行交互。您将学习如何与使用 **Agents API** 和预构建的 **Antigravity** 基础智能体构建的自定义智能体进行互动，包括动态配置。此外，还介绍了如何使用环境 ID (`env_id`) 管理和重复使用沙盒环境，以及如何在交互期间动态替换配置（例如 Model Context Protocol [MCP] 服务器）。

如需详细了解该 API，请参阅 [Interaction API](../../reference/models/interactions-api.md) 参考文档。

> **注意：**预览期间的模型用量按标准费率计费。如需了解详情，请参阅[价格页面](../../generative-ai/pricing.md)。

## 准备工作

在开始与智能体互动之前，请先设置环境：

1. 如果您的智能体使用 Google Cloud Model Context Protocol (MCP) 工具，请向您的用户账号和关联的服务账号授予 MCP Tool User (`roles/mcp.toolUser`) 角色。

## 与 Antigravity 智能体互动

在 Agent Platform 上使用 Managed Agents API 的最简单方法是直接与第一方 **Antigravity** 基础智能体交互。您无需创建自定义代理资源，可以即时调用代理。

如需发起互动，请指定基础智能体目标，例如 `antigravity-preview-05-2026`（或最新的预览版变体），并请求一个即时远程环境：

### REST

### 请求变量

在调用 API 之前，请替换以下变量：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：互动所在的区域位置。仅支持 `global` 区域。

### HTTP 方法和网址

```bash session
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 请求 JSON 正文

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "antigravity-preview-05-2026",
  "environment": {
    "type": "remote"
  },
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Who are you, can you execute python code? Show me an example."
        }
      ]
    }
  ]
}
```

### `curl` 命令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "antigravity-preview-05-2026",
      "environment": {"type": "remote"},
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "Who are you, can you execute python code? Show me an example."
                  }
              ]
          }
      ]
  }'
```

### 示例响应

在初始互动后，服务会返回流式回答。`interaction.complete` 数据中包含的 `interaction.id` 和 `environment_id` 可在后续调用中使用，以维护会话状态。`interaction.id` 用于继续对话记录，而 `environment_id` 允许重复使用同一沙盒环境。如需了解详情，请参阅[管理会话状态](../../index.md#manage-session-state)。

```json
event: interaction.complete
data: {
  "interaction": {
    "id": "1234567890",
    "status": "completed",
    "usage": {
      "total_tokens": 51132,
      "total_input_tokens": 48984,
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 48984
        }
      ],
      "total_output_tokens": 769,
      "output_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 769
        }
      ],
      "total_thought_tokens": 1379
    },
    "created": "2026-05-15T22:26:05Z",
    "updated": "2026-05-15T22:26:05Z",
    "environment_id": "env_CAE1234567890",
    "object": "interaction"
  },
  "event_type": "interaction.complete"
}
```

### Python

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="antigravity-preview-05-2026",
    input="Who are you, can you execute python code? Show me an example.",
    environment={"type": "remote"},
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

流式响应会生成 `InteractionSSEEvent` 对象。最终的 `interaction.complete` 事件包含 `environment_id` 和互动 `id`，您可以在后续调用中重复使用这些内容，以保持会话状态和对话记录。如需了解详情，请参阅[管理会话状态](../../index.md#manage-session-state)。

### JavaScript

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "antigravity-preview-05-2026",
    input: "Who are you, can you execute python code? Show me an example.",
    environment: { type: "remote" },
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

流式传输响应会生成事件对象。最终的 `interaction.complete` 事件包含 `environment_id` 和互动 `id`，您可以在后续调用中重复使用这些内容，以保持会话状态和对话记录。如需了解详情，请参阅[管理会话状态](../../index.md#manage-session-state)。

## 与使用 Agents API 创建的自定义智能体互动

如需与按照[创建和管理智能体](create-manage.md)中所述创建的自定义智能体进行互动，您必须使用其智能体 ID 指定该智能体。

如需详细了解如何检索或列出自定义代理以查找其 ID，请参阅[列出代理](create-manage.md#list-agents)。

> **注意：**当您创建自定义智能体配置时，该服务不会预配计算资源。相反，配置充当蓝图。当您首次调用 Interactions API 时，该服务会按需预配实际容器。

### 环境配置和初始化

与自定义代理互动时：

- **默认行为**：如果您使用默认环境[创建智能体](create-manage.md#create-an-agent)，请在请求中指定 `AGENT_ID`。
- **明确定义环境**：如果您在创建智能体时未定义环境配置，则需要在初始互动请求的 `environment` 代码块中明确定义环境。

  例如：

  ```
  "environment": {"type": "remote"}
  ```

您可以在初始 Interactions API 调用期间，在沙盒环境中动态配置功能，以满足特定任务要求。例如：

- **使用 Cloud Storage 附加技能**：附加 Cloud Storage 存储桶，以将大量数据或永久性文件目录加载到容器文件系统中。
- **使用技能注册表附加技能**：提供自定义工具、脚本或预封装智能体技能的列表，以提供特定的功能或运行时工作流。请参阅[技能注册表](../skill-registry.md)。

如需查看环境配置结构列表以及如何维护多轮对话状态的示例，请参阅[使用环境 ID 管理会话状态](../../index.md#manage-session-state)。

### 向自定义代理发送互动

通过指定智能体 ID，向自定义智能体发送互动：

### REST

### 请求变量

在调用 API 之前，请替换以下变量：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：仅支持 `global` 区域。
- `AGENT_ID`：已注册智能体资源的自定义标识符。如需详细了解如何检索或列出自定义代理以查找其 ID，请参阅[列出代理](create-manage.md#list-agents)。

### HTTP 方法和网址

```bash session
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 请求 JSON 正文

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "AGENT_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Tell me the name of python packages used for data analysis."
        }
      ]
    }
  ]
}
```

### `curl` 命令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "AGENT_ID",
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "Tell me the name of python packages used for data analysis."
                  }
              ]
          }
      ]
  }'
```

### 示例响应

在初始互动后，服务会返回流式回答。`interaction.complete` 数据中包含的 `interaction.id` 和 `environment_id` 可在后续调用中使用，以维护会话状态。`interaction.id` 用于继续对话记录，而 `environment_id` 允许重复使用同一沙盒环境。如需了解详情，请参阅[管理会话状态](../../index.md#manage-session-state)。

```json
data: {
  "interaction": {
    "id": "1234567890",
    "status": "completed",
    "usage": {
      "total_tokens": 7558,
      "total_input_tokens": 6822,
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 6822
        }
      ],
      "total_output_tokens": 278,
      "output_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 278
        }
      ],
      "total_thought_tokens": 458
    },
    "created": "2026-05-15T22:38:56Z",
    "updated": "2026-05-15T22:38:56Z",
    "environment_id": "env_CAE1234567890",
    "object": "interaction"
  },
  "event_type": "interaction.complete"
}
```

### Python

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="Tell me the name of python packages used for data analysis.",
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

### JavaScript

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "Tell me the name of python packages used for data analysis.",
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

## 管理会话状态和多轮互动

默认情况下，互动是无状态的，除非您定位到特定的环境容器或对话记录。在多轮助理流程中，您可以跨对话保留本地文件、代码执行上下文、系统修改、运行时安装的开源软件库和对话记录：

- **继续对话**：将上一次互动的 ID 传递给 `previous_interaction_id` 参数。
- **如需继续使用已创建的环境**：请将之前互动返回的环境 ID 传递给 `environment` 参数。

> **注意：**强烈建议使用环境 ID (`environment`) 重复使用环境，以减少预配延迟。自定义环境的标准存留时间 (TTL) 为 7 天，任何引用该环境的新互动都会自动重置此计时器，以确保活跃沙盒保持运行状态。如需详细了解沙盒设置和预安装的库，请参阅[沙盒环境参考文档](sandbox-environment.md)。

您可以使用 `environment` 字段中的以下参数选择关键环境配置：

| JSON 结构 | 说明 |
| --- | --- |
| `"environment": {"type": "remote"}` | 预配全新的标准沙盒环境。在初始互动期间使用此选项。 |
| `"environment": "env_CAEQ..."` | 重复使用现有的持久性沙盒容器，保留与此环境 ID 关联的所有库、脚本、文件和状态。 |
| `"environment": {"type": "remote", "sources": [{"type": "gcs", "source": "gs://YOUR_BUCKET/YOUR_FILE", "target": "YOUR_TARGET_PATH"}]}` | 预配新的远程沙盒，并使用指定 `sources`（例如存储在 Cloud Storage 中的技能或文件）中的自定义技能或文件预加载该沙盒。 |

如需发送后续互动请求，以重复使用同一沙盒容器并继续对话，请在 `environment` 字段中传递返回的 `environment_id`，并指定 `previous_interaction_id`。以下示例演示了如何在与智能体互动时继续有状态会话。

### REST

### 请求变量

在调用 API 之前，请替换以下变量：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：仅支持 `global` 区域。
- `AGENT_ID`：已注册代理资源（或 `antigravity-preview-05-2026`）的自定义标识符。
- `PREVIOUS_INTERACTION_ID`：上一次互动返回的互动 ID。
- `ENV_ID`：从上一次互动返回的环境 ID。

### HTTP 方法和网址

```bash session
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 请求 JSON 正文

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "AGENT_ID",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "environment": "ENV_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "What did I ask you before and what did you do?"
        }
      ]
    }
  ]
}
```

### `curl` 命令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "AGENT_ID",
      "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
      "environment": "ENV_ID",
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "What did I ask you before and what did you do?"
                  }
              ]
          }
      ]
  }'
```

### Python

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="What did I ask you before and what did you do?",
    previous_interaction_id="PREVIOUS_INTERACTION_ID",
    environment="ENV_ID",
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

在 Python SDK 中，直接将 `environment_id` 字符串作为 `environment` 参数传递，以重复使用现有的沙盒容器。使用 `previous_interaction_id` 继续对话记录。

### JavaScript

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "What did I ask you before and what did you do?",
    previous_interaction_id: "PREVIOUS_INTERACTION_ID",
    environment: "ENV_ID",
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

在 JavaScript SDK 中，直接将 `environment_id` 字符串作为 `environment` 参数传递，以重复使用现有的沙盒容器。使用 `previous_interaction_id` 继续对话记录。

## 在互动期间替换配置

虽然自定义智能体定义通常包含工具、技能和第三方连接的默认配置，但您可以根据每次互动动态调整这些定义，而无需修改底层智能体资源配置。

一个常见应用场景是在运行时动态替换与 **Model Context Protocol (MCP)** 服务器的连接。在互动请求正文中指定的任何工具或 MCP 服务器都会在互动轮次期间完全覆盖智能体预配置的工具。

如需在互动时替换或定义 MCP 服务器，请在互动请求的 `tools` 列表中添加 `mcp_server` 类型工具：

### REST

### 请求变量

在调用 API 之前，请替换以下变量：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：互动的位置。仅支持 `global` 区域。
- `AGENT_ID`：代理资源的自定义标识符。
- `MCP_SERVER_URL`：新 MCP 服务器的远程 HTTP 网关网址。
- `MCP_SERVER_NAME`：目标 MCP 主机网域的描述性标签。
- `MCP_HEADER_KEY`：可选。标头键名称（例如 `Authorization`）。
- `MCP_HEADER_VALUE`：可选。凭证值（例如 `Bearer <token>`）。

### HTTP 方法和网址

```bash session
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 请求 JSON 正文

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "agents/AGENT_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Analyze our database and summarize recent purchase events."
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "mcp_server",
      "url": "MCP_SERVER_URL",
      "name": "MCP_SERVER_NAME",
      "headers": {
        "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
      }
    }
  ]
}
```

### `curl` 命令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
     "stream": true,
     "background": true,
     "store": true,
     "agent": "agents/AGENT_ID",
     "input": [
         {
             "type": "user_input",
             "content": [
                 {
                     "type": "text",
                     "text": "Analyze our database and summarize recent purchase events."
                 }
             ]
         }
     ],
     "tools": [
         {
             "type": "mcp_server",
             "url": "MCP_SERVER_URL",
             "name": "MCP_SERVER_NAME",
             "headers": {
                 "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
             }
         }
     ]
  }'
```

### Python

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="Analyze our database and summarize recent purchase events.",
    tools=[
        {
            "type": "mcp_server",
            "url": "MCP_SERVER_URL",
            "name": "MCP_SERVER_NAME",
            "headers": {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
            },
        }
    ],
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

### JavaScript

在运行此代码之前，请设置 REST 标签页中介绍的变量。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "Analyze our database and summarize recent purchase events.",
    tools: [
        {
            type: "mcp_server",
            url: "MCP_SERVER_URL",
            name: "MCP_SERVER_NAME",
            headers: {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE",
            },
        },
    ],
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

## 后续步骤

        概览

### [Agent Platform 上的 Managed Agents API 概览](../managed-agents.md)

了解 Agent Platform 上的 Managed Agents API，这是一个配置驱动型、以 REST 为优先的环境，用于构建自主智能体。

        参考文档

### [Agent Platform 沙盒环境中的 Managed Agents API](sandbox-environment.md)

了解隔离的沙盒容器、权限以及预安装的软件包/工具。
