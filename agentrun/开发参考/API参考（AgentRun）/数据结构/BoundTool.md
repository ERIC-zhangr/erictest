# BoundTool

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-boundtool
- 更新时间：2026-10-14 14:47:06

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工具与 HTTP 路径、方法的绑定配置。 |  |
| toolName | string | 要绑定的工具名称 | my-tool |
| method | string | 绑定的 HTTP 请求方法，支持：GET、PUT、POST、PATCH、DELETE、OPTIONS | POST |
| path | string | 绑定的 URL 路径。 | /api/v1/tools |
| apis | array | API 配置列表。 |  |
|  | BoundToolApi | API 配置中的单个条目。 |  |
