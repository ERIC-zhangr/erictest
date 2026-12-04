---
title: "代理拓扑图"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology?hl=zh-cn
---

为了支持 AI 应用治理、配置验证和依赖项分析，您可以运行将代理数据与其他 Google Cloud数据相关联的查询，并将结果显示为拓扑图。

您可以通过以下两种方式查看拓扑：

- 查看[代理](topology/view-agent-registry-topology.md)的拓扑 - 在 Agent Registry 中，您可以运行预定义的查询来显示与所选代理之间的流量。
- 查看[项目](topology/view-project-topology.md)的拓扑 - **拓扑**页面提供完整的查询功能。您可以运行预定义的查询，也可以使用可视化查询构建器创建自己的查询。

App Topology API 在 Gemini Enterprise Agent Platform 中提供这些拓扑图功能。如需了解如何使用 App Topology MCP 服务器以及如何在其他产品中查看拓扑图，请参阅[App Topology 文档](https://docs.cloud.google.com/app-topology?hl=zh-cn)。

> **注意**： 自 2026 年 10 月 15 日起，App Topology API 将改用基于使用量的结算模式，其中包含每日免费流量使用量配额。如需了解详情，请参阅 [App Topology 价格](https://cloud.google.com/products/app-topology/pricing?hl=zh-cn)。

### 限制

数据可用性：

- 轨迹连接会显示最近一小时数据的延迟和错误率信息。您无法更改时间范围。
- 删除 Developer Connect 分析洞见事件后，该事件可能仍会在 App Topology 查询结果中显示几天。
- 查询结果仅包含符合以下条件的组件：

  - 代理必须将[功能类型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType?hl=zh-cn)设置为 `AGENT`，并使用 ADK、Gemini Enterprise 或 Cloud Run 进行部署；或者使用 GKE 进行部署，并向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 注册。
  - MCP 服务器必须将[功能类型](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType?hl=zh-cn)设置为 `MCP`。使用 OneMCP、GKE 或 Cloud Run 部署的第一方 MCP 服务器包含在内。其他 MCP 服务器必须向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview?hl=zh-cn) 注册才能包含在内。
  - 结果中不包含其他组件，例如工具和模型，也不包含 Workspace 智能体。

- 当 MCP 服务器注册到 Agent Registry 时，App Hub 会将其归类为共享资源，该资源不会在拓扑图中显示与其他节点的边。此限制仅在 MCP 服务器被归类为共享资源时适用，不适用于应用专用资源，例如 Gemini Enterprise 数据连接器或托管在 Cloud Run 上的 MCP 服务器。
- 对于 Security Command Center 提供的安全和合规性数据：

  - 所提供的数据处于[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)阶段
  - 数据仅适用于组织中的项目和应用。 Google Cloud

## 后续步骤

- [查看项目的拓扑](topology/view-project-topology.md)。
- [查看代理的入站和出站流量](topology/view-agent-registry-topology.md)。
