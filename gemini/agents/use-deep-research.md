---
title: "使用 Gemini Deep Research Agent"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品目前为预览版。此产品为非正式版产品，受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 非正式版产品处于内部测试和审核的不同阶段。因此，请勿将专有、敏感或其他机密数据用于这些模型。这些模型仅供客户进行有限的测试和评估，不得用于商业或生产目的。

Gemini Deep Research Agent 是一款托管式 AI 智能体，旨在规划、执行和整合复杂的多步骤研究工作流。该智能体由 Gemini 提供支持，可浏览各种信息环境（包括公共网络和私有企业数据），生成全面的引用报告，从而加快明智决策。

> 如需查看有关如何使用 Gemini Deep Research Agent 的示例，请在以下某个环境中运行“Gemini Deep Research Agent 简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fdeep-research%2Fintro_deep_research.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fdeep-research%2Fintro_deep_research.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)

本页面介绍了如何使用 Gemini Deep Research 智能体，包括其主要功能和限制、如何启动研究任务，以及如何处理超时和错误处理。

## Deep Research 的适用情形

Deep Research 是一个智能体，而不仅仅是一个模型。它最适合允许采用异步分析方法而不是低延迟聊天的场景。

在规划项目时，请考虑 Deep Research 的以下优势：

- **迭代流程**：Deep Research 不像标准对话模型那样生成即时回答，而是遵循有条不紊的多步骤工作流程：规划 > 多来源搜索 > 迭代 > 输出。
- **高级工作负载**：Deep Research 专为处理尽职调查、市场分析和竞争格局分析等复杂任务而设计。
- **广泛的数据接地**：Gemini Deep Research 智能体可以同时查询和整合各种数据源中的信息。这包括远程 MCP 服务器、内部机构知识以及来自上传的文件或文件夹的直接上下文。
- **精美的报告**：它可生成全面的、带有引用的报告，其中可包含可直接用于演示的可视化图表。这些内容包括财务图表、内嵌信息图和市场定位矩阵，它们是使用 HTML 和图片模型生成的。
- **高可控性**：您可以直接在提示中对最终输出进行深度自定义。这包括设置特定语气（例如技术或高管）、定义严格的格式或请求结构化数据表。

下表从多个不同指标（包括延迟时间、输出以及各自最擅长的领域）对 Gemini Deep Research 智能体与标准 Gemini 模型进行了比较：

| 功能 | 标准 Gemini 模型 | Gemini Deep Research 智能体 |
| --- | --- | --- |
| 延迟时间 | 秒 | 分钟 |
| 流程 | 生成 → 输出 | 规划 → 多来源搜索 → 迭代 → 输出 |
| 输出 | 对话式文本和代码 | 包含内嵌图表和图片的详细报告，并附有引用来源 |
| 适用场景 | 聊天机器人、信息提取、摘要 | 市场分析、深入研究、竞争格局 |

## 主要功能

Deep Research 具有以下特性和功能：

- **基于多个来源进行接地**，包括：

  - 远程 MCP 服务器
  - [依托 Agent Search 进行接地](../models/grounding/grounding-with-vertex-ai-search.md)
  - [依托 Google 搜索进行接地](../models/grounding/grounding-with-google-search.md)或[依托 Web 进行接地（企业版）](../models/grounding/web-grounding-enterprise.md)，这些功能均遵循严格的隐私和过滤标准，适用于企业工作负载
  - 内嵌文件和文件夹上传（例如 PDF 和电子表格），让您可以直接将上下文放入研究工作流中并获取引用

- **图片和图表输出**：生成包含可直接用于演示的素材资源的详细报告，例如内嵌信息图、市场定位矩阵图和财务业绩图
- **内嵌引用**

## 如何使用 Deep Research

您可以使用 Google Gen AI SDK 或直接 REST API 请求，通过全球端点 (**v1beta1**) 访问 Gemini Deep Research Agent。如需查看用法示例，请参阅 [GitHub 上的 Gemini Deep Research Agent 笔记本简介](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)。

## 准备工作

## 启动 Deep Research 任务

