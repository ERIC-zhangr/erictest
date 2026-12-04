---
title: "使用 Agent Retrieval 远程 MCP 服务器连接到 AI 和自定义应用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/use-agent-retrieval-mcp?hl=zh-cn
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

本文档介绍了如何使用 Gemini Enterprise Agent Platform 远程 Model Context Protocol (MCP) 服务器连接到 AI 应用，包括 Antigravity、ChatGPT、Claude 以及您正在开发的自定义应用。借助 Agent Retrieval 远程 MCP 服务器，您可以访问和运行 Agent Retrieval 工具，以检查集合和索引，并通过依托 AI (技术) 的开发环境和 AI 智能体平台对数据执行向量、语义、混合和文本搜索。启用 Gemini Enterprise Agent Platform API 后，Gemini Enterprise Agent Platform 远程 MCP 服务器也会随之启用。

[Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) (MCP) 规范了大语言模型 (LLM) 以及 AI 应用或智能体与外部数据源的连接方式。借助 MCP 服务器，您可以使用其工具、资源和提示来执行操作，并从其后端服务获取更新后的数据。

## 本地 MCP 服务器和远程 MCP 服务器有何区别？

本地 MCP 服务器
通常在本地机器上运行，并使用标准输入和输出流 (stdio) 在同一设备上的服务之间进行通信。
远程 MCP 服务器
在服务的基础设施上运行，并向 AI 应用提供 HTTP 端点，以便 AI MCP 客户端与 MCP 服务器之间进行通信。如需详细了解 MCP 架构，请参阅 [MCP 架构](https://modelcontextprotocol.io/docs/learn/architecture)。

## 无状态核心

从 [MCP 版本 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 开始，MCP 从双向有状态协议更改为无状态协议。每个 MCP 请求都是自描述的，可以使用标头进行路由。不需要 `initialize`/`initialized` 握手或 `Mcp-Session-Id`，因为每个请求都包含 HTTP 标头或 `_meta` 参数中所需的所有信息。MCP 服务器可以通过[多往返请求 (MRTR)](https://modelcontextprotocol.io/specification/latest/basic/patterns/mrtr) 请求工具所需的其他信息。

为了在不解析请求正文的情况下帮助路由和处理请求，需要一些 MCP 标头，包括：

- MCP 规范要求的标头，例如[协议版本标头](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#protocol-version-header)和[标准请求标头](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#standard-request-headers)。
- 由 MCP 服务器定义的[自定义标头](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http#custom-headers-from-tool-parameters)。这些标头会使用 `x-mcp-header` 属性从工具的输入架构镜像到 HTTP 标头中。例如，MCP 服务器可能会定义一个自定义标头，用于指定 Google Cloud 区域或项目 ID。

如需详细了解 MCP 架构，请参阅 MCP 版本 2026-07-28 [规范](https://modelcontextprotocol.io/specification/2026-07-28)和[主要变更](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

## Google 和 Google Cloud 远程 MCP 服务器

Google 和 Google Cloud 远程 MCP 服务器具有以下功能和优势：

- 简化、集中的发现
- 托管式全球或区域 HTTP 端点
- 细粒度授权
- 可选的提示和回答安全功能，由 Model Armor 提供保护
- 集中式审核日志记录

如需了解其他 MCP 服务器以及 Google Cloud MCP 服务器可用的安全和治理控制措施，请参阅 [Google Cloud MCP 服务器概览](https://docs.cloud.google.com/mcp/overview?hl=zh-cn)。

## 准备工作

1. 启用 Agent Retrieval API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=vectorsearch.googleapis.com&hl=zh-cn)

### 所需的角色

如需获得使用智能体检索 MCP 服务器所需的权限，请让管理员为您授予您要使用智能体检索 MCP 服务器的项目中的以下 IAM 角色：

- 进行 MCP 工具调用：[MCP Tool User](https://docs.cloud.google.com/iam/docs/roles-permissions/mcp?hl=zh-cn#mcp.toolUser) (`roles/mcp.toolUser`)
- 读取智能体检索资源：[Vector Search Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch?hl=zh-cn#vectorsearch.viewer) (`roles/vectorsearch.viewer`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

这些预定义角色包含使用智能体检索 MCP 服务器所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

如需使用智能体检索 MCP 服务器，您需要拥有以下权限：

- 进行 MCP 工具调用：
                    `mcp.tools.call`
- 列出并检查集合和索引：`vectorsearch.collections.list`、`vectorsearch.collections.get`、`vectorsearch.indexes.list`、`vectorsearch.indexes.get`
- 读取和搜索数据对象：`vectorsearch.dataObjects.get`、`vectorsearch.dataObjects.query`、`vectorsearch.dataObjects.search`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

智能体检索 MCP 服务器仅公开只读工具，不需要写入权限。

## 身份验证和授权

智能体检索 MCP 服务器使用 [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2?hl=zh-cn) 协议和 [IAM](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn) 进行身份验证和授权。支持所有 [Google Cloud 身份](https://docs.cloud.google.com/docs/authentication/identity-products?hl=zh-cn)用于向 MCP 服务器进行身份验证。

我们建议您为使用 MCP 工具的智能体创建单独的身份，以便控制和监控对资源的访问。如需详细了解身份验证，请参阅[向 MCP 服务器进行身份验证](https://docs.cloud.google.com/mcp/authenticate-mcp?hl=zh-cn)。

## 智能体检索 MCP OAuth 范围

OAuth 2.0 使用范围和凭证来确定经过身份验证的主账号是否有权对资源执行特定操作。如需详细了解 Google 的 OAuth 2.0 范围，请参阅[使用 OAuth 2.0 访问 Google API](https://developers.google.com/identity/protocols/oauth2?hl=zh-cn)。

智能体检索 MCP 服务器接受以下 OAuth 范围：

| 范围 URI | 说明 |
| --- | --- |
| `https://www.googleapis.com/auth/cloud-platform` | 授予对所有 Google Cloud 服务的广泛访问权限，包括所有 Agent Retrieval 功能。 |

## 将 MCP 客户端配置为使用智能体检索 MCP 服务器

Claude 或 Antigravity 等 AI 应用和智能体可以实例化连接到单个 MCP 服务器的 MCP 客户端。一个 AI 应用可以有多个连接到不同 MCP 服务器的客户端。如果您的应用未在[特定于客户端的指南](https://docs.cloud.google.com/mcp/configure-mcp-ai-application?hl=zh-cn#client-specific-guidance)中列出，则可以使用以下信息从大多数应用进行连接。

在 AI 应用中，寻找添加或连接到远程 MCP 服务器的方式。对于 Agent Retrieval MCP 服务器，请根据需要输入以下信息：

- **服务器名称**：智能体检索 MCP 服务器
- **服务器网址**或**端点**：`https://vectorsearch.googleapis.com/mcp`

  此单一端点公开了所有九个 Agent Retrieval MCP 工具。
  工具调用通过[基于标头的路由](../../index.md#header-based-routing)分派到正确的后端。
- **传输**：[可流式传输的 HTTP](https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http)
- **身份验证详细信息**：您的 Google Cloud 凭证、您的 OAuth 客户端 ID 和密钥，或代理身份和凭证。如需详细了解身份验证，请参阅[向 MCP 服务器进行身份验证](https://docs.cloud.google.com/mcp/authenticate-mcp?hl=zh-cn)。

### 基于标头的路由和客户端协议要求

智能体检索 MCP 服务器会根据两个 HTTP 标头在网络边缘分派每个 `tools/call`：

- `Mcp-Name` - 必须与请求正文中的工具名称 (`params.name`) 相同。
- `Mcp-Param-Region` - 必须等于请求正文中的 `location` 参数（`params.arguments.location`，例如 `us-central1`）。

如果任一标头缺失或与正文不匹配，请求会被拒绝并显示 `HTTP 400 Bad Request`。

您的 MCP 客户端必须根据 `tools/call` 动态发出这些标头。
此行为在 MCP 协议版本 `2026-07-28` 及更高版本中已标准化；请确保您的 MCP 客户端库在 `initialize` 握手期间至少通告此协议版本。如果客户端固定到早期协议版本，或固定到不支持动态标头发送的 SDK 版本，则无法通过统一的 `/mcp` 端点使用智能体检索 MCP 服务器。

### 重定向 URI

对于基于 Web 的应用和某些桌面应用，您必须在创建用于身份验证的客户端 ID 和密钥时将重定向 URI 列入许可清单。授权服务器使用重定向 URI 向您的应用发送令牌。应用的文档应指定您必须使用的重定向 URI。不支持[自定义重定向 URI](https://developers.google.com/identity/protocols/oauth2/native-app?hl=zh-cn#redirect-uri_custom-scheme)。

如需了解有关设置和连接到 MCP 服务器的应用专属指南，请参阅[客户端专属指南](https://docs.cloud.google.com/mcp/configure-mcp-ai-application?hl=zh-cn#client-specific-guidance)。

如需了解更一般的指南，请参阅以下资源：

- [连接到远程 MCP 服务器](https://modelcontextprotocol.io/docs/develop/connect-remote-servers)。
- [在 AI 应用中配置 MCP](https://docs.cloud.google.com/mcp/configure-mcp-ai-application?hl=zh-cn)。

## 可用工具

智能体检索 MCP 服务器提供九种只读工具：

| 工具 | 说明 |
| --- | --- |
| `list_collections` | 列出项目和位置中的智能体检索集合。 |
| `get_collection` | 检索特定集合的架构和元数据。 |
| `list_indexes` | 列出在集合中定义的索引。 |
| `get_index` | 检索特定索引的配置。 |
| `get_data_object` | 从集合中按 ID 检索数据对象。 |
| `search_data_objects` | 针对集合运行向量搜索、语义搜索或文本搜索。 |
| `query_data_objects` | 列出与过滤表达式匹配的数据对象。 |
| `batch_search_data_objects` | 并行运行多项搜索，并使用倒数排序融合 (RRF) 或 Vertex Ranking API 融合结果。 |
| `aggregate_data_objects` | 汇总与过滤表达式匹配的数据对象（例如计数）。 |

所有工具均为只读；MCP 服务器不会对 Agent Retrieval 资源公开任何写入、更新或删除操作。

### 列出工具

使用 [MCP 检查器](https://modelcontextprotocol.io/docs/tools/inspector)列出工具，或直接向智能体检索 MCP 服务器发送 `tools/list` HTTP 请求。`tools/list` 方法不需要进行身份验证。

智能体检索 MCP 服务器支持 [MCP 2026-07-28 无状态协议](https://modelcontextprotocol.io/specification/2026-07-28)，因此每个无状态请求都是自描述的，并且必须在 `MCP-Protocol-Version` HTTP 标头和 `_meta.io.modelcontextprotocol/protocolVersion` 正文字段中声明协议版本，以及一个 `_meta.io.modelcontextprotocol/clientCapabilities` 对象（接受空对象）。`Mcp-Method` HTTP 标头还必须与正文中的 `method` 匹配。

```
curl -X POST 'https://vectorsearch.googleapis.com/mcp' \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json' \
  -H 'MCP-Protocol-Version: 2026-07-28' \
  -H 'Mcp-Method: tools/list' \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/list",
    "params": {
      "_meta": {
        "io.modelcontextprotocol/protocolVersion": "2026-07-28",
        "io.modelcontextprotocol/clientCapabilities": {}
      }
    }
  }'
```

## 示例应用场景

以下是智能体检索 MCP 服务器的示例应用场景：

- **资源检查**：列出项目中的集合和索引，并检查其架构和元数据。
- **向量和语义搜索**：针对集合运行向量或语义搜索，以查找与查询最相关的数据对象。
- **混合检索**：在单个批量调用中结合语义、文本和 Vector Search，并使用倒数排序融合 (RRF) 或 Vertex Ranking API 融合结果。
- **数据对象检索**：按 ID 检索单个数据对象，或按过滤条件查询集合以检查提取的记录。

### 示例提示

- “列出 `REGION` 中项目 `PROJECT_ID` 的智能体检索集合。”
- “显示区域 `REGION` 中集合 `COLLECTION_ID` 的架构。”
- “对集合 `COLLECTION_ID` 运行语义搜索，查找 `QUERY_TEXT` 并返回前 5 个最近邻。”
- "Do a hybrid search on collection `COLLECTION_ID`
  for `QUERY_TEXT` that combines semantic and text
  search, then rerank the top 50 with
  `semantic-ranker-fast@latest`."
- "从集合 `COLLECTION_ID` 中获取 ID 为 `DATA_OBJECT_ID` 的数据对象。"

在提示中，替换以下内容：

- `PROJECT_ID`： Google Cloud 项目 ID
- `REGION`：集合所在的区域（例如 `us-central1`）
- `COLLECTION_ID`：智能体检索集合的 ID
- `DATA_OBJECT_ID`：集合中数据对象的 ID
- `QUERY_TEXT`：查询的自然语言文本

## 配额和限制

智能体检索 MCP 服务器没有自己的配额。对 MCP 服务器的调用次数没有限制。您仍需遵守 Agent Retrieval API 强制执行的配额，MCP 服务器工具会代表您调用该 API。如需了解详情，请参阅[智能体检索配额](quotas.md)。

## 后续步骤

- 请参阅[智能体检索 MCP 参考文档](reference/mcp.md)。
- 了解如何[创建集合](collections/collections.md#creating_a_collection)。
- 了解如何[搜索数据对象](query-search/search.md)。
- 了解如何[对搜索结果重新排名](query-search/reranking.md)。
- 详细了解 [Google Cloud MCP 服务器](https://docs.cloud.google.com/mcp/overview?hl=zh-cn)。
