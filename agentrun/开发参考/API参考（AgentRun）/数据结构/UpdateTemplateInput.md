# UpdateTemplateInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-updatetemplateinput
- 更新时间：2026-03-23 17:37:33

| 名称 | 类型 | 描述 | 示例值 |
| --- | --- | --- | --- |
|  | object | 更新模板所需的输入参数 |  |
| description | string | 模板描述 | demo description |
| containerConfiguration | [ContainerConfiguration](ContainerConfiguration.md) | 容器配置（内置的不可改） |  |
| credentialConfiguration | [CredentialConfiguration](CredentialConfiguration.md) | 凭证配置 |  |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | 日志配置 |  |
| executionRoleArn | string | 执行角色 ARN | arn:acs:agentrun:cn-hangzhou:123456789:xxx/test |
| cpu | float | CPU 资源配置（单位：核心） | 2 |
| memory | integer | 内存资源配置（单位：MB） | 4 |
| sandboxIdleTimeoutInSeconds | integer | 沙箱空闲超时时间（秒） | 21600 |
| sandboxTTLInSeconds`deprecated` | integer | 沙箱存活时间（秒） | 86400 |
| armsConfiguration | [ArmsConfiguration](ArmsConfiguration.md) | 应用实时监控服务（ARMS）的配置信息 |  |
| allowAnonymousManage | boolean | 是否允许数据链路调用创建/停止/删除沙箱接口 | true |
| nasConfig | [NASConfig](NASConfig.md) | NAS 挂载配置项 |  |
| enableAgent | boolean | Sandbox Agent 开关 | true |
| workspaceId | string | 关联的空间 ID | ws-1234567890abcdef |
| ossConfiguration | array | OSS 挂载配置 |  |
|  | [OssConfiguration](OssConfiguration.md) | OSS 挂载配置 |  |
| environmentVariables | object | 环境变量 |  |
|  | string | 环境变量配置 | {'HOME': '/tmp/', 'POC\_DIR\_PREFIX': '/app/'} |
| templateConfiguration | object | 模板配置（灵活的对象结构，根据 templateType 不同而不同） |  |
|  | any | 模板配置（灵活的对象结构，根据 templateType 不同而不同） | {"templateCustomConfiguration":"demo"} |
| scalingConfig | ScalingConfig | 弹性配置 |  |
