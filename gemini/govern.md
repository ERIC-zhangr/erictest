---
title: "管理智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern?hl=zh-cn
---

Gemini Enterprise Agent Platform 为整个智能体开发生命周期提供全套功能，可帮助智能体开发者和企业构建、扩缩、治理和优化其智能体应用。

治理提供了一个框架，用于大规模发现、保护和审核 AI 智能体及其底层基础设施，无论是在 Google Cloud 中，还是在 Google Cloud 之外的 Kubernetes 集群中，都可以使用[适用于跨云的 Agent Gateway](agents/governance/agent-gateway-cross-cloud/overview.md)（有限预览版）进行管理。随着组织部署复杂的 Agentic Workflows，Govern 套件功能可作为管理员和安全团队的集中式指挥中心，用于维护监督。

[![Agent Platform 治理生态系统。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png?hl=zh-cn)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png?hl=zh-cn)
智能体平台治理生态系统（点击可放大）。

## 核心治理组件

以下 Agent Platform 组件协同工作，提供统一的 Agent Governance 架构：

- **[代理身份](govern/agent-identity-overview.md)（谁发出了请求？）**：为每个智能体分配一个唯一的安全 ID（SPIFFE ID）。此身份充当智能体的数字签名，用于身份验证、访问权限控制和审核。

  默认情况下，代理身份通过情境感知访问权限进行保护，该访问权限使用 [mTLS](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security?hl=zh-cn#mtls) 和 [DPoP](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security?hl=zh-cn#dpop) 强制执行端到端加密身份验证。
- **[Agent Registry](govern/agent-registry.md)（哪些目标平台已获批准？）**：充当组织中所有已获批准的智能体、工具、Model Context Protocol (MCP) 服务器和端点（例如基本 Google Cloud API）的中央目录。Agent Gateway 会使用此目录检查权限，然后再允许连接。
- **[政策](govern/policies/overview-uap.md)（允许执行哪些操作？）：**让您能够实施丰富的智能体安全和治理政策，以控制哪些智能体可以访问特定资源，以及允许哪些内容通过：

  在内部，所有这些政策类型都是通过使用[授权政策](govern/gateways/delegate-authorization.md)或通过 Service Extensions 管理的[扩展程序绑定](govern/gateways/extension-bindings-overview.md)来强制执行的。

  > 即将支持令牌管理政策和扩展程序绑定。功能和时间安排可能会发生变化。如需申请抢先体验，请[在此处注册以获得抢先预览权限](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。

  - **[IAM Unified Access Policies](govern/policies/iam-overview-uap.md)**：将智能体的身份与 Agent Registry 中已获批准的工具和端点相关联的访问规则。默认情况下，除非有明确的 IAM 政策授予访问权限，否则所有连接都会被屏蔽。
  - **[Model Armor](govern/configure-model-armor.md)**：附加到网关的内容安全过滤条件。Model Armor 会实时扫描用户提示词和工具回答，以阻止提示词注入攻击、敏感数据泄露和有害内容。
  - **[语义治理政策](govern/policies/semantic-governance-overview.md)**：用通俗语言编写的规则，用于控制智能体如何使用工具。它们会在运行时强制执行业务规则，以防止智能体执行意外操作，例如运行不安全的工具组合。
  - **[Token 管理政策](govern/policies/token-management-overview.md)**：监控和归因大语言模型 (LLM) token 使用情况，并在智能体和应用中强制执行共享 token 预算，以防止 token 消耗失控和意外费用激增。
  - **[自定义授权引擎](govern/gateways/delegate-authorization.md)**：自定义授权扩展程序，可让您使用 Service Extensions 将授权决策委托给第三方系统。

- **[Agent Gateway](govern/gateways/agent-gateway-overview.md)（在哪里执行政策？）**：作为客户端到智能体以及智能体到任何位置的网络流量的主要出入口，并对通过网关的所有流量应用安全和治理政策。如需了解详情，请参阅 [Agent Gateway 如何强制执行政策](govern/gateways/agent-gateway-overview.md#how-policies-are-enforced)。您还可以使用[适用于跨云的 Agent Gateway](agents/governance/agent-gateway-cross-cloud/overview.md)（有限预览版），将治理范围扩展到Google Cloud 之外的 Kubernetes 集群。
- **[智能体可观测性](optimize/observability/overview.md)**：Agent Gateway 会在网络层为所有智能体交互生成可观测性遥测数据，并将其导出到智能体可观测性，以便您全面了解智能体操作。

## 架构中的 Apigee 和 Agent Gateway

将 Agent Gateway 用作在 Agent Platform 上构建的代理的默认治理控制点。如果您需要企业级 API 管理、REST 到 MCP 的转换或跨提供商模型路由，请添加 [Apigee](https://docs.cloud.google.com/apigee/docs?hl=zh-cn)。将这些层设计在一起，可打造一个涵盖智能体、API 和模型的完整 AI 网关解决方案，同时帮助您避免冗余代理、额外的网络跃点和分散的安全控制。

每个网关在不同的架构边界解决不同的问题：

- **[Agent Gateway](govern/gateways/agent-gateway-overview.md)**：使用 Agent Gateway，让智能体能够以受管控的方式出站访问 LLM、Model Context Protocol (MCP) 服务器、工具和其他智能体。您还可以使用 Agent Gateway 在[支持的部署模型](govern/gateways/agent-gateway-overview.md#deployment-models)上实现受控客户端访问。借助 Agent Gateway，您可以验证基于 SPIFFE 的智能体身份、控制对 Agent Registry 中资源的访问权限，以及强制执行 IAM 和语义治理政策。您还可以使用 Model Armor 筛查提示，并使用 VPC 网络控制、适用于 Google Kubernetes Engine (GKE) 和 Cloud Run 部署的 Secure Web Proxy 以及 VPC Service Controls 限制出站网络路径。
- **[Apigee](https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee?hl=zh-cn)**：使用 Apigee 管理内部、合作伙伴、多云和本地生态系统中的 API 和 AI 流量。您可以将现有 REST API 公开为 [MCP 工具](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview?hl=zh-cn)，而无需重写后端代码，并跨提供商动态路由和缓存 LLM 流量。Apigee 还会强制执行令牌和请求配额、调解旧版后端凭据，并支持开发者门户和创收。

下表从核心架构维度比较了 Apigee 和 Agent Gateway：

| 维度 | Apigee | Agent Gateway |
| --- | --- | --- |
| 主要流量边界 | 企业、合作伙伴和多云 API 代理管理；REST 到 MCP 暴露；以及跨提供商模型路由 | Agent Gateway，用于在所有受支持的运行时中对智能体出站访问进行管控；Agent Gateway，用于在受支持的运行时中对客户端访问进行管控 |
| 协议 | REST、gRPC、SOAP、GraphQL、MCP（JSON-RPC 和 REST-to-MCP 代理）以及服务器发送的事件 (SSE) | MCP、Agent-to-Agent (A2A)、REST、gRPC 和 SSE |
| 身份和访问权限控制 | API 密钥、OAuth 2.0、JSON Web 令牌、mTLS 以及针对外部或旧版系统的后端凭证中介 | 与工作负载绑定的代理身份、Identity-Aware Proxy 和 IAM Unified Access Policies |
| 内容和政策检查 | 配额、`SpikeArrest`、载荷转换、威胁防护、按工具过滤 MCP 产品以及 Model Armor 清理 | Model Armor 筛查、自然语言语义治理政策、VPC 和 VPC Service Controls 出站流量控制、适用于 GKE 和 Cloud Run 部署的 Secure Web Proxy，以及自定义授权扩展 |
| 模型路由和 token 治理 | 跨提供商的 OpenAI 兼容路由和故障切换、Vector Search 支持的语义缓存、`PromptTokenLimit`和 `LLMTokenQuota` | 允许和拒绝已注册模型端点的访问权限政策。 [令牌管理政策](govern/policies/token-management-overview.md)处于早期预览版阶段；[请求早期预览版访问权限](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。 |
| 目录和发现 | Apigee 开发者门户和 Apigee API Hub，可[将 MCP 元数据同步到 Agent Registry](https://docs.cloud.google.com/apigee/docs/apihub/manage-agent-registry-integration?hl=zh-cn) | Agent Registry，用于集中管理已获批准的智能体、MCP 服务器、工具、skill 和端点 |

### 何时使用 Agent Gateway、Apigee 或两者

选择符合您的安全和协议要求的拓扑：

- 如果您的主要目标是管理 Agent Platform、GKE、Cloud Run 或跨云 Kubernetes 集群上的智能体，请**先单独使用 Agent Gateway**。Agent Gateway 提供与工作负载绑定的智能体身份、IAM 和语义治理政策、Model Armor 过滤以及 VPC Service Controls 出站流量网络控制。
- 如果您需要以下任何功能，请**添加或集成 Apigee**：

  - **将现有 REST API 转换为 MCP 工具**：将企业 API 公开为远程 MCP 服务器，而无需重写后端服务。您可以强制执行每个工具的 API 产品配额和 `SpikeArrest` 政策，并将工具元数据从 Apigee API Hub 同步到 Agent Registry。
  - **动态模型路由和语义缓存**：在 Gemini 和第三方模型提供商之间路由与 OpenAI 兼容的提示，并提供自动回退功能。您还可以通过 Vector Search 支持的语义缓存来降低 LLM 费用和延迟时间，或强制执行 token 限制。
  - **公共 API 前端和旧版身份验证中介**：将面向外部和合作伙伴的端点（包括多代理 API 门面）产品化、保护或变现。Apigee 还有助于管理开发者门户、转换载荷，以及为非Google Cloud 后端调解 OAuth 2.0 和 API 密钥凭据。

### 示例架构模式

以下模式展示了如何在不添加不必要的代理跃点的情况下，将 Agent Gateway 和 Apigee 结合使用：

- **具有受管控智能体出站访问权限的公开或合作伙伴 API 前端**：在公开或合作伙伴边界使用 Apigee 来管理开发者入驻、配额、创收和多智能体 API 路由。对于更简单的前端，请使用应用负载均衡器和 Google Cloud Armor。将 Agent Gateway 放置在智能体的出站路径上，以便对智能体出站访问进行管控，从而强制执行智能体身份并管控对 LLM、MCP 服务器、工具和下游智能体的调用。
- **智能体对 Apigee API 和 MCP 工具的出站调用**：将现有企业 REST API 公开为 [Apigee 中的 MCP 工具](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/manage-mcp-tool-access?hl=zh-cn)，并通过 Apigee API Hub 将其同步到 Agent Registry。通过 Agent Gateway 路由出站智能体调用，以便对这些端点进行受控的智能体出站访问。对于跨项目共享 VPC 设置，请通过 Private Service Connect 网络连接路由私有出站流量。请参阅[设置 VPC 连接](govern/gateways/set-up-vpc-connectivity.md)。
- **无需第二个代理跃点即可强制执行 Apigee 政策**：将 [Apigee 扩展程序处理器](https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-agent-gateway?hl=zh-cn)作为[授权扩展程序](govern/gateways/delegate-authorization.md)连接到 Agent Gateway，以便在不通过第二个代理转发请求的情况下评估流量。此集成适用于与 Apigee 实例位于同一区域的 `AGENT_TO_ANYWHERE` 出站网关；客户端到代理网关仅支持一个 `CONTENT_AUTHZ` 政策，不支持其他服务扩展程序。您可以在专用扩展程序处理器环境中的无目标可扩展代理内应用[语义缓存、词元限制、`SpikeArrest`、配额、凭证验证或载荷提取](https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-policies?hl=zh-cn)。Apigee 通过 Private Service Connect 评估拦截的流量，并直接向 Agent Gateway 返回判定结果。
- **Agent Gateway 后面的跨提供商模型路由**：当您需要跨提供商动态模型路由时，通过 Agent Gateway 将出站智能体模型调用路由到配置了[模型路由政策](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/build-ai-gateway?hl=zh-cn)的内嵌 Apigee API 代理。Agent Gateway 强制执行智能体身份和允许政策，而 Apigee 则负责处理与 OpenAI 兼容的载荷转换、语义缓存以及跨 Gemini 和第三方模型的自动提供方故障切换。仅在 Agent Gateway 或 Apigee 的一个层级强制执行 Model Armor，以避免对提示进行两次扫描。

## 建议的配置顺序

为确保部署过程顺利进行，我们建议您在设置受治理的 Agent Platform 环境时遵循以下顺序：

1. **Agent Identity**：为代理预配 Workload Identity (SPIFFE ID)。如需查看相关说明，请参阅[代理身份](govern/agent-identity-overview.md)。
2. **在 Agent Registry 中注册目标**：在 Agent Registry 中注册目标工具、MCP 服务器、端点和智能体。如果您在 Apigee 中将 REST API 公开为 MCP 工具，则可以[将 MCP 元数据从 Apigee API Hub 同步](https://docs.cloud.google.com/apigee/docs/apihub/manage-agent-registry-integration?hl=zh-cn)到 Agent Registry，或注册内嵌 Apigee API 代理端点。如需查看相关说明，请参阅[智能体注册表](govern/agent-registry.md)。
3. **配置 IAM 政策**：定义 IAM 访问权限政策，向代理身份 (SPIFFE ID) 授予对基本平台 API 和已注册目标的访问权限。如需查看相关说明，请参阅[配置 IAM 访问权限政策](govern/policies/configure-iam-policies-uap.md)。

   > **提示：**如需在审计模式下进行测试，请在Google Cloud 控制台中选择**仅审计**，或在授权扩展 `metadata` 块中设置 `iamEnforcementMode: "DRY_RUN"`，以便在不阻止访问的情况下记录评估结果。如需启用主动强制执行，请在Google Cloud 控制台中选择**强制执行政策**（这会在创建网关时写入 `iamEnforcementMode: "ENFORCED"`，或在更新现有网关时移除 `iamEnforcementMode`），或在扩展程序配置中移除 `iamEnforcementMode`。
4. **配置 Model Armor 模板**：设置内容安全模板，以检查提示载荷和工具回答是否存在提示注入、越狱和敏感数据泄露。如需了解相关说明，请参阅[配置 Model Armor](govern/configure-model-armor.md)。

   > **提示：**如需在审核模式下进行测试，请在授权扩展 `metadata` 代码块中设置 `enforcement_type: "INSPECT_ONLY"`，以记录发现结果而不屏蔽请求。将 `enforcement_type: "INSPECT_AND_BLOCK"` 设置为开始主动强制执行。
5. **配置语义治理政策**：定义自然语言限制条件，以在运行时规范工具使用并防止不安全的工具组合。如需查看相关说明，请参阅[配置语义治理政策](govern/policies/configure-semantic-governance.md)。

   > **提示：**如需在审核模式下进行测试，您可以在授权扩展 `metadata` 代码块中设置 `sgpEnforcementMode: "DRY_RUN"`，以在仅日志记录模式下评估限制条件。移除 `sgpEnforcementMode` 参数（或将其设置为 `"ENFORCE"`），以便在运行时强制执行自然语言规则。
6. **部署 Agent Gateway**：部署 Agent Gateway 以开始拦截流量。如果您计划连接 Apigee 扩展程序处理器，请在 Apigee 实例所在的区域中部署 `AGENT_TO_ANYWHERE` 网关。如需查看相关说明，请参阅[设置 Agent Gateway](govern/gateways/set-up-agent-gateway.md)。
7. **可选：连接 Apigee 扩展程序处理器**：如果您希望在没有内嵌代理跃点的情况下对出站代理流量应用 Apigee 政策，请在 Apigee 中配置扩展程序处理器环境和无目标代理。然后，通过 Private Service Connect 和专用 DNS 连接 Agent Gateway，并按照[将 Apigee 扩展程序处理器连接到 Agent Gateway](https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-agent-gateway?hl=zh-cn) 中的说明附加 `AuthzExtension` 和 `AuthzPolicy` 资源。
8. **验证流量并监控强制执行情况**：确认端到端流量，包括在使用了扩展程序处理器的情况下启动 Apigee 调试会话。如果您在审核模式下启用了任何访问权限控制机制，请先查询 Cloud Logging 以生成一份综合的“本会被屏蔽”报告，然后再将政策转换为主动强制执行。如需查看相关说明，请参阅[审核各控件的试运行政策违规行为](govern/policies/dry-run-report.md)。

## 后续步骤

以下页面详细介绍了 Agent Platform 的核心治理功能。

### Agent Registry、安全性和分享

        概览

### [Agent Registry](govern/agent-registry.md)

Agent Registry 是一个集中式目录，可让您在 Google Cloud 中存储、发现和治理服务器、工具和 AI 智能体。

        概览

### [代理身份](govern/agent-identity-overview.md)

借助智能体身份，智能体可以安全地向云资源、端点和其他智能体进行身份验证，既能代表自身行事，也能代表最终用户执行操作。

        指南

### [共享代理](govern/share-agent.md)

了解如何共享代理。

        指南

### [安全](govern/safety.md)

使用 Google Agent Platform 确保您的智能体安全可靠。

        指南

### [查看代理关系](govern/topology.md)

查看 Agent Registry 已知的所有智能体和 MCP 服务器之间的实时关系和流量。

### 政策

        指南

### [配置语义治理政策](govern/policies/configure-semantic-governance.md)

语义治理政策可增加额外的安全层，确保代理操作符合用户意图和组织限制。

        概览

### [政策概览](govern/policies/overview.md)

简要了解 Google Agent Platform 中的政策。

### Agent Gateway

        指南

### [通过 Agent Gateway 路由 Agent Runtime 流量](scale/runtime/agent-gateway-runtime-deploy.md)

了解如何通过 Agent Gateway 路由 Agent Runtime 流量，以实现安全且受管控的连接。

        Codelab

### [Codelab：使用 Agent Platform 治理智能体工作负载](https://codelabs.developers.google.com/cloudnet-agent-gateway?hl=zh-cn)

了解如何在 Gemini Enterprise Agent Platform 上使用 Agent Gateway 治理智能体工作负载。

        Codelab

### [Codelab：从 Agent Runtime 到 Google MCP 服务器的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-gmcp?hl=zh-cn)

了解 AI 智能体访问 Google Cloud Model Context Protocol (MCP) 服务器时的 Agent Gateway 出站流量治理。

        Codelab

### [Codelab：从 Agent Runtime 到外部 MCP 服务器的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-emcp?hl=zh-cn)

了解 Agent Gateway 出站流量治理，以便 AI 智能体访问外部 MCP 服务器。

        Codelab

### [Codelab：从 Agent Runtime 到 VPC 网络的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc?hl=zh-cn)

了解如何针对访问 VPC 网络中目标位置的 AI 智能体进行 Agent Gateway 出站流量治理。

        Codelab

### [Codelab：使用跨项目 Agent Runtime 进行 Agent Gateway 治理](https://codelabs.developers.google.com/agw-multiproject?hl=zh-cn)

了解针对跨项目 Agent Runtime 代理的 Agent Gateway 治理。

        Codelab

### [Codelab：从 Gemini Enterprise 到自定义 MCP 服务器的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-ge-custom-mcp-egress-vpc-registry?hl=zh-cn)

了解如何为 Gemini Enterprise 设置专用 Agent Gateway 出站流量治理。

        概览

### [Agent Gateway 概览](govern/gateways/agent-gateway-overview.md)

简要了解 Agent Gateway。

        指南

### [为 Agent Gateway 委托授权](govern/gateways/delegate-authorization.md)

了解如何将 Agent Gateway 的授权委托给 IAP、Model Armor 或您自己的自定义授权服务。

        指南

### [监控 Agent Gateway](govern/gateways/monitor-agent-gateway.md)

了解如何监控 Agent Gateway。

        指南

### [设置 Agent Gateway](govern/gateways/set-up-agent-gateway.md)

了解如何设置 Agent Gateway。

        问题排查

### [排查 Agent Gateway 问题](troubleshooting/troubleshoot-agent-gateway.md)

了解如何排查 Agent Gateway 连接问题。

        指南

### [通过 Agent Gateway 路由 Gemini Enterprise 流量](govern/gateways/agent-gateway-ge-deploy.md)

了解如何通过 Agent Gateway 路由 Gemini Enterprise 流量。

### Agent Gateway for cross-cloud

        概览

### [Agent Gateway for 跨云 概览](agents/governance/agent-gateway-cross-cloud/overview.md)

将 Agent Platform 治理、身份和安全政策扩展到 Google Cloud 之外的 Kubernetes 集群。

        指南

### [为跨云设置 Agent Gateway](agents/governance/agent-gateway-cross-cloud/setup.md)

了解如何在标准 Kubernetes 集群上部署 Agent Gateway 以实现跨云连接。

### 安全

        Codelab

### [Codelab：保护跨云智能体 AI 应用](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic?hl=zh-cn)

如需了解如何保护智能体应用，请参阅“保护跨云智能体 AI 应用”Codelab。

        资源

### [白皮书：在 Google Cloud 上构建安全的多智能体系统](https://goo.gle/agent-security-enterprise)

了解如何在 Google Cloud 的 Gemini Enterprise Agent Platform 上构建安全的多智能体架构。

        指南

### [查看安全发现结果](govern/view-security-findings.md)

了解如何查看安全发现结果。

        指南

### [在网关上配置 Model Armor](govern/configure-model-armor.md)

了解如何在网关上配置 Model Armor。

        指南

### [监控内容安全](govern/monitor-content-security.md)

了解如何监控内容安全。

        指南

### [查看 Model Armor span](govern/view-model-armor-spans.md)

了解如何查看 Model Armor span。
