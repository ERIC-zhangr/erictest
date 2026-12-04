# CreateBrowserInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-createbrowserinput
- 更新时间：2026-08-22 18:39:48

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建浏览器输入 |  |
| browserName | string | 浏览器名称 | my-browser |
| description | string | 描述 | Web automation browser for testing |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置 |  |
| executionRoleArn | string | 执行角色 ARN | acs:ram::1760720386195983:role/BrowserExecutionRole |
| memory | integer | 内存资源配置（单位：MB） | 2048 |
| cpu | number | CPU 资源配置（单位：核） | 2.0 |
| sessionIdleTimeoutSeconds | integer | 会话的空闲超时时间，单位为秒。实例没有会话请求后处于空闲状态，空闲态为闲置计费模式，超过此超时时间后会话自动过期，不可继续使用 | 3600 |
| credentialId | string | 鉴权 | cred-1234567890abcdef |
