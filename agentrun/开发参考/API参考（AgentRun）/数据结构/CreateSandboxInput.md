# CreateSandboxInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-createsandboxinput
- 更新时间：2026-10-14 16:26:05

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建沙箱所需的输入参数 |  |
| templateName | string | 模板名称 | templateName |
| sandboxIdleTimeoutSeconds | integer | 沙箱空闲超时时间（秒） | 1800 |
| sandboxId | string | 沙箱实例 id | 01KE8DAJ35JC8SKP9CNFRZ8CW7 |
| nasConfig | [NASConfig](NASConfig.md) | NAS 配置。 |  |
| ossMountConfig | [OSSMountConfig](OSSMountConfig.md) | OSS 挂载配置。 |  |
| polarFsConfig | [PolarFsConfig](PolarFsConfig.md) | 群组 ID。 |  |
| sandboxIdleTimeoutInSeconds | integer | 沙箱空闲超时时间，单位为秒。 | 1800 |
