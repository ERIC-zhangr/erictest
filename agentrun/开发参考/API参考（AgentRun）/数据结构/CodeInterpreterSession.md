# CodeInterpreterSession

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-codeinterpretersession
- 更新时间：2026-10-15 10:48:34

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 代码解释器会话 |  |
| id | string | 会话 ID。 | code-interpreter-session-1234567890abcdef |
| codeInterpreterId | string | 代码解释器 ID | ci-1234567890abcdef |
| sessionId | string | 会话 ID | session-1234567890abcdef |
| name | string | 会话名称 | demo-code-interpreter-session |
| description | string | 描述 | 示例描述 |
| sessionTimeoutSeconds | integer | 会话超时秒数。 | 3600 |
| execTargetUri | string | 执行目标 URI | https://example.com/invoke |
| status | string | 状态 | READY |
| createdAt | string | 创建时间 | 2025-01-10T10:30:00Z |
| endedAt | string | 结束时间 | 2025-01-10T11:30:00Z |
| updatedAt | string | 更新时间 | 2025-01-10T11:45:00Z |
| interpreter | [CodeInterpreter](CodeInterpreter.md) | 解释器 |  |
