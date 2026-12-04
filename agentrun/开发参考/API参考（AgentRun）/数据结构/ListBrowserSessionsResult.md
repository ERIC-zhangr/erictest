# ListBrowserSessionsResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listbrowsersessionsresult
- 更新时间：2026-10-15 11:24:39

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 获取浏览器会话列表的统一结果格式 |  |
| code | integer | HTTP 状态码，200 表示成功 | 200 |
| success | boolean | true 表示请求成功，false 表示失败 |  |
| requestId | string | 唯一的请求标识符，用于问题追踪 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | [ListBrowserSessionsOutput](ListBrowserSessionsOutput.md) | 浏览器会话列表的详细信息 |  |