研究任务涉及反复搜索、检索和分析，可能需要几分钟才能完成。您必须通过将 `background` 设置为 `True` 来异步运行 Gemini Deep Research Agent。

无论是否使用流式传输，您都可以使用 Gemini Deep Research 智能体：

- **轮询（非流式传输）**：设置 `background=True`（以及可选的 `stream=False`）。API 会立即返回 `Interaction` 对象。您可以使用 `id` 属性轮询互动，直到状态从 `in_progress` 转换为 `completed` 或 `failed`。
- **流式传输**：设置 `background=True` 和 `stream=True`，以便在研究过程中接收实时更新。如需了解详情，请参阅[流式传输](../index.md#streaming)。

您还可以将代理配置为使用[延迟层级](../scale/efficiency/autonomous-scheduling.md)，该层级会自动在非高峰时段安排后台作业，并提供 50% 的折扣。如需使用延迟层级，必须在创建任务期间将 `stream` 设置为 `False`。

### Python

```
import time
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

interaction = client.interactions.create(
  input="Analyze competitive positioning for solar energy providers.",
  agent="deep-research-preview-04-2026",
  background=True,
  stream=False,
  service_tier="deferred"
)

print(f"Research started: {interaction.id}")

while True:
  interaction = client.interactions.get(interaction.id)
  if interaction.status == "completed":
    print(interaction.steps[-1].content[0].text)
    break
  elif interaction.status == "failed":
    print(f"Research failed: {interaction.error}")
    break
  time.sleep(10)

```

### REST

```
PROJECT_ID=PROJECT_ID;
curl --max-time 3600 --keepalive-time 10 -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/global/interactions" \
    -d '{
      "input": "Research the history of Google TPUs.",
      "agent": "deep-research-preview-04-2026",
      "background": true,
      "stream": false,
      "service_tier": "deferred"
    }'
```

该 API 会立即返回 `interaction_id`。您可以使用此 ID 轮询状态或重新连接到数据流。

## 流式

Deep Research 支持流式传输，可实时接收研究进度更新，包括思考摘要、文本输出和生成的图片。使用流式传输时，请设置 `background=True` 和 `stream=True`。

以下示例会启动一个研究任务，并使用自动重新连接功能处理数据流。它会跟踪 `interaction_id` 和 `last_event_id`，以便在连接断开时从中断处继续。

```
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

interaction_id = None
last_event_id = None
is_complete = False

def process_stream(stream):
  global interaction_id, last_event_id, is_complete
  for event in stream:
    if event.event_type == "interaction.created":
      interaction_id = event.interaction.id
    if event.event_id:
      last_event_id = event.event_id
    if event.event_type == "step.delta":
      if event.delta.type == "text":
        print(event.delta.text, end="", flush=True)
      elif event.delta.type == "thought":
        print(f"Thought: {event.delta.text}", flush=True)
    elif event.event_type in ("interaction.completed", "error"):
      is_complete = True

stream = client.interactions.create(
  input="Research the history of Google TPUs.",
  agent="deep-research-preview-04-2026",
  background=True,
  stream=True,
  agent_config={"type": "deep-research", "thinking_summaries": "auto"},
)

process_stream(stream)

while not is_complete and interaction_id:
  status = client.interactions.get(interaction_id)
  if status.status != "in_progress":
    break
  stream = client.interactions.get(
    id=interaction_id, stream=True, last_event_id=last_event_id,
  )
  process_stream(stream)
```

## 重新连接到互动直播

如需恢复已丢弃的数据流，请使用原始 `interaction_id` 提交 GET 请求。该 API 将重放会话开始后的所有过去事件，然后再继续进行实时更新。

### Python

```
response = client.interactions.get(
  id = 'INTERACTION_ID',
  stream=True
)
for chunk in response:
  print(chunk)

```

### REST

```
PROJECT_ID=PROJECT_ID;
INTERACTION_ID=INTERACTION_ID

curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/global/interactions/${INTERACTION_ID}"
```

## 工具

Deep Research 支持多种内置和外部工具。
默认情况下（未提供 tools 参数时），智能体可以访问 Google 搜索和网址上下文。您可以明确指定工具，以限制或扩展智能体的功能。支持的工具包括：

| 工具 | 键 | 注意 |
| --- | --- | --- |
| Google 搜索 | `google_search` | 搜索公开网络。 默认处于启用状态。 |
| MCP 服务器 | `mcp_server` | 连接到远程 MCP 服务器 以访问外部工具 |
| 适用于企业的 Web 接地 | `enterprise_web_search` | 具有额外合规控制功能的网页搜索。 |
| Gemini Enterprise Agent Platform 上的 Agent Search | `vertex_ai_search` | 搜索您的网站数据或文档集。 |

### Google 搜索

以下代码会将 Google 搜索作为唯一工具启用：

```
interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="What are the latest developments in quantum computing?",
  tools=[{"type": "google_search"}],
  background=True,
  stream=True
)
```

### MCP 服务器

在工具配置中提供服务器名称和网址。您还可以传递身份验证凭证，并限制智能体可以调用的工具。

请参阅以下参考文档：

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `type` | 字符串 | 是 | 必须为 `"mcp_server"`。 |
| `name` | 字符串 | 否 | MCP 服务器的显示名称。 |
| `url` | 字符串 | 无 | MCP 服务器端点的完整网址。 |
| `headers` | object | 否 | 在向服务器发送每个请求时，作为 HTTP 标头发送的键值对（例如身份验证令牌）。 |
| `allowed_tools` | array | 无 | 限制智能体可以调用服务器中的哪些工具。 |

请参阅以下示例：

```
interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="How to deploy an app to Cloud Run on Google Cloud?",
  tools=[
    {
      "type": "mcp_server",
      "name": "Google Cloud Developer Knowledge",
      "url": "https://developerknowledge.googleapis.com/mcp",
      "headers": {"Authorization": "Bearer token"},
    }
  ],
  background=True,
  stream=True
)
```

### 适用于企业的 Web 接地

Web Grounding for Enterprise 可让组织以安全、合规且最新的网络数据为依据，生成式 AI 回答。它使开发者和企业能够将 AI 模型连接到互联网，同时确保数据隐私权和监管合规。

请参阅以下示例：

```
interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input="Research on the latest trend on AI",
  tools=[
    {
      "type": "google_search",
      "search_type": ["enterprise_web_search"],
    }
  ],
  background=True,
  stream=True
)
```

## 多模态输入

Deep Research 支持多模态输入，包括图片和文档 (PDF)，使智能体能够分析视觉内容，并根据提供的输入进行基于 Web 的调研。

请参阅以下示例：

```
prompt = """
Analyze the interspecies dynamics and behavioral risks present
in the provided image of the African watering hole. Specifically, investigate
the symbiotic relationship between the avian species and the pachyderms
shown, and conduct a risk assessment for the reticulated giraffes based on
their drinking posture relative to the specific predator visible in the
foreground.
"""

interaction = client.interactions.create(
  input=[
    {"type": "text", "text": prompt},
    {
      "type": "image",
      "uri": "https://storage.googleapis.com/generativeai-downloads/images/generated_elephants_giraffes_zebras_sunset.jpg"
    }
  ],
  agent="deep-research-preview-04-2026",
  background=True,
  stream=True
)

print(f"Research started: {interaction.id}")

while True:
  interaction = client.interactions.get(interaction.id)
  if interaction.status == "completed":
    print(interaction.steps[-1].content[0].text)
    break
  elif interaction.status == "failed":
    print(f"Research failed: {interaction.error}")
    break
  time.sleep(10)
```

## 文档处理

您可以直接将文档作为多模态输入传递。智能体分析提供的文档，并根据其内容进行研究。

请参阅以下示例：

```
interaction = client.interactions.create(
  agent="deep-research-preview-04-2026",
  input=[
    {"type": "text", "text": "What is this document about?"},
    {
      "type": "document",
      "uri": "https://arxiv.org/pdf/1706.03762",
      "mime_type": "application/pdf",
    },
  ],
  background=True,
  stream=True
)
```

## 可控性和格式

您可以在提示中提供具体的格式设置说明，从而引导智能体的输出。这样，您就可以将报告划分为特定的部分和子部分，添加数据表，或针对不同的受众群体（例如“技术人员”“高管”或“普通读者”）调整语气。

在输入文本中明确定义输出。请参阅以下示例：

```
prompt = """
Research the competitive landscape of EV batteries.

Format the output as a technical report with the following structure:
1. Executive Summary
2. Key Players (Must include a data table comparing capacity and chemistry)
3. Supply Chain Risks
"""

interaction = client.interactions.create(
    input=prompt,
    agent="deep-research-preview-04-2026",
    background=True,
    stream=True
)
```

## API 参考文档

本部分提供了有关使用 Gemini Deep Research 智能体的 API 参考文档。

如需了解详情，请参阅 [Interactions API](../reference/models/interactions-api.md)。

### 方法：interactions.create

**全名：**`projects.locations.interactions.create`

发起新的 Deep Research 会话。

#### 端点

post

`https://aiplatform.googleapis.com/v1beta1/{parent}/interactions`

#### 请求正文参数

请求正文参数可以包括以下内容：

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `agent` | `string` | 必需。指定代理 ID 代码（例如 `deep-research-preview-04-2026`）。 |
| `background` | `boolean` | 必需。异步运行互动。 必须设置为 `true`。 |
| `stream` | `boolean` | 可选。启用流式传输。默认值为 `false`。 |
| `input` | `array` 或 `string` | 必需。包含用户输入的列表。仅支持单个对象。 |
| `tools` | `array` | 替换默认工具。支持 `google_search`、`external_data_mcp`、`vertex_search` 等。 |
| `service_tier` | `string` | 设置为 `deferred` 可使用[延迟层级](../scale/efficiency/autonomous-scheduling.md)，该层级会自动在非高峰时段安排后台作业。 |

## 超时和错误处理

与智能体互动时，您可能会遇到连接超时或系统错误。本部分介绍了如何识别和解决软超时和硬故障。

### 软超时

当智能体仍在处理请求时，如果 Interactions API 连接断开，就会发生软超时。智能体会继续在后台执行请求。

如需恢复会话并查看重放的事件，请使用 `interaction_id` 重新连接到数据流。请参阅[重新连接到互动直播](../index.md#reconnect)。

### 硬故障

当代理或内部系统错误导致代理上下文完全终止时，就会发生硬故障。这些错误通常会返回 `HTTP 500` 状态代码。常见原因包括超出 120 分钟的执行限制或遇到系统故障。

如需解决此失败问题，请停止当前会话，并在开始新会话之前优化查询。

## 最佳做法

向自主代理授予对网络和文件的访问权限会带来独特的动态。在实施项目时，请考虑以下最佳实践：

- **提示未知信息**：明确指示智能体如何处理缺失的数据。例如，告诉它如果无法获取某个数字，就直接说明，而不是进行估算。
- **避免提示注入风险**：确保上传的文件来自可信来源，因为恶意文件可能包含旨在操纵代理输出的隐藏文本。
- **避免数据渗漏**：如果要求智能体总结敏感的内部数据，同时又授予其浏览公共网络的权限，请务必格外谨慎。
- **验证引用**：虽然应用了企业级过滤，但请务必验证回答中提供的引用，以确保网络来源信誉良好。

## 限制

在规划项目时，请考虑以下限制：

- **仅限单轮**：仅支持单轮查询。不支持使用 API 的 `previous_interaction_id` 字段。
- **企业级安全性**：在预览版期间，不支持客户管理的加密密钥 (CMEK) 和 VPC Service Controls。多区域数据驻留限制正在评估中。
- **缓存**：此服务默认启用隐式缓存。无法关闭。
- **数据保留**：提示和生成的输出会存储 7 天，以便进行标准处理。使用“依托 Google 搜索进行接地”时，Google 会将提示、上下文信息和生成的输出存储三天，以便进行调试和测试。如果您使用“依托 Google 搜索进行接地”，则无法关闭对此类信息的存储。如果您要求零数据保留，建议使用企业版 Web Grounding。

## 价格

Deep Research 利用 Gemini 的高级推理功能来执行多步骤智能体研究任务。结算费用包括模型用量（词元）和工具执行（搜索和接地）。

对于后台作业，您可以使用[延迟层级](../scale/efficiency/autonomous-scheduling.md)来享受折扣。

如需了解详情，请参阅[价格](../generative-ai/pricing.md)。

### 费用跟踪

默认情况下，Gemini Deep Research 代理会自动将 `is_deep_research` 用户标签应用于其操作。在 Google Cloud中，标签是轻量级键值对，用于在整个基础架构中整理资源和跟踪费用。

- **自动添加标签**：您无需在 API 请求中手动配置此标签；代理会默认为所有已执行的任务添加 `is_deep_research` 标签。
- **结算过滤**：Deep Research 结算报告可使用 `is_deep_research` 结算标签进行过滤。
- **全面跟踪**：`is_deep_research` 结算标签同时适用于模型用量（输入和输出 token）和工具执行（搜索和接地用量）。这有助于您汇总和计算异步研究工作流的总费用。

> **注意：**如需了解在 Google Cloud 环境中如何使用标签进行资源组织和费用分配的更广泛策略，请参阅[有关标签的 Resource Manager 文档](https://docs.cloud.google.com/resource-manager/docs/labels-overview?hl=zh-cn)。

## 配额

为了应对更高的流量、并发后台任务或更繁重的研究工作负载，您可以直接在 Google Cloud 项目中申请提高 Agent Platform API 的配额。

如需增加配额，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**配额和系统限制**页面。

   [前往“Quotas and system limits”（配额和系统限制）页面](https://console.cloud.google.com/iam-admin/quotas?hl=zh-cn)
2. 确保您已选择运行 Deep Research 工作负载的正确项目。
3. 在过滤条件搜索框中，搜索 **Agent Platform API** (`aiplatform.googleapis.com`)，找到相关的智能体和互动配额。
4. 选择您需要调整的具体配额限制。
5. 点击**修改配额**。
6. 在**配额更改**对话框的**新值**字段中，输入您请求的限制。在请求说明中提供明确的理由。
   提及您的具体 Deep Research 用例、后台执行需求和预期流量模式，有助于加快审批流程。
7. 点击**提交请求**。

> **注意：**配额增加请求通常需要几个工作日才能处理完毕。
>       强烈建议您在生产环境发布或预期用量激增之前，主动监控用量并提交增加请求。

## 合规性和安全性

本部分介绍了数据的保留和缓存方式，并列出了预览版期间不支持的安全控制措施。

### 数据保留

提示和生成的输出会存储七 (7) 天，以便进行标准处理。

如[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)第 19 节“生成式 AI 服务：依托 Google 搜索进行接地”中所述，Google 会将客户可能提供的提示和上下文信息以及生成的输出存储三 (3) 天，以便创建接地结果和搜索建议，并且这些存储的信息可能会用于调试和测试支持依托 Google 搜索进行接地的系统。如果您使用“依托 Google 搜索进行接地”，则无法禁止存储此信息。
如果您要求零数据保留，建议使用[企业版 Web Grounding](../models/grounding/web-grounding-enterprise.md)。

### 缓存

对于 Deep Research，[隐式缓存](../models/context-cache/context-cache-overview.md)默认处于启用状态，并且无法关闭。

### 安全控制

预览版期间不支持以下安全控制：

- 客户管理的加密密钥 (CMEK)
- VPC Service Controls (VPC-SC)
- Access Transparency (AXT)
- 数据驻留
- 多区域数据驻留

## 后续步骤

        参考文档

### [Interactions API 参考文档](../reference/models/interactions-api.md)

了解 Interactions API，该 API 可让您与智能体互动。

        教程

### [Notebook：Gemini Deep Research 智能体简介](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/deep-research/intro_deep_research.ipynb)

在 GitHub 上开始使用此 Deep Research Python 笔记本。
