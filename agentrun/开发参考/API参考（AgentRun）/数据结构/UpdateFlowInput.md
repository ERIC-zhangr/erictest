# UpdateFlowInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateflowinput
- 更新时间：2026-08-22 19:15:02

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新工作流所需的输入参数 |  |
| flowName | string | 工作流的唯一标识名称，用于区分不同的工作流实例 | my-flow |
| description | string | 工作流的描述信息，用于说明该工作流的用途和功能 | Customer service automation flow |
| definition | string | 工作流的定义内容，采用 JSON 或 YAML 格式 | {} |
| executionRoleArn | string | 为工作流提供访问云服务权限的执行角色 ARN | acs:ram::123456789012:role/FlowExecutionRole |
| environmentConfiguration | EnvironmentConfiguration | 工作流的环境变量配置，包含一组命名变量列表 |  |
| externalStorageLocation | string | 工作流的外部存储位置，如 OSS 路径 | oss://bucket/path |
| resourceGroupId | string | 工作流所属的资源组标识符 | rg-acfmxsn4m4a4b4a |
| tracingConfiguration | TracingConfiguration | 工作流的链路追踪配置 |  |
| loggingConfiguration | LoggingConfiguration | 工作流的日志配置 |  |
| workspaceId | string | 工作流所属的工作空间标识符，用于资源隔离和权限管理 | ws-1234567890abcdef |
| disablePublicNetworkAccess | boolean | 是否禁用该工作流的公网访问，作为工作流级别的默认策略。当 FlowEndpoint 未指定时，将继承此值 |  |
