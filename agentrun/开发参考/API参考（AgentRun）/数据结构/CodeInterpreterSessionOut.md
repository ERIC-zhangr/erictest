# CodeInterpreterSessionOut

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-codeinterpretersessionout
- 更新时间：2026-10-15 10:11:30

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 代码解释器会话的详细信息 |  |
| sessionId | string | 代码解释器会话的唯一标识符 | session-1234567890abcdef |
| codeInterpreterId | string | 关联的代码解释器的唯一标识符 | ci-1234567890abcdef |
| status | string | 代码解释器会话的当前状态 | READY |
| createdAt | string | 代码解释器会话的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 代码解释器会话的最后更新时间，采用 ISO 8601 格式 | 2025-01-10T11:45:00Z |
| sessionIdleTimeoutSeconds | integer | 会话空闲超时秒数。 | 900 |
| codeInterpreterName | string | 代码解释器会话的名称 | demo-code-interpreter |
