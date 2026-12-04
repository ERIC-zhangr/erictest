---
title: "设置代理网关"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway?hl=zh-cn
---

如需集中访问权限控制并确保智能体工作流之间的安全连接，您可以设置 Agent Gateway 资源，以实现受控客户端访问或受控智能体出站访问。

在设置网关之前，请先查看 [Agent Gateway 概览](agent-gateway-overview.md)中的基本概念和核心组件。

## 所需权限

如需创建和管理 Agent Gateway，需要具备以下权限。您可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

#### 所需权限

- `agentregistry.agents.list`
- `agentregistry.endpoints.list`
- `agentregistry.mcpServers.list`
- `compute.networkAttachments.create`
- `compute.networkAttachments.delete`
- `compute.networkAttachments.get`
- `compute.networkAttachments.list`
- `compute.networkAttachments.update`
- `compute.regionOperations.get`
- `compute.regions.list`
- `modelarmor.templates.list`
- `networksecurity.authzPolicies.create`
- `networksecurity.authzPolicies.delete`
- `networksecurity.authzPolicies.get`
- `networksecurity.authzPolicies.list`
- `networksecurity.operations.get`
- `networkservices.agentConnectivityTemplates.create`
- `networkservices.agentConnectivityTemplates.delete`
- `networkservices.agentConnectivityTemplates.get`
- `networkservices.agentConnectivityTemplates.list`
- `networkservices.agentConnectivityTemplates.update`
- `networkservices.agentGateways.create`
- `networkservices.agentGateways.createPolicyBinding`
- `networkservices.agentGateways.delete`
- `networkservices.agentGateways.deletePolicyBinding`
- `networkservices.agentGateways.get`
- `networkservices.agentGateways.list`
- `networkservices.agentGateways.searchPolicyBindings`
- `networkservices.agentGateways.update`
- `networkservices.agentGateways.updatePolicyBinding`
- `networkservices.agentGateways.use`
- `networkservices.authzExtensions.create`
- `networkservices.authzExtensions.delete`
- `networkservices.authzExtensions.get`
- `networkservices.authzExtensions.list`
- `networkservices.authzExtensions.update`
- `networkservices.authzExtensions.use`
- `networkservices.operations.get`
- `certificatemanager.trustconfigs.create`
- `certificatemanager.trustconfigs.get`
- `certificatemanager.trustconfigs.list`
- `certificatemanager.trustconfigs.use`

> **注意：**由于员工身份联合目前处于预览版阶段，因此对 Agent Platform 和 Agent Gateway 的支持有限。如果您在 Google Cloud 控制台或 gcloud CLI 中遇到加载、创建或导入错误，请使用通过 Cloud Identity 或 Google Workspace 管理的标准 Google 账号访问该服务。

## 必需的 API

在部署 Agent Gateway 的 Google Cloud 项目中，启用以下最低要求的 API：

- **Compute Engine API (`compute.googleapis.com`)：**提供核心网络基础设施、子网、路由和 Private Service Connect (PSC) 网络连接。
- **网络安全 API (`networksecurity.googleapis.com`)：**为网关流量创建和强制执行授权政策 (`authzPolicies`)。
- **Network Services API (`networkservices.googleapis.com`)：**管理 Agent Gateway 资源 (`agentGateways`)、连接模板 (`agentConnectivityTemplates`) 和授权扩展 (`authzExtensions`)。
- **Identity and Access Management API (`iam.googleapis.com`)：**管理服务账号和 IAM Unified Access Policies (UAP)，以用于代理身份。
- **Identity-Aware Proxy API (`iap.googleapis.com`)：**通过评估 IAM Unified Access Policies，对通过网关的请求进行授权。
- **Agent Registry API (`agentregistry.googleapis.com`)：**注册和管理由网关管理的智能体、MCP 服务器和工具端点。

如需启用最低要求的 API，请运行以下命令：

```
gcloud services enable \
    compute.googleapis.com \
    networksecurity.googleapis.com \
    networkservices.googleapis.com \
    iam.googleapis.com \
    iap.googleapis.com \
    agentregistry.googleapis.com \
    --project=PROJECT_ID
```

将 `PROJECT_ID` 替换为部署 Agent Gateway 的项目的 ID。

根据您与 Agent Gateway 搭配使用的功能、可观测性工具和 Agent Runtime，您可能还需要启用可选 API：

#### 按功能列出的可选 API

