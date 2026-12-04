# CreateConsumerAPIKeyResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createconsumerapikeyresult
- 更新时间：2026-08-22 18:54:23

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建消费者 API 密钥的结果，包含完整密钥（仅创建时返回一次） |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型 | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | CreateConsumerAPIKeyOutput | 创建的消费者 API 密钥详细信息（包含完整密钥） | {} |
