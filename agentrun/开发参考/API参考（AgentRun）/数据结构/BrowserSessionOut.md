# BrowserSessionOut

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-browsersessionout
- 更新时间：2026-08-22 18:35:42

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 浏览器会话详情 |  |
| sessionId | string | 会话 ID | bs-1234567890abcdef |
| browserId | string | 浏览器 ID | browser-1234567890abcdef |
| status | string | 会话状态 | RUNNING |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 更新时间 | 2025-01-10T11:45:00Z |
| browserName | string | 会话名称 | my-browser-session |
| sessionIdleTimeoutSeconds | integer | 会话空闲超时时间，单位为秒 | 3600 |
