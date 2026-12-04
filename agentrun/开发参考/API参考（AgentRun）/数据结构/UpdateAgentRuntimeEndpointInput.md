# UpdateAgentRuntimeEndpointInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-updateagentruntimeendpointinput
- 更新时间：2026-03-23 17:37:26

| 名称 | 类型 | 描述 | 示例值 |
| --- | --- | --- | --- |
|  | object | 更新智能体运行时端点输入 |  |
| agentRuntimeEndpointName | string | 智能体运行时端点名称 | production-endpoint |
| targetVersion | string | 智能体运行时的目标版本 | LATEST |
| description | string | 描述 | Updated endpoint configuration |
| routingConfiguration | [RoutingConfiguration](RoutingConfiguration.md) | 智能体运行时端点的路由配置，支持多版本权重分配 |  |
| disablePublicNetworkAccess | boolean | 是否禁用该端点的公网访问 |  |
