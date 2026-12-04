---
title: "配置 IAM 代理政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies?hl=zh-cn
---

> **注意：**我们建议您改为[使用 Unified Access Policies (UAP)](configure-iam-policies-uap.md) 来管理对 Agent Gateway 的访问权限。

您可以创建 Identity and Access Management (IAM) 允许政策，以控制智能体与 Agent Registry 中注册的资源之间的通信。Agent Gateway 使用 Identity-Aware Proxy (IAP) 来强制执行政策。

借助 Google Cloud 控制台中的**政策**页面，您可以创建 IAM 允许政策。

Google Cloud CLI 和 Terraform 支持创建 IAM 出站流量政策。

您还可以[创建 IAM UAP](configure-iam-policies-uap.md)，其中可以包含允许效果和拒绝效果规则。

## 准备工作

在创建 IAM 允许政策之前，请先做好以下准备：

1. 设置 Google Cloud 结算项目。
2. 在项目中启用 Identity-Aware Proxy API (`iap.googleapis.com`)。网关使用 Identity-Aware Proxy API 对来自代理的出站流量进行身份验证和授权。
3. 了解您要管理其访问权限的智能体的身份。如需使用 Google Cloud 控制台管理对整个注册表的访问权限，请选择包含该注册表的项目。

  - Agent Platform 和 Gemini Enterprise 智能体：
    了解智能体身份。
  - Cloud Run 代理：了解系统管理的代理身份。
    Cloud Run 支持[智能体平台功能](https://docs.cloud.google.com/run/docs/ai/agent-platform-features?hl=zh-cn)（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)），包括智能体身份和在 Agent Registry 中自动注册。配置了 `agent` 功能类型的工作负载必须使用 `agent-identity` 身份类型，该类型会分配系统管理的代理身份。

4. 您要管理其访问权限的目标代理资源（代理、MCP 服务器和端点）必须在 Agent Registry 中注册。

   目标资源验证会在政策绑定到资源时进行，而不是在运行时进行。您无法将政策绑定到未注册的资源。尝试为未注册的资源创建政策绑定会立即失败，并显示“找不到请求的实体”(`NOT_FOUND`) 错误。

   我们建议您在持续集成和持续部署 (CI/CD) 流水线中定义和应用政策。这有助于确保在部署前的集成检查期间捕获无效引用或拼写错误。
5. [设置 Agent Gateway](../gateways/set-up-agent-gateway.md)。我们建议您最初在[试运行模式](../gateways/delegate-authorization.md#configure-authz-iap)下配置 Agent Gateway。如需了解 Agent Gateway，请参阅 [Agent Gateway 概览](../gateways/agent-gateway-overview.md)。

### 所需的角色

如需获得为 AI 智能体配置 Agent Platform 所需的权限，请让管理员向您授予项目的以下 IAM 角色：

- [IAP Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iap?hl=zh-cn#iap.admin) (`roles/iap.admin`)
- [Agent Registry API Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry?hl=zh-cn#agentregistry.viewer) (`roles/agentregistry.viewer`)
- [Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager?hl=zh-cn#resourcemanager.projectIamAdmin) (`roles/resourcemanager.projectIamAdmin`)
- [Network Security Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/networksecurity?hl=zh-cn#networksecurity.admin) (`roles/networksecurity.admin`)
- [Service Extensions Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceextensions?hl=zh-cn#serviceextensions.admin) (`roles/serviceextensions.admin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 使用 IAP 创建 IAM 允许政策

您可以为以下类型的代理互动定义出站流量政策：

- [智能体到注册表](../../index.md#agent-to-registry)
- [智能体到智能体](../../index.md#agent-to-agent)
- [代理到 MCP 服务器](../../index.md#agent-to-mcp-server)
- [智能体到端点](../../index.md#agent-to-endpoint)

### 创建代理到注册表政策

借助“智能体到注册表”政策，您的智能体可以访问当前项目中 Agent Registry 内的所有智能体、MCP 服务器和端点。

### 控制台

Google Cloud 控制台中，执行以下操作：

1. 选择来源代理和目标注册表。

  1. 在 Google Cloud 控制台中，前往**政策**页面：

     [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
  2. 如需为 Agent Gateway 出站流量添加 IAM UAP，请点击**添加 IAM 政策**。
  3. 如需选择来源代理，请执行以下操作：

    1. 如需选择代理注册表中当前所选项目内的所有代理，请选择**所有代理**。
    2. 如需在当前项目中选择特定代理，请执行以下操作：

      1. 选择**单个代理**。如需查找您的代理，请使用 filter_list **过滤条件**字段进行搜索。
      2. 选择您要向其授予访问权限的来源代理。
      3. 如需选择代理，请点击**确定**。

  4. 在**访问目标**中，点击**注册表**。
  5. 如需创建 IAM 允许政策并将其绑定到注册表，请点击**创建**。

2. 如需创建条件，请执行以下操作：

     在**条件**中，点击**添加条件**。
     在**添加条件**对话框中，执行以下操作：

  1. 在**标题**中，输入条件的名称。
  2. 在**说明**中，输入条件的说明。
  3. 如需使用**条件构建器**添加条件，请执行以下操作：

    1. 在**条件类型**中，从以下选项中选择条件类型：

      1. **名称**：根据所访问资源的名称限制代理访问权限。
      2. **ReadOnly**：智能体访问权限是否仅限于读取数据，这会阻止智能体执行写入操作。
      3. **破坏性**：智能体是否可以执行被视为有害或不可逆的操作，例如删除资源。
      4. **幂等**：是否可以替换代理访问权限。
      5. **开放世界**：智能体是否可以与外部实体的“开放世界”（例如网页搜索工具）进行交互。如果您将此条件设置为“false”，则系统会认为代理互动已结束。

    2. 在**运算符**中，选择布尔运算符。
    3. 在**值**中，选择条件的值。

  4. 如需添加其他条件，请点击**添加其他条件**。
  5. 如需保存条件，请点击**保存**。

### gcloud

如需使用 gcloud CLI 创建代理到注册表出站流量政策，请执行以下操作：

1. 创建包含 IAM 政策的 IAP 政策。

   ```
   {
     "policy": {
       "bindings": [
         {
           "role": "roles/iap.egressor",
           "members": [
             "AGENT_PRINCIPALS"
           ],
           "condition": {
             CONDITION
           }

         }
       ]
     }
   }
   ```

   替换以下内容：

  - `AGENT_PRINCIPALS`：来源代理身份的主账号数组。主账号可以是一个或多个单独主账号 (`principal://...`) 或主账号集 (`principalSet://...`) 的数组，格式如下：

    - **内置智能体身份（Agent Runtime、Gemini Enterprise 或具有智能体身份的 Cloud Run）**：`principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER` - 例如：

      - Agent Runtime（推理引擎）：`principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
      - Gemini Enterprise (Discovery Engine)：`principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
      - Cloud Run（代理身份）：
                    `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

    - **工作负载身份联合（自定义或外部代理）**：`principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT` - 例如 `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

  - `CONDITION`：

    条件参数，格式如下：

    ```
    "condition": {
      "title": "CONDITION_TITLE",
      "description": "CONDITION_DESCRIPTION",
      "expression": "CEL_EXPRESSION"
    }
    ```

    替换以下内容：

    - `CONDITION_TITLE`：条件的标题
    - `CONDITION_DESCRIPTION`：条件的说明
    - `CEL_EXPRESSION`：条件表达式。此表达式必须是有效的 CEL 表达式。其求值结果必须为 `true`，才能允许访问。

2. 在 IAP 中为 Agent Registry 中的所有资源设置 IAM 允许政策：

   ```
   gcloud iap web set-iam-policy agents-iap-policy.json \
       --project=PROJECT_ID \
       --resource-type=agent-registry \
       --region=REGION
   ```

   替换以下内容：

   以下示例展示了代理层次结构的出站流量访问权限：

   ```
   {
   "policy": {
     "bindings": [
       {
         "role": "roles/iap.egressor",
         "members": [
           "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/1234"
         ]
       }
     ]
   }
   }
   ```

  - `PROJECT_ID`：包含资源的项目的项目 ID。或者，您也可以将政策绑定到文件夹或组织，只需分别指定 `--folder` 或 `--organization` 标志即可。
  - `REGION`：资源所在的区域

### Terraform

如需向智能体注册表实例中的所有资源授予出站流量访问权限，请在托管注册表和 Agent Gateway 的项目中配置 `google_iap_agent_registry_iam_member` 资源：

```hcl
resource "google_iap_agent_registry_iam_member" "registry_egress" {
project  = "PROJECT_ID"
location = "REGION"
role     = "roles/iap.egressor"
member   = "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"
}
```

替换以下内容：

- `PROJECT_ID`：托管 Agent Registry 和 Agent Gateway 的项目的 ID
- `REGION`：注册表位置（例如 `us-central1` 或 `global`）
- `ORGANIZATION_ID`：您的组织 ID。
- `AGENT_RUNTIME_PROJECT_NUMBER`：托管代理的项目编号

### 创建代理到代理出站流量政策

### 控制台

如需使用 Google Cloud 控制台定义智能体到智能体出站流量政策，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 如需为 Agent Gateway 出站流量添加 IAM UAP，请点击**添加 IAM 政策**。
3. 如需选择来源代理，请执行以下操作：

  1. 如需选择代理注册表中当前所选项目内的所有代理，请选择**所有代理**。
  2. 如需在当前项目中选择特定代理，请执行以下操作：

    1. 选择**单个代理**。如需查找您的代理，请使用 filter_list **过滤条件**字段进行搜索。
    2. 选择您要向其授予访问权限的来源代理。
    3. 如需选择代理，请点击**确定**。

4. 在**访问目标**中，点击**代理**。
5. 在**选择代理**中，选择您希望源代理访问的目标代理。如需查找代理，请使用过滤条件 filter_list **过滤条件**字段进行搜索。
6. 如需创建 IAM 允许政策并将其绑定到代理，请点击**创建**。

### gcloud

1. 在 JSON 格式的文件中创建 IAM 允许政策。

   ```
   {
     "policy": {
       "bindings": [
         {
           "role": "roles/iap.egressor",
           "members": [
             "AGENT_PRINCIPALS"
           ]
         }
       ]
     }
   }
   ```

   替换以下内容：

  - `AGENT_PRINCIPALS`：来源代理身份的主账号数组。主账号可以是一个或多个单独主账号 (`principal://...`) 或主账号集 (`principalSet://...`) 的数组，格式如下：

    - **内置智能体身份（Agent Runtime、Gemini Enterprise 或具有智能体身份的 Cloud Run）**：`principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER` - 例如：

      - Agent Runtime（推理引擎）：`principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
      - Gemini Enterprise (Discovery Engine)：`principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
      - Cloud Run（代理身份）：
                    `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

    - **工作负载身份联合（自定义或外部代理）**：`principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT` - 例如 `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

2. 将 IAM 政策绑定到 IAP。

   ```
   gcloud iap web set-iam-policy agents-iap-policy.json \
       --project=PROJECT_ID \
       --resource-type=agent-registry \
       --agent=AGENT_ID \
       --region=REGION
   ```

   替换以下内容：

  - `PROJECT_ID`：包含资源的项目的项目 ID。或者，您也可以将政策绑定到文件夹或组织，只需分别指定 `--folder` 或 `--organization` 标志即可。
  - `AGENT_ID`：代理的 ID
  - `REGION`：资源所在的区域

### Terraform

如需向特定注册代理授予出站流量访问权限，请配置 `google_iap_agent_registry_agent_iam_member` 资源：

```hcl
resource "google_iap_agent_registry_agent_iam_member" "agent_egress" {
project  = "PROJECT_ID"
location = "REGION"
agent_id = "AGENT_ID"
role     = "roles/iap.egressor"
member   = "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"
}
```

替换以下内容：

- `PROJECT_ID`：托管代理注册表的项目的 ID
- `REGION`：注册表位置
- `AGENT_ID`：目标注册代理的 ID
- `ORGANIZATION_ID`：您的组织 ID。
- `AGENT_RUNTIME_PROJECT_NUMBER`：调用代理的项目编号

### 创建智能体到 MCP 服务器的出站流量政策

### 控制台

如需使用Google Cloud 控制台定义代理到 MCP 服务器的出站流量政策，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 如需为 Agent Gateway 出站流量添加 IAM UAP，请点击**添加 IAM 政策**。
3. 如需选择来源代理，请执行以下操作：

  1. 如需选择代理注册表中当前所选项目内的所有代理，请选择**所有代理**。
  2. 如需在当前项目中选择特定代理，请执行以下操作：

    1. 选择**单个代理**。如需查找您的代理，请使用 filter_list **过滤条件**字段进行搜索。
    2. 选择您要向其授予访问权限的来源代理。
    3. 如需选择代理，请点击**确定**。

4. 在**访问目标**中，点击 **MCP 服务器**。
5. 在**选择 MCP 服务器**中，选择您希望来源智能体访问的目标 MCP 服务器。如需查找 MCP 服务器，请使用过滤条件 filter_list **过滤条件**字段进行搜索。
6. 如需创建 IAM 允许政策并将其绑定到 MCP 服务器，请点击**创建**。

1. 创建条件：

   在**条件**中，点击**添加条件**。
    在**添加条件**对话框中，执行以下操作：

  1. 在**标题**中，输入条件的名称。
  2. 在**说明**中，输入条件的说明。
  3. 如需使用**条件构建器**添加条件，请执行以下操作：

    1. 在**条件类型**中，从以下选项中选择条件类型：

      1. **名称**：根据所访问资源的名称限制代理访问权限。
      2. **ReadOnly**：智能体访问权限是否仅限于读取数据，这会阻止智能体执行写入操作。
      3. **破坏性**：智能体是否可以执行被视为有害或不可逆的操作，例如删除资源。
      4. **幂等**：是否可以替换代理访问权限。
      5. **开放世界**：智能体是否可以与外部实体的“开放世界”（例如网页搜索工具）进行交互。如果您将此条件设置为“false”，则系统会认为代理互动已结束。

    2. 在**运算符**中，选择布尔运算符。
    3. 在**值**中，选择条件的值。

  4. 如需添加其他条件，请点击**添加其他条件**。
  5. 如需保存条件，请点击**保存**。

### gcloud

如需使用 gcloud CLI 创建代理到 MCP 服务器的出站流量政策，请执行以下操作：

1. 在 JSON 格式的文件中创建 IAM 允许政策。

   ```
   {
     "policy": {
       "bindings": [
         {
           "role": "roles/iap.egressor",
           "members": [
             "AGENT_PRINCIPALS"
           ],
           "condition": {
             CONDITION
           }

         }
       ]
     }
   }
   ```

   替换以下内容：

  - `AGENT_PRINCIPALS`：来源代理身份的主账号数组。主账号可以是一个或多个单独主账号 (`principal://...`) 或主账号集 (`principalSet://...`) 的数组，格式如下：

    - **内置智能体身份（Agent Runtime、Gemini Enterprise 或具有智能体身份的 Cloud Run）**：`principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER` - 例如：

      - Agent Runtime（推理引擎）：`principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
      - Gemini Enterprise (Discovery Engine)：`principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
      - Cloud Run（代理身份）：
                    `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

    - **工作负载身份联合（自定义或外部代理）**：`principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT` - 例如 `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

  - `CONDITION`：

    条件参数，格式如下：

    ```
    "condition": {
      "title": "CONDITION_TITLE",
      "description": "CONDITION_DESCRIPTION",
      "expression": "CEL_EXPRESSION"
    }
    ```

    替换以下内容：

    - `CONDITION_TITLE`：条件的标题
    - `CONDITION_DESCRIPTION`：条件的说明
    - `CEL_EXPRESSION`：条件表达式。此表达式必须是有效的 CEL 表达式。其求值结果必须为 `true`，才能允许访问。

2. 将 IAM 政策绑定到 IAP。

   ```
   gcloud iap web set-iam-policy agents-iap-policy.json \
       --project=PROJECT_ID \
       --resource-type=agent-registry \
       --mcp-server=MCP_SERVER_ID \\
       --region=REGION
   ```

   替换以下内容：

   以下示例展示了一项 IAM 允许政策，该政策允许智能体使用 `MCP` 授权类型对名为 `GitHubTool` 的工具进行只读访问。

   ```
   {
   "policy": {
     "bindings": [
       {
         "role": "roles/iap.egressor",
         "members": [
           "principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-pool.svc.id.goog/subject/ns/default/sa/my-ae-agent"
         ],
         "condition": {
           "title": "Allow AE Agent Read-Only Egress to GitHub MCP server",
           "expression": "api.getAttribute('iap.googleapis.com/mcp.toolName', '') == 'GitHubTool' && api.getAttribute('iap.googleapis.com/mcp.tool.isReadOnly', false) == true && api.getAttribute('iap.googleapis.com/request.auth.type', '') == 'MCP'"
         }
       }
     ]
   }
   }
   ```

  - `PROJECT_ID`：包含资源的项目的项目 ID。或者，您也可以将政策绑定到文件夹或组织，只需分别指定 `--folder` 或 `--organization` 标志即可。
  - `MCP_SERVER_ID`：MCP 服务器的 ID
  - `REGION`：资源所在的区域

### Terraform

如需向已注册的 MCP 服务器及其工具授予条件性出站流量访问权限，请配置 `google_iap_agent_registry_mcp_server_iam_member` 资源：

```hcl
resource "google_iap_agent_registry_mcp_server_iam_member" "mcp_egress" {
project       = "PROJECT_ID"
location      = "REGION"
mcp_server_id = "MCP_SERVER_ID"
role          = "roles/iap.egressor"
member        = "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"

condition {
  title      = "Allow read-only MCP tool access"
  expression = "api.getAttribute('iap.googleapis.com/mcp.toolName', '') == 'TOOL_NAME' && api.getAttribute('iap.googleapis.com/mcp.tool.isReadOnly', false) == true"
}
}
```

替换以下内容：

- `PROJECT_ID`：托管代理注册表的项目的 ID
- `REGION`：注册数据库位置（对于 Google 管理的远程 MCP 服务器，请使用 `global`）
- `MCP_SERVER_ID`：已注册的 MCP 服务器的 ID
- `ORGANIZATION_ID`：您的组织 ID。
- `AGENT_RUNTIME_PROJECT_NUMBER`：调用代理的项目编号
- `TOOL_NAME`：允许的 MCP 工具的名称

### 创建代理到端点出站流量政策

### 控制台

如需使用Google Cloud 控制台定义代理到端点出站流量政策，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 如需为 Agent Gateway 出站流量添加 IAM UAP，请点击**添加 IAM 政策**。
3. 如需选择来源代理，请执行以下操作：

  1. 如需选择代理注册表中当前所选项目内的所有代理，请选择**所有代理**。
  2. 如需在当前项目中选择特定代理，请执行以下操作：

    1. 选择**单个代理**。如需查找您的代理，请使用 filter_list **过滤条件**字段进行搜索。
    2. 选择您要向其授予访问权限的来源代理。
    3. 如需选择代理，请点击**确定**。

4. 在**访问目标**中，点击**端点**。
5. 在**选择端点**中，选择您希望源代理访问的目标端点。如需查找端点，请使用过滤条件 filter_list **过滤条件**字段进行搜索。
6. 如需创建 IAM 允许政策并将其绑定到端点，请点击**创建**。

1. 创建条件：

   在**条件**中，点击**添加条件**。
    在**添加条件**对话框中，执行以下操作：

  1. 在**标题**中，输入条件的名称。
  2. 在**说明**中，输入条件的说明。
  3. 如需使用**条件构建器**添加条件，请执行以下操作：

    1. 在**条件类型**中，从以下选项中选择条件类型：

      1. **名称**：根据所访问资源的名称限制代理访问权限。
      2. **ReadOnly**：智能体访问权限是否仅限于读取数据，这会阻止智能体执行写入操作。
      3. **破坏性**：智能体是否可以执行被视为有害或不可逆的操作，例如删除资源。
      4. **幂等**：是否可以替换代理访问权限。
      5. **开放世界**：智能体是否可以与外部实体的“开放世界”（例如网页搜索工具）进行交互。如果您将此条件设置为“false”，则系统会认为代理互动已结束。

    2. 在**运算符**中，选择布尔运算符。
    3. 在**值**中，选择条件的值。

  4. 如需添加其他条件，请点击**添加其他条件**。
  5. 如需保存条件，请点击**保存**。

### gcloud

1. 在 JSON 格式的文件中创建 IAM 允许政策。

   ```
   {
     "policy": {
       "bindings": [
         {
           "role": "roles/iap.egressor",
           "members": [
             "AGENT_PRINCIPALS"
           ]
         }
       ]
     }
   }
   ```

   替换以下内容：

  - `AGENT_PRINCIPALS`：来源代理身份的主账号数组。主账号可以是一个或多个单独主账号 (`principal://...`) 或主账号集 (`principalSet://...`) 的数组，格式如下：

    - **内置智能体身份（Agent Runtime、Gemini Enterprise 或具有智能体身份的 Cloud Run）**：`principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER` - 例如：

      - Agent Runtime（推理引擎）：`principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
      - Gemini Enterprise (Discovery Engine)：`principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
      - Cloud Run（代理身份）：
                    `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

    - **工作负载身份联合（自定义或外部代理）**：`principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT` - 例如 `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

2. 将 IAM 政策绑定到 IAP。

   ```
   gcloud iap web set-iam-policy agents-iap-policy.json \
       --project=PROJECT_ID \
       --resource-type=agent-registry \
       --endpoint=ENDPOINT_ID \
       --region=REGION
   ```

   替换以下内容：

  - `PROJECT_ID`：包含资源的项目的项目 ID。或者，您也可以将政策绑定到文件夹或组织，只需分别指定 `--folder` 或 `--organization` 标志即可。
  - `ENDPOINT_ID`：端点的 ID
  - `REGION`：资源所在的区域

### Terraform

如需向特定已注册端点授予出站流量访问权限，请配置 `google_iap_agent_registry_endpoint_iam_member` 资源：

```hcl
resource "google_iap_agent_registry_endpoint_iam_member" "endpoint_egress" {
project     = "PROJECT_ID"
location    = "REGION"
endpoint_id = "ENDPOINT_ID"
role        = "roles/iap.egressor"
member      = "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"
}
```

替换以下内容：

- `PROJECT_ID`：托管代理注册表的项目的 ID
- `REGION`：注册表位置
- `ENDPOINT_ID`：已注册端点的 ID
- `ORGANIZATION_ID`：您的组织 ID。
- `AGENT_RUNTIME_PROJECT_NUMBER`：调用代理的项目编号

## 使用 IAP 对 Cloud Run MCP 服务器进行身份验证

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

如需为在 Cloud Run 上部署的 MCP 服务器配置基于 IAP 的身份验证，请执行以下操作：

1. 在 Cloud Run 上启用 IAP。
2. 向 IAP 服务代理授予 Invoker 角色：

   ```
   gcloud run services add-iam-policy-binding SERVICE_NAME \
       --member='serviceAccount:service-PROJECT_NUMBER@gcp-sa-iap.iam.gserviceaccount.com' \
       --role='roles/run.invoker'
   ```

   替换以下内容：

  - `SERVICE_NAME`：服务名称
  - `PROJECT_NUMBER`：项目编号

3. 为新的或现有的 Cloud Run 服务启用 IAP。

   ### 新建服务

   如需部署新服务，请运行以下命令：

   ```
   gcloud run deploy SERVICE_NAME \
     --image=CONTAINER_IMAGE \
     --region=REGION \
     --project=PROJECT_ID \
     --allow-unauthenticated \
     --iap \
     --functional-type=mcp-server
   ```

   替换以下内容：

   - `SERVICE_NAME`：服务名称。
   - `CONTAINER_IMAGE`：您的容器映像。
   - `REGION`：您在其中部署服务的区域。
   - `PROJECT_ID`：已启用 Cloud Run 的项目的 ID。

   ### 现有服务

   如需更新现有服务，请运行以下命令：

   ```
   gcloud run services update SERVICE_NAME \
     --region=REGION \
     --iap \
     --functional-type=mcp-server
   ```

   替换以下内容：

   - `SERVICE_NAME`：服务名称。
   - `REGION`：区域。
4. 创建和配置 OAuth 客户端。

   按照[共享 OAuth 客户端以进行程序化访问](https://docs.cloud.google.com/iap/docs/sharing-oauth-clients?hl=zh-cn)中的说明注册 OAuth 客户端的通用客户端 ID，以便与 IAP 搭配使用。

   请务必记录您在完成此步骤时获得的以下值：

  - OAuth 客户端 ID
  - OAuth 客户端密钥
  - 重定向 URI

5. 通过修改位于 Gemini 主目录 (`~/.gemini/`) 中的 `settings.json` 文件，配置客户端（例如 Gemini CLI）或智能体，以连接到已部署的 MCP 服务器。

   以下是 `settings.json` 模板：

   ```
   {
     "mcpServers": {
       "my_mcp_server": {
         "httpUrl": "https://SERVICE_URL",
         "oauth": {
           "enabled": "true",
           "clientId": "OAUTH_CLIENT_ID",
           "clientSecret": "OAUTH_CLIENT_SECRET",
           "scopes": [ "email", "openid" ],
           "redirectUri": "REDIRECT_URI"
         }
       }
     }
   }
   ```

   替换以下内容：

  - `SERVICE_URL`：您的 Cloud Run 服务网址。
  - `OAUTH_CLIENT_ID`：第 2 步中的客户端 ID。
  - `OAUTH_CLIENT_SECRET`：第 2 步中的客户端密钥。
  - `REDIRECT_URI`：重定向 URI，必须与第 2 步中的 URI 一致。

6. 测试您是否可以连接到 MCP 服务器。

## 后续步骤

        概览

### [Agent Gateway 概览](../gateways/agent-gateway-overview.md)

简要了解 Agent Gateway。

        指南

### [配置内容和业务政策](configure-semantic-governance.md)

了解如何配置内容和业务政策。

        指南

### [测试政策](../gateways/set-up-agent-gateway.md#config-agent-to-anywhere)

了解如何测试政策。
