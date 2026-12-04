# UpdateIMBotInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateimbotinput
- 更新时间：2026-10-14 19:30:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新 IM Bot 的请求参数，未设置的字段保持不变。 |  |
| botName | string | IM Bot 名称。 | customer-service-bot |
| botBizId | string | IM Bot 标识，同一账号下不可重复。 | bot-biz-1234567890abcdef |
| botBizSecret | string | IM Bot 密钥。 | bot-secret-\*\*\*\* |
| botBizType | string | IM 平台类型。 | dingtalk |
| botMode | string | IM Bot 模式。 | standard |
| status | string | IM Bot 状态。 | running |
| minInstances | integer | FC 最小实例数。 | 1 |
| description | string | IM Bot 描述。 | 用于演示更新IMBot输入的配置 |
| metadata | IMBotMetadata | IM Bot 配置，与现有配置合并。 |  |
