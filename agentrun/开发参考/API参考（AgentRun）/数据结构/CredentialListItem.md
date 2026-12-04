# CredentialListItem

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-credentiallistitem
- 更新时间：2026-10-14 15:36:13

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 凭证列表条目。 |  |
| credentialId | string | 凭证的唯一标识。 | cred-1234567890abcdef |
| credentialName | string | 凭证名称。 | model-service-credential |
| credentialAuthType | string | 凭证认证类型。 | api\_key |
| credentialSourceType | string | 凭证来源类型。 | external\_llm |
| enabled | boolean | 是否启用。 |  |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| updatedAt | string | 更新时间 | 2025-01-10T11:45:00Z |
| relatedResourceCount | integer | 关联资源数量。 | 2 |
| description | string | 凭证列表条目的描述文本。 | 用于演示凭证列表条目的配置 |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
