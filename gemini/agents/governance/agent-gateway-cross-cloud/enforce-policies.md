---
title: "强制执行跨云治理政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies?hl=zh-cn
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

> **申请访问权限：**
> Agent Gateway for 跨云 现已推出有限预览版。如需使用此功能，请填写[访问权限申请表单](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform?hl=zh-cn)。

本指南介绍了在[部署和注册跨云智能体](deploy-agents.md)后，如何使用 Gemini Enterprise Agent Platform 为跨云智能体强制执行治理政策。

## 强制执行集中式云政策

您可以将云端管理的 [Model Armor](../../../govern/configure-model-armor.md) 模板和 Identity-Aware Proxy (IAP) 政策绑定到本地 [Agent Gateway](../../../govern/gateways/agent-gateway-overview.md)，以实现跨云代理，从而强制执行集中式安全和访问政策。您可以在 Google Cloud中定义政策，然后在集群中创建 `GCPExtensionBinding` 自定义资源，以告知代理哪些服务会评估其流量。

您可以绑定以下服务：

- **Model Armor**：过滤提示和回答，以防范提示注入、越狱尝试和有害内容。如需了解详情，请参阅[配置 Model Armor](../../../index.md#configure-model-armor)。
- **IAP**：通过评估 IAM 允许政策，授权智能体访问工具，例如 Model Context Protocol (MCP) 服务器。如需了解详情，请参阅[配置 IAP](../../../index.md#configure-iap)。

### 确定智能体主体

IAP 政策通过代理的[代理身份](../../../govern/agent-identity-overview.md)来识别代理。代理会为每个请求获取此身份，而 IAP 会根据此身份评估您的政策。Model Armor 绑定不使用智能体主体。代理工作负载的主账号标识符采用以下格式：

```
principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/agentplatformhybrid/projects/PROJECT_NUMBER/locations/LOCATION/clusters/CLUSTER_NAME/namespaces/AGENT_NAMESPACE/serviceaccounts/KSA_NAME
```

如果您的项目未与组织关联，并且您在[安装控制平面 Helm 图表](setup.md#install-control-plane)时省略了 `gcp.orgId` 值，则主账号标识符会使用您的项目编号，而不是组织 ID：

```
principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/agentplatformhybrid/projects/PROJECT_NUMBER/locations/LOCATION/clusters/CLUSTER_NAME/namespaces/AGENT_NAMESPACE/serviceaccounts/KSA_NAME
```

如需将政策应用于多个代理，请使用以下主账号集之一：

- 您组织中的所有跨云代理：
  `principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platform/agentplatformhybrid`
- 项目中的所有跨云代理：`principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/agentplatformhybrid/projects/PROJECT_NUMBER`

如果您因项目未与组织关联而省略了 `gcp.orgId`，则组织级主账号集不适用。而是使用以下主账号集将政策应用于项目中的所有跨云代理：

- 项目中的所有跨云代理（无组织）：`principalSet://agents.global.proj-PROJECT_NUMBER.system.id.goog/attribute.platformContainer/agentplatformhybrid/projects/PROJECT_NUMBER`

替换以下内容：

- `ORGANIZATION_ID`：您的 Google Cloud组织的 ID。仅当您在安装控制平面 Helm 图表时设置了 `gcp.orgId` 时，才使用此值。
- `PROJECT_NUMBER`：您的 Google Cloud 项目编号。
- `LOCATION`：您[注册集群](setup.md#register-cluster)的区域。
- `CLUSTER_NAME`：[已注册集群](setup.md#register-cluster)的名称。
- `AGENT_NAMESPACE`：代理工作负载的命名空间。
- `KSA_NAME`：代理工作负载使用的 Kubernetes 服务账号的名称。

### 配置 Model Armor

如需使用 Model Armor 筛查流向大语言模型 (LLM) 的代理流量，请执行以下操作：

1. 创建 Model Armor 模板，用于定义过滤条件设置。例如，以下命令会创建一个模板，该模板可启用提示词注入和越狱检测以及基本内容过滤：

   ```
   gcloud model-armor templates create TEMPLATE_ID \
       --project=PROJECT_ID \
       --location=LOCATION \
       --pi-and-jailbreak-filter-settings-enforcement=enabled \
       --pi-and-jailbreak-filter-settings-confidence-level=HIGH \
       --basic-config-filter-enforcement=enabled
   ```

   替换以下内容：

   如需了解所有可用的过滤条件设置，请参阅[创建和管理模板](https://docs.cloud.google.com/model-armor/manage-templates?hl=zh-cn)。

  - `TEMPLATE_ID`：模板的名称。
  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `LOCATION`：模板所在的区域，例如 `us-central1`。模板必须位于您[注册集群](setup.md#register-cluster)的同一区域。不支持其他区域中的 Model Armor 模板。

2. 将以下清单保存为 `model-armor-binding.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPExtensionBinding
   metadata:
     name: BINDING_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     targetRefs:
     - group: networkservices.googleapis.com
       kind: GCPAgentGateway
       name: GATEWAY_NAME
     producerExtension: "modelarmor.LOCATION.rep.googleapis.com"
     producerMetadata:
       model_armor_settings: '[{"request_template_id":"projects/PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID","response_template_id":"projects/PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"}]'
     failOpen: false
   ```

   替换以下内容：

   该绑定包含以下字段：

   由于提供的示例绑定未指定 `matchConditions`，Model Armor 会过滤通过网关的所有出站流量。如需将 Model Armor 的作用域限定为特定端点（例如，当同一网关还路由 MCP 或 Agent2Agent [A2A] 流量时），请将 `matchConditions` 添加到绑定的 `spec` 字段：

   ```
   spec:
     matchConditions:
     - to:
         destination:
           hosts:
           - exact: "DESTINATION_HOST"
           paths:
           - prefix: "PATH_PREFIX"
   ```

   替换以下内容：

   如果请求至少满足一个条件，Model Armor 就会对其进行筛查。在 `destination` 中，请求必须与您设置的每个字段中的条目匹配。每个主机或路径条目只能采用 `exact`、`prefix`、`suffix` 或 `contains` 中的一个。您最多可以指定 5 个条件。

  - `BINDING_NAME`：绑定的名称。
  - `GATEWAY_NAMESPACE`：您的 `GCPAgentGateway` 资源的命名空间。
  - `GATEWAY_NAME`：您[在设置期间创建](setup.md#create-gateway)的 `GCPAgentGateway` 资源的名称。
  - `LOCATION`：Model Armor 模板所在的区域，即您[注册集群](setup.md#register-cluster)的区域。
  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `TEMPLATE_ID`：Model Armor 模板的 ID。

  - `targetRefs`：强制执行政策的 `GCPAgentGateway` 资源。
  - `producerExtension`：由 Google 管理的 Model Armor 服务扩展。
  - `producerMetadata.model_armor_settings`：一个 JSON 数组，以字符串形式传递，其中包含指定代理用于屏蔽请求 (`request_template_id`) 和响应 (`response_template_id`) 的 Model Armor 模板的对象。
  - `failOpen`：Model Armor 无法筛查请求时的行为。如果为 `false`，则请求会被屏蔽。如果为 `true`，则请求会在不进行屏蔽的情况下转发。我们建议使用 `false`。

    > **注意：**在有限预览版期间，如果代理无法访问Google Cloud（例如，在网络分区或区域服务中断期间），则 `failOpen: true` 不适用。在这种情况下，代理始终会屏蔽请求并返回错误，例如 HTTP `403` 或 `500`。同样，如果绑定引用了不存在的 Model Armor 模板，则即使 `failOpen` 为 `true`，代理也会返回 HTTP `404` 错误。

  - `DESTINATION_HOST`：要屏蔽的 LLM 端点的主机名。
  - `PATH_PREFIX`：要屏蔽的请求路径前缀。

3. 应用清单：

   ```
   kubectl apply -f model-armor-binding.yaml
   ```
4. 等待绑定协调：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpextensionbinding/BINDING_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

### 配置 IAP

IAP 充当集中式政策决策点，根据 IAM 访问政策授权代理对工具的请求。开始之前，请确保目标 MCP 服务器已在 [Agent Registry](../../../govern/agent-registry.md) 中注册。

如需使用 IAP 授权智能体访问 MCP 服务器，请执行以下操作：

1. 将以下访问权限政策规则保存为 `iap-rules.json`。该规则允许代理调用 MCP 服务器上的特定工具。它使用通用表达式语言 (CEL) 条件来限制代理可以调用的工具：

   ```
   [
     {
       "description": "Allow agent to call specific MCP tools",
       "effect": "ALLOW",
       "principals": [
         "AGENT_PRINCIPAL"
       ],
       "operation": {
         "permissions": [
           "iap.googleapis.com/resources.egressViaIAP"
         ]
       },
       "conditions": {
         "iap.googleapis.com": {
           "title": "Allow only specific MCP tools",
           "expression": "destination.agent_registry.mcp_server.name == 'MCP_SERVER_ID' && destination.agent_registry.mcp_server.tool.name in ['TOOL_NAME_1', 'TOOL_NAME_2']"
         }
       }
     }
   ]
   ```

   替换以下内容：

   该条件使用以下属性：

   如需详细了解访问权限政策规则和条件，请参阅[创建 IAM 访问权限政策](../../../govern/policies/configure-iam-policies-uap.md)。

  - `AGENT_PRINCIPAL`：代理工作负载的[主账号标识符](../../../index.md#identify-agent-principal)。
  - `MCP_SERVER_ID`：Agent Registry 中 MCP 服务器的 ID。
  - `TOOL_NAME_1`、`TOOL_NAME_2`：智能体可以调用的 MCP 工具的名称。

  - `destination.agent_registry.mcp_server.name`：Agent Registry 中目标 MCP 服务器的 ID。
  - `destination.agent_registry.mcp_server.tool.name`：目标工具的名称。

2. 创建访问权限政策并将其绑定到您的项目：

   ```
   gcloud beta iam access-policies create POLICY_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="POLICY_DISPLAY_NAME" \
       --details-rules=iap-rules.json

   gcloud beta iam policy-bindings create POLICY_BINDING_ID \
       --project=PROJECT_ID \
       --location=global \
       --policy-kind=access \
       --policy=projects/PROJECT_ID/locations/global/accessPolicies/POLICY_ID \
       --target-resource=//cloudresourcemanager.googleapis.com/projects/PROJECT_ID
   ```

   替换以下内容：

  - `POLICY_ID`：访问权限政策的名称。
  - `PROJECT_ID`：您的 Google Cloud 项目 ID。
  - `POLICY_DISPLAY_NAME`：访问权限政策的显示名称。
  - `POLICY_BINDING_ID`：政策绑定的名称。

3. 将以下清单保存为 `iap-binding.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPExtensionBinding
   metadata:
     name: BINDING_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     targetRefs:
     - group: networkservices.googleapis.com
       kind: GCPAgentGateway
       name: GATEWAY_NAME
     producerExtension: "iap.googleapis.com"
     failOpen: false
   ```

   替换以下内容：

   当 IAP 无法评估请求时，`failOpen: false` 设置会阻止请求。如果代理无法访问Google Cloud，则无论 `failOpen` 设置如何，它都会始终屏蔽请求。由于绑定未指定 `matchConditions`，因此 IAP 会评估通过网关的所有出站流量。如需将 IAP 的范围限定为特定端点（例如，当同一网关还路由 LLM 或 A2A 流量时），请将 `matchConditions` 添加到绑定的 `spec` 字段：

   ```
   spec:
     matchConditions:
     - to:
         destination:
           hosts:
           - exact: "DESTINATION_HOST"
           paths:
           - prefix: "/mcp"
   ```

   将 `DESTINATION_HOST` 替换为 MCP 服务器的主机名。

   如需在强制执行访问权限政策之前对其进行测试，请在绑定的 `producerMetadata` 字段中将 `iamEnforcementMode` 设置为 `DRY_RUN`。在 `DRY_RUN` 模式下，IAP 会记录其授权决策，但不会屏蔽请求。如果您省略 `iamEnforcementMode`，则模式默认为 `ENFORCE`，这会阻止访问权限政策不允许的请求：

   ```
   spec:
     producerMetadata:
       iamEnforcementMode: "DRY_RUN"
   ```

   验证记录的决策后，移除 `iamEnforcementMode` 或将其设置为 `ENFORCE`，然后重新应用清单以强制执行政策。

  - `BINDING_NAME`：绑定的名称。
  - `GATEWAY_NAMESPACE`：您的 `GCPAgentGateway` 资源的命名空间。
  - `GATEWAY_NAME`：您的 `GCPAgentGateway` 资源的名称。

4. 应用清单：

   ```
   kubectl apply -f iap-binding.yaml
   ```
5. 等待绑定协调：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpextensionbinding/BINDING_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

## 后续步骤

- [配置跨云代理可观测性](observability.md)
- [了解政策](../../../govern/policies/overview-uap.md)
- [在网关上配置 Model Armor](../../../govern/configure-model-armor.md)
