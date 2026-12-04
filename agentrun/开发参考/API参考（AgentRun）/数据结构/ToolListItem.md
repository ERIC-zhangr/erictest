# ToolListItem

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-toollistitem
- 更新时间：2026-10-14 18:24:37

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工具列表项。 |  |
| id | string | 工具 ID。 | tool-abc123 |
| name | string | 工具名称。 | my-mcp-tool |
| description | string | 工具描述。 | 用于处理文档的 MCP 工具 |
| toolType | string | 工具类型。 | mcp |
| createdAt | string | 创建时间。 | 2025-09-10T10:00:00Z |
| updatedAt | string | 更新时间。 | 2025-09-10T12:00:00Z |
| sourceType | string | 工具来源类型。 | custom |
| schema | string | 工具 Schema。 | {"type":"object"} |
| CAPConfig | CAPConfig | CAP 配置。 |  |
