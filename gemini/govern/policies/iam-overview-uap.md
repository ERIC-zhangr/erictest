---
title: "IAM Unified Access Policies 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap?hl=zh-cn
---

您可以创建 Identity and Access Management (IAM) Unified Access Policies (UAP)，以帮助安全地管理*智能体主体*与*目标资源*（例如目标智能体、MCP 服务器和端点）之间的通信。您可以将这些政策绑定到包含 Agent Gateway 实例的项目，也可以直接绑定到各个 Agent Gateway 实例。

Agent Gateway 使用 Identity-Aware Proxy (IAP) 来评估和强制执行 UAP。

IAP 还与情境感知访问权限集成，以[提供端到端代理身份验证和授权](../../index.md#end-to-end-security)。

您可以将 UAP 绑定到以下资源类型：

- **项目**：将政策绑定到项目后，项目中的所有 Agent Gateway 实例都会强制执行该政策。
- **Agent Gateway**：如果您将政策直接绑定到 Agent Gateway 实例，则只有该网关实例会强制执行该政策。

如需为 Agent Gateway 设置 UAP，请参阅[配置 IAM UAP](configure-iam-policies-uap.md)。

您还可以为主体身份创建 Principal Access Boundary (PAB)。Agent Gateway 可以使用 IAP 强制执行 Principal Access Boundary Policy。

## 启用 Agent Gateway

如需使用智能体通信政策，您必须[设置 Agent Gateway](../gateways/set-up-agent-gateway.md)。

我们建议您在预演环境中以试运行模式（`iamEnforcementMode: "DRY_RUN"`，或Google Cloud 控制台中的**仅审核**）配置 Agent Gateway，以验证您的政策是否按预期运行。

> **重要提示：**在试运行模式下，IAP 会将不允许的智能体通信记录到 Cloud Audit Logs（`protoPayload.metadata.dryRun=true` 和 `protoPayload.authorizationInfo.granted=false`）中，但不会阻止这些通信。如需查询各项控制措施的试运行违规问题，请参阅[审核各项控制措施的试运行政策违规问题](dry-run-report.md)。

当您确信政策正常运行后，可以在Google Cloud 控制台中选择**强制执行政策**（这会在创建网关时写入 `iamEnforcementMode: "ENFORCED"`，或在更新现有网关时移除 `iamEnforcementMode`），或在授权扩展元数据中移除 `iamEnforcementMode`，从而启用主动强制执行。在主动实施模式下，违反政策的智能体通信会被禁止，并且与资源的通信会被阻止。

## Unified Access Policies 概览

UAP 控制一个或多个智能体主体能否访问一个或多个目标资源。UAP 通过在单个政策中支持多个*规则*来扩展 IAM 政策模型。与 IAM 允许政策和拒绝政策不同，UAP 中的每条规则都可以同时具有允许效果和拒绝效果。详细了解 [IAM 政策类型](https://docs.cloud.google.com/iam/docs/policy-types?hl=zh-cn)。

这些规则指定了应向用户授予或拒绝的权限。例如，如需控制出站流量，您可以向 UAP 规则添加 `iap.googleapis.com/resources.egressViaIAP` 权限。

> **注意：**UAP 功能目前处于[预览版](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)阶段。不过，仅包含 `iap.googleapis.com/resources.egressViaIAP` 权限的 UAP 已正式发布。

规则还包含以通用表达式语言 (CEL) 表示的*条件*。条件是控制对网关后资源的访问权限的主要机制。通过 Agent Gateway 和 IAP 强制执行 UAP，可以严格控制在整个企业中部署的智能体的行为。您可以在单个政策中表示实际的精细代理治理用例。

典型的政策至少包含两条不同的规则：

- **允许规则：**允许规则具有[允许效果](../../index.md#rule-effect)，可让智能体主体访问特定的安全操作，例如对工具执行读取操作以提取跟踪数据或查看注册表条目。
- **拒绝规则：**拒绝规则具有[拒绝效果](../../index.md#rule-effect)，可禁止智能体执行不必要的操作，例如对关键资源执行未经命令的删除或更新操作。

例如，假设有一个自动化客户服务代理，需要与具有客户数据库特权访问权限的内部工具进行交互。管理员使用 IAP 配置 Agent Gateway，以强制执行 IAM UAP。管理员可以为 UAP 配置一条允许规则，授权智能体主体读取支持服务工单，并配置一条拒绝规则，禁止智能体主体删除或更新数据库记录。

通过使用同时包含允许和拒绝规则的 UAP，组织可以直接在底层云基础设施上部署单一企业合规政策，以限制智能体行为。

## 最佳做法

配置代理出站流量政策时，请遵循以下最佳实践：

- **使用试运行模式：**首先在试运行模式下部署新政策或修改后的政策，以确保政策按预期运行，而不会阻止活跃的代理流量。
- **遵循最小权限原则：**仅授予必要的权限。在 CEL 条件中使用特定工具名称或路径，而不是通配符。
- **使用拒绝规则作为保护措施：**使用明确的拒绝规则来实施关键保护措施，例如在生产端点上屏蔽破坏性工具。使用拒绝规则作为护栏非常有效，因为拒绝规则会覆盖允许规则。
- **定期执行审核：**定期查看 Cloud Audit Logs 日志和政策配置，以验证它们是否符合贵组织的安全政策。

## Unified Access Policies 组件

UAP 包含一条或多条规则。规则包含以下组成部分：

### 智能体主体

在 IAM UAP 中，您可以定义一个或多个智能体主体。智能体主体是您向其授予访问权限的成员。您可以通过代理身份（即发起与资源通信的代理的身份）来指定代理。如需详细了解不同类型的代理如何接收身份，请参阅[代理身份](../../scale/runtime/agent-identity.md)。代理身份由[主账号标识符](https://docs.cloud.google.com/iam/docs/principal-identifiers?hl=zh-cn)表示，其中包含代理的 SPIFFE 格式身份（例如 `principal://agents.global.org-...`）。

> **重要提示：**URN 格式的代理标识符（例如 `urn:agent:...`）仅用于资产清单和目录查找，不用于 IAM 政策绑定。

您可以指定一个由各个代理身份组成的数组，也可以指定一个由主账号集组成的数组。

内置智能体身份会在 Google Cloud 服务（例如 Agent Runtime [推理引擎]、Gemini Enterprise [Discovery Engine]）以及配置了智能体身份的 Cloud Run 服务中预配。这些智能体主体的格式为 `principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER`，其中标识符表示智能体在其托管服务上的资源路径。您还可以使用工作负载身份联合主账号标识符指定代理。

### 规则效果

规则效果定义了规则是允许还是禁止智能体主体访问资源。

### 目标资源

IAM UAP 用于管理智能体主体对目标资源的访问权限。目标资源是智能体主体尝试访问的资源。目标资源在规则[条件](../../index.md#conditions)中指定。目标资源可以是[已注册资源](../../index.md#registered-resources)，也可以是[未注册资源](../../index.md#unregistered-resources)。

#### 已注册的资源

已注册资源是指在 Agent Registry 注册表中注册的资源。

注册的资源包括：

- 注册表：项目中的整个代理注册表。
- MCP 服务器：在智能体注册表中注册的 MCP 服务器。
- 智能体：在智能体注册表中注册的智能体。各个代理可以按其代理身份单独指定。一组代理可以通过主账号集标识符指定。
- 端点：在代理注册表中注册的端点。

您可以在 Agent Registry 中注册单个服务。如果您对代理注册表进行区域化，并且您的规则管理对已注册资源的访问权限，则您的 UAP 仅适用于注册表所在区域中的资源。

#### 未注册的资源

未注册资源是指未在代理注册表中注册的资源。如需在 UAP 规则中授予或拒绝访问未注册资源的权限，您必须在规则[条件](../../index.md#conditions)中使用包含[未注册的主机和路径属性](cel-attributes-uap.md#unregistered-destination)的通用表达式语言 (CEL) 表达式来指定未注册资源。

### 条件

在 UAP 规则中，您可以在 `conditions` 块中使用通用表达式语言 (CEL) 表达式来定义**目标资源范围**和**精细访问权限条件**：

- **目标资源范围**：标识规则控制*哪些*目标资源。在 JSON 格式的政策文件中，您可以指定目标属性，例如 `destination.agent_registry.mcp_server.name` 或 `destination.unregistered.host`。在 Google Cloud 控制台中，在**目标资源**下选择目标会自动将这些资源条件添加到规则的条件表达式中。
- **访问条件**：使用布尔表达式确定规则效果的适用*时间*和*限制条件*。例如，您可以使用 [UAP CEL 属性](../../index.md#cel-attributes)，根据工具名称、只读状态、HTTP 方法或路径前缀来限制访问。仅当整个 CEL 表达式的求值结果为 `true` 时，规则效果（允许或拒绝）才会生效。

在 gcloud CLI 和 REST API 中，您可以在规则定义的 `conditions` 字段中指定这些 CEL 表达式。

在 Google Cloud 控制台中，您可以使用**条件构建器**配置标准规则，也可以直接在**条件编辑器**中编写自定义 CEL 表达式。

### 权限

在采用 IAM UAP 的 IAP V2 中，`iap.googleapis.com/resources.egressViaIAP` 权限始终在目标资源上授予。在 gcloud CLI 和 REST API 中，您可以在政策文件的 `operation.permissions` 字段中指定权限。

## 政策创建选项

在 Google Cloud 控制台的**政策**页面中，您可以创建 IAM UAP。我们建议您仅创建 [UAP（IAM v3 政策）](https://docs.cloud.google.com/iam/docs/policy-types?hl=zh-cn)。

在 gcloud CLI 和 REST API 中，您都可以通过先创建 JSON 格式的文件来配置 IAM UAP。我们建议您仅创建 UAP。

## 端到端身份验证和授权

IAP 和情境感知访问权限使用以下协议提供默认的端到端代理身份验证和授权：

- 双向 TLS (mTLS)
- Demonstrating Proof of Possession (DPoP)

代理身份会预配 X.509 证书和证书绑定令牌。IAP 会强制要求代理身份使用双向 TLS (mTLS) 向 Agent Gateway 进行身份验证。当网关允许智能体出站并访问 Google Cloud API、MCP 服务器、其他智能体和端点时，智能体会尝试在 mTLS 边界之外进行访问。为了帮助保护通信，情境感知访问权限会强制执行由 Google 管理的情境感知访问权限政策。该政策要求 DPoP 验证绑定到代理身份的证书绑定令牌。如需详细了解情境感知访问权限如何使用 mTLS 和 DPoP，请参阅[情境感知访问权限代理安全性](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security?hl=zh-cn)。

## Unified Access Policies CEL 属性

在 UAP 中，您可以使用条件表达式定义条件。表达式可以包含多个子表达式。您在每个关系子条件中使用的目标资源类型决定了您可以使用的属性。

例如，在以下条件中，在子表达式 `destination.unregistered.path.startsWith('/v1/statements')` 中，资源类型是未注册的目标，属性是 `destination.unregistered.path`，`startsWith()` 是 CEL 函数。

```
destination.unregistered.host == 'finance.example.com' &&
destination.unregistered.path.startsWith('/v1/statements')
```

下表中所述的属性适用于每种资源类型：

| 目标资源类型 | 属性 | 详细信息 |
| --- | --- | --- |
| ### Agent Registry | `destination.is_registered` | \| 值类型 \| 布尔值 \| \| --- \| --- \| \| 支持的值 \| `true`，`false` \| \| 支持的操作 \| `==`，`!=` \| |
| 值类型 | 布尔值 |  |
| 支持的值 | `true`，`false` |  |
| 支持的操作 | `==`，`!=` |  |
| `destination.agent_registry.resource_type` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| `'AGENT'`、`'ENDPOINT'`、`'MCP_SERVER'`、`'SKILL'` \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | `'AGENT'`、`'ENDPOINT'`、`'MCP_SERVER'`、`'SKILL'` |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.location` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| Google Cloud 位置 ID（例如 `'global'`、`'us-central1'`） \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | Google Cloud 位置 ID（例如 `'global'`、`'us-central1'`） |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.project_id` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| Google Cloud 项目 ID \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | Google Cloud 项目 ID |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| ### 智能体 | `destination.agent_registry.agent.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 智能体资源名称 (`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`) \| \| 支持的操作 \| `==`、`!=`、`in` \| |
| 值类型 | 字符串 |  |
| 支持的值 | 智能体资源名称 (`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`) |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| ### MCP 服务器 | `destination.agent_registry.mcp_server.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| MCP 服务器资源名称 (`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`) \| \| 支持的操作 \| `==`、`!=`、`in` \| |
| 值类型 | 字符串 |  |
| 支持的值 | MCP 服务器资源名称 (`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`) |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.mcp_server.method` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| MCP 方法名称（例如 `'tools'`、`'prompts'`、`'resources'`） \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | MCP 方法名称（例如 `'tools'`、`'prompts'`、`'resources'`） |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.mcp_server.tool.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 工具名称（例如 `'search_code'`、`'execute'`） \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | 工具名称（例如 `'search_code'`、`'execute'`） |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.mcp_server.tool.annotations.read_only_hint` | \| 值类型 \| 布尔值 \| \| --- \| --- \| \| 支持的值 \| `true`，`false` \| \| 支持的操作 \| `==`，`!=` \| |  |
| 值类型 | 布尔值 |  |
| 支持的值 | `true`，`false` |  |
| 支持的操作 | `==`，`!=` |  |
| `destination.agent_registry.mcp_server.tool.annotations.destructive_hint` | \| 值类型 \| 布尔值 \| \| --- \| --- \| \| 支持的值 \| `true`，`false` \| \| 支持的操作 \| `==`，`!=` \| |  |
| 值类型 | 布尔值 |  |
| 支持的值 | `true`，`false` |  |
| 支持的操作 | `==`，`!=` |  |
| `destination.agent_registry.mcp_server.tool.annotations.idempotent_hint` | \| 值类型 \| 布尔值 \| \| --- \| --- \| \| 支持的值 \| `true`，`false` \| \| 支持的操作 \| `==`，`!=` \| |  |
| 值类型 | 布尔值 |  |
| 支持的值 | `true`，`false` |  |
| 支持的操作 | `==`，`!=` |  |
| `destination.agent_registry.mcp_server.tool.annotations.open_world_hint` | \| 值类型 \| 布尔值 \| \| --- \| --- \| \| 支持的值 \| `true`，`false` \| \| 支持的操作 \| `==`，`!=` \| |  |
| 值类型 | 布尔值 |  |
| 支持的值 | `true`，`false` |  |
| 支持的操作 | `==`，`!=` |  |
| `destination.agent_registry.mcp_server.prompt.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 提示名称 \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | 提示名称 |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| `destination.agent_registry.mcp_server.resource.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 资源名称 \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | 资源名称 |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| ### 端点 | `destination.agent_registry.endpoint.name` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 端点资源名称 (`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`) \| \| 支持的操作 \| `==`、`!=`、`in` \| |
| 值类型 | 字符串 |  |
| 支持的值 | 端点资源名称 (`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`) |  |
| 支持的操作 | `==`、`!=`、`in` |  |
| ### 未注册的目标位置 | `destination.unregistered.host` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 主机名（例如 `'google.com'`、`'example.com'`） \| \| 支持的操作 \| `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` \| |
| 值类型 | 字符串 |  |
| 支持的值 | 主机名（例如 `'google.com'`、`'example.com'`） |  |
| 支持的操作 | `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` |  |
| `destination.unregistered.path` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| 请求路径（例如 `'/admin'`、`'/api/v1'`） \| \| 支持的操作 \| `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | 请求路径（例如 `'/admin'`、`'/api/v1'`） |  |
| 支持的操作 | `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` |  |
| `destination.unregistered.method` | \| 值类型 \| 字符串 \| \| --- \| --- \| \| 支持的值 \| HTTP 方法（例如 `'get'`、`'post'`、`'put'`、`'delete'`） \| \| 支持的操作 \| `==`、`!=`、`in` \| |  |
| 值类型 | 字符串 |  |
| 支持的值 | HTTP 方法（例如 `'get'`、`'post'`、`'put'`、`'delete'`） |  |
| 支持的操作 | `==`、`!=`、`in` |  |

> **注意：**`startsWith()`、`endsWith()` 和 `contains()` 函数（或 `STARTS_WITH`、`ENDS_WITH` 和 `CONTAINS`）仅支持 `destination.unregistered.host` 和 `destination.unregistered.path` 属性。其他属性不支持这些字符串函数。

## 后续步骤

- [UAP 的 CEL 属性](cel-attributes-uap.md)
- [创建 IAM UAP](configure-iam-policies-uap.md)
- [管理 IAM UAP](manage-iam-policies-uap.md)
- [审核各项控制措施的试运行政策违规行为](dry-run-report.md)
- [排查 IAM UAP 问题](../../troubleshooting/troubleshoot-iam-policies-uap.md)
- [Codelab：保护跨云智能体 AI 应用](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic?hl=zh-cn)
- [Agent Gateway 概览](../gateways/agent-gateway-overview.md)
- [针对生成式 AI 的安全控制措施](../../models/security-controls.md)
