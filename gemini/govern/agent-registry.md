---
title: "Agent Registry"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry?hl=zh-cn
---

Agent Registry 是 Gemini Enterprise Agent Platform 中 AI 生态系统的治理、发现和搜索中心。它提供了一个统一的目录，可让您在整个组织中安全地存储、发现和管理 Model Context Protocol (MCP) 服务器、工具、独立 skill（预览版）和 AI 智能体。

随着 AI 工作负载的扩展，在 Agent Registry 中整合这些智能体、MCP 服务器、技能和端点有助于您解决 AI 部署中的常见挑战，例如工具访问分散、数据孤立和实现冗余，同时保持安全性和访问权限控制。

## 详细了解 Agent Registry

探索 Agent Registry 文档，了解如何集成和治理 AI 智能体组件。

### 探索并开始使用

- **[Agent Registry 概览](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn)**：了解该注册表的核心概念、架构和优势。
- **[设置 Agent Registry](https://docs.cloud.google.com/agent-registry/setup?hl=zh-cn)**：为您的项目启用所需的 API 并配置 IAM 角色。

### 注册智能体组件

- **[注册智能体](https://docs.cloud.google.com/agent-registry/register-agents?hl=zh-cn)**：从支持的运行时自动注册智能体，或针对自定义部署手动注册智能体。
- **[部署和注册跨云代理](../agents/governance/agent-gateway-cross-cloud/deploy-agents.md)（有限预览）**：使用[适用于跨云的 Agent Gateway](../agents/governance/agent-gateway-cross-cloud/overview.md)，自动注册在 Google Cloud 外部的 Kubernetes 集群上运行的代理工作负载和 MCP 服务器。
- **[注册 MCP 服务器](https://docs.cloud.google.com/agent-registry/register-mcp-servers?hl=zh-cn)**：让编排器能够发现远程 MCP 服务器和工具。
- **[注册端点](https://docs.cloud.google.com/agent-registry/register-endpoints?hl=zh-cn)**：定义目标位置，以集中管理代理可以连接到的外部 API 和服务。
- **[注册技能](https://docs.cloud.google.com/agent-registry/register-skills?hl=zh-cn)（预览版）**：在组织的 AI 智能体中集中管理、版本控制和共享可执行功能。

### 搜索和验证

- **[搜索代理、工具和技能](https://docs.cloud.google.com/agent-registry/search-agents-and-tools?hl=zh-cn)**：执行关键字、前缀和语义搜索，在整个组织中查找特定功能。
- **[对工具和资源进行身份验证](https://docs.cloud.google.com/agent-registry/authenticate-toolsets?hl=zh-cn)**：使用身份验证管理器和绑定，安全地对智能体进行身份验证，使其能够访问发现的工具。

### 组合和编排智能体

- **[解析端点并构建编排智能体](https://docs.cloud.google.com/agent-registry/resolve-endpoints-and-build-orchestrators?hl=zh-cn)**：使用智能体开发套件 (ADK) 动态解析端点并构建编排智能体。
- **[注册自定义 ADK 智能体](https://docs.cloud.google.com/agent-registry/register-custom-adk-agents?hl=zh-cn)**：在 Agent Registry 中公开和注册自定义 ADK 智能体。
- **[在 Agent Studio 中使用已注册的 A2A 智能体](../agent-studio/design-agents.md)**：直接在 Agent Studio 中选择已注册的 Agent2Agent (A2A) 智能体，以设计多智能体应用。

### 使用 Terraform 以声明方式治理注册表资源

- **[注册跨项目和自定义代理](https://docs.cloud.google.com/agent-registry/manual-registration?hl=zh-cn#cross-project)**：跨中央项目和工作负载项目预配 `google_agent_registry_service` 资源。
- **[管理工具和身份验证提供方绑定](https://docs.cloud.google.com/agent-registry/manage-bindings?hl=zh-cn#create)**：使用 `google_agent_registry_binding` 将源智能体连接到下游 MCP 服务器、端点和身份验证提供方。
- **[配置 IAM 出站流量政策](policies/configure-iam-policies.md)**：使用 `google_iap_agent_registry_*` IAM 资源向注册的智能体、MCP 服务器和端点授予 `roles/iap.egressor` 访问权限。
