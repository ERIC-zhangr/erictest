# IMBotInfo

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-imbotinfo
- 更新时间：2026-10-14 19:33:05

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | IM Bot 信息。 |  |
| id | string | IM Bot 的 ID。 | resource-1234567890abcdef |
| tenantId | string | 租户 ID。 | tenant-1234567890abcdef |
| imChannelServerResourceName | string | IM Channel Server 资源名称。 | im-channel-server-demo |
| botBizId | string | IM Bot 标识，同一账号下不可重复。 | bot-biz-1234567890abcdef |
| botName | string | IM Bot 名称。 | customer-service-bot |
| agentRuntimeId | string | 智能体运行时 ID。 | ar-1234567890abcdef |
| botBizType | string | IM 平台类型。 | dingtalk |
| botMode | string | IM Bot 模式。 | standard |
| status | string | IM Bot 状态。 | running |
| lastMessageTime | string | 最后一条消息的时间。 | 2025-01-10T10:30:00Z |
| currentInstances | integer | 当前实例数。 | 2 |
| description | string | IM Bot 描述。 | 用于演示IMBot信息的配置 |
| metadata | IMBotMetadata | IM Bot 配置。 |  |
| createdAt | string | 创建时间。 | 2025-01-10T10:30:00Z |
| updatedAt | string | 更新时间。 | 2025-01-10T11:45:00Z |
