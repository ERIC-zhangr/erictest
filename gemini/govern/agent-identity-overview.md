---
title: "智能体身份概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview?hl=zh-cn
---

智能体身份为每个智能体提供基于 [SPIFFE 标准](../index.md#spiffe-identity)的、经过严格认证的加密身份。借助智能体身份，您的智能体可以代表自身或最终用户，安全地向 MCP 服务器、云资源、端点和其他智能体进行身份验证。Agent Identity 使用[智能体自己的凭证](../index.md#agent-credentials)和 [Agent Identity 身份验证管理器](../index.md#agent-auth-manager)。您可以使用身份验证管理器创建和管理*身份验证提供方*，这些提供方是用于获取、管理和保护 API 密钥、OAuth 客户端 ID、OAuth 客户端密钥和委托的最终用户 OAuth 令牌的具体配置。

Agent Identity 与 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 和 [Agent Gateway](gateways/agent-gateway-overview.md) 协同工作，帮助保护和治理 AI 智能体。Agent Identity 负责预配加密身份并管理凭据，Agent Registry 负责对环境中的工具和目标进行编目，Agent Gateway 负责在智能体调用这些目标时强制执行访问政策并检查网络流量。

以下服务支持代理身份：

- [Gemini Enterprise Agent Platform Runtime](../scale/runtime/agent-identity.md) (*Agent Runtime*)
- [Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs?hl=zh-cn)
- [Cloud Run](https://docs.cloud.google.com/run/docs/ai/agent-platform-features?hl=zh-cn)
- [Google Kubernetes Engine](https://docs.cloud.google.com/kubernetes-engine/security/about-agent-identity?hl=zh-cn)

## 代理身份与服务账号的区别

与[服务账号](https://docs.cloud.google.com/iam/docs/service-account-overview?hl=zh-cn)不同，代理身份默认情况下不会由多个工作负载共享，无法被模拟，并且不允许开发者生成长期有效的服务账号密钥。为 Google Cloud 生成的访问令牌会以加密方式绑定到代理的唯一 X.509 证书，以防止令牌被盗。

传统服务账号用于对确定性后端工作负载进行身份验证，而 AI 智能体则像*数字员工*一样，能够进行动态推理、调用外部工具，并自主或代表用户执行操作。Agent Identity 不依赖共享凭据或服务账号模拟，而是为每个智能体分配一个专用主体，通过 [Agent Identity 身份验证管理器](../index.md#agent-auth-manager)代理用户委托的 OAuth 令牌，并在审计日志中同时记录智能体和委托用户。如需查看详细比较，请参阅[比较代理身份和服务账号](https://docs.cloud.google.com/iam/docs/compare-agent-identity-service-accounts?hl=zh-cn)。

## 身份验证模型

为了向各种工具和服务进行身份验证，Agent Identity 支持多种身份验证模型。智能体使用的模型取决于目标资源提供的身份验证方法，以及智能体是自行行使权限还是代表最终用户行使权限。

| 职权 | 身份验证方法 | 目标资源 | 应用场景和解决方案 |
| --- | --- | --- | --- |
| **用户委托的授权** | OAuth 2.0（三方模式） | 外部工具和服务 | 当智能体代表特定用户执行操作时（例如，访问用户的 Jira 任务或 GitHub 代码库）。您需要在 Agent Identity 身份验证管理器中配置三方模式 OAuth 身份验证提供方，以管理用户同意情况和令牌。如需了解详情，请参阅[使用身份验证管理器通过三方模式 OAuth 进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2?hl=zh-cn)。 |
| **代理自身的权限** | 基于云的身份（代理身份） | Google Cloud 服务 | 当托管在 Google Cloud 上的智能体需要使用自己的身份访问其他 Google Cloud 服务时。如需了解详情，请参阅[使用代理自己的身份向 Google Cloud 进行身份验证](https://docs.cloud.google.com/iam/docs/auth-agent-own-identity?hl=zh-cn)。 |
| 基于云的身份（OIDC ID 令牌） | 外部工具和服务 | 当 Google Cloud 上托管的代理需要使用自己的身份和 OpenID Connect (OIDC) 身份联合向外部后端、自定义 API 或第三方云平台进行身份验证时。如需了解详情，请参阅[使用代理自己的身份向外部服务进行身份验证](https://docs.cloud.google.com/iam/docs/auth-agent-own-identity-external?hl=zh-cn)。 |  |
| OAuth 2.0（两方模式） | 外部工具和服务 | 建议用于通过支持 OAuth 的外部服务进行机器对机器身份验证。您需要在 Agent Identity 身份验证管理器中配置两方模式 OAuth 身份验证提供方，以处理客户端凭证和访问令牌。如需了解详情，请参阅[使用 2-legged OAuth 和身份验证管理器进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-2lo-v2?hl=zh-cn)。 |  |
| API 密钥 | 外部工具和服务 | 适用于需要加密密钥或密码进行身份验证的外部服务。您可以在 Agent Identity 身份验证管理器中配置 API 密钥身份验证提供方，以帮助安全地存储和管理密钥。如需了解详情，请参阅[使用 API 密钥和身份验证管理器进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-api-key-v2?hl=zh-cn)。 |  |
| HTTP 基本身份验证 | 外部工具和服务 | 使用明文密码。**不建议**使用此方法。您可以存储类似于 API 密钥的密码。如需了解详情，请参阅[使用 API 密钥和身份验证管理器进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-api-key-v2?hl=zh-cn)。 |  |

## 身份委托架构

为了在人类用户、自主工作负载和外部工具之间强制执行信任边界，而无需依赖服务账号模拟，智能体身份使用三身份委托框架。此框架在您的环境中分离并协调三种不同的身份上下文：

- **用户身份：**发起操作的最终用户的身份，通过标准 OAuth 2.0 或 OpenID Connect (OIDC) 以及 Google Identity 或联合员工身份提供方 (IdP) 进行身份验证。
- **智能体身份：**已部署智能体的唯一、经过加密认证的 [SPIFFE 身份](../index.md#spiffe-identity)和自动预配的 X.509 证书，代表智能体自行行使职权。
- **委托身份：**智能体代表发起操作的人类用户行事时的组合权限上下文，使用由 [Agent Identity 身份验证管理器](../index.md#agent-auth-manager)代理的有范围限制的三足式 OAuth (3LO) 凭证。

下图展示了用户身份、代理身份和委托身份如何在入站流量、运行时和出站流量信任边界之间进行交互：

![身份委托架构图，展示了用户身份、Agent Identity 和委托身份在入站流量、运行时和出站流量信任边界之间的映射关系。](https://docs.cloud.google.com/static/iam/img/agent-identity-delegation-arch.svg?hl=zh-cn)

如需详细了解平台如何跨信任边界评估和传播每个身份层，请参阅[身份委托架构](https://docs.cloud.google.com/iam/docs/identity-delegation-architecture?hl=zh-cn)。

## 核心组件

代理身份涉及多个关键组件，这些组件共同帮助提供安全的身份验证和授权。

### 基于 SPIFFE 的身份

系统会根据 [SPIFFE 标准](https://spiffe.io/)为每个智能体分配一个唯一的身份字符串，即 SPIFFE ID。此身份经过严格认证，与代理的生命周期相关联，并直接映射到托管代理的资源 URI。

身份采用以下格式：

> `spiffe://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

例如：

- `spiffe://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`

在 IAM 允许政策中使用代理身份时，主账号标识符采用以下格式：

> `principal://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

示例：

- **Vertex AI Agent Engine（组织）：**`principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- **Vertex AI Agent Engine（不属于组织的项目）：**`principal://agents.global.proj-9876543210.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- **Gemini Enterprise：**`principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/collections/default_collection/engines/my-test-agent`

标识符使用以下内容：

- `TRUST_DOMAIN`：资源层次结构的信任域：

  - 对于组织中的项目：`agents.global.org-ORGANIZATION_ID.system.id.goog`
  - 对于没有组织的项目：`agents.global.proj-PROJECT_NUMBER.system.id.goog`

- `SERVICE`： Google Cloud 服务的简称（例如 `aiplatform` 或 `discoveryengine`）。
- `RESOURCE_PATH`：托管代理的资源的完整路径。

由于代理本身就是主账号，因此您可以直接向此标识符授予权限，以控制代理可以访问哪些资源。

#### 身份和权限生命周期

您必须管理代理身份的 IAM 绑定。删除代理并不会移除引用其主账号的 IAM 绑定。这些绑定会作为非活跃授权保留在您的政策中，您必须在停用代理时手动将其移除。

智能体的身份派生自托管它的资源的 ID，例如 `reasoningEngines` 资源 ID。如果您删除某个代理并部署一个替代代理，即使使用相同的显示名称、代码和配置，新代理也会收到新的资源 ID，从而获得新的主账号标识符。引用先前身份的现有 IAM 绑定不适用于新主账号。您必须向新主账号授予所需角色。

### 智能体凭据

智能体凭证可提供智能体身份的加密证明。系统支持 X.509 证书、 Google Cloud 访问令牌和 OIDC ID 令牌。系统会在代理上自动预配和管理 X.509 证书，以帮助支持更强大的身份验证。

这些 X.509 证书会链接到 Google 管理的根证书授权机构 (CA)。您可以在以下端点查看公开默认 CA 证书：

- **所有区域**：`https://www.gstatic.com/gcp_default_ca_certs/default_ca_certs.pem`（[所有区域的默认 CA 证书](https://www.gstatic.com/gcp_default_ca_certs/default_ca_certs.pem)）
- **每个区域**：`https://www.gstatic.com/gcp_default_ca_certs/REGION/public_cert.pem`（适用于[受支持的国家/地区](https://docs.cloud.google.com/iam/docs/agent-identity-locations?hl=zh-cn)，例如[`us-east1` 的默认 CA 证书](https://www.gstatic.com/gcp_default_ca_certs/us-east1/public_cert.pem)）

默认情况下，代理身份在直接与 Google Cloud API 通信时，会使用双向 TLS (mTLS) 和 X.509 证书。当智能体通过 Agent Gateway 进行交互时，它们还会使用持有证明 (DPoP)，创建双重绑定的凭据，以实现端到端安全性。这种双重绑定意味着，智能体在通过网关访问第一方服务时使用 mTLS 进行身份验证，而在网关之外进行交互时则使用 DPoP。

### Agent Identity 身份验证管理器

Agent Identity 身份验证管理器是一个集中式凭据保险柜和身份验证代理，可简化智能体的出站工具身份验证。它允许智能体使用 API 密钥或 OAuth 客户端 ID 和密钥进行身份验证，或使用最终用户访问令牌通过 OAuth 委托代表用户进行身份验证。在身份验证管理器中，您可以配置身份验证提供方，以定义特定第三方应用的身份验证类型和凭据。

对 Agent Identity 身份验证管理器的访问权限由 IAM 管理，智能体使用自己的 Agent SPIFFE ID 向身份验证管理器进行身份验证。所有最终用户访问事件也可归因于代理的 SPIFFE ID，从而实现轻松治理。

Agent Identity 身份验证管理器会自动获取 OAuth 凭证，例如打开一个对话框供用户登录和同意。它还可让您了解最终用户的访问权限，并允许撤消访问权限，从而更好地管理用户委托的权限。

如需了解详情，请参阅 [Agent Identity 身份验证管理器概览](https://docs.cloud.google.com/iam/docs/auth-manager-overview?hl=zh-cn)。

### 安全和治理

智能体身份与 Google 的政策系统（例如 IAM、Principal Access Boundary [PAB] 和 VPC Service Controls）完全集成，可增强安全性和治理。它还与审核日志记录集成，以确保问责制，并在代理以自身身份行事以及代表最终用户行事时提供清晰的审核日志。

- **情境感知访问权限：**默认情况下，Google 管理的情境感知访问权限政策通过强制执行 mTLS 和 DPoP 令牌绑定来帮助保护[代理凭据](../index.md#agent-credentials)。此方法可确保绑定了证书的令牌无法在其可信运行时环境之外重放。
- **IAM 集成：**支持标准 IAM 允许政策和拒绝政策。
- **Principal Access Boundary (PAB)：**Principal Access Boundary Policy 会限制代理可以访问的资源，无论代理拥有哪些其他权限。在出站（出站流量）调用过程中，系统会评估应用于智能体身份的主账号访问边界政策。受 Principal Access Boundary Policy 约束的代理身份只能访问这些政策中指定的资源，从而将代理严格隔离在其指定边界内。
- **VPC Service Controls：**支持边界保护和主账号使用：

  - **边界保护：**您可以将 Agent Identity API (`agentidentity.googleapis.com`) 和 Agent Identity Credentials API (`agentidentitycredentials.googleapis.com`) 添加到服务边界，以帮助控制对这些 API 的访问。如需在服务边界内使用这些 API，客户端必须通过受限 VIP (`restricted.googleapis.com`) 路由请求。
  - **入站和出站规则：**支持在[入站和出站规则](https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules?hl=zh-cn)中使用代理身份作为主账号，以允许访问受服务边界保护的资源。

## Agent Identity 的工作原理

Agent Identity 通过旨在帮助增强安全性的工作流对代理操作进行身份验证和授权：

1. **身份分配**：部署代理时， Google Cloud会为其分配唯一的 SPIFFE 身份和 X.509 证书。每个 X.509 证书的有效期为 24 小时， Google Cloud会自动使其保持最新状态，以确保安全性。
2. **凭据获取**：代理获取凭据的方法取决于它们尝试访问的内容。以下是一些示例：

  - **访问 Google Cloud 服务**：智能体请求绑定访问令牌。此令牌以加密方式绑定到代理的唯一 X.509 证书，以帮助防止令牌被盗。如需了解详情，请参阅[安全和治理](../index.md#security-governance)。
  - **访问外部工具**：为了使用外部服务自己的身份直接向其进行身份验证，代理会请求 OIDC ID 令牌。为了从身份验证提供方检索存储的凭证（例如 API 密钥或 OAuth 令牌），智能体使用 Agent Identity 身份验证管理器，该管理器同时支持**用户委托的授权**和**智能体自身的授权**。

## 代理身份的优势

与标准服务账号相比，智能体身份可提高安全性。

- **强隔离：**与服务账号不同，代理身份默认不会由多个工作负载共享，无法被模拟，并且不允许开发者生成长期有效的服务账号密钥。
- **凭证安全：**默认[情境感知访问权限政策](../index.md#security-governance)可使绑定的令牌无法重放，从而有助于防范令牌盗用和账号入侵。
- **最小权限方法：**提供每个代理的身份，而不是共享服务账号，以消除权限过高的代理。
- **减少阻碍：**自动执行复杂的 OAuth 流程并管理 API 密钥，从而简化工具集成。
- **可观测性更强：**提供清晰的审核日志。当代理代表用户执行操作时，日志会同时显示代理和用户的身份。

## 限制

- **Cloud Storage 旧版存储桶角色：**您无法向代理身份授予旧版存储桶角色（例如 `storage.legacyBucketReader`）。

## 适用于跨云 Kubernetes 工作负载的 Agent Identity

对于在 Google Kubernetes Engine (GKE) 之外的 Kubernetes 集群（例如 Amazon Elastic Kubernetes Service [Amazon EKS]、Azure Kubernetes Service [AKS] 或 Red Hat OpenShift）上运行的代理，您可以将[适用于跨云的 Agent Gateway](../agents/governance/agent-gateway-cross-cloud/overview.md)（有限预览版）与工作负载身份联合搭配使用。您的 Pod 会投影 Kubernetes 服务账号 (KSA) OpenID Connect (OIDC) 令牌，并通过工作负载身份联合将其交换为Google Cloud Agent Identity 令牌。如需查看设置说明，请参阅[为 Agent Gateway 配置工作负载身份联合以实现跨云](../agents/governance/agent-gateway-cross-cloud/setup.md#configure-identity-federation)和[附加投影的 KSA OIDC 令牌](../agents/governance/agent-gateway-cross-cloud/deploy-agents.md#attach-projected-tokens)。

## 后续步骤

- 了解如何[比较代理身份和服务账号](compare-agent-identity-service-accounts.md)。
- 详细了解[身份委托架构](identity-delegation-architecture.md)。
- 详细了解如何[将智能体身份与 Agent Runtime 搭配使用](../scale/runtime/agent-identity.md)。
- 详细了解如何[管理代理](../scale/runtime/manage-deployed-agents.md)。
