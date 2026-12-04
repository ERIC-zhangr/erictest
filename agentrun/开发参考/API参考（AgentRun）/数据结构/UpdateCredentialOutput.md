# UpdateCredentialOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatecredentialoutput
- 更新时间：2026-10-14 18:40:53

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新凭证的返回结果。 |  |
| credentialId | string | 凭证的唯一标识。 | cred-1234567890abcdef |
| credentialName | string | 凭证名称。 | model-service-credential |
| description | string | 凭证的描述文本。 | 用于演示凭证的配置 |
| credentialAuthType | string | 凭证认证类型。 | api\_key |
| credentialSourceType | string | 凭证来源类型。 | external\_llm |
| enabled | boolean | 是否启用。 |  |
| credentialSecret | string | 凭证密钥。 | credential-secret-\*\*\*\* |
| credentialPublicConfig | object | 凭证公开配置。 |  |
|  | string | 凭证公开配置值。 | public-config-value |
| createdAt | string | 创建时间。 | 2025-01-10T10:30:00Z |
| updatedAt | string | 更新时间。 | 2025-01-10T11:45:00Z |
| relatedResources | array | 关联资源列表。 |  |
|  | RelatedResource | 关联资源。 |  |
