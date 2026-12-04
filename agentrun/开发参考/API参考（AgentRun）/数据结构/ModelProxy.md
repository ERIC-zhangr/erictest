# ModelProxy

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-modelproxy
- 更新时间：2026-10-14 14:42:12

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 模型代理。 |  |
| modelProxyId | string | 模型代理 ID。 | mp-1234567890abcdef |
| modelProxyName | string | 模型代理名称。 | qwen-proxy |
| description | string | 模型代理的描述文本。 | 用于演示模型代理的配置 |
| modelType | string | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | system |
| proxyMode | string | 代理模式。 | single |
| proxyConfig | ProxyConfig | 代理配置。 |  |
| functionName | string | 函数名称。 | agentrun-demo-function |
| status | string | 模型代理的当前状态。 | READY |
| credentialName | string | 模型代理关联的凭证名称。 | model-service-credential |
| serviceRegionId | string | 服务地域 ID。 | cn-hangzhou |
| endpoint | string | 端点。 | https://example.com |
| litellmVersion | string | litellm 版本。 | v1.78.5-nightly |
| cpu | number | CPU 核数 | 2.0 |
| memory | integer | 内存资源配置（单位：MB） | 2048 |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 最后更新时间 | 2025-01-10T11:45:00Z |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| statusReason | string | 模型代理当前状态的原因说明。 | 资源已就绪 |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | 日志配置 |  |
| executionRoleArn | string | 执行角色 ARN | acs:ram::123456789:role/AliyunFCDefaultRole |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
