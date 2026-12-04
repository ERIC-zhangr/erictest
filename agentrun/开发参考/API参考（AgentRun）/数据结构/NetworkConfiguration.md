# NetworkConfiguration

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-networkconfiguration
- 更新时间：2026-08-22 18:52:41

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 网络配置信息 |  |
| networkMode | string | 网络模式 | PRIVATE |
| vpcId | string | 专有网络 ID | vpc-1234567890abcdef0 |
| securityGroupId | string | 安全组 ID | sg-1234567890abcdef0 |
| vswitchIds | array | 交换机 ID 列表 | vsw-1234567890abcdef0,vsw-abcdef1234567890 |
|  | string | 交换机 ID | vsw-sg-1234567890abcdef0 |
