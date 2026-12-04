---
title: "代理概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents?hl=zh-cn
---

构建、部署和管理 AI 智能体，这些智能体能够运用推理和工具来执行复杂的企业任务，例如自动执行工作流、跨多个系统发现信息以及生成内容。Gemini Enterprise Agent Platform 为整个智能体生命周期提供端到端环境，包括低代码和代码优先开发者工具、托管式运行时，以及用于安全、治理和可观测性的集成式服务。

[前往 Agent Platform](https://console.cloud.google.com/agent-platform/overview?hl=zh-cn)
[构建代理](build/runtime/quickstart.md)

## 选择开发路径

您可以根据自己的技术要求和专业知识，通过以下主要途径构建代理：

- **[Agent Studio](agent-studio.md)（低代码）：**一个协作式可视化工作空间，让您无需编写代码，即可轻松探索模型、设计提示词并构建智能体。非常适合用于快速原型设计，以及构建以业务为中心的智能体。
- **[Agent Platform 上的 Managed Agents API](build/managed-agents.md)（托管代码）：**一种配置驱动型、以 REST 为优先的 API，用于在全代管式沙盒环境中构建可执行各种操作的自主智能体。使用 **Agents API** 创建和管理包含装载来源（例如技能和制品）的智能体配置与沙盒环境，并通过 **Interactions API** 在运行时直接与已部署的智能体互动。
- **[智能体开发套件 (ADK)](build/runtime/quickstart-adk.md)（自定义代码）：**
  一个功能强大的框架，可助力开发者构建复杂的多智能体编排，并实现对逻辑、工具和环境模拟的精细化控制。

## 平台架构

Agent Platform 提供了一套集成的工具和服务，可支持端到端智能体生命周期，涵盖以下四大关键支柱：

- **[构建](build.md)**：使用低代码 Studio 或代码优先 ADK 创建智能体。在 Model Garden 中访问 200 多个基础模型。
- **[扩缩](scale.md)**：将智能体部署到全代管式运行时，该运行时集成了会话管理和长期 Agent Platform Memory Bank。
- **[治理](govern.md)**：通过唯一身份保障智能体安全，在 Registry 中集中管理工具访问权限，并使用 Agent Gateway 强制执行政策。
- **[优化](optimize/evaluation/agent-evaluation.md)**：通过生成式 AI 评估提高质量，并通过 Cloud Observability 和 Topology 获得深入的可观测性。

### 构建

“构建”支柱提供基础模型和工具连接性（包括 Model Garden、ADK 和 MCP）。关键组成部分包括：

- **[Agent Studio](agent-studio.md)：**提供低代码开发环境，用于创建智能体。
- **[Agent Garden](build/agent-garden.md)：**提供预构建智能体示例库，可加快针对常见 AI 模式和应用场景的智能体开发。
- **[CodeMender](agents/codemender.md)**：提供自主 AI 代码安全智能体，可发现、验证代码库中的漏洞并生成补丁。
- **[Gemini Deep Research Agent](agents/use-deep-research.md)：**提供自主研究智能体，可规划、执行和整合多步骤研究报告。
- **[ADK](build/adk.md)：**用于以代码优先的方式开发复杂的智能体和编排逻辑。
- **[Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)：**是一个包含 200 多个基础模型的模型库，这些模型来自 Google、合作伙伴和开源社区，可供您探索和实验。

### 扩缩

“扩缩”支柱提供代管式运行时、无服务器效率和长期记忆，用于部署和运行智能体。关键组成部分包括：

#### Agent Runtime

[Gemini Enterprise Agent Platform 上的 Agent Runtime](build/runtime.md) 是一个全代管式运行时环境 (Agent Runtime)，用于托管、部署和伸缩使用 ADK 或其他工具构建的智能体。

#### 会话

[Agent Platform 会话](scale/sessions.md)用于维护用户与智能体在单次对话过程中的互动记录。会话为正在进行的互动提供上下文，并且是生成长期记忆的来源。

#### Agent Platform 记忆库

[记忆库](scale/memory-bank.md)通过在多个会话中提取、存储和检索用户的个性化信息，为智能体提供长期记忆，从而实现个性化和跨会话连续性。

### 治理

“治理”支柱提供了一套全面的工具，用于管理 Agent Identity (IAM)、Agent Gateway 和 Model Armor。关键组成部分包括：

#### AI 应用

[App Hub](https://docs.cloud.google.com/app-hub/docs/overview?hl=zh-cn) 应用会对提供业务功能的服务和工作负载进行逻辑分组。AI 应用通过函数调用、主动规划和精心编排的智能体网格等专用功能，进一步扩展了这一概念。部署后，代理会自动映射到这些应用。

#### Agent Registry

智能体部署到 Agent Platform 后，会自动注册到 [Agent Registry](govern/agent-registry.md)。在部署期间，您可以将智能体关联到现有 AI 应用，也可以自动创建新应用。

该注册表提供了一个可查询的集中式存储区，用于存储您自己的、Google 的和第三方的所有智能体和 MCP 服务器。它会捕获关键元数据，包括版本、框架（如 ADK）以及 MCP 工具名称和注解等功能。

查询注册表中的端点，并使用[代理身份](scale/runtime/agent-identity.md)为用户委托的身份验证配置托管式 OAuth 2.0 连接。底层的 [Agent Identity 身份验证管理器](govern/agent-identity-overview.md#agent-auth-manager)会处理复杂的 OAuth 和刷新令牌管理，让智能体能够代表用户安全地调用工具，而无需开发者管理敏感凭证。

#### Agent Identity

部署智能体时，必须为智能体配置[智能体身份](scale/runtime/agent-identity.md)，这是一种采用 SPIFFE 格式的唯一 ID，可作为共享服务账号的精细替代方案。IAM 直接支持该功能，管理员可以直接向代理分配特定权限（例如对 Cloud Storage 存储桶或 BigQuery 数据集的权限）。此身份还可与 [Agent Identity 身份验证管理器](govern/agent-identity-overview.md#agent-auth-manager)搭配使用，用于用户委托的工具访问，从而提供清晰的审计跟踪记录。Agent Gateway 会使用此身份在所有智能体交互中强制执行精细访问权限控制。

#### Agent Gateway

智能体流量由 [Agent Gateway](govern/gateways/agent-gateway-overview.md) 管理，这是一个全代管式网络组件，用于管理来自智能体的所有流量。它充当运行时强制执行点，拦截对工具或其他智能体的调用，以强制执行访问权限控制政策，并支持 Model Armor 检查工具调用和响应。请参阅 [Agent Gateway ISV 生态系统](govern/gateways/agw-partners.md)。

#### App Design Center

[App Design Center](https://docs.cloud.google.com/application-design-center/docs/overview?hl=zh-cn) 可帮助您为 AI 应用设计和预配安全的基础设施模板。它可确保在您的环境中正确实例化依赖服务，例如 Agent Gateway、Model Armor 安全政策和 IAM 配置。App Design Center 可简化从代理部署之日起强制执行治理政策的过程。您可以复制和自定义以下 Google 提供的模板：

- [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform?hl=zh-cn)。
- [具有治理功能的 Agent Platform](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance?hl=zh-cn)。

### 优化

“优化”支柱提供取证可观测性和评估工具，可提高代理性能和质量。关键组成部分包括：

#### Cloud Observability

默认情况下，当您使用 ADK 进行部署时，[Cloud Observability 套件](optimize/observability/overview.md)（Cloud Trace、Cloud Logging、Cloud Monitoring 和 Topology）会从智能体收集信息，从而让您深入了解智能体的性能和行为。它使用 OpenTelemetry 协议从 Agent Platform、Agent Gateway 和 Model Armor 收集跟踪记录（执行路径）、日志（事件和错误）以及指标（延迟时间、词元用量）。通过这些统一的遥测数据，您可以调试故障、监控费用、跟踪代理推理的完整路径，以及查看应用拓扑。

#### 评估

[Gen AI Evaluation Service](optimize/evaluation/agent-evaluation.md) 可让您使用 AutoSxS 对智能体质量进行在线评估。

## 常见使用场景

智能体可应用于各种企业场景：

- **客户支持：**将智能体与知识库和工单系统集成，自动回复常见询问并解决工单。
- **信息发现：**让用户能够使用自然语言在分散的内部系统（如云端硬盘、Jira 和 Slack）中搜索，以找到专家或项目状态。
- **经营活动：**自动执行重复性任务，例如安排会议、准备每日简报或处理费用报告。
- **销售和营销：**利用实时企业数据，起草个性化外展内容、总结广告系列效果或研究潜在客户。
- **软件开发：**协助开发者调试代码、浏览复杂的代码库或排查基础设施问题。

## 管理员界面

Agent Platform 是平台和安全管理员管理整个智能体生命周期的中央控制台。Gemini Enterprise 管理员在 Gemini Enterprise 实例中管理和添加代理。它与 Agent Registry 和 Agent Gateway 集成。
Google Workspace 管理控制台负责管理 Gemini Enterprise 代理与 Google Workspace 服务和数据之间的互动。

### Agent Platform

- **[Agent Registry](govern/agent-registry.md)**：查看、管理、版本控制、注册和监控智能体。
- **[Agent Gateway Management](govern/gateways/set-up-agent-gateway.md)**：配置、管理和监控 Agent Gateway 实例。
- **[政策强制执行](govern/policies/overview.md)**：定义并应用 IAM 和 Model Armor 政策。
- **[可观测性](optimize/observability/overview.md)**：监控智能体指标、跟踪记录和日志，并直观呈现智能体依赖项和交互。
- **[身份](govern/policies/configure-iam-policies.md)**：管理代理服务账号和权限。
- **[安全](security-findings.md)**：与 Security Command Center 集成，以进行威胁检测。
- **[审计日志](security-findings.md#iam-audit)**：跟踪代理活动。
- 在 Agent Platform 中**[构建](build.md)**、**[扩缩](scale.md)**和**[优化](optimize/evaluation/agent-evaluation.md)**工作流。

### Gemini Enterprise Admin

- 管理 Gemini Enterprise 许可和用户。
- 管理 Gemini Enterprise 实例和数据连接器。
- 关联到 [Agent Gateway](govern/gateways/set-up-agent-gateway.md)，为 Gemini Enterprise 实例设置路由。
- 从 Agent Registry 和 Tool Registry 向 Gemini Enterprise 实例添加智能体和工具（也支持 BYO-MCP 和 A2A 智能体的现有路径）。
- 管理 Gemini Enterprise 用户的智能体权限。
- 使用 Google Cloud 工具为 Gemini Enterprise 智能体启用可观测性（日志、指标、跟踪记录）。
- 直接连接到 Agent Platform，以便执行政策并获得更多可观测性。

### Google Workspace 管理控制台

- 为 Google Workspace 用户启用或停用 Gemini Enterprise 服务。
- 管理 Google Workspace 用户访问 Gemini Enterprise 智能体的权限。
- 强制执行 Google Workspace 网域政策，以控制智能体对数据的访问。
- Google Workspace 审计日志记录，用于记录代理互动。
- 引导管理员前往 Agent Platform 进行 [Agent Gateway 配置](govern/gateways/set-up-agent-gateway.md)。
- 关联到 Agent Platform，实现[全面的 Agent Governance](govern.md)。

## 后续步骤

        概览

### [构建概览](build.md)

了解如何在 Google Agent Platform 中构建代理。

        概览

### [智能体开发套件](build/adk.md)

使用智能体开发套件 (ADK) 创建、部署和编排智能体架构，覆盖从简单任务到复杂工作流的全场景。

        指南

### [部署代理](scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        Codelab

### [Codelab：保护跨云智能体 AI 应用](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic?hl=zh-cn)

如需了解如何保护智能体应用，请参阅“保护跨云智能体 AI 应用”Codelab。

        概览

### [政策概览](govern/policies/overview.md)

简要了解 Google Agent Platform 中的政策。

        指南

### [评估智能体](optimize/evaluation/evaluate-agents.md)

创建和部署基本智能体，并使用 Gen AI Evaluation Service 评估该智能体

        资源

### [Gemini Enterprise Agent Ready](https://g.dev/cloud/gear-docs-ai-ml)

在 Google 专家的实操培训和指导下，您可以从使用 Gemini 进行原型设计，跨越到部署安全的企业级智能体。
