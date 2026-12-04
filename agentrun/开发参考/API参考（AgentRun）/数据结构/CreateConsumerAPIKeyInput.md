# CreateConsumerAPIKeyInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createconsumerapikeyinput
- 更新时间：2026-08-22 18:54:02

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建消费者 API 密钥所需的输入参数 |  |
| apiKey | string | 用户自定义的完整 API 密钥；为空时由服务自动生成 | sk-xxxxxxxxxxxxxxxxxxxx |
| modelConnectionId | string | 关联的模型连接标识符 | mc-1234567890abcdef |
| description | string | 消费者 API 密钥的描述信息，用于说明该密钥的用途 | 用于生产环境的API密钥 |
