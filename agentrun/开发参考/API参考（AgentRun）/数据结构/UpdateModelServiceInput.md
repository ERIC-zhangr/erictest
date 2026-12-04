# UpdateModelServiceInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatemodelserviceinput
- 更新时间：2026-10-19 11:45:39

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新模型服务的请求参数。 |  |
| description | string | 更新模型服务输入的描述文本。 | 用于演示更新模型服务输入的配置 |
| credentialName | string | 更新模型服务输入关联的凭证名称。 | model-service-credential |
| providerSettings | [ProviderSettings](ProviderSettings.md) | 模型提供方配置。 |  |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| status | string | 更新模型服务输入的当前状态。 | READY |
| statusReason | string | 更新模型服务输入当前状态的原因说明。 | 资源已就绪 |
| modelInfoConfigs | array | 模型信息配置列表。 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 模型信息配置中的单个条目。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
