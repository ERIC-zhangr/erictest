# UpdateCredentialInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatecredentialinput
- 更新时间：2026-10-16 10:39:45

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新凭证的请求参数。 |  |
| credentialSecret | string | 凭证密钥。 | credential-secret-\*\*\*\* |
| description | string | 更新凭证输入的描述文本。 | 用于演示更新凭证输入的配置 |
| enabled | boolean | 是否启用。 |  |
| credentialPublicConfig | [CredentialPublicConfig](CredentialPublicConfig.md) | 凭证公开配置。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
