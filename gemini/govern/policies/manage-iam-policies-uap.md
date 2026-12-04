---
title: "管理 IAM 统一访问权限政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap?hl=zh-cn
---

您可以使用 Google Cloud 控制台、Google Cloud CLI 或 REST API 在 Google Cloud 中创建、列出、查看、更新和删除 Identity and Access Management (IAM) Unified Access Policies (UAP) 和政策绑定。

Agent Gateway 使用 Identity-Aware Proxy (IAP) 在智能体、MCP 服务器和端点中强制执行这些出站流量政策。如需简要了解政策的运作方式，请参阅 [IAM UAP 概览](iam-overview-uap.md)。如需查看详细的规则示例和 CEL 属性，请参阅[创建 IAM UAP](configure-iam-policies-uap.md)。

## 所需的角色

如需获得管理 UAP 和政策绑定所需的权限，请让管理员向您授予项目的以下 IAM 角色：

- 查看 UAP：[Access Policy Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.accessPolicyViewer) (`roles/iam.accessPolicyViewer`)
- 创建、更新和删除 UAP 及绑定：[Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.accessPolicyAdmin) (`roles/iam.accessPolicyAdmin`)
- 查看或管理项目中的政策绑定：[Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager?hl=zh-cn#resourcemanager.projectIamAdmin) (`roles/resourcemanager.projectIamAdmin`)
- 查看或管理 Agent Gateway 实例上的政策绑定：[Network Services Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/networkservices?hl=zh-cn#networkservices.admin) (`roles/networkservices.admin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建 UAP

UAP 包含一条或多条允许或拒绝规则。在政策生效之前，您必须[将其绑定到目标资源](../../index.md#bind-policy)。

如需详细了解如何创建 UAP，请参阅[创建 IAM UAP](configure-iam-policies-uap.md)。

### 控制台

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 在项目选择器中，选择包含将使用 UAP 的 Agent Gateway 的项目。
3. 如需为 Agent Gateway 出站流量添加 IAM UAP，请点击 add **创建**。
4. 在**政策详情**窗格中，执行以下操作：

  1. 点击**政策**字段。
  2. 在下拉列表中，选择**创建新政策**。
  3. 在**政策名称**字段中，输入政策的描述性名称。
  4. 在**添加规则**中，配置允许或拒绝规则以及 CEL 条件。如需了解 UAP 配置步骤和示例，请参阅[创建 IAM UAP](configure-iam-policies-uap.md)。
  5. 如需保存规则，请点击**保存**。

5. 如需创建政策，请点击**创建**。

### gcloud

如需使用 gcloud CLI 创建 UAP，请在 JSON 文件中定义政策规则，然后运行 `create` 命令：

```
gcloud iam access-policies create POLICY_NAME \
    --details-rules=POLICY_FILE \
    --project=PROJECT_ID \
    --location=global
```

替换以下内容：

- `POLICY_NAME`：政策的名称
- `POLICY_FILE`：政策文件的路径，例如 `my-policy.json`
- `PROJECT_ID`：包含政策的项目 ID

### API

如需使用 REST API 创建 UAP，请向 `accessPolicies` 端点发出 `POST` 请求：

```
curl -X POST \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "details": {
    "rules": [
      {
        "description": "RULE_DESCRIPTION",
        "effect": "ALLOW",
        "principals": [
          "principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME"
        ],
        "operation": {
          "permissions": [
            "iap.resources.egressViaIAP"
          ]
        },
        "conditions": {
          "iap.googleapis.com": {
            "expression": "CEL_EXPRESSION"
          }
        }
      }
    ]
  }
}'
```

替换以下内容：

- `PROJECT_ID`：您的项目 ID
- `POLICY_NAME`：新政策的 ID
- `PROJECT_NUMBER`：项目编号
- `LOCATION`：智能体位置
- `AGENT_NAME`：源代理 ID
- `CEL_EXPRESSION`：您的 CEL 条件表达式

## 将政策绑定到目标资源

如需强制执行 UAP，请将其绑定到目标资源范围，例如项目或 Agent Gateway 实例。

### 控制台

保存政策后，该政策会自动绑定到项目。

### gcloud

如需使用 gcloud CLI 将 UAP 绑定到目标资源，请运行以下命令：

```
gcloud iam policy-bindings create BINDING_NAME \
    --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
    --target-resource="TARGET_RESOURCE" \
    --project=PROJECT_ID \
    --location=global
```

替换以下内容：

- `BINDING_NAME`：政策绑定的名称，例如 `my-policy-binding`
- `PROJECT_ID`：您的 Google Cloud 项目 ID，例如 `my-project`
- `POLICY_NAME`：UAP 的名称，例如 `my-access-policy`
- `TARGET_RESOURCE`：绑定目标的完整资源 URI，格式如下：

  - **项目**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID` - 例如 `//cloudresourcemanager.googleapis.com/projects/my-project`
  - **Agent Gateway**：`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME` - 例如 `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

    替换以下内容：

    - `LOCATION`：Agent Gateway 实例的位置，例如 `us-central1`
    - `GATEWAY_NAME`：Agent Gateway 实例的名称，例如 `my-agent-gateway`

### API

如需使用 REST API 将 UAP 绑定到目标资源，请向 `policyBindings` 端点发出 `POST` 请求：

```
curl -X POST \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings?policyBindingId=BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "policy": "projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME",
  "target": {
    "resource": "TARGET_RESOURCE"
  }
}'
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID，例如 `my-project`
- `BINDING_NAME`：政策绑定的名称，例如 `my-policy-binding`
- `POLICY_NAME`：UAP 的名称，例如 `my-access-policy`
- `TARGET_RESOURCE`：绑定目标的完整资源 URI，格式如下：
- **项目**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID` - 例如 `//cloudresourcemanager.googleapis.com/projects/my-project`
- **Agent Gateway**：`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME` - 例如 `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  替换以下内容：

  - `LOCATION`：Agent Gateway 实例的位置，例如 `us-central1`
  - `GATEWAY_NAME`：Agent Gateway 实例的名称，例如 `my-agent-gateway`

## 列出政策和政策绑定

您可以列出项目中的所有 UAP，也可以列出附加到目标资源的所有政策绑定。

### 列出 UAP

### 控制台

1. 在 Google Cloud 控制台中，前往**政策**页面。
2. 在项目中创建的所有 UAP 都会显示在**Unified Access Policies**标签页的列表中。

### gcloud

如需列出项目中的 UAP，请运行以下命令：

```
gcloud iam access-policies list \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 列出 UAP，请向 `accessPolicies` 端点发出 `GET` 请求：

```
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### 列出政策绑定

### 控制台

由于通过控制台管理的政策会自动绑定到项目，因此您必须使用 gcloud CLI 或 REST API 查看政策绑定。

### gcloud

如需列出项目中的政策绑定，请运行以下命令：

```
gcloud iam policy-bindings list \
  --project=PROJECT_ID \
  --location=global
```

如需按特定目标资源过滤政策绑定，请运行 `search-target-policy-bindings` 命令：

```
gcloud iam policy-bindings search-target-policy-bindings \
  --target="TARGET_RESOURCE" \
  --project=PROJECT_ID \
  --location=global
```

替换以下内容：

- `TARGET_RESOURCE`：目标资源的完整资源 URI，例如项目的 `//cloudresourcemanager.googleapis.com/projects/my-project`，或 Agent Gateway 实例的 `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`
- `PROJECT_ID`：您的 Google Cloud 项目 ID，例如 `my-project`

### API

如需使用 REST API 列出政策绑定，请向 `policyBindings` 端点发出 `GET` 请求：

```
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 描述政策或政策绑定

您可以检索特定 UAP 或政策绑定的详细配置和规则。

### 描述 UAP

### 控制台

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 在项目选择器中，选择包含将使用 UAP 的 Agent Gateway 的项目。
3. 在“UAP”标签页的**代理政策**表中，找到要描述的政策。
4. 在政策对应的行中，点击 more_vert **更多操作**，然后点击**查看规则**。

### gcloud

如需描述特定 UAP，请运行以下命令：

```
gcloud iam access-policies describe POLICY_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 检索特定 UAP，请发出 `GET` 请求：

```
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### 描述政策绑定

### 控制台

由于通过控制台管理的政策会自动绑定到项目，因此您必须使用 gcloud CLI 或 REST API 查看政策绑定。

### gcloud

如需描述特定政策绑定，请运行以下命令：

```
gcloud iam policy-bindings describe BINDING_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 检索特定政策绑定，请发出 `GET` 请求：

```
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 更新政策和政策绑定

您可以更新现有 UAP 中的规则，也可以更新政策绑定引用的目标或政策。

### 更新 UAP

### 控制台

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 在项目选择器中，选择包含将使用 UAP 的 Agent Gateway 的项目。
3. 在 UAP
    标签页的**代理政策**表中，找到要修改的政策行。
4. 点击 more_vert **更多操作**，然后点击**修改规则**。
5. 修改规则、效果、主账号或 CEL 条件。
6. 点击**保存**。

### gcloud

如需使用 gcloud CLI 更新现有 UAP，请将修改后的规则保存到 JSON 文件中，然后运行以下命令：

```
gcloud iam access-policies update POLICY_NAME \
  --details-rules=POLICY_FILE.json \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 更新 UAP，请向 UAP 端点发出 `PATCH` 请求：

```
curl -X PATCH \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME?updateMask=details" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "details": {
    "rules": [
      {
        "description": "RULE_DESCRIPTION",
        "effect": "ALLOW",
        "principals": [
          "principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME"
        ],
        "operation": {
          "permissions": [
            "iap.resources.egressViaIAP"
          ]
        }
      }
    ]
  }
}'
```

### 更新政策绑定

### 控制台

如需更新政策绑定，您必须使用 gcloud CLI 或 REST API。

### gcloud

如需更新政策绑定以引用其他政策或目标，请运行以下命令：

```
gcloud iam policy-bindings update BINDING_NAME \
  --policy="projects/PROJECT_ID/locations/global/accessPolicies/NEW_POLICY_NAME" \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 更新政策绑定，请发出 `PATCH` 请求：

```
curl -X PATCH \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME?updateMask=policy" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "policy": "projects/PROJECT_ID/locations/global/accessPolicies/NEW_POLICY_NAME"
}'
```

## 删除政策和政策绑定

> **注意：**您必须先删除引用 UAP 的所有政策绑定，然后才能删除该 UAP。

### 删除政策绑定

### 控制台

如需删除政策绑定，您必须使用 gcloud CLI 或 REST API。

### gcloud

如需删除政策绑定，请运行以下命令：

```
gcloud iam policy-bindings delete BINDING_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 删除政策绑定，请发出 `DELETE` 请求：

```
curl -X DELETE \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### 删除 UAP

### 控制台

如需删除 UAP，您必须删除该政策中的所有规则。

1. 在 Google Cloud 控制台中，前往**政策**页面：

   [前往“政策”](https://console.cloud.google.com/agent-platform/policies/iam?hl=zh-cn)
2. 在项目选择器中，选择包含将使用 UAP 的 Agent Gateway 的项目。
3. 在**Unified Access Policies**标签页的**代理政策**表中，过滤 filter_list **过滤条件**或找到要删除的政策。
4. 点击 more_vert **更多操作**，然后点击**删除规则**。

### gcloud

如需在删除 UAP 的绑定后删除 UAP，请运行以下命令：

```
gcloud iam access-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如需使用 REST API 删除 UAP，请发出 `DELETE` 请求：

```
curl -X DELETE \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 后续步骤

- [UAP 的 CEL 属性](cel-attributes-uap.md)
- [创建 IAM UAP](configure-iam-policies-uap.md)
- [排查 IAM UAP 问题](../../troubleshooting/troubleshoot-iam-policies-uap.md)
- [在“代理到任意目的地”（出站流量）模式下配置 Agent Gateway](../gateways/set-up-agent-gateway.md#config-agent-to-anywhere)
- [Agent Gateway 概览](../gateways/agent-gateway-overview.md)
