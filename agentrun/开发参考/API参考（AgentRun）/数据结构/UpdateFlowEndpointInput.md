# UpdateFlowEndpointInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateflowendpointinput
- 更新时间：2026-10-20 11:49:25

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新工作流端点所需的输入参数 |  |
| flowEndpointName | string | 工作流端点的唯一标识名称 | my-flow-endpoint |
| description | string | 工作流端点的描述信息 | Production endpoint for flow |
| targetVersion | string | 工作流端点指向的目标版本号 | 1 |
| routingConfiguration | array | 工作流端点的版本路由配置列表，用于流量分配 | [] |
|  | [FlowEndpointRoutingConfig](FlowEndpointRoutingConfig.md) | 工作流端点的版本路由配置 |  |
| disablePublicNetworkAccess | boolean | 是否禁用该端点的公网访问 |  |
