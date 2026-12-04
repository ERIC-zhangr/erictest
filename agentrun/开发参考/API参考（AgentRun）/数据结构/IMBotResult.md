# IMBotResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-imbotresult
- 更新时间：2026-10-14 19:33:45

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | IM Bot 响应。成功时 code 为 OK，data 为 IMBotInfo。 |  |
| code | string | OK 表示成功 | SUCCESS |
| requestId | string | 与响应头 x-funagent-request-id 对应 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | [IMBotInfo](IMBotInfo.md) | IMBot 结果中的业务数据。 |  |
