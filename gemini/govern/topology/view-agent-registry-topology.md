---
title: "查看代理的拓扑"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology?hl=zh-cn
---

在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 中，您可以查看拓扑图，其中显示了进出代理或 AI 应用的流量。分析该图有助于您了解智能体或 AI 应用是否正在与可信智能体、MCP 服务器和端点进行通信。

如需详细了解代理资源，请在[拓扑页面](view-project-topology.md)上使用查询构建器。您可以直观呈现与代理关联的可观测性、安全性、软件供应链和基础设施资源数据。

拓扑数据存在一些[限制](../topology.md#limitations)。

## 准备工作

这些说明假定您已[设置智能体注册表](https://docs.cloud.google.com/agent-registry/setup?hl=zh-cn)并注册了智能体资源。

1. 如需查看智能体流量，请[对 AI 应用进行插桩处理](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview?hl=zh-cn)。
2. 启用 App Hub、App Topology、Cloud Asset Inventory 和 Observability API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 获得了此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com%2Ccloudasset.googleapis.com%2Capptopology.googleapis.com%2Cobservability.googleapis.com&%3Bredirect=https%3A%2F%2Fconsole.cloud.google.com&hl=zh-cn)
3. 验证是否已为您的 Google Cloud 项目[启用结算功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled?hl=zh-cn#confirm_billing_is_enabled_on_a_project)。
4. 如果您要保护 VPC Service Controls 边界内的服务，请更新边界，以包含 App Topology 和提供底层数据的服务。[了解详情](https://docs.cloud.google.com/app-topology/use-vpc-sc?hl=zh-cn)。

### 所需的角色

如需获得在智能体注册表中查看拓扑图所需的权限，请让管理员为您授予您要使用 App Topology 的项目的以下 IAM 角色：

- [App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology?hl=zh-cn#apptopology.viewer) (`roles/apptopology.viewer`)
- [Agent Registry API Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry?hl=zh-cn#agentregistry.viewer) (`roles/agentregistry.viewer`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

这些预定义角色包含在智能体注册表中查看拓扑图所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

如需在智能体注册表中查看拓扑图，您需要具备以下权限：

- 获取发现的资源数据：
                    `apptopology.discoveredResourcesTopologies.generate`
- 获取资源数据：
                    `apptopology.sreDomainTopologies.generate`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

## 查看代理拓扑

1. 在 Google Cloud 控制台中，前往“智能体注册表”页面。

   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents?hl=zh-cn)
2. 在项目选择器中，选择包含您的智能体的项目。
3. 在**代理**标签页上，点击要查看的代理的名称。
4. 点击**拓扑**标签页。
5. 在**快速查询**部分中，点击一个查询。如果有与您的查询匹配的结果，系统会显示拓扑图。
6. 探索拓扑图。该图显示了与您的查询匹配的资源以及它们之间的关系。

   ![包含所选节点的示例拓扑图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png?hl=zh-cn)

   您可以通过以下方式与拓扑进行交互：

  - 图标表示节点、已发现和已注册的资源及其资源类型。
  - 线条表示连接，即节点之间的关系。

  - 通过放大或缩小或重新定位节点来更改可视化图表。
  - 将鼠标悬停在两个节点之间的连接线上，即可查看连接的标签。
  - 选择节点或连接即可获取相关信息。
  - 点击**切换面板** first_page，隐藏或显示查询面板。

如需查看所选代理的其他数据，请查看[应用监控](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources?hl=zh-cn)中的信息中心。

## 查看 AI 应用拓扑

1. 在 Google Cloud 控制台中，前往“智能体注册表”页面。

   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents?hl=zh-cn)
2. 在项目选择器中，选择包含 AI 应用的项目。
3. 在 **AI 应用**标签页上，点击要查看的智能体的名称。
4. 点击**拓扑**标签页。
5. 在**快速查询**部分中，点击一个查询。如果有与您的查询匹配的结果，系统会显示拓扑图。
6. 探索拓扑图。该图显示了与您的查询匹配的资源以及它们之间的关系。

   ![包含所选节点的示例拓扑图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png?hl=zh-cn)

   您可以通过以下方式与拓扑进行交互：

  - 图标表示节点、已发现和已注册的资源及其资源类型。
  - 线条表示连接，即节点之间的关系。

  - 通过放大或缩小或重新定位节点来更改可视化图表。
  - 将鼠标悬停在两个节点之间的连接线上，即可查看连接的标签。
  - 选择节点或连接即可获取相关信息。
  - 点击**切换面板** first_page，隐藏或显示查询面板。

如需查看所选应用的其他数据，请查看[应用监控](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources?hl=zh-cn)中的信息中心。

## 后续步骤

- 在[拓扑页面](view-project-topology.md)上直观呈现有关代理资源的更多数据。
