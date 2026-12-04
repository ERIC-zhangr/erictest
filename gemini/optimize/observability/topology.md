---
title: "查看代理关系"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/topology?hl=zh-cn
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

您可以在 Gemini Enterprise Agent Platform 中查看代理关系，包括代理之间的通信以及代理与 MCP 服务器之间的通信。

您可以使用提供的查询以拓扑图或表格的形式探索查询结果。有关代理关系的信息有助于您了解依赖关系并支持代理管理。

您可以查看已发现的代理和已向[代理注册表](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn)注册的代理的数据。Gemini Enterprise Agent Platform 使用汇总的轨迹数据来确定关系。

### 限制

- 查询结果仅包含符合以下条件的组件：

  - 代理必须将[功能类型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType?hl=zh-cn)设置为 `AGENT`，并使用 ADK、Gemini Enterprise 或 Cloud Run 进行部署；或者使用 GKE 进行部署，并向[代理注册表](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn)注册。
  - MCP 服务器的[功能类型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType?hl=zh-cn)必须设置为 `MCP`。使用 OneMCP、GKE 或 Cloud Run 部署的第一方 MCP 服务器包含在内。其他 MCP 服务器必须注册到 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 才能包含在内。
  - 结果中不包含其他组件，例如工具和模型，或 Workspace 智能体。

- 当 MCP 服务器注册到智能体注册表时，App Hub 会将其归类为共享资源，因此在拓扑图中不会显示指向其他节点的边。此限制仅在 MCP 服务器被归类为共享资源时适用，不适用于应用专属资源，例如 Gemini Enterprise 数据连接器或托管在 Cloud Run 上的 MCP 服务器。

## 准备工作

1. 启用 App Hub、App Topology、Observability 和 Trace API。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 Service Usage Admin IAM 角色 (`roles/serviceusage.serviceUsageAdmin`)，该角色包含 `serviceusage.services.enable` 权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com%2Capptopology.googleapis.com%2Cobservability.googleapis.com%2Ctrace.googleapis.com&%3Bredirect=https%3A%2F%2Fconsole.cloud.google.com&hl=zh-cn)
2. [使用 OpenTelemetry 对 AI 应用进行插桩](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview?hl=zh-cn)。

### 所需的角色

如需获得查看拓扑图所需的权限，请让您的管理员向您授予项目的以下 IAM 角色：

- 查看图表：[App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology?hl=zh-cn#apptopology.viewer) (`roles/apptopology.viewer`)
- 查看已注册的代理数据：
                Agent Registry API Viewer  (`agentregistry.viewer`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 查看项目的图表

1. 在 Google Cloud 控制台中，前往“拓扑”页面。

   [前往“拓扑”页面](https://console.cloud.google.com/agent-platform/topology?hl=zh-cn)
2. 在项目选择器中，选择包含代理的项目。
3. 在**查询**部分中，点击某个查询。
4. **图表**部分会显示所选查询的结果。

   拓扑图是完全交互式的。您可以放大和缩小视图，也可以拖动节点，以便直观地了解关系。如需打开提供有关图表中节点的更多详情的面板，请点击相应节点。
5. 如需以表格形式查看查询结果，请点击**表格**。

  - 如需选择表格显示的列，请点击**列显示选项** view_column
  - 如需按特定属性过滤表格，请在**过滤条件**字段中选择相应属性。
  - 您还可以按升序或降序对各列进行排序。

6. 如需优化或自定义查询，您可以修改所选查询，并在 Cloud Hub 中以拓扑图的形式查看结果。点击**在 Cloud Hub 中修改**。

如需查看所选项目中有关代理的其他数据，请查看[应用监控](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources?hl=zh-cn)中的信息中心。

## 查看已注册代理的图表

1. 在 Google Cloud 控制台中，前往“代理注册表”页面。

   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents?hl=zh-cn)
2. 在项目选择器中，选择包含代理的项目。
3. 在**代理**标签页中，点击要查看的代理的名称。
4. 点击**拓扑**标签页。
5. 在**查询**部分中，点击某个查询。
6. **图表**部分会显示所选查询的结果。

   拓扑图是完全交互式的。您可以放大和缩小视图，也可以拖动节点，以便直观地了解关系。如需打开提供有关图表中节点的更多详情的面板，请点击相应节点。
7. 如需以表格形式查看查询结果，请点击**表格**。

  - 如需选择表格显示的列，请点击**列显示选项** view_column
  - 如需按特定属性过滤表格，请在**过滤条件**字段中选择相应属性。
  - 您还可以按升序或降序对各列进行排序。

8. 如需优化或自定义查询，您可以修改所选查询，并在 Cloud Hub 中以拓扑图的形式查看结果。点击**在 Cloud Hub 中修改**。

如需查看有关所选代理的其他数据，请查看[应用监控](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources?hl=zh-cn)中的信息中心。

## 后续步骤

- 在 Agent Registry 中[注册发现的代理](https://docs.cloud.google.com/agent-registry/register-agents?hl=zh-cn)。
- 在 [Cloud Hub](https://docs.cloud.google.com/hub/docs/app-topology?hl=zh-cn) 中为代理数据和其他资源创建自定义查询。
