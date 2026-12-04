# CodeInterpreterSessionConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-codeinterpretersessionconfig
- 更新时间：2026-10-15 12:57:32

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 代码解释器会话的配置参数 |  |
| timeout | integer | 代码解释器会话的超时时间，单位为秒 | 3600 |
| environment | object | 代码解释器会话的环境变量配置 | PYTHONPATH=/app,DEBUG=true |
|  | string | 环境变量值。 | production |
| workingDirectory | string | 代码解释器会话的工作目录路径 | /app |
