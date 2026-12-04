---
title: "使用三方模式 OAuth (3LO) 对 Agent Registry MCP 服务器进行身份验证"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/mcp-server-oauth?hl=zh-cn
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

当智能体调用在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中注册的 Model Context Protocol (MCP) 服务器，且该服务器代表个人用户访问数据时，您可以将通过 [Agent Identity 身份验证管理器](https://docs.cloud.google.com/iam/docs/agent-identity-overview?hl=zh-cn#agent-auth-manager)实现的 3-legged OAuth (3LO) 与通过 [Agent Gateway](../gateways/agent-gateway-overview.md) 和 [Identity and Access Management (IAM) Unified Access Policies (UAP)](iam-overview-uap.md#uaps) 实现的出站流量治理相结合。

> **注意：**Agent Gateway UAP 和 Agent Identity 身份验证管理器处于预览版阶段。
> 智能体注册表绑定 (`gcloud agent-registry bindings`) 和 IAM 访问权限政策 (`gcloud iam access-policies`) 已正式发布 (GA)。

本文档介绍了工作负载出站流量授权和用户委托的 3LO 身份验证如何协同工作，以及如何为 3LO 身份验证的 MCP 服务器配置 IAM UAP。

## 3LO 身份验证和出站流量治理如何协同工作

当部署在 Gemini Enterprise Agent Platform 上的 Agent Runtime 中的智能体代表最终用户调用已注册的 MCP 服务器时，请求会经过两个独立的安全性层：

1. **Agent Gateway 处的工作负载身份授权**：您的智能体通过双向 TLS (mTLS) 向 Agent Gateway 提供其加密 Workload Identity (`principal://agents.global.org-...`)。Identity-Aware Proxy (IAP) 会评估您的 UAP (`iap.googleapis.com/resources.egressViaIAP`)，以验证该智能体身份是否有权访问已注册的 MCP 服务器并调用请求的 MCP 方法或工具。
2. **MCP 服务器上的用户委托身份验证**：智能体开发套件 (ADK) 会在 Agent Registry 中解析 MCP 服务器的出站 `auth_provider_binding`，并使用 Agent Identity 身份验证管理器 (`GcpAuthProvider`) 管理最终用户 OAuth 2.0 授权代码流程。用户授予同意后，身份验证管理器会将用户的 OAuth 令牌存储在由 Google 管理的凭证保险柜中，而 ADK 会将用户的 Bearer 令牌附加到出站 MCP 工具调用中。

## 准备工作

在为已注册的 MCP 服务器配置 3LO 身份验证和出站流量治理之前，请先完成以下前提条件：

1. 如果您计划使用 UAP 强制执行出站流量政策，请关闭**禁止将访问权限政策绑定到资源** (`constraints/iam.managed.disableAccessPolicyBindings`) 组织政策限制条件的强制执行。如需查看相关说明，请参阅[使用布尔值规则更新政策](https://docs.cloud.google.com/organization-policy/apply-policies?hl=zh-cn#boolean_constraints)。
2. 在 Google Cloud 项目中启用所需的 API：

   ```
   gcloud services enable \
       agentidentity.googleapis.com \
       agentregistry.googleapis.com \
       iam.googleapis.com \
       iap.googleapis.com \
       networkservices.googleapis.com \
       --project=PROJECT_ID
   ```

   将 `PROJECT_ID` 替换为您的 Google Cloud项目 ID。
3. [在 Agent Registry 中注册 MCP 服务器](https://docs.cloud.google.com/agent-registry/register-mcp-servers?hl=zh-cn)，并记录其资源 ID (`MCP_SERVER_ID`) 和统一资源名称 (URN, `TARGET_MCP_URN`)。
4. 部署或预配[已启用 Agent Identity](../../scale/runtime/agent-identity.md) 的智能体，并记录其智能体资源 ID (`ENGINE_ID`)。
5. 在智能体环境中安装或升级 ADK，并添加 Agent Identity 和 MCP 额外组件：

   ```
   pip install --upgrade "google-adk[agent-identity,mcp]>=1.29.0"
   ```

### 所需的角色

如需获得为 Agent Registry MCP 服务器配置 3LO 身份验证和出站流量治理所需的权限，请让管理员向您授予以下 IAM 角色：

- 创建和管理 3LO 身份验证提供方：项目的 [Agent Identity Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity?hl=zh-cn#agentidentity.admin) (`roles/agentidentity.admin`)
- 在运行时从身份验证提供方检索最终用户 OAuth 凭证（授予代理的 Workload Identity）：

  - 身份验证提供方或项目的 [Agent Identity User](https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity?hl=zh-cn#agentidentity.user) (`roles/agentidentity.user`)
  - 项目的 [Service Usage Consumer](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageConsumer) (`roles/serviceusage.serviceUsageConsumer`)

- 创建和管理 Agent Registry 身份验证提供方绑定：项目的 [Agent Registry Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry?hl=zh-cn#agentregistry.admin) (`roles/agentregistry.admin`) 角色
- 在运行时发现 MCP 服务器并解析绑定（授予智能体的工作负载身份）：针对项目的 [Agent Registry Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry?hl=zh-cn#agentregistry.viewer) (`roles/agentregistry.viewer`)
- 创建和绑定 IAM UAP：

  - 目标项目的 [Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.accessPolicyAdmin) (`roles/iam.accessPolicyAdmin`)
  - 目标项目的 [Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager?hl=zh-cn#resourcemanager.projectIamAdmin) (`roles/resourcemanager.projectIamAdmin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 第 1 步：创建 3LO 身份验证提供方

在 Agent Identity 身份验证管理器中创建三方模式 OAuth 身份验证提供方，以存储您的 OAuth 2.0 客户端凭证并代理授权代码交换，并向智能体的 Workload Identity (`principal://agents.global.org-...`) 授予 Agent Identity User (`roles/agentidentity.user`)、Service Usage Consumer (`roles/serviceusage.serviceUsageConsumer`) 和 Agent Registry Viewer (`roles/agentregistry.viewer`) 角色。

> **注意：**请为身份验证提供方、已注册的 MCP 服务器和 Agent Registry 客户端使用相同的区域位置。`global` 位置不支持身份验证提供方。如果位置不匹配，则创建绑定会失败，并显示 `Location of auth provider does not match location of binding`。

如需了解如何注册 OAuth 回调 URI、创建 3LO 身份验证提供方 (`gcloud agent-identity auth-providers create`) 以及向代理的工作负载身份授予运行时角色，请参阅*使用身份验证管理器通过三方模式 OAuth 进行身份验证*中的[创建三方模式身份验证提供方](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2?hl=zh-cn#create-connector)。

## 第 2 步：将 3LO 身份验证提供方绑定到已注册的 MCP 服务器

在 Agent Registry 中创建一个出站[绑定](https://docs.cloud.google.com/agent-registry/component-lifecycle-and-discovery?hl=zh-cn#bindings)，将已注册的 MCP 服务器 (`--target-identifier`) 关联到 3LO 身份验证提供方 (`--auth-provider-binding`)、所需的 OAuth 2.0 范围 (`--auth-provider-binding-scopes`) 以及用户同意后的重定向 URI (`--auth-provider-binding-continue-uri`)。当智能体从 Agent Registry 提取 MCP 工具集时，ADK 会自动检测此绑定，而无需在智能体代码中硬编码身份验证提供方 ID。

如需查看完整的 `gcloud agent-registry bindings create` 和 Terraform (`google_agent_registry_binding`) 说明，请参阅[代表用户访问工具](https://docs.cloud.google.com/agent-registry/authenticate-toolsets?hl=zh-cn#user-delegated-access)和[创建身份验证提供方绑定](https://docs.cloud.google.com/agent-registry/manage-bindings?hl=zh-cn#auth-provider)。

## 第 3 步：使用 UAP 授权出站 MCP 服务器调用

当您的智能体通过 Agent Gateway 路由出站流量，且 `iapPolicyVersion` 设置为 `V2` 时，IAP 会默认屏蔽出站调用，直到您绑定授予 `iap.googleapis.com/resources.egressViaIAP` 权限的 IAM UAP。

对于经过 3LO 身份验证的 MCP 服务器，请配置 UAP 以授权以下内容：

- **已注册的 MCP 服务器访问权限**：允许智能体的 Workload Identity 访问已注册的 MCP 服务器 (`destination.agent_registry.mcp_server.name`)。您可以选择将条件范围限定为只读工具 (`destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true`) 或明确的工具名称列表 (`destination.agent_registry.mcp_server.tool.name in [...]`)。
- **控制平面 API 访问权限**：如果所有出站智能体流量都通过 Agent Gateway 路由，请允许智能体的工作负载身份访问 `agentregistry.googleapis.com`、`agentidentity.googleapis.com` 和 `agentidentitycredentials.googleapis.com`，以便 ADK 能够在运行时解析 MCP 绑定并检索 3LO 令牌。

以下示例创建并绑定了一个项目级 UAP，该 UAP 允许特定代理在已注册的 MCP 服务器上调用只读工具，并访问所需的代理身份和 Agent Registry 控制平面网域：

### gcloud

1. 在托管 Agent Gateway 的项目中创建 UAP：

   ```
   gcloud iam access-policies create POLICY_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="Allow 3LO MCP server egress" \
       --details-rules='[
         {
           "description": "Allow agent to call read-only tools on the registered 3LO MCP server",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "title": "Allow registered MCP server read-only tools",
               "expression": "(destination.is_registered == true) && (destination.agent_registry.mcp_server.name == '\''projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_ID'\'') && ((destination.agent_registry.mcp_server.method != '\''tools/call'\'') || (destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true))"
             }
           }
         },
         {
           "description": "Allow agent to reach Agent Registry and Agent Identity token endpoints",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "title": "Scoped allowlist for registry and 3LO token broker APIs",
               "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['\''agentregistry.googleapis.com'\'', '\''agentidentity.googleapis.com'\'', '\''agentidentitycredentials.googleapis.com'\''])"
             }
           }
         }
       ]'
   ```
2. 将 UAP 绑定到托管 Agent Gateway 的项目：

   ```
   gcloud iam policy-bindings create POLICY_BINDING_ID \
       --project=PROJECT_ID \
       --location=global \
       --policy-kind=ACCESS \
       --target-resource="//cloudresourcemanager.googleapis.com/projects/PROJECT_ID" \
       --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_ID"
   ```

### Terraform

如需以声明方式创建 UAP 并将其绑定到托管 Agent Gateway 的项目，请配置 `google_iam_project_access_policy` 和 `google_iam_projects_policy_binding` 资源：

```hcl
resource "google_iam_project_access_policy" "mcp_3lo_egress_policy" {
  project          = "PROJECT_ID"
  location         = "global"
  access_policy_id = "POLICY_ID"
  display_name     = "Allow 3LO MCP server egress"

  details {
    rules {
      description = "Allow agent to call read-only tools on the registered 3LO MCP server"
      effect      = "ALLOW"

      principals = [
        "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
      ]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == true) && (destination.agent_registry.mcp_server.name == 'projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_ID') && ((destination.agent_registry.mcp_server.method != 'tools/call') || (destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true))"
      }
    }

    rules {
      description = "Allow agent to reach Agent Registry and Agent Identity token endpoints"
      effect      = "ALLOW"

      principals = [
        "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
      ]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == false) && (destination.unregistered.host in ['agentregistry.googleapis.com', 'agentidentity.googleapis.com', 'agentidentitycredentials.googleapis.com'])"
      }
    }
  }
}

resource "google_iam_projects_policy_binding" "mcp_3lo_egress_binding" {
  project           = "PROJECT_ID"
  location          = "global"
  policy_binding_id = "POLICY_BINDING_ID"
  policy_kind       = "ACCESS"
  policy            = "projects/PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.mcp_3lo_egress_policy.access_policy_id}"

  target {
    resource = "//cloudresourcemanager.googleapis.com/projects/PROJECT_ID"
  }
}
```

替换以下内容：

- `POLICY_ID`：UAP 的唯一 ID，例如 `mcp-3lo-egress-policy`。
- `POLICY_BINDING_ID`：政策绑定的唯一 ID，例如 `mcp-3lo-egress-binding`。
- `PROJECT_ID`：配置了 Agent Gateway 和 MCP 服务器的项目的 ID。
- `ORGANIZATION_ID`：您的 Google Cloud组织 ID。
- `PROJECT_NUMBER`：部署代理的项目编号。
- `LOCATION`：代理和 MCP 服务器部署到的区域，例如 `us-central1`。
- `ENGINE_ID`：已部署的推理引擎智能体的资源 ID。
- `MCP_SERVER_ID`：您在 Agent Registry 中注册的 MCP 服务器的资源 ID。请勿在 `destination.agent_registry.mcp_server.name` 中的 `projects/` 前添加前导斜杠。

## 第 4 步：解析 MCP 工具集并完成 3LO 意见征求流程

配置 3LO 身份验证提供方、Agent Registry 绑定和 UAP 后，使用 ADK 中的 `AgentRegistry` 客户端通过 `continue_uri` 提取 MCP 工具集，并在 `AdkApp` 封装容器的 `set_up()` 方法中注册 `GcpAuthProvider()`，以便在部署的容器启动时初始化提供方：

```python
import os
from agentplatform.frameworks import AdkApp
from google.adk.agents import Agent
from google.adk.auth.credential_manager import CredentialManager
from google.adk.integrations.agent_identity import GcpAuthProvider
from google.adk.integrations.agent_registry import AgentRegistry

PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "LOCATION")

registry = AgentRegistry(project_id=PROJECT_ID, location=LOCATION)
mcp_toolset = registry.get_mcp_toolset(
    mcp_server_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/mcpServers/MCP_SERVER_ID",
    continue_uri="CONTINUE_URI",
)

root_agent = Agent(
    name="mcp_3lo_agent",
    model="gemini-2.5-flash",
    instruction="Use the registered MCP tools to assist the user.",
    tools=[mcp_toolset],
)

class AuthenticatedAdkApp(AdkApp):

  def set_up(self):
    CredentialManager.register_auth_provider(GcpAuthProvider())
    super().set_up()

app = AuthenticatedAdkApp(agent=root_agent)
```

替换以下内容：

- `LOCATION`：身份验证提供方和 MCP 服务器所在的区域位置，例如 `us-central1`。
- `MCP_SERVER_ID`：您在 Agent Registry 中注册的 MCP 服务器的资源 ID。
- `CONTINUE_URI`：用户在授予同意后被重定向到的 HTTPS 验证端点。

当用户查询触发需要 3LO 权限的 MCP 工具，且代理身份保险柜中不存在该用户的有效令牌时，您的客户端应用会完成三步权限交接：

1. **拦截 `adk_request_credential`**：记录返回的 `adk_request_credential` 函数调用中的 `consent_nonce`、`auth_config` 和函数调用 `id`，并将用户的浏览器重定向到 `auth_uri`。
2. **在 `continue_uri` 处最终确定凭据**：当 `/oauthcallback` 端点将用户重定向到您的 `continue_uri` 时，验证用户的会话，并使用 `userId`、`userIdValidationState` 和 `consentNonce` 调用 `credentials:finalize` 端点。
3. **恢复智能体轮次**：发送包含 `name="adk_request_credential"`、原始函数调用 `id` 和存储的 `auth_config` 的 `FunctionResponse`，以便智能体检索最终确定的 3LO 访问令牌，并通过 Agent Gateway 调用 MCP 工具。

如需查看完整的代码示例，请参阅[在 ADK 代码中解析绑定](https://docs.cloud.google.com/agent-registry/authenticate-toolsets?hl=zh-cn#bindings-in-code)和[更新客户端应用](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2?hl=zh-cn#update-client)。

## 后续步骤

- [使用三方模式 OAuth 通过身份验证管理器进行身份验证](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2?hl=zh-cn)
- [在 Agent Registry 中向工具和资源进行身份验证](https://docs.cloud.google.com/agent-registry/authenticate-toolsets?hl=zh-cn)
- [创建 IAM UAP](configure-iam-policies-uap.md)
- [UAP 的 CEL 属性](cel-attributes-uap.md)
