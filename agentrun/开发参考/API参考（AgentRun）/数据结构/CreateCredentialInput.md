# CreateCredentialInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createcredentialinput
- 更新时间：2026-10-14 15:02:07

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建凭证的请求参数。 |  |
| credentialName | string | 凭证名称。 | model-service-credential |
| description | string | 创建凭证输入的描述文本。 | 用于演示创建凭证输入的配置 |
| credentialAuthType | string | 凭证认证类型。 | jwt |
| credentialSourceType | string | 凭证来源类型。 | external\_llm |
| credentialSecret | string | 凭证密钥。 | credential-secret-\*\*\*\* |
| enabled | boolean | 是否启用。 |  |
| credentialPublicConfig | CredentialPublicConfig | 凭证公开配置。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
