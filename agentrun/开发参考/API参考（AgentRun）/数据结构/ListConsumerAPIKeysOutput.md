# ListConsumerAPIKeysOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listconsumerapikeysoutput
- 更新时间：2026-10-15 10:12:03

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 消费者 API 密钥列表输出 |  |
| pageNumber | integer | 当前页码 | 1 |
| pageSize | integer | 每页记录数 | 20 |
| total | integer | 符合条件的消费者 API 密钥总数 | 10 |
| items | array | 消费者 API 密钥列表 |  |
|  | [ConsumerAPIKey](ConsumerAPIKey.md) | 消费者 API 密钥。 |  |
