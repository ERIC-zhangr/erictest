AgentKit 网关为 Agent 访问外部工具和模型服务提供统一入口，承载认证、路由、协议转换和访问治理等能力。本文帮助您根据待接入的资源选择适合的专属网关类型。

## 步骤一：根据业务场景选择网关类型

**专属网关**根据实际挂载的资源类型不同，分为 **MCP 网关**、**模型网关**和**智能体运行时网关**。

|**网关类型** |**可关联资源** |适应任务 |
|---|---|---|
|MCP 网关 |* MCP 服务<br><br>* MCP 工具集 |将后端服务、已有 API 或 MCP Server 提供给 Agent，让 Agent 发现并调用外部工具。 |
|模型网关 |* 模型服务 |统一管理模型供应商、模型 ID、供应商 API Key 和 Proxy API Key。 |
|智能体运行时网关 |* 智能体运行时 |接入智能体运行时资源。 |

> **注意**

> 每个网关实例仅支持关联对应类型的资源。例如，MCP 网关只能关联 MCP 资源，模型网关只能关联模型服务。应根据待挂载的资源选择类型，而不是仅根据调用方是否为 Agent 判断。

## 步骤二：选型完成后的接入资源

|**已选类型** |专属网关后续操作 |**共享网关后续操作** |
|---|---|---|
|MCP 网关 |1. [创建专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)<br><br>2. [创建 MCP 服务](https://docs.volcengine.com/docs/agentkit/mcp-services)<br><br>3. [创建 MCP 工具集](https://docs.volcengine.com/docs/agentkit/mcp-toolset)<br><br>4. [在 Agent 中集成 MCP 服务](https://docs.volcengine.com/docs/agentkit/integrating-mcp-service-in-agent) |1. [创建 MCP 服务](https://docs.volcengine.com/docs/agentkit/mcp-services)<br><br>2. [创建 MCP 工具集](https://docs.volcengine.com/docs/agentkit/mcp-toolset)<br><br>3. [在 Agent 中集成 MCP 服务](https://docs.volcengine.com/docs/agentkit/integrating-mcp-service-in-agent) |
|模型网关 |1. [创建专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)<br><br>2. [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)<br><br>3. [在 Agent 中集成模型信息](https://docs.volcengine.com/docs/agentkit/integrating-model-information-in-agents) |不支持共享网关模式 |
|智能体运行时网关 |1. [创建专属网关实例](https://docs.volcengine.com/docs/agentkit/creating-gateway-instances)<br><br>2. [创建运行时](https://docs.volcengine.com/docs/agentkit/creating-agent-runtimes-in-console)<br><br>3. [调用 Agent](https://docs.volcengine.com/docs/agentkit/sample-calls-for-text-prompts) |1. [创建运行时](https://docs.volcengine.com/docs/agentkit/creating-agent-runtimes-in-console)<br><br>2. [调用 Agent](https://docs.volcengine.com/docs/agentkit/sample-calls-for-text-prompts) |
