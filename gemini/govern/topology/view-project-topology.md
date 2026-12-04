---
title: "查看项目的拓扑"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology?hl=zh-cn
---

如需回答有关代理运行状况、关系、依赖项和政策合规性的问题，您可以运行关联代理数据、流量数据和其他资源数据的查询。结果会显示为可供您探索的拓扑图。

拓扑图可帮助您执行以下操作：

- **映射资源关系：**直观呈现与智能体关联的数据，包括 MCP 服务器、底层基础设施、端点、技能和身份。
- **识别注册差距：**识别未在 Agent Registry 中注册的已发现计算工作负载。
- **验证政策合规性：**识别 Security Command Center 发现的漏洞和安全问题。
- **分析变更的影响：**评估对访问权限政策、端点凭据或代理资源所依赖的基础设施的变更所产生的影响。

您可以运行建议的查询、自定义建议的查询或创建自己的自定义查询。

## 准备工作

1. 确定要设置的 Google Cloud 项目。

   Security Command Center 提供的安全与合规数据仅适用于 Google Cloud 组织中的项目。如果您想将项目迁移到组织，请参阅[迁移说明](https://docs.cloud.google.com/resource-manager/docs/handle-special-cases?hl=zh-cn#migrating_projects_no_org)。
2. 设置提供您要查询的资源数据的服务：

  - 如需查看软件供应链数据（例如 build 出处），请[配置 Developer Connect 数据分析](https://docs.cloud.google.com/developer-connect/docs/set-up-insights?hl=zh-cn)。
  - 如需查看在 Agent Registry 中注册的智能体资源的数据，请[设置 Agent Registry](https://docs.cloud.google.com/agent-registry/setup?hl=zh-cn) 并注册智能体资源。
  - 如需查看智能体流量，请[对 AI 应用进行插桩处理](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview?hl=zh-cn)。
  - 如需查看安全性和合规性数据，请为安全性和合规性数据设置 Security Command Center。在组织级层[激活 Security Command Center](https://docs.cloud.google.com/security-command-center/docs/activate-scc-overview?hl=zh-cn)，并[配置](https://docs.cloud.google.com/security-command-center/docs/how-to-configure-security-command-center?hl=zh-cn)要使用的功能。只有[高级方案和企业方案层级](https://docs.cloud.google.com/security-command-center/docs/service-tiers?hl=zh-cn)可以查询 Security Command Center 中的数据。

3. 启用 App Hub、App Topology、Cloud Asset Inventory 和 Observability API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 获得了此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com%2Ccloudasset.googleapis.com%2Capptopology.googleapis.com%2Cobservability.googleapis.com&%3Bredirect=https%3A%2F%2Fconsole.cloud.google.com&hl=zh-cn)
4. 验证是否已为您的 Google Cloud 项目[启用结算功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled?hl=zh-cn#confirm_billing_is_enabled_on_a_project)。
5. 如果您要保护 VPC Service Controls 边界内的服务，请更新边界，以包含 App Topology 和提供底层数据的服务。[了解详情](https://docs.cloud.google.com/app-topology/use-vpc-sc?hl=zh-cn)。

### 所需的角色

如需获得查看拓扑图所需的权限，请让您的管理员为您授予您要使用 App Topology 的项目的 [App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology?hl=zh-cn#apptopology.viewer) (`roles/apptopology.viewer`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

此预定义角色包含查看拓扑图所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

如需查看拓扑图，您需要具备以下权限：

- 获取发现的资源数据：
                    `apptopology.discoveredResourcesTopologies.generate`
- 获取资源数据：
                    `apptopology.sreDomainTopologies.generate`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

## 关于查询

App Topology 查询由多个组件组成：

- **节点** - 发现或注册的 Google Cloud 资源。节点示例包括：

  查询构建器会按服务对节点进行分组。

  - Compute Engine 虚拟机
  - Artifact Registry 中的容器映像
  - 代理
  - [Cloud Monitoring 提醒](https://docs.cloud.google.com/monitoring/alerts?hl=zh-cn)
  - AI 应用
  - 漏洞

- **Where 子句**：应用于节点的过滤条件，用于根据节点的特定属性优化查询。
- **连接**：两个节点之间的定向关系。连接具有上下文感知能力，并且仅显示所选节点类型的有效关系。例如：

  - `contained in`
  - `sends traffic to`
  - `owns`
  - `depends on`

以下示例查询会搜索具有特定漏洞的部署：

![使用各种组件的查询示例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-query.png?hl=zh-cn)

使用各种组件的查询示例

该查询建立了调查的关键节点：
 - `Agent`
 - `Vulnerability`

连接 `contains` 表示节点关系：

- `Agent contains Vulnerability`

Where 子句会过滤漏洞结果，以显示特定 CVE。

- `Where Id = CVE-2026-24061`

## 使用或自定义建议的查询

App Topology 会提供查询建议，您可以直接使用这些建议，也可以根据自己的具体要求对其进行自定义。

1. 在 Google Cloud 控制台中，前往“拓扑”页面。

   [前往“拓扑”](https://console.cloud.google.com/agent-platform/topology?hl=zh-cn)
2. 在项目选择器中，选择包含您的智能体的项目。
3. 在**快速查询**下，点击一个查询以查看查询组件的预览。
4. 如需使用该查询，请点击**使用建议**。该查询会显示在**显示**部分中。
5. 如需更改查询，请添加、修改或移除组件。

   您可以点击**撤消** undo 来还原更改，或点击**重做** redo 来重新应用您通过**撤消**还原的更改。

   在您构建查询时，可用的节点、过滤条件和连接也会随之更新。

  - 如需向查询添加组件，请点击节点旁边的加号图标 (add)。
  - 如需移除组件，请点击关闭图标 close。
  - 如需更改 `Where` 子句的值，请点击该值。

6. 修改完查询后，点击**运行查询**。如果查询结果包含 Google Cloud 已发现的资源或在代理注册表中注册的资源，则会显示拓扑图。

   如果查询结果仅包含字符串或计数等数据类型，则无法生成图表。

   根据结果，您可以修改查询，然后点击**运行查询**以更新拓扑图。
7. 探索拓扑图。该图显示了与您的查询匹配的资源以及它们之间的关系。

   ![包含所选节点的示例拓扑图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png?hl=zh-cn)

   您可以通过以下方式与拓扑进行交互：

  - 图标表示节点、已发现和已注册的资源及其资源类型。
  - 线条表示连接，即节点之间的关系。

  - 通过放大或缩小或重新定位节点来更改可视化图表。
  - 将鼠标悬停在两个节点之间的连接线上，即可查看连接的标签。
  - 选择节点或连接即可获取相关信息。
  - 点击**切换面板** first_page，隐藏或显示查询面板。

如果没有结果，请尝试[优化查询](troubleshoot.md#no-data)。

### 创建自定义查询

如需创建自定义查询，请按照以下步骤操作，创建新查询或[自定义现有建议查询](../../index.md#suggested-query)：

1. 在 Google Cloud 控制台中，前往“拓扑”页面。

   [前往“拓扑”](https://console.cloud.google.com/agent-platform/topology?hl=zh-cn)
2. 在项目选择器中，选择包含您的智能体的项目。
3. 在查询构建器中，点击 add，选择一个资源或发现结果作为查询的主节点，然后点击**继续**。
4. 如需优化查询，请点击任意过滤条件或连接的切换开关，以针对所选节点启用相应过滤条件或连接。为启用的每个过滤条件定义值。

   > **注意：**所有自定义设置都具有上下文感知能力。您只会看到适用于所选节点类型的过滤条件和连接。
5. 如需更改查询，请添加、修改或移除组件。

   您可以点击**撤消** undo 来还原更改，或点击**重做** redo 来重新应用您通过**撤消**还原的更改。

   在您构建查询时，可用的节点、过滤条件和连接也会随之更新。

  - 如需向查询添加组件，请点击节点旁边的加号图标 (add)。
  - 如需移除组件，请点击关闭图标 close。
  - 如需更改 `Where` 子句的值，请点击该值。

6. 修改完查询后，点击**运行查询**。如果查询结果包含 Google Cloud 已发现的资源或在代理注册表中注册的资源，则会显示拓扑图。

   如果查询结果仅包含字符串或计数等数据类型，则无法生成图表。

   根据结果，您可以修改查询，然后点击**运行查询**以更新拓扑图。
7. 探索拓扑图。该图显示了与您的查询匹配的资源以及它们之间的关系。

   ![包含所选节点的示例拓扑图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png?hl=zh-cn)

   您可以通过以下方式与拓扑进行交互：

  - 图标表示节点、已发现和已注册的资源及其资源类型。
  - 线条表示连接，即节点之间的关系。

  - 通过放大或缩小或重新定位节点来更改可视化图表。
  - 将鼠标悬停在两个节点之间的连接线上，即可查看连接的标签。
  - 选择节点或连接即可获取相关信息。
  - 点击**切换面板** first_page，隐藏或显示查询面板。

查询存在一些[限制](../topology.md#limitations)。如果没有结果，请尝试[优化查询](troubleshoot.md#no-data)。

## 后续步骤

- 在 Agent Registry 中[注册发现的智能体](https://docs.cloud.google.com/agent-registry/register-agents?hl=zh-cn)。
