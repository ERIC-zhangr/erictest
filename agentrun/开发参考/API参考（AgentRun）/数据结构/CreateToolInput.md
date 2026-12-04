# CreateToolInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createtoolinput
- 更新时间：2026-10-15 11:05:58

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建工具的请求参数。 |  |
| name | string | 工具 名称。 | demo- |
| description | string | 工具 描述。 | 示例描述 |
| toolType | string | 工具类型。 | function\_call |
| sourceType | string | 来源类型。 | template |
| schema | string | 工具 Schema。 | {"type":"object"} |
| CAPConfig | [CAPConfig](CAPConfig.md) | CAP 配置。 |  |
