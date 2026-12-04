# CreateModelServiceInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-createmodelserviceinput
- 更新时间：2026-10-14 15:59:11

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建模型服务时使用的输入参数。 |  |
| modelServiceName | string | 模型服务名称。 | modelServiceName |
| description | string | 描述 | Auto generate task: Pipeline[pipeline-run-1742178254775] pipelineTemplate[data-export-service-online-iVnQB5] taskTemplate[serverless-runner-task], time[2025-03-17T02:24:36Z] |
| modelType | string | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | system |
| provider | string | 云厂商，目前只支持 Aliyun。 | Aliyun |
| providerSettings | ProviderSettings | 模型提供方配置。 |  |
| credentialName | string | 凭据名称。 | credentialName |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置信息 |  |
| modelInfoConfigs | array | 模型信息配置列表。 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 单个模型信息配置。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
