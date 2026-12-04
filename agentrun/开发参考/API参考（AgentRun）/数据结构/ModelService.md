# ModelService

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-modelservice
- 更新时间：2026-10-14 15:39:19

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 模型服务。 |  |
| modelServiceName | string | 模型服务名称。 | qwen-service |
| description | string | 模型服务的描述文本。 | 用于演示模型服务的配置 |
| modelType | string | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | system |
| provider | string | 提供方。 | qwen |
| providerSettings | ProviderSettings | 模型提供方配置。 |  |
| status | string | 模型服务的当前状态。 | READY |
| credentialName | string | 模型服务关联的凭证名称。 | model-service-credential |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 最后更新时间 | 2025-01-10T11:45:00Z |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| statusReason | string | 模型服务当前状态的原因说明。 | 资源已就绪 |
| modelServiceId | string | 模型服务 ID。 | ms-1234567890abcdef |
| modelInfoConfigs | array | 模型信息配置列表。 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 模型信息配置中的单个条目。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
