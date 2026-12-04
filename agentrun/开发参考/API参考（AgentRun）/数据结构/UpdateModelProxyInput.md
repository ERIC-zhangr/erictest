# UpdateModelProxyInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatemodelproxyinput
- 更新时间：2026-10-14 15:09:16

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新模型代理的请求参数。 |  |
| description | string | 更新模型代理输入的描述文本。 | 用于演示更新模型代理输入的配置 |
| proxyConfig | [ProxyConfig](ProxyConfig.md) | 代理配置。 |  |
| credentialName | string | 更新模型代理输入关联的凭证名称。 | model-service-credential |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | 日志配置 |  |
| armsConfiguration | [ArmsConfiguration](ArmsConfiguration.md) | 应用实时监控服务（ARMS）的配置信息 |  |
| executionRoleArn | string | 执行角色 ARN | acs:ram::123456789:role/AliyunFCDefaultRole |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
