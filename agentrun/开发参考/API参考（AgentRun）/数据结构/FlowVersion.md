# FlowVersion

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-flowversion
- 更新时间：2026-10-16 10:33:35

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工作流版本信息。 |  |
| flowId | string | 工作流的唯一标识符 | flow-1234567890abcdef |
| flowVersion | string | 工作流版本号 | 1 |
| description | string | 工作流版本的描述信息 | Version 1.0 - Initial release |
| createdAt | string | 工作流版本的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| flowName | string | 流程名称 | demo-flow |
| definition | string | 工作流版本的定义内容（完整快照，仅在 GetFlowVersion 时返回） | Type: StateMachine\nName: my-flow\n... |
| environmentConfiguration | EnvironmentConfiguration | 工作流版本的环境变量配置（完整快照，仅在 GetFlowVersion 时返回） |  |
| externalStorageLocation | string | 工作流版本的外部存储位置（完整快照，仅在 GetFlowVersion 时返回） | oss://bucket/path |
| tracingConfiguration | [TracingConfiguration](TracingConfiguration.md) | 工作流版本的链路追踪配置（完整快照，仅在 GetFlowVersion 时返回） |  |
| loggingConfiguration | LoggingConfiguration | 工作流版本的日志配置（完整快照，仅在 GetFlowVersion 时返回） |  |
