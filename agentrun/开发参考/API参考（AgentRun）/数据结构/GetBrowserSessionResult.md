# GetBrowserSessionResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-getbrowsersessionresult
- 更新时间：2026-08-22 18:44:44

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 获取浏览器会话结果 |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型，比如 ERR\_BAD\_REQUEST ERR\_VALIDATION\_FAILED ERR\_INTERNAL\_SERVER\_ERROR | SUCCESS |
| requestId | string | 请求 ID | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | [BrowserSessionOut](BrowserSessionOut.md) | 数据 | {} |