- **专用 VPC 连接和 TLS：**

  - **Cloud DNS API (`dns.googleapis.com`)：**仅当您使用 Cloud DNS 对等互连配置 [VPC 连接性](set-up-vpc-connectivity.md)以进行私有网域解析时，才需要此 API。
  - **Certificate Manager API (`certificatemanager.googleapis.com`)：**仅当您在连接到使用私有 CA 或自签名证书的私有后端时配置[自定义 TLS 信任锚](set-up-vpc-connectivity.md#tls-certificate-requirements) (`TrustConfig`) 时才需要。

- **AI 安全和内容过滤：**

  - **Model Armor API (`modelarmor.googleapis.com`)：**仅当您启用 [Model Armor 护栏](../configure-model-armor.md)来检查和过滤提示词注入、有害内容和敏感数据时，才需要此 API。

- **可观测性和审核：**

  - **Cloud Logging API (`logging.googleapis.com`)：**捕获网关访问日志、安全审计日志和试运行政策评估事件。
  - **Cloud Monitoring API (`monitoring.googleapis.com`)：**
                跟踪网关运行状况、延迟时间、吞吐量和错误率，并配置运维提醒。
  - **Observability API (`observability.googleapis.com`)：**为智能体和网关活动提供统一的可观测性和运维信息中心。
  - **Telemetry API (`telemetry.googleapis.com`)：**收集和流式传输各平台组件的运行时遥测数据和效果指标。
  - **Cloud Trace API (`cloudtrace.googleapis.com`)：**提供分布式跟踪，用于检查跨代理和后端的多跃点请求。

- **Agent Runtime 和语义治理：**

  - **Agent Platform API (`aiplatform.googleapis.com`)：**在托管 Agent Runtime 代理或使用[语义治理政策](../policies/configure-semantic-governance.md)的项目中，此 API 是必需的。
  - **Discovery Engine API (`discoveryengine.googleapis.com`)：**在托管 Gemini Enterprise 应用和智能体的项目中是必需的。
  - **Agent Identity API (`agentidentity.googleapis.com`)：**仅当您使用 [Agent Identity 身份验证管理器](https://docs.cloud.google.com/iam/docs/auth-manager-overview?hl=zh-cn)管理出站凭据或在 Google Cloud 控制台中查看 Agent Identity 身份验证提供方时，才需要此 API。

## 规划 Agent Gateway 部署

使用本部分规划 Agent Gateway 部署并了解治理架构要求。在注册新目标、添加新访问权限控制政策或部署更多代理时，您可以重新执行这些步骤。

### 选择部署模式

Agent Gateway 支持两种部署模式：

- **客户端到代理（用于受管控客户端访问的 Agent Gateway）**：保护从客户端到在 Google Cloud上运行的代理的通信。
- **Agent-to-Anywhere（用于受管控代理出站访问的 Agent Gateway）**：保护从代理到外部目标、公共 API 和 MCP 服务器的通信。

### 选择运行时、项目和部署区域

Agent Gateway 负责管理在 Gemini Enterprise 和 Runtime 上运行的智能体的流量。

- **Agent Runtime**：Agent Gateway 支持“智能体到任意位置”和“客户端到智能体”模式。在“代理到任意位置”模式下，代理可以与网关位于同一项目中，也可以位于其他项目中。在“客户端到代理”模式下，代理必须与网关位于同一项目中。在任一模式下，代理都必须与网关位于同一区域。
- **Gemini Enterprise**：Agent Gateway 仅支持“智能体到任何位置”（出站流量）模式。应用可以绑定到同一项目或不同项目中的网关，前提是网关部署在与应用位置对应的区域中。如需了解跨项目设置步骤和验证，请参阅[将 Gemini Enterprise 连接到跨项目 Agent Gateway](agent-gateway-ge-deploy.md#cross-project-integration)。

如需在 Gemini Enterprise 和 Runtime 中治理代理，您可以使用单个 Agent Gateway 实例。或者，您也可以为 Gemini Enterprise 和 Runtime 部署独立的 Agent Gateway 实例。

#### 示例部署模式

以下是一些可供您参考的部署模式示例：

Runtime 智能体的跨项目治理

在此部署模式中，您将在专用治理项目中部署 Agent Gateway，以实现受治理的智能体出站访问（智能体到任意位置）。运行时代理部署在与网关位于同一区域的单独项目中，可以属于组织内的任何文件夹。

如需为受管控的智能体出站访问设置跨项目 Agent Gateway，您需要配置以下资源：

在**中央治理项目**中：

- 创建 Agent Gateway。确保网关与 Agent Registry 实例相关联。
- 向附加到网关的 Agent Registry 注册跨项目代理以及任何工具、服务器或端点。
- 向每个项目（代理所在的项目）的 Runtime 服务代理授予跨项目 IAM 权限，以便这些项目中的代理可以绑定到治理项目中的网关。如需查看示例，请参阅[通过 Agent Gateway 路由运行时流量](../../scale/runtime/agent-gateway-runtime-deploy.md)。
- 配置 IAP 政策、Principal Access Boundary 和 SPIFFE 兼容的 Workload Identity，以管理和保护流向授权端点的出站流量。
- 创建要用于出站流量的所有 Model Armor 模板。
- 如果您想[出站到 VPC 网络](set-up-vpc-connectivity.md)，可以在治理项目中创建 PSC 网络连接、专用 CA 的自定义 TLS 信任锚 (`tlsConfig`) 以及 DNS 对等互连配置。

在 **Agent Runtime 运行时项目**中：

- 部署代理并将其绑定到治理项目中的中央网关。

如需通过 Gemini Enterprise 应用进行跨项目治理，请参阅[将 Gemini Enterprise 连接到跨项目 Agent Gateway](agent-gateway-ge-deploy.md#cross-project-integration)。

Gemini Enterprise 和 Runtime 智能体的共享治理

在此部署模式中，来自 Gemini Enterprise 应用和 Runtime 智能体的所有流量都会通过单个 Agent Gateway 进行路由。

以下是一个部署示例：

- Gemini Enterprise 应用会作为 `global` 部署进行部署。
- 运行时代理部署在[与 Gemini Enterprise 部署相对应](agent-gateway-ge-deploy.md#plan-ge-agw)的单个区域 (`us-central1`) 内。
- Agent Gateway 部署在同一区域 (`us-central1`) 中。
- `us-central1` Agent Registry 实例与 Agent Gateway 相关联。您必须在此 Agent Registry 实例中注册代理和目标。

Gemini Enterprise 和 Runtime 智能体的独立治理

在此部署模式中，每个区域都有一个专用的 Agent Gateway 来监控和治理智能体流量，从而确保区域隔离：

- Gemini Enterprise 应用部署在 `global`、`us` 或 `eu` 中。
- 运行时代理会部署在每个需要的区域。
- Agent Gateway 实例部署在智能体和应用所在的每个区域。
- 您必须在与每个网关关联的区域 Agent Registry 实例中注册代理和目标。

### 设置代理身份

由 Agent Gateway 管理的每个智能体都需要有自己唯一的智能体身份（SPIFFE ID）。由于 IAM 访问权限政策依赖于此 Workload Identity，因此默认情况下，来自不明代理的流量会被屏蔽。

您可以在 Runtime 中部署智能体时预配智能体身份，也可以将其分配给现有智能体工作负载。如需查看详细说明，请参阅[将代理身份与运行时搭配使用](../../scale/runtime/agent-identity.md)。

### 注册代理和目标资源

如需启用安全通信，您必须标识 Agent Registry 实例并注册网关管理的资源。

1. 确定要使用的区域级 Agent Registry 实例。每个 Agent Gateway 都与部署该网关的同一项目和区域中的单个区域级注册表 (`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/REGION`) 相关联：

   确保与 Agent Gateway 关联的区域级注册表实例是您的智能体、端点和 MCP 服务器注册到的实例。

  - **Agent Runtime**：引用部署了 Agent Gateway 的同一项目和区域中的区域级注册库。在托管网关的中央治理项目的区域级注册表中注册跨项目智能体。
  - **Gemini Enterprise**：引用与 Agent Gateway 位于同一项目和区域的区域级注册库（`us-central1` 对应 `global` 和 `us` 应用，`europe-west1` 对应 `eu` 应用）。如需了解详情，请参阅[规划位置和代理注册表映射](agent-gateway-ge-deploy.md#plan-ge-agw)。

2. 在 Agent Registry 中注册您的代理。如果您尚未创建代理，则必须稍后完成此步骤。如需查看相关说明，请参阅[注册代理](https://docs.cloud.google.com/agent-registry/register-agents?hl=zh-cn)。
3. 建议：识别并注册代理将调用的所有工具、MCP 服务器和 API 端点（包括[基本平台 API](../../scale/runtime/agent-gateway-runtime-deploy.md)）。智能体对目标的访问权限始终需要 IAM 访问权限政策，该政策会向智能体身份授予 `iap.resources.egressViaIAP` 权限。我们建议您在智能体注册库中注册目标，这样您就可以将政策范围限定为特定资源，并应用精细的工具控制。如果目的地未在代理注册表中注册，您必须通过为[未注册的端点](../policies/iam-overview-uap.md#unregistered-resources)配置政策，向代理授予 `iap.resources.egressViaIAP` 权限。确保任何注册表级规则都与为 Agent Gateway 配置的区域级 Agent Registry 实例相匹配。

   如果目标位置与网关位于不同的项目中，则必须在网关项目中的智能体注册表中注册。
   此类目标位置仅在“智能体到任意位置”模式下有效（适用于 Runtime 智能体和 Gemini Enterprise 应用）。

   如需了解相关说明，请参阅以下指南：

  - [注册 MCP 服务器](https://docs.cloud.google.com/agent-registry/register-mcp-servers?hl=zh-cn)
  - [注册端点](https://docs.cloud.google.com/agent-registry/register-endpoints?hl=zh-cn)

### 配置访问权限控制政策

每个“智能体到任何位置”Agent Gateway 都需要附加授权政策 (`AuthzPolicy`)。如果没有附加授权政策，“智能体到任何位置”Agent Gateway 会采用默认拒绝政策，并阻止所有出站流量。

“客户端到代理”Agent Gateway 部署不采用默认拒绝政策。对于这些网关，附加 `CONTENT_AUTHZ` 授权政策（例如 Model Armor 或语义治理政策）是可选的，如果未附加授权政策，入站请求会直接通过。

IAM（仅限“代理到任意目的地”模式）

配置 IAM UAP，为代理调用的每个[目标资源](../policies/iam-overview-uap.md#destination-resources)或[未注册的端点](../policies/iam-overview-uap.md#unregistered-resources)向代理身份主账号分配 `iap.resources.egressViaIAP` 权限。请注意，除非 IAM UAP 明确授权代理访问，否则 Agent Gateway 会屏蔽所有出站流量。

您可以在以下任一范围内[绑定 IAM UAP](../policies/configure-iam-policies-uap.md#bind-uap)：

- **项目**：项目中的所有 Agent Gateway 实例都会强制执行该政策。
- **Agent Gateway 实例**：只有该特定 Agent Gateway 实例会强制执行政策。

为了在不屏蔽流量的情况下验证配置，我们建议您最初以试运行模式部署 IAP。如需查看相关说明，请参阅[创建 IAM UAP](../policies/configure-iam-policies-uap.md)。

> **注意：**请关闭**停用将访问权限政策绑定到资源** (`constraints/iam.managed.disableAccessPolicyBindings`) 托管式组织政策限制条件的强制执行。默认情况下，系统会为新组织启用此布尔值限制条件，并阻止您将 IAM UAP 绑定到资源。如需了解详情，请参阅[使用布尔值规则更新政策](https://docs.cloud.google.com/organization-policy/apply-policies?hl=zh-cn#boolean_constraints)。

Model Armor

（可选）如果您的部署需要防范提示词注入攻击、越狱、有害内容或敏感数据泄露，您应规划 Model Armor 护栏集成，并使用所需的安全过滤器创建模板。

有关详情，请参阅以下文档：

- [在网关上配置 Model Armor](../configure-model-armor.md)
- [使用 Service Extensions 委托授权](delegate-authorization.md#configure-authz-ma)

语义治理政策

（可选）您可以选择在代理上添加基于自然语言的情境感知控制，以防范工具的有害组合。

我们建议您先以试运行模式部署语义治理政策，以便在不屏蔽流量的情况下验证配置。如需了解详情，请参阅[配置语义治理政策](../policies/configure-semantic-governance.md)。

自定义授权引擎

（可选）如果您想使用 Service Extensions 将授权委托给自定义授权引擎或第三方系统，则应确保在部署网关时自定义授权引擎可用。

Model Armor、语义治理政策和任何其他自定义授权引擎都可以在初始 Agent Gateway 设置期间启用，也可以在部署后作为增量安全政策更新附加。

## 配置 Agent Gateway，以实现受治理的智能体出站访问（智能体到任意位置）

设置 Agent Gateway 以实现受管控的智能体出站访问（智能体到任意位置）时，您可以配置受管控的流量如何到达目标端点和工具。根据您的网络和安全要求，从以下部署选项中进行选择：

- **互联网出站流量**：网关通过互联网将代理流量安全地路由到可公开访问的端点和 API。如需配置具有互联网出站流量的 Agent Gateway，您可以使用本页面上的说明。
- **VPC 网络出站流量**：网关使用 Private Service Connect 网络连接将智能体流量私密路由到 VPC 网络。您可以选择通过 VPC 网络路由所有流量 (`ALL_TRAFFIC`)，也可以选择仅路由发往专用 IP 地址范围的流量 (`PRIVATE_RANGES_ONLY`)。

  如需为 Agent Gateway 配置 VPC 出站流量，您必须按照[为 Agent Gateway 设置 VPC 连接](set-up-vpc-connectivity.md)中的说明操作。

  > **注意：**如果您想为 Agent Gateway 部署启用 VPC Service Controls 边界强制执行，则必须设置 VPC 出站流量。VPC Service Controls 仅支持在 2026 年 9 月 8 日之后创建、且使用智能体连接模板配置 VPC 连接的 Agent Gateway 部署。

按照以下步骤创建 Agent Gateway 资源，以实现[代理到任何位置](agent-gateway-overview.md#governed-access-paths)的通信。

### Google Cloud 控制台

1. 在 Google Cloud 控制台中，前往 **Agent Gateway** 页面。

   [前往“网关”](https://console.cloud.google.com/agent-platform/gateways?hl=zh-cn)
2. 点击**添加网关**。
3. 输入**名称**。
4. 从**区域**列表中，选择一个区域。
5. 在**部署模式**部分，确认已选中 **Google 管理**。
6. **Agent Registry** 字段会自动填充与 Agent Gateway 区域匹配的区域注册表的 URI。
7. 从**受控访问路径**列表中，选择**代理到任何位置（出站流量）**。
8. 在**访问权限授权**部分中，选择 IAP 处理流量的方式：

   > **注意：**我们强烈建议您使用 Unified Access Policies，以实现更高级、更具表现力且更精细的访问权限控制。若要替换现有网关上的旧版“允许”政策，请前往“政策”界面，然后在“统一访问权限政策”标签页下手动重新定义您的规则。如需了解详情，请参阅[创建 IAM 代理政策](../policies/configure-iam-policies-uap.md)。

  - 如需在试运行模式下部署网关，使网关允许所有流量通过并仅生成[审计日志](monitor-agent-gateway.md)，请选择**仅审核**（这会在授权扩展上设置 `iamEnforcementMode: "DRY_RUN"`）。在试运行模式下，IAP 不会强制执行您的 IAM 政策。在您确信政策正确无误后，可以停用试运行模式，以强制执行 IAM 政策。
  - 如需屏蔽没有明确 `Allow` IAM 政策的请求，请选择**强制执行政策**（这会在创建网关时在授权扩展上写入 `iamEnforcementMode: "ENFORCED"`，或在更新现有网关时移除 `iamEnforcementMode`）。建议在生产环境中使用此选项。
  - 在**政策模型**部分，选择**Unified Access Policies**。

9. 可选：在 **AI 安全**部分中，配置其他安全设置：

  1. 如需使用 Model Armor 保护 AI 模型互动，请开启**启用 Model Armor**。
  2. 从列表中选择一个适用于网关传入请求的[模板](https://docs.cloud.google.com/model-armor/manage-templates?hl=zh-cn)。
  3. 如需为回答使用其他模板，请清除**为请求和回答使用相同模板**，然后从列表中选择一个模板。

     > **重要提示：**使用 Model Armor 时，您必须向 Agent Gateway 服务账号授予使用 Model Armor 模板所需的权限。如需了解详情，请参阅[将授权委托给 Model Armor](delegate-authorization.md#configure-authz-ma)。

10. 点击**添加网关**。

### gcloud

您可以使用 YAML 以声明方式定义 Agent Gateway。

1. 定义资源并将配置保存到 YAML 文件中。在此示例中，我们使用 `my-agent-gateway-egress.yaml`。

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   registries:
     - AGENT_REGISTRY_PATH
   ```

   替换以下内容：

  - `AGENT_GATEWAY_NAME`：Agent Gateway 资源的名称。
  - `AGENT_REGISTRY_PATH`：与网关位于同一项目和区域的区域级 Agent Registry 实例的路径，格式为 `//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION`。如需获取指导，请参阅[规划 Agent Gateway 部署](../../index.md#plan-agw)。

2. 运行以下命令，根据 YAML 规范创建 Agent Gateway 资源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-egress.yaml" \
    --location=LOCATION
   ```

   将 `LOCATION` 替换为您要在其中创建 Agent Gateway 资源的位置。例如 `us-central1`。

   请注意，对于 Gemini Enterprise，您必须在与应用位置对应的区域中部署 Agent Gateway。如需了解所需的位置映射，请参阅[通过 Agent Gateway 路由 Gemini Enterprise 流量](agent-gateway-ge-deploy.md#plan-ge-agw)。
3. 创建并附加授权政策 (`AuthzPolicy`)，以便对通过 Agent Gateway 的流量强制执行集中式访问权限控制和治理政策。如果未附加授权政策，“智能体到任意目的地”Agent Gateway 会采用默认拒绝政策，并阻止所有出站流量。以下步骤展示了如何配置使用 IAP 的授权政策。

  1. 配置指向 IAP 的授权扩展。
     在 YAML 文件（例如 `iap-request-authz-extension.yaml`）中定义扩展程序。使用提供的示例值：

     ```yaml
     cat >iap-request-authz-extension.yaml <<EOF
     name: AUTHORIZATION_EXTENSION_NAME
     service: iap.googleapis.com
     failOpen: false
     timeout: 1s
     metadata:
       iapPolicyVersion: "V2"
     EOF
     ```

     如果您想在试运行*仅审核*模式下部署扩展程序，以测试授权政策而不强制执行，则可以在 `metadata` 块中指定 `iamEnforcementMode` 字段。这样，您就可以验证政策，并最大限度地降低因配置错误而导致流量中断的风险：

     ```yaml
     cat >iap-request-authz-extension.yaml <<EOF
     name: AUTHORIZATION_EXTENSION_NAME
     service: iap.googleapis.com
     failOpen: false
     timeout: 1s
     metadata:
       iapPolicyVersion: "V2"
       iamEnforcementMode: "DRY_RUN"
     EOF
     ```

     准备好开始强制执行政策后，请从 `metadata` 块中移除 `iamEnforcementMode: "DRY_RUN"` 字段。如需了解如何在启用强制执行之前审核各控件的试运行违规行为，请参阅[审核各控件的试运行政策违规行为](../policies/dry-run-report.md)。

     > **注意：**我们强烈建议您使用 UAP (`iapPolicyVersion: "V2"`) 来实现高级、富有表现力且精细的访问权限控制。若要替换现有网关上的旧版“允许”政策 (`iapPolicyVersion: "V1"`)，请前往“政策”界面，然后在“UAP”标签页下手动重新定义您的规则。如需了解详情，请参阅[创建 IAM 代理政策](../policies/configure-iam-policies-uap.md)。
  2. 将 YAML 配置文件导入授权扩展。

     ```
     gcloud beta service-extensions authz-extensions import AUTHORIZATION_EXTENSION_NAME \
       --source=iap-request-authz-extension.yaml \
       --location=LOCATION
     ```

     将 `AUTHORIZATION_EXTENSION_NAME` 替换为授权扩展的名称，例如 `my-iap-request-authz-ext`。
  3. 在 YAML 文件（例如 `iap-request-authz-policy.yaml`）中定义授权政策，以将扩展程序与网关相关联：

     ```yaml
     cat >iap-request-authz-policy.yaml <<EOF
     name: AUTHORIZATION_POLICY_NAME
     target:
       resources:
         - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
     policyProfile: REQUEST_AUTHZ
     action: CUSTOM
     customProvider:
       authzExtension:
         resources:
           - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHORIZATION_EXTENSION_NAME"
     EOF
     ```

     替换以下内容：

    - `AUTHORIZATION_POLICY_NAME`：授权政策的名称，例如 `my-iap-request-authz-policy`
    - `PROJECT_ID`：[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)

  4. 将 YAML 配置文件导入授权政策。

     ```
     gcloud network-security authz-policies import AUTHORIZATION_POLICY_NAME \
       --source=iap-request-authz-policy.yaml \
       --location=LOCATION
     ```

4. 可选：如果您想配置 Model Armor 护栏，以帮助保护您的部署免受提示词注入攻击和敏感数据泄露，请参阅[将授权委托给 Model Armor](delegate-authorization.md#configure-authz-ma)。

### Terraform

如需使用 `google` 提供程序在中央治理项目中以声明方式预配 Agent Gateway（用于受治理的智能体出站访问 [Agent-to-Anywhere]）及其关联的 IAP 授权扩展和政策，请完成以下步骤。

> **重要提示：**如果没有 `google_network_security_authz_policy` 资源，网关会采用默认拒绝政策并阻止所有出站流量。

1. 创建 `google_network_services_agent_gateway` 资源并关联您的区域级 Agent Registry 实例：

   ```hcl
   resource "google_network_services_agent_gateway" "egress_gateway" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "AGENT_GATEWAY_NAME"
     protocols = ["MCP"]

     google_managed {
       governed_access_path = "AGENT_TO_ANYWHERE"
     }

     registries = [
       "//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION",
     ]
   }
   ```
2. 配置 IAP `google_network_services_authz_extension`，并使用 `google_network_security_authz_policy` 将其附加到网关：

   ```hcl
   resource "google_network_services_authz_extension" "iap_request_authz_ext" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "my-iap-request-authz-ext"
     service   = "iap.googleapis.com"
     timeout   = "1s"
     fail_open = false

     metadata = {
       iapPolicyVersion = "V2"
       # Uncomment the following line to deploy in dry-run (audit-only) mode:
       # iamEnforcementMode = "DRY_RUN"
     }
   }

   resource "google_network_security_authz_policy" "iap_request_authz_policy" {
     project        = "PROJECT_ID"
     location       = "LOCATION"
     name           = "my-iap-request-authz-policy"
     policy_profile = "REQUEST_AUTHZ"
     action         = "CUSTOM"

     target {
       resources = [
         google_network_services_agent_gateway.egress_gateway.id
       ]
     }

     custom_provider {
       authz_extension {
         resources = [
           google_network_services_authz_extension.iap_request_authz_ext.id
         ]
       }
     }
   }
   ```

1. 创建 Agent Gateway 后，它将作为主要连接点，用于在项目和所选区域内路由智能体流量。现在，您可以使用此端点在智能体与其目标（工具、其他智能体或其他端点）之间建立安全、加密且经过身份验证的通信渠道。

   再次查看本页面上的[规划 Agent Gateway 部署](../../index.md#plan-agw)部分，确保您的代理已在 Agent Registry 中注册，并且您的代理已获得其尝试连接的所有目标的 `iap.resources.egressViaIAP` 权限。如果您遇到连接问题，请参阅[排查 Agent Gateway 连接问题](../../troubleshooting/troubleshoot-agent-gateway.md)。

接下来，了解如何[部署智能体并通过 Agent Gateway 路由流量](../../index.md#route-traffic)。

## 配置 Agent Gateway 以实现受控客户端访问（客户端到代理）

本部分介绍了如何设置 Agent Gateway 以实现[客户端到智能体](agent-gateway-overview.md#governed-access-paths)的通信。

请按照以下步骤创建 Agent Gateway 资源。

### Google Cloud 控制台

1. 在 Google Cloud 控制台中，前往 **Agent Gateway** 页面。

   [前往“网关”](https://console.cloud.google.com/agent-platform/gateways?hl=zh-cn)
2. 点击**添加网关**。
3. 输入**名称**。
4. 从**区域**列表中，选择一个区域。
5. 在**部署模式**部分，确认已选中 **Google 管理**。
6. 将**代理注册表**设置保留原样。注册表不用于入站流量。
7. 从**受管控的访问路径**列表中，选择**客户端到代理（入站流量）**。
8. 可选：在 **AI 安全**部分中，配置其他安全设置：

  1. 如需使用 Model Armor 保护 AI 模型互动，请开启**启用 Model Armor**。

     > **注意：**如果您的 Model Armor 模板与网关位于不同的项目中，您需要手动向 Agent Gateway 服务账号授予特定权限。如需了解详情，请参阅[将授权委托给 Model Armor](delegate-authorization.md#configure-authz-ma)。
  2. 从列表中选择一个适用于网关传入请求的[模板](https://docs.cloud.google.com/model-armor/manage-templates?hl=zh-cn)。
  3. 如需为回答使用其他模板，请清除**为请求和回答使用相同模板**，然后从列表中选择一个模板。

9. 点击**添加网关**。

### gcloud

您可以使用 YAML 以声明方式定义 Agent Gateway。

1. 定义资源并将配置保存到 YAML 文件中。在此示例中，我们使用 `my-agent-gateway-ingress.yaml`。

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: CLIENT_TO_AGENT
   ```

   将 `AGENT_GATEWAY_NAME` 替换为 Agent Gateway 资源的名称。
2. 运行以下命令，根据 YAML 规范创建 Agent Gateway 资源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-ingress.yaml" \
    --location=LOCATION
   ```

   将 `LOCATION` 替换为您要在其中创建 Agent Gateway 资源的位置。例如 `us-central1`。

### Terraform

如需使用 `google` 提供程序以声明方式预配 Agent Gateway，以便对客户端访问进行治理（客户端到智能体），请执行以下操作：

```hcl
resource "google_network_services_agent_gateway" "ingress_gateway" {
  project   = "PROJECT_ID"
  location  = "LOCATION"
  name      = "AGENT_GATEWAY_NAME"
  protocols = ["MCP"]

  google_managed {
    governed_access_path = "CLIENT_TO_AGENT"
  }
}
```

创建 Agent Gateway 后，它会作为主要连接点，将流量路由到项目和所选区域中的智能体。

接下来，了解如何部署智能体并通过 Agent Gateway 路由流量。

## 部署智能体并通过 Agent Gateway 路由流量

如需部署通过 Agent Gateway 路由流量的 Agent Runtime 智能体，请参阅[通过 Agent Gateway 路由流量](../../scale/runtime/agent-gateway-runtime-deploy.md)。

如需部署通过 Agent Gateway 路由流量的 Gemini Enterprise 智能体，请参阅[通过 Agent Gateway 路由 Gemini Enterprise 流量](agent-gateway-ge-deploy.md)。

## Codelab

如需查看有关如何设置和使用 Agent Gateway 的端到端演示，请参阅以下 Codelab：

- **[使用 Agent Platform 治理智能体工作负载](https://codelabs.developers.google.com/cloudnet-agent-gateway?hl=zh-cn)**：了解如何在 Agent Runtime 上部署受治理的 ADK 智能体。
- **[从 Agent Runtime 到 Google Cloud MCP 服务器的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-gmcp?hl=zh-cn)**：了解如何以“智能体到任意位置”模式配置 Agent Gateway，以管理 ADK 智能体对 Google Cloud MCP 服务器的调用。
- **[从 Agent Runtime 到外部 MCP 服务器的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-emcp?hl=zh-cn)**：了解如何以“智能体到任意位置”模式配置 Agent Gateway，以管理 ADK 智能体对外部 MCP 服务器的调用。
- **[从 Agent Runtime 到 VPC 网络的 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc?hl=zh-cn)**：了解如何以“智能体到任意位置”模式配置 Agent Gateway，以管理 ADK 智能体对 VPC 网络中目标的调用。
- **[针对跨项目 Agent Runtime 智能体的 Agent Gateway 治理](https://codelabs.developers.google.com/agw-multiproject?hl=zh-cn)**：了解如何在 Agent-to-Anywhere 模式下配置 Agent Gateway，以治理跨项目 Agent Runtime 智能体。
- **[Gemini Enterprise 的专用 Agent Gateway 出站流量](https://codelabs.developers.google.com/agw-ge-custom-mcp-egress-vpc-registry?hl=zh-cn)**：了解如何为 Gemini Enterprise 设置专用 Agent Gateway 出站流量治理。

## 后续步骤

        指南

### [通过 Agent Gateway 路由 Agent Runtime 流量](../../scale/runtime/agent-gateway-runtime-deploy.md)

了解如何通过 Agent Gateway 路由 Agent Runtime 流量，以实现安全且受管控的连接。

        指南

### [为 Agent Gateway 委托授权](delegate-authorization.md)

了解如何将 Agent Gateway 的授权委托给 IAP、Model Armor 或您自己的自定义授权服务。

        指南

### [管理 Agent Gateway](manage-agent-gateways.md)

了解如何查看、更新、解除关联和删除 Agent Gateway 资源。

        指南

### [监控 Agent Gateway](monitor-agent-gateway.md)

了解如何监控 Agent Gateway。

        问题排查

### [排查 Agent Gateway 问题](../../troubleshooting/troubleshoot-agent-gateway.md)

了解如何排查 Agent Gateway 连接问题。

        指南

### [通过 Agent Gateway 路由 Gemini Enterprise 流量](agent-gateway-ge-deploy.md)

了解如何通过 Agent Gateway 路由 Gemini Enterprise 流量。
