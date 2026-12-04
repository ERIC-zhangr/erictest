# CodeConfiguration

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-codeconfiguration
- 更新时间：2026-10-14 14:42:01

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 函数代码配置 |  |
| zipFile | string | 智能体代码 ZIP 包的 Base64 编码 | UEsDBAoAAAAAANF |
| ossBucketName | string | 存储函数代码 ZIP 包的 OSS 存储桶名称 | my-agent-code-bucket |
| ossObjectName | string | 函数代码 ZIP 包的 OSS 对象名称 | agent-code-v1.0.zip |
| checksum | string | 代码包的 CRC-64 校验值。如果提供了 checksum，则函数计算会校验代码包的 checksum 是否和提供的一致 | 1234567890123456789 |
| language | string | 代码运行时的编程语言，如 python3、nodejs 等 | python3.12 |
| command | array | 在运行时中运行的命令（例如：['python']） | python,main.py |
|  | string | 指令 | main.py |
