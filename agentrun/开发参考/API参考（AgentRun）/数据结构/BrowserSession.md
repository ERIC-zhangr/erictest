# BrowserSession

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-browsersession
- 更新时间：2026-10-15 10:13:32

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 浏览器会话 |  |
| browserId | string | 浏览器 ID | browser-1234567890abcdef |
| sessionId | string | 会话 ID | session-1234567890abcdef |
| name | string | 会话名称 | demo-browser-session |
| status | string | 状态 | READY |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 最后更新时间 | 2025-01-10T11:45:00Z |
| sessionTimeoutSeconds | integer | 会话超时秒数。 | 3600 |
| sessionReplayartifactType | string | 会话回放制品类型 | VIDEO |
| viewPort | [BrowserViewPort](BrowserViewPort.md) | 视口配置 |  |
| streams | [BrowserStreams](BrowserStreams.md) | 流配置 |  |
